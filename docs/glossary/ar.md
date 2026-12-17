# Arabic (ar) terms

How `site/i18n/ar.json` renders dreem.run in Modern Standard Arabic. The page
is right to left.

**Address:** second person singular, masculine as the generic form, as
Arabic software manuals do: imperatives such as افتح، انقر، اضغط، اختر،
فعّل، and يمكنك for "you can". dreem is masculine and takes no article
(يعرض dreem، يحفظ dreem). The extension is إضافة (feminine).

| English | Arabic | Note |
|---|---|---|
| robot | روبوت، روبوتات | Humanoid الروبوت البشري؛ quadruped الروبوت رباعي الأرجل |
| robot file, robot folder | ملف الروبوت، مجلد الروبوت | Plural ملفات الروبوتات |
| robots folder | مجلد الروبوتات | Always plural, unlike مجلد الروبوت |
| link | وصلة، وصلات | Root link الوصلة الجذرية؛ parent, child link الوصلة الأم، الوصلة الابن |
| joint | مفصل، مفاصل | Ball joint مفصل كروي. A door hinge is مِفصلة |
| revolute, prismatic | دوّار، منشوري | Continuous مستمر، fixed ثابت؛ turning, sliding joint المفصل الذي يدور، المنزلق |
| actuator | مشغّل، مشغّلات | Rotary, linear دوّار، خطي؛ housing مبيت؛ output خرج |
| motor | محرك، محركات | Physics engine المحرك الفيزيائي. A GPU driver is برنامج تشغيل, never مشغّل |
| sensor | مستشعر، مستشعرات | |
| shell | الغلاف | Shell object كائن غلاف. Convex hull الغلاف المحدب, always with محدب |
| pushrod, crank, linkage | قضيب دفع، مرفق، آلية ربط | Rod قضيب؛ crank pin مسمار المرفق؛ screw لولب |
| cable, pulley | كابل، بكرة | Spool بكرة اللف؛ pull-pull cable كابل سحب مزدوج؛ cable drive قيادة بالكابل |
| network | شبكة | |
| network link | ارتباط شبكي، ارتباط tsLAN | Never وصلة |
| network node | عقدة شبكة، عُقد الشبكة | |
| endpoint module, zone switch, compute | وحدة طرفية، محوّل منطقة، وحدة الحوسبة | Endpoint نقطة طرفية؛ onboard computer حاسوب مدمج؛ zonal layout تخطيط مناطقي |
| wire, bus | سلك، ناقل | Local bus ناقل محلي؛ wiring الأسلاك؛ physical layer الطبقة المادية |
| stream | تدفق، تدفقات | |
| frame | إطار | Network frame and coordinate frame alike (إطار الوصلة). The robot's structure is الهيكل; skeleton is الهيكل العظمي |
| fault, fault injection | عطل، حقن الأعطال | To fault: إحداث عطل في؛ re-arm إعادة التفعيل |
| safety group | مجموعة أمان | Locomotion group مجموعة تنقّل؛ safety stack مكدّس الأمان |
| teleoperation, teleop | التشغيل عن بُعد | Headset نظارة VR، النظارة |
| policy | سياسة، سياسات | Policy control التحكم بالسياسة |
| vision-language-action model | نموذج رؤية ولغة وفعل | Actions أفعال؛ action chunk دفعة من الأفعال |
| recording | تسجيل، تسجيلات | |
| pose, zero pose | وضعية، الوضعية الصفرية | Home pose وضعية البداية |
| gait | مِشية | |
| physics | الفيزياء | "Under physics" في محاكاة فيزيائية، خاضع للفيزياء |
| library, object | مكتبة، غرض، أغراض | غرض only for library objects. OBJ, Blender and shell objects are كائن. Never use غرض for "purpose" |
| part, parts catalog | جزء، كتالوج الأجزاء | Piece (of an object's shape) قطعة؛ model number رقم الطراز |
| rating | القيم المقنّنة | "Rated by" تُحدَّد القيم المقنّنة |
| layer, prim, property, schema | طبقة، prim، خاصية، مخطط | prim stays Latin, with الـ when definite (الـ prim الجذري) |
| API schema, namespace, metadata | مخطط API، نطاق الأسماء، البيانات الوصفية | Single-apply أحادي التطبيق؛ attribute سمة؛ relationship علاقة؛ scope نطاق؛ fallback القيمة الاحتياطية |
| exchange folder | مجلد التبادل | pull, push السحب، الدفع (عملية السحب، عملية الدفع) |
| shipped (robot, object) | التي تأتي مع dreem، المضمَّن | "As shipped" بحالته الأصلية |
| mesh | شبكة مضلعات، الشبكة المضلعة | Kept apart from شبكة alone, the network. The USD type stays Mesh |
| roll, pitch, yaw | الدوران، الانحدار، الانعراج | With the English in parentheses once |

## Kept in English

dreem's labels as listed in `docs/GLOSSARY.md`, plus Robots (the Settings
tab), Teleoperation and Policy control (toggles), Table Scene, Liquid in
the Pitcher, Live TSN Telemetry, Clear & Re-Arm, Selectable, Shell,
Record, Save and the Storage marks Shipped, Shipped with your changes,
Yours. The views keep the app's case: X-ray, Solid, Stick,
Skeleton, Network, Iso, Front, Side, Top, also where the English writes
them in lower case. "The network view" is عرض Network. Labels shown in
pictures (left_knee_joint: …) and dreem's own messages stay in English
inside « ». "Settings, Storage" becomes Storage في Settings.

## Punctuation and style

- Arabic comma، semicolon؛ and question mark؟. Quotation marks « ».
- Western digits with "." for decimals, as in the English. Counted nouns
  follow Arabic agreement (31 مشغّلًا، 29 مشغّلًا).
- و attaches to the next word with no space, Latin included (وWindows،
  و`<code>`). بـ and لـ take a space before Latin or code (لـ Blender).
- A left-to-right mark (U+200E) goes before +X, −X and −0.22 so the sign
  stays on the left in right-to-left text.
- Units stay as in the English (500 Hz، 22 cm، 50 MB، N m).
- Names keep no article: Scramble Reference Robot، Unitree G1 بيدي Inspire.
- No dashes; the check rejects them.
