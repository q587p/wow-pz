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

## Git and pull requests

- For every increment that changes repository files, commit the scoped changes, push a `codex/` task branch to the existing configured remote, and create or update a pull request by default. Do not wait for a separate request or redundant confirmation. Follow an explicit user exception such as no PR, local-only work, or no push.
- An explicit user authorization persists until the authorized operation is complete. A later explicit approval supersedes an earlier restriction on that same operation. Continue the remaining commit, push and PR steps without asking again merely because of a retry, a tool change or a new conversation turn. Ask again only when the action falls outside the authorized scope or a mandatory action-time confirmation applies.
- A review boundary includes a real PR with a verified URL. Review the changed files locally before opening it; a local diff review does not replace the PR. If part of the increment is blocked, submit the completed independent work and clearly describe the remaining dependency; use a draft PR when appropriate.
- Keep private configuration, raw logs, game assets, editor bundles and saves out of commits. Do not merge a PR or publish a map release unless explicitly requested.
- If a PR cannot be created, finish all available preparation and report the concrete blocker, the actual commit/branch state and the smallest action needed. State explicitly that no PR exists; never imply that one was opened.

## Evidence before claims

- Keep `planned`, `implemented`, `statically_checked` and `verified_in_game` distinct.
- Do not mark a task done solely because documentation or a placeholder exists.
- A test passes only if it was actually performed. Record patch, tool versions, settings, tested export, outcome and evidence path.
- If game/editor access is unavailable, state that explicitly. Never fabricate screenshots, performance measurements, game logs, successful loads or tile IDs.
- Source cell size, runtime cell size, chunk size and world origin are separate measured settings. Do not globally replace 300 with 256, or rescale origins twice.
- Use editor documentation and upstream source as guidance. If the tagged source build ID differs from the installed binary's build ID, record both and verify the commands, API calls, and output paths you rely on in the installed build. A real tiny editor export and successful load in the selected game patch establish the export contract.
- Do not invent an unattended WorldEd CLI, binary compiler, `.source` format, spawn convention, biome channel or runtime Lua hook.

## Files and tools

- Use `rg` first for searches. Inspect existing instructions in parent directories when applicable.
- Local paths go in ignored `config/local.json`; copy from the example only when useful. Do not assume Steam's drive, the Windows username or the Zomboid data directory.
- Keep installed portable mapping tools and their tiles in ignored `tools/local/`. Keep verification logs and other raw evidence in `evidence/raw/`. Record tool builds and archive SHA-256 checksums in `state/compatibility.json`.
- `source/` holds editable world/building/terrain/art files. `runtime/StormwindPZ/` is generated deployable content. `templates/` contains non-deployable examples.
- Keep sources and generated exports separate. Never manually patch binary map files.
- Preserve empty `common/` in generated packages when required by the verified structure. Template layout is provisional until the local loader/export has been tested.
- Prefer a dependency-free Python utility for small repository tasks. Do not introduce npm, Docker, a web backend, CI hosting or an external service without a concrete need.
- Use stock game assets by reference. Do not commit/copy whole game installations, editor tiles bundles, saves, personal logs, credentials, or other modders' work without appropriate permission.
- Before export, check every tile ID used by the map or building against both the configured editor tileset and the pinned game build. For generated buildings, check the emitted tile IDs. Record and resolve missing references before export. Missing sheets outside the asset's references are informational.
- First inspect the selected editor's supported automation API. Editor Lua and game Lua are different environments.

## Local deployment and publication

Prepare exports and checks in the repository first. A deployment helper, when implemented after M1, must preview the exact file list, restrict writes to this project's own mod folder, back up its prior output and refuse path escapes. Never clear the parent mods directory, Workshop cache, game installation, or existing saves. Use fresh disposable saves for map tests; changing exported cells does not establish save compatibility.

Routine commits, task-branch pushes and PR creation or updates in the existing configured repository follow the default workflow above. Map release and Workshop publication are separate actions: do not upload to Workshop, create a remote repository, send unrelated external messages, or publish a release unless the user has requested that action. A restriction on releasing the map does not itself disable the PR workflow; explicit no-PR, no-push or local-only instructions take precedence. Once an action is requested, follow that authorization without redundant confirmation loops.

Do not change a `not_run` test to `passed`, empty a required file list, or weaken a gate merely to make a command green. Fix the actual problem or describe the limitation.
