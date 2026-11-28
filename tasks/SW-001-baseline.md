# SW-001 — Establish the local Build 42 baseline

Milestone: M0. Task state: todo. Evidence stage: planned. Parent acceptance: SW-002–SW-005 in the roadmap.

## Outcome

A factual environment report and a concrete route to the first editor export. No invented version, no claim of a playable map.

## Work

1. Inspect this repository and run `python tools/project_check.py`.
2. Read any existing ignored `config/local.json`. If absent, locate the relevant supplied/known installation paths or ask for only the missing path after independent work. Do not scan whole disks indiscriminately.
3. Record the exact game version and branch from actual evidence; identify editor binaries, release/source and matching tiles. Test editor startup if available.
4. Inspect the chosen tool's actual grid/export documentation and a suitable local example. Establish source grid, runtime grid, origin conventions and expected files, leaving unsupported fields unknown.
5. Write `evidence/M0-environment.md`; update `state/compatibility.json`, `state/STATUS.md` and decisions where justified.
6. Write the precise next editor actions for SW-010. If tools are unavailable, complete repository work and record a concrete handoff rather than fake export files.

## Acceptance

- The exact observed patch/branch and toolchain are recorded, or explicit missing dependencies keep the relevant subtask blocked.
- Private machine paths remain in `config/local.json`.
- The first cell has a specified creation/export procedure grounded in the selected tools.
- There is no assumption that all Build 42 versions share the same map format.
- Unrun game tests remain `not_run`.

## Out of scope

City generation, mass tile creation, importing WoW assets, a server, publication and replacing this repository with a newly invented scaffold.

## Review

Review only changed files and the evidence used. Report completion separately from the unresolved runtime proof that belongs to M1. Start M1 after this increment is reviewed.
