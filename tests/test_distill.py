"""Distillation data: only teacher answers that build the reference part are kept."""

import json
from argparse import Namespace
from types import SimpleNamespace

from t2c import paths
from t2c.data import distill

BOX = "import cadquery as cq\nresult = cq.Workplane('XY').box({}, 2, 3)\n"
SRC = "# the dataset's own script\n" + BOX.format(4)  # same part as the teacher's right answer, different text


class FakeTeacher:
    """Answers like a chat API. Per prompt: the right box, a box twice too long (same shape after
    scaling, wrong size), no code, or right only when sampled (temperature > 0)."""

    concurrency = 4

    def __init__(self):
        self.spec = SimpleNamespace(model="teacher")
        self.params = {"temperature": 0.0}
        self.calls = []
        self.client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=self._create)))

    def _create(self, model, messages, temperature=0.0, **kw):
        text = messages[-1]["content"]
        self.calls.append((text, temperature))
        if "right" in text or ("sampled" in text and temperature > 0):
            code = BOX.format(4)
        elif "long" in text:
            code = BOX.format(4).replace("box(4, 2, 3)", "box(8, 4, 6)")
        else:
            return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="I cannot do that."))])
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=f"Here:\n```python\n{code}```"))])


def _args(**kw):
    base = dict(teacher="x.yaml", source="sft/src", out="sft/dist", shard="0/1", resample=2, temperature=0.8, min_iou=0.9,
                max_dim_err=0.05, res=32, n_points=500, timeout=30.0, chunk=2, limit=None, workers=2, set=[])  # fmt: skip
    return Namespace(**{**base, **kw})


def test_only_verified_answers_are_kept(tmp_path, monkeypatch):
    monkeypatch.setenv("T2C_DATA_DIR", str(tmp_path))
    src = paths.ensure(tmp_path / "sft" / "src")
    rows = [{"id": f"t2cq/train/{i}", "text": f"a box, {kind}", "code": SRC} for i, kind in enumerate(["right", "long", "none", "sampled"])]
    (src / "train.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (src / "val.jsonl").write_text(json.dumps(rows[0]) + "\n")
    teacher = FakeTeacher()
    import t2c.infer.backends as backends

    monkeypatch.setattr(backends, "load_model_spec", lambda *a, **k: None)
    monkeypatch.setattr(backends, "make_backend", lambda spec: teacher)

    info = distill.run_shard(_args())
    assert info["this_job"]["t2cq prompts"] == 4 and info["this_job"]["t2cq kept"] == 2
    # Greedy once for everyone, then 2 sampled tries for each of the 3 misses.
    assert sum(1 for _, t in teacher.calls if t == 0.0) == 4 and sum(1 for _, t in teacher.calls if t > 0) == 6

    # Resubmitting the same job does nothing new.
    teacher.calls.clear()
    distill.run_shard(_args())
    assert teacher.calls == []

    merged = distill.merge(_args())
    kept = [json.loads(x) for x in (tmp_path / "sft" / "dist" / "train.jsonl").read_text().splitlines()]
    assert [r["id"] for r in kept] == ["t2cq/train/0", "t2cq/train/3"]
    assert kept[0]["code"].startswith("import cadquery") and kept[0]["try"] == 1 and kept[1]["try"] > 1
    assert merged["kept_by_source"]["t2cq"] == {"kept": 2, "prompts": 4, "rate": 0.5}
    assert (tmp_path / "sft" / "dist" / "val.jsonl").exists()

    # The control set: the same prompts, the dataset's own scripts as targets.
    ctrl_info = distill.make_control(_args())
    control = [json.loads(x) for x in (tmp_path / "sft" / "dist-control" / "train.jsonl").read_text().splitlines()]
    assert [r["id"] for r in control] == [r["id"] for r in kept] and ctrl_info["counts"]["train"] == 2
    assert all(r["code"] == SRC for r in control) and (tmp_path / "sft" / "dist-control" / "val.jsonl").exists()

    # The mixed set: every source prompt, the teacher's code where it passed.
    mix_info = distill.make_mix(_args())
    mix = [json.loads(x) for x in (tmp_path / "sft" / "dist-mix" / "train.jsonl").read_text().splitlines()]
    assert [r["id"] for r in mix] == [r["id"] for r in rows]
    assert [r["code"] == SRC for r in mix] == [False, True, True, False]
    assert mix_info["teacher_code_by_source"]["t2cq"] == {"teacher": 2, "prompts": 4, "rate": 0.5}
