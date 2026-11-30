# Changelog

## Unreleased

### Локальні інструменти й тайли — 2026-12-01

- Встановлений portable-комплект перенесено до ігнорованого `tools/local/`. Журнали перевірок залишено в `evidence/raw/`, SHA-256 архівів записано у структурованому записі сумісності.
- Перед експортом перевіряємо всі використані ID тайлів у редакторі та цільовому білді гри, зокрема посилання з програмно згенерованих будівель. Відсутні аркуші поза посиланнями комірки не блокують її.

### Комплект редакторів M0 — 2026-11-29

- Перевірено й запущено portable WorldEd, TileZed і BuildingEd build `20261119d`. Зафіксовано SHA-256 обох архівів і сім відсутніх аркушів тайлів.
- Обрано Native256 та GUI-експорт 8×8 для майбутньої проби. Задокументовано координати, очікувану структуру, редакторські Lua API і діагностику запуску гри.
- Уточнено однакові правила доставки змін і випуску мапи в промптах, оновлено стан попереднього PR.

### Узгодження промптів — 2026-11-29

- У bootstrap, M1 і continue конкретизовано заборону релізів мапи, Steam Workshop upload і створення нового remote repository; звичайний commit/push/PR у наявному репозиторії явно дозволено за AGENTS.md.

### M0 investigation — 2026-11-28

- За вказівкою користувача встановлено правило: кожний інкремент оформлюється через PR за замовчуванням, з явними винятками лише за окремою вказівкою.
- Закріплено дію явного дозволу до завершення погодженої операції без повторних запитань; пізніший дозвіл скасовує попереднє обмеження для тієї самої дії.
- Збережено й перевірено каркас наданого пакета; зафіксовано локальні PZ 42.22.2 / public і runtime grid 256/8.
- Додано звіт M0, результати SW-002–005, журнал візуального референсу та точну передачу роботи для відсутніх редакторів/тайлів.
- Ігрової мапи й експорту немає; ігрова перевірка NOT_RUN, M0 залишається blocked.

## 0.1.0 — 2026-11-28

- Added project brief, map design, architecture, phased roadmap and first task cards.
- Added English Codex prompts, working instructions and evidence requirements.
- Added an unverified compatibility record, metadata templates and a read-only scaffold checker.
- Added attribution drafts, provenance register and primary-source references.
- No playable map, game assets, toolchain installation or in-game validation is included.
