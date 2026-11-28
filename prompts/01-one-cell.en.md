# M1 — Real cell, real export, real game test

Read `AGENTS.md`, `state/STATUS.md`, `state/compatibility.json`, `tasks/SW-010-smoke-cell.md` and the mapping runbook. Continue existing work; do not restart the repository. Verify M0 dependencies before using its baseline.

Implement M1 / SW-010–SW-015 as small coherent steps. First create a real minimal source map using the selected editor: ground, a simple building with a valid room/door/window/roof/container, and a safe spawn. Export with the verified toolchain. Keep sources under `source/`, authored runtime metadata under `source/runtime/` and complete generated output under `runtime/StormwindPZ/`.

Use actual installed examples for metadata, spawn registration, zone and biome data. Fill templates only from evidence. Record required runtime files including genuine geometry and companions; do not substitute empty or hand-invented binary files. Run the static preflight without misrepresenting it as a game test.

Prepare a local test package and install only to this project's own mod directory using a preview and backup of its prior output. Use a new disposable save. Verify mod discovery, standalone-map selection, spawn, collision, door/window behavior, room/roof behavior, loot access, zombie pursuit and save/reload. Record exact versions, settings, results and evidence. Add a second adjacent cell and verify crossing its seam in both directions, including reload near the seam. Re-export from retained sources and reproduce the result.

If GUI/game access is absent, finish all independent preparation and provide exact manual steps. Leave game outcomes `not_run` or `blocked`. Do not proceed to full city geometry until the necessary M1 evidence exists.

Review changed files, update the compatibility record and STATUS, and report in Ukrainian. Explain any observed export format rather than claiming general B42 compatibility. Do not add unrequested dependencies.

Do not publish map releases, upload to Steam Workshop or create a new remote repository unless explicitly requested. Ordinary commits, task-branch pushes and PR creation/updates in the existing configured repository are authorized; follow the default PR workflow in `AGENTS.md` without redundant confirmation, unless the user explicitly requests no PR, no push or local-only work.
