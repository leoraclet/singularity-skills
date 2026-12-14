# Computer Vision: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OpenCV docs](https://docs.opencv.org/4.x/) — calibration (`calib3d`), features, stereo, DNN module tutorials.
- [COCO detection evaluation](https://cocodataset.org/#detection-eval) — mAP@[.50:.95], AP small/medium/large definitions.
- [ONNX Runtime docs](https://onnxruntime.ai/docs/) — execution providers, quantization, model parity.
- [NVIDIA TensorRT docs](https://docs.nvidia.com/deeplearning/tensorrt/latest/) — FP16/INT8 calibration, Jetson deployment.
- [OpenVINO docs](https://docs.openvino.ai/) — Intel CPU/GPU/NPU inference, NNCF quantization.
- [EMVA 1288 standard](https://www.emva.org/standards-technology/emva-1288/) — comparable camera sensor characterization.
- [GenICam standard](https://www.emva.org/standards-technology/genicam/) — camera control and GigE/USB3 Vision feature naming.
- [RF-DETR README, License section](https://github.com/roboflow/rf-detr#license) — which sizes are Apache-2.0 vs PML 1.0 (checked Nov 2026).
- [Ultralytics licensing](https://www.ultralytics.com/license) — AGPL-3.0 vs Enterprise for YOLOv8/11/26.
- [CNIL: video protection and surveillance](https://www.cnil.fr/fr/videoprotection-quelles-sont-les-dispositions-applicables) — French rules for cameras filming people.
- [EU AI Act, Regulation 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) — Art. 5 prohibitions, Annex III biometric high-risk systems.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Classical CV | [OpenCV](https://github.com/opencv/opencv) | Apache-2.0; calibration, features, stereo, DNN |
| Detection (permissive) | [RF-DETR](https://github.com/roboflow/rf-detr), [RT-DETR](https://github.com/lyuwenyu/RT-DETR), [D-FINE](https://github.com/Peterande/D-FINE) | Apache-2.0 (check per-size weights for RF-DETR) |
| Detection (AGPL) | [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) | AGPL-3.0 or paid Enterprise license |
| Detection/segmentation baselines | [Detectron2](https://github.com/facebookresearch/detectron2) | Apache-2.0; Mask R-CNN family |
| Promptable segmentation | [SAM 2](https://github.com/facebookresearch/sam2), [SAM 3](https://github.com/facebookresearch/sam3) | Apache-2.0 / Meta SAM License |
| Backbones | [DINOv2](https://github.com/facebookresearch/dinov2), [DINOv3](https://github.com/facebookresearch/dinov3) | Apache-2.0 / Meta DINOv3 License |
| Feature matching | [LightGlue](https://github.com/cvg/LightGlue) | Apache-2.0; with SuperPoint/DISK/ALIKED |
| Labeling | [CVAT](https://github.com/cvat-ai/cvat), [Label Studio](https://github.com/HumanSignal/label-studio) | MIT / Apache-2.0; self-hostable |
| Dataset inspection | [FiftyOne](https://github.com/voxel51/fiftyone) | Apache-2.0; label errors, duplicates, eval browser |
| Augmentation | [Kornia](https://github.com/kornia/kornia), [AlbumentationsX](https://github.com/albumentations-team/albumentationsx) | Apache-2.0 / AGPL-3.0 or commercial |
| Small-object inference | [SAHI](https://github.com/obss/sahi) | MIT; sliced inference |
| Metrics | [TorchMetrics](https://github.com/Lightning-AI/torchmetrics) | Apache-2.0; COCO-style mAP, IoU, Dice |
| Post-processing, tracking, annotation | [supervision](https://github.com/roboflow/supervision) | MIT; ByteTrack, zones, drawing |
| Edge inference | [TensorRT](https://github.com/NVIDIA/TensorRT), [OpenVINO](https://github.com/openvinotoolkit/openvino) | Apache-2.0 (TensorRT OSS parts) |
| Camera acquisition | [Harvesters](https://github.com/genicam/harvesters) | Apache-2.0; GenICam GenTL consumer |
| Industrial vision suites | MVTec HALCON, Cognex VisionPro (paid) | Industry standard for factory inspection |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Find models, datasets, licenses on the Hub | [hf-mcp-server](https://github.com/huggingface/hf-mcp-server) | Official (Hugging Face), MIT; check each model card's license before use |

No mature MCP server for OpenCV, CVAT or Label Studio as of Nov 2026; script them in Python (CVAT and Label Studio have REST APIs and SDKs).

## Learning (books, courses, guides)
- Richard Szeliski, [*Computer Vision: Algorithms and Applications*, 2nd ed.](https://szeliski.org/Book/) (free PDF) — geometry, features, stereo, recognition.
- Hartley and Zisserman, *Multiple View Geometry in Computer Vision* (2nd ed., 2004) — homography, epipolar geometry, calibration.
- [Stanford CS231n](https://cs231n.stanford.edu/) — CNNs, detection, segmentation.
- [Edmund Optics: imaging and machine vision resources](https://www.edmundoptics.com/knowledge-center/) — lens, resolution, lighting application notes.

## Quick references and cheat sheets
- [OpenCV camera calibration tutorial](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html) — checkerboard, reprojection error, undistortion.
- [OpenCV ChArUco calibration](https://docs.opencv.org/4.x/da/d13/tutorial_aruco_calibration.html) — board-based calibration with partial views.

## Communities / where experts answer
- [OpenCV Forum](https://forum.opencv.org/) — classical CV and OpenCV API questions.
- [r/computervision](https://www.reddit.com/r/computervision/) — model choice, deployment, datasets.
- [Hugging Face Forums](https://discuss.huggingface.co/) — vision transformers and fine-tuning.
