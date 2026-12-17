# Russian (ru) term choices

How `site/i18n/ru.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** вы, lower case, with plural imperatives (Откройте,
Нажмите, Щёлкните, Выберите), as Russian software manuals write. Impersonal
«можно» where the English says "you can". dreem stays in lower case at the
start of a sentence and takes «он».

| English | Rendering | Note |
|---|---|---|
| robot | робот | Animate: «изменить робота», «открытых роботов» |
| robot file, robot folder | файл робота, папка робота | |
| robots folder | папка роботов | Plural genitive keeps it apart from «папка робота» |
| link | звено | корневое, родительское, дочернее звено |
| joint | сочленение | Ball joint: шаровой шарнир. The 25 tracked joints of a human hand are «суставы» |
| revolute, continuous, prismatic, fixed | вращательное, непрерывное, поступательное, неподвижное | Turning and sliding joints use the same words |
| actuator | привод | rotary: поворотный; linear: линейный; housing: корпус привода; output: выход; rod of a linear actuator: шток |
| motor | двигатель | |
| sensor | датчик | sensor body: корпус датчика, a box: параллелепипед |
| shell | оболочка | объект оболочки, сетки оболочки. A convex hull is always «выпуклая оболочка» |
| pushrod, crank, linkage | тяга, кривошип, рычажный механизм | crank pin: палец кривошипа; screw-driven rod: тяга с винтовым приводом |
| cable, pulley | трос, шкив | spool: барабан; pull-pull cable: двусторонний трос; cable drive: тросовая передача; tendon: сухожилие. «Кабель» only for an electrical cable |
| network | сеть | on-body: бортовая |
| network link | сетевой канал | tsLAN link: канал tsLAN |
| endpoint module, zone switch, compute | оконечный модуль, зональный коммутатор, вычислитель | endpoint: оконечный узел; onboard computer: бортовой компьютер; zonal layout: зональная схема |
| wire, bus | провод, шина | bus wire: провод шины; local bus: локальная шина; physical layer: физический уровень |
| stream | поток | |
| frame | кадр, система координат | Network frame and simulation step: кадр. Coordinate frame: система координат. The robot's structure seen in X-ray: каркас |
| fault, fault injection | неисправность, внесение неисправностей | "faults": переходит в неисправность |
| safety group | группа безопасности | locomotion group: группа передвижения |
| teleoperation, teleop | телеуправление | headset: VR-шлем, then шлем; pair: сопряжение |
| policy | политика | Policy control (prose): управление с помощью политики; action chunk: блок действий |
| vision-language-action model | модель vision-language-action | English term kept, «модель» declines |
| recording | запись | |
| pose, zero pose | поза, нулевая поза | home pose: исходная поза |
| gait | походка | |
| physics | физика | "under physics": с физической симуляцией |
| library, object | библиотека, объект | object library: библиотека объектов |
| part, parts catalog | компонент, каталог компонентов | Datasheet ratings: паспортные характеристики. A moving part of an object (drawer, door): подвижная часть. A collision piece: фрагмент. "Part" as any visible bit of the robot: деталь, элемент |
| layer, prim, property, schema, API schema, namespace, metadata | слой, прим, свойство, схема, API-схема, пространство имён, метаданные | sublayer: подслой; attribute: атрибут; relationship: отношение; single-apply: однократно применяемая; fallback: значение по умолчанию («По умолчанию» in table headers); class prim: прим класса; reference: ссылка |
| exchange folder | папка обмена | pull, push kept as command names («команда push»); headings: выгрузка, загрузка; fingerprint: отпечаток |
| shipped (robot, object) | поставляемый с dreem | "as shipped": в поставляемом виде; shipped data: поставляемые данные |

Other recurring words: mesh: сетка; release: выпуск; limits: пределы;
effort: усилие; velocity: скорость; torque: момент; ratings: характеристики,
предельные значения; limiter: ограничитель; soft stop: мягкий останов; safe
torque off: безопасное отключение момента; roll, pitch, yaw: крен, тангаж,
рыскание; step response: отклик на ступенчатое воздействие.

## Labels and views

- dreem's labels stay in English inside a Russian sentence: «режим X-ray»,
  «панель Robot», «кнопка dreem view», «нажмите Import». "Settings, Storage"
  becomes «на вкладке Storage в Settings».
- The five draw modes are «режимы отображения» (X-ray, Solid, Stick,
  Skeleton, Network kept); camera directions are «виды» (Iso, Front, Side,
  Top kept).
- The headset menu items stay in English, as the headset's own button
  labels.
- Prim types (Xform, Mesh, Cube, Material, Scope) stay in Latin and are not
  declined: «дочерние Xform», «в Scope <code>Actuators</code>».

## Punctuation and style

- Quotation marks «…», nested „…“. On-screen English messages and picture
  labels quoted in alt text stay in English inside «…».
- No en or em dashes: the check rejects them. Copular sentences use
  «является», «представляет собой» or a colon; ranges use «от … до».
  Hyphens only in compounds: VR-шлем, 3D-курсор, API-схема, MCP-сервер.
- Units stay in Latin script (m, cm, N m, rad/s, Hz, kHz, MB, kg/m³). Decimal
  comma in prose numbers (−0,22); version numbers keep their dots (glibc 2.39,
  Blender 5.2). Multiplication sign in sizes: 256 × 256.
- ё is written throughout. Headings in sentence case.
- System names follow the localized OS: меню «Пуск», папка «Программы».
