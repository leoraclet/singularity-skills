# Edge AI and TinyML: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [LiteRT for Microcontrollers](https://ai.google.dev/edge/litert/microcontrollers/overview) — formerly TensorFlow Lite Micro; porting, op resolver, arena sizing.
- [LiteRT post-training quantization](https://ai.google.dev/edge/litert/models/post_training_quantization) — full-integer int8, representative dataset, 16x8.
- [ExecuTorch documentation](https://docs.pytorch.org/executorch/stable/index.html) — export, quantization (PT2E), Arm Ethos-U and Cortex-M backends.
- [CMSIS-NN](https://arm-software.github.io/CMSIS-NN/latest/) — optimized int8/int16 kernels for Cortex-M (DSP/Helium).
- [Arm Ethos-U Vela compiler](https://pypi.org/project/ethos-u-vela/) — compile TFLite for Ethos-U55/U65/U85, operator support report.
- [ST Edge AI Developer Cloud and Core](https://stedgeai-dc.st.com/) — benchmark models on real STM32 boards remotely; X-CUBE-AI successor tooling.
- [ESP-DL documentation](https://docs.espressif.com/projects/esp-dl/en/latest/) — ESP32-S3/P4 deployment, ESP-PPQ quantization.
- [MLPerf Tiny (MLCommons)](https://mlcommons.org/benchmarks/inference-tiny/) — benchmark rules, reference models, results rounds.
- [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) — risk classification of AI systems (verify application dates).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| MCU inference runtime | [tflite-micro](https://github.com/tensorflow/tflite-micro) | Apache-2.0; widest MCU support |
| PyTorch to edge | [ExecuTorch](https://github.com/pytorch/executorch) | BSD-3-Clause; Ethos-U, Cortex-M, mobile backends |
| Cortex-M kernels | [CMSIS-NN](https://github.com/ARM-software/CMSIS-NN) | Apache-2.0 |
| ESP32 inference | [ESP-DL](https://github.com/espressif/esp-dl) | MIT |
| End-to-end platform | [Edge Impulse](https://edgeimpulse.com/) | Free developer tier, paid enterprise; exports open C++ SDK |
| STM32 deployment | ST Edge AI Core / STM32Cube.AI (via [Developer Cloud](https://stedgeai-dc.st.com/home) or st.com download) | Free (ST license, account); model zoo on GitHub |
| Model graph inspection | [Netron](https://github.com/lutzroeder/netron) | MIT; find float ops, shapes |
| Hailo accelerators | [HailoRT](https://github.com/hailo-ai/hailort) | Runtime open source; Dataflow Compiler needs a Hailo account |
| Energy measurement | [Nordic PPK2](https://www.nordicsemi.com/Products/Development-hardware/Power-Profiler-Kit-2) | Low-cost (paid hardware), free software |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for TFLM, ExecuTorch, Vela, ST Edge AI or Edge Impulse; use their Python APIs/CLIs (Edge Impulse has a REST API and CLI). For flashing and reading results from the board, see the probe MCP servers in `mcu-bringup-debug`.

## Learning (books, courses, guides)
- [Harvard/edX Tiny Machine Learning (TinyML) series](https://www.edx.org/certificates/professional-certificate/harvardx-tiny-machine-learning) — free to audit; data, training, deployment.
- [Machine Learning Systems (Harvard CS249r, open book)](https://mlsysbook.ai/) — on-device ML systems, quantization, benchmarking.
- [Edge Impulse docs and tutorials](https://docs.edgeimpulse.com/) — data forwarder, DSP blocks, deployment.
- [ST STM32 model zoo](https://github.com/STMicroelectronics/stm32ai-modelzoo) — pretrained models with measured STM32 footprints.

## Quick references and cheat sheets
- [TFLM supported ops](https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/micro_mutable_op_resolver.h) — the op list you can register.
- [MLPerf Tiny reference implementations](https://github.com/mlcommons/tiny) — models, datasets, EnergyRunner harness.

## Communities / where experts answer
- [Edge AI Foundation (formerly tinyML Foundation)](https://www.edgeaifoundation.org/) — talks, forums, events.
- [Edge Impulse forum](https://forum.edgeimpulse.com/) — staff answer deployment questions.
- [ST Community: Edge AI](https://community.st.com/t5/edge-ai/bd-p/edge-ai-forum) — STM32 AI tooling.
