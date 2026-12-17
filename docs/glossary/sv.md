# Swedish (sv) term choices

How `site/i18n/sv.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** du, lower case, with imperatives as manuals use them
(Öppna, Klicka, Ange). dreem stays in lower case at the start of a sentence,
takes the genitive dreems, and is neuter when a pronoun is needed (det,
installerat, stängt), as for programmet.

| English | Rendering | Note |
|---|---|---|
| robot | robot | Plural robotar |
| robot file, robot folder | robotfil, robotmapp | |
| robots folder | mappen med robotar | din mapp med robotar, dreems mapp med robotar; never robotmappen |
| link | länk | rotlänk, barnlänk, föräldralänk |
| joint | led | Plural leder; ball joint is kulled |
| revolute, continuous, prismatic, fixed | rotationsled, kontinuerlig led, prismatisk led, fast led | A turning joint is en vridande led, a sliding one en glidande led |
| actuator | ställdon | roterande, linjärt ställdon; ställdonshus, ledställdon |
| motor, sensor | motor, sensor | The physics engine is fysikmotor; IMU:er for IMUs |
| shell | skal | skalobjekt, skaldel |
| pushrod, crank, linkage | stötstång, vev, länkmekanism | rod is stång, crank pin vevtapp |
| cable, pulley, spool | vajer, trissa, trumma | pull-pull cable is dubbelverkande vajer, cable drive vajerdrift |
| network, network node | nätverk, nätverksnod | on-body: inbyggt |
| network link | nätverkslänk | tsLAN-länk where the English says tsLAN link |
| endpoint module, zone switch, compute | slutpunktsmodul, zonswitch, huvuddator | an onboard computer is en dator ombord |
| wire, bus, physical layer | ledning, buss, fysiskt lager | bussledning, lokal buss; a network cable in prose is kabel |
| stream | dataström | Not ström, which reads as electric current next to wiring |
| frame | ram (network), koordinatsystem (geometry), bildruta (simulation step) | The robot's structure seen in X-ray is stomme |
| fault, fault injection | fel, felinjicering | framkalla ett fel i, får ett fel; re-arm is återaktivera |
| soft stop, safe torque off | mjukt stopp, säker momentfrånkoppling | |
| safety group | säkerhetsgrupp | lokomotionsgrupp for a locomotion group |
| rating(s) | märkvärde(n) | märkdata for datasheet ratings |
| teleoperation, headset | teleoperation, VR-headset | headsetet; Teleop stays as the tab label |
| policy | policy | policyn, policyer; policystyrning; an action chunk is ett block av aktioner |
| vision-language-action model | vision-language-action-modell | |
| recording | inspelning | |
| pose, zero pose, home pose | pose, nollpose, hempose | posen |
| gait, physics | gångmönster, fysik | under physics: med fysiksimulering |
| library, object | bibliotek, objekt | objektbibliotek |
| part, parts catalog | del, komponentkatalog | A catalog item is komponent; model number is modellnummer |
| piece; block, disc, ring, hull | bit; kloss, skiva, ring, hölje | bit is kept apart from del, a moving part of an object |
| mesh | mesh | Plural mesher; the USD type Mesh stays |
| layer, prim | lager, prim | underlager; prim is neuter: ett prim, primet, plural prim |
| property, attribute, relationship | egenskap, attribut, relation | |
| schema, API schema | schema, API-schema | Plural scheman; API-scheman av typen single-apply |
| namespace, metadata, scope, fallback | namnrymd, metadata, scope, standardvärde | i länkens scope `Actuators` |
| exchange folder | utbytesmapp | utbytesformat |
| pull, push, fingerprint | pull, push, fingeravtryck | en push, vid pull; kept as the command names |
| shipped (robot, object) | som följer med dreem, medföljande | den medföljande roboten |
| extension, STEP assembly | tillägg, STEP-sammanställning | tillägget dreem robots |

## Labels and names

- View names stay as the glossary lists them: X-ray, Solid, Stick,
  Skeleton, Network, Iso, Front, Side, Top. In running text: vyn X-ray, vyn
  Network, vyn dreem view.
- Panels are named after the noun: panelen Robot, panelen Add, fliken dreem,
  fliken Teleop. Menu paths keep the English comma: Settings, Storage.
- Robot names take no article: Scramble Reference Robot, Unitree G1 med
  Inspire-händer, Unitrees humanoid H2X, fyrbenta robot AS2, robotarm Z1.
- The headset menu items stay in English, as the headset's own button
  labels. The Show toggles are described in Swedish.

## Punctuation and style

- Swedish quotation marks ”…” on both sides; a quoted app message stays in
  English.
- No dashes: the check rejects en and em dashes, so ranges use till
  (500 Hz till 4 kHz). The minus sign stays U+2212.
- Decimal comma in prose numbers (−0,22); versions and part numbers keep
  their dots (glibc 2.39, N7520-22.5).
- Abbreviations take a colon before endings (tsLAN:s, IMU:er, GPU:n, USD:s).
  Compounds with a name or code take a hyphen (OpenUSD-fil, `.local`-namn).
- Sentence case for headings; no space before a colon.
