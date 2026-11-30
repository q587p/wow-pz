# SW-010 — Prove the editor-to-game path

Milestone: M1. Task state: todo. Evidence stage: planned. Depends on the verified parts of M0; parent of SW-011–SW-015.

## Outcome

A tiny real map that loads in the pinned game, plus a repeatable export and a verified seam between two cells before city-scale work.

## Scope

One initial cell with ground, a small building, a valid room, door, window, roof, container and a safe spawn. Add only enough population/biome data to verify the relevant export. After the first cell works, add an adjacent mostly empty cell with a continuous walking route.

## Implementation

Use the selected editors to create real sources and generated output. Save source under `source/`, custom runtime metadata under `source/runtime/`, and the assembled local mod under `runtime/StormwindPZ/`. Resolve templates from verified examples; do not hand-author binary files or infer a `.source` grammar from patch notes.

Record the actual relative output list in `required_runtime_files`, including geometry and every required companion. Keep the first local-test package possible while game status is still `not_run`; static success must not be labelled game verification.

## Acceptance

- Every tile ID used by the cell, including any generated building references, is checked against the configured editor tileset and the pinned game build before export. Missing sheets outside the cell's references are informational.
- Mod discovery and standalone-map selection are confirmed.
- Spawn, movement, door/window interaction, room/roof behavior and container access work.
- A zombie can follow the intended doorway route.
- Save/quit/reload succeeds.
- The adjacent-cell route has no gap, coordinate shift or duplicated offset.
- Re-export from sources reproduces the behavior without an accidental stale file dependency.
- A report from `templates/test-report.md` records exact versions and evidence.

## No GUI/game access

Finish supported file preparation, describe the exact editor/export/run steps, and leave game acceptance blocked. Do not claim that generating the expected filenames is equivalent to generating a map.
