# Norwegian Bokmål (nb) term choices

How `site/i18n/nb.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** «du», as Norwegian software manuals use, with plain
imperatives («Åpne», «Klikk på», «Trykk på», «Dra», «Marker»). dreem takes
no article and stays lower case at the start of a sentence; its genitive is
«dreems», though «i dreem» or «til dreem» often reads better. Robot names
take no article: «Scramble Reference Robot er…», «Unitree G1 med
Inspire-hender».

| English | Rendering | Note |
|---|---|---|
| robot | robot | roboten, roboter |
| robot file, robot folder | robotfil, robotmappe | |
| robots folder | mappen med roboter | «mappen din med roboter»; kept apart from «robotmappe» |
| link | lenke | The kinematics term; rotlenke, foreldrelenke, barnelenke |
| joint | ledd | leddet, ledd; leddakse, leddkjede |
| revolute, continuous, prismatic, fixed | rotasjonsledd, kontinuerlig, prismatisk, fast | A turning joint «roterende ledd», a sliding one «glidende ledd» |
| actuator; rotary, linear | aktuator; roterende, lineær | |
| housing | hus | aktuatorhus; kept apart from «skall» |
| motor, sensor | motor, sensor | Physics engine «fysikkmotor»; IMU-en, IMU-er; sensor body «sensorlegeme» |
| shell | skall | skallobjekt, skallmesh, skallmateriale |
| pushrod, rod; crank; crank pin; screw | skyvestang, stang; veiv; veivtapp; spindel | «spindeldrevet stang» |
| ball joint | kuleledd | |
| linkage | leddmekanisme | |
| cable, pulley, spool | kabel, trinse, spole | Pull-pull cable and cable drive «(dobbeltvirkende) kabeltrekk» |
| network, network node | nettverk, nettverksnode | On-body: «innebygd» |
| network link | nettverkslink, tsLAN-link | en link, linken, linker; as in triib |
| endpoint module, zone switch, compute | endepunktmodul, soneswitch, hoveddatamaskin | switchen, switcher, as in triib; onboard computer «datamaskin om bord» |
| wire, bus | ledning, buss | bussledning; wiring «ledningsføring». Never Norwegian «wire», which is a steel cable |
| stream | stream | en stream, streamer, as in triib |
| frame | ramme (network, and the robot's physical frame); koordinatsystem (geometry) | A simulation or recording frame «bilde» |
| fault, fault injection | feil, feilinjeksjon | «utløse en feil», «går i feiltilstand» |
| safety group | sikkerhetsgruppe | Locomotion group «fremdriftsgruppe» |
| soft stop, safe torque off | myk stopp, sikker momentfrakobling | |
| teleoperation | teleoperasjon | «Teleop» only as the tab's label |
| policy | policy | policyen, policyer; policystyring, policyserver |
| vision-language-action model | visjon-språk-handlingsmodell | «visjon-språk-handlingspolicy» |
| recording | opptak | |
| pose, zero pose, home pose | stilling, nullstilling, utgangsstilling | Not «pose», which reads as a bag |
| gait | gangart | Step response «sprangrespons» |
| physics | fysikk | «med simulert fysikk» for under physics |
| library, object | bibliotek, objekt | objektbibliotek |
| part, parts catalog | del, delekatalog | Model number «modellnummer» |
| piece (of an object's shape) | stykke | konvekse stykker; block, disc, ring, hull: blokk, skive, ring, innhylning |
| layer, prim, property, schema, API schema, namespace, metadata | lag, prim, egenskap, skjema, API-skjema, navnerom, metadata | «API-skjemaer av typen single-apply»; apply «anvende» |
| attribute, relationship, default prim, sublayer, fallback | attributt, relasjon, standardprim, sublayer, standardverdi | scope, kind, purpose, uniform, over kept as USD writes them |
| exchange folder | utvekslingsmappe | |
| pull, push | pull, push (en push) | Verbs «hente ut», «skrive tilbake» |
| fingerprint, digest | fingeravtrykk, hash | |
| shipped | som følger med dreem; medfølgende | «roboten slik den ble levert» for the robot as shipped |
| rating, rated | merkeverdier | «innenfor leddenes merkeverdier»; torque at rest «stillstandsmoment» |
| torque; peak; roll, pitch, yaw | dreiemoment; topp-; rull, stamp, gir | toppmoment, toppkraft, topphastighet |
| headset | headset | et headset, headsettet; VR-headset |
| tour; release | omvisning; utgivelse, versjon | «Versjonsmerknader» for release notes |

## dreem's labels

Labels stay in English: «Settings, Storage», «trykk på Import», «slå på
Table Scene», «fanen Objects», «Robot-panelet», «Add-panelet», «under
Selected». Views keep their label, joined with a hyphen when compounded:
«X-ray-visningen», «Network-visningen»; the Blender view is «dreem view»
(«knappen dreem view»). Iso, Front, Side and Top stay as labels even where
the English writes them in lower case. The headset menu items stay in
English, as the headset's own button labels. The settings tabs, which the
English names in lower case, are translated as ordinary words. On-screen messages quoted in
alt texts and in the format numbers section stay in English.

## Punctuation and style

- Quotation marks « »; a full stop that ends the quoted message goes inside.
- Decimal comma in prose (−0,22); version numbers keep their points.
- Leddsetningskomma: a comma after a subordinate or relative clause that
  ends before the main verb («Robotene som følger med dreem, ligger…»).
- Hyphen in compounds with names and abbreviations: OBJ-fil, Wuji Hand
  2-hender, `.local`-navn. No en or em dashes; ranges use «til».
- Sentence case for headings; table headers short.
