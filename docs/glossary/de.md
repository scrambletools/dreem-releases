# German (de) term choices

How `site/i18n/de.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** Sie, with Sie imperatives (Öffnen Sie, Klicken Sie auf,
Wählen Sie). Table cells in the download table use them too. dreem stays in
lower case at the start of a sentence; its genitive is written "von dreem"
(die Seite von dreem), never "dreems". dreem takes "es" as a pronoun.

| English | Rendering | Note |
|---|---|---|
| robot | Roboter | Plural Roboter |
| robot file, robot folder | Roboterdatei, Roboterordner | |
| robots folder | robots-Ordner | After the folder's default name; Ihr robots-Ordner, der robots-Ordner von dreem. Never Roboterordner |
| link | Glied | Plural Glieder; Wurzelglied, Elternglied, Kindglied. Not Link |
| joint | Gelenk | Kugelgelenk for ball joint |
| revolute, continuous, prismatic, fixed | Drehgelenk, endlos drehendes Gelenk, Schubgelenk, starres Gelenk | A turning joint: drehendes Gelenk; a sliding one: verschiebbares Gelenk |
| actuator | Aktor | Plural Aktoren; rotatorischer Aktor, Linearaktor, Aktorgehäuse |
| motor | Motor | Output: Abtrieb |
| sensor | Sensor | Plural Sensoren |
| shell | Verkleidung | Verkleidungsobjekt, Verkleidungs-Meshes. Not Hülle, which is kept for a convex hull |
| housing | Gehäuse | Only for an actuator's housing |
| pushrod, crank, linkage | Schubstange, Kurbel, Koppelgetriebe | rod: Stange; crank pin: Kurbelzapfen; screw: Spindel; screw-driven rod: spindelgetriebene Stange |
| cable, pulley, spool | Seil / Seilzug, Seilrolle, Seiltrommel | pull-pull cable: Pull-Pull-Seilzug; cable drive: Seilzugantrieb. Kabel only for an electrical cable |
| network | Netzwerk | on-body: bordeigen |
| network link | Netzwerkverbindung | tsLAN-Verbindung where the English says tsLAN link |
| network node | Netzwerkknoten | |
| endpoint module, zone switch, compute | Endpunktmodul, Zonen-Switch, Rechner | der Switch, plural Switches; onboard computer: Bordrechner |
| wire, bus | Leitung, Bus | Busleitung, lokaler Bus |
| physical layer | physikalische Schicht | |
| stream | Stream | der Stream, plural Streams |
| frame | Frame / Koordinatensystem | Network frame: der Frame. Coordinate frame: Koordinatensystem (Sensorkoordinatensystem, Messkoordinatensystem). A robot's structural frame: Rahmen |
| fault, fault injection | Fehler, Fehlerinjektion | to fault: in den Fehlerzustand versetzen |
| clear, re-arm | zurücksetzen, wieder freigeben | |
| safety group | Sicherheitsgruppe | locomotion group: Fortbewegungsgruppe |
| safety stack | Sicherheits-Stack | |
| soft stop, safe torque off | sanfter Stopp, Safe Torque Off | STO kept in English, as in German drive manuals |
| teleoperation, teleop | Teleoperation, Teleop | |
| policy | Policy | die Policy, plural Policies; policy control: Steuerung per Policy; action chunk: Chunk |
| vision-language-action model | Vision-Language-Action-Modell | |
| recording | Aufzeichnung | to record: aufzeichnen |
| pose, zero pose | Pose, Nullpose | home pose: Grundstellung |
| gait | Gangart | step response: Sprungantwort |
| physics | Physik | under physics: mit Physiksimulation, physikalisch simuliert |
| control rate | Regelfrequenz | control cycles: Regelzyklen |
| ratings | Nennwerte | datasheet ratings: Datenblattwerte; stall torque: Stillstandsmoment |
| limiter | Limiter | Matches the headset menu label |
| library, object | Bibliothek, Objekt | Objektbibliothek |
| part, parts catalog | Teil, Teilekatalog | das Teil; model number: Modellnummer |
| piece (block, disc, ring, hull) | Stück (Quader, Scheibe, Ring, Hülle) | Toy blocks on the table are Klötze |
| layer, prim, property, schema, API schema | Layer, Prim, Property, Schema, API-Schema | das Prim, die Property; plural Schemas |
| namespace, metadata, relationship, scope | Namespace, Metadaten, Relationship, Scope | attribute: Attribut; identifier: Bezeichner; default prim: Default-Prim |
| exchange folder | Austauschordner | pull, push: der Pull, der Push |
| shipped | mitgeliefert, die mit dreem geliefert werden | as shipped: im Lieferzustand |
| side panel, toolbar | Seitenleiste, Werkzeugleiste | button on screen: Schaltfläche |
| release | Version | Releases in the menu, Release-Seite for the release page |

## Labels

Labels stay in English and are written plain, without quotation marks.
Views are named as "die Ansicht X-ray", "die Ansicht Network", "die Ansicht
dreem view". Panels and tabs: "unter Settings, Storage", "der Tab Teleop",
"das Panel Robot", "das Panel Add" (Blender's panel headers read Robot and
Add). The view menu names Skeleton with a capital, as dreem shows it. The
headset menu items are kept as labels: Pause, View, Limiter, Collisions,
Calibrate, Show hands, Record, Help. On-screen messages and labels quoted
in full stay in English inside „…“.

## Punctuation and style

- German quotation marks „…“. No en or em dashes (the check rejects them).
- Decimal comma in prose numbers (−0,22); version and part numbers as written.
- Products in German compounds take a hyphen: Dex1-Greifer, Inspire-Hände,
  tsLAN-Netzwerk, OBJ-Datei. Wuji Hand 2 hands: Hände vom Typ Wuji Hand 2.
- "N × N Pixel" for sizes; "500 Hz bis 4 kHz" for ranges.
- macOS's Applications folder is named as German macOS shows it: Programme.
