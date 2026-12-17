# French (fr) term choices

How `site/i18n/fr.json` renders the terms in `docs/GLOSSARY.md`.

**Address:** *vous*, with imperatives for instructions (« Cliquez sur Import »).
Site links and buttons use the infinitive (« Télécharger »); headings are noun
phrases or infinitives (« Ouvrir un robot »).

| English | French | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | fichier de robot, dossier de robot | |
| robots folder | dossier des robots | Plural *des* keeps it apart from *dossier de robot*. |
| link | segment (m.) | Not « lien » (hyperlink) nor « liaison » (network link). Root link: segment racine. |
| joint | articulation (f.) | Ball joint: rotule. |
| revolute, prismatic | rotoïde, prismatique | Continuous, fixed: continue, fixe. |
| actuator | actionneur | Rotary, linear: rotatif, linéaire. Housing: carter. |
| motor | moteur | Physics engine: moteur physique. |
| sensor | capteur | IMU kept: « l’IMU », « les IMU ». |
| shell | coque (f.) | Shell object: objet de coque. |
| pushrod, crank, linkage | bielle, manivelle, tringlerie | Crank and rod: système bielle-manivelle. Crank pin: maneton. Screw-driven rod: bielle à vis. |
| cable, pulley | câble, poulie | Spool: tambour. Pull-pull cable: câble pull-pull. Cable drive: transmission par câble. |
| network | réseau | On-body network: réseau embarqué. Zonal layout: architecture zonale. |
| network link | liaison réseau | tsLAN link: liaison tsLAN. |
| endpoint module, zone switch, compute | module de terminaison, commutateur de zone, calculateur | Endpoint: point de terminaison. Network node: nœud réseau. Onboard computer: ordinateur embarqué. |
| wire, bus | fil, bus | Wiring: câblage. Bus wire: fil de bus. Physical layer: couche physique. Wireframe (Blender): fil de fer. |
| stream | flux (m., invariable) | |
| frame | trame (network), repère (geometry) | A robot's structural frame: structure. A simulation or recording frame: image. |
| fault, fault injection | défaut, injection de défauts | To fault: mettre en défaut; a joint « passe en défaut ». |
| safety group | groupe de sécurité | Soft stop: arrêt progressif. Safe torque off: suppression sûre du couple (IEC 61800-5-2 wording). |
| teleoperation | téléopération | The labels Teleop and Teleoperation stay in English. |
| policy | politique | Policy control (feature): pilotage par une politique. |
| vision-language-action model | modèle vision-langage-action | |
| recording | enregistrement | Built-in motion patterns: mouvements prédéfinis. |
| pose, zero pose | pose, pose zéro | Home pose: pose de repos. |
| gait | allure de marche | Reach and wave: mouvement d’atteinte et de salut. Step response: réponse indicielle. |
| physics | physique | "Under physics": simulé physiquement, soumis à la physique. |
| library, object | bibliothèque, objet | Object library: bibliothèque d’objets. |
| part, parts catalog | composant, catalogue de composants | Part or model number: référence. An object's moving part (drawer, door): partie mobile. |
| layer, prim, property, schema, API schema, namespace, metadata | couche, prim (f.), propriété, schéma, schéma d’API, espace de noms, métadonnées | Single-apply: à application unique. Attribute: attribut. Relationship: relation. Sublayer: sous-couche. Fallback: valeur de repli. Scope, kind, purpose, token kept. |
| exchange folder | dossier d’échange | Pull, push as nouns: « un pull », « un push »; as verbs: extraire, réintégrer. Fingerprint: empreinte; digest: condensé. |
| shipped (robot, object) | fourni avec dreem, robot fourni | Shipped data: données fournies. |

Other recurring words: rating, valeur nominale; control rate, fréquence de
commande; piece (of an object's shape), pièce; block, disc, ring, hull (piece
kinds), pavé, disque, anneau, enveloppe (convexe); density, masse volumique;
friction, frottement; mug, tasse; pitcher, pichet; headset, casque (VR);
controllers, manettes; optional, facultatif.

## Labels and names

- dreem's labels stay in English, used as names: « la vue X-ray »,
  « la vue Network », « la dreem view », « le panneau Robot », « cliquez sur
  Save robot ». Views keep the app's case: X-ray, Solid, Stick,
  Skeleton, Network, Iso, Front, Side, Top.
- "Settings, Storage" becomes « Settings, onglet Storage » or « l’onglet
  Storage de Settings ».
- Messages the app prints are quoted in English inside « ».
- The headset menu items stay in English, as the headset's own button
  labels (Pause, View, Limiter…).
- « l’Unitree G1 » (elided), « la Scrambox ». "Inspire hands": mains Inspire.

## Typography

- No-break space (U+00A0) before `:` and inside « »; narrow no-break space
  (U+202F) before `;`, `?`, `!` and `%`; no-break space between a number and
  Hz, kHz, cm, mm or Mo.
- Typographic apostrophe ’ everywhere outside `<code>`.
- Decimal comma in prose (−0,22); version and part numbers stay as written
  (Ubuntu 24.04, N7520-22.5). Megabytes: Mo.
- System requirements: « ou version ultérieure ». No en or em dashes.

## Choices a native speaker should check

- **link → segment**, rather than « corps » (reads as *body*) or « lien ».
- **shell → coque** (« carénage » the alternative); **linkage → tringlerie**,
  though the `Linkages` scope also holds cable drives.
- **endpoint module → module de terminaison**; **pull, push** as loanwords.
