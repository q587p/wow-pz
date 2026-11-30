# M0 / SW-001 — локальне середовище

Дата: **2026-11-28**, Europe/Kiev. Прогрес M0: **blocked**; незалежна частина готова до рев'ю, доказ **statically_checked**. Сумісність мапи не підтверджено. M1 не розпочато.

Звіт фіксує первинне обстеження M0 до створення Git-історії. [Наступна перевірка редакторів і профілю SW-002/SW-003](M0-editor-toolchain.md) замінює наведені тут початкові висновки щодо доступності редакторів і тайлів. Порівняння з ZIP нижче описує початковий M0-інкремент.

## Каркас і межі перевірки

На початку checkout містив лише `.git`, без комітів на `main` та без файлів проєкту. Наданий `stormwind-pz-b42-starter-v0.1.0.zip` розпаковано без зовнішньої папки-обгортки, зі збереженням усієї структури. Перед записом перевірено відсутність перезаписів, виходів із кореня та `.git` у ZIP. Перед розпакуванням збіглися контрольні суми **51/51** файлів із `PACKAGE-CONTENTS.sha256`; разом із самим маніфестом розпаковано **52** файли. SHA-256 ZIP: `055990e678ee4f8f75a6dc503ca29effb4a8496f83886b3c76de1b4492f83326`.

Маніфест залишено як контрольну суму початкового пакета; після цього інкременту він не є маніфестом поточного checkout. Рев'ю проводиться порівнянням із файлами ZIP, оскільки Git HEAD відсутній. Інструкції архіву застосовано в межах прямо запитаного bootstrap; довідкові документи не надають окремої авторизації на встановлення, публікацію чи розгортання.

Локальні абсолютні шляхи налаштовано в ігнорованому `config/local.json`; у публічних файлах приватних шляхів немає. Сирі логи й створені грою кеші залишено в ігнорованому `evidence/raw/`; нижче наведено лише потрібні технічні уривки. Збереження користувача й сторонні моди не відкривалися та не змінювалися.

## Підтверджені спостереження

| Параметр | Факт / джерело | Межа висновку |
| --- | --- | --- |
| ОС | `Microsoft Windows 10.0.19045`, RuntimeInformation.OSDescription | Локальна ОС, не профіль сумісності мапи |
| Python | **3.12.14**, наявний bundled runtime Codex | Команда `python` у PATH вказує на недоступний WindowsApps alias; використано реальний executable, збережений у `local.python_path` |
| Steam library | Отримана зі шляху запущеного Steam і його `steamapps/libraryfolders.vdf`; manifest app **108600** | Не припущено drive; перевірено оголошену бібліотеку |
| Patch | **42.22.2**, revision **3d39148846**, pzbullet **1.0.0.28** | Записано фактичним локальним процесом; не перенесено з вебнотаток |
| Branch / Steam build | `BetaKey=public` у UserConfig і MountedConfig; `buildid=26486631`, `StateFlags=4` | Branch підтверджено manifest; режим `-nosteam` тестового запуску branch не змінює |
| Runtime cell | **256 squares**, `IsoCell.CELL_SIZE_IN_SQUARES=256`, `CELL_SIZE_IN_CHUNKS=32` | ConstantValue у встановленому `projectzomboid.jar`; це не source grid |
| Chunk | **8 squares**, `IsoChunkMap.CHUNK_SIZE_IN_SQUARES=8` | Той самий встановлений JAR |
| Штатний зразок | `media/maps/Muldraugh, KY/map.info`: `fixed2x=true`, `description=Chunk size is 8x8, Cell size is 256x256`; у папці є непорожні `.lotheader` | Підкріплює runtime grid; штатна мапа не доводить структуру standalone-моду |
| Game assets | Існують `media/texturepacks/*.pack` | Це ігрові pack-файли, не підтверджений PNG-набір для редакторів |

Константи прочитано статично стандартними `zipfile`/`struct` Python із class constant pool і атрибутів ConstantValue; під час цієї статичної перевірки Java-класи не запускалися, JAR не змінювався. SHA-256 обстежених частин:

| Файл відносно game_dir / JAR | SHA-256 |
| --- | --- |
| `media/maps/Muldraugh, KY/map.info` | `2b1012cd76fb0338a67b0a9756f46314887a479b9b1da0740363be3a31881061` |
| `zombie/iso/IsoCell.class` у JAR | `6c261778f1fac0c660ba8b6167b9bf5d318e8bd126378e3c1b3667c9469910ab` |
| `zombie/iso/IsoChunkMap.class` у JAR | `7a64d736a95ba700afd2916ad7a93875ce39ce9390f7b1ea14197d1e90db49e4` |

У `state/compatibility.json` заповнено лише patch, branch, runtime cell і chunk. `source_cell_size`, origin, `mod_version_dir`, editor/tiles fields та `export_profile` залишено `null`; `required_runtime_files=[]`, бо власного експорту ще немає. `verified_at=null`, `smoke_test.status=not_run`, без вигаданих посилань на ігрові докази.

## Доступ до гри й редакторів

Перевірено наявні конфігурації, каталоги проєкту та батьківський PZ-каталог, верхній рівень локального каталогу програм, імена завантажених архівів/папок, оголошену Steam library та inventory програм/вікон Computer Use. WorldEd/PZWorldEd, TileZed, BuildingEd і редакторський Tiles bundle там не знайдені. Суцільного сканування дисків не було; інсталяція в іншому місці залишається можливою. Запитано її шлях; відсутність відповіді не є доказом відсутності інсталяції.

Steam має доступне вікно. Для PZ виконано два ізольовані запуски встановленого `ProjectZomboid64.exe` з working directory `local.game_dir` і аргументами `-nosteam -cachedir=<окремий абсолютний шлях у evidence/raw/>`. Підтримку обох прапорців попередньо знайдено у встановленому MainScreenState.class. Перший запуск був прихований, другий — звичайний GUI-запуск. Кеші: `M0-game-cache/` і `M0-game-gui/`.

Обидва `version.txt` містять:

```text
42.22.2 3d39148846
revision=3d39148846 pzbullet=1.0.0.28
```

SHA-256 кожного `version.txt`: `03cc09454f4b7daba02ba1b93fd9a0522fb418adda021f2ba5025ab8e44496cc`.

У `console.txt` є `version=42.22.2 3d39148846 ... demo=false`; другий процес дійшов до `Game booting` і виходу з TISLogoState. Водночас журнал містить WMI access warnings та AngelCodeFont texture errors. Причину цих повідомлень не встановлено; чистий старт не заявляється. `sky.list_windows()` не повернув керованого вікна PZ, хоча процес мав title `Project Zomboid`. Немає скриншота меню чи підтвердження доступності ігрового GUI. Після запиту штатного закриття завершено лише створені M0-процеси; користувацькі процеси не зупинялися.

`local.zomboid_user_dir` навмисно вказує на **ізольований кеш другого M0-запуску**, а не на знайдені старі дані користувача. Типові перевірені місця старого Zomboid-каталогу не існували; іншого місця не встановлено. Гра сама створила в кеші службові каталоги, зокрема Saves, але світ не запускався. Лог версії не є тестом мапи.

Editor startup/open/save/export: **NOT_RUN**. Вхід у меню PZ: **NOT_CONFIRMED**. Map load, spawn, collisions, loot, save/reload, performance: **NOT_RUN**.

## Документований кандидат, а не встановлений toolchain

[Офіційний каталог PZ tools](https://projectzomboid.com/tools/) під час цього обстеження повернув HTTP 401; доступний офіційний комплект не встановлено. Для передачі роботи обстежено первинне джерело автора community fork: [PZ Mapping Tools, tag 43.00B261119d, build 20261119d](https://github.com/Unjammer/PZ_Mapping_Tools/releases/tag/43.00B261119d). Це назва версії інструмента, не номер установленої PZ.

Реліз містить посилання на Tilesheets **42.22.2** та ZIP `PZ_Mapping_Tools_build20261119d.zip`; GitHub API публікує для ZIP digest `sha256:fa72509b0405a9fe85d75d972cffa106b8fcf567668feafc8c55293fc23d99b9`. Це очікувана сума редакторського архіву за даними сервера, **не** локально обчислена сума завантаження і **не** SHA-256 тайлів. Архіви редакторів і тайлів не завантажувалися й не запускалися; відповідність локального комплекту не заявляється.

Прочитано через GitHub connector на конкретному tag:

- [Guide](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/docs/TileZed/PZToolsGuide.html), Git blob `28f711b6e9ebd9eac5db131107ba4e2a11c144e2`: Native256, origin додається один раз, редакторський Lua, повний GUI export.
- [New World UI](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/WorldEd/src/editor/newworlddialog.ui), blob `331bccf2fd65ac596eeac43f28dafa35f5771bca`, та [реалізація](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/WorldEd/src/editor/newworlddialog.cpp), blob `a420873108e938b35ff9f593e53d197bbdc35eb6`: вибір Legacy300/Native256 і ширини/висоти світу в cells.
- [Main window](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/WorldEd/src/editor/mainwindow.cpp), blob `e09f508cb3cb916b443b6c48cb7a03dd1814318d`: дії Generate Lots All/Selected 8x8 і Export Complete Mod 8x8.

Кандидат Native256 відповідає спостереженому runtime 256/8, але ще не обраний у локальному редакторі. Його origin має додаватися один раз у cell coordinates; значення origin і spawn coordinates не затверджено. Старі 300-cell проєкти не конвертуємо зміною числа.

Guide описує `42.0/mod.info` та `common/media/maps/<map>/...`, тоді як поточний checker очікує map.info під version directory. Також guide перелічує LOT/bin, а [нотатки TIS 42.22.2](https://theindiestone.com/forums/topic/103067-42222-stable-released/) згадують `.source`/DEV cache. Це **відкриті питання контракту**, не підстава вручну виготовляти файли, пересувати generated data або послаблювати checker. Обраний реальний export і loader мають визначити потрібні файли в M1. Штатний examplemod у встановленій грі має старий root mod.info й теж не підтверджує versioned standalone layout.

Перевірена документація має Lua API усередині редактора; unattended exporter не встановлено. Окремий Play Map Source у цьому fork використовує Java agent і не замінює звичайний export. Для цього проєкту передбачено GUI export без додаткового Java loader.

## Мінімальна передача роботи

Спочатку, для закриття M0 після рев'ю цього інкременту:

1. Надати фактичні шляхи наявних редакторів і тайлів або підготувати локальний узгоджений комплект. Кандидат наведено вище; це не вимога встановлювати саме fork. У `config/local.json` заповнити `worlded_path`, `tilezed_path`, `buildinged_path`, `tiles_dir`. Ігрові pack-файли не підставляти замість editor PNG bundle.
2. Відкрити WorldEd/PZWorldEd, TileZed і BuildingEd; записати About/release для кожного, джерело комплекту, назву/версію та SHA-256 фактичного архіву тайлів, результат відкриття штатних тайлів і відсутність missing textures. Для кандидата потрібні весь portable bundle, packaged config і окремий Tiles-каталог.
3. Підтвердити доступне вікно PZ або ручний запуск до меню з окремим кешем; зафіксувати результат старту й згадані помилки. Не відкривати старий світ. Обрати local source grid/export route за встановленим комплектом; оновити SW-002/SW-003 і повернути M0 на рев'ю.

Найменший справжній експорт — **план для M1 після рев'ю**, не виконаний у цьому інкременті:

1. Для саме наведеного кандидата: WorldEd **File → New World**, Width **1**, Height **1**, **256 x 256 (Native)**; зберегти власний `source/world/M1-smoke.pzw`. У TileZed створити відповідний 256×256 TMX у `source/terrain/`; перевірити й записати фактичне призначення комірці. Якщо встановлена інша версія, спочатку звірити її UI й grid, не переносити ці кнопки навмання.
2. Створити просту землю/стежку й мінімальну одноповерхову будівлю в BuildingEd з дверима, вікном, дахом і контейнером; зберегти TBX у `source/buildings/`, розмістити в світі. Вибрати штатні RoomDef/container з локального каталогу. Задати й записати origin та одну SpawnPoint на реальній підлозі; не вигадувати occupation keys, tile IDs чи координати.
3. Зберегти всі sources. Виконати **File → Export Complete Mod (8x8)...**, `mod_id=StormwindPZ`, `map_id=Stormwind`, у **новий порожній каталог** `exports/M1-smoke-first/`; записати фактичні поля діалогу й налаштування. Вказані ID звірити з emitted metadata. Не використовувати Play Map Source як доказ файлів експорту.
4. Зберегти PZW/TMX/TBX, налаштування, журнал export та повний список вихідних файлів із розмірами/SHA-256. За результатом визначити version/common layout, origin mapping і required files. Якщо layout відрізняється від checker, зробити окрему обґрунтовану правку під реальний export; не виправляти binary вручну.
5. Ручне складання: переглянути список власних emitted files → зібрати повне дерево `runtime/StormwindPZ/` зі збереженням common → заповнити baseline/manifest → runtime preflight → лише потім preview копіювання до **власної** папки моду в ізольованому кеші, із backup попереднього власного output, якщо він існує. Не встановлювати шаблони `.in` як мод.
6. Окремий новий тестовий світ: standalone load/spawn, двері/інтер'єр/контейнер, збереження й reload; звіт із patch, settings, export hash і логом. Повторний export у другу нову папку та порівняння; друга суміжна комірка — пізніша перевірка SW-015. Самі наявні metadata або preview не означають PASS.

## Виконані команди й результати

Для повторення в цьому checkout, без зміни системного PATH:

```powershell
$local = Get-Content -LiteralPath config/local.json -Raw | ConvertFrom-Json
& $local.python_path --version
& $local.python_path tools/project_check.py
& $local.python_path tools/project_check.py --doctor
& $local.python_path tools/project_check.py --runtime
git check-ignore config/local.json evidence/raw/M0-game-cache/console.txt evidence/raw/M0-game-gui/console.txt
```

| Перевірка | Результат |
| --- | --- |
| Python version | 3.12.14 |
| Default scaffold, до та після змін | **PASS**, exit 0; recorded game status NOT_RUN |
| `--doctor` після local config | **BLOCKED**, exit 2; game_dir і isolated zomboid_user_dir існують; не задані worlded_path, tilezed_path, buildinged_path, tiles_dir |
| `--runtime` | **BLOCKED**, exit 2; неповний baseline і відсутній справжній export/required file list; це очікуваний блокер, не PASS |
| `git check-ignore` | Усі три зазначені приватні шляхи ігноруються |
| Рев'ю змінених Markdown/JSON | PASS: локальні Markdown links існують, приватних абсолютних шляхів і trailing whitespace немає; unknown fields та NOT_RUN збережені |
| Sources/runtime та ізольовані Saves | Лише початкові `.gitkeep` у робочих source/runtime-каталогах; файлів тестових світів у двох M0-кешах немає |
| Перевірка змін проти ZIP | Змінено лише CHANGELOG.md, references/README.md, state/STATUS.md, state/compatibility.json, tasks/SW-001-baseline.md; додано цей звіт. Решта 46 файлів початкового маніфесту збережені байт у байт |

Візуальний орієнтир SW-004 зафіксовано в [журналі референсів](../references/README.md): текст сторінки прочитано, її зображення вебінструмент не отримав; точне планування візуально не перевірено. Геометрію міста не починали. Публікації, deployment, імпорту WoW assets, змін сторонніх модів і старих saves немає. Наступний малий крок — **рев'ю цього M0-інкременту та локальний запуск редакторського комплекту для SW-002**.
