# Malay (ms) term choices

How `site/i18n/ms.json` renders the terms in `docs/GLOSSARY.md`, in
Malaysian usage (fail, tetapan, pelayar, penderia) where it differs from
Indonesian.

The reader is "anda", lower case mid-sentence, as in Malaysian software
manuals. Instructions use the bare imperative ("Buka", "Klik", "Tekan",
"Seret"). dreem stays lower case, even at the start of a sentence.

| English | Rendering | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | fail robot, folder robot | |
| robots folder | folder robots | Uses the folder's own name, so it stays apart from "folder robot". |
| link | pautan | The kinematics term only. |
| joint | sendi | Also the hand-tracking joints. |
| revolute, continuous, prismatic, fixed | revolut, berterusan, prismatik, tetap | "sendi berputar" and "sendi gelongsor" for turning and sliding joints. Values in `<code>` stay English. |
| actuator; rotary, linear | aktuator; putar, linear | "penggerak" would also read as any drive. |
| housing | perumah | Kept apart from "cangkerang". |
| motor | motor | |
| sensor | penderia | |
| shell | cangkerang | "objek cangkerang" for a shell object. |
| pushrod, rod, crank, crank pin, screw, ball joint | rod tolak, rod, engkol, pin engkol, skru, sendi bebola | |
| linkage | mekanisme penghubung | "rangkaian" is the network. |
| cable, pulley, spool | kabel, takal, gelendong | "kabel tarik-tarik" for pull-pull, "pacuan kabel" for a cable drive. |
| network | rangkaian | "rangkaian tsLAN pada badan robot" for on-body. |
| network link | pautan rangkaian, pautan tsLAN | Always with its qualifier, so it never reads as a robot's link. |
| endpoint module, endpoint | modul titik akhir, titik akhir | |
| zone switch, switch | suis zon, suis | A toggle in the UI is "suis togol". |
| compute | komputer utama | An onboard computer is "komputer terbina dalam". |
| wire, bus | wayar, bas | "wayar bas", "bas setempat". The DreemWireAPI row's "A cable" is "Wayar". |
| stream | strim | As in triib. |
| frame | bingkai (network, simulation step); kerangka (coordinates) | The frame seen in X-ray is "struktur"; the skeleton is "rangka". |
| fault, fault injection | kerosakan, suntikan kerosakan | "mencetuskan kerosakan", "mengalami kerosakan". |
| safety group | kumpulan keselamatan | |
| soft stop, safe torque off, re-arm | henti lembut, pemutusan tork selamat, aktifkan semula | |
| teleoperation, teleop | teleoperasi | "Teleop" only as the tab's label. |
| policy | polisi | The reinforcement learning term: "kawalan polisi", "pelayan polisi". |
| vision-language-action model | model penglihatan-bahasa-tindakan | |
| recording | rakaman | |
| pose, zero pose, home pose | pose, pose sifar, pose asal | "kekal di pose asal" for holding home. |
| gait | gaya berjalan | |
| physics | fizik | "dengan fizik" for under physics. |
| library, object | pustaka, objek | |
| part, parts catalog | komponen, katalog komponen | "nombor model" for model number. An object's moving part is "bahagian". |
| piece | kepingan | "kepingan cembung", "kepingan pepejal". |
| rigid body | jasad tegar | Physics bodies are "jasad"; a sensor's or robot's body is "badan". |
| layer, prim, property, schema, API schema, namespace, metadata | lapisan, prim, sifat, skema, skema API, ruang nama, metadata | "skema API terap tunggal" for single-apply; "menerapkan" for apply. |
| attribute, relationship, default prim, sublayer, scope | atribut, hubungan, prim lalai, sublapisan, skop | `kind`, `purpose`, `uniform` and `over` stay as USD writes them. |
| fallback | nilai lalai | Table header "Lalai". |
| exchange folder; pull, push | folder pertukaran; pull, push | The commands stay as nouns ("Push menolak…"); the verbs are "menarik", "menolak". |
| fingerprint, digest | cap jari, cincangan | |
| shipped | yang disertakan bersama dreem; bawaan | "robot bawaan", "data bawaan"; "robot asal" for the robot as shipped. |
| rating, rated | kadaran, dikadarkan | "dalam had kadaran sendi". |
| torque, peak | tork, puncak | |
| effort, velocity (joint limits) | daya, halaju | Key names in `<code>` stay English. |
| roll, pitch, yaw | roll, pitch, yaw | Practitioners say these; "golek, anggul, rewang" are little used. |
| headset, controllers, stick | set kepala, pengawal, kayu bedik | VR stays VR. Pairing is "gandingkan". |
| extension | sambungan | As Malaysian browsers name them. |
| tour; release, release notes | jelajah; keluaran, nota keluaran | Nav "Jelajah", "Keluaran". |

## dreem's labels

Labels stay in English: "Settings, Storage", "tekan Import", "hidupkan Table
Scene", "tab Objects", "panel Robot", "panel Add". A view keeps its label
after "paparan" ("paparan X-ray", "paparan Network"); the Blender view is
just "dreem view". The headset menu items stay in English, as the
headset's own button labels.
On-screen messages quoted in alt texts and on the formats page stay English.

## Punctuation and style

- Quotation marks “ ”.
- Decimal point and thousands comma, as Malaysia writes them (−0.22).
- Sentence case for headings. No dashes; the check refuses en and em dashes.
- No "-nya" right after a `<code>` element; the sentence is turned instead
  ("<code>dreem:name</code> unsur itu").
- "lebih baharu" and "terbaharu", never "baru".
