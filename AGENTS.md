# Working instructions for Codex

## Mission and current truth

Build a free, unofficial, map-first Stormwind fan project for Project Zomboid Build 42, incrementally. The current repository is a planning and tooling scaffold, NOT a playable map. Read `README.md`, `state/STATUS.md`, `state/compatibility.json`, the current task and relevant docs before changing files.

User communication and product/design documentation: Ukrainian. Prompts, identifiers, code and these agent instructions: English. Keep wording direct. Do not include PR numbers in filenames or titles.

## Requirements and defaults

- Required: free distribution; no proprietary server requirement, Patreon, monetization, Blizzard/Warcraft logos, extracted WoW files, music, models or textures. Credit the original setting and mark the project unofficial.
- Design defaults: Vanilla / Classic Era-inspired pre-Cataclysm city with a park and no harbor; standalone map for a fresh singleplayer save; stock PZ systems and tiles first; later districts only after a proven playable slice.
- No full fantasy conversion, new classes, magic, quest engine, custom zombie framework, Java loader, private MMO server, or asset-ripping pipeline.
- Current references are not proof of the user's installed patch. Never infer compatibility from the words “Build 42” alone.
- Original asset provenance and underlying Warcraft-setting rights are separate questions. Do not describe the project as authorized or legally cleared.

## Work in reviewable increments

1. Select the earliest unblocked task in `docs/04-roadmap.uk.md`. Respect task dependencies.
2. Inspect relevant existing files, installed examples and authoritative documentation before inventing a format or API.
3. Implement one coherent increment. Reuse useful work; do not regenerate this starter repository or rewrite all design documents.
4. Validate the actual risk affected by the change. Review changed files, not the whole project by default.
5. Update `state/STATUS.md`, the task outcome, compatibility evidence if relevant, and `CHANGELOG.md` when behavior changes.
6. End with what changed, exact checks run, remaining limitations and the next small task. Offer the next prompt only after the current increment has been reviewed.

Routine local, reversible work is authorized. Do not ask permission at each step or treat unknown technical fields as a reason to stop all useful work. A meaningful increment should finish with a concrete result or a precise external dependency. If blocked, complete independent work, write the smallest manual checklist, and label affected tests `NOT_RUN`. Report a persistent stall, including one approaching an hour, with the concrete cause.

## Evidence before claims

- Keep `planned`, `implemented`, `statically_checked` and `verified_in_game` distinct.
- Do not mark a task done solely because documentation or a placeholder exists.
- A test passes only if it was actually performed. Record patch, tool versions, settings, tested export, outcome and evidence path.
- If game/editor access is unavailable, state that explicitly. Never fabricate screenshots, performance measurements, game logs, successful loads or tile IDs.
- Source cell size, runtime cell size, chunk size and world origin are separate measured settings. Do not globally replace 300 with 256, or rescale origins twice.
- Rolling API documentation is a clue, not a pinned export contract. A real tiny editor export and successful load in the selected game patch establish the contract.
- Do not invent an unattended WorldEd CLI, binary compiler, `.source` format, spawn convention, biome channel or runtime Lua hook.

## Files and tools

- Use `rg` first for searches. Inspect existing instructions in parent directories when applicable.
- Local paths go in ignored `config/local.json`; copy from the example only when useful. Do not assume Steam's drive, the Windows username or the Zomboid data directory.
- `source/` holds editable world/building/terrain/art files. `runtime/StormwindPZ/` is generated deployable content. `templates/` contains non-deployable examples.
- Keep sources and generated exports separate. Never manually patch binary map files.
- Preserve empty `common/` in generated packages when required by the verified structure. Template layout is provisional until the local loader/export has been tested.
- Prefer a dependency-free Python utility for small repository tasks. Do not introduce npm, Docker, a web backend, CI hosting or an external service without a concrete need.
- Use stock game assets by reference. Do not commit/copy whole game installations, editor tiles bundles, saves, personal logs, credentials, or other modders' work without appropriate permission.
- First inspect the selected editor's supported automation API. Editor Lua and game Lua are different environments.

## Local deployment and publication

Prepare exports and checks in the repository first. A deployment helper, when implemented after M1, must preview the exact file list, restrict writes to this project's own mod folder, back up its prior output and refuse path escapes. Never clear the parent mods directory, Workshop cache, game installation, or existing saves. Use fresh disposable saves for map tests; changing exported cells does not establish save compatibility.

This task authorizes preparation and local development. Public publication is not part of the bootstrap task. Prepare a concrete release candidate and report its status; do not upload to Workshop, create a remote repository, send messages, or publish externally unless the user has requested that action. Once requested, follow that authorization without redundant confirmation loops.

Do not change a `not_run` test to `passed`, empty a required file list, or weaken a gate merely to make a command green. Fix the actual problem or describe the limitation.
