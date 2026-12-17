# Swahili (sw) term choices

How `site/i18n/sw.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** second person singular, as Swahili software does:
bare imperatives (“Fungua”, “Bofya”, “Buruta”, “Washa”) and *u-* forms
(“unaweza”, “uchague”, “ukiwa”). dreem takes class 9 agreement (“dreem
inakuja”, “dreem inapoanza”) and stays lower case at the start of a
sentence; habitual *hu-* is used for what dreem always does (“dreem
huhifadhi”). *roboti* takes class 9/10 agreement (“roboti yako”, “roboti
zako”).

| English | Rendering | Note |
|---|---|---|
| robot | roboti | Invariable; humanoid “roboti ya umbo la binadamu”, quadruped “roboti ya miguu minne”, arm “mkono wa roboti”. |
| robot file, robot folder | faili ya roboti, folda ya roboti | |
| robots folder | folda ya roboti zako | Always with “zako”, so it reads apart from one robot's folder. |
| link | link (9/10) | Loanword: “link ya mzizi” (root link), “link mzazi”, “link mtoto”. *kiungo* is taken by joint. |
| joint | kiungo, viungo | Hand-tracking joints too. Limb is “mkono au mguu”, never *kiungo*. |
| revolute, continuous, prismatic, fixed | cha mzunguko, cha mzunguko endelevu, cha kuteleza, kisichosogea | Values inside `<code>` stay English. |
| actuator; rotary, linear | kiendeshaji, viendeshaji; cha mzunguko, cha mstari | Software driver and UsdPhysics drive are “kiendeshi”, kept apart. |
| housing | kasha, makasha | |
| motor | mota | |
| sensor | kihisi, vihisi | Touch array “safu ya vihisi vya mguso”. |
| shell | ganda | Shell object “kitu cha ganda”. |
| pushrod, rod, crank, crank pin, ball joint, screw | fimbo ya kusukuma, fimbo, kranki, pini ya kranki, kiungo-tufe, skrubu | Pivot “egemeo”. |
| linkage | mfumo wa viunganishi | |
| cable (tendon), pulley, spool | kamba, kapi, gurudumu la kamba | Pull-pull “kamba ya kuvuta pande mbili”; cable drive “kiendeshi cha kamba”. An electrical cable is “kebo”. |
| network | mtandao | |
| network link | muunganisho wa mtandao, muunganisho wa tsLAN | Plural “miunganisho”. |
| endpoint module, zone switch, compute | moduli ya endpoint, swichi ya kanda, kompyuta kuu | Network node “nodi ya mtandao”; onboard computer “kompyuta iliyo ndani ya roboti”. |
| wire, bus | waya (pl. nyaya), bus (9/10) | Local bus “bus ya ndani”; physical layer “tabaka la kifizikia”. Wiring is “nyaya”. |
| stream | mtiririko, mitiririko | As in triib. |
| frame | fremu | Both the network frame and the coordinate frame. The robot's physical frame is “kiunzi”. |
| fault, fault injection | hitilafu, uingizaji wa hitilafu | “kusababisha hitilafu”, “hupata hitilafu”. |
| safety group | kundi la usalama | Safety stack “mfumo wa usalama”; soft stop “usimamishaji taratibu”; safe torque off “kuzima torki kwa usalama”. |
| teleoperation, teleop | uendeshaji wa mbali | “Teleop” only as the tab's label. |
| policy | policy (9/10) | Loanword; *sera* reads as public policy. “udhibiti kwa policy”, “seva ya policy”. |
| vision-language-action model | modeli ya maono-lugha-vitendo | |
| recording | rekodi | Verb “kurekodi”. |
| pose, zero pose, home pose | mkao, mkao sifuri, mkao wa mwanzo | |
| gait | mwendo wa kutembea | Motion “mwendo”; pattern “ruwaza”. |
| physics | fizikia | Under physics “katika uigaji wa fizikia”. |
| library, object | maktaba, kitu (vitu) | |
| part, parts catalog | kijenzi, orodha ya vijenzi | Model number “nambari ya modeli”. A robot's or object's part in the plain sense, drawers and doors included, is “sehemu”. |
| piece, block, disc, ring, hull | kipande, kitalu, diski, pete, umbo mbinuko | Convex “mbinuko”. |
| layer, sublayer, prim, property, attribute, relationship | tabaka, tabaka tanzu, prim, sifa, atributi, uhusiano | Child prims “prim watoto”. |
| schema, API schema, single-apply | skima, skima ya API, ya kutumika mara moja | Standard “sanifu”: “skima sanifu”, “atributi sanifu”. |
| namespace, metadata, default prim, fallback | nafasi ya majina, metadata, prim chaguo-msingi, chaguo-msingi | “scope”, “kind”, “purpose”, “uniform”, “over” kept as USD writes them. |
| exchange folder | folda ya ubadilishanaji | |
| pull, push | kuvuta, kusukuma (verbs); pull, push (the commands, as nouns) | “push inayofuata”. Fingerprint “alama bainifu”; digest “hash”. |
| shipped | inayokuja na dreem | The robot as shipped is “roboti asili”. |
| rating | kiwango, viwango | “ndani ya viwango vya viungo”. Peak “ya kilele”; torque “torki”. |
| roll, pitch, yaw | roll, pitch, yaw | Kept, as practitioners say them. |
| headset | miwani ya VR, miwani | Class 4: “miwani inapounganishwa”. Controllers “vidhibiti”. |
| tour, release | ziara, toleo | “Anza ziara”; nav “Matoleo”; release notes “Maelezo ya toleo”. |
| units, view, specs | vizio, mwonekano, vipimo | Limiter “kizuizi”; control rate “masafa ya udhibiti”. |

## dreem's labels

Labels stay in English: “Settings, Storage”, “bonyeza Import”, “washa
Table Scene”, “kichupo cha Objects”, “paneli ya Robot”. A view keeps its
label after “mwonekano wa”: “mwonekano wa X-ray”, “mwonekano wa Network”.
The Blender view is “dreem view” on its own. Blender's “3D cursor” and
“3D Viewport” stay English. The headset menu items stay in
English, as the headset's own button labels.
On-screen messages and labels quoted in alt texts stay English.

## Punctuation and style

- Quotation marks “ ”, as in English; a quoted on-screen message keeps
  its own full stop inside.
- Decimal point and SI units as written (−0.22, 22 cm, 50 MB).
- Sentence case for headings. No en or em dashes; the check refuses them.
- Loanwords where the field uses the English word: “assembly ya STEP”,
  mesh, shader, empty, normal, polyline, checksum, hash, token.
