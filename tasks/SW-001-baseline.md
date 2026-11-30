# SW-001 — Establish the local Build 42 baseline

Milestone: M0. Task state: review. Evidence stage: statically_checked (local environment and initial export profile). Parent acceptance: SW-002–SW-005 in the roadmap.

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

## Результат інкременту — 2026-11-28

У першому інкременті M0 був `blocked` через SW-002 і SW-003. Нижче наведено стан на той момент. [Первинний звіт](../evidence/M0-environment.md).

| Підзадача | Прогрес / доказ | Результат і залежність |
| --- | --- | --- |
| SW-001 | blocked / statically_checked | Встановлено ОС, Python, patch 42.22.2, revision, public branch, Steam build ID; приватні шляхи в ігнорованому local.json. Редактори й повний профіль невідомі. |
| SW-002 | blocked / planned | Бінарні файли й PNG-набір тайлів у перевірених місцях не знайдені. Потрібні їхні локальні шляхи, версії та фактичний запуск кожного редактора. Вебреліз — лише кандидат. |
| SW-003 | blocked / statically_checked | Runtime 256/8 підтверджено встановленою грою. Описано кандидат Native256 і реальну GUI-команду експорту; source grid, origin, version folder та required files не затверджені без локального комплекту. Доведення export/load належить M1. |
| SW-004 | done / statically_checked | Збережено Vanilla / Classic Era, парк, без порту; обрано офіційний Blizzard City Tour і заповнено журнал у references/README.md. Наявний перелік районів не розширено. |
| SW-005 | done / statically_checked | Каркас збережено, checker пройдено, source/runtime/evidence розділено, описано ручний цикл без пакувальника чи deployment helper. Doctor/runtime blockers залишені явними. |

Експорт, завантаження мапи, спавн, колізії, лут і save/reload — **NOT_RUN**. Для цього інкременту ізольований запуск гри підтвердив версію.

## Результат SW-002 і SW-003 — 2026-11-29

| Підзадача | Прогрес / доказ | Результат |
| --- | --- | --- |
| SW-002 | done / statically_checked | Перевірено походження, SHA-256 і вміст архівів. Усі три редактори завершили запуск із build `20261119d` і завантажили 538 із 545 записів каталогу. Сім відсутніх аркушів зафіксовано, основні штатні аркуші для майбутньої проби наявні. |
| SW-003 | done / statically_checked | Вибрано Native256 і GUI `Export Complete Mod (8x8)`. Зафіксовано додавання origin у комірках і очікуване дерево `common` з опційним `42.0`. Контракт завантажувача та фактичні файли перевірятимуться в M1. |
| SW-001 / M0 | review / statically_checked | Критерії підготовки виконано. GUI-дії, справжній експорт і завантаження мапи залишаються відкритими перевірками. |

[Точні докази, Lua й мінімальна передача роботи](../evidence/M0-editor-toolchain.md). M1 лишається `todo`, всі тести власної мапи **NOT_RUN**.
