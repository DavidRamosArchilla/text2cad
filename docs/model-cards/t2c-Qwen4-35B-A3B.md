---
license: cc-by-nc-sa-4.0
base_model: Qwen/Qwen4-35B-A3B
base_model_relation: finetune
library_name: transformers
pipeline_tag: text-generation
language:
- en
tags:
- cad
- cadquery
- text-to-cad
- code-generation
- distillation
- grpo
---

# t2c-Qwen4-35B-A3B

A fine-tune of Qwen4-35B-A3B that writes [CadQuery](https://cadquery.readthedocs.io) scripts from text descriptions of mechanical parts. Distilled from DeepSeek-V4.1-Flash and refined with GRPO against a geometric verifier, it matches or beats its ~760B teacher on all five benchmarks below with only 3B parameters active per token, and has the fewest invalid outputs of any model tested.

<p align="center"><img src="assets/headline-results.png" alt="Benchmark results" width="100%"></p>

**Code, data recipes and training pipeline:** [github.com/DavidRamosArchilla/text2cad](https://github.com/DavidRamosArchilla/text2cad)

## Results

Headline metric per benchmark, zero-shot, greedy decoding:

| Model | Params (active) | Text2CAD-Bench<br>invalid ↓ | CadQueryEval<br>pass ↑ | CADPrompt<br>IoU ↑ | DeepCAD<br>IoU ↑ | Synthetic<br>IoU ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.8-27B (base) | 27B | 29.1 % | 44 % | 0.259 | 0.197 | 0.565 |
| Qwen4-35B-A3B (base) | 35B (3B) | 11.6 % | 44 % | 0.337 | 0.279 | 0.864 |
| DeepSeek-V4.1-Flash (teacher) | ~760B | 10.9 % | 44 % | **0.341** | 0.234 | 0.873 |
| t2c-Qwen3.8-27B | 27B | 8.3 % | **52 %** | 0.336 | **0.415** | **0.997** |
| **t2c-Qwen4-35B-A3B** | 35B (3B) | **7.3 %** | 48 % | 0.338 | 0.372 | **0.997** |

Invalid = the script fails to run or builds no solid. IoU = voxel IoU against the reference part after
normalising both to a unit box, invalid outputs counted as 0. CadQueryEval has 25 problems, so differences
under ~15 points are noise. Base models and the teacher get each benchmark's own prompt; the fine-tuned models
the system prompt below, which they were trained with.

## Usage

The model expects this system prompt and answers with a single Python block. Requirements: vLLM ≥ 0.36 (a nightly build until 0.36 is released, as for the base model); bf16 weights on the GPUs: 73 GB, e.g. 2 × 64 GB GPUs,
and `pip install cadquery` to build the part.

```python
from vllm import LLM, SamplingParams

SYSTEM = """You are an expert CadQuery programmer. Write a Python script that builds the 3D part described by the user.

Rules:
- Start with: import cadquery as cq
- Assign the final solid to a variable named `result`
- Do not export files and do not call show_object(), display() or any other visualization
- Output only the code, inside a single ```python block"""

prompt = ("A pipe flange, all dimensions in millimetres: a disc 90 mm in diameter and 12 mm thick, centred on "
          "the origin and lying on the XY plane. A hub 50 mm in diameter rises 25 mm from the top face of the "
          "disc. A 40 mm bore goes through the whole part, disc and hub. Six 9 mm bolt holes go through the "
          "disc, evenly spaced on a 70 mm bolt circle.")

llm = LLM(model="davidramos/t2c-Qwen4-35B-A3B", tensor_parallel_size=2, max_model_len=8192,
          trust_remote_code=True,      # Qwen4's tokenizer ships as code, as in the base model
          language_model_only=True)    # text only: skip the vision encoder
messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]
outputs = llm.chat(messages, SamplingParams(temperature=0.0, max_tokens=2048),
                   chat_template_kwargs={"enable_thinking": False})
answer = outputs[0].outputs[0].text
code = answer.split("```python")[1].split("```")[0]

import cadquery as cq
namespace = {}
exec(code, namespace)   # runs model-written code: use a sandbox or container for untrusted prompts
cq.exporters.export(namespace["result"], "flange.step")
```

**What the model answers** for this prompt (greedy decoding), and the part that code builds:

<details>
<summary>Generated code</summary>

```python
import cadquery as cq

# Disc
disc = cq.Workplane("XY").circle(45).extrude(12)

# Hub
hub = cq.Workplane("XY").workplane(offset=12).circle(25).extrude(25)

# Combine
part = disc.union(hub)

# Bore
part = part.faces(">Z").workplane().hole(40)

# Bolt holes on 70 mm bolt circle, 6 evenly spaced
part = (
    part.faces(">Z").workplane()
    .polarArray(35, 0, 360, 6)
    .hole(9)
)

result = part
```

</details>

<p align="center"><img src="assets/example-flange.png" alt="The flange built from the generated code" width="55%"></p>

The part has exactly the requested size and volume: 90 × 90 × 37 mm, 74,352 mm³.

Tips: give dimensions and units, say which plane or axis the part sits on, and describe features in the order
you would model them. The model was trained with thinking disabled (`enable_thinking: False`).

## Training

- **Base model:** [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (mixture of experts, 35B parameters, 3B active per token (+ 20.5B n-gram table, kept frozen)).
- **Stage 1, distillation:** 2 epochs of supervised fine-tuning on 39,481 answers written by
  DeepSeek-V4.1-Flash for prompts of the `sft/v1` mixture, each kept only if the part it builds matches the
  reference (IoU ≥ 0.9 after normalisation, size within ~5 %). Global batch 128 sequences, learning rate 1e-5
  (cosine, 3 % warm-up), max length 2,048 tokens.
- **Stage 2, GRPO:** 600 steps on 6,000 prompts with ground-truth parts, 16 prompts × 8 samples per step,
  learning rate 1e-6, temperature 1.0, no KL term. Reward: 0 (no code / syntax error), 0.1 (raises), 0.2 (no solid),
  and for a valid solid 0.3 + 0.5·IoU + 0.1·(1 − CD/0.3) + 0.1·exp(−size error/0.25).
- **Setup:** full fine-tuning (no LoRA), fp32 master weights with bf16 compute, FSDP2 over 64 H100 64 GB on
  MareNostrum 5; vLLM generation inside the training processes for GRPO.
- **Architecture notes.** The checkpoint keeps the base model's layout (vision encoder and MTP head included, unchanged) and its tokenizer files; only the language model was trained. The 20.5B-parameter n-gram embedding was frozen during training.

## Limitations

- **Not the frontier.** On CadQueryEval the best closed models reach 96–100 %; this model reaches about 50 %.
- **IoU misses small features.** A part can score well while missing small holes or fillets; check the result.
- **Training distribution.** Most prompts describe sketch-and-extrude parts (DeepCAD style) or procedural
  millimetre-scale parts; free-form descriptions of complex assemblies are out of distribution.
- **Generated code runs arbitrary Python.** Execute it in a sandbox or container.

## License

Released under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (non-commercial,
share-alike), because part of the training data (Text-to-CadQuery, derived from Text2CAD) carries that licence.
The base model, Qwen4-35B-A3B, is Apache-2.0 (its licence is included as `LICENSE-base-model`), the teacher MIT, and the training code AGPL-3.0.

**Commercial licensing on request**: contact the author through [Hugging Face](https://huggingface.co/davidramos)
or [GitHub](https://github.com/DavidRamosArchilla). What can be licensed is limited by the training data's own licences.

## Citation

```bibtex
@software{ramos2026t2c,
  author       = {Ramos Archilla, David},
  title        = {t2c: Teaching Open {LLMs} to Write {CAD}},
  year         = {2026},
  organization = {Universidad Polit{\'e}cnica de Madrid},
  url          = {https://github.com/DavidRamosArchilla/text2cad}
}
```
