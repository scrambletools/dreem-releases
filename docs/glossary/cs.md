# Czech (cs) term choices

How `site/i18n/cs.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** «vy», as in triib's Czech and Czech software manuals,
with imperatives in that form («Otevřete», «Klikněte na», «Stiskněte»,
«Zapněte»). Buttons and links that stand alone use the infinitive
(«Stáhnout», «Projít prohlídku»). dreem takes no article and stays in lower
case at the start of a sentence; it is not inflected («s dreem», «v dreem»).
Robots are animate: «roboti» (nominative), «roboty» (accusative).

| English | Rendering | Note |
|---|---|---|
| robot | robot | Genitive «robota». Humanoid «humanoid», quadruped «čtyřnohý robot», arm «rameno». |
| robot file, robot folder | soubor robota, složka robota | |
| robots folder | složka s roboty | Kept apart from «složka robota». |
| link, root link | článek, kořenový článek | Parent and child link: «rodičovský», «dceřiný článek». |
| joint | kloub | Also the hand-tracking joints. |
| revolute, continuous, prismatic, fixed | rotační, spojitě rotační, prizmatický, pevný | Turning / sliding joint: «otočný» / «posuvný kloub». |
| actuator; rotary, linear; motor | aktuátor; rotační, lineární; motor | |
| housing | pouzdro | Kept apart from «plášť». |
| sensor | senzor | Touch array «dotykové pole», foot contact pad «kontaktní ploška». |
| shell, shell object | plášť, objekt pláště | |
| pushrod, rod; crank; crank pin | táhlo; klika; čep kliky | A linear actuator's own rod is «pístnice». |
| ball joint | kulový čep | Not «kloub», which is kept for joints. |
| screw, screw lead | šroub, stoupání šroubu | «táhlo poháněné šroubem». |
| linkage | mechanismus | Heading «Mechanismy». |
| cable (tendon), pull-pull cable | lanko, dvojčinné lanko | Cable drive «lankový převod». Spool «cívka», pulley «kladka». |
| network, on-body | síť, síť v těle robota | |
| network link, node | síťové spojení, uzel sítě | «spojení tsLAN». Kept apart from «článek». |
| endpoint module; endpoint | koncový modul; koncový bod | |
| zone switch | zónový přepínač | TSN switch «přepínač TSN». Zonal layout «zónové uspořádání». |
| compute | výpočetní jednotka | Onboard computer «palubní počítač». |
| wire, bus | vodič, sběrnice | Bus wire «vodič sběrnice», local bus «místní sběrnice», wiring «kabeláž», physical layer «fyzická vrstva». An electrical cable is also «vodič». |
| stream | stream | As in triib's Czech. |
| frame | rámec (network); souřadnicový systém (coordinates) | The robot's physical frame is «rám»; a simulation or recording frame is «snímek». |
| fault, fault injection | porucha, vkládání poruch | «vyvolat poruchu», «přejde do poruchy». Re-arm «znovu aktivovat». |
| safety group; soft stop, safe torque off | bezpečnostní skupina; měkké zastavení, bezpečné vypnutí momentu | |
| teleoperation, teleop | teleoperace | «Teleop» only as the tab's label. |
| policy | politika | «řízení politikou», «server politiky». Action chunk «blok akcí». |
| vision-language-action model | model vision-language-action | Kept in English, as Czech robotics writing does. |
| pose, zero pose, home pose | póza, nulová póza, výchozí póza | A joint's position is «poloha». |
| recording; gait | záznam; chůze | |
| physics | fyzika | "Under physics": «ve fyzikální simulaci». |
| library, object | knihovna, objekt | |
| part, parts catalog | díl, katalog dílů | Model number «typové označení». An object's moving part is «část» («pohyblivé části»). |
| piece (of an object's shape) | kus | Block «kvádr», disc «disk», ring «prstenec», hull «obal». Rigid body «tuhé těleso». |
| mesh | mesh (m.) | Plural «meshe». Not «síť», which is the network. |
| layer, prim, property, schema, API schema, namespace, metadata | vrstva, prim (m.), vlastnost, schéma, API schéma, jmenný prostor, metadata | Attribute «atribut», relationship «vztah», default prim «výchozí prim», sublayer «podvrstva». «API schéma typu single-apply». scope, kind, purpose, uniform, over stay as USD writes them. |
| fallback | výchozí hodnota | Table header «Výchozí». |
| exchange folder | výměnná složka | |
| pull, push; fingerprint, digest | pull, push; otisk, hash | Command names, used as nouns («Push odmítne»). Heading «Pull a push». |
| shipped (robot, object, data) | dodávaný s dreem; dodaný | «robot v dodané podobě» for the robot as shipped. |
| rating, rated | jmenovité hodnoty | «v mezích jmenovitých hodnot kloubů». |
| torque; peak; roll, pitch, yaw | moment; špičkový; roll, pitch, yaw | Roll, pitch and yaw kept in English, as practitioners say them. |
| headset, controllers | headset, ovladače | Trigger «spoušť», stick «páčka». |
| view (draw mode); camera view | zobrazení; pohled | «zobrazení X-ray», «zobrazení Network», «zobrazení dreem view». |
| tour; release, release notes | prohlídka; vydání, poznámky k vydání | |

## dreem's labels

Labels stay in English, as the glossary asks: «v Settings, Storage»,
«klikněte na Import», «zapněte Table Scene», «na kartě Objects», «v panelu
Robot», «tlačítko dreem view». Views keep their label after «zobrazení». The
headset menu items stay in English, as the headset's own button labels. The
settings tabs, which the English writes in lower case, are translated as
ordinary words. On-screen
messages quoted in the text or in alt texts stay in English.

## Punctuation and style

- Quotation marks „ “.
- Decimal comma in prose (−0,22); version numbers keep their dots (glibc 2.39).
- No en or em dashes: ranges use «až» or «do» (500 Hz až 4 kHz).
- Product names are not inflected: «v systému Linux», «ve Windows», «v
  macOS», «společnost Google». Blender is inflected, as Czech Blender users
  write it («v Blenderu»).
- Sentence case for headings. Type names stay invariable in the plural («24
  primů Cube», «několik GeomSubset»).
