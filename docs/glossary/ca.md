# Catalan (ca) term choices

How `site/i18n/ca.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** *vós*, as triib's Catalan does: «Feu clic», «Obriu»,
«Premeu», «la vostra carpeta de robots». Button-like links use the second
person singular imperative, as Softcatalà does for buttons: «Baixa {v}»,
«Fes la visita guiada». dreem takes no article and stays lower case at the
start of a sentence: «dreem inclou…». Nav: «Funcions», «Baixada», «Visita
guiada», «Especificacions», «Versions».

| English | Rendering | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | fitxer de robot, carpeta de robot | |
| robots folder | carpeta de robots | Kept apart from «carpeta de robot». |
| link | baula (f.) | The kinematics term; «baula arrel», «baula mare», «baula filla». Never «enllaç». |
| joint | articulació | |
| revolute, continuous, prismatic, fixed | de revolució, contínua, prismàtica, fixa | Values inside `<code>` stay English. |
| actuator; rotary, linear | actuador; rotatiu, lineal | |
| housing | allotjament | Kept apart from «carcassa». |
| motor | motor | The physics engine row is «Motor». |
| sensor | sensor | «les IMU», invariable. |
| shell | carcassa | «objecte de carcassa» for a shell object. |
| pushrod, rod; crank; crank pin; screw | biela; manovella; passador de la manovella; fus | «biela accionada per fus»; a linear actuator's rod is «tija». |
| ball joint | ròtula | |
| linkage | mecanisme articulat | |
| cable, pulley, spool | cable de transmissió, politja, rodet | «cable de doble tracció» for pull-pull, «transmissió per cable» for a cable drive. |
| network | xarxa | «la xarxa tsLAN que porta a bord». |
| network link | enllaç de xarxa, enllaç tsLAN | |
| endpoint module; endpoint | mòdul endpoint; endpoint (m.) | |
| zone switch, switch | commutador de zona, commutador | As triib's «commutador». |
| compute | ordinador principal | «ordinador de bord» for an onboard computer. |
| wire, wiring, bus | cable, cablejat, bus (busos) | «cable de bus» for a bus wire. |
| stream | flux (m.), fluxos | As triib. |
| frame | trama (network); sistema de referència (coordinates) | The robot's frame seen through the shell is «estructura»; a simulation or recording frame is «fotograma». |
| fault, fault injection | fallada, injecció de fallades | «provocar una fallada», «entra en fallada»; re-arm is «tornar a armar». |
| safety group | grup de seguretat | |
| soft stop, safe torque off | aturada suau, desconnexió segura del parell | |
| teleoperation, teleop | teleoperació | «Teleop» only as the tab's label. |
| policy | política | «control per política», «servidor de polítiques». |
| vision-language-action model | model de visió-llenguatge-acció | |
| recording | enregistrament | |
| pose, zero pose, home pose | postura, postura zero, postura inicial | |
| gait | marxa | |
| physics | física | «amb física simulada» for under physics. |
| library, object | biblioteca, objecte | |
| part, parts catalog | component, catàleg de components | An object's moving part is «part» («parts mòbils»). |
| piece | peça | «peces convexes». |
| layer, prim, property, schema, API schema, namespace, metadata | capa, prim (m.), propietat, esquema, esquema d’API, espai de noms, metadades | «esquema d’API d’aplicació única». «scope», «kind», «purpose», «uniform», «over», «token» and «hash» kept. |
| attribute, relationship, default prim, sublayer | atribut, relació, prim per defecte, subcapa | |
| fallback | valor per defecte | Table header «Per defecte». |
| exchange folder | carpeta d’intercanvi | |
| pull, push | pull, push (m.) as nouns; extreure, retornar as verbs | Heading «Pull i push». |
| fingerprint, digest | empremta, resum | |
| shipped | que inclou dreem; inclòs | «tal com ve» for as shipped. |
| rating, rated | valors nominals | |
| torque; peak | parell; màxim | «parell o força màxims». |
| roll, pitch, yaw | balanceig, capcineig, guinyada | |
| headset | casc VR, casc | Controllers «comandaments», stick «palanca», trigger «gallet», grip «botó lateral». |
| tour | visita guiada | As triib. |
| release, release notes | versió, notes de la versió | |

## dreem's labels

Labels stay in English: «Settings, Storage», «premeu Import», «la pestanya
Objects», «el tauler Robot» (panel is «tauler», as in triib). A view keeps
its label after «vista»: «la vista X-ray»; the Blender view is «la dreem
view». The headset menu items stay in English, as the headset's own button
labels. Quoted on-screen messages stay in English.

## Punctuation and style

- Typographic apostrophe ’; « » quotes, full stop after the closing mark.
- Names beginning with s plus a consonant take the apostrophe (IEC, *s
  líquida*): «l’Scramble Reference Robot», «d’Scramble Tools». Also
  «l’Unitree G1», «l’Xform». NVIDIA's server is «NVIDIA GR00T».
- Decimal comma in prose (−0,22); «Desembre del 2026». Sentence case
  for headings, no dashes. Plural type names stay invariable: «els Xform».
