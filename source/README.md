# Editable sources

M1 has two original terrain input PNGs for the one-cell smoke map. Recreate them with `python source/terrain/prepare_m1_smoke.py`. WorldEd must convert them and save the actual editor project and cell files. See the [M1 evidence and handoff](../evidence/M1-first-cell.md).

- `world/`: world project and placement.
- `terrain/`: editable terrain maps, masks and cell sources.
- `buildings/`: authored buildings and rooms.
- `tiles/`: original project art only, if/when justified.
- `runtime/`: authored metadata or minimal Lua after the format is verified.

Retain actual source files in version control. Do not put downloaded PZ/WoW tiles bundles here. Keep generated engine exports separate under the ignored `runtime/` directory; reproduce them from the recorded toolchain and these sources.
