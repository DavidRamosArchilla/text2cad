"""Figures for the report (PNG, ``results/figures/``): benchmark curves while training, final scores.

Built by ``t2c report`` next to REPORT.md and embedded in it. The curves come from each run's
``outputs/train/<run>/bench_log.jsonl`` (one headline metric per benchmark, written by
``t2c train watch``); reference levels and final scores from the results store, exactly as the
scoreboard reads them. A run or model that is not on this machine is left out of its figure.

Style (the dataviz method): one panel per benchmark (never two y-scales), 2 px lines with an
end dot, solid hairline grid, a one-row legend above the panels, dashed grey lines only for
reference levels (untrained model, teacher). Colours follow the method or model in every
figure: categorical slots of the reference palette, in fixed order, grey for references.
"""

from __future__ import annotations

import json
from pathlib import Path

from .. import paths
from . import store
from .report import HEADLINE, latest_runs

BENCHES = ["t2cb", "cqe", "cadprompt", "deepcad", "synth"]
# Reference palette, light mode (dataviz references/palette.md), slots in their fixed order.
SLOT = {1: "#257de0", 2: "#f47230", 3: "#00b894", 4: "#f2a600", 5: "#ee7fac", 6: "#008a17", 7: "#6a4ce2"}
TEXT, TEXT_2, GRID, AXIS, REF = "#191919", "#666666", "#e8e8e8", "#c8c8c8", "#8c8c8c"
# Each entity keeps its colour in every figure.
COLOR = {
    "sft-qwen4-35b-a3b-v1": SLOT[1], "sft-qwen4-35b-a3b-distill-v1": SLOT[2], "grpo-qwen4-35b-a3b-distill-v1": SLOT[3],
    "sft-qwen3.8-27b-v1": SLOT[1], "sft-qwen3.8-27b-distill-v1": SLOT[2], "sft-qwen3.8-27b-distill-control-v1": SLOT[4],
    "sft-qwen3.8-27b-distill-mix-v1": SLOT[5], "grpo-qwen3.8-27b-distill-v1": SLOT[7], "grpo-qwen3.8-27b-v1": SLOT[6],
}  # fmt: skip
REF_STYLE = [(0, (4, 2)), (0, (1, 1.5))]  # dashed, dotted

CURVES = [
    {"file": "qwen4-sft-vs-distillation.png", "title": "Qwen4-35B-A3B: SFT vs distillation, headline score per benchmark while training",
     "xlabel": "SFT step", "runs": [("sft-qwen4-35b-a3b-v1", "SFT on sft/v1"), ("sft-qwen4-35b-a3b-distill-v1", "Distillation (DeepSeek's verified answers)")],
     "refs": [("deepseek-v4.1-flash", "DeepSeek-V4.1-Flash (teacher)"), ("qwen4-35b-a3b", "Qwen4-35B-A3B, untrained")]},
    {"file": "grpo-qwen4-vs-27b.png", "title": "GRPO from the distillation model: Qwen4-35B-A3B (600 steps) vs Qwen3.8-27B (300 steps)",
     "xlabel": "GRPO step", "runs": [("grpo-qwen4-35b-a3b-distill-v1", "Qwen4-35B-A3B"), ("grpo-qwen3.8-27b-distill-v1", "Qwen3.8-27B")],
     "refs": [("deepseek-v4.1-flash", "DeepSeek-V4.1-Flash (teacher)")]},
    {"file": "qwen3.8-27b-sft-variants.png", "title": "Qwen3.8-27B: the four SFT variants while training",
     "xlabel": "SFT step", "runs": [("sft-qwen3.8-27b-v1", "SFT on sft/v1"), ("sft-qwen3.8-27b-distill-v1", "Distillation"),
                                    ("sft-qwen3.8-27b-distill-control-v1", "Control (same prompts, dataset's code)"),
                                    ("sft-qwen3.8-27b-distill-mix-v1", "Mixed (sft/v1, teacher's code where it passed)")],
     "refs": [("deepseek-v4.1-flash", "DeepSeek-V4.1-Flash (teacher)"), ("qwen3.8-27b", "Qwen3.8-27B, untrained")]},
]  # fmt: skip
# The headline figure, in the style of a model release: our two models against their bases and
# the teacher, one panel per benchmark, every metric shown so that higher is better.
HERO = {
    "file": "headline-results.png",
    "title": "Text → CadQuery: fine-tuned open models vs. their base models and a ~760B teacher",
    "models": [  # (results name, legend, colour, ours)
        ("qwen3.8-27b", "Qwen3.8-27B (base)", "#d9d9d9", False),
        ("qwen4-35b-a3b", "Qwen4-35B-A3B (base)", "#b5b5b5", False),
        ("deepseek-v4.1-flash", "DeepSeek-V4.1-Flash (teacher, ~760B)", "#8a8a8a", False),
        ("grpo-qwen3.8-27b-distill-v1", "t2c-Qwen3.8-27B (ours)", SLOT[7], True),
        ("grpo-qwen4-35b-a3b-distill-v1", "t2c-Qwen4-35B-A3B (ours)", SLOT[3], True),
    ],
    "panels": [  # (benchmark, title, subtitle, value -> shown value, decimals)
        ("t2cb", "Text2CAD-Bench", "valid code (%)", lambda v: 100 * (1 - v), 1),
        ("cqe", "CadQueryEval", "pass rate (%)", lambda v: 100 * v, 0),
        ("cadprompt", "CADPrompt", "IoU", lambda v: v, 3),
        ("deepcad", "DeepCAD held-out", "IoU", lambda v: v, 3),
        ("synth", "Synthetic parts", "IoU", lambda v: v, 3),
    ],
    "note": ("Zero-shot, greedy decoding. Base models and the teacher get each benchmark's own prompt; the fine-tuned models the short "
             "prompt they were trained with. Text2CAD-Bench: public 151-part sample, valid code = 100 − invalid rate. IoU: voxel IoU "
             "against the reference part, invalid outputs counted as 0. CadQueryEval has 25 problems (one problem = 4 points)."),
}  # fmt: skip


def _scale(bench: str) -> float:
    return 100.0 if HEADLINE[bench][3] else 1.0


def _panel_title(bench: str) -> str:
    _, label, higher, pct = HEADLINE[bench]
    return f"{bench}  {label}{' (%)' if pct else ''}\n{'higher' if higher else 'lower'} is better"


def _curve(run: str) -> list[dict]:
    f = paths.output_dir() / "train" / run / "bench_log.jsonl"
    if not f.exists():
        return []
    rows = [json.loads(line) for line in f.read_text().splitlines() if line.strip()]
    return sorted((r for r in rows if r.get("rc", 0) == 0), key=lambda r: r["step"])


def _finals() -> dict[tuple[str, str], float]:
    """(model name, benchmark) -> headline value of its latest (final-step) run, picked like the
    scoreboard: the benchmark's default retry budget, and for a base model its benchmark prompt."""
    from ..bench import registry

    def rank(s):
        return (s["protocol"]["retries"] == registry.get(s["benchmark"]).default_retries, s["protocol"]["prompt_style"] == "protocol")

    best: dict[tuple[str, str], dict] = {}
    for s in latest_runs(store.list_runs()):  # chronological
        b, name = s["benchmark"], s["model"]["name"]
        if b not in HEADLINE or "@" in name:  # `run@step` names are intermediate checkpoints
            continue
        cur = best.get((name, b))
        if cur is None or rank(s) >= rank(cur):
            best[(name, b)] = s
    out = {}
    for k, s in best.items():
        v = s["metrics"]["overall"].get(HEADLINE[k[1]][0])
        if v is not None:
            out[k] = v
    return out


def _style(ax, plt) -> None:
    ax.set_facecolor("white")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
        ax.spines[side].set_linewidth(0.6)
    ax.tick_params(colors=TEXT_2, labelsize=8, length=0)
    ax.grid(True, axis="y", color=GRID, linewidth=0.6, linestyle="-")
    ax.set_axisbelow(True)


def _curves_figure(spec: dict, finals: dict, out: Path, plt) -> Path | None:
    runs = [(r, label, _curve(r)) for r, label in spec["runs"]]
    runs = [x for x in runs if x[2]]
    if not runs:
        return None
    fig, axes = plt.subplots(1, len(BENCHES), figsize=(17, 3.9), dpi=150)
    handles = []
    for ax, bench in zip(axes, BENCHES, strict=True):
        _style(ax, plt)
        key = f"{bench}_{HEADLINE[bench][0]}"
        for run, label, rows in runs:
            pts = [(r["step"], r[key] * _scale(bench)) for r in rows if r.get(key) is not None]
            if not pts:
                continue
            xs, ys = zip(*pts, strict=True)
            (h,) = ax.plot(xs, ys, color=COLOR.get(run, SLOT[1]), lw=1.0, solid_joinstyle="round", solid_capstyle="round", label=label)
            ax.plot(xs[-1], ys[-1], "o", ms=5.5, color=COLOR.get(run, SLOT[1]), mec="white", mew=1.2, zorder=3)
            if bench == BENCHES[0]:
                handles.append(h)
        for (model, label), dash in zip(spec.get("refs", []), REF_STYLE, strict=False):
            v = finals.get((model, bench))
            if v is not None:
                h = ax.axhline(v * _scale(bench), color=REF, lw=0.8, linestyle=dash, label=label, zorder=1)
                if bench == BENCHES[0]:
                    handles.append(h)
        ax.set_title(_panel_title(bench), fontsize=9, color=TEXT, loc="left")
        ax.set_xlabel(spec["xlabel"], fontsize=8, color=TEXT_2)
        ax.set_xlim(left=0)
    fig.suptitle(spec["title"], fontsize=11, color=TEXT, x=0.01, ha="left", y=0.99)
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.01, 0.95), ncol=len(handles), frameon=False, fontsize=8.5, labelcolor=TEXT)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    path = out / spec["file"]
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


FONTS = Path(__file__).resolve().parents[3] / "docs" / "assets" / "fonts"  # Inter (OFL), vendored


def _use_inter(plt) -> str:
    """Register the vendored Inter faces; returns the family to use (matplotlib's default if absent)."""
    from matplotlib import font_manager

    faces = sorted(FONTS.glob("Inter-*.ttf")) if FONTS.is_dir() else []
    for f in faces:
        font_manager.fontManager.addfont(str(f))
    return "Inter" if faces else plt.rcParams["font.family"][0]


def _rounded_bar(ax, x: float, h: float, width: float, color: str, radius_px: float = 4.0) -> None:
    """One bar as one outline: rounded top corners, square foot on the baseline. Call once the axes'
    limits and layout are final (the corner radius is set in pixels)."""
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path as MPath

    bbox = ax.get_window_extent()
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    rx = min(radius_px * (x1 - x0) / bbox.width, width / 2)
    ry = min(radius_px * (y1 - y0) / bbox.height, h)
    left, right = x - width / 2, x + width / 2
    verts = [(left, 0), (left, h - ry), (left, h), (left + rx, h), (right - rx, h), (right, h), (right, h - ry), (right, 0), (left, 0)]
    codes = [MPath.MOVETO, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CLOSEPOLY]
    ax.add_patch(PathPatch(MPath(verts, codes), facecolor=color, edgecolor="none", zorder=2))


def _hero_figure(finals: dict, out: Path, plt) -> Path | None:
    models = [m for m in HERO["models"] if any((m[0], b) in finals for b, *_ in HERO["panels"])]
    if not any(m[3] for m in models):
        return None
    family = _use_inter(plt)
    plt.rcParams.update({"font.family": family, "font.size": 9})
    n = len(HERO["panels"])
    fig, axes = plt.subplots(1, n, figsize=(16, 5.4), dpi=200)
    fig.subplots_adjust(left=0.03, right=0.99, top=0.66, bottom=0.17, wspace=0.18)
    width = 0.74
    for ax, (bench, title, sub, fn, nd) in zip(axes, HERO["panels"], strict=True):
        vals = [fn(finals[(m[0], bench)]) if (m[0], bench) in finals else None for m in models]
        top = max(v for v in vals if v is not None)
        ax.set_xlim(-0.6, len(models) - 0.4)
        ax.set_ylim(0, top * 1.16)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)
        ax.spines["bottom"].set_linewidth(0.8)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.text(0, 1.11, title, transform=ax.transAxes, fontsize=12.5, fontweight="semibold", color=TEXT, va="bottom")
        ax.text(0, 1.04, sub, transform=ax.transAxes, fontsize=9, color=TEXT_2, va="bottom")
        ax._t2c_bars = (vals, top, nd)  # drawn once the layout is final
    fig.canvas.draw()  # final axes sizes, so the rounded corners are round
    for ax in axes:
        vals, top, nd = ax._t2c_bars
        for i, ((_, _, color, ours), v) in enumerate(zip(models, vals, strict=True)):
            if v is None:
                continue
            _rounded_bar(ax, i, v, width, color)
            ax.text(i, v + top * 0.025, f"{v:.{nd}f}", ha="center", va="bottom", fontsize=9 if ours else 8,
                    fontweight="semibold" if ours else "normal", color=TEXT if ours else TEXT_2)  # fmt: skip
    from matplotlib.patches import Patch

    handles = [Patch(facecolor=c, edgecolor="none", label=label) for _, label, c, _ in models]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.03, 0.885), ncol=len(handles), frameon=False,
               fontsize=9.5, handlelength=1.1, handleheight=1.1, columnspacing=2.2, labelcolor=TEXT)  # fmt: skip
    fig.text(0.03, 0.965, HERO["title"], fontsize=15, fontweight="semibold", color=TEXT, va="top")
    import textwrap

    fig.text(0.03, 0.035, "\n".join(textwrap.wrap(HERO["note"], 205)), fontsize=7.5, color=TEXT_2, va="bottom")
    path = out / HERO["file"]
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    plt.rcParams.update(plt.rcParamsDefault)
    return path


def build(out: Path) -> list[Path]:
    """Write every figure whose data is on this machine; returns their paths."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = paths.ensure(out)
    finals = _finals()
    made = [_hero_figure(finals, out, plt)] + [_curves_figure(spec, finals, out, plt) for spec in CURVES]
    return [p for p in made if p is not None]
