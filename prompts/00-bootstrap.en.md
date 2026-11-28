# Bootstrap prompt — M0 only

You are working in the Stormwind PZ starter repository. Carry out the first development increment; do not just propose another plan.

Read `AGENTS.md`, `README.md`, `state/STATUS.md`, `state/compatibility.json`, `docs/03-technical-architecture.uk.md`, `docs/04-roadmap.uk.md`, `docs/06-mapping-runbook.uk.md` and `tasks/SW-001-baseline.md`. Consult the other documents when relevant. Preserve the existing useful scaffold.

## Product constraints

Create a free unofficial fan-made Stormwind map for Project Zomboid Build 42. No project server, Patreon, monetization, Warcraft/Blizzard logos or extracted WoW assets/music. Credit the original setting and keep unofficial status explicit. Initial design: Vanilla / Classic Era-inspired city, park, no harbor; standalone fresh-save map, singleplayer first, stock PZ systems and tiles. Do not begin a full fantasy conversion.

## This increment

Execute M0 / SW-001 and its relevant subtasks. Establish the actual local environment and the route to a minimal real editor export. Do not attempt the whole city.

1. Inspect the repository and run `python tools/project_check.py`. Use Python 3.10+; no extra dependencies should be needed.
2. Inspect available configured local paths. If useful, create ignored `config/local.json` from its example without overwriting an existing file. Do not invent the Steam installation drive or user-data location.
3. Identify the exact installed PZ patch/branch, editor release/source, tile bundle and available GUI/game access. Use observed evidence. The researched 42.22.2 reference is not proof of what is installed.
4. Resolve source grid versus runtime grid, export settings, origin convention and versioned mod structure from the chosen tools and a suitable actual example. Keep unsupported values unknown; do not globally assume 300 or 256.
5. Document the first-cell creation/export procedure. Do not invent a CLI exporter, `.source` grammar, game Lua API, occupation key, tile ID or binary map output.
6. Update `state/compatibility.json` with confirmed values, write `evidence/M0-environment.md`, update task outcomes and `state/STATUS.md`. Make any small justified repository fixes discovered along the way.

If the editor or game cannot be accessed, complete all independent work and leave a precise minimal handoff: required application, exact operation, files/results needed and the next action. Do not call M0 verified or fabricate game evidence. Ask only for genuinely missing information that cannot be obtained from the available environment.

Do not publish map releases, upload to Steam Workshop or create a new remote repository unless explicitly requested. Ordinary commits, task-branch pushes and PR creation/updates in the existing configured repository are authorized; follow the default PR workflow in `AGENTS.md` without redundant confirmation, unless the user explicitly requests no PR, no push or local-only work. Do not modify unrelated mods or touch existing saves. Routine reversible work in this repository is already authorized.

## Finish

Review changed files and relevant checks. Reply in Ukrainian with: what was implemented; exact observations and checks; what remains unverified or blocked; and the next small task. Keep test status distinct from task progress. Stop at the M0 review boundary; M1 follows with `prompts/01-one-cell.en.md` after this increment is reviewed.
