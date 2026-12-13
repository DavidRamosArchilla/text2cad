# Text → CadQuery benchmark report

_Generated 2026-12-13 16:17 from 535 recorded runs. Rebuild with `t2c report`._

## Scoreboard

_Headline metric per benchmark, each at its protocol's error-feedback retry budget (t2cb: 3, cqe: 0, cadprompt: 0, deepcad: 0, synth: 0). Parentheses: change versus the same model before fine-tuning. IR = invalid rate; IoU_all counts invalid outputs as 0._

| Model | Stage | Prompt | t2cb IR ↓ | cqe pass ↑ | cqe IoU_all ↑ | cadprompt IoU_all ↑ | deepcad IoU_all ↑ | synth IoU_all ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | grpo | native | 23.5% (−67.5pp) | 24.0% (+24.0pp) | 0.425 (+0.361) | 0.229 (+0.136) | 0.620 (+0.595) | 1.000 (+0.942) |
| **grpo-qwen3.8-27b-distill-v1** | grpo | native | 8.3% (−20.9pp) | 52.0% (+8.0pp) | 0.636 (+0.197) | 0.336 (+0.077) | 0.415 (+0.218) | 0.997 (+0.432) |
| **grpo-qwen3.8-27b-distill-v1@0** | grpo | native | 17.9% (−11.3pp) | 48.0% (+4.0pp) | 0.564 (+0.124) | 0.326 (+0.067) | 0.308 (+0.111) | 0.996 (+0.431) |
| **grpo-qwen3.8-27b-distill-v1@100** | grpo | native | 15.6% (−13.6pp) | 44.0% (+0.0pp) | 0.607 (+0.168) | 0.327 (+0.068) | 0.338 (+0.141) | 0.998 (+0.433) |
| **grpo-qwen3.8-27b-distill-v1@125** | grpo | native | 14.9% (−14.2pp) | 44.0% (+0.0pp) | 0.588 (+0.149) | 0.336 (+0.077) | 0.329 (+0.132) | 0.997 (+0.432) |
| **grpo-qwen3.8-27b-distill-v1@150** | grpo | native | 12.6% (−16.6pp) | 36.0% (−8.0pp) | 0.615 (+0.175) | 0.338 (+0.079) | 0.333 (+0.136) | 0.999 (+0.433) |
| **grpo-qwen3.8-27b-distill-v1@175** | grpo | native | 11.9% (−17.2pp) | 40.0% (−4.0pp) | 0.581 (+0.142) | 0.337 (+0.078) | 0.345 (+0.148) | 0.998 (+0.432) |
| **grpo-qwen3.8-27b-distill-v1@200** | grpo | native | 12.9% (−16.2pp) | 36.0% (−8.0pp) | 0.612 (+0.173) | 0.339 (+0.081) | 0.356 (+0.159) | 0.999 (+0.434) |
| **grpo-qwen3.8-27b-distill-v1@225** | grpo | native | 11.3% (−17.9pp) | 48.0% (+4.0pp) | 0.655 (+0.216) | 0.342 (+0.083) | 0.367 (+0.169) | 0.999 (+0.434) |
| **grpo-qwen3.8-27b-distill-v1@25** | grpo | native | 18.5% (−10.6pp) | 52.0% (+8.0pp) | 0.562 (+0.122) | 0.324 (+0.065) | 0.316 (+0.119) | 0.995 (+0.430) |
| **grpo-qwen3.8-27b-distill-v1@250** | grpo | native | 11.3% (−17.9pp) | 52.0% (+8.0pp) | 0.613 (+0.173) | 0.342 (+0.083) | 0.384 (+0.187) | 0.998 (+0.433) |
| **grpo-qwen3.8-27b-distill-v1@275** | grpo | native | 9.6% (−19.5pp) | 44.0% (+0.0pp) | 0.645 (+0.205) | 0.322 (+0.064) | 0.398 (+0.201) | 0.998 (+0.433) |
| **grpo-qwen3.8-27b-distill-v1@50** | grpo | native | 19.5% (−9.6pp) | 52.0% (+8.0pp) | 0.633 (+0.194) | 0.335 (+0.076) | 0.324 (+0.127) | 0.996 (+0.431) |
| **grpo-qwen3.8-27b-distill-v1@75** | grpo | native | 14.2% (−14.9pp) | 40.0% (−4.0pp) | 0.598 (+0.159) | 0.338 (+0.079) | 0.329 (+0.131) | 0.997 (+0.431) |
| **grpo-qwen3.8-27b-v1** | grpo | native | 7.6% (−21.5pp) | 36.0% (−8.0pp) | 0.482 (+0.043) | 0.235 (−0.024) | 0.619 (+0.422) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@0** | grpo | native | 11.6% (−17.5pp) | 20.0% (−24.0pp) | 0.424 (−0.015) | 0.214 (−0.045) | 0.644 (+0.447) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@100** | grpo | native | 8.3% (−20.9pp) | 24.0% (−20.0pp) | 0.430 (−0.009) | 0.230 (−0.029) | 0.634 (+0.437) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@125** | grpo | native | 7.9% (−21.2pp) | 24.0% (−20.0pp) | 0.436 (−0.004) | 0.230 (−0.029) | 0.633 (+0.435) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@150** | grpo | native | 8.9% (−20.2pp) | 24.0% (−20.0pp) | 0.539 (+0.099) | 0.234 (−0.025) | 0.635 (+0.437) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@175** | grpo | native | 10.6% (−18.5pp) | 16.0% (−28.0pp) | 0.450 (+0.011) | 0.236 (−0.023) | 0.631 (+0.433) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@200** | grpo | native | 10.6% (−18.5pp) | 20.0% (−24.0pp) | 0.438 (−0.001) | 0.242 (−0.017) | 0.630 (+0.433) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@225** | grpo | native | 9.9% (−19.2pp) | 24.0% (−20.0pp) | 0.448 (+0.009) | 0.246 (−0.013) | 0.617 (+0.420) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@25** | grpo | native | 12.3% (−16.9pp) | 20.0% (−24.0pp) | 0.452 (+0.012) | 0.222 (−0.037) | 0.640 (+0.442) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@250** | grpo | native | 8.6% (−20.5pp) | 28.0% (−16.0pp) | 0.497 (+0.057) | 0.239 (−0.020) | 0.620 (+0.423) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@275** | grpo | native | 7.3% (−21.9pp) | 32.0% (−12.0pp) | 0.528 (+0.089) | 0.239 (−0.020) | 0.622 (+0.424) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@50** | grpo | native | 11.9% (−17.2pp) | 20.0% (−24.0pp) | 0.352 (−0.087) | 0.227 (−0.032) | 0.637 (+0.440) | 1.000 (+0.435) |
| **grpo-qwen3.8-27b-v1@75** | grpo | native | 10.9% (−18.2pp) | 20.0% (−24.0pp) | 0.366 (−0.074) | 0.229 (−0.030) | 0.634 (+0.437) | 1.000 (+0.435) |
| **grpo-qwen4-35b-a3b-distill-v1** | grpo | native | 7.3% (−4.3pp) | 48.0% (+4.0pp) | 0.592 (+0.014) | 0.338 (+0.001) | 0.372 (+0.093) | 0.997 (+0.133) |
| **grpo-qwen4-35b-a3b-distill-v1@0** | grpo | native | 14.6% (+3.0pp) | 52.0% (+8.0pp) | 0.643 (+0.065) | 0.346 (+0.008) | 0.318 (+0.038) | 0.997 (+0.133) |
| **grpo-qwen4-35b-a3b-distill-v1@100** | grpo | native | 11.3% (−0.3pp) | 44.0% (+0.0pp) | 0.590 (+0.012) | 0.342 (+0.005) | 0.324 (+0.044) | 0.998 (+0.134) |
| **grpo-qwen4-35b-a3b-distill-v1@150** | grpo | native | 11.3% (−0.3pp) | 56.0% (+12.0pp) | 0.691 (+0.113) | 0.355 (+0.018) | 0.336 (+0.057) | 0.997 (+0.133) |
| **grpo-qwen4-35b-a3b-distill-v1@200** | grpo | native | 9.3% (−2.3pp) | 60.0% (+16.0pp) | 0.668 (+0.090) | 0.356 (+0.018) | 0.335 (+0.056) | 0.998 (+0.135) |
| **grpo-qwen4-35b-a3b-distill-v1@250** | grpo | native | 8.9% (−2.6pp) | 68.0% (+24.0pp) | 0.755 (+0.177) | 0.355 (+0.018) | 0.342 (+0.063) | 0.999 (+0.135) |
| **grpo-qwen4-35b-a3b-distill-v1@300** | grpo | native | 7.9% (−3.6pp) | 56.0% (+12.0pp) | 0.656 (+0.078) | 0.344 (+0.006) | 0.341 (+0.062) | 0.999 (+0.135) |
| **grpo-qwen4-35b-a3b-distill-v1@350** | grpo | native | 6.0% (−5.6pp) | 56.0% (+12.0pp) | 0.604 (+0.026) | 0.344 (+0.007) | 0.342 (+0.063) | 0.999 (+0.135) |
| **grpo-qwen4-35b-a3b-distill-v1@400** | grpo | native | 6.6% (−5.0pp) | 52.0% (+8.0pp) | 0.599 (+0.021) | 0.351 (+0.013) | 0.347 (+0.068) | 0.999 (+0.136) |
| **grpo-qwen4-35b-a3b-distill-v1@450** | grpo | native | 7.3% (−4.3pp) | 60.0% (+16.0pp) | 0.634 (+0.056) | 0.353 (+0.015) | 0.354 (+0.075) | 0.997 (+0.133) |
| **grpo-qwen4-35b-a3b-distill-v1@50** | grpo | native | 12.9% (+1.3pp) | 52.0% (+8.0pp) | 0.655 (+0.077) | 0.340 (+0.002) | 0.319 (+0.040) | 0.998 (+0.134) |
| **grpo-qwen4-35b-a3b-distill-v1@500** | grpo | native | 9.3% (−2.3pp) | 60.0% (+16.0pp) | 0.633 (+0.055) | 0.346 (+0.009) | 0.360 (+0.081) | 0.999 (+0.136) |
| **grpo-qwen4-35b-a3b-distill-v1@550** | grpo | native | 7.6% (−4.0pp) | 56.0% (+12.0pp) | 0.622 (+0.044) | 0.352 (+0.014) | 0.369 (+0.089) | 0.996 (+0.133) |
| **pilot-grpo-qwen3-0.6b** | grpo | native | 34.8% (−65.2pp) | 12.0% (+12.0pp) | 0.268 | 0.182 (+0.181) | 0.579 (+0.578) | 0.993 (+0.991) |
| **pilot-sft-qwen3-0.6b** | sft | native | 36.4% (−63.6pp) | 20.0% (+20.0pp) | 0.322 | 0.172 (+0.171) | 0.565 (+0.564) | 0.990 (+0.989) |
| **sft-qwen3-1.7b-v1** | sft | native | 24.2% (−66.9pp) | 20.0% (+20.0pp) | 0.366 (+0.301) | 0.206 (+0.112) | 0.610 (+0.585) | 1.000 (+0.942) |
| **sft-qwen3.8-27b-distill-control-v1** | sft | native | 23.5% (−5.6pp) | 40.0% (−4.0pp) | 0.516 (+0.077) | 0.312 (+0.053) | 0.486 (+0.289) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-distill-control-v1@0** | sft | native | 29.8% (+0.7pp) | 36.0% (−8.0pp) | 0.352 (−0.088) | 0.264 (+0.006) | 0.190 (−0.007) | 0.564 (−0.002) |
| **sft-qwen3.8-27b-distill-control-v1@100** | sft | native | 23.2% (−6.0pp) | 28.0% (−16.0pp) | 0.432 (−0.007) | 0.259 (+0.000) | 0.424 (+0.227) | 0.996 (+0.431) |
| **sft-qwen3.8-27b-distill-control-v1@200** | sft | native | 28.1% (−1.0pp) | 28.0% (−16.0pp) | 0.451 (+0.012) | 0.303 (+0.044) | 0.472 (+0.274) | 1.000 (+0.434) |
| **sft-qwen3.8-27b-distill-control-v1@300** | sft | native | 22.8% (−6.3pp) | 36.0% (−8.0pp) | 0.471 (+0.031) | 0.304 (+0.045) | 0.493 (+0.295) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-distill-control-v1@400** | sft | native | 20.9% (−8.3pp) | 36.0% (−8.0pp) | 0.507 (+0.067) | 0.310 (+0.051) | 0.510 (+0.312) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-distill-control-v1@500** | sft | native | 26.2% (−3.0pp) | 44.0% (+0.0pp) | 0.534 (+0.094) | 0.305 (+0.046) | 0.481 (+0.284) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-distill-control-v1@600** | sft | native | 23.8% (−5.3pp) | 40.0% (−4.0pp) | 0.513 (+0.073) | 0.311 (+0.052) | 0.486 (+0.288) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-distill-mix-v1** | sft | native | 10.9% (−18.2pp) | 40.0% (−4.0pp) | 0.613 (+0.173) | 0.214 (−0.045) | 0.635 (+0.438) | 0.995 (+0.430) |
| **sft-qwen3.8-27b-distill-mix-v1@0** | sft | native | 29.8% (+0.7pp) | 36.0% (−8.0pp) | 0.373 (−0.066) | 0.256 (−0.002) | 0.192 (−0.005) | 0.556 (−0.009) |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | sft | native | 15.9% (−13.2pp) | 32.0% (−12.0pp) | 0.558 (+0.118) | 0.231 (−0.028) | 0.620 (+0.423) | 0.993 (+0.428) |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | sft | native | 13.9% (−15.2pp) | 40.0% (−4.0pp) | 0.601 (+0.161) | 0.219 (−0.040) | 0.619 (+0.422) | 0.994 (+0.429) |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | sft | native | 15.2% (−13.9pp) | 36.0% (−8.0pp) | 0.611 (+0.171) | 0.225 (−0.034) | 0.629 (+0.432) | 0.998 (+0.433) |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | sft | native | 13.6% (−15.6pp) | 40.0% (−4.0pp) | 0.596 (+0.157) | 0.217 (−0.042) | 0.635 (+0.437) | 0.998 (+0.433) |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | sft | native | 10.6% (−18.5pp) | 40.0% (−4.0pp) | 0.564 (+0.124) | 0.220 (−0.038) | 0.635 (+0.438) | 0.995 (+0.430) |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | sft | native | 11.9% (−17.2pp) | 40.0% (−4.0pp) | 0.553 (+0.113) | 0.211 (−0.048) | 0.636 (+0.438) | 0.995 (+0.430) |
| **sft-qwen3.8-27b-distill-mix-v1@250** | sft | native | 14.2% (−14.9pp) | 36.0% (−8.0pp) | 0.555 (+0.116) | 0.216 (−0.042) | 0.582 (+0.384) | 0.988 (+0.423) |
| **sft-qwen3.8-27b-distill-mix-v1@500** | sft | native | 16.9% (−12.3pp) | 28.0% (−16.0pp) | 0.501 (+0.062) | 0.220 (−0.039) | 0.597 (+0.400) | 0.995 (+0.430) |
| **sft-qwen3.8-27b-distill-mix-v1@750** | sft | native | 13.9% (−15.2pp) | 40.0% (−4.0pp) | 0.559 (+0.119) | 0.219 (−0.040) | 0.607 (+0.409) | 0.998 (+0.432) |
| **sft-qwen3.8-27b-distill-v1** | sft | native | 16.9% (−12.3pp) | 48.0% (+4.0pp) | 0.561 (+0.122) | 0.326 (+0.067) | 0.309 (+0.112) | 0.995 (+0.430) |
| **sft-qwen3.8-27b-distill-v1@0** | sft | native | 31.8% (+2.6pp) | 36.0% (−8.0pp) | 0.374 (−0.065) | 0.262 (+0.003) | 0.190 (−0.008) | 0.556 (−0.009) |
| **sft-qwen3.8-27b-distill-v1@100** | sft | native | 24.5% (−4.6pp) | 44.0% (+0.0pp) | 0.532 (+0.092) | 0.328 (+0.069) | 0.317 (+0.119) | 0.989 (+0.424) |
| **sft-qwen3.8-27b-distill-v1@200** | sft | native | 21.2% (−7.9pp) | 40.0% (−4.0pp) | 0.566 (+0.126) | 0.319 (+0.060) | 0.313 (+0.115) | 0.992 (+0.426) |
| **sft-qwen3.8-27b-distill-v1@300** | sft | native | 23.2% (−6.0pp) | 48.0% (+4.0pp) | 0.567 (+0.128) | 0.337 (+0.078) | 0.304 (+0.106) | 0.995 (+0.430) |
| **sft-qwen3.8-27b-distill-v1@400** | sft | native | 20.5% (−8.6pp) | 52.0% (+8.0pp) | 0.578 (+0.138) | 0.319 (+0.060) | 0.312 (+0.115) | 0.996 (+0.430) |
| **sft-qwen3.8-27b-distill-v1@500** | sft | native | 18.2% (−10.9pp) | 56.0% (+12.0pp) | 0.604 (+0.165) | 0.328 (+0.070) | 0.307 (+0.110) | 0.996 (+0.431) |
| **sft-qwen3.8-27b-distill-v1@600** | sft | native | 17.9% (−11.3pp) | 48.0% (+4.0pp) | 0.564 (+0.124) | 0.326 (+0.067) | 0.318 (+0.120) | 0.996 (+0.431) |
| **sft-qwen3.8-27b-v1** | sft | native | 9.9% (−19.2pp) | 20.0% (−24.0pp) | 0.424 (−0.016) | 0.218 (−0.040) | 0.641 (+0.444) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@0** | sft | native | 30.5% (+1.3pp) | 32.0% (−12.0pp) | 0.309 (−0.130) | 0.260 (+0.001) | 0.193 (−0.005) | 0.568 (+0.003) |
| **sft-qwen3.8-27b-v1@1000** | sft | native | 14.2% (−14.9pp) | 12.0% (−32.0pp) | 0.304 (−0.135) | 0.213 (−0.046) | 0.617 (+0.420) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@1250** | sft | native | 16.2% (−12.9pp) | 20.0% (−24.0pp) | 0.436 (−0.004) | 0.201 (−0.058) | 0.621 (+0.424) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@1500** | sft | native | 8.6% (−20.5pp) | 20.0% (−24.0pp) | 0.435 (−0.005) | 0.202 (−0.056) | 0.625 (+0.427) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@1750** | sft | native | 12.3% (−16.9pp) | 24.0% (−20.0pp) | 0.429 (−0.011) | 0.207 (−0.052) | 0.620 (+0.423) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@2000** | sft | native | 10.6% (−18.5pp) | 16.0% (−28.0pp) | 0.415 (−0.025) | 0.220 (−0.039) | 0.633 (+0.436) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@2250** | sft | native | 11.3% (−17.9pp) | 20.0% (−24.0pp) | 0.424 (−0.015) | 0.215 (−0.044) | 0.646 (+0.448) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@250** | sft | native | 9.9% (−19.2pp) | 4.0% (−40.0pp) | 0.210 (−0.229) | 0.201 (−0.058) | 0.577 (+0.380) | 0.999 (+0.434) |
| **sft-qwen3.8-27b-v1@500** | sft | native | 12.9% (−16.2pp) | 36.0% (−8.0pp) | 0.485 (+0.045) | 0.204 (−0.055) | 0.599 (+0.402) | 1.000 (+0.435) |
| **sft-qwen3.8-27b-v1@750** | sft | native | 8.6% (−20.5pp) | 40.0% (−4.0pp) | 0.489 (+0.049) | 0.204 (−0.055) | 0.613 (+0.416) | 0.999 (+0.434) |
| **sft-qwen4-35b-a3b-distill-v1** | sft | native | 14.9% (+3.3pp) | 52.0% (+8.0pp) | 0.617 (+0.039) | 0.350 (+0.013) | 0.313 (+0.033) | 0.996 (+0.132) |
| **sft-qwen4-35b-a3b-distill-v1@0** | sft | native | 11.3% (−0.3pp) | 44.0% (+0.0pp) | 0.614 (+0.036) | 0.343 (+0.006) | 0.267 (−0.013) | 0.853 (−0.011) |
| **sft-qwen4-35b-a3b-distill-v1@100** | sft | native | 17.5% (+6.0pp) | 52.0% (+8.0pp) | 0.626 (+0.048) | 0.341 (+0.003) | 0.308 (+0.029) | 0.985 (+0.121) |
| **sft-qwen4-35b-a3b-distill-v1@200** | sft | native | 17.2% (+5.6pp) | 44.0% (+0.0pp) | 0.597 (+0.019) | 0.338 (+0.001) | 0.307 (+0.028) | 0.996 (+0.132) |
| **sft-qwen4-35b-a3b-distill-v1@300** | sft | native | 18.5% (+7.0pp) | 60.0% (+16.0pp) | 0.648 (+0.070) | 0.334 (−0.003) | 0.314 (+0.035) | 0.989 (+0.125) |
| **sft-qwen4-35b-a3b-distill-v1@400** | sft | native | 15.9% (+4.3pp) | 48.0% (+4.0pp) | 0.602 (+0.024) | 0.343 (+0.006) | 0.323 (+0.043) | 0.994 (+0.130) |
| **sft-qwen4-35b-a3b-distill-v1@500** | sft | native | 14.6% (+3.0pp) | 48.0% (+4.0pp) | 0.633 (+0.055) | 0.350 (+0.012) | 0.315 (+0.036) | 0.995 (+0.131) |
| **sft-qwen4-35b-a3b-distill-v1@600** | sft | native | 12.6% (+1.0pp) | 56.0% (+12.0pp) | 0.655 (+0.077) | 0.348 (+0.010) | 0.322 (+0.043) | 0.994 (+0.130) |
| **sft-qwen4-35b-a3b-v1** | sft | native | 11.3% (−0.3pp) | 20.0% (−24.0pp) | 0.444 (−0.134) | 0.222 (−0.115) | 0.632 (+0.352) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@0** | sft | native | 10.9% (−0.7pp) | 48.0% (+4.0pp) | 0.679 (+0.101) | 0.351 (+0.014) | 0.273 (−0.006) | 0.854 (−0.010) |
| **sft-qwen4-35b-a3b-v1@1000** | sft | native | 9.9% (−1.7pp) | 12.0% (−32.0pp) | 0.303 (−0.275) | 0.222 (−0.115) | 0.613 (+0.333) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@1250** | sft | native | 7.0% (−4.6pp) | 16.0% (−28.0pp) | 0.343 (−0.235) | 0.220 (−0.117) | 0.622 (+0.343) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@1500** | sft | native | 8.9% (−2.6pp) | 24.0% (−20.0pp) | 0.418 (−0.160) | 0.223 (−0.114) | 0.621 (+0.342) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@1750** | sft | native | 8.3% (−3.3pp) | 20.0% (−24.0pp) | 0.299 (−0.279) | 0.220 (−0.117) | 0.630 (+0.350) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@2000** | sft | native | 7.0% (−4.6pp) | 24.0% (−20.0pp) | 0.373 (−0.205) | 0.221 (−0.117) | 0.632 (+0.352) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@2250** | sft | native | 8.9% (−2.6pp) | 20.0% (−24.0pp) | 0.346 (−0.232) | 0.221 (−0.116) | 0.633 (+0.353) | 1.000 (+0.136) |
| **sft-qwen4-35b-a3b-v1@250** | sft | native | 9.3% (−2.3pp) | 32.0% (−12.0pp) | 0.437 (−0.140) | 0.214 (−0.124) | 0.593 (+0.313) | 0.998 (+0.135) |
| **sft-qwen4-35b-a3b-v1@500** | sft | native | 10.6% (−1.0pp) | 36.0% (−8.0pp) | 0.477 (−0.101) | 0.220 (−0.117) | 0.606 (+0.326) | 0.999 (+0.136) |
| **sft-qwen4-35b-a3b-v1@750** | sft | native | 8.9% (−2.6pp) | 16.0% (−28.0pp) | 0.339 (−0.239) | 0.216 (−0.121) | 0.620 (+0.341) | 0.999 (+0.135) |
| **deepseek-v4.1-flash** | base | protocol | 10.9% | 44.0% | 0.572 | 0.341 | 0.234 | 0.873 |
| **qwen3-0.6b** | base | protocol | 100.0% | 0.0% | – | 0.000 | 0.001 | 0.001 |
| **qwen3-1.7b** | base | protocol | 91.1% | 0.0% | 0.064 | 0.093 | 0.025 | 0.058 |
| **qwen3-4b** | base | protocol | 74.2% | 4.0% | 0.040 | 0.125 | 0.111 | 0.076 |
| **qwen3-8b** | base | protocol | 61.9% | 12.0% | 0.283 | 0.129 | 0.106 | 0.207 |
| **qwen3.8-27b** | base | protocol | 29.1% | 44.0% | 0.440 | 0.259 | 0.197 | 0.565 |
| **qwen4-35b-a3b** | base | protocol | 11.6% | 44.0% | 0.578 | 0.337 | 0.279 | 0.864 |

## Figures

_Benchmark curves while training and final scores; files in `results/figures/`._

![headline-results](figures/headline-results.png)

![qwen4-sft-vs-distillation](figures/qwen4-sft-vs-distillation.png)

![grpo-qwen4-vs-27b](figures/grpo-qwen4-vs-27b.png)

![qwen3.8-27b-sft-variants](figures/qwen3.8-27b-sft-variants.png)

## t2cb

Text2CAD-Bench public sample: 151 parts x {geo, seq} prompts, L1-L3 (IR only unless GT is supplied)

### Leaderboard

_Rows marked 'published' — Text2CAD-Bench, arXiv 2605.18430, Table 1 (and the dataset card's leaderboard). Published on the full 600-part benchmark with the authors' prompt (5 in-context examples) and up to 3 error-feedback retries. We can only run the public 151-part prompt sample, and only IR until ground truth is obtained from the authors. Scores date from early 2026._

| Model | Stage | Protocol | IR ↓ | IR@1 ↓ | n | Date |
|---|---:|---:|---:|---:|---:|---:|
| **grpo-qwen4-35b-a3b-distill-v1@350** | grpo | native, 3 retr. | 6.0% | 16.2% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | grpo | native, 3 retr. | 6.6% | 17.2% | 302 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@1250** | sft | native, 3 retr. | 7.0% | 11.9% | 302 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2000** | sft | native, 3 retr. | 7.0% | 14.9% | 302 | 2026-12-13 |
| Text2CAD (specialist) | published | see note | 7.0% | – |  |  |
| **grpo-qwen3.8-27b-v1@275** | grpo | native, 3 retr. | 7.3% | 17.2% | 302 | 2026-12-03 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | grpo | native, 3 retr. | 7.3% | 16.9% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1** | grpo | native, 3 retr. | 7.3% | 17.5% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1** | grpo | native, 3 retr. | 7.6% | 15.2% | 302 | 2026-12-03 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | grpo | native, 3 retr. | 7.6% | 18.9% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@125** | grpo | native, 3 retr. | 7.9% | 19.5% | 302 | 2026-12-03 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | grpo | native, 3 retr. | 7.9% | 20.2% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@100** | grpo | native, 3 retr. | 8.3% | 17.9% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1** | grpo | native, 3 retr. | 8.3% | 18.2% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-v1@1750** | sft | native, 3 retr. | 8.3% | 13.6% | 302 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@750** | sft | native, 3 retr. | 8.6% | 14.2% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1500** | sft | native, 3 retr. | 8.6% | 16.6% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@250** | grpo | native, 3 retr. | 8.6% | 20.5% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@150** | grpo | native, 3 retr. | 8.9% | 20.5% | 302 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@750** | sft | native, 3 retr. | 8.9% | 13.2% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | grpo | native, 3 retr. | 8.9% | 19.2% | 302 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@1500** | sft | native, 3 retr. | 8.9% | 14.6% | 302 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2250** | sft | native, 3 retr. | 8.9% | 17.2% | 302 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@250** | sft | native, 3 retr. | 9.3% | 12.9% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@200** | grpo | native, 3 retr. | 9.3% | 20.9% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | grpo | native, 3 retr. | 9.3% | 17.9% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@275** | grpo | native, 3 retr. | 9.6% | 18.2% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-v1@250** | sft | native, 3 retr. | 9.9% | 15.9% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-v1** | sft | native, 3 retr. | 9.9% | 18.9% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@225** | grpo | native, 3 retr. | 9.9% | 19.9% | 302 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1000** | sft | native, 3 retr. | 9.9% | 15.2% | 302 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@2000** | sft | native, 3 retr. | 10.6% | 20.2% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@175** | grpo | native, 3 retr. | 10.6% | 21.2% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@200** | grpo | native, 3 retr. | 10.6% | 22.2% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | sft | native, 3 retr. | 10.6% | 17.2% | 302 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@500** | sft | native, 3 retr. | 10.6% | 15.2% | 302 | 2026-12-13 |
| **deepseek-v4.1-flash** | base | protocol, 3 retr. | 10.9% | 24.8% | 302 | 2026-11-23 |
| **grpo-qwen3.8-27b-v1@75** | grpo | native, 3 retr. | 10.9% | 20.2% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1** | sft | native, 3 retr. | 10.9% | 18.9% | 302 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@0** | sft | native, 3 retr. | 10.9% | 23.5% | 302 | 2026-12-12 |
| **sft-qwen3.8-27b-v1@2250** | sft | native, 3 retr. | 11.3% | 20.2% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@225** | grpo | native, 3 retr. | 11.3% | 23.2% | 302 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@250** | grpo | native, 3 retr. | 11.3% | 19.5% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@0** | sft | native, 3 retr. | 11.3% | 23.5% | 302 | 2026-12-12 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | grpo | native, 3 retr. | 11.3% | 20.9% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | grpo | native, 3 retr. | 11.3% | 21.5% | 302 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1** | sft | native, 3 retr. | 11.3% | 17.5% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@0** | grpo | native, 3 retr. | 11.6% | 20.2% | 302 | 2026-12-03 |
| **qwen4-35b-a3b** | base | protocol, 3 retr. | 11.6% | 25.2% | 302 | 2026-12-09 |
| **grpo-qwen3.8-27b-v1@50** | grpo | native, 3 retr. | 11.9% | 21.9% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@175** | grpo | native, 3 retr. | 11.9% | 22.5% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | sft | native, 3 retr. | 11.9% | 17.9% | 302 | 2026-12-06 |
| **sft-qwen3.8-27b-v1@1750** | sft | native, 3 retr. | 12.3% | 20.9% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@25** | grpo | native, 3 retr. | 12.3% | 20.9% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@150** | grpo | native, 3 retr. | 12.6% | 22.8% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@600** | sft | native, 3 retr. | 12.6% | 23.2% | 302 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@500** | sft | native, 3 retr. | 12.9% | 18.9% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@200** | grpo | native, 3 retr. | 12.9% | 25.2% | 302 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | grpo | native, 3 retr. | 12.9% | 24.5% | 302 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | sft | native, 3 retr. | 13.6% | 21.9% | 302 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | sft | native, 3 retr. | 13.9% | 19.2% | 302 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | sft | native, 3 retr. | 13.9% | 21.5% | 302 | 2026-12-06 |
| **sft-qwen3.8-27b-v1@1000** | sft | native, 3 retr. | 14.2% | 19.5% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@75** | grpo | native, 3 retr. | 14.2% | 25.5% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | sft | native, 3 retr. | 14.2% | 21.9% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@500** | sft | native, 3 retr. | 14.6% | 23.5% | 302 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | grpo | native, 3 retr. | 14.6% | 23.2% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@125** | grpo | native, 3 retr. | 14.9% | 26.5% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1** | sft | native, 3 retr. | 14.9% | 22.5% | 302 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | sft | native, 3 retr. | 15.2% | 20.9% | 302 | 2026-12-06 |
| **grpo-qwen3.8-27b-distill-v1@100** | grpo | native, 3 retr. | 15.6% | 25.8% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | sft | native, 3 retr. | 15.9% | 19.9% | 302 | 2026-12-06 |
| **sft-qwen4-35b-a3b-distill-v1@400** | sft | native, 3 retr. | 15.9% | 25.8% | 302 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@1250** | sft | native, 3 retr. | 16.2% | 24.2% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1** | sft | native, 3 retr. | 16.9% | 28.1% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | sft | native, 3 retr. | 16.9% | 22.5% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@200** | sft | native, 3 retr. | 17.2% | 24.2% | 302 | 2026-12-12 |
| **sft-qwen4-35b-a3b-distill-v1@100** | sft | native, 3 retr. | 17.5% | 22.2% | 302 | 2026-12-12 |
| **sft-qwen3.8-27b-distill-v1@600** | sft | native, 3 retr. | 17.9% | 29.8% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@0** | grpo | native, 3 retr. | 17.9% | 28.5% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@500** | sft | native, 3 retr. | 18.2% | 30.5% | 302 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@25** | grpo | native, 3 retr. | 18.5% | 30.5% | 302 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@300** | sft | native, 3 retr. | 18.5% | 25.5% | 302 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@50** | grpo | native, 3 retr. | 19.5% | 28.1% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@400** | sft | native, 3 retr. | 20.5% | 29.1% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@400** | sft | native, 3 retr. | 20.9% | 37.7% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@200** | sft | native, 3 retr. | 21.2% | 27.2% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@300** | sft | native, 3 retr. | 22.8% | 40.4% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@300** | sft | native, 3 retr. | 23.2% | 31.1% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@100** | sft | native, 3 retr. | 23.2% | 34.8% | 302 | 2026-12-03 |
| **grpo-qwen3-1.7b-v1** | grpo | native, 3 retr. | 23.5% | 26.5% | 302 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-control-v1** | sft | native, 3 retr. | 23.5% | 35.8% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@600** | sft | native, 3 retr. | 23.8% | 36.1% | 302 | 2026-12-03 |
| **sft-qwen3-1.7b-v1** | sft | native, 3 retr. | 24.2% | 26.5% | 302 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-v1@100** | sft | native, 3 retr. | 24.5% | 31.5% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@500** | sft | native, 3 retr. | 26.2% | 37.7% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@200** | sft | native, 3 retr. | 28.1% | 36.4% | 302 | 2026-12-03 |
| **qwen3.8-27b** | base | protocol, 3 retr. | 29.1% | 51.7% | 302 | 2026-11-21 |
| DeepSeek-V3.2 | published | see note | 29.7% | – |  |  |
| **sft-qwen3.8-27b-distill-control-v1@0** | sft | native, 3 retr. | 29.8% | 55.6% | 302 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | sft | native, 3 retr. | 29.8% | 52.6% | 302 | 2026-12-05 |
| **sft-qwen3.8-27b-v1@0** | sft | native, 3 retr. | 30.5% | 57.0% | 302 | 2026-12-03 |
| GPT-5.2 | published | see note | 30.6% | – |  |  |
| **sft-qwen3.8-27b-distill-v1@0** | sft | native, 3 retr. | 31.8% | 56.0% | 302 | 2026-12-03 |
| **pilot-grpo-qwen3-0.6b** | grpo | native, 3 retr. | 34.8% | 34.8% | 302 | 2026-11-15 |
| GLM-4.7 | published | see note | 35.0% | – |  |  |
| **pilot-sft-qwen3-0.6b** | sft | native, 3 retr. | 36.4% | 36.8% | 302 | 2026-11-15 |
| Claude-4.5-Sonnet | published | see note | 41.3% | – |  |  |
| Qwen3-max | published | see note | 43.2% | – |  |  |
| Text2CADQuery (specialist) | published | see note | 51.0% | – |  |  |
| CADFusion (specialist) | published | see note | 60.5% | – |  |  |
| **qwen3-8b** | base | protocol, 3 retr. | 61.9% | 73.5% | 302 | 2026-11-15 |
| **qwen3-4b** | base | protocol, 3 retr. | 74.2% | 84.4% | 302 | 2026-11-15 |
| **qwen3-1.7b** | base | protocol, 3 retr. | 91.1% | 94.0% | 302 | 2026-11-15 |
| **qwen3-0.6b** | base | protocol, 3 retr. | 100.0% | 100.0% | 302 | 2026-11-15 |

### By group — IR

| Model | Protocol | L1/geo | L1/seq | L2/geo | L2/seq | L3/geo | L3/seq |
|---|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 3 retr. | 11.7% | 18.3% | 21.3% | 26.2% | 33.3% | 46.7% |
| **grpo-qwen3.8-27b-distill-v1** | native, 3 retr. | 1.7% | 5.0% | 1.6% | 14.8% | 26.7% | 10.0% |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 3 retr. | 5.0% | 8.3% | 8.2% | 19.7% | 40.0% | 56.7% |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 3 retr. | 3.3% | 8.3% | 6.6% | 23.0% | 36.7% | 36.7% |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 3 retr. | 3.3% | 5.0% | 9.8% | 18.0% | 33.3% | 43.3% |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 3 retr. | 3.3% | 5.0% | 8.2% | 16.4% | 23.3% | 36.7% |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 3 retr. | 3.3% | 5.0% | 4.9% | 14.8% | 20.0% | 43.3% |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 3 retr. | 3.3% | 5.0% | 6.6% | 18.0% | 33.3% | 30.0% |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 3 retr. | 3.3% | 3.3% | 4.9% | 14.8% | 26.7% | 33.3% |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 3 retr. | 3.3% | 8.3% | 9.8% | 27.9% | 36.7% | 50.0% |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 3 retr. | 1.7% | 6.7% | 3.3% | 19.7% | 23.3% | 26.7% |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 3 retr. | 1.7% | 5.0% | 3.3% | 16.4% | 23.3% | 20.0% |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 3 retr. | 3.3% | 10.0% | 11.5% | 26.2% | 43.3% | 50.0% |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 3 retr. | 3.3% | 8.3% | 11.5% | 18.0% | 33.3% | 26.7% |
| **grpo-qwen3.8-27b-v1** | native, 3 retr. | 0.0% | 5.0% | 4.9% | 8.2% | 13.3% | 26.7% |
| **grpo-qwen3.8-27b-v1@0** | native, 3 retr. | 1.7% | 8.3% | 4.9% | 13.1% | 30.0% | 30.0% |
| **grpo-qwen3.8-27b-v1@100** | native, 3 retr. | 1.7% | 3.3% | 4.9% | 11.5% | 20.0% | 20.0% |
| **grpo-qwen3.8-27b-v1@125** | native, 3 retr. | 0.0% | 3.3% | 4.9% | 9.8% | 23.3% | 20.0% |
| **grpo-qwen3.8-27b-v1@150** | native, 3 retr. | 0.0% | 6.7% | 3.3% | 9.8% | 20.0% | 30.0% |
| **grpo-qwen3.8-27b-v1@175** | native, 3 retr. | 0.0% | 5.0% | 1.6% | 11.5% | 26.7% | 43.3% |
| **grpo-qwen3.8-27b-v1@200** | native, 3 retr. | 0.0% | 6.7% | 4.9% | 13.1% | 26.7% | 30.0% |
| **grpo-qwen3.8-27b-v1@225** | native, 3 retr. | 0.0% | 5.0% | 6.6% | 14.8% | 23.3% | 23.3% |
| **grpo-qwen3.8-27b-v1@25** | native, 3 retr. | 1.7% | 6.7% | 3.3% | 16.4% | 36.7% | 30.0% |
| **grpo-qwen3.8-27b-v1@250** | native, 3 retr. | 0.0% | 3.3% | 4.9% | 11.5% | 26.7% | 20.0% |
| **grpo-qwen3.8-27b-v1@275** | native, 3 retr. | 0.0% | 3.3% | 1.6% | 13.1% | 10.0% | 26.7% |
| **grpo-qwen3.8-27b-v1@50** | native, 3 retr. | 1.7% | 8.3% | 0.0% | 18.0% | 36.7% | 26.7% |
| **grpo-qwen3.8-27b-v1@75** | native, 3 retr. | 1.7% | 6.7% | 3.3% | 14.8% | 30.0% | 26.7% |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 3 retr. | 0.0% | 3.3% | 6.6% | 14.8% | 6.7% | 16.7% |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 3 retr. | 6.7% | 8.3% | 6.6% | 23.0% | 20.0% | 36.7% |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 3 retr. | 6.7% | 5.0% | 3.3% | 16.4% | 13.3% | 36.7% |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 3 retr. | 5.0% | 6.7% | 8.2% | 14.8% | 10.0% | 33.3% |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 3 retr. | 1.7% | 5.0% | 4.9% | 19.7% | 16.7% | 13.3% |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 3 retr. | 1.7% | 3.3% | 4.9% | 18.0% | 13.3% | 20.0% |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 3 retr. | 3.3% | 5.0% | 1.6% | 13.1% | 13.3% | 20.0% |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 3 retr. | 1.7% | 3.3% | 3.3% | 8.2% | 13.3% | 13.3% |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 3 retr. | 1.7% | 3.3% | 1.6% | 13.1% | 13.3% | 13.3% |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 3 retr. | 1.7% | 6.7% | 6.6% | 8.2% | 10.0% | 16.7% |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 3 retr. | 8.3% | 6.7% | 1.6% | 18.0% | 30.0% | 30.0% |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 3 retr. | 0.0% | 5.0% | 3.3% | 18.0% | 10.0% | 30.0% |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 3 retr. | 1.7% | 3.3% | 4.9% | 9.8% | 6.7% | 30.0% |
| **pilot-grpo-qwen3-0.6b** | native, 3 retr. | 16.7% | 38.3% | 31.1% | 32.8% | 46.7% | 63.3% |
| **pilot-sft-qwen3-0.6b** | native, 3 retr. | 28.3% | 25.0% | 26.2% | 41.0% | 56.7% | 66.7% |
| **sft-qwen3-1.7b-v1** | native, 3 retr. | 11.7% | 18.3% | 21.3% | 23.0% | 43.3% | 50.0% |
| **sft-qwen3.8-27b-distill-control-v1** | native, 3 retr. | 15.0% | 13.3% | 19.7% | 24.6% | 53.3% | 36.7% |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 3 retr. | 13.3% | 23.3% | 18.0% | 37.7% | 46.7% | 66.7% |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 3 retr. | 13.3% | 16.7% | 11.5% | 19.7% | 60.0% | 50.0% |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 3 retr. | 13.3% | 21.7% | 29.5% | 34.4% | 56.7% | 26.7% |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 3 retr. | 8.3% | 8.3% | 26.2% | 29.5% | 50.0% | 33.3% |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 3 retr. | 10.0% | 11.7% | 18.0% | 23.0% | 40.0% | 43.3% |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 3 retr. | 18.3% | 13.3% | 21.3% | 32.8% | 46.7% | 43.3% |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 3 retr. | 16.7% | 13.3% | 21.3% | 24.6% | 46.7% | 40.0% |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 3 retr. | 1.7% | 6.7% | 4.9% | 11.5% | 20.0% | 40.0% |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 3 retr. | 15.0% | 16.7% | 16.4% | 34.4% | 60.0% | 73.3% |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 3 retr. | 6.7% | 10.0% | 1.6% | 14.8% | 43.3% | 50.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 3 retr. | 5.0% | 11.7% | 8.2% | 13.1% | 23.3% | 40.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 3 retr. | 8.3% | 10.0% | 4.9% | 16.4% | 40.0% | 33.3% |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 3 retr. | 1.7% | 6.7% | 8.2% | 19.7% | 30.0% | 33.3% |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 3 retr. | 3.3% | 10.0% | 4.9% | 9.8% | 20.0% | 30.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 3 retr. | 1.7% | 6.7% | 4.9% | 11.5% | 20.0% | 50.0% |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 3 retr. | 3.3% | 6.7% | 14.8% | 11.5% | 30.0% | 40.0% |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 3 retr. | 5.0% | 10.0% | 9.8% | 14.8% | 40.0% | 50.0% |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 3 retr. | 6.7% | 10.0% | 3.3% | 14.8% | 23.3% | 46.7% |
| **sft-qwen3.8-27b-distill-v1** | native, 3 retr. | 5.0% | 10.0% | 6.6% | 23.0% | 23.3% | 56.7% |
| **sft-qwen3.8-27b-distill-v1@0** | native, 3 retr. | 16.7% | 21.7% | 13.1% | 41.0% | 60.0% | 73.3% |
| **sft-qwen3.8-27b-distill-v1@100** | native, 3 retr. | 8.3% | 13.3% | 14.8% | 24.6% | 53.3% | 70.0% |
| **sft-qwen3.8-27b-distill-v1@200** | native, 3 retr. | 5.0% | 13.3% | 9.8% | 24.6% | 50.0% | 56.7% |
| **sft-qwen3.8-27b-distill-v1@300** | native, 3 retr. | 5.0% | 15.0% | 9.8% | 29.5% | 43.3% | 70.0% |
| **sft-qwen3.8-27b-distill-v1@400** | native, 3 retr. | 3.3% | 10.0% | 8.2% | 26.2% | 46.7% | 63.3% |
| **sft-qwen3.8-27b-distill-v1@500** | native, 3 retr. | 3.3% | 13.3% | 13.1% | 24.6% | 23.3% | 50.0% |
| **sft-qwen3.8-27b-distill-v1@600** | native, 3 retr. | 3.3% | 8.3% | 9.8% | 23.0% | 40.0% | 50.0% |
| **sft-qwen3.8-27b-v1** | native, 3 retr. | 1.7% | 6.7% | 4.9% | 11.5% | 23.3% | 26.7% |
| **sft-qwen3.8-27b-v1@0** | native, 3 retr. | 13.3% | 21.7% | 16.4% | 39.3% | 56.7% | 66.7% |
| **sft-qwen3.8-27b-v1@1000** | native, 3 retr. | 8.3% | 5.0% | 9.8% | 8.2% | 40.0% | 40.0% |
| **sft-qwen3.8-27b-v1@1250** | native, 3 retr. | 1.7% | 3.3% | 9.8% | 18.0% | 43.3% | 53.3% |
| **sft-qwen3.8-27b-v1@1500** | native, 3 retr. | 0.0% | 6.7% | 6.6% | 8.2% | 20.0% | 23.3% |
| **sft-qwen3.8-27b-v1@1750** | native, 3 retr. | 1.7% | 3.3% | 8.2% | 16.4% | 30.0% | 33.3% |
| **sft-qwen3.8-27b-v1@2000** | native, 3 retr. | 1.7% | 6.7% | 4.9% | 13.1% | 23.3% | 30.0% |
| **sft-qwen3.8-27b-v1@2250** | native, 3 retr. | 1.7% | 6.7% | 3.3% | 13.1% | 36.7% | 26.7% |
| **sft-qwen3.8-27b-v1@250** | native, 3 retr. | 3.3% | 3.3% | 4.9% | 13.1% | 26.7% | 23.3% |
| **sft-qwen3.8-27b-v1@500** | native, 3 retr. | 1.7% | 6.7% | 6.6% | 18.0% | 26.7% | 36.7% |
| **sft-qwen3.8-27b-v1@750** | native, 3 retr. | 3.3% | 3.3% | 3.3% | 9.8% | 30.0% | 16.7% |
| **sft-qwen4-35b-a3b-distill-v1** | native, 3 retr. | 5.0% | 10.0% | 6.6% | 26.2% | 20.0% | 33.3% |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 3 retr. | 1.7% | 8.3% | 8.2% | 13.1% | 13.3% | 36.7% |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 3 retr. | 5.0% | 8.3% | 6.6% | 23.0% | 50.0% | 40.0% |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 3 retr. | 6.7% | 6.7% | 8.2% | 23.0% | 36.7% | 46.7% |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 3 retr. | 3.3% | 6.7% | 9.8% | 29.5% | 36.7% | 50.0% |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 3 retr. | 10.0% | 8.3% | 6.6% | 21.3% | 26.7% | 40.0% |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 3 retr. | 5.0% | 6.7% | 4.9% | 19.7% | 26.7% | 46.7% |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 3 retr. | 6.7% | 8.3% | 3.3% | 14.8% | 26.7% | 33.3% |
| **sft-qwen4-35b-a3b-v1** | native, 3 retr. | 1.7% | 0.0% | 11.5% | 9.8% | 33.3% | 33.3% |
| **sft-qwen4-35b-a3b-v1@0** | native, 3 retr. | 0.0% | 8.3% | 8.2% | 11.5% | 16.7% | 36.7% |
| **sft-qwen4-35b-a3b-v1@1000** | native, 3 retr. | 0.0% | 5.0% | 11.5% | 4.9% | 40.0% | 16.7% |
| **sft-qwen4-35b-a3b-v1@1250** | native, 3 retr. | 1.7% | 1.7% | 3.3% | 4.9% | 16.7% | 30.0% |
| **sft-qwen4-35b-a3b-v1@1500** | native, 3 retr. | 1.7% | 1.7% | 4.9% | 4.9% | 30.0% | 33.3% |
| **sft-qwen4-35b-a3b-v1@1750** | native, 3 retr. | 1.7% | 0.0% | 8.2% | 6.6% | 20.0% | 30.0% |
| **sft-qwen4-35b-a3b-v1@2000** | native, 3 retr. | 0.0% | 1.7% | 4.9% | 4.9% | 16.7% | 30.0% |
| **sft-qwen4-35b-a3b-v1@2250** | native, 3 retr. | 1.7% | 1.7% | 4.9% | 9.8% | 33.3% | 20.0% |
| **sft-qwen4-35b-a3b-v1@250** | native, 3 retr. | 0.0% | 0.0% | 6.6% | 4.9% | 33.3% | 36.7% |
| **sft-qwen4-35b-a3b-v1@500** | native, 3 retr. | 3.3% | 1.7% | 9.8% | 8.2% | 26.7% | 33.3% |
| **sft-qwen4-35b-a3b-v1@750** | native, 3 retr. | 5.0% | 1.7% | 6.6% | 4.9% | 16.7% | 36.7% |
| **deepseek-v4.1-flash** | protocol, 3 retr. | 0.0% | 8.3% | 4.9% | 13.1% | 20.0% | 36.7% |
| **qwen3-0.6b** | protocol, 3 retr. | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| **qwen3-1.7b** | protocol, 3 retr. | 85.0% | 85.0% | 86.9% | 98.4% | 100.0% | 100.0% |
| **qwen3-4b** | protocol, 3 retr. | 60.0% | 56.7% | 80.3% | 83.6% | 86.7% | 93.3% |
| **qwen3-8b** | protocol, 3 retr. | 40.0% | 43.3% | 68.9% | 68.9% | 76.7% | 100.0% |
| **qwen3.8-27b** | protocol, 3 retr. | 15.0% | 21.7% | 16.4% | 32.8% | 53.3% | 66.7% |
| **qwen4-35b-a3b** | protocol, 3 retr. | 1.7% | 10.0% | 6.6% | 23.0% | 10.0% | 23.3% |
| GPT-5.2 | published | 11.1% | 19.5% | 20.0% | 31.6% | 68.0% | 74.0% |
| Claude-4.5-Sonnet | published | 20.3% | 25.3% | 43.7% | 53.5% | 70.0% | 75.0% |
| Qwen3-max | published | 21.4% | 30.1% | 33.4% | 49.1% | 92.0% | 93.0% |
| Text2CADQuery (specialist) | published | 44.0% | – | 67.0% | – | 80.0% | – |

### Why outputs were invalid (after retries)

| Model | Protocol | bad_result_type | crash | degenerate | no_result | no_solid | runtime_error | syntax_error | timeout |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 2.6% | 20.5% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.7% | 0.0% | 6.3% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 1.7% | 0.3% | 15.6% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 2.3% | 0.7% | 11.9% | 0.3% | 0.3% |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 0.7% | 12.9% | 0.0% | 0.7% |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.3% | 0.3% | 9.6% | 0.3% | 0.7% |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 3 retr. | 0.3% | 0.0% | 0.7% | 1.7% | 1.3% | 7.3% | 0.3% | 0.3% |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.0% | 0.3% | 9.9% | 0.3% | 1.0% |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 2.6% | 0.3% | 8.3% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 3 retr. | 0.0% | 0.3% | 0.0% | 0.7% | 1.0% | 15.9% | 0.3% | 0.3% |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 2.6% | 0.3% | 7.9% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 1.3% | 0.0% | 7.9% | 0.0% | 0.3% |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.7% | 1.3% | 15.9% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 1.7% | 0.7% | 11.9% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 7.0% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-v1@0** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 9.9% | 1.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@100** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 0.7% | 7.0% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-v1@125** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.3% | 7.3% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@150** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.7% | 7.6% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-v1@175** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.7% | 9.3% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-v1@200** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 1.0% | 8.9% | 0.3% | 0.0% |
| **grpo-qwen3.8-27b-v1@225** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 1.0% | 8.6% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@25** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.3% | 9.9% | 1.7% | 0.0% |
| **grpo-qwen3.8-27b-v1@250** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 1.3% | 7.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@275** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.3% | 6.6% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@50** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 10.3% | 1.3% | 0.0% |
| **grpo-qwen3.8-27b-v1@75** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.3% | 0.0% | 8.9% | 1.3% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 0.0% | 0.3% | 5.3% | 0.0% | 0.7% |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 13.2% | 0.3% | 0.3% |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 9.9% | 0.0% | 1.0% |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.3% | 9.6% | 0.0% | 1.0% |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 8.9% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.9% | 0.0% | 1.0% |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 7.0% | 0.0% | 0.7% |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 4.6% | 0.0% | 0.7% |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 5.6% | 0.0% | 0.3% |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 6.0% | 0.0% | 0.3% |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.0% | 0.7% | 11.3% | 0.0% | 0.3% |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 1.0% | 6.6% | 0.0% | 1.3% |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 6.3% | 0.0% | 0.3% |
| **pilot-grpo-qwen3-0.6b** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.0% | 2.3% | 28.5% | 2.6% | 0.0% |
| **pilot-sft-qwen3-0.6b** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.7% | 2.0% | 26.2% | 7.0% | 0.0% |
| **sft-qwen3-1.7b-v1** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 2.0% | 19.2% | 2.6% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1** | native, 3 retr. | 0.0% | 0.3% | 0.3% | 0.7% | 0.7% | 19.9% | 1.3% | 0.3% |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 3 retr. | 0.0% | 0.0% | 1.7% | 0.7% | 0.7% | 24.5% | 2.3% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.3% | 0.0% | 20.9% | 1.7% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 3 retr. | 0.0% | 0.0% | 1.3% | 0.0% | 1.3% | 22.5% | 3.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 19.9% | 2.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 3 retr. | 0.0% | 0.3% | 0.7% | 0.0% | 1.0% | 16.6% | 2.0% | 0.3% |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 1.3% | 22.8% | 1.3% | 0.3% |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 3 retr. | 0.0% | 0.3% | 0.3% | 0.3% | 1.0% | 20.2% | 1.3% | 0.3% |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.7% | 0.3% | 7.6% | 1.7% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 1.0% | 1.0% | 24.8% | 1.7% | 0.3% |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 2.6% | 0.7% | 10.6% | 1.3% | 0.3% |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 1.7% | 11.3% | 0.7% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 2.3% | 1.3% | 10.9% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 1.3% | 10.9% | 0.7% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 0.3% | 8.6% | 1.3% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.0% | 0.7% | 8.6% | 1.3% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.3% | 1.0% | 10.6% | 1.7% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.3% | 14.2% | 2.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 1.0% | 1.0% | 9.9% | 1.7% | 0.0% |
| **sft-qwen3.8-27b-distill-v1** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 16.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@0** | native, 3 retr. | 0.0% | 0.0% | 1.3% | 0.7% | 0.7% | 26.5% | 2.6% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@100** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 0.7% | 1.3% | 20.2% | 0.7% | 0.7% |
| **sft-qwen3.8-27b-distill-v1@200** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 1.0% | 1.0% | 17.2% | 1.0% | 0.3% |
| **sft-qwen3.8-27b-distill-v1@300** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 2.3% | 0.3% | 18.9% | 0.7% | 0.3% |
| **sft-qwen3.8-27b-distill-v1@400** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 1.0% | 0.3% | 17.5% | 0.7% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 1.7% | 1.3% | 13.9% | 1.0% | 0.3% |
| **sft-qwen3.8-27b-distill-v1@600** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.7% | 0.0% | 15.9% | 0.3% | 0.7% |
| **sft-qwen3.8-27b-v1** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 0.3% | 8.3% | 0.7% | 0.0% |
| **sft-qwen3.8-27b-v1@0** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.7% | 2.0% | 25.5% | 1.7% | 0.0% |
| **sft-qwen3.8-27b-v1@1000** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 1.0% | 9.3% | 3.3% | 0.0% |
| **sft-qwen3.8-27b-v1@1250** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 0.3% | 1.7% | 12.3% | 1.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1500** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 0.0% | 0.7% | 6.0% | 1.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1750** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.0% | 0.3% | 10.3% | 1.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2000** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 0.3% | 8.9% | 1.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2250** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 9.6% | 1.0% | 0.0% |
| **sft-qwen3.8-27b-v1@250** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.3% | 1.0% | 6.0% | 2.0% | 0.3% |
| **sft-qwen3.8-27b-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.3% | 0.7% | 9.3% | 2.3% | 0.0% |
| **sft-qwen3.8-27b-v1@750** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.6% | 1.7% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.7% | 0.7% | 12.9% | 0.3% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 3 retr. | 0.0% | 0.0% | 1.3% | 0.3% | 0.0% | 8.6% | 0.7% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 3.0% | 0.7% | 13.2% | 0.3% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.7% | 0.7% | 14.9% | 0.3% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 1.3% | 0.3% | 14.9% | 1.0% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.0% | 1.3% | 12.9% | 0.0% | 1.3% |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 1.0% | 12.6% | 0.3% | 0.3% |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 0.3% | 11.3% | 0.0% | 0.7% |
| **sft-qwen4-35b-a3b-v1** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 0.3% | 0.7% | 7.9% | 1.3% | 0.0% |
| **sft-qwen4-35b-a3b-v1@0** | native, 3 retr. | 0.0% | 0.3% | 1.0% | 0.3% | 0.3% | 7.9% | 0.3% | 0.7% |
| **sft-qwen4-35b-a3b-v1@1000** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 7.9% | 1.7% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1250** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.3% | 0.3% | 5.3% | 0.3% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1500** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.3% | 1.3% | 5.6% | 1.3% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1750** | native, 3 retr. | 0.0% | 0.0% | 1.0% | 0.0% | 1.7% | 5.3% | 0.3% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2000** | native, 3 retr. | 0.0% | 0.0% | 1.3% | 0.0% | 0.3% | 5.0% | 0.3% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2250** | native, 3 retr. | 0.0% | 0.0% | 0.3% | 0.3% | 0.3% | 7.0% | 1.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@250** | native, 3 retr. | 0.0% | 0.0% | 0.0% | 0.3% | 0.3% | 6.6% | 2.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@500** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.3% | 1.3% | 6.0% | 2.3% | 0.0% |
| **sft-qwen4-35b-a3b-v1@750** | native, 3 retr. | 0.0% | 0.0% | 0.7% | 0.3% | 1.0% | 5.0% | 2.0% | 0.0% |
| **deepseek-v4.1-flash** | protocol, 3 retr. | 0.0% | 0.3% | 0.7% | 0.0% | 0.3% | 8.9% | 0.0% | 0.7% |
| **qwen3-0.6b** | protocol, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 77.5% | 22.5% | 0.0% |
| **qwen3-1.7b** | protocol, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 72.2% | 18.9% | 0.0% |
| **qwen3-4b** | protocol, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 64.6% | 9.3% | 0.0% |
| **qwen3-8b** | protocol, 3 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 51.3% | 10.6% | 0.0% |
| **qwen3.8-27b** | protocol, 3 retr. | 0.0% | 0.0% | 0.7% | 0.7% | 0.7% | 25.5% | 1.7% | 0.0% |
| **qwen4-35b-a3b** | protocol, 3 retr. | 0.0% | 0.3% | 1.3% | 0.0% | 1.0% | 8.6% | 0.0% | 0.3% |

## cqe

CadQueryEval: 25 mm-scale parts, pass/fail on six geometric checks; frontier leaderboard available

### Leaderboard

_Rows marked 'published' — CadQueryEval leaderboard (drwahl/cadqueryeval), recomputed from the per-attempt table shipped with the dataset. Same tasks and prompt as our 'protocol' runs; our scorer re-implements the official checks without open3d and agrees with the published verdicts on a validation sample (`t2c bench validate-cqe`). Rows are loaded automatically from the dataset. Showing the top 10 and the Qwen-family entries of 91 published models._

| Model | Stage | Protocol | Pass ↑ | IR ↓ | IR@1 ↓ | IoU_all ↑ | IoU (valid) ↑ | CD×10³ ↓ | dim err ↓ | n | Date |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| claude-opus-5.5 | published | see note | 100.0% | 0.0% | – | – | – | – | – |  | 2026-09-22 |
| gpt-5.6-sol-pro | published | see note | 100.0% | 0.0% | – | – | – | – | – |  | 2026-07-09 |
| gpt-6-astra | published | see note | 100.0% | 0.0% | – | – | – | – | – |  | 2026-09-04 |
| gpt-6-sol | published | see note | 100.0% | 0.0% | – | – | – | – | – |  | 2026-09-22 |
| gemini-3.8-flash | published | see note | 96.0% | 0.0% | – | – | – | – | – |  | 2026-09-02 |
| gpt-6-luna | published | see note | 96.0% | 0.0% | – | – | – | – | – |  | 2026-09-22 |
| glm-5.3-flash | published | see note | 92.0% | 8.0% | – | – | – | – | – |  | 2026-08-28 |
| gemini-3.1-pro-preview | published | see note | 88.0% | 0.0% | – | – | – | – | – |  | 2026-02-20 |
| gpt-5.6-luna | published | see note | 88.0% | 8.0% | – | – | – | – | – |  | 2026-07-09 |
| gpt-5.6-luna-pro | published | see note | 88.0% | 8.0% | – | – | – | – | – |  | 2026-07-09 |
| qwen3.8-max | published | see note | 88.0% | 4.0% | – | – | – | – | – |  | 2026-08-03 |
| qwen3.7-max | published | see note | 80.0% | 12.0% | – | – | – | – | – |  | 2026-05-22 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | grpo | native, 0 retr. | 68.0% | 8.0% | 8.0% | 0.755 | 0.821 | 42.226 | 0.000 | 25 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@300** | sft | native, 0 retr. | 60.0% | 12.0% | 12.0% | 0.648 | 0.737 | 67.701 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@200** | grpo | native, 0 retr. | 60.0% | 12.0% | 12.0% | 0.668 | 0.760 | 57.020 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | grpo | native, 0 retr. | 60.0% | 4.0% | 4.0% | 0.634 | 0.660 | 67.074 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | grpo | native, 0 retr. | 60.0% | 8.0% | 8.0% | 0.633 | 0.688 | 67.910 | 0.000 | 25 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@500** | sft | native, 0 retr. | 56.0% | 16.0% | 16.0% | 0.604 | 0.720 | 84.897 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen4-35b-a3b-distill-v1@600** | sft | native, 0 retr. | 56.0% | 16.0% | 16.0% | 0.655 | 0.780 | 59.519 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | grpo | native, 0 retr. | 56.0% | 8.0% | 8.0% | 0.691 | 0.751 | 54.430 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | grpo | native, 0 retr. | 56.0% | 8.0% | 8.0% | 0.656 | 0.713 | 70.925 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@350** | grpo | native, 0 retr. | 56.0% | 12.0% | 12.0% | 0.604 | 0.686 | 68.748 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | grpo | native, 0 retr. | 56.0% | 8.0% | 8.0% | 0.622 | 0.676 | 61.588 | 0.000 | 25 | 2026-12-13 |
| qwen3.7-plus | published | see note | 56.0% | 24.0% | – | – | – | – | – |  | 2026-06-03 |
| **sft-qwen3.8-27b-distill-v1@400** | sft | native, 0 retr. | 52.0% | 16.0% | 16.0% | 0.578 | 0.688 | 78.435 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@25** | grpo | native, 0 retr. | 52.0% | 20.0% | 20.0% | 0.562 | 0.702 | 76.437 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@50** | grpo | native, 0 retr. | 52.0% | 12.0% | 12.0% | 0.633 | 0.720 | 67.095 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@250** | grpo | native, 0 retr. | 52.0% | 12.0% | 12.0% | 0.613 | 0.697 | 89.177 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1** | grpo | native, 0 retr. | 52.0% | 12.0% | 12.0% | 0.636 | 0.723 | 71.859 | 0.000 | 25 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@100** | sft | native, 0 retr. | 52.0% | 20.0% | 20.0% | 0.626 | 0.782 | 61.412 | 0.000 | 25 | 2026-12-12 |
| **sft-qwen4-35b-a3b-distill-v1** | sft | native, 0 retr. | 52.0% | 12.0% | 12.0% | 0.617 | 0.701 | 69.380 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | grpo | native, 0 retr. | 52.0% | 12.0% | 12.0% | 0.643 | 0.731 | 61.876 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | grpo | native, 0 retr. | 52.0% | 8.0% | 8.0% | 0.655 | 0.712 | 63.427 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | grpo | native, 0 retr. | 52.0% | 8.0% | 8.0% | 0.599 | 0.651 | 70.451 | 0.000 | 25 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@300** | sft | native, 0 retr. | 48.0% | 20.0% | 20.0% | 0.567 | 0.709 | 75.113 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@600** | sft | native, 0 retr. | 48.0% | 24.0% | 24.0% | 0.564 | 0.742 | 67.823 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1** | sft | native, 0 retr. | 48.0% | 24.0% | 24.0% | 0.561 | 0.739 | 68.403 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@0** | grpo | native, 0 retr. | 48.0% | 24.0% | 24.0% | 0.564 | 0.742 | 67.823 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@225** | grpo | native, 0 retr. | 48.0% | 8.0% | 8.0% | 0.655 | 0.712 | 72.668 | 0.000 | 25 | 2026-12-05 |
| **sft-qwen4-35b-a3b-v1@0** | sft | native, 0 retr. | 48.0% | 16.0% | 16.0% | 0.679 | 0.808 | 43.742 | 0.000 | 25 | 2026-12-12 |
| **sft-qwen4-35b-a3b-distill-v1@400** | sft | native, 0 retr. | 48.0% | 20.0% | 20.0% | 0.602 | 0.752 | 58.881 | 0.000 | 25 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@500** | sft | native, 0 retr. | 48.0% | 16.0% | 16.0% | 0.633 | 0.753 | 51.634 | 0.000 | 25 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1** | grpo | native, 0 retr. | 48.0% | 16.0% | 16.0% | 0.592 | 0.704 | 60.825 | 0.000 | 25 | 2026-12-13 |
| qwen3.8-flash | published | see note | 48.0% | 24.0% | – | – | – | – | – |  | 2026-08-28 |
| **qwen3.8-27b** | base | protocol, 0 retr. | 44.0% | 40.0% | 40.0% | 0.440 | 0.733 | 98.345 | 0.000 | 25 | 2026-11-21 |
| **deepseek-v4.1-flash** | base | protocol, 0 retr. | 44.0% | 32.0% | 32.0% | 0.572 | 0.841 | 46.760 | 0.000 | 25 | 2026-11-23 |
| **sft-qwen3.8-27b-distill-v1@100** | sft | native, 0 retr. | 44.0% | 28.0% | 28.0% | 0.532 | 0.739 | 73.625 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@500** | sft | native, 0 retr. | 44.0% | 28.0% | 28.0% | 0.534 | 0.741 | 62.023 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@100** | grpo | native, 0 retr. | 44.0% | 20.0% | 20.0% | 0.607 | 0.759 | 54.979 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@125** | grpo | native, 0 retr. | 44.0% | 24.0% | 24.0% | 0.588 | 0.774 | 52.581 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@275** | grpo | native, 0 retr. | 44.0% | 20.0% | 20.0% | 0.645 | 0.806 | 46.162 | 0.000 | 25 | 2026-12-05 |
| **qwen4-35b-a3b** | base | protocol, 0 retr. | 44.0% | 28.0% | 28.0% | 0.578 | 0.803 | 57.295 | 0.000 | 25 | 2026-12-09 |
| **sft-qwen4-35b-a3b-distill-v1@0** | sft | native, 0 retr. | 44.0% | 20.0% | 20.0% | 0.614 | 0.767 | 59.790 | 0.000 | 25 | 2026-12-12 |
| **sft-qwen4-35b-a3b-distill-v1@200** | sft | native, 0 retr. | 44.0% | 24.0% | 24.0% | 0.597 | 0.786 | 51.719 | 0.000 | 25 | 2026-12-12 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | grpo | native, 0 retr. | 44.0% | 20.0% | 20.0% | 0.590 | 0.737 | 54.150 | 0.000 | 25 | 2026-12-13 |
| qwen3.6-plus | published | see note | 44.0% | 36.0% | – | – | – | – | – |  | 2026-04-23 |
| **sft-qwen3.8-27b-distill-v1@200** | sft | native, 0 retr. | 40.0% | 16.0% | 16.0% | 0.566 | 0.673 | 89.432 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@600** | sft | native, 0 retr. | 40.0% | 20.0% | 20.0% | 0.513 | 0.641 | 105.412 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@750** | sft | native, 0 retr. | 40.0% | 16.0% | 16.0% | 0.489 | 0.582 | 123.891 | 0.029 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1** | sft | native, 0 retr. | 40.0% | 24.0% | 24.0% | 0.516 | 0.679 | 74.215 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@75** | grpo | native, 0 retr. | 40.0% | 20.0% | 20.0% | 0.598 | 0.748 | 59.974 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@175** | grpo | native, 0 retr. | 40.0% | 20.0% | 20.0% | 0.581 | 0.727 | 66.123 | 0.000 | 25 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | sft | native, 0 retr. | 40.0% | 12.0% | 12.0% | 0.559 | 0.635 | 86.948 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | sft | native, 0 retr. | 40.0% | 24.0% | 24.0% | 0.601 | 0.791 | 74.871 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | sft | native, 0 retr. | 40.0% | 16.0% | 16.0% | 0.596 | 0.710 | 79.712 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | sft | native, 0 retr. | 40.0% | 16.0% | 16.0% | 0.564 | 0.671 | 97.483 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | sft | native, 0 retr. | 40.0% | 24.0% | 24.0% | 0.553 | 0.727 | 80.404 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1** | sft | native, 0 retr. | 40.0% | 20.0% | 20.0% | 0.613 | 0.766 | 53.370 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-v1@0** | sft | native, 0 retr. | 36.0% | 44.0% | 44.0% | 0.374 | 0.668 | 74.759 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@0** | sft | native, 0 retr. | 36.0% | 48.0% | 48.0% | 0.352 | 0.676 | 75.103 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@500** | sft | native, 0 retr. | 36.0% | 12.0% | 12.0% | 0.485 | 0.551 | 130.311 | 0.037 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@300** | sft | native, 0 retr. | 36.0% | 36.0% | 36.0% | 0.471 | 0.736 | 58.458 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@400** | sft | native, 0 retr. | 36.0% | 28.0% | 28.0% | 0.507 | 0.704 | 65.728 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1** | grpo | native, 0 retr. | 36.0% | 12.0% | 12.0% | 0.482 | 0.548 | 131.268 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | sft | native, 0 retr. | 36.0% | 48.0% | 48.0% | 0.373 | 0.718 | 66.492 | 0.000 | 25 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | sft | native, 0 retr. | 36.0% | 8.0% | 8.0% | 0.555 | 0.604 | 114.702 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@150** | grpo | native, 0 retr. | 36.0% | 16.0% | 16.0% | 0.615 | 0.732 | 66.295 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@200** | grpo | native, 0 retr. | 36.0% | 16.0% | 16.0% | 0.612 | 0.729 | 65.997 | 0.000 | 25 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | sft | native, 0 retr. | 36.0% | 12.0% | 12.0% | 0.611 | 0.694 | 76.241 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@500** | sft | native, 0 retr. | 36.0% | 16.0% | 16.0% | 0.477 | 0.568 | 124.289 | 0.000 | 25 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@0** | sft | native, 0 retr. | 32.0% | 56.0% | 56.0% | 0.309 | 0.703 | 74.421 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@275** | grpo | native, 0 retr. | 32.0% | 16.0% | 16.0% | 0.528 | 0.629 | 93.537 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | sft | native, 0 retr. | 32.0% | 12.0% | 12.0% | 0.558 | 0.634 | 84.702 | 0.000 | 25 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@250** | sft | native, 0 retr. | 32.0% | 24.0% | 24.0% | 0.437 | 0.576 | 117.597 | 0.000 | 25 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-control-v1@100** | sft | native, 0 retr. | 28.0% | 24.0% | 24.0% | 0.432 | 0.569 | 126.041 | 0.074 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@200** | sft | native, 0 retr. | 28.0% | 32.0% | 32.0% | 0.451 | 0.664 | 69.363 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@250** | grpo | native, 0 retr. | 28.0% | 12.0% | 12.0% | 0.497 | 0.564 | 85.689 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | sft | native, 0 retr. | 28.0% | 24.0% | 24.0% | 0.501 | 0.660 | 94.745 | 0.000 | 25 | 2026-12-05 |
| **grpo-qwen3-1.7b-v1** | grpo | native, 0 retr. | 24.0% | 36.0% | 36.0% | 0.425 | 0.664 | 84.472 | 0.000 | 25 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@1750** | sft | native, 0 retr. | 24.0% | 12.0% | 12.0% | 0.429 | 0.487 | 164.497 | 0.001 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@100** | grpo | native, 0 retr. | 24.0% | 20.0% | 20.0% | 0.430 | 0.538 | 152.701 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@125** | grpo | native, 0 retr. | 24.0% | 16.0% | 16.0% | 0.436 | 0.519 | 136.054 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@150** | grpo | native, 0 retr. | 24.0% | 8.0% | 8.0% | 0.539 | 0.586 | 100.961 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@225** | grpo | native, 0 retr. | 24.0% | 12.0% | 12.0% | 0.448 | 0.510 | 133.471 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1500** | sft | native, 0 retr. | 24.0% | 16.0% | 16.0% | 0.418 | 0.498 | 135.118 | 0.297 | 25 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2000** | sft | native, 0 retr. | 24.0% | 24.0% | 24.0% | 0.373 | 0.491 | 127.085 | 0.241 | 25 | 2026-12-13 |
| **pilot-sft-qwen3-0.6b** | sft | native, 0 retr. | 20.0% | 24.0% | 24.0% | 0.322 | 0.423 | 184.112 | 0.098 | 25 | 2026-11-15 |
| **sft-qwen3-1.7b-v1** | sft | native, 0 retr. | 20.0% | 36.0% | 36.0% | 0.366 | 0.571 | 116.348 | 0.048 | 25 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@1250** | sft | native, 0 retr. | 20.0% | 16.0% | 16.0% | 0.436 | 0.519 | 143.263 | 0.135 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1500** | sft | native, 0 retr. | 20.0% | 12.0% | 12.0% | 0.435 | 0.494 | 108.798 | 0.179 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@2250** | sft | native, 0 retr. | 20.0% | 20.0% | 20.0% | 0.424 | 0.530 | 144.978 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen3.8-27b-v1** | sft | native, 0 retr. | 20.0% | 20.0% | 20.0% | 0.424 | 0.530 | 146.772 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@0** | grpo | native, 0 retr. | 20.0% | 20.0% | 20.0% | 0.424 | 0.530 | 144.978 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@25** | grpo | native, 0 retr. | 20.0% | 16.0% | 16.0% | 0.452 | 0.538 | 141.301 | 0.000 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@50** | grpo | native, 0 retr. | 20.0% | 20.0% | 20.0% | 0.352 | 0.440 | 173.330 | 0.069 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@75** | grpo | native, 0 retr. | 20.0% | 20.0% | 20.0% | 0.366 | 0.458 | 178.823 | 0.082 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@200** | grpo | native, 0 retr. | 20.0% | 16.0% | 16.0% | 0.438 | 0.522 | 117.201 | 0.025 | 25 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1750** | sft | native, 0 retr. | 20.0% | 12.0% | 12.0% | 0.299 | 0.340 | 185.596 | 0.367 | 25 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2250** | sft | native, 0 retr. | 20.0% | 36.0% | 36.0% | 0.346 | 0.540 | 112.751 | 0.170 | 25 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1** | sft | native, 0 retr. | 20.0% | 20.0% | 20.0% | 0.444 | 0.555 | 105.567 | 0.170 | 25 | 2026-12-13 |
| qwen3.7-flash | published | see note | 20.0% | 76.0% | – | – | – | – | – |  | 2026-07-29 |
| **sft-qwen3.8-27b-v1@2000** | sft | native, 0 retr. | 16.0% | 16.0% | 16.0% | 0.415 | 0.494 | 159.524 | 0.002 | 25 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@175** | grpo | native, 0 retr. | 16.0% | 24.0% | 24.0% | 0.450 | 0.593 | 104.526 | 0.000 | 25 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@750** | sft | native, 0 retr. | 16.0% | 12.0% | 12.0% | 0.339 | 0.385 | 177.562 | 0.264 | 25 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@1250** | sft | native, 0 retr. | 16.0% | 20.0% | 20.0% | 0.343 | 0.428 | 172.386 | 0.266 | 25 | 2026-12-13 |
| **qwen3-8b** | base | protocol, 0 retr. | 12.0% | 52.0% | 52.0% | 0.283 | 0.590 | 132.339 | 0.000 | 25 | 2026-11-15 |
| **pilot-grpo-qwen3-0.6b** | grpo | native, 0 retr. | 12.0% | 36.0% | 36.0% | 0.268 | 0.419 | 180.863 | 0.377 | 25 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@1000** | sft | native, 0 retr. | 12.0% | 8.0% | 8.0% | 0.304 | 0.331 | 197.331 | 0.595 | 25 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1000** | sft | native, 0 retr. | 12.0% | 16.0% | 16.0% | 0.303 | 0.360 | 177.019 | 0.462 | 25 | 2026-12-13 |
| **qwen3-4b** | base | protocol, 0 retr. | 4.0% | 96.0% | 96.0% | 0.040 | 0.999 | 7.459 | 0.000 | 25 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@250** | sft | native, 0 retr. | 4.0% | 16.0% | 16.0% | 0.210 | 0.250 | 247.067 | 0.521 | 25 | 2026-12-03 |
| **qwen3-1.7b** | base | protocol, 0 retr. | 0.0% | 92.0% | 92.0% | 0.064 | 0.804 | 30.875 | 0.058 | 25 | 2026-11-15 |
| **qwen3-0.6b** | base | protocol, 0 retr. | 0.0% | 100.0% | 100.0% | – | – | – | – | 25 | 2026-11-15 |

### Why outputs were invalid (after retries)

| Model | Protocol | degenerate | no_output_file | no_result | no_solid | runtime_error | syntax_error |
|---|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 36.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 16.0% | 4.0% |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 4.0% |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **grpo-qwen3.8-27b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@0** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@125** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@175** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@225** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@25** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@275** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@75** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 4.0% | 12.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 4.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 4.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 4.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 4.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 4.0% | 0.0% |
| **pilot-grpo-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 36.0% | 0.0% |
| **pilot-sft-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **sft-qwen3-1.7b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 36.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 44.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 32.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 32.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 28.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 40.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 4.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 4.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 40.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@300** | native, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@400** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@600** | native, 0 retr. | 0.0% | 0.0% | 4.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-v1** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen3.8-27b-v1@0** | native, 0 retr. | 4.0% | 0.0% | 4.0% | 0.0% | 48.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1500** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 4.0% | 4.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen3.8-27b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen3.8-27b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen3.8-27b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 4.0% | 12.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@0** | native, 0 retr. | 4.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 36.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 24.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 16.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 0.0% |
| **deepseek-v4.1-flash** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 32.0% | 0.0% |
| **qwen3-0.6b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 60.0% | 40.0% |
| **qwen3-1.7b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 80.0% | 12.0% |
| **qwen3-4b** | protocol, 0 retr. | 0.0% | 4.0% | 0.0% | 0.0% | 92.0% | 0.0% |
| **qwen3-8b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 48.0% | 4.0% |
| **qwen3.8-27b** | protocol, 0 retr. | 4.0% | 4.0% | 0.0% | 0.0% | 32.0% | 0.0% |
| **qwen4-35b-a3b** | protocol, 0 retr. | 8.0% | 0.0% | 0.0% | 0.0% | 20.0% | 0.0% |

## cadprompt

CADPrompt: 200 DeepCAD objects, human-written prompts ('measured' = with dimensions, 'abstract' = without)

### Leaderboard

_Rows marked 'published' — CADPrompt / CADCodeVerify, arXiv 2410.05340 (ICLR 2025), Table 2, single-shot 'Generated' rows. Only the compile rate is comparable (reported here as IR = 1 - compile rate). The paper's geometric metrics use ICP alignment, 1000 points and medians, so they are not listed. 2024-era models._

| Model | Stage | Protocol | IR ↓ | IR@1 ↓ | IoU_all ↑ | IoU (valid) ↑ | CD×10³ ↓ | dim err ↓ | n | Date |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen4-35b-a3b-distill-v1@200** | grpo | native, 0 retr. | 4.7% | 4.7% | 0.356 | 0.373 | 178.253 | 1.564 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | grpo | native, 0 retr. | 5.0% | 5.0% | 0.355 | 0.374 | 177.463 | 1.600 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | grpo | native, 0 retr. | 4.0% | 4.0% | 0.355 | 0.370 | 181.010 | 1.718 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | grpo | native, 0 retr. | 1.2% | 1.2% | 0.353 | 0.357 | 182.333 | 1.894 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | grpo | native, 0 retr. | 1.7% | 1.7% | 0.352 | 0.358 | 181.107 | 1.762 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@0** | sft | native, 0 retr. | 8.0% | 8.0% | 0.351 | 0.382 | 174.973 | 2.243 | 400 | 2026-12-12 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | grpo | native, 0 retr. | 2.5% | 2.5% | 0.351 | 0.360 | 180.937 | 1.713 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1** | sft | native, 0 retr. | 7.8% | 7.8% | 0.350 | 0.379 | 177.324 | 1.349 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@500** | sft | native, 0 retr. | 8.3% | 8.3% | 0.350 | 0.381 | 178.572 | 1.362 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@600** | sft | native, 0 retr. | 7.3% | 7.3% | 0.348 | 0.375 | 179.222 | 1.516 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | grpo | native, 0 retr. | 2.7% | 2.7% | 0.346 | 0.356 | 181.697 | 1.845 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | grpo | native, 0 retr. | 7.3% | 7.3% | 0.346 | 0.373 | 182.043 | 1.327 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@350** | grpo | native, 0 retr. | 3.2% | 3.2% | 0.344 | 0.356 | 181.485 | 1.692 | 400 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | grpo | native, 0 retr. | 4.0% | 4.0% | 0.344 | 0.358 | 183.470 | 1.699 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@400** | sft | native, 0 retr. | 6.8% | 6.8% | 0.343 | 0.368 | 181.397 | 1.511 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@0** | sft | native, 0 retr. | 7.8% | 7.8% | 0.343 | 0.372 | 176.197 | 2.072 | 400 | 2026-12-12 |
| **grpo-qwen3.8-27b-distill-v1@250** | grpo | native, 0 retr. | 3.5% | 3.5% | 0.342 | 0.355 | 190.881 | 1.626 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@225** | grpo | native, 0 retr. | 5.5% | 5.5% | 0.342 | 0.362 | 189.027 | 1.553 | 400 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | grpo | native, 0 retr. | 7.0% | 7.0% | 0.342 | 0.368 | 179.953 | 1.549 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@100** | sft | native, 0 retr. | 8.3% | 8.3% | 0.341 | 0.371 | 181.229 | 1.854 | 400 | 2026-12-12 |
| **deepseek-v4.1-flash** | base | protocol, 0 retr. | 10.3% | 10.3% | 0.341 | 0.380 | 175.377 | 2.683 | 400 | 2026-11-23 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | grpo | native, 0 retr. | 7.0% | 7.0% | 0.340 | 0.365 | 182.476 | 1.515 | 400 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@200** | grpo | native, 0 retr. | 4.0% | 4.0% | 0.339 | 0.354 | 193.936 | 1.314 | 400 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@200** | sft | native, 0 retr. | 8.3% | 8.3% | 0.338 | 0.369 | 182.081 | 1.172 | 400 | 2026-12-12 |
| **grpo-qwen4-35b-a3b-distill-v1** | grpo | native, 0 retr. | 1.7% | 1.7% | 0.338 | 0.344 | 185.634 | 1.828 | 400 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@75** | grpo | native, 0 retr. | 7.0% | 7.0% | 0.338 | 0.363 | 192.901 | 1.204 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@150** | grpo | native, 0 retr. | 6.8% | 6.8% | 0.338 | 0.362 | 187.573 | 1.397 | 400 | 2026-12-05 |
| **qwen4-35b-a3b** | base | protocol, 0 retr. | 7.8% | 7.8% | 0.337 | 0.366 | 180.905 | 1.916 | 400 | 2026-12-09 |
| **grpo-qwen3.8-27b-distill-v1@175** | grpo | native, 0 retr. | 4.5% | 4.5% | 0.337 | 0.353 | 195.782 | 1.604 | 400 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@300** | sft | native, 0 retr. | 12.0% | 12.0% | 0.337 | 0.383 | 185.916 | 1.058 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1** | grpo | native, 0 retr. | 4.5% | 4.5% | 0.336 | 0.352 | 188.820 | 1.889 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@125** | grpo | native, 0 retr. | 7.8% | 7.8% | 0.336 | 0.364 | 187.687 | 1.254 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@50** | grpo | native, 0 retr. | 8.0% | 8.0% | 0.335 | 0.364 | 191.038 | 1.467 | 400 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@300** | sft | native, 0 retr. | 8.3% | 8.3% | 0.334 | 0.364 | 185.227 | 1.139 | 400 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@500** | sft | native, 0 retr. | 11.8% | 11.8% | 0.328 | 0.372 | 188.622 | 1.254 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@100** | sft | native, 0 retr. | 8.5% | 8.5% | 0.328 | 0.358 | 191.996 | 1.255 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@100** | grpo | native, 0 retr. | 7.3% | 7.3% | 0.327 | 0.353 | 196.511 | 1.314 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@0** | grpo | native, 0 retr. | 12.7% | 12.7% | 0.326 | 0.374 | 186.910 | 1.373 | 400 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@600** | sft | native, 0 retr. | 12.0% | 12.0% | 0.326 | 0.370 | 188.806 | 1.213 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1** | sft | native, 0 retr. | 12.3% | 12.3% | 0.326 | 0.371 | 189.264 | 1.223 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@25** | grpo | native, 0 retr. | 10.8% | 10.8% | 0.324 | 0.363 | 191.232 | 1.256 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@275** | grpo | native, 0 retr. | 3.5% | 3.5% | 0.322 | 0.334 | 192.493 | 1.865 | 400 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@400** | sft | native, 0 retr. | 8.5% | 8.5% | 0.319 | 0.349 | 197.737 | 1.264 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@200** | sft | native, 0 retr. | 12.3% | 12.3% | 0.319 | 0.363 | 188.712 | 1.115 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1** | sft | native, 0 retr. | 3.0% | 3.0% | 0.312 | 0.321 | 199.573 | 1.122 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@600** | sft | native, 0 retr. | 3.7% | 3.7% | 0.311 | 0.323 | 197.966 | 1.075 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@400** | sft | native, 0 retr. | 5.0% | 5.0% | 0.310 | 0.327 | 201.258 | 1.155 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@500** | sft | native, 0 retr. | 4.2% | 4.2% | 0.305 | 0.319 | 198.208 | 0.979 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@300** | sft | native, 0 retr. | 8.3% | 8.3% | 0.304 | 0.331 | 194.123 | 1.017 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@200** | sft | native, 0 retr. | 6.5% | 6.5% | 0.303 | 0.324 | 204.032 | 0.824 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@0** | sft | native, 0 retr. | 30.8% | 30.8% | 0.264 | 0.382 | 178.886 | 1.010 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@0** | sft | native, 0 retr. | 30.2% | 30.2% | 0.262 | 0.376 | 185.373 | 1.132 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@0** | sft | native, 0 retr. | 29.5% | 29.5% | 0.260 | 0.369 | 185.455 | 1.074 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@100** | sft | native, 0 retr. | 6.8% | 6.8% | 0.259 | 0.278 | 227.189 | 1.280 | 400 | 2026-12-03 |
| **qwen3.8-27b** | base | protocol, 0 retr. | 30.5% | 30.5% | 0.259 | 0.372 | 184.310 | 1.065 | 400 | 2026-11-21 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | sft | native, 0 retr. | 30.2% | 30.2% | 0.256 | 0.368 | 185.425 | 1.115 | 400 | 2026-12-05 |
| **grpo-qwen3.8-27b-v1@225** | grpo | native, 0 retr. | 1.2% | 1.2% | 0.246 | 0.249 | 217.384 | 0.697 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@200** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.242 | 0.244 | 223.278 | 0.687 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@250** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.239 | 0.241 | 221.856 | 0.696 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@275** | grpo | native, 0 retr. | 0.7% | 0.7% | 0.239 | 0.240 | 222.695 | 0.709 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@175** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.236 | 0.238 | 225.419 | 0.724 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1** | grpo | native, 0 retr. | 1.2% | 1.2% | 0.235 | 0.238 | 222.828 | 0.692 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@150** | grpo | native, 0 retr. | 1.5% | 1.5% | 0.234 | 0.238 | 222.534 | 0.738 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | sft | native, 0 retr. | 1.5% | 1.5% | 0.231 | 0.234 | 223.900 | 0.724 | 400 | 2026-12-06 |
| **grpo-qwen3.8-27b-v1@100** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.230 | 0.232 | 223.459 | 0.754 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@125** | grpo | native, 0 retr. | 0.7% | 0.7% | 0.230 | 0.231 | 223.352 | 0.732 | 400 | 2026-12-03 |
| **grpo-qwen3-1.7b-v1** | grpo | native, 0 retr. | 1.7% | 1.7% | 0.229 | 0.233 | 228.646 | 0.672 | 400 | 2026-11-15 |
| **grpo-qwen3.8-27b-v1@75** | grpo | native, 0 retr. | 1.7% | 1.7% | 0.229 | 0.233 | 225.880 | 0.768 | 400 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@50** | grpo | native, 0 retr. | 1.5% | 1.5% | 0.227 | 0.231 | 226.458 | 0.773 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | sft | native, 0 retr. | 1.2% | 1.2% | 0.225 | 0.228 | 227.024 | 0.721 | 400 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@1500** | sft | native, 0 retr. | 0.5% | 0.5% | 0.223 | 0.224 | 231.881 | 0.742 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1** | sft | native, 0 retr. | 0.7% | 0.7% | 0.222 | 0.224 | 221.824 | 0.755 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@1000** | sft | native, 0 retr. | 1.2% | 1.2% | 0.222 | 0.225 | 230.754 | 0.768 | 400 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@25** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.222 | 0.224 | 227.355 | 0.757 | 400 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@2250** | sft | native, 0 retr. | 0.5% | 0.5% | 0.221 | 0.223 | 227.932 | 0.751 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2000** | sft | native, 0 retr. | 1.0% | 1.0% | 0.221 | 0.223 | 228.892 | 0.751 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@1750** | sft | native, 0 retr. | 0.5% | 0.5% | 0.220 | 0.222 | 232.625 | 0.753 | 400 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@500** | sft | native, 0 retr. | 2.0% | 2.0% | 0.220 | 0.225 | 230.553 | 0.716 | 400 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | sft | native, 0 retr. | 2.0% | 2.0% | 0.220 | 0.225 | 232.921 | 0.746 | 400 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | sft | native, 0 retr. | 1.5% | 1.5% | 0.220 | 0.224 | 237.465 | 0.783 | 400 | 2026-12-05 |
| **sft-qwen4-35b-a3b-v1@1250** | sft | native, 0 retr. | 1.0% | 1.0% | 0.220 | 0.222 | 231.564 | 0.751 | 400 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@2000** | sft | native, 0 retr. | 1.5% | 1.5% | 0.220 | 0.223 | 230.098 | 0.799 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | sft | native, 0 retr. | 1.2% | 1.2% | 0.219 | 0.222 | 232.761 | 0.721 | 400 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | sft | native, 0 retr. | 1.0% | 1.0% | 0.219 | 0.221 | 231.076 | 0.771 | 400 | 2026-12-06 |
| **sft-qwen3.8-27b-v1** | sft | native, 0 retr. | 1.0% | 1.0% | 0.218 | 0.221 | 230.450 | 0.797 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | sft | native, 0 retr. | 1.5% | 1.5% | 0.217 | 0.220 | 231.533 | 0.728 | 400 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@750** | sft | native, 0 retr. | 1.7% | 1.7% | 0.216 | 0.220 | 223.096 | 0.750 | 400 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | sft | native, 0 retr. | 2.5% | 2.5% | 0.216 | 0.222 | 235.667 | 0.750 | 400 | 2026-12-05 |
| **sft-qwen3.8-27b-v1@2250** | sft | native, 0 retr. | 1.7% | 1.7% | 0.215 | 0.219 | 232.186 | 0.804 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1** | sft | native, 0 retr. | 1.7% | 1.7% | 0.214 | 0.218 | 238.542 | 0.752 | 400 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@250** | sft | native, 0 retr. | 1.5% | 1.5% | 0.214 | 0.217 | 227.697 | 0.750 | 400 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@0** | grpo | native, 0 retr. | 1.7% | 1.7% | 0.214 | 0.217 | 231.970 | 0.804 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1000** | sft | native, 0 retr. | 1.5% | 1.5% | 0.213 | 0.216 | 238.049 | 0.765 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | sft | native, 0 retr. | 2.2% | 2.2% | 0.211 | 0.216 | 238.916 | 0.755 | 400 | 2026-12-06 |
| **sft-qwen3.8-27b-v1@1750** | sft | native, 0 retr. | 1.2% | 1.2% | 0.207 | 0.210 | 235.752 | 0.841 | 400 | 2026-12-03 |
| **sft-qwen3-1.7b-v1** | sft | native, 0 retr. | 2.2% | 2.2% | 0.206 | 0.210 | 240.966 | 0.771 | 400 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@750** | sft | native, 0 retr. | 1.5% | 1.5% | 0.204 | 0.207 | 239.846 | 0.816 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@500** | sft | native, 0 retr. | 1.7% | 1.7% | 0.204 | 0.207 | 234.358 | 0.811 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1500** | sft | native, 0 retr. | 1.7% | 1.7% | 0.202 | 0.206 | 240.071 | 0.800 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1250** | sft | native, 0 retr. | 2.2% | 2.2% | 0.201 | 0.206 | 234.289 | 0.789 | 400 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@250** | sft | native, 0 retr. | 0.5% | 0.5% | 0.201 | 0.202 | 243.612 | 0.847 | 400 | 2026-12-03 |
| **pilot-grpo-qwen3-0.6b** | grpo | native, 0 retr. | 3.7% | 3.7% | 0.182 | 0.189 | 259.949 | 0.880 | 400 | 2026-11-15 |
| **pilot-sft-qwen3-0.6b** | sft | native, 0 retr. | 7.0% | 7.0% | 0.172 | 0.185 | 264.871 | 0.971 | 400 | 2026-11-15 |
| **qwen3-8b** | base | protocol, 0 retr. | 55.5% | 55.5% | 0.129 | 0.291 | 227.994 | 3.364 | 400 | 2026-11-15 |
| **qwen3-4b** | base | protocol, 0 retr. | 61.3% | 61.3% | 0.125 | 0.323 | 203.437 | 1.746 | 400 | 2026-11-15 |
| **qwen3-1.7b** | base | protocol, 0 retr. | 75.8% | 75.8% | 0.093 | 0.384 | 163.399 | 0.611 | 400 | 2026-11-15 |
| **qwen3-0.6b** | base | protocol, 0 retr. | 99.8% | 99.8% | 0.000 | 0.122 | 124.297 | 1.453 | 400 | 2026-11-15 |
| GPT-4 (zero-shot) | published | see note | 8.0% | – | – | – | – | – |  |  |
| GPT-4 (few-shot) | published | see note | 4.0% | – | – | – | – | – |  |  |
| Gemini (zero-shot) | published | see note | 15.0% | – | – | – | – | – |  |  |
| CodeLlama (zero-shot) | published | see note | 35.5% | – | – | – | – | – |  |  |

### By group — IoU_all

| Model | Protocol | abstract | measured |
|---|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 0 retr. | 0.157 | 0.301 |
| **grpo-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.200 | 0.472 |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.180 | 0.473 |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.181 | 0.473 |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 0 retr. | 0.193 | 0.479 |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 0 retr. | 0.194 | 0.481 |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 0 retr. | 0.183 | 0.491 |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.185 | 0.494 |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 0 retr. | 0.190 | 0.494 |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 0 retr. | 0.182 | 0.466 |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 0 retr. | 0.201 | 0.483 |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 0 retr. | 0.202 | 0.443 |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 0 retr. | 0.188 | 0.482 |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 0 retr. | 0.184 | 0.491 |
| **grpo-qwen3.8-27b-v1** | native, 0 retr. | 0.149 | 0.322 |
| **grpo-qwen3.8-27b-v1@0** | native, 0 retr. | 0.142 | 0.285 |
| **grpo-qwen3.8-27b-v1@100** | native, 0 retr. | 0.155 | 0.305 |
| **grpo-qwen3.8-27b-v1@125** | native, 0 retr. | 0.163 | 0.296 |
| **grpo-qwen3.8-27b-v1@150** | native, 0 retr. | 0.166 | 0.302 |
| **grpo-qwen3.8-27b-v1@175** | native, 0 retr. | 0.166 | 0.305 |
| **grpo-qwen3.8-27b-v1@200** | native, 0 retr. | 0.169 | 0.315 |
| **grpo-qwen3.8-27b-v1@225** | native, 0 retr. | 0.170 | 0.321 |
| **grpo-qwen3.8-27b-v1@25** | native, 0 retr. | 0.149 | 0.295 |
| **grpo-qwen3.8-27b-v1@250** | native, 0 retr. | 0.163 | 0.315 |
| **grpo-qwen3.8-27b-v1@275** | native, 0 retr. | 0.164 | 0.313 |
| **grpo-qwen3.8-27b-v1@50** | native, 0 retr. | 0.156 | 0.298 |
| **grpo-qwen3.8-27b-v1@75** | native, 0 retr. | 0.153 | 0.305 |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.183 | 0.494 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.182 | 0.509 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.182 | 0.502 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 0 retr. | 0.195 | 0.516 |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.197 | 0.514 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 0 retr. | 0.197 | 0.513 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.190 | 0.498 |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 0 retr. | 0.189 | 0.500 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.195 | 0.506 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 0 retr. | 0.197 | 0.508 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 0 retr. | 0.188 | 0.491 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.187 | 0.506 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 0 retr. | 0.189 | 0.515 |
| **pilot-grpo-qwen3-0.6b** | native, 0 retr. | 0.082 | 0.281 |
| **pilot-sft-qwen3-0.6b** | native, 0 retr. | 0.078 | 0.265 |
| **sft-qwen3-1.7b-v1** | native, 0 retr. | 0.124 | 0.287 |
| **sft-qwen3.8-27b-distill-control-v1** | native, 0 retr. | 0.185 | 0.438 |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 0 retr. | 0.136 | 0.393 |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 0 retr. | 0.144 | 0.374 |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 0 retr. | 0.148 | 0.458 |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 0 retr. | 0.164 | 0.444 |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 0 retr. | 0.181 | 0.439 |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 0 retr. | 0.185 | 0.425 |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 0 retr. | 0.187 | 0.435 |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 0 retr. | 0.149 | 0.279 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 0 retr. | 0.136 | 0.377 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 0 retr. | 0.164 | 0.297 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 0 retr. | 0.152 | 0.286 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 0 retr. | 0.161 | 0.290 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 0 retr. | 0.146 | 0.288 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 0 retr. | 0.154 | 0.287 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 0 retr. | 0.150 | 0.272 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 0 retr. | 0.164 | 0.269 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 0 retr. | 0.138 | 0.302 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 0 retr. | 0.149 | 0.289 |
| **sft-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.177 | 0.475 |
| **sft-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.136 | 0.388 |
| **sft-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.173 | 0.483 |
| **sft-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.170 | 0.468 |
| **sft-qwen3.8-27b-distill-v1@300** | native, 0 retr. | 0.181 | 0.493 |
| **sft-qwen3.8-27b-distill-v1@400** | native, 0 retr. | 0.171 | 0.468 |
| **sft-qwen3.8-27b-distill-v1@500** | native, 0 retr. | 0.177 | 0.479 |
| **sft-qwen3.8-27b-distill-v1@600** | native, 0 retr. | 0.176 | 0.476 |
| **sft-qwen3.8-27b-v1** | native, 0 retr. | 0.146 | 0.291 |
| **sft-qwen3.8-27b-v1@0** | native, 0 retr. | 0.136 | 0.384 |
| **sft-qwen3.8-27b-v1@1000** | native, 0 retr. | 0.140 | 0.285 |
| **sft-qwen3.8-27b-v1@1250** | native, 0 retr. | 0.129 | 0.273 |
| **sft-qwen3.8-27b-v1@1500** | native, 0 retr. | 0.127 | 0.278 |
| **sft-qwen3.8-27b-v1@1750** | native, 0 retr. | 0.130 | 0.284 |
| **sft-qwen3.8-27b-v1@2000** | native, 0 retr. | 0.144 | 0.296 |
| **sft-qwen3.8-27b-v1@2250** | native, 0 retr. | 0.140 | 0.290 |
| **sft-qwen3.8-27b-v1@250** | native, 0 retr. | 0.116 | 0.286 |
| **sft-qwen3.8-27b-v1@500** | native, 0 retr. | 0.112 | 0.296 |
| **sft-qwen3.8-27b-v1@750** | native, 0 retr. | 0.135 | 0.272 |
| **sft-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.180 | 0.520 |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.191 | 0.495 |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.195 | 0.487 |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.185 | 0.492 |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.181 | 0.488 |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.184 | 0.503 |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.180 | 0.519 |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 0 retr. | 0.186 | 0.509 |
| **sft-qwen4-35b-a3b-v1** | native, 0 retr. | 0.164 | 0.280 |
| **sft-qwen4-35b-a3b-v1@0** | native, 0 retr. | 0.184 | 0.518 |
| **sft-qwen4-35b-a3b-v1@1000** | native, 0 retr. | 0.152 | 0.292 |
| **sft-qwen4-35b-a3b-v1@1250** | native, 0 retr. | 0.142 | 0.298 |
| **sft-qwen4-35b-a3b-v1@1500** | native, 0 retr. | 0.149 | 0.297 |
| **sft-qwen4-35b-a3b-v1@1750** | native, 0 retr. | 0.145 | 0.296 |
| **sft-qwen4-35b-a3b-v1@2000** | native, 0 retr. | 0.152 | 0.290 |
| **sft-qwen4-35b-a3b-v1@2250** | native, 0 retr. | 0.156 | 0.287 |
| **sft-qwen4-35b-a3b-v1@250** | native, 0 retr. | 0.127 | 0.300 |
| **sft-qwen4-35b-a3b-v1@500** | native, 0 retr. | 0.158 | 0.282 |
| **sft-qwen4-35b-a3b-v1@750** | native, 0 retr. | 0.137 | 0.296 |
| **deepseek-v4.1-flash** | protocol, 0 retr. | 0.184 | 0.497 |
| **qwen3-0.6b** | protocol, 0 retr. | – | 0.001 |
| **qwen3-1.7b** | protocol, 0 retr. | 0.032 | 0.154 |
| **qwen3-4b** | protocol, 0 retr. | 0.058 | 0.192 |
| **qwen3-8b** | protocol, 0 retr. | 0.072 | 0.186 |
| **qwen3.8-27b** | protocol, 0 retr. | 0.133 | 0.384 |
| **qwen4-35b-a3b** | protocol, 0 retr. | 0.179 | 0.496 |

### Why outputs were invalid (after retries)

| Model | Protocol | degenerate | no_result | no_solid | runtime_error | syntax_error | timeout |
|---|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.5% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.2% | 1.5% | 0.2% | 2.2% | 0.2% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.0% | 1.2% | 1.8% | 9.5% | 0.2% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.2% | 0.5% | 1.5% | 4.5% | 0.5% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 0 retr. | 0.2% | 0.8% | 1.2% | 5.5% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 0 retr. | 0.2% | 0.8% | 0.2% | 5.0% | 0.5% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 0 retr. | 0.0% | 0.5% | 0.2% | 3.5% | 0.2% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 3.2% | 0.5% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 0 retr. | 0.0% | 1.2% | 0.8% | 2.8% | 0.8% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 0 retr. | 0.0% | 0.0% | 2.0% | 8.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 0 retr. | 0.2% | 1.2% | 0.0% | 1.5% | 0.5% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 0 retr. | 0.5% | 1.0% | 0.2% | 1.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 0 retr. | 0.0% | 0.5% | 1.2% | 6.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 0 retr. | 0.0% | 0.5% | 1.0% | 5.5% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.8% | 0.2% | 0.0% |
| **grpo-qwen3.8-27b-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@125** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@150** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@175** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@200** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@225** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@25** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@250** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@275** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.2% | 0.2% | 0.0% |
| **grpo-qwen3.8-27b-v1@75** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.5% | 0.2% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.2% | 0.0% | 0.5% | 1.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.5% | 0.2% | 0.5% | 6.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.2% | 0.2% | 0.5% | 6.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 0 retr. | 0.2% | 0.2% | 0.8% | 3.5% | 0.2% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.5% | 0.2% | 1.0% | 3.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 0 retr. | 0.5% | 0.0% | 0.0% | 3.2% | 0.2% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.5% | 0.0% | 1.0% | 2.5% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 0 retr. | 0.5% | 0.0% | 0.2% | 2.5% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.2% | 0.0% | 0.2% | 2.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 0 retr. | 0.2% | 0.2% | 0.2% | 6.2% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 2.5% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 0 retr. | 0.5% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% |
| **pilot-grpo-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 0.5% | 2.0% | 1.2% | 0.0% |
| **pilot-sft-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 1.5% | 4.0% | 1.5% | 0.0% |
| **sft-qwen3-1.7b-v1** | native, 0 retr. | 0.2% | 0.0% | 0.5% | 1.2% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 2.5% | 0.5% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 0 retr. | 0.2% | 1.2% | 1.0% | 27.8% | 0.5% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 5.5% | 1.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 0 retr. | 0.5% | 0.0% | 0.8% | 4.0% | 1.2% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 0 retr. | 0.0% | 0.0% | 1.0% | 6.5% | 0.8% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 0 retr. | 0.0% | 0.0% | 1.2% | 3.8% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 3.5% | 0.5% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 3.0% | 0.5% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.8% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 0 retr. | 0.2% | 1.5% | 1.0% | 26.8% | 0.8% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.8% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 2.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.8% | 0.8% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.2% | 1.8% | 10.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.0% | 0.5% | 0.8% | 28.2% | 0.8% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.2% | 0.2% | 0.8% | 7.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.2% | 0.2% | 2.2% | 9.5% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@300** | native, 0 retr. | 0.5% | 0.8% | 1.2% | 9.2% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.8% | 7.8% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@500** | native, 0 retr. | 0.0% | 0.5% | 2.0% | 9.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@600** | native, 0 retr. | 0.0% | 1.0% | 1.5% | 8.8% | 0.8% | 0.0% |
| **sft-qwen3.8-27b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@0** | native, 0 retr. | 0.2% | 0.2% | 1.0% | 27.3% | 0.8% | 0.0% |
| **sft-qwen3.8-27b-v1@1000** | native, 0 retr. | 0.0% | 0.2% | 0.0% | 1.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.8% | 1.2% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.2% | 0.0% | 0.2% |
| **sft-qwen3.8-27b-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.2% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.5% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.8% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.2% | 0.8% | 0.8% | 6.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.2% | 0.2% | 0.2% | 7.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.5% | 0.8% | 0.2% | 6.8% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.2% | 0.5% | 0.8% | 6.5% | 0.2% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.5% | 0.5% | 1.0% | 6.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.5% | 0.0% | 1.0% | 5.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.8% | 0.0% | 1.2% | 6.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 0 retr. | 0.2% | 0.0% | 0.5% | 6.2% | 0.2% | 0.0% |
| **sft-qwen4-35b-a3b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@0** | native, 0 retr. | 0.0% | 0.5% | 0.2% | 7.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1000** | native, 0 retr. | 0.0% | 0.2% | 0.5% | 0.5% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1500** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@250** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.8% | 0.2% | 0.0% |
| **sft-qwen4-35b-a3b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.5% | 1.0% | 0.2% | 0.0% |
| **deepseek-v4.1-flash** | protocol, 0 retr. | 0.2% | 0.2% | 0.0% | 9.8% | 0.0% | 0.0% |
| **qwen3-0.6b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 88.8% | 11.0% | 0.0% |
| **qwen3-1.7b** | protocol, 0 retr. | 0.0% | 0.0% | 0.5% | 69.5% | 5.8% | 0.0% |
| **qwen3-4b** | protocol, 0 retr. | 0.0% | 0.0% | 0.2% | 59.8% | 1.2% | 0.0% |
| **qwen3-8b** | protocol, 0 retr. | 0.2% | 0.0% | 0.2% | 53.5% | 1.5% | 0.0% |
| **qwen3.8-27b** | protocol, 0 retr. | 0.0% | 1.5% | 0.8% | 28.2% | 0.0% | 0.0% |
| **qwen4-35b-a3b** | protocol, 0 retr. | 0.0% | 0.0% | 0.2% | 7.5% | 0.0% | 0.0% |

## deepcad

500 held-out Text2CAD/DeepCAD descriptions (test split of Text-to-CadQuery); GT = executed reference script

### Leaderboard

| Model | Stage | Protocol | IR ↓ | IR@1 ↓ | IoU_all ↑ | IoU (valid) ↑ | CD×10³ ↓ | dim err ↓ | n | Date |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **sft-qwen3.8-27b-v1@2250** | sft | native, 0 retr. | 0.2% | 0.2% | 0.646 | 0.647 | 83.614 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@0** | grpo | native, 0 retr. | 0.2% | 0.2% | 0.644 | 0.645 | 82.565 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-v1** | sft | native, 0 retr. | 0.2% | 0.2% | 0.641 | 0.642 | 83.507 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@25** | grpo | native, 0 retr. | 0.6% | 0.6% | 0.640 | 0.643 | 82.847 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@50** | grpo | native, 0 retr. | 0.2% | 0.2% | 0.637 | 0.638 | 83.541 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | sft | native, 0 retr. | 0.2% | 0.2% | 0.636 | 0.637 | 83.733 | 0.000 | 500 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1** | sft | native, 0 retr. | 0.2% | 0.2% | 0.635 | 0.637 | 85.227 | 0.000 | 500 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | sft | native, 0 retr. | 0.0% | 0.0% | 0.635 | 0.635 | 84.485 | 0.000 | 500 | 2026-12-06 |
| **grpo-qwen3.8-27b-v1@150** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.635 | 0.637 | 82.364 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | sft | native, 0 retr. | 0.6% | 0.6% | 0.635 | 0.638 | 82.942 | 0.000 | 500 | 2026-12-06 |
| **grpo-qwen3.8-27b-v1@100** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.634 | 0.637 | 79.205 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@75** | grpo | native, 0 retr. | 0.6% | 0.6% | 0.634 | 0.638 | 79.756 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@2000** | sft | native, 0 retr. | 0.2% | 0.2% | 0.633 | 0.635 | 84.543 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@125** | grpo | native, 0 retr. | 0.6% | 0.6% | 0.633 | 0.637 | 82.669 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@2250** | sft | native, 0 retr. | 0.2% | 0.2% | 0.633 | 0.634 | 86.996 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1** | sft | native, 0 retr. | 0.2% | 0.2% | 0.632 | 0.633 | 90.750 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2000** | sft | native, 0 retr. | 0.8% | 0.8% | 0.632 | 0.637 | 85.278 | 0.000 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@175** | grpo | native, 0 retr. | 0.6% | 0.6% | 0.631 | 0.634 | 84.095 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@200** | grpo | native, 0 retr. | 0.2% | 0.2% | 0.630 | 0.631 | 84.882 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1750** | sft | native, 0 retr. | 0.2% | 0.2% | 0.630 | 0.631 | 86.193 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | sft | native, 0 retr. | 0.2% | 0.2% | 0.629 | 0.630 | 89.034 | 0.000 | 500 | 2026-12-06 |
| **sft-qwen3.8-27b-v1@1500** | sft | native, 0 retr. | 0.8% | 0.8% | 0.625 | 0.630 | 87.916 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1250** | sft | native, 0 retr. | 0.4% | 0.4% | 0.622 | 0.625 | 92.907 | 0.000 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@275** | grpo | native, 0 retr. | 0.2% | 0.2% | 0.622 | 0.623 | 89.605 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1500** | sft | native, 0 retr. | 1.2% | 1.2% | 0.621 | 0.629 | 88.739 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@1250** | sft | native, 0 retr. | 0.6% | 0.6% | 0.621 | 0.625 | 84.412 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1750** | sft | native, 0 retr. | 1.0% | 1.0% | 0.620 | 0.627 | 88.770 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | sft | native, 0 retr. | 0.8% | 0.8% | 0.620 | 0.625 | 89.675 | 0.000 | 500 | 2026-12-06 |
| **grpo-qwen3.8-27b-v1@250** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.620 | 0.623 | 85.290 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@750** | sft | native, 0 retr. | 1.0% | 1.0% | 0.620 | 0.626 | 90.150 | 0.000 | 500 | 2026-12-13 |
| **grpo-qwen3-1.7b-v1** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.620 | 0.622 | 93.102 | 0.000 | 500 | 2026-11-15 |
| **grpo-qwen3.8-27b-v1** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.619 | 0.622 | 92.543 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | sft | native, 0 retr. | 0.4% | 0.4% | 0.619 | 0.621 | 88.512 | 0.000 | 500 | 2026-12-06 |
| **sft-qwen3.8-27b-v1@1000** | sft | native, 0 retr. | 0.6% | 0.6% | 0.617 | 0.621 | 94.040 | 0.000 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@225** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.617 | 0.620 | 85.390 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@750** | sft | native, 0 retr. | 0.2% | 0.2% | 0.613 | 0.614 | 95.734 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1000** | sft | native, 0 retr. | 0.6% | 0.6% | 0.613 | 0.616 | 90.602 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen3-1.7b-v1** | sft | native, 0 retr. | 1.6% | 1.6% | 0.610 | 0.619 | 92.484 | 0.000 | 500 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | sft | native, 0 retr. | 1.0% | 1.0% | 0.607 | 0.613 | 90.889 | 0.000 | 500 | 2026-12-06 |
| **sft-qwen4-35b-a3b-v1@500** | sft | native, 0 retr. | 0.8% | 0.8% | 0.606 | 0.610 | 97.507 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@500** | sft | native, 0 retr. | 1.0% | 1.0% | 0.599 | 0.606 | 101.199 | 0.000 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | sft | native, 0 retr. | 1.4% | 1.4% | 0.597 | 0.606 | 101.078 | 0.000 | 500 | 2026-12-05 |
| **sft-qwen4-35b-a3b-v1@250** | sft | native, 0 retr. | 0.8% | 0.8% | 0.593 | 0.597 | 92.873 | 0.000 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | sft | native, 0 retr. | 0.6% | 0.6% | 0.582 | 0.585 | 101.668 | 0.000 | 500 | 2026-12-05 |
| **pilot-grpo-qwen3-0.6b** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.579 | 0.581 | 99.373 | 0.002 | 500 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@250** | sft | native, 0 retr. | 1.2% | 1.2% | 0.577 | 0.584 | 101.678 | 0.000 | 500 | 2026-12-03 |
| **pilot-sft-qwen3-0.6b** | sft | native, 0 retr. | 4.4% | 4.4% | 0.565 | 0.591 | 101.404 | 0.001 | 500 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-control-v1@400** | sft | native, 0 retr. | 2.0% | 2.0% | 0.510 | 0.520 | 114.327 | 0.192 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@300** | sft | native, 0 retr. | 1.8% | 1.8% | 0.493 | 0.502 | 115.928 | 0.192 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1** | sft | native, 0 retr. | 0.8% | 0.8% | 0.486 | 0.490 | 121.006 | 0.192 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@600** | sft | native, 0 retr. | 0.8% | 0.8% | 0.486 | 0.490 | 119.987 | 0.192 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@500** | sft | native, 0 retr. | 1.6% | 1.6% | 0.481 | 0.489 | 120.659 | 0.192 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@200** | sft | native, 0 retr. | 1.8% | 1.8% | 0.472 | 0.480 | 122.302 | 0.192 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@100** | sft | native, 0 retr. | 3.8% | 3.8% | 0.424 | 0.441 | 130.854 | 0.222 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.415 | 0.419 | 141.577 | 0.256 | 500 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@275** | grpo | native, 0 retr. | 0.8% | 0.8% | 0.398 | 0.402 | 143.077 | 0.260 | 500 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@250** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.384 | 0.388 | 145.807 | 0.274 | 500 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1** | grpo | native, 0 retr. | 1.4% | 1.4% | 0.372 | 0.378 | 145.479 | 0.277 | 500 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.369 | 0.373 | 148.400 | 0.270 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@225** | grpo | native, 0 retr. | 1.4% | 1.4% | 0.367 | 0.372 | 148.715 | 0.288 | 500 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | grpo | native, 0 retr. | 0.6% | 0.6% | 0.360 | 0.362 | 154.536 | 0.284 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@200** | grpo | native, 0 retr. | 2.2% | 2.2% | 0.356 | 0.364 | 154.143 | 0.288 | 500 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.354 | 0.355 | 156.698 | 0.288 | 500 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.347 | 0.349 | 159.367 | 0.289 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@175** | grpo | native, 0 retr. | 1.4% | 1.4% | 0.345 | 0.350 | 159.395 | 0.289 | 500 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@350** | grpo | native, 0 retr. | 0.6% | 0.6% | 0.342 | 0.344 | 158.337 | 0.288 | 500 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | grpo | native, 0 retr. | 0.8% | 0.8% | 0.342 | 0.345 | 159.799 | 0.288 | 500 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | grpo | native, 0 retr. | 0.4% | 0.4% | 0.341 | 0.343 | 159.062 | 0.288 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@100** | grpo | native, 0 retr. | 2.6% | 2.6% | 0.338 | 0.347 | 157.465 | 0.300 | 500 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | grpo | native, 0 retr. | 1.4% | 1.4% | 0.336 | 0.341 | 160.050 | 0.288 | 500 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@200** | grpo | native, 0 retr. | 1.0% | 1.0% | 0.335 | 0.338 | 159.054 | 0.291 | 500 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@150** | grpo | native, 0 retr. | 2.4% | 2.4% | 0.333 | 0.341 | 163.200 | 0.301 | 500 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@125** | grpo | native, 0 retr. | 2.8% | 2.8% | 0.329 | 0.339 | 159.312 | 0.301 | 500 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@75** | grpo | native, 0 retr. | 3.2% | 3.2% | 0.329 | 0.340 | 159.550 | 0.306 | 500 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@50** | grpo | native, 0 retr. | 3.8% | 3.8% | 0.324 | 0.337 | 161.024 | 0.300 | 500 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | grpo | native, 0 retr. | 2.0% | 2.0% | 0.324 | 0.330 | 162.417 | 0.290 | 500 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@400** | sft | native, 0 retr. | 2.6% | 2.6% | 0.323 | 0.331 | 163.559 | 0.326 | 500 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@600** | sft | native, 0 retr. | 3.0% | 3.0% | 0.322 | 0.332 | 161.861 | 0.323 | 500 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | grpo | native, 0 retr. | 3.8% | 3.8% | 0.319 | 0.332 | 164.519 | 0.319 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@600** | sft | native, 0 retr. | 6.8% | 6.8% | 0.318 | 0.341 | 156.101 | 0.316 | 500 | 2026-12-03 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | grpo | native, 0 retr. | 4.2% | 4.2% | 0.318 | 0.331 | 163.098 | 0.319 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@100** | sft | native, 0 retr. | 5.0% | 5.0% | 0.317 | 0.333 | 164.407 | 0.364 | 500 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@25** | grpo | native, 0 retr. | 6.4% | 6.4% | 0.316 | 0.338 | 161.651 | 0.336 | 500 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@500** | sft | native, 0 retr. | 5.0% | 5.0% | 0.315 | 0.332 | 161.059 | 0.323 | 500 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@300** | sft | native, 0 retr. | 5.6% | 5.6% | 0.314 | 0.333 | 156.695 | 0.304 | 500 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1** | sft | native, 0 retr. | 4.6% | 4.6% | 0.313 | 0.328 | 164.899 | 0.331 | 500 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@200** | sft | native, 0 retr. | 8.2% | 8.2% | 0.313 | 0.341 | 162.909 | 0.294 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@400** | sft | native, 0 retr. | 8.0% | 8.0% | 0.312 | 0.339 | 164.185 | 0.311 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1** | sft | native, 0 retr. | 8.4% | 8.4% | 0.309 | 0.337 | 157.739 | 0.329 | 500 | 2026-12-03 |
| **sft-qwen4-35b-a3b-distill-v1@100** | sft | native, 0 retr. | 5.6% | 5.6% | 0.308 | 0.327 | 168.752 | 0.340 | 500 | 2026-12-12 |
| **grpo-qwen3.8-27b-distill-v1@0** | grpo | native, 0 retr. | 8.2% | 8.2% | 0.308 | 0.336 | 156.592 | 0.319 | 500 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@200** | sft | native, 0 retr. | 6.2% | 6.2% | 0.307 | 0.328 | 163.729 | 0.331 | 500 | 2026-12-12 |
| **sft-qwen3.8-27b-distill-v1@500** | sft | native, 0 retr. | 7.6% | 7.6% | 0.307 | 0.333 | 167.122 | 0.329 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@300** | sft | native, 0 retr. | 11.0% | 11.0% | 0.304 | 0.341 | 162.645 | 0.298 | 500 | 2026-12-03 |
| **qwen4-35b-a3b** | base | protocol, 0 retr. | 14.8% | 14.8% | 0.279 | 0.328 | 161.027 | 0.342 | 500 | 2026-12-09 |
| **sft-qwen4-35b-a3b-v1@0** | sft | native, 0 retr. | 16.0% | 16.0% | 0.273 | 0.325 | 163.069 | 0.354 | 500 | 2026-12-12 |
| **sft-qwen4-35b-a3b-distill-v1@0** | sft | native, 0 retr. | 15.0% | 15.0% | 0.267 | 0.314 | 170.114 | 0.365 | 500 | 2026-12-12 |
| **deepseek-v4.1-flash** | base | protocol, 0 retr. | 28.8% | 28.8% | 0.234 | 0.328 | 160.654 | 0.320 | 500 | 2026-11-23 |
| **qwen3.8-27b** | base | protocol, 0 retr. | 38.4% | 38.4% | 0.197 | 0.320 | 160.956 | 0.346 | 500 | 2026-11-21 |
| **sft-qwen3.8-27b-v1@0** | sft | native, 0 retr. | 41.4% | 41.4% | 0.193 | 0.329 | 159.918 | 0.346 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | sft | native, 0 retr. | 40.2% | 40.2% | 0.192 | 0.321 | 162.306 | 0.359 | 500 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-control-v1@0** | sft | native, 0 retr. | 42.2% | 42.2% | 0.190 | 0.329 | 156.326 | 0.351 | 500 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1@0** | sft | native, 0 retr. | 41.0% | 41.0% | 0.190 | 0.322 | 160.439 | 0.369 | 500 | 2026-12-03 |
| **qwen3-4b** | base | protocol, 0 retr. | 66.0% | 66.0% | 0.111 | 0.328 | 171.786 | 0.408 | 500 | 2026-11-15 |
| **qwen3-8b** | base | protocol, 0 retr. | 67.0% | 67.0% | 0.106 | 0.320 | 178.325 | 0.357 | 500 | 2026-11-15 |
| **qwen3-1.7b** | base | protocol, 0 retr. | 91.0% | 91.0% | 0.025 | 0.274 | 169.462 | 0.288 | 500 | 2026-11-15 |
| **qwen3-0.6b** | base | protocol, 0 retr. | 99.6% | 99.6% | 0.001 | 0.222 | 216.486 | 0.467 | 500 | 2026-11-15 |

### Why outputs were invalid (after retries)

| Model | Protocol | degenerate | no_result | no_solid | runtime_error | syntax_error | timeout | unsafe_code |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 0.4% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 7.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.0% | 0.8% | 0.0% | 1.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 0 retr. | 0.0% | 1.0% | 0.0% | 1.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 0 retr. | 0.2% | 0.6% | 0.0% | 1.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 0 retr. | 0.0% | 0.4% | 0.2% | 0.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.0% | 0.4% | 0.2% | 1.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 0 retr. | 0.0% | 0.6% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 5.8% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 0 retr. | 0.0% | 0.2% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 3.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 0 retr. | 0.0% | 0.6% | 0.0% | 2.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 0.2% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@125** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@175** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@225** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@25** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@275** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@75** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.2% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 4.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.0% | 0.2% | 0.0% | 1.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 0 retr. | 0.0% | 0.2% | 0.0% | 1.2% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 0.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 3.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% |
| **pilot-grpo-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **pilot-sft-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 2.8% | 1.2% | 0.0% | 0.0% |
| **sft-qwen3-1.7b-v1** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.0% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 0 retr. | 0.6% | 0.4% | 0.2% | 40.6% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 0 retr. | 0.2% | 0.0% | 0.2% | 2.8% | 0.6% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 1.4% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 1.2% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 1.2% | 0.6% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.4% | 1.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 0 retr. | 0.4% | 0.4% | 0.0% | 39.4% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 0 retr. | 0.0% | 0.2% | 0.0% | 0.6% | 0.6% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 0.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 7.8% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.2% | 0.6% | 0.0% | 39.8% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.2% | 0.8% | 0.0% | 3.6% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.0% | 0.4% | 0.0% | 7.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@300** | native, 0 retr. | 0.0% | 0.8% | 0.0% | 10.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@400** | native, 0 retr. | 0.0% | 0.6% | 0.2% | 7.0% | 0.0% | 0.2% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 6.6% | 1.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@600** | native, 0 retr. | 0.0% | 0.6% | 0.0% | 6.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@0** | native, 0 retr. | 0.2% | 0.4% | 0.8% | 40.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1000** | native, 0 retr. | 0.0% | 0.2% | 0.2% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1750** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@250** | native, 0 retr. | 0.2% | 0.0% | 0.2% | 0.4% | 0.4% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@500** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.0% | 0.2% | 0.2% | 4.0% | 0.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 14.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.2% | 1.4% | 0.0% | 3.8% | 0.0% | 0.2% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.0% | 0.2% | 0.0% | 5.6% | 0.4% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.0% | 0.4% | 0.2% | 4.8% | 0.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 2.6% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.2% | 0.2% | 0.0% | 4.6% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 0 retr. | 0.0% | 0.4% | 0.4% | 2.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@0** | native, 0 retr. | 0.8% | 0.2% | 0.4% | 14.6% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.2% | 0.4% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.6% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1750** | native, 0 retr. | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2000** | native, 0 retr. | 0.2% | 0.0% | 0.2% | 0.4% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.6% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.6% | 0.4% | 0.0% | 0.0% |
| **deepseek-v4.1-flash** | protocol, 0 retr. | 0.0% | 0.2% | 0.0% | 28.6% | 0.0% | 0.0% | 0.0% |
| **qwen3-0.6b** | protocol, 0 retr. | 0.0% | 0.2% | 0.0% | 84.2% | 15.2% | 0.0% | 0.0% |
| **qwen3-1.7b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 89.2% | 1.8% | 0.0% | 0.0% |
| **qwen3-4b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 65.4% | 0.6% | 0.0% | 0.0% |
| **qwen3-8b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 65.0% | 2.0% | 0.0% | 0.0% |
| **qwen3.8-27b** | protocol, 0 retr. | 0.0% | 0.2% | 0.2% | 37.6% | 0.4% | 0.0% | 0.0% |
| **qwen4-35b-a3b** | protocol, 0 retr. | 0.4% | 0.0% | 0.4% | 13.4% | 0.4% | 0.0% | 0.2% |

## synth

Held-out procedural parts in millimetres (plates, flanges, shafts, brackets, ...): exact GT, geo + seq prompts

### Leaderboard

| Model | Stage | Protocol | IR ↓ | IR@1 ↓ | IoU_all ↑ | IoU (valid) ↑ | CD×10³ ↓ | dim err ↓ | n | Date |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **sft-qwen3.8-27b-distill-control-v1@500** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.994 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1500** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@1000** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@225** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@200** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@0** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.994 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@400** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@2250** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.994 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@175** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@100** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@600** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@125** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@150** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1250** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@50** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@2000** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@25** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-v1@250** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@2000** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@275** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@1500** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1750** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@2250** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.996 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-v1@75** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 8.995 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1000** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.008 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3-1.7b-v1** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.008 | 0.000 | 800 | 2026-11-15 |
| **sft-qwen3.8-27b-v1@1750** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.068 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3-1.7b-v1** | grpo | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.015 | 0.000 | 800 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-control-v1@300** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.069 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.068 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-v1@1250** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.069 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-v1@500** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.013 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-control-v1@200** | sft | native, 0 retr. | 0.0% | 0.0% | 1.000 | 1.000 | 9.138 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@250** | sft | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.115 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-v1@750** | sft | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.157 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.007 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.009 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@500** | sft | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.168 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@350** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.029 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@225** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.034 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@200** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.043 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.061 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen4-35b-a3b-v1@750** | sft | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.118 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.066 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@150** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.999 | 0.999 | 9.095 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@100** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.117 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen4-35b-a3b-v1@250** | sft | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.210 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@200** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.084 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | sft | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.186 | 0.000 | 800 | 2026-12-06 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.141 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.159 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@250** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.998 | 0.999 | 9.027 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@275** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.998 | 0.999 | 9.028 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | sft | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.212 | 0.000 | 800 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | sft | native, 0 retr. | 0.0% | 0.0% | 0.998 | 0.998 | 9.160 | 0.000 | 800 | 2026-12-06 |
| **grpo-qwen3.8-27b-distill-v1@175** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.998 | 0.999 | 9.067 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.997 | 0.999 | 9.200 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen3.8-27b-distill-v1@125** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.997 | 0.999 | 9.101 | 0.000 | 800 | 2026-12-05 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.997 | 0.997 | 9.283 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.997 | 0.997 | 9.249 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.997 | 0.998 | 9.141 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen4-35b-a3b-distill-v1** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.997 | 0.997 | 9.552 | 0.000 | 800 | 2026-12-13 |
| **grpo-qwen3.8-27b-distill-v1@75** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.997 | 0.997 | 9.992 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@500** | sft | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.413 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@50** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.435 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-control-v1@100** | sft | native, 0 retr. | 0.2% | 0.2% | 0.996 | 0.999 | 9.206 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.396 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1** | sft | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.332 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-v1@600** | sft | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.382 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@0** | grpo | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.449 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@200** | sft | native, 0 retr. | 0.1% | 0.1% | 0.996 | 0.997 | 9.245 | 0.000 | 800 | 2026-12-12 |
| **sft-qwen3.8-27b-distill-v1@400** | sft | native, 0 retr. | 0.0% | 0.0% | 0.996 | 0.996 | 9.628 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | sft | native, 0 retr. | 0.0% | 0.0% | 0.995 | 0.995 | 9.505 | 0.000 | 800 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1** | sft | native, 0 retr. | 0.0% | 0.0% | 0.995 | 0.995 | 9.504 | 0.000 | 800 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | sft | native, 0 retr. | 0.1% | 0.1% | 0.995 | 0.996 | 9.331 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@500** | sft | native, 0 retr. | 0.0% | 0.0% | 0.995 | 0.995 | 9.678 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | sft | native, 0 retr. | 0.0% | 0.0% | 0.995 | 0.995 | 9.702 | 0.000 | 800 | 2026-12-06 |
| **sft-qwen3.8-27b-distill-v1@300** | sft | native, 0 retr. | 0.1% | 0.1% | 0.995 | 0.996 | 9.314 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-v1** | sft | native, 0 retr. | 0.1% | 0.1% | 0.995 | 0.996 | 9.453 | 0.000 | 800 | 2026-12-03 |
| **grpo-qwen3.8-27b-distill-v1@25** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.995 | 0.996 | 9.459 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | sft | native, 0 retr. | 0.1% | 0.1% | 0.994 | 0.995 | 9.514 | 0.000 | 800 | 2026-12-06 |
| **sft-qwen4-35b-a3b-distill-v1@400** | sft | native, 0 retr. | 0.2% | 0.2% | 0.994 | 0.997 | 9.304 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen4-35b-a3b-distill-v1@600** | sft | native, 0 retr. | 0.4% | 0.4% | 0.994 | 0.997 | 9.214 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | sft | native, 0 retr. | 0.1% | 0.1% | 0.993 | 0.995 | 9.356 | 0.000 | 800 | 2026-12-06 |
| **pilot-grpo-qwen3-0.6b** | grpo | native, 0 retr. | 0.1% | 0.1% | 0.993 | 0.994 | 9.477 | 0.000 | 800 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-v1@200** | sft | native, 0 retr. | 0.4% | 0.4% | 0.992 | 0.995 | 9.484 | 0.000 | 800 | 2026-12-03 |
| **pilot-sft-qwen3-0.6b** | sft | native, 0 retr. | 0.2% | 0.2% | 0.990 | 0.993 | 9.673 | 0.000 | 800 | 2026-11-15 |
| **sft-qwen3.8-27b-distill-v1@100** | sft | native, 0 retr. | 0.2% | 0.2% | 0.989 | 0.991 | 9.835 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen4-35b-a3b-distill-v1@300** | sft | native, 0 retr. | 0.7% | 0.7% | 0.989 | 0.996 | 9.363 | 0.000 | 800 | 2026-12-13 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | sft | native, 0 retr. | 0.5% | 0.5% | 0.988 | 0.993 | 9.555 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen4-35b-a3b-distill-v1@100** | sft | native, 0 retr. | 0.7% | 0.7% | 0.985 | 0.992 | 9.823 | 0.000 | 800 | 2026-12-12 |
| **deepseek-v4.1-flash** | base | protocol, 0 retr. | 6.6% | 6.6% | 0.873 | 0.935 | 20.071 | 0.000 | 800 | 2026-11-23 |
| **qwen4-35b-a3b** | base | protocol, 0 retr. | 11.8% | 11.8% | 0.864 | 0.979 | 13.416 | 0.000 | 800 | 2026-12-09 |
| **sft-qwen4-35b-a3b-v1@0** | sft | native, 0 retr. | 12.3% | 12.3% | 0.854 | 0.973 | 15.031 | 0.000 | 800 | 2026-12-12 |
| **sft-qwen4-35b-a3b-distill-v1@0** | sft | native, 0 retr. | 12.5% | 12.5% | 0.853 | 0.975 | 13.953 | 0.000 | 800 | 2026-12-12 |
| **sft-qwen3.8-27b-v1@0** | sft | native, 0 retr. | 38.0% | 38.0% | 0.568 | 0.917 | 23.138 | 0.000 | 800 | 2026-12-03 |
| **qwen3.8-27b** | base | protocol, 0 retr. | 38.4% | 38.4% | 0.565 | 0.917 | 22.932 | 0.000 | 800 | 2026-11-21 |
| **sft-qwen3.8-27b-distill-control-v1@0** | sft | native, 0 retr. | 38.7% | 38.7% | 0.564 | 0.920 | 22.302 | 0.000 | 800 | 2026-12-03 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | sft | native, 0 retr. | 39.6% | 39.6% | 0.556 | 0.921 | 22.284 | 0.000 | 800 | 2026-12-05 |
| **sft-qwen3.8-27b-distill-v1@0** | sft | native, 0 retr. | 39.5% | 39.5% | 0.556 | 0.919 | 23.860 | 0.000 | 800 | 2026-12-03 |
| **qwen3-8b** | base | protocol, 0 retr. | 58.5% | 58.5% | 0.207 | 0.500 | 142.053 | 0.108 | 800 | 2026-11-15 |
| **qwen3-4b** | base | protocol, 0 retr. | 84.4% | 84.4% | 0.076 | 0.484 | 137.170 | 0.055 | 800 | 2026-11-15 |
| **qwen3-1.7b** | base | protocol, 0 retr. | 89.9% | 89.9% | 0.058 | 0.570 | 126.384 | 0.070 | 800 | 2026-11-15 |
| **qwen3-0.6b** | base | protocol, 0 retr. | 99.9% | 99.9% | 0.001 | 0.989 | 7.324 | 0.000 | 800 | 2026-11-15 |

### By group — IoU_all

| Model | Protocol | beam_profile | boss_plate | cbore_plate | flange | gusset_bracket | l_bracket | loft | open_box | plate_holes | polar_pattern | polygon_prism | revolved | slotted_block | stepped_shaft | swept_elbow | tube_flange | wedge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 0 retr. | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.987 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 0.979 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 1.000 | 1.000 | 0.989 | 0.999 | 1.000 | 0.988 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.996 | 0.994 | 1.000 | 0.967 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 0.997 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.999 | 0.994 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 0 retr. | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 0.994 | 1.000 | 0.971 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 0 retr. | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 0.994 | 1.000 | 0.992 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 0 retr. | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 0.997 | 1.000 | 0.971 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 1.000 | 1.000 | 0.992 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 0 retr. | 1.000 | 1.000 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 0 retr. | 1.000 | 1.000 | 0.989 | 0.999 | 1.000 | 0.988 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.996 | 0.994 | 1.000 | 0.945 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 0 retr. | 1.000 | 1.000 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 0.979 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 0 retr. | 1.000 | 1.000 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 0.999 | 1.000 | 0.979 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 0 retr. | 1.000 | 1.000 | 0.991 | 0.998 | 1.000 | 0.990 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.996 | 0.993 | 1.000 | 0.972 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 0 retr. | 1.000 | 1.000 | 0.991 | 0.999 | 1.000 | 0.997 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 0.995 | 0.993 | 1.000 | 0.971 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@0** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@100** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@125** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@150** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@175** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@200** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@225** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@25** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@275** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@50** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen3.8-27b-v1@75** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.993 | 0.959 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 1.000 | 1.000 | 0.982 | 0.999 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 0.997 | 1.000 | 0.997 | 0.987 | 1.000 | 0.990 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 1.000 | 1.000 | 0.987 | 1.000 | 1.000 | 0.997 | 1.000 | 1.000 | 1.000 | 0.997 | 1.000 | 0.999 | 0.994 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 0 retr. | 1.000 | 1.000 | 0.990 | 1.000 | 1.000 | 0.995 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 0.994 | 1.000 | 0.966 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 1.000 | 1.000 | 0.993 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 0.996 | 1.000 | 0.983 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 0 retr. | 1.000 | 1.000 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 0.996 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 1.000 | 1.000 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 0.995 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 0 retr. | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 0.997 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 0 retr. | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.953 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 0 retr. | 1.000 | 1.000 | 0.986 | 1.000 | 1.000 | 0.997 | 1.000 | 1.000 | 1.000 | 0.997 | 1.000 | 0.999 | 0.993 | 1.000 | 0.992 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.993 | 1.000 | 1.000 |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 0 retr. | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 0.993 | 0.957 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 |
| **pilot-grpo-qwen3-0.6b** | native, 0 retr. | 0.971 | 1.000 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.972 | 1.000 | 1.000 | 0.977 | 0.963 | 1.000 | 1.000 | 1.000 | 1.000 |
| **pilot-sft-qwen3-0.6b** | native, 0 retr. | 0.954 | 1.000 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.986 | 1.000 | 1.000 | 0.980 | 0.935 | 1.000 | 1.000 | 0.987 | 1.000 |
| **sft-qwen3-1.7b-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 0 retr. | 0.424 | 0.942 | 0.238 | 0.184 | 0.803 | 0.927 | – | 0.756 | 0.599 | 0.668 | 0.582 | 0.258 | 0.726 | 0.831 | 0.166 | 0.944 | 0.494 |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 0 retr. | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.958 | 1.000 | 1.000 | 0.985 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 0 retr. | 1.000 | 1.000 | 0.983 | 0.999 | 1.000 | 0.990 | 1.000 | 1.000 | 1.000 | 0.994 | 1.000 | 0.995 | 0.998 | 1.000 | 0.959 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 0 retr. | 0.429 | 0.930 | 0.192 | 0.202 | 0.751 | 0.866 | – | 0.785 | 0.577 | 0.669 | 0.646 | 0.262 | 0.680 | 0.831 | 0.166 | 0.902 | 0.526 |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 0 retr. | 0.988 | 1.000 | 0.974 | 0.999 | 1.000 | 0.996 | 1.000 | 0.967 | 1.000 | 0.989 | 1.000 | 1.000 | 1.000 | 1.000 | 0.975 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 0 retr. | 1.000 | 1.000 | 0.985 | 1.000 | 1.000 | 0.995 | 1.000 | 1.000 | 1.000 | 0.994 | 1.000 | 0.999 | 0.997 | 1.000 | 0.929 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 0 retr. | 1.000 | 1.000 | 0.986 | 0.999 | 1.000 | 0.991 | 1.000 | 1.000 | 1.000 | 0.995 | 1.000 | 0.996 | 0.998 | 1.000 | 0.996 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 0 retr. | 1.000 | 1.000 | 0.983 | 0.998 | 0.999 | 0.998 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.996 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 0 retr. | 1.000 | 1.000 | 0.987 | 0.999 | 1.000 | 0.994 | 1.000 | 1.000 | 1.000 | 0.997 | 1.000 | 0.995 | 0.999 | 1.000 | 0.938 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 0 retr. | 1.000 | 1.000 | 0.982 | 0.999 | 1.000 | 0.991 | 1.000 | 1.000 | 1.000 | 0.995 | 1.000 | 0.995 | 0.998 | 1.000 | 0.959 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 0 retr. | 0.988 | 1.000 | 0.987 | 0.998 | 0.978 | 0.999 | 1.000 | 0.961 | 0.999 | 0.989 | 0.997 | 0.996 | 0.996 | 0.979 | 0.928 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 0 retr. | 1.000 | 1.000 | 0.990 | 0.998 | 1.000 | 0.985 | 1.000 | 1.000 | 1.000 | 0.988 | 1.000 | 0.992 | 0.987 | 1.000 | 0.971 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 0 retr. | 1.000 | 1.000 | 0.987 | 0.999 | 0.999 | 0.992 | 1.000 | 0.991 | 1.000 | 0.997 | 1.000 | 0.999 | 0.998 | 1.000 | 0.996 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1** | native, 0 retr. | 1.000 | 1.000 | 0.989 | 0.998 | 1.000 | 0.989 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.996 | 0.994 | 1.000 | 0.945 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.374 | 0.930 | 0.302 | 0.162 | 0.783 | 0.928 | – | 0.739 | 0.576 | 0.719 | 0.581 | 0.278 | 0.664 | 0.790 | 0.145 | 0.950 | 0.499 |
| **sft-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.982 | 1.000 | 0.966 | 1.000 | 1.000 | 0.957 | 1.000 | 0.960 | 0.999 | 0.995 | 1.000 | 0.986 | 0.974 | 1.000 | 0.993 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 1.000 | 1.000 | 0.990 | 1.000 | 1.000 | 0.985 | 1.000 | 1.000 | 1.000 | 0.995 | 1.000 | 0.996 | 0.994 | 1.000 | 0.894 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1@300** | native, 0 retr. | 0.989 | 1.000 | 0.981 | 0.999 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 0.996 | 0.979 | 1.000 | 0.982 | 1.000 | 0.993 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1@400** | native, 0 retr. | 1.000 | 1.000 | 0.983 | 0.998 | 1.000 | 0.989 | 1.000 | 1.000 | 1.000 | 0.997 | 1.000 | 0.996 | 0.989 | 1.000 | 0.971 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1@500** | native, 0 retr. | 1.000 | 1.000 | 0.987 | 1.000 | 1.000 | 0.994 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 0.995 | 0.994 | 1.000 | 0.972 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-distill-v1@600** | native, 0 retr. | 1.000 | 1.000 | 0.988 | 0.999 | 1.000 | 0.989 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.999 | 0.994 | 1.000 | 0.967 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@0** | native, 0 retr. | 0.382 | 0.942 | 0.235 | 0.225 | 0.797 | 0.864 | – | 0.809 | 0.598 | 0.672 | 0.646 | 0.272 | 0.620 | 0.893 | 0.164 | 0.977 | 0.526 |
| **sft-qwen3.8-27b-v1@1000** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@1250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@1500** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@1750** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@2000** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@2250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@500** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen3.8-27b-v1@750** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.992 | 1.000 | 0.998 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.983 | 1.000 | 0.982 | 0.999 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 0.997 | 1.000 | 0.999 | 0.993 | 1.000 | 0.990 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.944 | 0.815 | 0.975 | 0.916 | 0.963 | 0.986 | 0.783 | 0.937 | 0.823 | 0.959 | 0.926 | 0.430 | 0.848 | 0.917 | 0.568 | 0.753 | 0.940 |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 1.000 | 1.000 | 0.977 | 0.999 | 0.998 | 0.974 | 1.000 | 0.987 | 1.000 | 0.994 | 1.000 | 0.974 | 0.947 | 0.958 | 0.934 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 1.000 | 1.000 | 0.983 | 1.000 | 1.000 | 0.990 | 1.000 | 1.000 | 1.000 | 0.993 | 1.000 | 0.999 | 0.989 | 1.000 | 0.971 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.979 | 1.000 | 0.969 | 1.000 | 1.000 | 0.990 | 1.000 | 1.000 | 1.000 | 0.993 | 1.000 | 0.996 | 0.994 | 1.000 | 0.885 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.997 | 1.000 | 0.977 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 0.994 | 1.000 | 0.996 | 0.994 | 1.000 | 0.949 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 1.000 | 1.000 | 0.987 | 0.999 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 0.998 | 0.987 | 1.000 | 0.952 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 0 retr. | 1.000 | 1.000 | 0.982 | 0.999 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 0.995 | 1.000 | 0.998 | 0.972 | 1.000 | 0.946 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@0** | native, 0 retr. | 0.934 | 0.815 | 0.934 | 0.916 | 0.954 | 0.977 | 0.783 | 0.855 | 0.905 | 0.948 | 0.927 | 0.420 | 0.802 | 0.958 | 0.593 | 0.805 | 0.967 |
| **sft-qwen4-35b-a3b-v1@1000** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@1250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@1500** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@1750** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@2000** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@2250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@250** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.977 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@500** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **sft-qwen4-35b-a3b-v1@750** | native, 0 retr. | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.985 | 1.000 | 1.000 | 1.000 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| **deepseek-v4.1-flash** | protocol, 0 retr. | 0.840 | 0.989 | 0.951 | 0.995 | 0.944 | 0.654 | 0.978 | 0.981 | 0.979 | 0.768 | 0.730 | 0.778 | 0.801 | 1.000 | 0.575 | 1.000 | 0.874 |
| **qwen3-0.6b** | protocol, 0 retr. | – | – | – | – | – | – | – | – | 0.021 | – | – | – | – | – | – | – | – |
| **qwen3-1.7b** | protocol, 0 retr. | – | 0.109 | 0.190 | – | – | 0.000 | – | 0.061 | 0.136 | – | 0.100 | 0.020 | 0.100 | 0.109 | – | 0.150 | – |
| **qwen3-4b** | protocol, 0 retr. | 0.021 | 0.171 | 0.064 | 0.057 | 0.020 | 0.004 | – | 0.071 | 0.229 | 0.028 | 0.056 | 0.110 | 0.245 | 0.139 | – | 0.045 | 0.018 |
| **qwen3-8b** | protocol, 0 retr. | 0.034 | 0.343 | 0.521 | 0.021 | 0.018 | 0.035 | – | 0.093 | 0.514 | 0.034 | 0.142 | 0.118 | 0.466 | 0.443 | 0.001 | 0.584 | 0.137 |
| **qwen3.8-27b** | protocol, 0 retr. | 0.446 | 0.930 | 0.312 | 0.160 | 0.764 | 0.951 | – | 0.759 | 0.619 | 0.656 | 0.643 | 0.269 | 0.583 | 0.831 | 0.166 | 0.923 | 0.559 |
| **qwen4-35b-a3b** | protocol, 0 retr. | 0.901 | 0.771 | 0.935 | 0.937 | 0.941 | 0.980 | 0.804 | 0.958 | 0.832 | 0.947 | 0.922 | 0.413 | 0.893 | 0.958 | 0.723 | 0.771 | 0.981 |

### Why outputs were invalid (after retries)

| Model | Protocol | degenerate | no_result | no_solid | runtime_error | syntax_error | timeout | unsafe_code |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **grpo-qwen3-1.7b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@125** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@175** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@225** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@25** | native, 0 retr. | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@275** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-distill-v1@75** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@125** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@175** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@225** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@25** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@275** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen3.8-27b-v1@75** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@150** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@350** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@450** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@50** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **grpo-qwen4-35b-a3b-distill-v1@550** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **pilot-grpo-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **pilot-sft-qwen3-0.6b** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3-1.7b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@0** | native, 0 retr. | 0.9% | 0.2% | 0.8% | 36.8% | 0.1% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@300** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-control-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@0** | native, 0 retr. | 1.1% | 0.0% | 0.9% | 37.6% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-mix-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@0** | native, 0 retr. | 0.5% | 0.0% | 0.8% | 38.1% | 0.1% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@200** | native, 0 retr. | 0.1% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@300** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@400** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-distill-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@0** | native, 0 retr. | 0.9% | 0.0% | 0.9% | 36.1% | 0.1% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen3.8-27b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@0** | native, 0 retr. | 3.6% | 0.0% | 0.4% | 8.2% | 0.0% | 0.0% | 0.2% |
| **sft-qwen4-35b-a3b-distill-v1@100** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@200** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@300** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@400** | native, 0 retr. | 0.1% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-distill-v1@600** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@0** | native, 0 retr. | 3.6% | 0.1% | 0.2% | 8.2% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@1750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2000** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@2250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@250** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@500** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **sft-qwen4-35b-a3b-v1@750** | native, 0 retr. | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| **deepseek-v4.1-flash** | protocol, 0 retr. | 1.2% | 0.0% | 0.0% | 5.4% | 0.0% | 0.0% | 0.0% |
| **qwen3-0.6b** | protocol, 0 retr. | 0.0% | 0.0% | 0.0% | 58.5% | 41.4% | 0.0% | 0.0% |
| **qwen3-1.7b** | protocol, 0 retr. | 0.0% | 0.0% | 0.1% | 86.8% | 3.0% | 0.0% | 0.0% |
| **qwen3-4b** | protocol, 0 retr. | 0.0% | 0.0% | 0.1% | 81.6% | 2.6% | 0.0% | 0.0% |
| **qwen3-8b** | protocol, 0 retr. | 0.2% | 0.0% | 1.2% | 48.1% | 8.9% | 0.0% | 0.0% |
| **qwen3.8-27b** | protocol, 0 retr. | 0.9% | 0.0% | 0.6% | 36.8% | 0.1% | 0.0% | 0.0% |
| **qwen4-35b-a3b** | protocol, 0 retr. | 3.6% | 0.0% | 0.2% | 7.8% | 0.0% | 0.0% | 0.1% |

## Training runs

Headline metric at each evaluated checkpoint.

### grpo-qwen3.8-27b-distill-v1 (grpo, base: Qwen/Qwen3.8-27B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 17.9% | 48.0% | 0.326 | 0.308 | 0.996 |
| **25** | 18.5% | 52.0% | 0.324 | 0.316 | 0.995 |
| **50** | 19.5% | 52.0% | 0.335 | 0.324 | 0.996 |
| **75** | 14.2% | 40.0% | 0.338 | 0.329 | 0.997 |
| **100** | 15.6% | 44.0% | 0.327 | 0.338 | 0.998 |
| **125** | 14.9% | 44.0% | 0.336 | 0.329 | 0.997 |
| **150** | 12.6% | 36.0% | 0.338 | 0.333 | 0.999 |
| **175** | 11.9% | 40.0% | 0.337 | 0.345 | 0.998 |
| **200** | 12.9% | 36.0% | 0.339 | 0.356 | 0.999 |
| **225** | 11.3% | 48.0% | 0.342 | 0.367 | 0.999 |
| **250** | 11.3% | 52.0% | 0.342 | 0.384 | 0.998 |
| **275** | 9.6% | 44.0% | 0.322 | 0.398 | 0.998 |
| **300** | 8.3% | 52.0% | 0.336 | 0.415 | 0.997 |

### grpo-qwen3.8-27b-v1 (grpo, base: Qwen/Qwen3.8-27B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 11.6% | 20.0% | 0.214 | 0.644 | 1.000 |
| **25** | 12.3% | 20.0% | 0.222 | 0.640 | 1.000 |
| **50** | 11.9% | 20.0% | 0.227 | 0.637 | 1.000 |
| **75** | 10.9% | 20.0% | 0.229 | 0.634 | 1.000 |
| **100** | 8.3% | 24.0% | 0.230 | 0.634 | 1.000 |
| **125** | 7.9% | 24.0% | 0.230 | 0.633 | 1.000 |
| **150** | 8.9% | 24.0% | 0.234 | 0.635 | 1.000 |
| **175** | 10.6% | 16.0% | 0.236 | 0.631 | 1.000 |
| **200** | 10.6% | 20.0% | 0.242 | 0.630 | 1.000 |
| **225** | 9.9% | 24.0% | 0.246 | 0.617 | 1.000 |
| **250** | 8.6% | 28.0% | 0.239 | 0.620 | 1.000 |
| **275** | 7.3% | 32.0% | 0.239 | 0.622 | 1.000 |
| **300** | 7.6% | 36.0% | 0.235 | 0.619 | 1.000 |

### grpo-qwen4-35b-a3b-distill-v1 (grpo, base: Qwen/Qwen4-35B-A3B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 14.6% | 52.0% | 0.346 | 0.318 | 0.997 |
| **50** | 12.9% | 52.0% | 0.340 | 0.319 | 0.998 |
| **100** | 11.3% | 44.0% | 0.342 | 0.324 | 0.998 |
| **150** | 11.3% | 56.0% | 0.355 | 0.336 | 0.997 |
| **200** | 9.3% | 60.0% | 0.356 | 0.335 | 0.998 |
| **250** | 8.9% | 68.0% | 0.355 | 0.342 | 0.999 |
| **300** | 7.9% | 56.0% | 0.344 | 0.341 | 0.999 |
| **350** | 6.0% | 56.0% | 0.344 | 0.342 | 0.999 |
| **400** | 6.6% | 52.0% | 0.351 | 0.347 | 0.999 |
| **450** | 7.3% | 60.0% | 0.353 | 0.354 | 0.997 |
| **500** | 9.3% | 60.0% | 0.346 | 0.360 | 0.999 |
| **550** | 7.6% | 56.0% | 0.352 | 0.369 | 0.996 |
| **600** | 7.3% | 48.0% | 0.338 | 0.372 | 0.997 |

### sft-qwen3.8-27b-distill-control-v1 (sft, base: Qwen/Qwen3.8-27B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 29.8% | 36.0% | 0.264 | 0.190 | 0.564 |
| **100** | 23.2% | 28.0% | 0.259 | 0.424 | 0.996 |
| **200** | 28.1% | 28.0% | 0.303 | 0.472 | 1.000 |
| **300** | 22.8% | 36.0% | 0.304 | 0.493 | 1.000 |
| **400** | 20.9% | 36.0% | 0.310 | 0.510 | 1.000 |
| **500** | 26.2% | 44.0% | 0.305 | 0.481 | 1.000 |
| **600** | 23.8% | 40.0% | 0.311 | 0.486 | 1.000 |
| **618** | 23.5% | 40.0% | 0.312 | 0.486 | 1.000 |

### sft-qwen3.8-27b-distill-mix-v1 (sft, base: Qwen/Qwen3.8-27B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 29.8% | 36.0% | 0.256 | 0.192 | 0.556 |
| **250** | 14.2% | 36.0% | 0.216 | 0.582 | 0.988 |
| **500** | 16.9% | 28.0% | 0.220 | 0.597 | 0.995 |
| **750** | 13.9% | 40.0% | 0.219 | 0.607 | 0.998 |
| **1000** | 15.9% | 32.0% | 0.231 | 0.620 | 0.993 |
| **1250** | 13.9% | 40.0% | 0.219 | 0.619 | 0.994 |
| **1500** | 15.2% | 36.0% | 0.225 | 0.629 | 0.998 |
| **1750** | 13.6% | 40.0% | 0.217 | 0.635 | 0.998 |
| **2000** | 10.6% | 40.0% | 0.220 | 0.635 | 0.995 |
| **2250** | 11.9% | 40.0% | 0.211 | 0.636 | 0.995 |
| **2276** | 10.9% | 40.0% | 0.214 | 0.635 | 0.995 |

### sft-qwen3.8-27b-distill-v1 (sft, base: Qwen/Qwen3.8-27B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 31.8% | 36.0% | 0.262 | 0.190 | 0.556 |
| **100** | 24.5% | 44.0% | 0.328 | 0.317 | 0.989 |
| **200** | 21.2% | 40.0% | 0.319 | 0.313 | 0.992 |
| **300** | 23.2% | 48.0% | 0.337 | 0.304 | 0.995 |
| **400** | 20.5% | 52.0% | 0.319 | 0.312 | 0.996 |
| **500** | 18.2% | 56.0% | 0.328 | 0.307 | 0.996 |
| **600** | 17.9% | 48.0% | 0.326 | 0.318 | 0.996 |
| **618** | 16.9% | 48.0% | 0.326 | 0.309 | 0.995 |

### sft-qwen3.8-27b-v1 (sft, base: Qwen/Qwen3.8-27B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 30.5% | 32.0% | 0.260 | 0.193 | 0.568 |
| **250** | 9.9% | 4.0% | 0.201 | 0.577 | 0.999 |
| **500** | 12.9% | 36.0% | 0.204 | 0.599 | 1.000 |
| **750** | 8.6% | 40.0% | 0.204 | 0.613 | 0.999 |
| **1000** | 14.2% | 12.0% | 0.213 | 0.617 | 1.000 |
| **1250** | 16.2% | 20.0% | 0.201 | 0.621 | 1.000 |
| **1500** | 8.6% | 20.0% | 0.202 | 0.625 | 1.000 |
| **1750** | 12.3% | 24.0% | 0.207 | 0.620 | 1.000 |
| **2000** | 10.6% | 16.0% | 0.220 | 0.633 | 1.000 |
| **2250** | 11.3% | 20.0% | 0.215 | 0.646 | 1.000 |
| **2276** | 9.9% | 20.0% | 0.218 | 0.641 | 1.000 |

### sft-qwen4-35b-a3b-distill-v1 (sft, base: Qwen/Qwen4-35B-A3B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 11.3% | 44.0% | 0.343 | 0.267 | 0.853 |
| **100** | 17.5% | 52.0% | 0.341 | 0.308 | 0.985 |
| **200** | 17.2% | 44.0% | 0.338 | 0.307 | 0.996 |
| **300** | 18.5% | 60.0% | 0.334 | 0.314 | 0.989 |
| **400** | 15.9% | 48.0% | 0.343 | 0.323 | 0.994 |
| **500** | 14.6% | 48.0% | 0.350 | 0.315 | 0.995 |
| **600** | 12.6% | 56.0% | 0.348 | 0.322 | 0.994 |
| **618** | 14.9% | 52.0% | 0.350 | 0.313 | 0.996 |

### sft-qwen4-35b-a3b-v1 (sft, base: Qwen/Qwen4-35B-A3B)

| Step | t2cb IR | cqe pass | cadprompt IoU_all | deepcad IoU_all | synth IoU_all |
|---|---:|---:|---:|---:|---:|
| **0** | 10.9% | 48.0% | 0.351 | 0.273 | 0.854 |
| **250** | 9.3% | 32.0% | 0.214 | 0.593 | 0.998 |
| **500** | 10.6% | 36.0% | 0.220 | 0.606 | 0.999 |
| **750** | 8.9% | 16.0% | 0.216 | 0.620 | 0.999 |
| **1000** | 9.9% | 12.0% | 0.222 | 0.613 | 1.000 |
| **1250** | 7.0% | 16.0% | 0.220 | 0.622 | 1.000 |
| **1500** | 8.9% | 24.0% | 0.223 | 0.621 | 1.000 |
| **1750** | 8.3% | 20.0% | 0.220 | 0.630 | 1.000 |
| **2000** | 7.0% | 24.0% | 0.221 | 0.632 | 1.000 |
| **2250** | 8.9% | 20.0% | 0.221 | 0.633 | 1.000 |
| **2276** | 11.3% | 20.0% | 0.222 | 0.632 | 1.000 |
