# Polish (pl) term choices

How `site/i18n/pl.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** informal second person singular (ty), as Polish software
pages and triib.run's Polish use it: imperatives (Otwórz, Kliknij, Wybierz),
"możesz". Pronouns of address are capitalised (Twój, Twoje, Ciebie), as on
triib.run; the reflexive "swój" stays lower case where the subject is the
reader. Avoid past-tense forms of address, which are gendered
(zainstalowałeś/zainstalowałaś): use the impersonal (zainstalowano) or
rephrase. dreem is not inflected (w dreem, z dreem, folder robotów dreem);
Blender is (Blendera, w Blenderze). Systems take "system": w systemie Linux.

| English | Rendering | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | plik robota, folder robota | |
| robots folder | folder robotów | Never "folder robota" |
| link | człon | człon bazowy (root), nadrzędny/podrzędny (parent/child) |
| joint | przegub | przegub kulowy for ball joint; a human hand's joints are stawy |
| revolute, prismatic | obrotowy, przesuwny | continuous: obrotowy bez ograniczeń; fixed: stały. The Blender kind list keeps revolute, continuous, prismatic, fixed |
| actuator | aktuator | aktuator obrotowy, aktuator liniowy, obudowa aktuatora. Not "napęd", kept for drives |
| motor | silnik | Physics engine: silnik fizyki |
| sensor | czujnik | sensor body: korpus czujnika |
| shell | osłona | obiekt osłony, siatki osłony. obudowa is only an actuator's housing |
| pushrod, crank, linkage | popychacz, korba, mechanizm dźwigniowy | rod: popychacz; crank pin: czop korby; screw lead: skok śruby; a linear actuator's rod: tłoczysko |
| cable, pulley | cięgno, krążek | spool: bęben; pull-pull: cięgno typu pull-pull; cable drive: napęd cięgnowy. kabel only for an electrical cable |
| network | sieć | on-body: pokładowa |
| network link | łącze sieciowe | tsLAN link: łącze tsLAN |
| network node | węzeł sieci | |
| endpoint module, zone switch, compute | moduł końcowy, przełącznik strefowy, komputer główny | endpoint: punkt końcowy; onboard computer: komputer pokładowy |
| wire, bus | przewód, magistrala | bus wires: przewody magistral; physical layer: warstwa fizyczna |
| stream | strumień | |
| frame | ramka / układ | Network frame: ramka. Coordinate frame: układ (układ członu, układ pomiarowy). Structural frame: rama. Time step: klatka |
| fault, fault injection | usterka, wstrzykiwanie usterek | to fault: wywołać usterkę, przejść w stan usterki |
| safety group | grupa bezpieczeństwa | locomotion group: grupa lokomocyjna |
| soft stop, safe torque off | łagodne zatrzymanie, bezpieczne wyłączenie momentu (safe torque off) | re-arm: ponownie uzbroić |
| teleoperation, teleop | teleoperacja | headset: gogle (VR), plural only: każde gogle |
| policy | polityka | policy control: sterowanie polityką; action chunk: porcja akcji |
| vision-language-action model | model VLA (vision-language-action) | |
| recording | nagranie | |
| pose, zero pose | poza, poza zerowa | home pose: poza wyjściowa |
| gait | chód | step response: odpowiedź skokowa |
| physics | fizyka | under physics: z symulacją fizyki |
| ratings | wartości znamionowe | |
| library, object | biblioteka, obiekt | biblioteka obiektów |
| part, parts catalog | część, katalog części | model number: numer modelu |
| piece (block, disc, ring, hull) | bryła (prostopadłościan, dysk, pierścień, otoczka) | Toy blocks on the table are klocki; convex hull: otoczka wypukła |
| layer, prim, property, schema, API schema | warstwa, prim, właściwość, schemat, schemat API | single-apply kept in English: schemat API typu single-apply; sublayer: podwarstwa |
| namespace, metadata, relationship, scope | przestrzeń nazw, metadane, relacja, zakres | attribute: atrybut; reference: referencja; default prim: domyślny prim; fallback: wartość zastępcza |
| exchange folder | folder wymiany | pull, push kept: polecenie push; fingerprint: odcisk; digest: skrót |
| shipped | dostarczany z dreem | as shipped: w dostarczonej postaci |
| tour | przewodnik | Specs: Specyfikacja; release: wydanie |

## Labels

dreem's and the Blender extension's labels stay in English, without quotation
marks, with a Polish noun before them where the grammar needs one: widok
X-ray, widok Network, widok dreem view, panel Robot, panel Add, karta Teleop,
sekcja Selected, sekcja Show, przycisk Place. Settings and its tabs are
written as the English does: w Settings, Storage. The view names follow the
app's capitals (X-ray, Solid, Stick, Skeleton, Network; Iso, Front,
Side, Top). The headset menu items stay in English, as the
headset's own button labels. Labels and messages quoted in full stay in English inside „…”.

## Punctuation and style

- Polish quotation marks „…”. No en or em dashes: the check rejects them.
- Decimal comma in prose numbers (−0,22); versions and part numbers as written.
- No Oxford comma before i, oraz, lub, albo; comma before który, że, aby, gdy.
- Ranges with od … do: od 500 Hz do 4 kHz. Degrees with no space: 90°.
- macOS's Applications folder is named as Polish macOS shows it: Aplikacje.
