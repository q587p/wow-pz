# Editable sources

No map source has been created yet. M1 produces the first real editor project.

- `world/`: world project and placement.
- `terrain/`: editable terrain maps, masks and cell sources.
- `buildings/`: authored buildings and rooms.
- `tiles/`: original project art only, if/when justified.
- `runtime/`: authored metadata or minimal Lua after the format is verified.

Retain actual source files in version control. Do not put downloaded PZ/WoW tiles bundles here. Keep generated engine exports separate under the ignored `runtime/` directory; reproduce them from the recorded toolchain and these sources.
