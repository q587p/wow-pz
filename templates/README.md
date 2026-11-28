# Non-deployable templates

Files ending in `.in` are reference templates with unresolved decisions. They are not working PZ files and must never be copied unchanged into `runtime/`.

During M1 inspect the selected patch and an actual working export. Then create the needed authored files under `source/runtime/`, replace all values with verified data, and stage them to the recorded version directory. Runtime checks reject leftover `.in` files and `{{...}}` markers.

`mod.info.in` deliberately omits a poster, Workshop ID, dependency list and min/max version keys that have not been verified. `map.info.in` deliberately omits a vanilla-world fallback. `spawnpoints.lua.in` illustrates a common shape only; use the selected editor's actual output/loader requirements, including occupation key and coordinate convention. These templates are not a complete list of a map's required files.

After M1 extend the template set only with proven configuration, not guesses. Keep original game/editor bundles outside this repository.
