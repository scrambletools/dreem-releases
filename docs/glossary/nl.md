# Dutch (nl) terms

How `site/i18n/nl.json` renders the terms in `docs/GLOSSARY.md`.

**Address:** informal `je`/`jouw`, as Dutch software manuals and triib's Dutch do.

| English | Dutch | Note |
|---|---|---|
| robot | robot | Plural robots |
| robot file | robotbestand | |
| robot folder | robotmap | One robot's folder |
| robots folder | robotsmap | The user's folder of robots; the plural s keeps it apart from robotmap |
| link | link | Plural links; rootlink, parentlink, childlink. Never used for a network link |
| joint | gewricht | Plural gewrichten; ball joint: kogelgewricht |
| revolute, prismatic | rotatiegewricht, prismatisch gewricht | Draaiend/schuivend where the English says turning/sliding. The values revolute, continuous, prismatic, fixed stay English where they are Blender or JSON values |
| actuator | actuator | Plural actuatoren; rotary/linear: roterend/lineair |
| motor | motor | Plural motoren |
| sensor | sensor | Plural sensoren |
| shell | omhulsel | Shell object: omhulselobject. Housing (actuator) is behuizing, kept apart |
| pushrod, crank, linkage | duwstang, kruk, stangenmechanisme | Rod: stang; crank pin: krukpen; screw: spindel; screw-driven rod: stang met spindelaandrijving |
| cable, pulley | kabel, poelie | Spool: trommel (kabeltrommel); pull-pull cable: pull-pull-kabel |
| network | netwerk | tsLAN-netwerk |
| network link | netwerkverbinding | Also tsLAN-verbinding |
| endpoint module, zone switch, compute | eindpuntmodule, zoneswitch, hoofdcomputer | Endpoint: eindpunt; network node: netwerkknooppunt; onboard computer: boordcomputer |
| wire, bus | draad, bus | Plurals draden, bussen; wiring: bedrading; bus wire: busdraad |
| stream | stream | Plural streams |
| frame | frame / assenstelsel | Network, simulation and structural frame: frame. Coordinate frame: assenstelsel (meetassenstelsel, sensorassenstelsel) |
| fault, fault injection | fout, foutinjectie | "een fout veroorzaken in", "geeft een fout" |
| safety group | veiligheidsgroep | Safety stack: veiligheidsstack |
| teleoperation | teleoperatie | Teleop stays as the tab's label |
| policy | policy | Plural policy's; policy control: besturing door een policy |
| vision-language-action model | vision-language-action-model | |
| recording | opname | Plural opnames |
| pose, zero pose | pose, nulpose | Home pose: thuispose |
| gait | looppatroon | |
| physics | fysica | "Under physics": met fysica, met fysicasimulatie |
| library, object | bibliotheek, object | Object library: objectbibliotheek |
| part, parts catalog | onderdeel, onderdelencatalogus | Model number: typenummer. An object's moving part (drawer, door): deel; a piece of its shape: stuk |
| layer, prim, property, schema, API schema, namespace, metadata | layer, prim, eigenschap, schema, API-schema, namespace, metadata | Layermetadata, sublayer, standaardprim; attribute: attribuut; relationship: relatie; fallback: standaardwaarde |
| exchange folder | uitwisselmap | Exchange format: uitwisselformaat; pull and push stay as nouns (een pull, een push) |
| shipped | meegeleverd | "die met dreem wordt meegeleverd", "die dreem meelevert" |

Other recurring words: ratings: grenswaarden; control rate: regelfrequentie;
limiter: begrenzer; convex hull: convex hull (omhulsel is taken by shell);
step response: stapresponsie; torque: koppel; quadruped: viervoeter;
humanoid: humanoïde; gripper: grijper.

## Labels and names

- dreem's labels stay English and take a Dutch noun in front: de weergave
  X-ray, de weergave Network, het paneel Robot, het tabblad Teleop, het
  menu Open robot, de knop dreem view. The Blender button's own name, dreem
  view, is used for the view ("de dreem view").
- View names follow the glossary's forms: X-ray, Solid, Stick,
  Skeleton, Network, Iso, Front, Side, Top. "Skeleton" as a plain word is
  skelet.
- The extension is "de extensie dreem robots"; dreem-mcp is "het".
- dreem stays lower case at the start of a sentence. Where a pronoun would
  be unclear, repeat "dreem".

## Punctuation and style

- Quotation marks “…”, used once, around an English app message.
- Decimal comma in running text (−0,22); version and part numbers stay as
  written (glibc 2.39, N7520-22.5).
- Month names in lower case (december 2026).
- Hyphen after a name, abbreviation or number in a compound: tsLAN-netwerk,
  OBJ-bestand, USD-tools, 3D-cursor, Inspire-handen, Wuji Hand 2-handen,
  5019-16-motor. Plain English compounds are closed: rootlink, zoneswitch.
- Plurals with an apostrophe after a vowel: policy's, schema's, camera's,
  menu's, IMU's.
- No dashes; commas, colons or full stops instead.

## Choices a native speaker should check

- robotsmap against robotmap: clear in writing, close in speech.
- omhulsel for shell, rather than romp or behuizing.
- link rather than schakel, since the files, URDF and Blender labels say link.
- trommel for the cable spool, and grenswaarden for ratings.
