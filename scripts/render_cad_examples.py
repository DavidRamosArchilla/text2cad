"""Render a few benchmark parts as each model built them, next to the ground truth.

    uv run --with pyvista python scripts/render_cad_examples.py [--out results/figures/cad-examples.png]

Reads each model's stored answers (``results/runs/*-<bench>-<model>/samples.jsonl.gz``, newest run),
rebuilds the parts in the CAD sandbox, renders them offscreen with VTK (software EGL works on a
login node without a GPU) and composes one figure with matplotlib. Every part is normalised to a
unit box and seen from the same direction, as the IoU metric compares them; the IoU printed under
each part is the stored benchmark score, not recomputed. The examples are chosen where the models
differ, not at random: the scoreboard is the summary, this is an illustration.
"""

from __future__ import annotations

import argparse
import gzip
import json
import tempfile
import textwrap
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
EXAMPLES = [  # (benchmark, id, title)
    ("cqe", "task4", "Metal pin"),
    ("synth", "x0000231/seq", "Revolved profile"),
    ("cadprompt", "00034243/measured", "Disc with four holes"),
    ("cqe", "task25", "Silo with a centre hole"),
]
MODELS = [  # (results name, column header, colour of the header mark)
    ("qwen3.8-27b", "Qwen3.8-27B\nbase", "#d9d9d9"),
    ("qwen4-35b-a3b", "Qwen4-35B-A3B\nbase", "#b5b5b5"),
    ("deepseek-v4.1-flash", "DeepSeek-V4.1-Flash\nteacher, ~760B", "#8a8a8a"),
    ("grpo-qwen3.8-27b-distill-v1", "t2c-Qwen3.8-27B\nours", "#6a4ce2"),
    ("grpo-qwen4-35b-a3b-distill-v1", "t2c-Qwen4-35B-A3B\nours", "#00b894"),
]
TEXT, TEXT_2 = "#191919", "#666666"
SURFACE, EDGE, GT_SURFACE = "#cdd6e0", "#3b4553", "#e9dcc6"


def sample(bench: str, model: str, sid: str) -> dict | None:
    runs = sorted((REPO / "results" / "runs").glob(f"*-{bench}-{model}"))
    if not runs:
        return None
    for line in gzip.open(runs[-1] / "samples.jsonl.gz", "rt"):
        r = json.loads(line)
        if r["id"] == sid:
            return r
    return None


def build_meshes(jobs: list[dict]) -> list[dict]:
    from t2c.cad.sandbox import CadExecutor

    with CadExecutor(workers=4, timeout=60) as ex:
        return ex.run(jobs)


def load_mesh(path: Path):
    z = np.load(path)
    return z["v"].astype(float), z["f"].astype(np.int64)


def render(v, f, out: Path, surface: str, size=(560, 460)) -> None:
    import pyvista as pv

    pv.OFF_SCREEN = True
    mesh = pv.PolyData(v, np.hstack([np.full((len(f), 1), 3), f]).ravel()).clean()
    lo, hi = np.array(mesh.bounds[::2]), np.array(mesh.bounds[1::2])
    mesh.points = (mesh.points - (lo + hi) / 2) / max((hi - lo).max(), 1e-9)  # unit box, centred
    mesh = mesh.compute_normals(split_vertices=True, feature_angle=35)
    edges = mesh.extract_feature_edges(feature_angle=35, boundary_edges=True, non_manifold_edges=False, manifold_edges=False)
    p = pv.Plotter(off_screen=True, window_size=size)
    p.set_background("white")
    p.add_mesh(mesh, color=surface, smooth_shading=True, ambient=0.28, diffuse=0.72, specular=0.12, specular_power=20)
    if edges.n_points:
        p.add_mesh(edges, color=EDGE, line_width=1.4)
    p.view_vector((1.0, -1.25, 0.95), viewup=(0, 0, 1))
    p.reset_camera()
    p.camera.zoom(1.02)
    p.enable_anti_aliasing("ssaa")
    p.screenshot(str(out))
    p.close()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(REPO / "results" / "figures" / "cad-examples.png"))
    args = ap.parse_args()
    tmp = Path(tempfile.mkdtemp(prefix="t2c-render-"))

    rows = []
    for bench, sid, title in EXAMPLES:
        task = next(json.loads(line) for line in open(REPO / "data" / "bench" / bench / "samples.jsonl") if json.loads(line)["id"] == sid)
        cells = [{"kind": "gt", "mesh": REPO / "data" / "bench" / bench / task["gt"]}]
        for model, _, _ in MODELS:
            s = sample(bench, model, sid)
            valid = s is not None and str(s.get("valid")) == "True" and s.get("code")
            cells.append({"kind": "pred", "sample": s, "valid": bool(valid),
                          "iou": float(s["iou"]) if valid and s.get("iou") not in (None, "None") else 0.0,
                          "error": (s or {}).get("error_type") or "no answer"})  # fmt: skip
        rows.append({"bench": bench, "id": sid, "title": title, "prompt": task["task"], "cells": cells})

    # rebuild every valid answer in the sandbox
    jobs, where = [], []
    for ri, row in enumerate(rows):
        for ci, c in enumerate(row["cells"]):
            if c["kind"] == "pred" and c["valid"]:
                path = tmp / f"r{ri}c{ci}.npz"
                jobs.append({"code": c["sample"]["code"], "save_mesh": str(path), "timeout": 60})
                where.append((ri, ci, path))
    for (ri, ci, path), res in zip(where, build_meshes(jobs), strict=True):
        rows[ri]["cells"][ci]["mesh"] = path if res.get("ok") and path.exists() else None

    # render
    for ri, row in enumerate(rows):
        for ci, c in enumerate(row["cells"]):
            if c.get("mesh"):
                png = tmp / f"r{ri}c{ci}.png"
                render(*load_mesh(c["mesh"]), png, GT_SURFACE if c["kind"] == "gt" else SURFACE)
                c["png"] = png
    compose(rows, Path(args.out))
    print(f"[render] {args.out}")


def compose(rows: list[dict], out: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    for f in sorted((REPO / "docs" / "assets" / "fonts").glob("Inter-*.ttf")):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({"font.family": "Inter", "font.size": 9})

    headers = [("Ground truth\nreference part", None)] + [(h, c) for _, h, c in MODELS]
    ncol, nrow = len(headers) + 1, len(rows)
    fig = plt.figure(figsize=(2.55 * ncol, 2.45 * nrow + 1.25), dpi=170)
    gs = fig.add_gridspec(nrow, ncol, left=0.01, right=0.995, top=1 - 1.05 / (2.45 * nrow + 1.25), bottom=0.055,
                          wspace=0.04, hspace=0.30, width_ratios=[1.25] + [1] * (ncol - 1))  # fmt: skip
    for ci, (h, color) in enumerate(headers, start=1):
        ax = fig.add_subplot(gs[0, ci])
        x0 = ax.get_position().x0
        y = ax.get_position().y1 + 0.012
        fig.text(x0 + 0.004 + (0.012 if color else 0), y, h, fontsize=9.5, fontweight="semibold" if "ours" in h or not color else "normal",
                 color=TEXT, va="bottom", linespacing=1.25)  # fmt: skip
        if color:
            fig.patches.append(matplotlib.patches.FancyBboxPatch((x0 + 0.004, y + 0.012), 0.008, 0.008 * 2.55 * ncol / (2.45 * nrow + 1.25),
                               boxstyle="round,pad=0,rounding_size=0.001", transform=fig.transFigure, facecolor=color, edgecolor="none"))  # fmt: skip
        ax.remove()
    names = {"cqe": "CadQueryEval", "synth": "Synthetic parts", "cadprompt": "CADPrompt", "deepcad": "DeepCAD", "t2cb": "Text2CAD-Bench"}
    for ri, row in enumerate(rows):
        ax = fig.add_subplot(gs[ri, 0])
        ax.axis("off")
        ax.text(0.02, 0.97, row["title"], fontsize=11, fontweight="semibold", color=TEXT, va="top", transform=ax.transAxes)
        ax.text(0.02, 0.82, f"{names.get(row['bench'], row['bench'])} · {row['id']}", fontsize=8, color=TEXT_2, va="top", transform=ax.transAxes)
        prompt = " ".join(row["prompt"].replace("## Task Description", "").split())
        ax.text(0.02, 0.68, "\n".join(textwrap.wrap(f"“{prompt[:230]}{'…' if len(prompt) > 230 else ''}”", 38)),
                fontsize=7.2, color=TEXT_2, va="top", transform=ax.transAxes, linespacing=1.3)  # fmt: skip
        for ci, c in enumerate(row["cells"], start=1):
            ax = fig.add_subplot(gs[ri, ci])
            ax.set_xticks([])
            ax.set_yticks([])
            for s in ax.spines.values():
                s.set_visible(False)
            if c.get("png"):
                ax.imshow(plt.imread(c["png"]))
            else:
                ax.set_facecolor("#f4f4f4")
                ax.text(0.5, 0.5, "invalid code" if c["kind"] == "pred" and not c["valid"] else "did not build", ha="center",
                        va="center", fontsize=9, color=TEXT_2, transform=ax.transAxes)  # fmt: skip
            if c["kind"] == "pred":
                label = f"IoU {c['iou']:.2f}" if c["valid"] else f"invalid ({c['error'].replace('_', ' ')})"
                good = c["valid"] and c["iou"] >= 0.9
                ax.set_xlabel(label, fontsize=8.5, color=TEXT if good else TEXT_2, fontweight="semibold" if good else "normal", labelpad=3)
    fig.text(0.01, 0.008, "Each part normalised to a unit box and seen from the same direction; IoU is the stored benchmark score "
             "(voxel IoU, invalid = 0). Examples chosen where the models differ, not a random sample.", fontsize=7.5, color=TEXT_2)  # fmt: skip
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
