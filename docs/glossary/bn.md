# Bengali (bn) term choices

How `site/i18n/bn.json` renders the terms in `docs/GLOSSARY.md`.

The reader is addressed as আপনি, as Bengali software manuals do, with
imperatives in that form (খুলুন, চাপুন, ক্লিক করুন, টেনে আনুন). Spelling
follows the Bangla Academy standard (রং, -গুলো, সঙ্গে, ওপর, পানি). Most terms
of art are written in Bengali script the way practitioners say them
(অ্যাকচুয়েটর, জয়েন্ট, লিংক). OpenUSD's concepts stay in Latin script. A Latin
word takes its case ending after a hyphen (dreem-এর, Settings-এ, Policy-তে,
GPU-র), as triib's Bengali does.

| English | Rendering | Note |
|---|---|---|
| robot | রোবট | |
| robot file, robot folder | রোবট ফাইল, রোবট ফোল্ডার | |
| robots folder | রোবটসমূহের ফোল্ডার | Kept apart from রোবট ফোল্ডার. |
| link | লিংক | The kinematics term. A network link is always নেটওয়ার্ক লিংক or tsLAN লিংক. |
| joint | জয়েন্ট | Also for hand-tracking joints. Parent and child links: প্যারেন্ট লিংক, চাইল্ড লিংক. |
| revolute, continuous, prismatic, fixed | রিভোলিউট, কন্টিনিউয়াস, প্রিজম্যাটিক, ফিক্সড | In running text, যে জয়েন্ট ঘোরে or সরে. Values in `<code>` stay English. |
| actuator; rotary, linear | অ্যাকচুয়েটর; রোটারি, লিনিয়ার | |
| housing | হাউজিং | Kept apart from খোলস. |
| motor, sensor, stream | মোটর, সেন্সর, স্ট্রিম | |
| shell | খোলস | খোলস অবজেক্ট for a shell object. The Blender toggle Shell stays. |
| pushrod, rod, crank, crank pin, screw, ball joint, linkage | পুশরড, রড, ক্র্যাংক, ক্র্যাংক পিন, স্ক্রু, বল জয়েন্ট, লিংকেজ | স্ক্রু-চালিত রড. |
| cable, pulley, spool | ক্যাবল, পুলি, স্পুল | Never কেবল, which also means "only". পুল-পুল ক্যাবল. An electrical cable is বৈদ্যুতিক ক্যাবল. |
| network | নেটওয়ার্ক | রোবটের দেহের tsLAN নেটওয়ার্ক for on-body. |
| endpoint module; zone switch | এন্ডপয়েন্ট মডিউল; জোন সুইচ | |
| compute | মূল কম্পিউটার | অনবোর্ড কম্পিউটার for an onboard computer. |
| wire, wiring, bus | ওয়্যার, ওয়্যারিং, বাস | Not তার, which is also the pronoun "its". বাস ওয়্যার, লোকাল বাস. |
| frame | ফ্রেম | Both senses; স্থানাঙ্ক ফ্রেম where the sentence needs it. The robot's physical frame is কাঠামো. |
| fault, fault injection | ফল্ট, ফল্ট ইনজেকশন | ফল্ট ঘটানো; ফল্ট অবস্থায় থাকে. |
| safety group | নিরাপত্তা গ্রুপ | নিরাপত্তা স্ট্যাক. Soft stop is সফট স্টপ; safe torque off stays English. |
| teleoperation, teleop | টেলিঅপারেশন | Teleop only as the tab's label. |
| policy | পলিসি | পলিসি দিয়ে নিয়ন্ত্রণ for policy control; অ্যাকশন চাংক for an action chunk. |
| vision-language-action model | ভিশন-ল্যাঙ্গুয়েজ-অ্যাকশন মডেল | |
| recording | রেকর্ডিং | |
| motion | মোশন | মোশন মেনু, মোশন প্যাটার্ন. Speed is গতি. |
| pose, zero pose, home pose | পোজ, শূন্য পোজ, হোম পোজ | |
| gait | চলনভঙ্গি | |
| physics | ফিজিক্স | ফিজিক্স সিমুলেশনে for "under physics". |
| library, object | লাইব্রেরি, বস্তু | বস্তুর লাইব্রেরি. Blender and OBJ objects are অবজেক্ট. |
| part, parts catalog | যন্ত্রাংশ, যন্ত্রাংশের ক্যাটালগ | মডেল নম্বর for a model number. An object's moving part is অংশ. |
| piece; block, disc, ring, hull | টুকরো; ব্লক, চাকতি, বলয়, উত্তল আবরণ | উত্তল টুকরো for convex pieces. |
| layer, prim, property, schema, API schema, namespace, metadata | layer, prim, property, schema, API schema, namespace, metadata | Latin script, as OpenUSD's documentation writes them. Likewise attribute, relationship, sublayer, default prim, child prim, scope, reference, over, kind, purpose, uniform, token, identifier. |
| exchange folder | বিনিময় ফোল্ডার | |
| pull, push | pull, push | Latin, as the commands are named: pull করা, push করা. |
| fingerprint, digest | ফিঙ্গারপ্রিন্ট, ডাইজেস্ট | |
| key | key; কী | A JSON key is key in Latin, since কী also means "what". An API or certificate key is কী. |
| shipped (robot, object, data) | dreem-এর সঙ্গে আসা | মূল রোবট for the robot as shipped. |
| rating, rated; torque; peak | রেটিং; টর্ক; সর্বোচ্চ | |
| roll, pitch, yaw | রোল, পিচ, ইয় | |
| view | ভিউ | X-ray ভিউ, Network ভিউ; the Blender view stays dreem view. |
| table scene | টেবিলের দৃশ্য | The label Table Scene stays. A Blender scene is সিন. |
| humanoid, quadruped, arm | হিউম্যানয়েড, চারপেয়ে রোবট, রোবট বাহু | |
| headset; tour; release | হেডসেট; ট্যুর; রিলিজ | রিলিজ নোট for release notes. |

## dreem's labels

Labels stay in English, with the sentence around them in Bengali: Settings,
Storage; Import চাপুন; Table Scene চালু করুন; Objects ট্যাব; Robot প্যানেল;
dreem view বোতাম. The views keep the app's labels (X-ray, Solid, Stick,
Skeleton, Network, Iso, Front, Side, Top) even where the English writes them in
lower case. Blender's own words stay English too: 3D viewport, sidebar, 3D
cursor, collection, empty, preferences. The headset menu items stay in
English, as the headset's own button labels.
On-screen messages and labels quoted in alt texts stay in English.

## Punctuation and style

- Sentences end with the danda (।). No space before a colon or semicolon.
- Quotation marks “ ”.
- ASCII digits, as in triib's Bengali, with the classifier টি after a count and
  the noun singular after it (31টি অ্যাকচুয়েটর). Decimal point as in English.
- Lists join the last item with ও, or এবং between longer clauses, with no
  comma before it.
- No dashes; the check refuses en and em dashes.
- dreem stays lower case at the start of a sentence.
