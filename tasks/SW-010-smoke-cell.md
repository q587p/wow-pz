# SW-010 — Prove the editor-to-game path

Milestone: M1. Task state: blocked on interactive editor and game access. Evidence stage: statically_checked (terrain masks and initial WorldEd project). Depends on the verified parts of M0; parent of SW-011–SW-015.

The current increment covers SW-011–SW-013. See the [evidence and handoff](../evidence/M1-first-cell.md) for the terrain masks, proposed origin, export procedure and pending checks. SW-014 and SW-015 remain planned for the next increment.

SW-011 preflight reproduced a `File` menu response in WorldEd 20261119d after per-app approval. A hidden WorldEd diagnostic later opened `source/world/m1-smoke.pzw` and validated the BMP conversion setup. Continue by opening that project and running the normal `BMP To TMX → All Cells…` command. Verify the resulting TMX in the editor.

## Outcome

A tiny real map that loads in the pinned game, plus a repeatable export and a verified seam between two cells before city-scale work.

## Scope

One initial cell with ground, a small building, a valid room, door, window, roof, container and a safe spawn. Add only enough population/biome data to verify the relevant export. After the first cell works, add an adjacent mostly empty cell with a continuous walking route.

## Implementation

Before authoring in an editor, confirm interactive control with the relevant menu or dialog. For the retained WorldEd project, use `File → Open…`. Record the editor build, the action and the visible response. If the window is unavailable, record the interaction check as `NOT_RUN`.

The upstream tag identifies source build `20261115b`, and the installed editors report `20261119d`. Use the docs and tagged code to locate the expected controls and options. Verify the export command and options in the installed build and record the files it actually emits. If a script is needed, test each relied-on API call in that installed build before using it on project sources.

Use the pinned PZ build with mods disabled and a fresh, isolated `-cachedir` to check the impact of the recorded `AngelCodeFont` errors. Read and navigate the main menu, Options and the New Game setup. Start a disposable vanilla singleplayer world and check the HUD, inventory, an item tooltip, a context menu and the pause menu. Check visible dialogue or tutorial text separately when available. Record the game build, UI language and any missing, garbled or unreadable text that affects navigation or play. Report menu and gameplay outcomes separately. Keep unchecked surfaces at `NOT_RUN`.

Use the selected editors to create real sources and generated output. Save source under `source/`, custom runtime metadata under `source/runtime/`, and the assembled local mod under `runtime/StormwindPZ/`. Resolve templates from verified examples; do not hand-author binary files or infer a `.source` grammar from patch notes.

Record the actual relative output list in `required_runtime_files`, including geometry and every required companion. Keep the first local-test package possible while game status is still `not_run`; static success must not be labelled game verification.

For the first smoke export, record the actual locations of `mod.info`, `map.info` and the map data. The current checker expects `map.info` under the version directory, while the editor's documented layout places it at `common/media/maps/<map_id>/map.info`. If this mismatch blocks the first preflight, record the block and manually inspect the real export before the isolated game test. Keep the exported layout intact. After the pinned game build discovers the mod and loads the test map, update `tools/project_check.py --runtime` to validate the confirmed layout and rerun it against the same export.

## Acceptance

- Every tile ID used by the cell, including any generated building references, is checked against the configured editor tileset and the pinned game build before export. Missing sheets outside the cell's references are informational.
- Mod discovery and standalone-map selection are confirmed.
- The runtime checker requires the metadata paths established by the real export and game load, and passes against that same export.
- Spawn, movement, door/window interaction, room/roof behavior and container access work.
- A zombie can follow the intended doorway route.
- Save/quit/reload succeeds.
- The adjacent-cell route has no gap, coordinate shift or duplicated offset.
- Re-export from sources reproduces the behavior without an accidental stale file dependency.
- A report from `templates/test-report.md` records exact versions and evidence.

## No GUI/game access

Finish supported file preparation, describe the exact editor/export/run steps, and leave game acceptance blocked. Do not claim that generating the expected filenames is equivalent to generating a map.
