# Danish (da) term choices

How `site/i18n/da.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** »du«, lower case, as triib's Danish and Danish software
manuals use, with imperatives in that form (»Åbn«, »Klik på«, »Tryk på«,
»Træk«, »Importér«, »Markér«). dreem takes no article and stays lower case
even at the start of a sentence; its genitive is »dreems«. Robot names take
no article: »Scramble Reference Robot«, »Unitree G1 med Inspire-hænder«.

| English | Rendering | Note |
|---|---|---|
| robot; robot file, robot folder | robot; robotfil, robotmappe | robotten, robotter |
| robots folder | mappen med robotter | »din mappe med robotter«; kept apart from »robotmappe« |
| link | link (et link) | linket, links, linkene; rodlink, barnelink, forælderlink |
| joint | led (et led) | leddet, leddene; as Danish robot arm manuals use it |
| revolute, continuous, prismatic, fixed | roterende, kontinuerligt, prismatisk, fast | Values in `<code>` stay English |
| actuator; rotary, linear; housing | aktuator; roterende, lineær; hus | aktuatorhus |
| motor, sensor | motor, sensor | Physics engine »fysikmotor«; IMU'er; sensor bodies »sensorlegemer« |
| shell | skal | skallen; skalobjekt, skal-meshes |
| pushrod, rod, crank, crank pin, ball joint | stødstang, stang, krumtap (plural krumtappe), krumtaptap, kugleled | »spindeldrevet stang«; screw »spindel« |
| linkage | stangmekanisme | |
| cable, cable drive, pull-pull cable; pulley | kabel, kabeltræk, dobbeltvirkende kabeltræk; trisse | Mechanical only; spool »spole« |
| network | netværk | on-body: »robottens indbyggede tsLAN-netværk« |
| network link, network node | netværksforbindelse, netværksknude | tsLAN link: »tsLAN-forbindelse«; never »link« |
| endpoint module; endpoint | endpoint-modul; endpoint (et endpoint) | |
| zone switch | zoneswitch | en switch, plural switche, as in triib |
| compute | hovedcomputer | onboard computer: »indbygget computer« |
| wire, bus | ledning, bus | busledning; wiring »ledningsføring« |
| stream | stream | en stream, streamen, streams, as in triib |
| frame | ramme (network); koordinatsystem (geometry) | Robot's body frame »stel«; simulation or recording frame »billede« |
| fault, fault injection | fejl, fejlinjektion | »fremkalde en fejl i«, »går i fejl«; re-arm »genaktivere« |
| safety group | sikkerhedsgruppe | locomotion group »lokomotionsgruppe« |
| soft stop, safe torque off | blødt stop, safe torque off | STO kept in English, as Danish drive manuals do |
| teleoperation, teleop | teleoperation | »Teleop« only as the tab's label |
| policy | policy | en policy, policyen, policyer; »policystyring«, »policyserver« |
| vision-language-action model | vision-language-action-model | |
| recording | optagelse | |
| pose, zero pose, home pose | positur, nulpositur, udgangspositur | Not »stilling«: »nulstilling« means reset |
| gait, physics | gangart, fysik | »med fysiksimulering« for under physics |
| library, object | bibliotek, objekt | objektbibliotek |
| part, parts catalog | komponent, komponentkatalog | model number »modelnummer«; an object's moving part is »del« |
| piece | stykke | block, disc, ring, hull: klods, skive, ring, hylster |
| layer, prim, property, schema, API schema, namespace, metadata | lag, prim, egenskab, skema, API-skema, navnerum, metadata | prim'en, prims; »single-apply API-skema« |
| attribute, relationship, default prim, sublayer, fallback | attribut, relation, standardprim, sublag, standardværdi | Header »Standard«; »scope«, »kind«, »purpose«, »uniform«, »over« as USD writes them |
| exchange folder | udvekslingsmappe | |
| pull, push | pull, push (et pull, et push); hente, skrive tilbage | Heading »Pull og push« |
| fingerprint, digest | fingeraftryk, hashværdi | |
| shipped | som følger med dreem; medfølgende | as shipped: »som den blev leveret« |
| rating, rated | nominelle værdier | datasheet ratings: »nominelle værdier fra databladene« |
| torque, peak | moment, maksimal | torque-speed envelope »moment-hastighedskurve« |
| roll, pitch, yaw | roll, pitch, yaw | Kept, as robotics writing does: »pitch- og roll-led« |
| headset | headset (et headset) | VR-headset; controllere, trigger, stick |
| tour; release, release notes | rundtur; udgivelse, udgivelsesnoter | »Tag rundturen«; nav »Udgivelser« |

## dreem's labels

Labels stay in English: »Settings, Storage«, »tryk på Import«, »slå Table
Scene til«, »fanen Objects«, »panelet Robot«, »knappen dreem view«. A view
keeps its label after »visningen«: »visningen X-ray«, »visningen Network«.
The headset menu keeps the headset's button labels in English (Pause, View,
Limiter, Collisions, Calibrate, Show hands, Record, Help). Settings' tabs, which the
English names in lower case, are translated as ordinary words. On-screen
messages quoted in the text and alt texts stay English inside » «.
Blender's and macOS's own names: »3D Viewport«, »empty«, »collection«,
»Programmer« (the Danish Applications folder).

## Punctuation and style

- Quotation marks » «, full stop after the closing mark. Comma before
  subordinate clauses (startkomma), as triib's Danish does.
- Capital letter after a colon when a full sentence follows, except dreem.
- Decimal comma in prose (−0,22); »f.eks.«, »pr.« with full stops.
- Genitive: »dreems«, »Unitrees«, »Googles«; an apostrophe after
  abbreviations and code names (»NVIDIA's«, »dreem-mcp's«, »USD's«).
- Sentence case for headings; noun forms for section titles (»Åbning af en
  robot«, »Tilføjelse af dele«). No dashes; the check refuses them.
- Type names keep the English plural as written: »24 Cube«, »Xforms«.
