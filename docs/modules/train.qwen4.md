---
tags: [module, train]
aliases: [qwen4.py, n-gram table, Qwen4 training]
---
# train.qwen4
**File:** `src/t2c/train/qwen4.py` · **Libraries:** [[Libraries#transformers|transformers]] · [[Libraries#vllm|vLLM]] · [[Libraries#trl|TRL]]
**Used by:** [[train.common]] (loading), [[train.export]] (saving), [[train.grpo]] (vLLM engine)

What Qwen4-35B-A3B needs that no earlier model did. Everything here is switched on by the
model's config (`model_type: qwen4_moe`); other models are untouched.

## The n-gram table stays frozen, outside FSDP
Next to its 35B transformer weights, Qwen4 has a **20.5B-parameter n-gram embedding**: a lookup
table of hashed token bigrams and trigrams, read at one layer. transformers holds it as one
`nn.Embedding` (41 GB in bf16, 82 GB in fp32). FSDP gathers every parameter whole onto each GPU
for the forward pass, and saving or syncing to vLLM gathers it again: with 64 GB GPUs that
cannot work.

`detach_ngram_tables(model, checkpoint)` replaces it with `FrozenNgramTable`: the same lookup,
reading rows from the checkpoint's own shards through memory maps. It has no parameters, so
FSDP, the optimizer and state dicts never see it; lookups run on the CPU and the page cache
keeps one copy per node for all its processes (warmed in the background at start). The rest
of the model, 35B parameters including every expert, is trained.

## Saving in the checkpoint's own layout
vLLM knows Qwen4 only as `Qwen4MoeForConditionalGeneration`, with tensors named
`model.language_model.*`; transformers' text-only model names them `model.*` (and its
`save_pretrained` would split the fused expert tensors per expert). `write_checkpoint(state,
out, start)` writes the trained tensors under the checkpoint's names, hard-links the files
that hold only untrained tensors (n-gram shards), copies the untrained tensors that share a
file with trained ones (vision encoder, MTP head), and copies the config and processor files.
A saved model therefore loads like the released one, in vLLM and in transformers.

## Tokenizer
Qwen4's reference tokenizer is remote code; the repo also ships a standard one in
`tokenizer-compat/`. On our prompts both give identical token ids, but only the standard one
ends an answer with `<|im_end|>` alone. `infer.backends.tokenizer_dir` picks it for training
and inference ([[infer.backends]]), and saved models carry it at their top level.

## GRPO: TRL's colocated vLLM engine
- `trl_vllm_engine(...)` adds engine arguments to the one `LLM(...)` TRL builds: text only
  (`language_model_only`), the standard tokenizer, and the n-gram table kept across level-2
  sleep (`sleep_preserve_parameter_names`).
- `patch_trl_weight_sync(gen)`: TRL writes each trained tensor straight into the engine. vLLM
  ≥ 0.35 expects an update between `start_reload` and `finish_reload`, which re-runs its
  post-load processing and checks that every tensor loaded at start-up was sent again. The
  patch adds that bracket, the checkpoint names, and the persistent buffers.

**Tested in:** `tests/test_qwen4.py` (a tiny random Qwen4 on the CPU: the layout loads, outputs
are bit-identical after detaching the table and after a save/load round trip, the n-gram file
is linked). The GRPO patch is only exercised on GPUs (smoke test).
