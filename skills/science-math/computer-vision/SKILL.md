---
name: computer-vision
description: Image and video understanding that works outside the demo — classical OpenCV pipelines (calibration, homography, stereo depth), deep-learning detection and segmentation (YOLO AGPL licensing vs Apache alternatives like RF-DETR, SAM, DINOv2), labeling (CVAT), metrics (IoU, mAP), deployment (ONNX, TensorRT), machine-vision camera and lighting selection, and privacy for faces and plates under GDPR and the EU AI Act. Use when writing OpenCV code, calibrating a camera, training a detector or segmenter, labeling images, exporting a vision model to edge hardware, specifying a camera and lighting for inspection, or processing images of people. Also for model licenses in commercial or closed-source products. Mots-clés FR — vision par ordinateur, traitement d'images, OpenCV, étalonnage de caméra, détection d'objets, segmentation d'images, annotation d'images, apprentissage profond, déploiement embarqué, vision industrielle, RGPD, reconnaissance de plaques, licence des modèles, usage commercial
license: MIT
---

# Computer Vision

Most vision failures are data and optics failures, not model failures: fix lighting, camera,
and labels before changing the architecture. General ML methodology (splits, leakage,
baselines, tracking) is in `ml-engineering`; filtering theory in `signal-processing`; robot
perception and TF frames in `robotics-ros2`.

## 1. Classical or deep learning?

| Situation | Default |
|---|---|
| Controlled lighting, fixed part, measure/locate/count | Classical: threshold, morphology, contours, template/feature matching, calibrated measurement |
| Natural scenes, variable appearance, many classes | Deep learning detector/segmenter |
| Few labels, new classes | Foundation model features (DINOv2/v3) + small head, or zero-shot (SAM 3 text prompts, open-vocabulary detectors) to bootstrap labels |
| Geometry (pose, depth, mosaics) | Classical geometry (calibration, PnP, homography, stereo), possibly with learned features |

Try the classical baseline on 20 real images first; if it works under all lighting cases, ship it.

## 2. Classical pipeline rules (OpenCV)

- OpenCV loads **BGR**, uint8, shape (H, W, C); most DL models expect RGB float. Convert
  explicitly; this is the most common preprocessing bug.
- **Calibration**: fix focus, zoom, and aperture first (tape them); any change invalidates it.
  Use a ChArUco board (robust to partial views) or a rigid, flat checkerboard; 15-30 images
  covering the whole frame, corners, and tilts up to ~45 degrees. Good RMS reprojection error
  is below ~0.5 px (well-made setups reach ~0.1-0.3 px); higher means blur, a non-flat board, or
  bad corner detection. Check per-image error and drop outliers.
- Undistort with `getOptimalNewCameraMatrix` + `initUndistortRectifyMap`/`remap` (compute maps
  once, reuse per frame). Wide-angle lenses (over ~100 degrees) need the `fisheye` model.
- Filtering: Gaussian for noise, median for salt-and-pepper, bilateral to keep edges; blur
  before Canny/thresholding. Adaptive threshold or Otsu instead of fixed values when lighting drifts.
- Features: ORB (fast, free), SIFT (free since the patent expired, in main OpenCV), AKAZE;
  ratio test (~0.7-0.8) then RANSAC. Learned matchers (SuperPoint + LightGlue) for hard cases.
- Homography only for planar scenes or pure camera rotation; ≥ 4 correspondences, RANSAC,
  check the inlier ratio before trusting it.
- Stereo: depth error grows with distance squared (dZ ≈ Z² · d_disp / (f · B)); widen baseline
  B for range, narrow it for close work. Rectify from calibration, then SGBM; validate on a
  target at known distances.
- Measurement in mm needs calibration + known plane (or telecentric lens); report uncertainty.

## 3. Deep learning: model and license choice

Check the license of code **and** weights before training anything for a product.

| Model family | License (verify current) | Note |
|---|---|---|
| Ultralytics YOLO (v5, v8, 11, 26) | AGPL-3.0; Enterprise license for closed source | Ultralytics treats trained weights and integrating apps as covered: closed product needs a paid license |
| RF-DETR (Roboflow) | Apache-2.0 for N/S/M/L detection and all Seg sizes; Atto/Femto/Pico/XL/2XL detection (`rfdetr[plus]`) under Roboflow PML 1.0 (self-hosted commercial use needs Enterprise) | Strong accuracy/latency, DINOv2 backbone |
| RT-DETR, D-FINE, YOLOX | Apache-2.0 | Permissive real-time detectors |
| Detectron2, torchvision models | Apache-2.0 / BSD-3 | Mask R-CNN, Faster R-CNN baselines |
| SAM / SAM 2 | Apache-2.0 | Promptable segmentation, video tracking (SAM 2) |
| SAM 3 | Meta custom SAM License (commercial allowed with restrictions) | Text/concept prompts; read the license |
| DINOv2 / DINOv3 | Apache-2.0 / Meta custom DINOv3 License | Frozen backbones for classification, retrieval, dense features |

- Fine-tune from pretrained weights; training from scratch rarely pays below ~100k images.
- Input resolution must keep the smallest object at ≥ ~10-16 px after resizing; otherwise tile
  (SAHI-style slicing) or crop regions.
- Hyperparameters: start from the framework defaults; change data before changing the model.

## 4. Dataset and labeling

1. Collect from the **deployment camera, site, and conditions** (all shifts, seasons, lighting,
   dirt). Web images do not represent your line camera.
2. Write a labeling guide: class definitions with positive/negative examples, occlusion and
   truncation rules, minimum box size, "ignore" regions. Version it.
3. Label with CVAT or Label Studio; pre-label with the current model or SAM and have humans
   correct. Double-label 5-10% and measure agreement (box IoU, class match); disagreement
   above ~10% means the guide is ambiguous.
4. Split by **scene/camera/day/part batch**, never random frames from the same video
   (near-duplicates leak). Keep a hard-case test set that grows with every field failure.
5. Inspect data and errors visually (FiftyOne): find mislabeled boxes, duplicates, class imbalance.
- Augmentation mirrors real variation only: photometric (brightness, blur, noise, JPEG) and
  geometric that the camera can produce. No horizontal flip when left/right matters (text,
  asymmetric parts); boxes/masks/keypoints must be transformed with the image. Albumentations'
  maintained successor AlbumentationsX is AGPL-3.0 (legacy MIT version archived); Kornia and
  torchvision v2 transforms are permissive.

## 5. Evaluation

- IoU = overlap / union. Detection mAP: COCO mAP@[.50:.95] (stricter, rewards localization)
  vs mAP@.50 (VOC style); state which, plus per-class AP and AP for small objects.
- mAP is threshold-free; the product runs at one confidence threshold. Report precision and
  recall at the chosen threshold, chosen on validation from error costs.
- Segmentation: mIoU / Dice per class; instance segmentation: mask AP. Tracking: HOTA, IDF1.
- Use one evaluator (pycocotools or torchmetrics) for all models; numbers from different
  scripts are not comparable.
- Measure latency on the target device with the real pre/post-processing (resize, NMS), batch
  size 1, after warm-up; report p50 and p99.

## 6. Deployment

1. Export to ONNX (static shapes when the runtime prefers them); run the same 50 images
   through PyTorch and ONNX Runtime and compare outputs (max abs difference, same detections).
2. Target runtime: TensorRT on NVIDIA (Jetson, GPUs), OpenVINO on Intel CPU/iGPU/NPU,
   ONNX Runtime as the portable default, LiteRT (TFLite)/Core ML/vendor NPU SDKs on mobile and
   MCUs.
3. FP16 is usually free accuracy-wise; INT8 needs a calibration set (~500-1000 representative
   images) and an accuracy re-check on the test set. Reject an mAP drop over ~1 point unless the
   latency is needed.
4. Pre-processing parity (color order, letterbox padding, normalization, resize interpolation)
   between training and deployment; log a sample of deployed inputs to catch drift.
5. Monitor in production: confidence distribution, detection counts per hour, camera health
   (blur, exposure, blocked lens).

## 7. Camera, lens, and lighting (machine vision)

- **Resolution**: pixels across = field of view / smallest feature × pixels per feature
  (≥ 3-4 px to detect a defect; measurement needs more, or sub-pixel edge fitting). Add margin.
- **Shutter**: global shutter for moving objects; rolling shutter skews them. Motion blur in px
  = speed × exposure / (FOV / pixels across); keep under ~1 px (short exposure + strobe).
- **Sensor**: mono for measurement and low light (no Bayer loss); color only when color is the
  signal. Compare sensors with EMVA 1288 data (quantum efficiency, read noise, full well).
- **Lens**: focal length ≈ working distance × sensor width / FOV width; lens resolution must
  match pixel size; telecentric lens for gauging (no perspective error); depth of field grows
  with f-number but diffraction limits sharpness.
- **Interface**: GigE Vision (long cables, PoE), USB3 Vision (simple, ≤ ~3-5 m), GenICam
  standard features; Harvesters or vendor SDKs to acquire.
- **Lighting** is the first-order design choice: backlight for silhouettes and dimensions,
  dome/diffuse for shiny curved parts, coaxial for flat reflective surfaces, low-angle
  dark-field for scratches and embossing, structured light/laser line for 3D. Shield ambient
  light (enclosure, strobed monochrome LED + matching bandpass filter).
- Optical safety: high-power LEDs fall under photobiological safety (IEC 62471); laser
  projectors under IEC 60825-1: prefer Class 1/2; Class 3R and above needs interlocks,
  signage, and a laser safety assessment at the workplace.

## 8. Privacy: faces, people, and licence plates

Images where a person or plate is identifiable are personal data (GDPR). Information, not legal
advice: involve the DPO for any deployment; see `gdpr-compliance`.
- Minimize at the edge: blur/mask faces and plates before storage or upload; store counts or
  events instead of frames when that serves the purpose; short retention.
- Face recognition (biometric templates for identification) is special-category data (Art. 9);
  in France the CNIL treats it as exceptional and needing a specific legal basis.
  Video surveillance of public or work spaces has CNIL rules (information signs, retention,
  access) and usually requires a DPIA (systematic monitoring).
- EU AI Act: building face databases by untargeted scraping of internet/CCTV images,
  emotion recognition at work or school, and real-time remote biometric identification by law
  enforcement in public spaces (narrow exceptions) are prohibited; other biometric
  identification systems are high-risk. Do not train on scraped face datasets.
- Datasets with people: document source, consent or legal basis, and licence; honor deletion.

## Traps

| Trap | Fix |
|---|---|
| BGR/RGB mixup, wrong normalization | Assert channel order; run parity test |
| Random frame split from videos | Split by video/scene/day |
| Calibration with autofocus on | Lock focus; recalibrate after lens change |
| Training images from a different camera than deployment | Collect on the deployment camera |
| Tiny objects vanish after resize | Tile, crop, or raise input size |
| mAP up, field performance down | Evaluate at the operating threshold on the hard-case set |
| AGPL model in a closed product | License it or pick an Apache-2.0 model before training |
| Fighting reflections with more data | Change lighting geometry or add polarizers |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The classical baseline was tried or ruled out with a reason; code and weight licenses are
  compatible with the product.
- Camera calibration (if geometry is used) has RMS error recorded and below ~0.5 px.
- The dataset follows a written labeling guide, splits by scene/camera/time, and has a hard-case
  test set; metrics state the mAP definition, per-class AP, and precision/recall at the deployed
  threshold.
- The exported model matches the training framework on a parity set, and latency is measured
  on the target device end to end.
- Personal data in images is minimized, retention set, and the DPIA/legal basis question
  answered with the DPO.
