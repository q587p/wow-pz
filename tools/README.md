# Read-only project checks

Requires Python 3.10 or newer; uses only the standard library. Run from the repository root:

```sh
python tools/project_check.py
python tools/project_check.py --doctor
python tools/project_check.py --runtime
```

On Windows, `py -3` can replace `python` if that is your configured Python launcher.

| Mode | What it checks | What it does not establish |
| --- | --- | --- |
| Default | Required source documents, JSON structure, identifiers, baseline field types and safe runtime-relative paths | Game installation or map compatibility |
| `--doctor` | Default checks plus existence/type of explicitly configured paths in ignored `config/local.json` | Installed versions, editor suitability, game ownership or successful launch |
| `--runtime` | Default checks plus a recorded baseline, nonempty declared export file list, required metadata, existing nonempty files, no symlinks or `.in` templates, no unresolved template markers in small UTF-8 files | Correct compiled geometry, Lua execution, room or loot semantics, complete export contents, successful loading or playability |

Exit code `0` means the requested static checks passed. Exit code `2` means an invalid input, missing prerequisite or blocked check. A fresh starter is expected to pass the default check and fail `--runtime` until an actual map export exists. Missing game/editor paths do not fail the default check.

Copy `config/local.example.json` to `config/local.json` yourself, then fill its paths before using `--doctor`. The utility does not create this file. Directory keys must point to directories; `worlded_path`, `tilezed_path` and `buildinged_path` must point to files. Relative paths are resolved from the repository root. No drive scans, environment-variable expansion, executables, network requests, exports, deployments, uploads or filesystem writes occur.

## Establishing a runtime preflight

After recording a real editor export and its toolchain in `state/compatibility.json`, list the required output paths in `required_runtime_files`. These paths are relative to `runtime/<mod_id>/`, use `/` separators, and must not contain empty segments, `.`, `..`, backslashes, drive prefixes, colons or control characters. The checker also requires `<mod_version_dir>/mod.info` and `<mod_version_dir>/media/maps/<map_id>/map.info` regardless of that list. Add actual generated map data to the list; metadata alone cannot describe a complete map.

The utility deliberately does not prescribe legacy binary extensions or fabricate a current export format. Establish that contract from the selected editor and the recorded game patch. All baseline fields must be filled from observations before runtime checks proceed; their presence is checked, their truth is not inferred. `game_version` must be numeric `42.<minor>` or `42.<minor>.<patch>` when recorded; put the branch in `game_branch`. Never invent values to make a check pass.

`smoke_test.status` must be `not_run`, `passed`, `failed` or `blocked`. `not_run` is acceptable when preparing the first local test. The printed in-game status is only the recorded value, never a new test result. A recorded `passed` status requires at least one evidence reference. The utility does not authenticate that evidence. Run the documented in-game smoke test separately and record its actual result.

Templates belong outside `runtime/`. The checker rejects `.in` files anywhere inside the runtime tree and the markers `{{` or `__PLACEHOLDER__` in declared UTF-8 files up to 1 MiB. It does not parse arbitrary binary exports or execute Lua. This is a development preflight, not a security audit or a replacement for review.
