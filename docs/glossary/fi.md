# Finnish (fi) term choices

How `site/i18n/fi.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** the singular, as Finnish software manuals and triib's
Finnish do, with singular imperatives («Avaa», «Valitse», «Napsauta»,
«Paina») and «voit». dreem stays lower case even at the start of a
sentence and inflects with -i-: «dreemin», «dreemiä», «dreemissä». Names
that are abbreviations take a colon: «macOS:lle», «GR00T:n», «dreem-mcp:n».

| English | Rendering | Note |
|---|---|---|
| robot | robotti | |
| robot file, robot folder | robottitiedosto, robottikansio | |
| robots folder | robottien kansio | Kept apart from «robottikansio». |
| link | linkki | The kinematics term only; root link «juurilinkki», parent and child «vanhempilinkki», «lapsilinkki». |
| joint | nivel | |
| revolute, continuous, prismatic, fixed | kiertonivel, jatkuva kiertonivel, prismaattinen nivel, kiinteä nivel | «kiertyvä», «liukuva» where the English says turning, sliding. |
| actuator; rotary, linear; housing | toimilaite; pyörivä, lineaarinen; kotelo | «kotelo» is kept apart from «kuori». |
| motor | moottori | The physics engine is «fysiikkamoottori». |
| sensor | anturi | Sensor body «anturin kappale». |
| shell, shell object | kuori, kuoriobjekti | |
| pushrod, rod, crank, crank pin, ball joint, screw | työntötanko, tanko, kampi, kampitappi, pallonivel, ruuvi | «ruuvikäyttöinen tanko» for a screw-driven rod. |
| linkage | nivelmekanismi | |
| cable, pulley, spool | vaijeri, vaijeripyörä, vaijerirumpu | Pull-pull cable «kaksisuuntainen vetovaijeri», cable drive «vaijerivälitys». |
| network, network node, network link | verkko, verkkosolmu, verkkoyhteys | «tsLAN-yhteys». Never «linkki», which is the robot's link. |
| endpoint, endpoint module, zone switch | päätepiste, päätepistemoduuli, vyöhykekytkin | Zonal layout «vyöhykkeisiin perustuva verkkorakenne». |
| compute | päätietokone | An onboard computer is «robotin oma tietokone». |
| wire, bus, wiring | johto, väylä, johdotus | «väyläjohto», «paikallinen väylä», physical layer «fyysinen kerros». |
| stream | datavirta | |
| frame | kehys (network); koordinaatisto (geometry) | A simulation step is «askel». The frame seen through the shell in X-ray is «runkorakenne». |
| fault, fault injection | vika, vikojen injektointi | A faulted joint «menee vikatilaan». |
| safety group | turvaryhmä | Locomotion group «liikkumisryhmä». |
| soft stop, safe torque off, re-arm | pehmeä pysäytys, turvallinen vääntömomentin poiskytkentä, palauttaa toimintavalmiiksi | |
| teleoperation | etäohjaus | «Teleop» and «Teleoperation» only as labels. |
| policy | politiikka | «Ohjaus politiikalla» for policy control, «politiikkapalvelin». |
| vision-language-action model | näkö-kieli-toimintamalli | |
| recording | tallenne | |
| pose, zero pose, home pose | asento, nolla-asento, kotiasento | |
| gait | askellus | |
| physics | fysiikka | «fysiikkasimulaatiossa» for under physics. |
| table scene | pöytäympäristö | «Table Scene» as the label. |
| library, object | kirjasto, esine | Object library «esinekirjasto». Mesh and OBJ objects are «objekti». |
| part, parts catalog | osa, osaluettelo | Model number «mallinumero». |
| layer, sublayer, prim, default prim | kerros, alikerros, prim, oletus-prim | |
| property, attribute, relationship, fallback | ominaisuus, attribuutti, relaatio, oletusarvo | |
| schema, API schema, single-apply, namespace, metadata | skeema, API-skeema, kerran sovellettava, nimiavaruus, metatiedot | |
| scope, kind, purpose, uniform, token, over | kept | As USD writes them: «scopessa <code>Joints</code>». |
| exchange folder, exchange format | vaihtokansio, vaihtomuoto | |
| pull, push | nouto, palautus | Commands stay `pull`, `push`. |
| fingerprint, digest, hash; slug | sormenjälki, tiiviste; lyhytnimi (slug) | |
| shipped (robot, object, data) | dreemin mukana tuleva | «alkuperäinen» for as shipped. |
| rating, rated | nimellisarvot | «nivelten nimellisarvojen rajoissa». |
| torque, peak; roll, pitch, yaw | vääntömomentti, huippu-; roll, pitch, yaw | «momentti-nopeuskäyrä»; roll, pitch, yaw kept, as engineers say them: «pitch- ja roll-nivelet». |
| headset; gripper | VR-lasit, lasit; tarrain | «lasit» is plural: «lasit yhdistetään». «Dex1-tarraimilla varustettu Unitree G1». |
| mesh | mesh | «meshin», «meshejä». Not «verkko», which is the network. |
| convex hull, piece | konveksi verho, pala | Block, disc, ring «palikka, kiekko, rengas». |
| tour; release, release notes | esittely; julkaisu, julkaisutiedot | «Katso esittely». |

## dreem's labels

Labels stay in English. A Finnish head noun takes the case, joined by a
hyphen: «Network-näkymä», «X-ray-näkymässä», «Robot-paneeli»,
«Teleop-välilehti», and with a space before the hyphen after a label of
several words: «dreem view -painike», «Open robot -valikko»,
«Table Scene -asetus». Menu paths keep their comma: «kohdassa Settings, Storage». The
headset menu items stay in English, as the headset's own button labels. On-screen messages quoted in
the text stay in English inside ” ”.

## Punctuation and style

- Quotation marks ” ”.
- Decimal comma in prose (−0,22). Ranges use «…» (0…1) or the case
  endings («500 Hz:stä 4 kHz:iin»); the check refuses en and em dashes.
- Sentence case for headings.
- Code and file names take a head noun rather than an ending:
  «tiedostossa <code>robot.json</code>», «kansioon <code>toml-originals</code>».
