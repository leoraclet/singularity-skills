---
name: edge-ai-tinyml
description: Machine learning on microcontrollers and edge devices - model selection under RAM/flash budgets, int8 quantization, LiteRT for Microcontrollers (TensorFlow Lite Micro), ExecuTorch, Edge Impulse, ST Edge AI (STM32Cube.AI), ESP-DL, CMSIS-NN, NPUs (Arm Ethos-U, STM32N6 Neural-ART, Raspberry Pi AI kits with Hailo, Coral), on-device data collection, and benchmarking latency, RAM, flash and energy (MLPerf Tiny). Use when deploying a neural network to an MCU or SBC, a model does not fit in RAM or flash, accuracy drops after quantization, choosing an inference runtime or accelerator, building keyword spotting, anomaly detection, vibration or vision on a device, or measuring inference performance on target. Mots-clés FR — IA embarquée, apprentissage automatique sur microcontrôleur, réseau de neurones embarqué, quantification, modèle trop gros pour la RAM, inférence en périphérie, détection d'anomalie, reconnaissance vocale embarquée, carte de développement, micrologiciel
license: MIT
---

# Edge AI and TinyML

Model training, evals and data hygiene in general: `ml-engineering`. This skill covers getting
a model to run, correctly and within budget, on the target.

## 1. Budget first, model second

Write down before choosing a model: flash for weights, peak RAM (tensor arena + app + stacks),
latency per inference, inference rate, energy per inference (battery life), and the accuracy
floor that makes the product useful. Rules of thumb (int8):

| Target | Flash / RAM | Realistic models |
|---|---|---|
| Cortex-M0+/M4, 64-256 KB RAM | < 250 KB weights, < 100 KB arena | KWS DS-CNN, anomaly autoencoder, small 1D CNN on IMU, decision trees |
| Cortex-M7/M33/M55 + Helium, 0.5-2 MB RAM | 1-2 MB | 96-160 px MobileNet-class, person detection, small YOLO variants |
| MCU + NPU (Ethos-U55/U65/U85, STM32N6, ESP32-P4 class) | 2-8 MB, external PSRAM/flash | Real-time detection at 224+ px, small transformers on U85 |
| Linux SBC + accelerator (Hailo, Pi AI Camera IMX500, Jetson) | GBs | Full detection/segmentation, small LLM/VLM on Hailo-10H class |

Weights int8 ≈ 1 byte/param. Peak RAM is the largest pair of simultaneously live activation
tensors, not total model size: shrink input resolution and early-layer channels first.
Don't use ML if thresholds, an FFT plus rules, or a small classical model meet the floor:
measure that baseline first.

## 2. Data from the device

- Collect with the **production sensor, mounting, sample rate and front-end filtering**. A model
  trained on phone accelerometer data will fail on your MEMS part at a different ODR.
- Log raw data over USB/UART/BLE to the host (Edge Impulse data forwarder, or your own CSV/
  binary framing); include negatives and edge cases (noise, other users, temperature extremes).
- Split train/val/test by **device and session**, not by random window, or windows from the same
  recording leak across splits and accuracy is fiction.
- Feature extraction (MFCC/log-mel, spectral bins) must be bit-identical on host and target: use
  the same library (CMSIS-DSP, the runtime's preprocessing ops) or test against golden vectors.

## 3. Quantize properly

1. Default: **full-integer int8 post-training quantization** (weights per-channel, activations
   per-tensor) with a **representative dataset** of 100-500 real samples. Float fallback ops on an
   MCU without an FPU or NPU are 10-50x slower: check the converted graph has none.
2. Accuracy drop > 1-2 points: check the calibration data matches deployment, look for outlier
   activations (clip/ReLU6), keep first/last layer at higher precision if the runtime allows,
   then use **quantization-aware training** (TF Model Optimization, PyTorch PT2E QAT).
3. int16 activations / int8 weights (16x8) for audio models sensitive to dynamic range, if the
   kernels exist on your runtime (check; often slower).
4. Compare quantized vs float output on the test set **on the target**, not only in Python.

## 4. Pick the runtime

| Situation | Runtime |
|---|---|
| Generic Cortex-M, Keras/TF model | **LiteRT for Microcontrollers** (TFLM, repo still `tflite-micro`) + CMSIS-NN kernels |
| PyTorch model, Cortex-M or Ethos-U | **ExecuTorch** (Arm backend: Vela for Ethos-U, CMSIS-NN for Cortex-M) |
| STM32 (incl. STM32N6 NPU) | **ST Edge AI Core** / STM32Cube.AI (X-CUBE-AI); import TFLite/ONNX/Keras, report RAM/flash before you buy |
| ESP32-S3 / ESP32-P4 | **ESP-DL** with ESP-PPQ quantizer (`.espdl` models) or LiteRT Micro with ESP-NN |
| Fast end-to-end product prototype, team without ML depth | **Edge Impulse** (Qualcomm company; free tier for developers, paid enterprise; check current terms); exports C++ library |
| Ethos-U NPU from TFLite | Compile with **Vela**; unsupported ops fall back to the CPU, check the Vela report |
| NXP MCU (eIQ Neutron NPU) | eIQ Toolkit / eIQ Time Series Studio |
| Linux SBC accelerators | Hailo (HailoRT, Dataflow Compiler), Pi AI Camera (IMX500 tools), Coral Edge TPU is legacy (compiler unmaintained since 2021, runtime repos archived: avoid for new designs) |

Prefer the runtime your silicon vendor optimizes; benchmark at least two on the actual board
before committing.

## 5. Integrate on the MCU

- Tensor arena: start large, run once, read the used size (`arena_used_bytes()` in TFLM), then
  set arena = used + 10-20%. Place it in the fastest RAM (DTCM/SRAM, not cached external PSRAM)
  if it fits; put weights in internal flash or XIP with cache enabled.
- Register only the ops you use (`MicroMutableOpResolver`) to save flash; mismatched op versions
  fail at `AllocateTensors()`: check its return status.
- Run inference in a dedicated task with a known stack size; never in an ISR. Double-buffer
  sensor DMA so capture continues during inference (`rtos-concurrency`).
- Store the model as an aligned const array (16-byte alignment, `alignas(16)`), and version it with the firmware; OTA
  model-only updates need a header with hash and schema version (`bootloaders-ota`).

## 6. Benchmark on target

Measure, on the production board and clock: latency (DWT cycle counter or GPIO toggle on a
scope/logic analyzer), peak RAM (arena used + stack watermark), flash (map file), energy per
inference (power analyzer: Joulescope, Nordic PPK2, Otii; `low-power-embedded`). Report
median and worst case over at least 100 runs, warm caches stated. Use **MLPerf Tiny** reference
models (KWS, visual wake words, image classification, anomaly detection) for cross-platform
comparison and check the latest results round on mlcommons.org before quoting numbers.

## 7. Validate in the field

Track on-device: inference confidence histogram, class rates, and a sampled raw-data upload
(opt-in, GDPR-aware for audio/camera: `gdpr-compliance`). Distribution drift shows up as
confidence collapse before accuracy reports do. EU AI Act: most embedded classifiers are
minimal-risk, but biometric, safety-component or worker-monitoring uses can be high-risk;
check the classification before shipping.

## Traps

| Trap | Fix |
|---|---|
| Accuracy measured on random-window splits | Split by device/session |
| Float ops left in "int8" model | Full-integer conversion, inspect graph (Netron) |
| Preprocessing differs host vs device | Golden-vector test of features on target |
| Arena in external PSRAM | 2-10x slower: move hot tensors to internal RAM |
| Op unsupported on NPU | Silent CPU fallback: read Vela/ST Edge AI report, replace op |
| Benchmark at debug build / wrong clock | `-O2`/`-Os`, production clock, caches on |
| Picking the model before the budget | Fails late; do Section 1 first |

LLMs on desktops, workstations and servers (GGUF, vLLM, MLX): see `local-llm-inference`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The budget table is written and met with headroom on the production board; the int8 model's
on-target accuracy on a device/session-split test set is within the agreed drop of float;
latency, peak RAM, flash and energy per inference are measured on hardware (median and worst
case); preprocessing matches host golden vectors; the model is versioned with the firmware.
