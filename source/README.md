# Editable sources

M1 has a 1×1 Native256 WorldEd project at `world/m1-smoke.pzw`, the editor-generated `terrain/m1-smoke_0_0.tmx` and the BuildingEd source `buildings/m1-smoke.tbx`. Run `python source/terrain/prepare_m1_smoke.py` to regenerate the two input masks and zombie heatmap. WorldEd resolves the pinned portable tileset from `tools/local/`. Set its export Tile Definitions folder from the configured game installation when exporting again. The `.pzeditor/` preview cache and editor backups are local. See the [M1 evidence and handoff](../evidence/M1-first-cell.md).

- `world/`: world project and placement.
- `terrain/`: editable terrain maps, masks and cell sources.
- `buildings/`: authored buildings and rooms.
- `tiles/`: original project art only, if/when justified.
- `runtime/`: authored metadata or minimal Lua after the format is verified.

Retain actual source files in version control. Do not put downloaded PZ/WoW tiles bundles here. Keep generated engine exports separate under the ignored `runtime/` directory; reproduce them from the recorded toolchain and these sources.
