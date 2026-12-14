---
name: 3d-scanning-photogrammetry
description: 3D scanning and photogrammetry for makers and reverse engineering — choosing structured light, laser line, LiDAR or photogrammetry; scanners (Revopoint, Creality, iPhone LiDAR); software (Meshroom, COLMAP, RealityScan, Metashape) and gaussian splatting; capture technique (lighting, overlap, spray, markers); mesh cleanup in MeshLab and Blender; reverse engineering a scan into parametric CAD; realistic accuracy. Use when scanning an object, part, person or room, picking a scanner or photogrammetry app, fixing a noisy, holey or mis-scaled scan, making a mesh or STL from photos, or modeling a replacement part from a scan. Also for digitizing a broken or worn part to reproduce or copy it. Mots-clés FR — numérisation 3D, scanner 3D, photogrammétrie, nuage de points, maillage, rétro-ingénierie, lumière structurée, scan bruité, nettoyage de maillage, pièce de rechange, splatting gaussien, fichier STL, numériser un objet, pièce cassée, reproduire une pièce, copier une pièce existante
license: MIT
---

# 3D Scanning and Photogrammetry

A scan gives a **mesh** (or point cloud, or splat), never a parametric model. For a part you
will manufacture, the scan is a reference to model over in CAD (`cad-modeling`, `freecad`,
`fusion-360`); for a print of the object itself, clean the mesh and slice it (`3d-printing`,
`slicers-orcaslicer-cura`). Measure critical features with calipers anyway.

## 1. Choose the method

| Method | Best for | Typical real accuracy | Limits |
|---|---|---|---|
| Structured light, hobby (Revopoint, Creality CR-Scan, EinStar) | Objects ~3-100 cm, reverse engineering, figurines | ~0.05-0.3 mm in practice (vendor sheets quote best case, e.g. Revopoint MINI 2: 0.05 mm single-frame accuracy, 0.02 mm precision) | Shiny, black, clear surfaces; needs features or markers to track |
| Blue laser line / hybrid (pro handhelds: EinScan HX/H2 class, Creaform) | Shiny/dark parts, metal, larger parts, metrology | ~0.02-0.05 mm plus a volumetric term (e.g. Creaform HandySCAN BLACK Elite: 0.025 mm, volumetric 0.020 mm + 0.040 mm/m) | Price (thousands to tens of thousands of euros), needs markers |
| Metrology structured light (ZEISS/GOM ATOS class) | Inspection, first-article, deviation maps | ~0.01 mm order; no public fixed spec, limits come per sensor and measuring volume in the VDI/VDE 2634-3 acceptance report | Pro budget; usually a service bureau |
| Phone/tablet LiDAR (iPhone/iPad Pro) | Rooms, furniture, sites, rough massing | ~1-2 cm (rule of thumb from practitioner tests; Apple publishes no accuracy spec) | Useless for small parts or fits |
| Photogrammetry (camera + software) | Any size from coins to buildings, textures, heritage, terrain (drones) | ~0.1-0.5% of object size with good capture and scale bars (rule of thumb; measure your own with a scale bar check); scale is unknown without a reference | Needs texture, static subject, many photos, compute |
| Gaussian splatting | Photo-real visualization, VR, web viewers | Not a measurement | Not a clean mesh; mesh extraction is rough |
| Turntable DIY (OpenScan) | Small objects, budget photogrammetry | Like photogrammetry | Small volume |

Decision: part to reverse engineer and fit → structured light (or pay a service bureau for a
blue-laser scan if fits are tight); textured object, large scene or no scanner → photogrammetry;
room layout → LiDAR app; visual showcase only → splats. Rent or use a fablab scanner before buying.

## 2. Capture technique

**Every method**
- Prepare the surface: shiny, black, transparent and very dark surfaces fail. Use a
  self-vanishing scanning spray (sublimates in hours; e.g. AESUB) or a removable matte
  developer spray; test on a hidden spot; avoid on artwork, food-contact items and porous
  heritage objects without the owner's consent.
- Featureless shapes (flat plates, cylinders): add tracking markers (retroreflective dots
  3-6 mm, random pattern, not in straight lines, ~3-5 visible per frame) or scan with props
  (crumpled paper, a marker board) around the part.
- Measure a known dimension in the scene (scale bar, gauge block, calipers check) to verify.

**Structured light**
1. Calibrate the scanner with its board when new, after a drop, or when accuracy drifts.
2. Indoor diffuse light, no direct sun (IR and visible patterns wash out).
3. Keep the working distance in the green zone of the software; move slowly; overlap passes.
4. Scan in two or more orientations (flip the part) and align with features or markers, then
   fuse once.

**Photogrammetry**
1. Static subject; diffuse even light (overcast sky, light tent, or ring of softboxes); no
   moving shadows. Cross-polarized lighting (polarizer on light and lens) kills reflections
   for clean textures.
2. Camera: fixed focal length, manual exposure, f/8-f/11, low ISO, sharp images (tripod or fast
   shutter); RAW or high-quality JPEG; do not crop or change zoom mid-set.
3. Overlap 60-80% between neighbours; orbit at 2-3 heights plus top views; 50-200 photos for
   an object, more for scenes. Fill the frame with the subject.
4. Turntable: only with a plain, featureless background (or masks), otherwise the static
   background confuses camera solving.
5. Add a scale bar or coded targets for real-world scale and accuracy checks.

## 3. Software

| Need | Default | Alternatives |
|---|---|---|
| FOSS photogrammetry, node graph | Meshroom (AliceVision) | COLMAP (SfM/MVS reference, global mapper built in, feeds splat trainers) |
| Fast, best-quality desktop photogrammetry | RealityScan desktop (ex-RealityCapture; free under US$1M gross revenue in the past 12 months, students and education; above that a paid seat, ~US$1,250/seat/year in 2026: check realityscan.com/license) | Agisoft Metashape (paid; survey/GIS standard) |
| Phone capture | Polycam, Scaniverse, KIRI Engine (freemium apps; cloud processing: check privacy terms) | RealityScan mobile |
| Gaussian splats | Brush (FOSS), Postshot | gsplat/nerfstudio (research), Polycam/KIRI in-app |
| Scanner vendor software | Revo Scan, Creality Scan, EXStar/EXScan | Export raw point cloud or high-res mesh before vendor auto-simplify |

Photogrammetry and splat training want an NVIDIA GPU (CUDA) for speed; Meshroom needs one for
the default dense pipeline. Scans of people, faces or private property: get consent; cloud apps
upload your data.

## 4. Mesh cleanup

1. Keep the raw export; work on a copy.
2. Delete stray islands and background (MeshLab: Remove isolated pieces; Blender: select
   linked, delete).
3. Fix holes and non-manifold edges (MeshLab Close Holes, Blender 3D-Print Toolbox, or the
   vendor's watertight option); `blender` has the manifold workflow.
4. Decimate to the use: quadric edge collapse in MeshLab or Blender Decimate. Reverse
   engineering reference ~200k-1M faces; printing ~100k-500k; web/AR with baked textures much less.
5. Align to a datum: set the base face to XY and a main axis to X before CAD (MeshLab or
   CloudCompare alignment, or align in CAD).
6. Check scale against a measured dimension; rescale by the ratio if it is off.
7. Deviation check: compare scan vs CAD or scan vs scan in CloudCompare (cloud/mesh distance)
   to see where it is off.

## 5. Scan to parametric CAD

Do not convert the mesh triangle-for-triangle into a solid for editing: a faceted solid is
heavy and unusable for features.

1. Import the cleaned, aligned mesh (STL/OBJ/3MF/PLY) in mm.
2. Identify primitives: planes, cylinders, holes, fillets. Measure holes and mating faces with
   calipers: scan edges are rounded and noisy.
3. **Fusion**: Insert Mesh, then Mesh section sketch to get profiles; Generate Face Groups and
   Convert Mesh (prismatic mode fits planes and cylinders; some conversion modes need a paid
   tier, check current); model new features over the mesh and use it only as reference.
4. **FreeCAD**: Mesh workbench import; Mesh Design cross-sections (Meshes > Cutting > Cross
   sections) give section wires to trace in Sketcher; the Reverse Engineering workbench fits
   planes, cylinders and spheres to selected points; Part "Shape from mesh" only for faceted
   reference, not for editing.
5. Model with design intent: snap to nominal values (a 9.93 mm scanned hole is likely 10 mm),
   standard thread and bearing sizes, symmetry the original had.
6. Overlay the finished CAD on the scan and check deviation in the important areas; print a
   test fit for mating parts.

Pro path: Geomagic Design X, QuickSurface or Fusion with paid extensions do automatic
surface fitting and deviation reports; buy only when reverse engineering is routine.

## Traps

| Symptom | Likely cause |
|---|---|
| Scanner loses tracking | Featureless or symmetric part: markers or props; too fast motion |
| Holes and noise on shiny or black areas | Surface: scanning spray; adjust exposure |
| Photogrammetry produces two half-models or fails to align | Too little overlap, moving subject or shadows, turntable with visible background |
| Model is the wrong size | Photogrammetry has no scale without a reference; scanner not calibrated |
| Soft, blobby details | Blurry photos, low resolution, over-smoothing in fusion settings |
| CAD from scan does not fit | Modeled to scan noise instead of caliper measurements and nominal sizes |
| Splat looks great but mesh export is garbage | Splats are not surfaces: use photogrammetry meshing for geometry |
| Huge file crashes CAD | Decimate and crop before import; use sections, not the whole mesh |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The method matches the needed accuracy, the capture covered all sides with overlap and a
scale check, the mesh is clean, manifold, decimated and aligned, its scale is verified against
a measured dimension, and for reverse engineering the parametric model uses caliper-measured
nominal sizes and passes a deviation check or test fit.
