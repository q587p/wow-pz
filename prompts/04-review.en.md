# Review the completed increment

Review only the changed files and affected map areas for the current Stormwind PZ task. Read `AGENTS.md`, the task's acceptance criteria, the diff, compatibility baseline and supplied evidence. Do not perform broad unrelated refactoring.

Check correctness, source/export separation, actual versus claimed test execution, coordinate/grid consistency, spawn/room/loot assumptions, runtime-file completeness, save compatibility implications, path safety and provenance of newly included materials. Where game behavior is relevant, check that evidence came from the pinned build and the actual export under review.

Report findings in Ukrainian, ordered by severity, with a concrete file/area, consequence and minimal remedy. If no material findings exist, say so and list any remaining unrun acceptance checks. Do not infer “playable” from a successful JSON check. Distinguish code defects from unresolved manual validation.

After review, identify whether this increment is ready for the next task. Do not move to a later milestone by silently weakening its acceptance criteria.
