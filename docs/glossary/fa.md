# Persian (fa) term choices

How `site/i18n/fa.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** formal plural «شما», with plural imperatives as Persian
software manuals write them («باز کنید», «کلیک کنید», «فشار دهید»). dreem
takes no article and stays in lower case at the start of a sentence.

| English | Rendering | Note |
|---|---|---|
| robot | ربات | Humanoid انسان‌نما, quadruped چهارپا, gripper گریپر. |
| robot file, robot folder | فایل ربات، پوشه ربات | File format قالب; format number شماره قالب. |
| robots folder | پوشه ربات‌ها | Kept apart from پوشه ربات. |
| link | لینک | The kinematics term. Never for a network link. |
| joint | مفصل | Root link لینک ریشه; parent, child والد، فرزند. |
| revolute, continuous, prismatic, fixed | دورانی، پیوسته، کشویی، ثابت | Plain "turning/sliding joint" is مفصلی که می‌چرخد / می‌لغزد. |
| actuator; rotary, linear | عملگر؛ دورانی، خطی | Housing محفظه, kept apart from پوسته. |
| motor | موتور | Physics engine is موتور فیزیک. |
| sensor | حسگر | Never سنسور. |
| shell | پوسته | Shell object شیء پوسته. |
| pushrod, rod, crank, crank pin | میله رانش، میله، لنگ، پین لنگ | Screw-driven rod میله پیچ‌محرک; ball joint مفصل کروی. |
| linkage | اهرم‌بندی | |
| cable, pulley, spool | کابل، قرقره، درام | Pull-pull cable کابل کششی دوطرفه; cable drive انتقال کابلی; tendon تاندون. |
| network | شبکه | On-body: روی بدن ربات. |
| network link | پیوند شبکه، پیوند tsLAN | Kept apart from لینک. Network node گره شبکه. |
| endpoint module; endpoint | ماژول نقطه پایانی؛ نقطه پایانی | |
| zone switch | سوئیچ ناحیه | Zonal layout چیدمان ناحیه‌ای. |
| compute; onboard computer | رایانه اصلی؛ رایانه داخلی | |
| wire, bus | سیم، باس | Bus wire سیم باس; local bus باس محلی. |
| stream | جریان | As in triib. |
| frame | فریم (network, simulation, recording); دستگاه مختصات (coordinates) | The robot's physical frame is سازه. |
| fault, fault injection | خطا، تزریق خطا | "Faults" as a verb: به حالت خطا می‌رود. |
| safety group | گروه ایمنی | Locomotion group گروه جابه‌جایی. |
| soft stop, safe torque off, re-arm | توقف نرم، قطع ایمن گشتاور، آماده‌سازی دوباره | |
| teleoperation, teleop | کنترل از راه دور | Teleop and Teleoperation stay English only as labels. |
| policy | سیاست | Policy control کنترل مبتنی بر سیاست; policy server سرور سیاست. |
| vision-language-action model | مدل بینایی-زبان-کنش | Action chunk دسته کنش. |
| recording | ضبط (plural ضبط‌ها) | The page's video player says ویدیو. |
| pose, zero pose, home pose | ژست، ژست صفر، ژست خانه | State is وضعیت, kept apart. |
| gait | الگوی گام‌برداری | |
| physics | فیزیک | Under physics: با فیزیک شبیه‌سازی‌شده. |
| library, object | کتابخانه، شیء (plural اشیا) | Object library کتابخانه اشیا. |
| part, parts catalog | قطعه، کاتالوگ قطعات | Model number شماره مدل. A general "part" of the robot or an object's moving part is جزء (اجزای متحرک). |
| piece | تکه | Convex piece تکه محدب; hull پوش محدب. |
| rating, rated | مقادیر نامی | Peak torque, speed: گشتاور بیشینه، سرعت بیشینه; URDF effort نیروی بیشینه. |
| layer, sublayer, prim, default prim | لایه، زیرلایه، prim، prim پیش‌فرض | prim stays Latin: primها. |
| property, attribute, relationship | ویژگی، صفت، رابطه | Fallback (table header) پیش‌فرض. |
| schema, API schema, namespace, metadata | اسکیما، اسکیمای API، فضای نام، فراداده | Single-apply تک‌اعمالی; scope, kind, purpose, over, uniform, token stay as USD writes them. |
| material | متریال (render, USD Material); جنس (what an object is made of) | |
| exchange folder; pull, push | پوشه تبادل؛ pull، push | Commands stay Latin as nouns. Fingerprint اثر انگشت, digest چکیده. |
| shipped (robot, object, data) | همراه dreem ارائه می‌شود؛ ربات‌های همراه dreem | The robot as shipped is ربات اصلی. |
| tour; release, release notes | گشت‌وگذار؛ نسخه، یادداشت‌های انتشار | "Take the tour" گشتی بزنید; release page صفحه انتشار. |
| licence | مجوز | File permissions are سطوح دسترسی فایل, to keep مجوز for licences. |
| roll, pitch, yaw | roll، pitch، yaw | Latin, since پیچ is the screw. |

## dreem's labels

Labels stay in English, with the sentence translated around them: «Import را
بزنید», «در پنل کناری Table Scene را روشن کنید», «زبانه Objects در Settings»,
«پنل Robot». A two-level path keeps the Persian comma: «Settings، Storage».
Views keep their label after نما: «نمای X-ray», «نمای Network»; the Blender
view is just «dreem view». Iso, Front, Side and Top stay English. The headset menu
items stay in English, as the headset's own button labels. On-screen messages and labels quoted
in alt texts stay English inside « ».

## Punctuation and style

- Persian comma «،», semicolon «؛», quotation marks « ». ASCII digits, as
  the English writes them; a decimal in prose takes the Persian separator
  (‎−0٫22). Version numbers keep their dots.
- Zero-width non-joiner in می‌, ‌ها and compounds (شبیه‌ساز). Persian ی and
  ک, never the Arabic forms. A noun stays singular after a number (شش ربات).
- A sign before an axis or number in prose (+X, −X, −0٫22) is preceded by a
  left-to-right mark (U+200E) so it stays on the left in right-to-left text.
- No en or em dashes; hyphens join compounds (بینایی-زبان-کنش، گشتاور-سرعت).
- Real-time بی‌درنگ, 3D سه‌بعدی, mesh مش, 3D cursor مکان‌نمای سه‌بعدی, side
  panel پنل کناری, inspector پنل بازرسی.
