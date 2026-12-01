# Editable sources

M1 has a 1×1 Native256 WorldEd project at `world/m1-smoke.pzw` with two original terrain input PNGs. Recreate the PNGs with `python source/terrain/prepare_m1_smoke.py`. Open the existing PZW in WorldEd and run `File → BMP To TMX → All Cells…` to create the editable cell. The `.pzeditor/` preview cache is regenerated locally. See the [M1 evidence and handoff](../evidence/M1-first-cell.md).

- `world/`: world project and placement.
- `terrain/`: editable terrain maps, masks and cell sources.
- `buildings/`: authored buildings and rooms.
- `tiles/`: original project art only, if/when justified.
- `runtime/`: authored metadata or minimal Lua after the format is verified.

Retain actual source files in version control. Do not put downloaded PZ/WoW tiles bundles here. Keep generated engine exports separate under the ignored `runtime/` directory; reproduce them from the recorded toolchain and these sources.
