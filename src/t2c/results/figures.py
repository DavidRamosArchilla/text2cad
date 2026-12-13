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
FINALS = {
    "file": "final-scores.png", "title": "Final scores (each benchmark's headline metric)",
    "models": [("qwen4-35b-a3b", "Qwen4-35B-A3B, untrained", REF), ("deepseek-v4.1-flash", "DeepSeek-V4.1-Flash (teacher)", REF),
               ("grpo-qwen3.8-27b-distill-v1", "Qwen3.8-27B, distillation + GRPO", SLOT[7]),
               ("sft-qwen4-35b-a3b-v1", "Qwen4, SFT", SLOT[1]), ("sft-qwen4-35b-a3b-distill-v1", "Qwen4, distillation", SLOT[2]),
               ("grpo-qwen4-35b-a3b-distill-v1", "Qwen4, distillation + GRPO", SLOT[3])],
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


def _finals_figure(finals: dict, out: Path, plt) -> Path | None:
    models = [m for m in FINALS["models"] if any((m[0], b) in finals for b in BENCHES)]
    if not models:
        return None
    fig, axes = plt.subplots(1, len(BENCHES), figsize=(17, 0.42 * len(models) + 1.6), dpi=150, sharey=True)
    ypos = list(range(len(models)))[::-1]  # first model on top
    for ax, bench in zip(axes, BENCHES, strict=True):
        _style(ax, plt)
        ax.grid(True, axis="x", color=GRID, linewidth=0.6, linestyle="-")
        ax.grid(False, axis="y")
        vals = [finals.get((m, bench)) for m, _, _ in models]
        top = max((v for v in vals if v is not None), default=1) * _scale(bench)
        for y, (_, _, color), v in zip(ypos, models, vals, strict=True):
            if v is None:
                continue
            x = v * _scale(bench)
            ax.barh(y, x, height=0.42, color=color, edgecolor="none")
            ax.text(x + top * 0.02, y, f"{x:.1f}" if HEADLINE[bench][3] else f"{x:.3f}", va="center", fontsize=7.5, color=TEXT_2)
        ax.set_xlim(0, top * 1.22)
        ax.set_title(_panel_title(bench), fontsize=9, color=TEXT, loc="left")
    axes[0].set_yticks(ypos, [label for _, label, _ in models], fontsize=8.5, color=TEXT)
    fig.suptitle(FINALS["title"], fontsize=11, color=TEXT, x=0.01, ha="left", y=0.99)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    path = out / FINALS["file"]
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def build(out: Path) -> list[Path]:
    """Write every figure whose data is on this machine; returns their paths."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = paths.ensure(out)
    finals = _finals()
    made = [_curves_figure(spec, finals, out, plt) for spec in CURVES] + [_finals_figure(finals, out, plt)]
    return [p for p in made if p is not None]
