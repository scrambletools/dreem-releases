# Hebrew (he) terms

How `site/i18n/he.json` renders dreem.run. The page is right to left.

**Address:** second person plural, as Hebrew software manuals do:
imperatives such as לחצו, בחרו, פתחו, and שלכם for "your". "You can" is
usually the impersonal אפשר. dreem is masculine (dreem מציג, הוא).

| English | Hebrew | Note |
|---|---|---|
| robot | רובוט | |
| robot file, robot folder | קובץ רובוט, תיקיית רובוט | Plural קובצי רובוט |
| robots folder | תיקיית הרובוטים | Always with the article, unlike תיקיית רובוט |
| link | חוליה, חוליות | Root link חוליית השורש; parent, child link חוליית ההורה, חוליית הצאצא |
| joint | מפרק | Ball joint מפרק כדורי |
| revolute, prismatic | סיבובי, פריזמטי | Continuous רציף, fixed קבוע; turning, sliding joint מפרק מסתובב, מחליק |
| actuator | מפעיל | Rotary, linear מפעיל סיבובי, קווי; housing בית; output המוצא |
| motor | מנוע | Physics engine is מנוע פיזיקה |
| sensor | חיישן | |
| shell | מעטפת | Shell object אובייקט מעטפת. Never for "envelope" or "hull" |
| pushrod, crank, linkage | מוט דחיפה, ארכובה, מנגנון מוטות | Rod מוט, crank pin פין ארכובה, screw בורג |
| cable, pulley | כבל, גלגלת | Spool תוף; pull-pull cable כבל משיכה כפול |
| network | רשת | |
| network link | קישור רשת | Never חוליה |
| network node | צומת רשת | |
| endpoint module, zone switch, compute | מודול קצה, מתג אזור, המחשב המרכזי | Endpoint נקודת קצה; onboard computer מחשב מובנה |
| wire, bus | חוט, אפיק | Local bus אפיק מקומי; wiring חיווט |
| stream | זרם | |
| frame | מסגרת / מערכת צירים | Network frame / coordinate frame. The robot's structure (X-ray) is שלדה; a simulation step is פריים |
| fault, fault injection | תקלה, הזרקת תקלות | To fault a group: להכניס תקלה ל... |
| safety group | קבוצת בטיחות | Locomotion group קבוצת ניידות |
| teleoperation, teleop | הפעלה מרחוק | Both forms |
| policy | מדיניות | Plural is also מדיניות; policy control שליטה באמצעות מדיניות |
| vision-language-action model | מודל ראייה-שפה-פעולה | |
| recording | הקלטה | Play back הפעלה חוזרת |
| pose, zero pose | תנוחה, תנוחת אפס | Home pose תנוחת המוצא |
| gait | דפוס הליכה | |
| physics | פיזיקה | "Under physics" בסימולציה פיזיקלית |
| library, object | ספרייה, חפץ | חפץ only for library objects; 3D, OBJ and Blender objects are אובייקט |
| part, parts catalog | רכיב, קטלוג רכיבים | A moving part of an object (drawer, door) is חלק; model number מספר דגם |
| piece | פיסה | Convex piece פיסה קמורה; convex hull קמור |
| layer, prim, property, schema | שכבה, prim, מאפיין, סכמה | Attribute תכונה; relationship קשר; sublayer תת-שכבה |
| API schema, namespace, metadata | סכמת API, מרחב שמות, מטא-נתונים | single-apply, scope, kind, purpose, token, uniform, class stay in Latin |
| exchange folder | תיקיית חילופין | Pull, push משיכה, דחיפה |
| shipped | שמגיע עם dreem | As shipped כפי שהגיע |

Other recurring words: view תצוגה, side panel החלונית הצדדית, toolbar
סרגל הכלים, headset משקפי VR (plural agreement), mesh רשת מצולעים (רשת
alone is the network), rating ערך נקוב, torque מומנט, damping ריסון,
stiffness קשיחות, effort מאמץ, offset היסט, multiplier מכפיל, gripper
תפסנית, humanoid רובוט דמוי אדם, quadruped רובוט ארבע-רגלי, STEP assembly
מכלול STEP, file formats פורמטי קבצים, format number מספר פורמט,
GPU מעבד גרפי, certificate תעודה, element אלמנט. Roll, pitch and yaw stay
in Latin (ה-pitch).

## Labels

dreem's labels stay in English as the app writes them: views X-ray, Solid,
Stick, Skeleton, Network, Iso, Front, Side, Top ("תצוגת Network",
"ה-dreem view"); Settings tabs written "Settings, Storage"; buttons and
panels such as Import, Place, Open robot, Other file…, Selected, Show.
The headset menu items stay in English, as the headset's own button labels.
The English message quoted on the
formats page stays in English.

## Punctuation and style

- A Hebrew prefix joins a Latin word, a number or a tag with a hyphen:
  ב-Linux, ה-Scramble Reference Robot, ו-31, ב-<code>…</code>. Before a
  link the letter stays outside it: ב<a1>…</a1>.
- Quotation marks are straight double quotes. No dashes; the hyphen only
  joins words (תלת-ממדי, ראייה-שפה-פעולה).
- An LRM (U+200E) precedes a minus sign that starts a value (‎−X, ‎−0.22),
  so it shows on the correct side in right-to-left text. No other
  direction marks are used.
- "and later" is ואילך. Units and numbers stay as in the English (22 cm).
- Headings are short noun phrases (פתיחת רובוט, הוספת רכיבים).
