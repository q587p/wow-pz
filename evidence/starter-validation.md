# Starter-package verification

Date: 2026-11-28. Package version: 0.1.0.

## Executed

| Check | Actual result |
| --- | --- |
| Python source syntax | Passed |
| Default scaffold command | Exit 0; `SCAFFOLD: PASS` |
| Runtime preflight on the initial empty project | Exit 2; correctly blocked on unrecorded baseline and missing real export |
| Doctor without private local configuration | Exit 2; correctly requests local configuration |
| Path validation | Traversal, absolute paths, backslashes and control characters rejected |
| Synthetic complete file-presence fixture | Static preflight can pass; recorded game status remains NOT_RUN |
| Unresolved placeholder / `.in` runtime file | Rejected |
| Runtime symlink outside package | Rejected |
| Accidental Build 41 baseline | Rejected |
| Passed smoke-test declaration with no evidence reference | Rejected |
| JSON / rights CSV | Parsed successfully; setting-rights record remains unknown |
| Internal Markdown links / task IDs | Resolved; 41 unique roadmap task IDs |
| Cross-document review | No outstanding material consistency findings |

The synthetic fixture tested the checker with temporary text files. It was not a PZ map, was not placed in the delivered runtime directory and provides no evidence about game formats or compatibility. No persistent unit-test framework or dependency was introduced for these preparation checks.

## Not executed

PZ startup, editor startup, editor export, map loading, geometry/collision, spawns, loot, water, zombie behavior, performance and save/reload. All game validation remains **NOT_RUN**. The user's local paths and exact installed patch are unknown.

The archive is a development starter, not a playable mod. The next operation is SW-001 / M0.
