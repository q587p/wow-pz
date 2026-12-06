# M1 — перша тестова комірка

**2026-12-06.** SW-011 — джерела збережено й оглянуто в редакторах. SW-012 — комірку експортовано та підготовлено локальний пакет. SW-013 призупинено на прохання користувача після ізольованого запуску PZ, перед перевіркою меню.

## Джерела та редакторська перевірка

- WorldEd `20261119d` відкрив проєкт із позначкою `256 x 256 - NATIVE`. `File → BMP To TMX → All Cells…` із типовими `Rules.txt`, `Blends.txt` і `MapBaseXML.txt` створила `source/terrain/m1-smoke_0_0.tmx`. Призначення згенерованих мап і попередження про невідомі кольори були ввімкнені, автовиправлення кольорів вимкнено. У відкритій комірці видно траву й неперервну ґрунтову стежку.
- Власну будівлю задано в редагованому TBX за схемою читача й автора файлів із тегу `43.00B261119d`. BuildingEd `20261119d` відкрив і перезберіг її. Візуально підтверджено підлогу, внутрішні та зовнішні стіни, двері, вікно, полицю і покриття даху на рівні 1. Кімната `shed` займає рівень 0. [Формат TBX у вихідному коді](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/TileZed/src/tiled/BuildingEditor/buildingwriter.cpp)
- WorldEd зберіг будівлю в комірці (0, 0) з локальною позицією (122, 117, 0) та спавн `unemployed` на стежці в (131, 137, 0). Двері виходять у бік стежки через два квадрати трави. Шлях до TileDefs очищено в PZW перед комітом. Під час наступного експорту треба вибрати `<game_dir>/media/tile_definitions`.
- У редакторському PNG-каталозі й пакунках `Tiles2x*.pack` встановленої гри знайдено 28 потенційних тайлів ґрунту та переходів для використаних кольорів і всі 215 імен тайлів, які BuildingEd зберіг у TBX, включно з варіантами каталогу. Для ґрунту TMX зберігає bitmap і правила. Видимі шари формує редактор за цими даними. Кандидат полиці — `furniture_shelving_01_10`. Експортер повідомив про один об’єкт кімнати. Доступ до інвентарю полиці і наповнення лутом — `NOT_RUN`.
- `prepare_m1_smoke.py` відтворює дві маски 256×256 та heatmap 32×32. У heatmap 16 пікселів мають червоне значення 16, X=17–20, Y=13–16. Решта нульова, у тому числі на спавні. Інтенсивність задає щільність, а появу окремого зомбі треба спостерігати у грі. Lua в редакторах — `NOT_RUN`.

| Джерело | Розмір | SHA-256 |
| --- | ---: | --- |
| `source/terrain/m1-smoke_0_0.tmx` | 213490 | `63a2920c9ed685de93db73ffe9779acce59689eebba17a2e6fc3a7ed90a0b64e` |
| `source/buildings/m1-smoke.tbx` | 17859 | `657fada2f3618ca5ab4c9c854ac333746008a938c32407ac4258300da7fc128d` |
| `source/terrain/m1-smoke-zombies.png` | 93 | `de467cea27ac160a85031c4010951a0dba09320a1dcf95cc8f487b5572a8d8b5` |

## Штатний експорт 8×8

У WorldEd `20261119d` виконано `File → Export Complete Mod (8x8)…` з origin (5, 5), ID `StormwindPZ`, назвою `Stormwind PZ`, папкою `Stormwind` і ввімкненим `Create 42.0 metadata folder`. Джерела — heatmap із `source/terrain/` і TileDefs гри 42.22.2. Постер, заповнення дірок і `.source` були вимкнені. Діалог `Finished!` показав 1 будівлю, 1 кімнату, 1 прямокутник кімнати й 1 об’єкт кімнати. Окремо виконано `File → Write Spawn Points…` і збережено світ. Згенерований Lua записав абсолютну точку появи (1411, 1417, 0).

| Шлях від кореня моду | Байти | SHA-256 |
| --- | ---: | --- |
| `42.0/mod.info` | 72 | `e927552f4d850a110c7011bbaada0a5795a138205ba3feaee8d80cf0ab91229d` |
| `common/mod.info` | 72 | `e927552f4d850a110c7011bbaada0a5795a138205ba3feaee8d80cf0ab91229d` |
| `common/media/maps/Stormwind/5_5.lotheader` | 1827 | `66b6637afc76cd27058253d9968663a57fbdfa008a40446a428c0becc4d7b6fb` |
| `common/media/maps/Stormwind/chunkdata_5_5.bin` | 1282 | `eccdea04e3e1383cee926e7b1a642228605fda8878a62334376caa0342eb67c1` |
| `common/media/maps/Stormwind/map.info` | 17 | `4587e6bc0f8f5e41a3a788cdf412cef1aaee095fde97efb174e797c1b1c939d6` |
| `common/media/maps/Stormwind/spawnpoints.lua` | 102 | `1c77a3cacbe557c20a30f50e29b728b8fea53870d8f3714b511c2e0d63799e30` |
| `common/media/maps/Stormwind/world_5_5.lotpack` | 804028 | `a6fcb11bbee23d83c8141a637a4590747ec798884c777606d8d9ccacdfbae064` |

Дерево `exports/m1-smoke/StormwindPZ/` перенесено до `runtime/StormwindPZ/` і в `mods/StormwindPZ/` чистого `-cachedir`. Усі сім SHA-256 збіглися. Фактичний `map.info` один і міститься в `common`. `--runtime` очікує `map.info` під `42.0` і залишається заблокованим до підтвердження завантажувача. Дані експорту — поза Git.

## Точка зупинки в грі

Ізольований PZ 42.22.2, ревізія `3d39148846`, Steam build `26486631/public`, дійшов до `Game booting` і виходу з `TISLogoState`. Помилки текстур `mainfont_0.png`, `mainfont2_0.png` та `zomboidDialogue.bmfc_0.png` відтворилися. Перший процес запущено з PowerShell і штатно зупинено. Другий запущено через локальний ярлик з `-nosteam` і тим самим `-cachedir`. Computer Use повернув вікно `Project Zomboid`. Зчитування меню не завершилося перед паузою. Файлів світу у тестовому кеші на момент зупинки — **0**.

SHA-256 журналу другого запуску `evidence/raw/m1-first-cell/paused-game-console.txt` — `59ae83a5a60531d824d4e5ddb387e1be9d25eae2c3fa8f1a0f8b98d9cc859a34`. Scaffold, `--doctor` і `git diff --check` пройшли. `--runtime` повернув код 2 з одним відсутнім шляхом `42.0/media/maps/Stormwind/map.info`.

Після паузи продовжити з цього вікна. Якщо процес закрито, запустити локальний `evidence/raw/m1-first-cell/Stormwind M1 smoke test.lnk`. Перевірити меню й читабельність, відкрити **Mods** і знайти `Stormwind PZ`, увімкнути його та спробувати вибрати `Stormwind` у новій одиночній грі. Після першого завантаження зафіксувати поведінку завантажувача й адаптувати `--runtime` до підтвердженого дерева. Докладні ігрові перевірки наведено в [SW-010](../tasks/SW-010-smoke-cell.md).

| Перевірка | Стан |
| --- | --- |
| Інтерактивний WorldEd, BuildingEd, збереження джерел, штатний експорт і копія пакета | PASS |
| Ізольований процес PZ і вихід із `TISLogoState` | PASS |
| Читабельність меню, вплив помилок шрифтів | NOT_RUN |
| Розпізнавання моду й вибір окремої мапи | NOT_RUN |
| Спавн і рух, двері й вікно, поведінка кімнати й даху | NOT_RUN |
| Контейнер, лут і пошук шляху зомбі | NOT_RUN |
| Save, quit і reload | NOT_RUN |

## Початкове обстеження 2026-12-01

| Перевірка | Спостереження |
| --- | --- |
| База | Прийнятий M0 міститься в `main` на `b990138`. [PR комплекту редакторів](https://github.com/q587p/wow-pz/pull/2) |
| Гра | Ізольований запуск підтвердив 42.22.2, ревізію `3d39148846`. Steam manifest підтвердив build `26486631`, гілку `public`. |
| Редактори | SHA-256 трьох установлених EXE збіглися з відповідними файлами перевіреного ZIP 43.00B261119d. Журнали M0 тієї збірки повідомляють `20261119d`. |
| Інтерактивний доступ | Спочатку Computer Use повернув `not approved to use` для трьох редакторів. Після дозволу для WorldEd вікно ідентифіковано як `Untitled - PZWorldEd - Build 20261119d`. Натискання відкрило меню `File`: дерево доступності показало `New...` з ідентифікатором `MainWindow.actionNew`. Наступні дії повернули `user input was detected in this window` і `failed to activate captured window`. Наступний знімок показав екран блокування Windows. Відкриття діалогу `New...` — `NOT_RUN`. Перевірки GUI TileZed і BuildingEd — `NOT_RUN`. |
| Фоновий доступ | Дерево відкритого WorldEd прочитано без активації вікна. Методи введення Computer Use активують цільове вікно, тому в цьому проході дій введення не надсилали. Діагностичні процеси редакторів запускалися приховано. |
| Меню і шрифти PZ | Із `-nosteam` і новим тимчасовим `-cachedir` гра знову зареєструвала помилки `mainfont_0.png`, `mainfont2_0.png` та `zomboidDialogue.bmfc_0.png`. Журнал дійшов до виходу з `TISLogoState`, а процес відповідав. Керованого вікна гри не повернуто, тому меню, читабельність і гра залишаються `NOT_RUN`. Зупинено тільки тестовий процес. Файлів світу — **0**. |

SHA-256 журналу гри — `c2d7d3f848511e758fc0c0c7570f31fa6e02bc76c451ed21c32c475cc28bf7ae`. Приватні `console.txt` і `version.txt` збережено в ігнорованому `evidence/raw/m1-first-cell/`.

## Підготовлені джерела та межі автоматизації

`python source/terrain/prepare_m1_smoke.py` відтворює дві RGB-маски 256×256 через стандартну бібліотеку Python. Земля повністю покрита травою, а смуга ґрунту завширшки три квадрати проходить через X=130–132, Y=80–159. Сусідня маска рослинності порожня, щоб залишити маршрут вільним. Це вхідні PNG для конвертації у WorldEd.

| Файл | Розмір | SHA-256 |
| --- | ---: | --- |
| `source/terrain/m1-smoke.png` | 671 B | `a599991de625fa45aa9ee3a17c284dfee843f255c2321a9ee49389ee1ad3b932` |
| `source/terrain/m1-smoke_veg.png` | 270 B | `54e11226d37944f410956e9a2918ad4bb090485f1c9f5d2150172e06b291ff5c` |

- Кольори `117 117 47` і `120 70 20` зі встановленого `Rules.txt` відповідають Medium Grass і Dirt. У PNG тайлсета є аркуш `blends_natural_01`. У локальному `Tiles2x.floor.pack` знайдено всі вісім базових імен з обох alias, `blends_natural_01_{32,37,38,39,64,69,70,71}`. Після конвертації треба перевірити також тайли, які додадуть правила переходів.
- Для будівлі обрано штатний тип кімнати `shed`. Він є у встановленому `RoomNames.txt`, а `Distributions.lua` гри містить для нього `shelves`, `metal_shelves` і `counter`. Кандидат для перевірки в редакторі — `furniture_shelving_01_10`, що є в `Tiles2x.pack` і каталозі BuildingEd під записом `furniture_shelving_01_010`. Властивість контейнера та доступ до луту ще треба підтвердити.
- `source/world/m1-smoke.pzw` підготовлено як XML із форматом `native-256`, розмірами світу 1×1 і парою PNG, прив’язаною до локальної комірки (0, 0). Шляхи відносні до PZW. Налаштування конвертації призначає результат світу, пише TMX у `source/terrain/` і попереджає про невідомі кольори. SHA-256 PZW на момент перевірки — `c0126b27893fb95e405a101d2d7ea3d6125af22387cd2645f565d62822c8ef49`. [Формат PZW у вихідному коді](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/WorldEd/src/editor/worldwriter.cpp#L70-L85)
- У документації встановленого комплекту описано Lua для огляду карти й будівлі, роботи з тайлами та кімнатами. Виконання Lua у редакторі — `NOT_RUN`.

## Фонові діагностики 20261119d

| Команда | Результат |
| --- | --- |
| `PZWorldEd.exe --validate-bmp-generation=<path-to-m1-smoke.pzw>` | Код 0. WorldEd відкрив проєкт і повідомив `BMP to TMX input validation passed` та `18 required by rules and blends`. Згенерувався кеш прев’ю `.pzeditor/`. Конвертація TMX — `NOT_RUN`. [Код перевірки](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/WorldEd/src/editor/main.cpp#L1686-L1705) |
| `PZWorldEd.exe --validate-tile-properties-cache` | Код 0. Вбудований тест кешу властивостей тайлів пройшов на тимчасових фікстурах. |
| `TileZed.exe --validate-brush-performance` | Код 0. Вбудовані перевірки пензля, Undo, Rules і Blends пройшли без аргументу TMX. |
| `BuildingEd.exe --validate-room-highlight <path-to-tbx>` | Код 0. Встановлений редактор прочитав тимчасову копію комплектного `ba_exterior_north_westside_03.tbx` і перевірив підсвічування кімнати, редагування, Undo/Redo і поворот. Власний TBX ще не створено. |

Журнали у локальному `evidence/raw/m1-first-cell/`. SHA-256 stderr у порядку таблиці: `8228c9e39ae75dcf32e1715ae0322a92b30a657a7482f71f77cf3d1036f557ba`, `d65d45767c66721d5c45eaa121d70ba089dd2133e419528763873b71e2cd8abc`, `21c06d7fae3872f6e021556ea6da1db3b416757bb401d68570a6846106890a6a`, `432aa58800720f613b7c1551be5d44208eff2b6acabb7f9fa142d33de2c746d8`. Спроба запустити першу кеш-діагностику з Qt `offscreen` завершилася тайм-аутом без журналу. Прихований запуск зі штатною платформою Windows пройшов. [Опис діагностик комплекту](https://github.com/Unjammer/PZ_Mapping_Tools/blob/main/docs/Diagnostics-and-Logs.md#reproducing-a-problem)
