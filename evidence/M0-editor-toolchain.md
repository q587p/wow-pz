# M0 — комплект редакторів і профіль експорту

Дата перевірки — 2026-11-29. SW-002 і SW-003 виконано. Доказ M0 — `statically_checked`. Експорт, завантаження власної мапи й ігрові тести — `NOT_RUN`.

## SW-002 — походження і запуск

| Артефакт | Результат |
| --- | --- |
| ZIP редакторів, 35 141 371 байт | SHA-256 `fa72509b0405a9fe85d75d972cffa106b8fcf567668feafc8c55293fc23d99b9` збігається з digest GitHub Release API. У ZIP 776 записів, зокрема три потрібні EXE, Qt 5.14.2, каталоги, довідка, ліцензії та `SOURCE-OFFER.txt`. [Реліз 43.00B261119d](https://github.com/Unjammer/PZ_Mapping_Tools/releases/tag/43.00B261119d) |
| `tilesheets_42.22.zip`, 420 075 210 байт | Файл із посилання автора `Tilesheets 42.22.2` сервер видав під коротшою назвою. Локальний SHA-256 `88b583e2862cdc5e842673b874765090ee453b6356c2b9943aa0041bbbcfe3e4`. Опублікованого digest для порівняння не знайдено. У ZIP 547 записів, з них 540 файлів із PNG-сигнатурами. [Пакет тайлів автора](https://drive.google.com/file/d/1PqTFiTRx6OycmAU9F5gkTPXMCiUtXVP/view) |

До запуску перевірено CRC всіх записів, шляхи розпакування, колізії і відсутність посилань. Три EXE зі статусом Authenticode `NotSigned` походять із ZIP, перевіреного за digest релізу. `shared/pztoolsbuild.h` у дереві тега містить `20261115b`, тоді як changelog у ZIP і журнали виконання збігаються на `20261119d`. Відповідність вихідного дерева бінарній збірці не відтворено. [Build ID у дереві тега](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/shared/pztoolsbuild.h)

Portable-комплект у `evidence/raw/m0-toolchain/portable/` автоматично розпізнав сусідній `Tiles/` і записав налаштування та журнали у свій `settings/`. Шляхи внесено до ігнорованого `config/local.json`. Усі три процеси відповідали та дійшли до ініціалізації головних вікон за журналами.

| Редактор | Факт | SHA-256 приватного журналу |
| --- | --- | --- |
| WorldEd | Build `20261119d`, вікно Untitled, стартові задачі завершені | `a17cef68b4d4429dd30769108a33a1491049bb3d0c3e8b5a0983acbd5be5bc4f` |
| TileZed | Build `20261119d`, будівельні каталоги 4/4, журнал ініціалізації вікна | `af3c64f31cdd957942f39749966d9ef1b8cefc8fcf03aac39efd8e478bb11154` |
| BuildingEd | Build `20261119d`, будівельні каталоги 4/4, заголовок головного вікна | `df44b8479971f9605bc5909205793c42a90d2667615270701895fe603eca2290` |

Кожен журнал зафіксував 545 запитаних, 538 завантажених, 7 відсутніх і 0 у черзі. Відсутні `alokin_test_sheet`, `bed_overlays_large`, `blends_natural_01_TEST`, `camping_03 (ayrton orio's conflicted copy 2025-09-10)`, `camping_04_on`, `floors_overlay_wood_01`, `location_orphanage`. Аркуші `carpentry_01`, `floors_interior_tilesandwood_01`, `fixtures_doors_01`, `fixtures_windows_01` і `roofs_01` є у каталозі редактора, у вигляді PNG, а їхні назви знайдено в локальному `Tiles2x.pack`. Збіг окремих tile ID і рендеринг ще потребують ігрової проби. Доступного вікна для керування не було. Діагностичні процеси закрито.

## SW-003 — профіль для першої проби

- Обрано **Native256**. Одна TMX має 256×256 квадратів. Runtime 42.22.2 використовує 32×32 чанки на комірку та 8×8 квадратів на чанк.
- `World Origin (X, Y)` задається в комірках. Координата вихідної комірки дорівнює `cell + origin`. Глобальна координата квадрата дорівнює `(cell + origin) * 256 + local square` по кожній осі. Конкретний X/Y ще не обрано.
- Для M1 після рев’ю — WorldEd **File → New World**, **256 × 256 (Native)**, 1×1. Зберегти PZW, прив’язати власну тестову TMX і TBX. У **File → Export Complete Mod (8x8)...** задати origin, ID моду, ім’я мапи й порожній staging-каталог. Зберегти журнал, параметри й перелік фактичних файлів відносно кореня моду.
- Діалог передбачає `<mod>/common/mod.info` і `<mod>/common/media/maps/<map>/map.info`. Опційна папка `42.0` додає `42.0/mod.info`. Очікувані файли геометрії — `X_Y.lotheader`, `world_X_Y.lotpack`. Склад `chunkdata_X_Y.bin`, Lua, XML і біомап установлюється за налаштуваннями та фактичним результатом. [Діалог експорту](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/WorldEd/src/editor/generatelotsdialog.cpp) · [Гід редактора](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/docs/TileZed/PZToolsGuide.html)

`mod_version_dir`, координати origin і `verified_at` лишено `null`, список обов’язкових файлів порожній. `--runtime` наразі очікує `map.info` під версійним каталогом. Розбіжність із документованим `common` слід вирішити за результатом реального експорту й тесту завантажувача у M1.

## Lua для майбутніх інкрементів

TileZed підтримує скрипти для поточної TMX, каталогу TMX і світу WorldEd. Доречні задачі після M1 — інвентаризація тайлів і шарів, пошук відсутніх ресурсів, повторювані заливки й заміни, перевірка `RoomDef` і зон, робота з BMP та правилами. Інтерактивні інструменти підтримують Undo. [TileZed Lua](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/docs/TileZed/LuaScripting.html)

BuildingEd документує читання й заливку кімнат, поверхи, об’єкти та шари користувацьких тайлів. Перші проби можуть перевіряти неповні кімнати й робити повторювані внутрішні заповнення з перевірених TBX. `app:invoke()` в обох редакторах ставить у чергу лише дозволені Qt-дії після успіху скрипту, а дії з діалогами відкривають звичайні вікна. Повний експорт WorldEd заплановано через GUI. `Play Map Source` використовує Java agent поза обраною процедурою. [BuildingEd Lua](https://github.com/Unjammer/PZ_Mapping_Tools/blob/43.00B261119d/TileZed/src/tiled/BuildingEditor/manual/LuaScripting.html)

## Повторна діагностика гри

Штатний `ProjectZomboid64.exe` з `-nosteam` і новим `-cachedir` у системному тимчасовому каталозі створив вікно, що відповідало, ініціалізував OpenGL 4.6 і дійшов до `Game booting` та виходу з `TISLogoState`. Меню візуально не підтверджено. Процес закрито, файлів світу **0**. SHA-256 приватної копії `console.txt` — `731ee5d0d62157c8de1934f2242653712cacf1acda12313811b9b76070ce0355`.

Ті самі `AngelCodeFont` повідомлення відтворилися під час старту. `mainfont.fnt` і `mainfont2.fnt` посилаються на окремі PNG, відсутні на диску. У встановленому `UI.pack` є обидві назви текстур. `fonts/zomboidDialogue.fnt` посилається на відсутній `zomboidDialogue.bmfc_0.png`. Поруч є `zomboidDialogue_0.png`. Видимість шрифтів і роботу fallback ще не перевірено. `ZipLogs` повторно отримав `AccessDeniedException` під час `GameWindow.exit` поза OneDrive. Причину відмови доступу не встановлено.

Scaffold і `--doctor` проходять. `--runtime` заблоковано до підтвердження origin, layout і фактичних файлів. Найменша ручна перевірка перед M1 — відкрити WorldEd із налаштованого portable-каталогу, перевірити штатну палітру, потім запустити PZ з окремим `-cachedir` до меню й перевірити читабельність шрифтів.
