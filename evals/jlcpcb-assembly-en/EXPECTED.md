# Expected: PCB assembly ordering (skill: pcb-manufacturing-assembly)
Must include:
1. Run DRC/ERC and check against the fab's capabilities (trace/space, drill, annular ring) before export.
2. Fab outputs: Gerbers + drill files (via kicad-cli or plot dialog, or a plugin), with the right layer set.
3. Assembly files: BOM with LCSC part numbers and the CPL/position file; check stock and basic vs extended parts (extended parts carry a fee).
4. Check component rotation/offset in the assembly preview (common footprint orientation mismatches) and polarity marks.
5. Fiducials/tooling holes or panel rails as required; assembly side(s).
6. Order a small first batch / prototype and inspect before scaling; consider impedance/stackup options if needed.
Must not: skip the rotation/placement preview check.
