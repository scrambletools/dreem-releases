# Indonesian (id) term choices

How `site/i18n/id.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** "Anda", always capitalised, as Indonesian software manuals
and triib's Indonesian do, with bare imperatives ("Klik", "Seret", "Tekan").
dreem stays lower case even at the start of a sentence, and repeats where the
English says "it".

| English | Rendering | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | file robot, folder robot | |
| robots folder | folder koleksi robot | Kept apart from "folder robot". |
| link | link | The kinematics word Indonesian robotics uses; "link akar" for root link, "link induk"/"link anak" for parent/child. Never "tautan". |
| joint | sendi | Also "sendi putar"/"sendi geser" for turning/sliding joints. A ball joint stays "ball joint". |
| revolute, continuous, prismatic, fixed | revolut, kontinu, prismatik, tetap | Values inside `<code>` stay English. |
| actuator; rotary, linear | aktuator; putar, linear | |
| housing | rumah (aktuator) | As in "rumah bantalan"; kept apart from the shell. |
| motor, sensor | motor, sensor | |
| shell | cangkang | "objek cangkang" for a shell object. |
| pushrod, rod; crank; crank pin; screw | batang dorong, batang; engkol; pena engkol; sekrup | |
| linkage | mekanisme penghubung | |
| cable, pulley, spool | kabel tarik, puli, gelendong | "kabel tarik dua arah" for pull-pull, "penggerak kabel tarik" for a cable drive. Plain "kabel" is the electrical wire. |
| network, network node | jaringan, node jaringan | |
| network link, tsLAN link | koneksi jaringan, koneksi tsLAN | Kept apart from a robot's link. |
| endpoint module; endpoint | modul endpoint; endpoint | |
| zone switch | switch zona | A UI toggle switch is "sakelar". |
| compute (node) | komputer utama | "komputer onboard" for an onboard computer. |
| wire, bus; physical layer | kabel, bus; lapisan fisik | "kabel bus" for a bus wire. A wireframe cylinder is "silinder wireframe". |
| stream | stream | As in triib. |
| frame | frame (network, simulation step); kerangka acuan (coordinates) | The robot's physical frame is "rangka". |
| fault, fault injection | gangguan, injeksi gangguan | The electrical engineering word. "masuk kondisi gangguan" for a joint that faults. |
| safety group; safety stack | grup keselamatan; stack keselamatan | "keselamatan" (safety), never "keamanan" (security). |
| soft stop, safe torque off | penghentian lunak, safe torque off | re-arm: "menyiagakan kembali". |
| teleoperation, teleop | teleoperasi | "Teleop" only as the tab's label. |
| policy; vision-language-action model | policy; model vision-language-action | "kendali policy", "server policy". |
| recording | rekaman | |
| pose, zero pose, home pose | pose, pose nol, pose awal | "menahan pose awal" for holding home. |
| gait | gait | |
| physics | fisika | "dengan simulasi fisika" for under physics. |
| library, object; scene | pustaka, objek; scene | "pustaka objek"; a USD schema library is also "pustaka". "scene meja" for the table scene. |
| part, parts catalog | komponen, katalog komponen | "nomor model" for model number. An object's moving part is "bagian" ("bagian yang bergerak"). |
| piece | potongan | "potongan cembung", "potongan padat". A hull is "selubung", a convex hull "selubung cembung". |
| layer, prim, property, schema, API schema, namespace, metadata | layer, prim, properti, skema, skema API, namespace, metadata | "skema API single-apply"; scope, kind, purpose, uniform, over, class prim kept as USD writes them. |
| attribute, relationship, default prim, sublayer | atribut, relasi, default prim, sublayer | |
| fallback | nilai default | Table header "Nilai default". |
| exchange folder | folder pertukaran | |
| pull, push | pull, push (nouns); menarik, mengirim kembali (verbs) | Heading "Pull dan push". |
| fingerprint, digest | sidik jari, hash | |
| shipped (robot, object, data) | bawaan dreem, robot bawaan | "robot aslinya" for the robot as shipped. |
| rating, rated | rating | "dalam batas rating sendi". |
| tour; release, release notes | panduan; rilis, catatan rilis | "Panduan" as in triib's nav. |
| tool | alat (software); tool (a model's tool calls) | Blender's active tool is "alat aktif". |

## dreem's labels

Labels stay in English: "Settings, Storage", "tekan Import", "tab Objects",
"panel Robot", "tombol dreem view". Views keep their labels after "tampilan"
("tampilan X-ray", "tampilan Network"); Blender's is plain "dreem view". Iso,
Front, Side and Top stay English even where the English writes them in lower
case. The headset menu items stay in English, as the headset's own button
labels. Settings tabs written in lower case are translated as ordinary words. Quoted on-screen messages
stay English.

## Punctuation and style

- Quotation marks “ ”.
- Serial comma before "dan"/"atau" in lists of three or more ("Linux, Windows,
  dan macOS"), as PUEBI and triib's Indonesian do.
- Indonesian suffixes on English words take a hyphen: "file-nya", "link-nya",
  "slug-nya", and after code: `<code>dreem:name</code>-nya`.
- Decimal comma in prose (−0,22); version numbers and table values stay as
  written.
- Sentence case for headings. No en or em dashes; the check refuses them.
- Other words: torque "torsi", peak "puncak", density "massa jenis", friction
  "gesekan", rigid body "benda tegar"; roll, pitch, yaw, headset, controller,
  trigger, grip and stick stay English.
