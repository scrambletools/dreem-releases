# Ukrainian (uk) term choices

How `site/i18n/uk.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** ви, lower case, with plural imperatives (Відкрийте,
натисніть, виберіть, укажіть). dreem is masculine (він), like симулятор, and
is not declined. «Робот» is treated as animate: accusative «робота».

| English | Rendering | Note |
|---|---|---|
| robot | робот | Accusative «робота» |
| robot file, robot folder | файл робота, тека робота | «Тека», not «папка», everywhere |
| robots folder | тека роботів | Kept apart from «тека робота» by the plural |
| link | ланка | коренева, батьківська, дочірня ланка |
| joint | шарнір | Ball joint: кульовий шарнір. A user's hand joints (tracking) are «суглоби» |
| revolute, continuous, prismatic, fixed | обертальний, безперервний, призматичний, нерухомий | A turning joint: обертальний; a sliding one: поступальний |
| actuator | актуатор | обертальний актуатор, лінійний актуатор. Not «привод», which is kept for drive |
| motor | двигун | Output: вихід |
| housing | корпус | Also a sensor's body: корпус датчика |
| sensor | датчик | |
| shell | оболонка | об'єкт оболонки, сітки оболонки. Convex hull is «опукла оболонка», used only for object pieces |
| pushrod, rod, crank, linkage | штовхач, тяга, кривошип, важільний механізм | Crank pin: палець кривошипа; screw-driven rod: тяга з гвинтовим приводом; a linear actuator's rod: шток |
| cable, pulley, spool | трос, шків, барабан | Pull-pull cable: трос двобічної дії; cable drive: тросовий привод; tendon: сухожилля. «Кабель» only for an electrical cable |
| network | мережа | On-body: бортова мережа |
| network link | мережеве з'єднання | tsLAN link: з'єднання tsLAN. Never «ланка» |
| network node | мережевий вузол | |
| endpoint module, zone switch, compute | модуль кінцевого вузла, зональний комутатор, обчислювальний вузол | Endpoint: кінцевий вузол; onboard computer: бортовий комп'ютер |
| wire, bus | провід, шина | Bus wires: проводи шин; physical layer: фізичний рівень |
| stream | потік | |
| frame | кадр / система координат / каркас | Network or simulation frame: кадр; coordinate frame: система координат; the robot's structural frame seen in X-ray: каркас |
| fault, fault injection | збій, внесення збоїв | To fault: викликати збій; faults: переходить у стан збою; re-arm: повторна активація |
| safety group | група безпеки | Locomotion group: група пересування |
| soft stop, safe torque off | плавна зупинка, безпечне вимкнення крутного моменту | |
| teleoperation, teleop | телекерування | VR headset: VR-гарнітура, гарнітура |
| policy | політика | Policy control: керування політикою; action chunk: блок дій |
| vision-language-action model | модель vision-language-action | Kept in English, as practitioners write it |
| recording | запис | |
| pose, zero pose | поза, нульова поза | Home pose: вихідна поза |
| gait | хода | |
| physics | фізика | Under physics: з фізичною симуляцією |
| library, object | бібліотека, об'єкт | |
| part, parts catalog | компонент, каталог компонентів | Only for parts with a part number; model number: номер моделі. A robot's part in general: частина; an object's moving part: рухома частина |
| piece | фрагмент | An object's collision piece; block, disc, ring, hull: брусок, диск, кільце, опукла оболонка |
| layer, prim, property, schema, API schema, namespace, metadata | шар, prim, властивість, схема, API-схема, простір імен, метадані | prim, scope, slug, kind, purpose and uniform stay in Latin script, undeclined. Single-apply: одноразового застосування; fallback: типове значення; relationship: зв'язок |
| exchange folder | тека обміну | pull and push stay as command names: «на момент pull», «наступний push» |
| shipped (robot, object) | що постачається з dreem; з комплекту | «Робот із комплекту», «дані з комплекту», as shipped: «такий, яким його постачено» |
| view (X-ray, Network, dreem view) | режим | режим X-ray, режим Network, режим dreem view; the Views section: Режими перегляду |
| camera view (Iso, Front, Side, Top) | ракурс | ракурс Iso; the headset menu's View stays English |

## Labels

dreem's labels stay in English as the app writes them, view names included:
X-ray, Solid, Stick, Skeleton (the app capitalizes it), Network. A
label gets a Ukrainian noun around it where the grammar needs one: «у розділі
Settings, Storage», «вкладка Teleop», «панель Robot», «кнопка Place». The
headset menu items stay in English, as the headset's own button labels. On-screen readouts quoted in alt text, such as
"left_knee_joint: turns about Y", and the app's messages stay in English.

## Punctuation and style

- Quotation marks «…», nested „…". A full stop goes after the closing mark.
- No en or em dashes: the site check rejects them. Where Ukrainian would
  write «X — це Y», use «X є Y» or a colon. Hyphens stay (3D-симулятор,
  VR-гарнітура, API-схема, момент-швидкість).
- Units stay in Latin script, as the glossary asks: 500 Hz, 22 cm, N m,
  kg/m³, 50 MB. Prose decimals take a comma (−0,22); version and part
  numbers keep their dots (glibc 2.39, N7520-22.5).
- Apostrophe is the straight ' (об'єкт, зв'язок).
- Windows Start menu: меню «Пуск»; macOS Applications: тека «Програми».
- Sentence case in headings. Table headers short: Властивість, Тип, Типове
  значення, Вміст, Ключ, Запроваджено.
