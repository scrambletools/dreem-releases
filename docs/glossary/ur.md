# Urdu (ur) term choices

How `site/i18n/ur.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** آپ, with polite imperatives in -یں (کھولیں، کلک کریں،
دبائیں، منتخب کریں), as triib's Urdu does. Terms of art are English words
in Urdu script, as Urdu-speaking engineers say them. dreem stays in lower
case Latin script and is masculine (dreem دکھاتا ہے).

| English | Rendering | Note |
|---|---|---|
| robot | روبوٹ، روبوٹس | |
| robot file, robot folder | روبوٹ فائل، روبوٹ فولڈر | |
| robots folder | روبوٹس فولڈر | Kept apart from روبوٹ فولڈر. |
| link | لنک، لنکس | The kinematics term. A network link is always نیٹ ورک لنک. |
| joint | جوائنٹ، جوائنٹس | Ball joint بال جوائنٹ. |
| revolute, continuous, prismatic, fixed | ریوولیوٹ، کنٹینیوس، پرزمیٹک، فکسڈ | "A turning joint" گھومنے والا جوائنٹ, "a sliding one" سرکنے والا. Values in `<code>` stay English. |
| actuator; rotary, linear | ایکچویٹر؛ روٹری، لینیئر | |
| housing | ہاؤسنگ (fem.) | Kept apart from خول. |
| motor | موٹر (fem.) | |
| sensor | سینسر | IMU stays Latin and invariable. |
| shell | خول | Shell object خول آبجیکٹ. |
| pushrod, rod, crank, crank pin, screw | پُش راڈ، راڈ، کرینک، کرینک پن، اسکرو | |
| linkage | لنکیج، لنکیجز | |
| cable, pulley, spool | کیبل، پُلی، اسپول | کیبل only for the mechanical tendon; pull-pull cable پُل پُل کیبل. |
| network | نیٹ ورک | On-body: روبوٹ کے جسم میں موجود. |
| endpoint module, zone switch | اینڈ پوائنٹ ماڈیول، زون سوئچ | |
| compute (node) | مرکزی کمپیوٹر | Onboard computer روبوٹ پر نصب کمپیوٹر. |
| wire, bus | تار (fem.)، بس (fem.) | Bus wire بس کی تار. An electrical "cable" is also تار. |
| stream | اسٹریم (fem.)، اسٹریمز | As in triib. |
| frame | فریم | Coordinate frame کوآرڈینیٹ فریم; the robot's physical frame and skeleton ڈھانچہ. |
| fault, fault injection | فالٹ، فالٹ انجیکشن | "Fault a group" فالٹ پیدا کرنا; a joint "faults" فالٹ میں چلا جاتا ہے. |
| safety group | سیفٹی گروپ | Soft stop سافٹ اسٹاپ, safe torque off سیف ٹارک آف. |
| teleoperation | ٹیلی آپریشن | Teleop only as the tab's label. |
| policy | پالیسی (fem.) | Action chunk ایکشنز کا چنک. |
| vision-language-action model | ویژن-لینگویج-ایکشن ماڈل | |
| recording | ریکارڈنگ (fem.)، ریکارڈنگز | |
| pose, zero pose, home pose | پوز، زیرو پوز، ہوم پوز | |
| gait | چال | |
| physics | فزکس | "Under physics" فزکس کے ساتھ, or فزکس کے تابع. |
| library, object | لائبریری، آبجیکٹ | An object's moving part is حصہ. |
| part, parts catalog | پرزہ، پرزوں کا کیٹلاگ | Model number ماڈل نمبر. |
| piece (of a shape) | ٹکڑا | Block, disc, ring, hull: بلاک، ڈسک، حلقہ، غلاف. |
| view | ویو (masc.) | The view's label stays before it: X-ray ویو، Network ویو. |
| layer, sublayer, metadata | لیئر (fem.)، سب لیئر، میٹا ڈیٹا | |
| prim | prim | Latin script, invariable: ڈیفالٹ prim، class prim. |
| schema, API schema, single-apply | اسکیما، API اسکیما، سنگل اپلائی | Plural اسکیماز. |
| property, attribute, relationship | پراپرٹی، ایٹریبیوٹ، ریلیشن شپ | |
| namespace, identifier | نیم اسپیس، آئیڈینٹیفائر | `scope`, `kind`, `purpose`, `uniform`, `token`, `empty` stay as USD and Blender write them. |
| fallback | فال بیک | Table header فال بیک. |
| exchange folder | ایکسچینج فولڈر | |
| pull, push | pull، push | Latin, as the commands are: pull کرنا، push کرنا. |
| fingerprint, digest | فنگر پرنٹ، ڈائجسٹ | |
| shipped | dreem کے ساتھ آنے والا | |
| rating | ریٹنگ، ریٹنگز | Torque ٹارک, peak پیک, effort ایفرٹ, velocity رفتار. |
| roll, pitch, yaw | رول، پچ، یاؤ | |
| headset | ہیڈسیٹ | VR stays VR. |
| settings (the word) | ترتیبات | The Settings label stays English. |
| licence, privacy | لائسنس، رازداری | As on triib.run. |

## dreem's labels

Labels stay in English, as the glossary asks. A tab path such as
"Settings, Storage" becomes Settings کے Storage ٹیب, so the reader sees each
label whole. The headset menu items stay
in English, as the headset's own button labels. On-screen
messages and labels quoted in alt texts stay in English inside straight
quotes or as they appear.

## Punctuation and style

- Full stop ۔, comma ،, semicolon ؛. Colons stay ":". Straight quotes "…".
- Western digits, decimal point "." (−0.22), units in Latin (22 cm, 500 Hz).
- Latin names inside Urdu lists take the Urdu comma: Linux، Windows اور macOS.
- Table cells that hold only type names or `<code>` tokens stay exactly as
  in English, Latin commas included.
- No dashes; the check refuses en and em dashes. Hyphens in compound terms
  (ویژن-لینگویج-ایکشن، ٹارک-اسپیڈ) are fine.
- English loans take -ز or -س in the plural (ایکچویٹرز، جوائنٹس), as in triib.
