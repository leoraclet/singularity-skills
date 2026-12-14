---
name: blender
description: Expert Blender workflows — non-destructive modeling with the modifier stack, Geometry Nodes, shader nodes and PBR materials, Cycles vs EEVEE render settings and denoising, command-line and render-farm rendering (blender -b -P script.py -o -f/-a, Flamenco), bpy Python scripting and extension development (blender_manifest.toml, extensions platform), CAD/STEP import, precision modeling for 3D printing (millimetre units, 3D-Print Toolbox, manifold checks, STL/3MF export), product renders of CAD and KiCad PCBs (GLB, pcb2blender), animation basics, asset libraries, and version control of .blend projects. Use when working with .blend files, writing a bpy script or add-on, rendering headless or on a farm, preparing a mesh for printing, making product visualizations, or upgrading scripts across Blender 4.x/5.x. Mots-clés FR — modélisation 3D, rendu 3D, fichier .blend, nœuds de géométrie, matériaux, animation, rendu en ligne de commande, impression 3D, maillage, extension (add-on).
license: MIT
---

# Blender

Precise mechanical parts belong in parametric CAD (`freecad`, `openscad`, `cad-modeling`);
use Blender for organic shapes, visualization, animation, and procedural geometry. Print
design rules live in `3d-printing`; slicer work in `slicers-orcaslicer-cura`.

## Version check

- `blender --version`. As of Nov 2026: **5.3** current (released 2026-11-10), **5.2 LTS**
  (July 2026, supported to July 2028), **4.5 LTS** (to ~mid-2027). Pin studio work to an LTS;
  check developer.blender.org/docs/release_notes for the latest point release.
- Breaking changes to know:
  - 4.2: legacy add-ons became **extensions** (extensions.blender.org, `blender_manifest.toml`);
    EEVEE Legacy replaced by EEVEE Next; many former bundled add-ons (3D-Print Toolbox, X3D/VRML)
    moved to the extensions platform.
  - 5.0: EEVEE engine id back to `BLENDER_EEVEE` (was `BLENDER_EEVEE_NEXT`); `scene.node_tree`
    removed for compositing (use `scene.compositing_node_group`); `bpy.props` values no longer
    reachable via `obj["prop"]` dict access; render passes renamed (`Z` → `Depth`); Collada
    removed; C++ FBX importer default (`bpy.ops.wm.fbx_import`); Intel macOS dropped; blend
    compression on by default; files saved in 5.x may not open correctly in 4.x.
  - 5.1: Python 3.13 (VFX Platform 2026).
  - 5.2: Geometry Nodes modifier inputs moved from `mod["Socket_2"]` to
    `mod.properties.inputs.<identifier>.value`; Compare and Random Value socket ids changed.
  - 5.3: Vulkan is the default GPU backend on Windows (x64) and Linux (switch back to OpenGL in
    Preferences > System if the viewport misbehaves); macOS 13 minimum; native Gaussian splats.
- Scripts that must span 4.5 and 5.x: branch on `bpy.app.version >= (5, 0, 0)`.

## Setup for professional use

1. Preferences: Save & Load > disable "Load UI" for shared files; File Paths > set Temporary
   and Render Output; System > Cycles Render Devices (OptiX on NVIDIA RTX, HIP on AMD,
   oneAPI on Intel Arc, Metal on Apple); Viewport > Subdivision on GPU.
2. Scene > Units for anything physical: Metric, Unit Scale 0.001, Length Millimeters, so
   1 unit = 1 mm and exports to slicers need no scaling. Product viz in metres is fine if you
   import glTF (always metres) and never mix.
3. Color management: AgX (default since 4.0) for photoreal; Standard for exact brand colors
   or technical renders.
4. Project layout: `assets/` (linked libraries), `shots/` or `renders/`, `scripts/`,
   `textures/`; File > External Data > Make Paths Relative. Register `assets/` as an Asset
   Library (Preferences > File Paths) and link (not append) shared assets; use Library
   Overrides to pose or tweak linked rigs.
5. Version control: `.blend` is binary. Use Git LFS for `*.blend`, textures, HDRIs; ignore
   `*.blend1`, `*.blend@`, render outputs, `__pycache__/`. Merging is impossible: split work
   into linked files so two people never edit the same `.blend`; lock with `git lfs lock`.
   Keep scripts and add-ons as plain text in the repo; for large teams consider SVN/Perforce
   or Blender Studio's own pipeline tools.

## Core workflow: model to final render

1. Block out with primitives at real scale; apply scale (`Ctrl+A` > Scale) before any
   modifier that depends on size (Bevel, Solidify, Array, physics).
2. Build non-destructively: order matters top-down. Typical hard-surface stack: Mirror →
   Boolean(s) (Exact solver, cutters in a hidden collection) → Bevel (angle or weight limit,
   Harden Normals) → Weighted Normal → Subdivision only if the topology supports it.
   Organic: Mirror → Subdivision (level 1-2 viewport, 2-3 render) → Displace/Corrective Smooth.
3. Procedural variants or scattering: Geometry Nodes modifier; expose only the inputs you
   tweak; bake heavy results (Bake node or modifier bake) before rendering on a farm.
4. Materials: Principled BSDF, metallic 0 or 1 (not between) for real materials, roughness
   carries the look; image textures Non-Color for roughness/normal/metal maps; Normal Map
   node for tangent maps. Scale procedural textures in object or generated coordinates so
   they survive scaling.
5. Lighting: HDRI world for reflections plus 1-3 area lights; add a ground plane or Shadow
   Catcher for product shots.
6. Render (next section), save to EXR for compositing or PNG/WebP for delivery; render
   stills from a script so settings are reproducible.

## Cycles vs EEVEE

| Need | Engine and settings |
|---|---|
| Final photoreal still, glass, caustics-ish light, accurate GI | Cycles: Noise Threshold 0.01-0.03, max samples 512-4096, OpenImageDenoise (or OptiX on RTX) with Albedo+Normal passes, light tree on |
| Look-dev, animation previews, stylized, motion graphics | EEVEE: raytracing on for reflections; shadows and light threads tuned per scene |
| Fast technical turntables | Workbench or EEVEE |
| Animation in Cycles | Animated seed on (noise changes per frame instead of sticking), check denoised frames for flicker; Persistent Data on for static scenes |

Cycles traps: caustics and fireflies from small bright lights → Clamp Indirect 5-10 and
Filter Glossy 1; black areas in glass → raise Transmission bounces; GPU out of memory →
textures to half resolution in Simplify, or CPU+GPU only when the GPU has headroom.

## Automation and scripting

Command line (arguments run in order: put `-f`/`-a` last):

```bash
blender -b scene.blend -E CYCLES -o //renders/frame_#### -F PNG -f 10        # one frame
blender -b scene.blend -s 1 -e 250 -a -- --cycles-device OPTIX               # animation
blender -b scene.blend -P scripts/render_variant.py -- --color red --out out/red.png
blender -b --factory-startup --python-exit-code 1 -P scripts/check.py        # CI: fail on exception
blender --command extension build      # in an add-on dir with blender_manifest.toml
blender --command extension validate my_ext-1.0.0.zip
```

`--cycles-device` (CPU, CUDA, OPTIX, HIP, ONEAPI, METAL; append `+CPU` for hybrid) goes
after `--`. Arguments after `--` reach your script untouched:

```python
import bpy, sys, argparse
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
a = argparse.ArgumentParser(); a.add_argument("--color"); a.add_argument("--out")
args = a.parse_args(argv)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "GPU"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"            # CUDA/HIP/ONEAPI/METAL as available
prefs.get_devices()
for d in prefs.devices: d.use = True
scene.cycles.samples = 1024; scene.cycles.use_denoising = True
mat = bpy.data.materials["Body"]
mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.8, 0.05, 0.05, 1)
scene.render.filepath = args.out
bpy.ops.render.render(write_still=True)
```

bpy rules:
- Prefer data API (`bpy.data`, `obj.modifiers.new(...)`, `mesh.from_pydata`, `bmesh`) over
  `bpy.ops`; operators depend on context and selection and are slow in loops. When an
  operator is unavoidable, use `with bpy.context.temp_override(...)`.
- Read evaluated geometry (after modifiers) via
  `obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()`, then `to_mesh_clear()`.
- Never keep Python references to `bpy.data` items across undo, file load, or collection
  resize; re-fetch by name.
- Background mode has no GPU context: call `gpu.init()` (5.2+) before `gpu` module drawing.
- Add-on/extension: `blender_manifest.toml` (`schema_version`, `id`, `version`, `type`,
  `blender_version_min`, SPDX `license`, `[permissions]` with a reason for network/files),
  bundle Python deps as wheels listed in the manifest, use `__package__` (not a hard-coded
  name) for preferences lookup; test with `blender --command extension validate`, install via
  drag-and-drop or Install from Disk. Develop with a symlink into the user extensions repo or
  the VS Code "Blender Development" extension for reload/debug.
- Geometry Nodes inputs from Python: 5.2+ `mod.properties.inputs.<identifier>.value`; older
  `mod["Socket_2"] = value` (identifier from the node group interface item).
- Run headless checks in CI on Linux with the official tarball; no display needed in `-b`.

Render farms: Flamenco (Blender Studio, self-hosted manager + workers, shared storage) for
an in-house farm; SheepIt (free, community) or commercial farms for bursts. Before submitting:
pack or make paths relative, bake simulations and Geometry Nodes, disable add-ons the farm
lacks, match the farm's Blender version exactly.

## 3D printing from Blender

1. Units in mm (Setup step 2); model to final size; apply all transforms.
2. Install the 3D-Print Toolbox extension; run Checks: Solid (non-manifold), Intersections,
   Degenerate, Distorted, Thickness (set to your minimum wall, e.g. 0.8 mm), Overhang.
3. Fix: Mesh > Clean Up (Merge by Distance, Fill Holes, Delete Loose), Recalculate Normals
   Outside; booleans with Exact solver; Remesh (voxel 0.1-0.2 mm) for sculpts.
4. Apply the modifier stack on a copy, then export STL (`bpy.ops.wm.stl_export(filepath=...,
   export_selected_objects=True, apply_modifiers=True)`) or 3MF via the threemf-io
   extension; verify scale by measuring in the slicer.
5. Text and embossed logos: convert to mesh, then boolean; check thickness again.

## CAD and PCB visualization

- STEP/IGES: no native importer. Use a STEP extension (STEP Importer, Stepper Reborn;
  OpenCascade-based, tessellates on import) or export from `freecad`/CAD as glTF/OBJ with
  fine tessellation. Imported CAD is triangulated: add Weighted Normal or Smooth by Angle
  (auto smooth replacement since 4.1) and avoid Subdivision.
- KiCad (`kicad`): `kicad-cli pcb export glb -o board.glb board.kicad_pcb` then
  File > Import > glTF (metres, materials included); or pcb2blender (KiCad plugin exports
  `.pcb3d`, Blender importer builds realistic solder mask, silkscreen, and components; check
  it supports your KiCad and Blender versions). VRML import needs the X3D/VRML extension.
- Keep the CAD source authoritative: re-export and re-import rather than editing geometry in
  Blender; link the imported asset into the render scene so updates propagate.

## Integration

- `manim` and video: render image sequences or EXR passes from Blender and composite in the
  video tool; keep the frame rate identical.
- `openscad`/`freecad` for dimensioned parts, Blender for the scene; glTF is the most
  faithful exchange format (materials, hierarchy, metres).
- Slicer screenshots are no substitute for renders: export the oriented print model from
  the slicer project if layout matters.

## Traps and fixes

| Trap | Fix |
|---|---|
| Bevel/Solidify look different per object | Unapplied scale: `Ctrl+A` > Scale |
| Print comes out 1000x too small/large | Scene unit scale vs STL units; set Unit Scale 0.001 + mm, or `global_scale` on export |
| Script works in UI, fails with `-b` | Uses `bpy.context.active_object`/selection or an operator needing a 3D View: use data API or `temp_override` |
| Render on farm differs (missing textures, pink materials) | Absolute paths: Make Paths Relative or Pack Resources; check File > External Data > Report Missing Files |
| Add-on broke on 5.0 | `scene.node_tree`, `obj["addon_prop"]` dict access, `BLENDER_EEVEE_NEXT`, private `bl_*` modules: port per Python API notes |
| GN modifier input script broke on 5.2 | Switch to `mod.properties.inputs.<id>.value` |
| Shading artifacts on imported CAD | Triangulated n-gons: Smooth by Angle, Weighted Normal, no Subdivision |
| Huge `.blend` in git | LFS + linked libraries; pack textures only for delivery |
| File opens broken in older Blender | 5.x files are not backward compatible: share the LTS version used, or export glTF/USD |
| EEVEE looks different from viewport | Render settings separate from viewport (samples, raytracing, shadows): compare with the render preview |

## High-value shortcuts

`F3` operator search, `Shift+A` add, `Tab` edit mode, `Ctrl+A` apply transforms,
`Shift+D` / `Alt+D` duplicate / linked duplicate, `M` move to collection, `Numpad .`
frame selected, `Z` shading pie, `N` sidebar (item dimensions), `Ctrl+Space` maximize area,
`Shift+Space` toolbar, `F12` render.

## Platform notes

- Windows + WSL2: run Blender natively on Windows for GPU rendering; a Linux build in WSL2
  can render with CUDA/OptiX through the WSL GPU driver but EEVEE/viewport need WSLg and are
  slower. From WSL call `/mnt/c/Program Files/Blender Foundation/Blender 5.x/blender.exe`
  with `wslpath -w` paths.
- Linux: use the official tarball or Steam/Snap for current versions; distro packages lag.
- macOS: Apple Silicon only from 5.0; Cycles on Metal.

For capturing scans and photogrammetry before mesh cleanup, see `3d-scanning-photogrammetry`.
For game asset pipelines and engine import, see `game-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Scene units and transforms are applied and correct; modifier stacks stay live until export.
- Renders come from a scripted or saved-settings command that reproduces them headless on
  the pinned Blender version.
- Print exports pass 3D-Print Toolbox checks and measure correctly in the slicer.
- `.blend` files are in LFS with relative paths, and scripts/extensions validate on the
  target Blender version (`--command extension validate`, `--python-exit-code` in CI).
