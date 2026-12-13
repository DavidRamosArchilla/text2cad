"""Qwen4 in training: the frozen n-gram table and saving in the checkpoint's own layout (tiny model, CPU)."""

import json
import os

import pytest

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")
if not hasattr(transformers, "Qwen4MoeForCausalLM"):
    pytest.skip("transformers without Qwen4 (needs >= 5.26)", allow_module_level=True)

from safetensors.torch import save_file  # noqa: E402

from t2c.infer.backends import tokenizer_dir  # noqa: E402
from t2c.train import qwen4  # noqa: E402


def _tiny_config():
    from transformers import Qwen4MoeConfig

    text = dict(num_hidden_layers=4, layer_types=["linear_attention"] * 3 + ["full_attention"], hidden_size=64,
                num_attention_heads=4, num_key_value_heads=1, head_dim=32, linear_num_key_heads=2, linear_num_value_heads=4,
                linear_key_head_dim=16, linear_value_head_dim=16, num_experts=4, num_experts_per_tok=2, moe_intermediate_size=32,
                shared_expert_intermediate_size=32, ngram_vocab_size_base=1000, make_ngram_vocab_size_divisible_by=8,
                split_ngram_parts=4, ple_layer_ids=[2], ple_embed_dim=64, hc_lowrank=16, indexer_head_dim=32, indexer_n_heads=2, vocab_size=512,
                bos_token_id=1, eos_token_id=2)  # fmt: skip
    vision = dict(depth=1, hidden_size=32, intermediate_size=64, num_heads=2, out_hidden_size=64)
    cfg = Qwen4MoeConfig(text_config=text, vision_config=vision)
    cfg.architectures = ["Qwen4MoeForConditionalGeneration"]
    return cfg


def _write_start_checkpoint(model, cfg, d):
    """The model in the released checkpoint's layout: vision-language names, n-gram table in shards,
    plus a vision tensor and an MTP tensor, spread over three files like the real one mixes them."""
    d.mkdir()
    sd = {qwen4.checkpoint_name(k): v.clone() for k, v in model.state_dict().items()}
    (ng_key,) = [k for k in sd if k.endswith("ngram_embedding.weight")]
    for i, part in enumerate(sd.pop(ng_key).chunk(4)):
        sd[ng_key.replace(".weight", f".shard_{i}.weight")] = part.contiguous()
    lm = sorted(k for k in sd if "ngram_embedding.shard" not in k)
    files = {
        "model-00001-of-00003.safetensors": {**{k: sd[k] for k in lm[::2]}, "model.visual.patch_embed.proj.weight": torch.randn(8, 4)},
        "model-00002-of-00003.safetensors": {k: v for k, v in sd.items() if "ngram_embedding.shard" in k},
        "model-00003-of-00003.safetensors": {**{k: sd[k] for k in lm[1::2]}, "mtp.fc_hidden.weight": torch.randn(4, 4)},
    }
    for name, tensors in files.items():
        save_file(tensors, str(d / name), metadata={"format": "pt"})
    weight_map = {k: name for name, tensors in files.items() for k in tensors}
    (d / qwen4.INDEX).write_text(json.dumps({"metadata": {}, "weight_map": weight_map}))
    cfg.save_pretrained(d)
    (d / "preprocessor_config.json").write_text("{}")
    return weight_map


def test_ngram_table_and_checkpoint_layout(tmp_path):
    from transformers import AutoModelForCausalLM

    cfg = _tiny_config()
    torch.manual_seed(0)
    model = AutoModelForCausalLM.from_config(cfg, dtype=torch.float32).eval()
    ids = torch.randint(3, 512, (2, 9))
    with torch.no_grad():
        reference = model(ids).logits

    start = tmp_path / "start"
    weight_map = _write_start_checkpoint(model, cfg, start)
    loaded = AutoModelForCausalLM.from_pretrained(start, dtype=torch.float32).eval()
    with torch.no_grad():
        assert torch.equal(loaded(ids).logits, reference)  # our layout is the one transformers reads

    # The n-gram table leaves the parameters; the outputs do not change.
    assert qwen4.detach_ngram_tables(loaded, start) == 1
    assert not [n for n, _ in loaded.named_parameters() if "ngram_embedding" in n]
    assert not [n for n in loaded.state_dict() if "ngram_embedding" in n]
    with torch.no_grad():
        assert torch.equal(loaded(ids).logits, reference)

    # Train a little (any change will do), save in the starting layout, read it back.
    with torch.no_grad():
        loaded.lm_head.weight.add_(0.5)
        expected = loaded(ids).logits
    out = tmp_path / "saved"
    out.mkdir()
    info = qwen4.write_checkpoint(loaded.state_dict(), out, start)
    saved_map = json.loads((out / qwen4.INDEX).read_text())["weight_map"]
    assert set(saved_map) == set(weight_map)  # every tensor of the start, under the same name
    assert info == {"trained_files": 1, "copied_files": 2, "linked_files": 1}  # n-gram file linked; vision/MTP copied
    ngram_file = out / "model-00002-of-00003.safetensors"
    assert ngram_file.is_symlink() or os.stat(ngram_file).st_nlink == 2
    assert json.loads((out / "config.json").read_text())["architectures"] == ["Qwen4MoeForConditionalGeneration"]
    assert (out / "preprocessor_config.json").exists()
    reloaded = AutoModelForCausalLM.from_pretrained(out, dtype=torch.float32).eval()
    with torch.no_grad():
        assert torch.equal(reloaded(ids).logits, expected)


def test_tokenizer_dir_prefers_the_standard_tokenizer(tmp_path):
    (tmp_path / "plain").mkdir()
    assert tokenizer_dir(str(tmp_path / "plain")) == str(tmp_path / "plain")
    (tmp_path / "qwen4" / "tokenizer-compat").mkdir(parents=True)
    (tmp_path / "qwen4" / "tokenizer-compat" / "tokenizer.json").write_text("{}")
    assert tokenizer_dir(str(tmp_path / "qwen4")) == str(tmp_path / "qwen4" / "tokenizer-compat")


def test_sharded_loading_on_a_non_zero_rank(tmp_path, monkeypatch):
    """Ranks other than 0 build the model without reading weights; it must still know where it came
    from (GRPO's vLLM engine loads that path) and get the frozen n-gram table."""
    from transformers import AutoModelForCausalLM

    from t2c.train import common

    cfg = _tiny_config()
    torch.manual_seed(0)
    model = AutoModelForCausalLM.from_config(cfg, dtype=torch.float32)
    start = tmp_path / "start"
    _write_start_checkpoint(model, cfg, start)
    monkeypatch.setenv("RANK", "1")
    train_cfg = {"weights_dtype": "float32", "train": {"fsdp": True, "fsdp_config": {"cpu_ram_efficient_loading": True}}}
    loaded = common.load_model(str(start), train_cfg, "train")
    assert loaded.name_or_path == str(start) and loaded.config.name_or_path == str(start)
    assert not [n for n, _ in loaded.named_parameters() if "ngram_embedding" in n]
