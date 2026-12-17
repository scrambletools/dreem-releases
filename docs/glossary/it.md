# Italian (it) term choices

How `site/i18n/it.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** tu, as Italian software documentation does today and as
triib.run's Italian does (Apri, Fai clic su, puoi). dreem stays in lower case
at the start of a sentence and takes no article; its possessive is "di dreem".
Products take the article of their noun: lo Scramble Reference Robot,
l'Unitree G1, lo Scrambox.

| English | Rendering | Note |
|---|---|---|
| robot | robot (m., invariable) | |
| robot file, robot folder | file del robot, cartella del robot | Heading: La cartella di un robot |
| robots folder | cartella dei robot | Kept apart from "cartella del robot" by the plural |
| link | link (m., invariable) | Not "braccio", which is kept for an arm (braccio Z1); root link: link radice; parent, child: padre, figlio |
| joint | giunto | Ball joint at a pushrod's end: snodo sferico. A human hand's tracked joints: articolazioni |
| revolute, continuous, prismatic, fixed | rotoidale, continuo, prismatico, fisso | Turning joint: giunto che ruota; sliding: giunto che scorre |
| actuator | attuatore | rotativo, lineare; housing: carcassa; output: uscita; rod of a linear actuator: stelo |
| motor | motore | |
| sensor | sensore | head camera: telecamera sulla testa; touch array: matrice tattile |
| shell | guscio | shell object: oggetto del guscio |
| pushrod, crank, linkage | biella, manovella, leveraggio | crank pin: perno di manovella; screw-driven rod: biella azionata da vite |
| cable, pulley, spool | cavo, puleggia, tamburo | pull-pull cable: cavo pull-pull; cable drive: trasmissione a cavo; tendon: tendine |
| network | rete | on-body: di bordo |
| network link | collegamento di rete | tsLAN link: collegamento tsLAN |
| network node | nodo di rete | |
| endpoint module, zone switch, compute | modulo endpoint, switch di zona, unità di calcolo | switch (m., invariable); onboard computer: computer di bordo; zonal layout: architettura zonale |
| wire, bus | filo, bus | wiring: cablaggio; bus wire: filo del bus; physical layer: livello fisico. "cavo" is kept for the mechanical cable |
| stream | flusso | |
| frame | frame / sistema di riferimento | Network or simulation frame: frame (m.). Coordinate frame: sistema di riferimento. A robot's structural frame: telaio |
| fault, fault injection | guasto, iniezione di guasti | to fault: mandare in guasto; a joint faults: va in guasto; clear, re-arm: azzerare, riarmare |
| safety group | gruppo di sicurezza | locomotion group: gruppo di locomozione |
| soft stop, safe torque off | arresto morbido, safe torque off | STO kept in English |
| teleoperation, teleop | teleoperazione | headset: visore |
| policy | policy (f., invariable) | policy control: controllo tramite policy; action chunk: chunk (m.) |
| vision-language-action model | modello vision-language-action | |
| recording | registrazione | |
| pose, zero pose | posa, posa zero | home pose: posa home |
| gait | andatura | step response: risposta al gradino |
| physics | fisica | under physics: con la fisica simulata; engine: motore fisico |
| ratings | valori nominali | torque: coppia; stall torque: coppia a velocità nulla; control rate: frequenza di controllo |
| library, object | libreria, oggetto | object library: libreria di oggetti |
| part, parts catalog | componente, catalogo dei componenti | model number: codice di modello. An object's moving part (drawer, door): parte |
| piece (block, disc, ring, hull) | pezzo (blocco, disco, anello, inviluppo) | convex hull: inviluppo convesso |
| layer, prim, property, schema, API schema | layer, prim (f.), proprietà, schema (pl. schemi), schema API | single-apply kept: schema API single-apply; default prim: prim predefinita |
| namespace, metadata, relationship, scope | namespace, metadati, relazione, scope | fallback, purpose, kind, uniform, over kept as in USD |
| exchange folder | cartella di scambio | pull, push: il pull, il push; fingerprint: impronta |
| shipped | fornito con dreem | shipped data: dati forniti con dreem |
| release | versione | release notes: note di rilascio; plain archive: archivio generico |
| roll, pitch, yaw | rollio, beccheggio, imbardata | |

## Labels

Labels stay in English, plain, inside the Italian sentence: "attiva Table
Scene", "in Settings, Storage" (the English comma is kept), "la scheda
Teleop", "il pannello Robot". Views: "la vista X-ray", "la vista Network",
"la dreem view"; the list is X-ray, Solid, Stick, Skeleton, Network,
Stick and Skeleton are capitalised as dreem's view menu writes them. The headset menu items
stay in English, as the headset's own button labels. Messages and labels quoted
in full stay in English inside “…”.

## Punctuation and style

- Quotation marks “…”, typographic apostrophe ’ (code is left as written).
- No en or em dashes (the check rejects them); commas, colons or semicolons instead.
- Decimal comma in prose numbers (−0,22); versions, part numbers and code as written.
- "256 × 256 pixel" for sizes; "da 500 Hz a 4 kHz" for ranges.
- Blender's own Italian terms: vista 3D, barra laterale, collezione, empty, imparentato, cursore 3D.
- macOS's Applications folder is named as Italian macOS shows it: Applicazioni.

## Choices a native speaker should check

- **link** kept in English, as Italian ROS and URDF users say it.
- **filo** for wire, to keep "cavo" for the tendon-like cable.
- **guscio** for shell; "carenatura" is the alternative.
- **sistema di riferimento** rather than the textbook "terna".
