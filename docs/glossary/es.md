# Spanish (es) term choices

How `site/i18n/es.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** «tú», as triib's Spanish does, with imperatives in that
form («Abre», «Haz clic», «Pulsa», «Arrastra»). Spain Spanish: «ordenador»,
«archivo», «vídeo». dreem takes no article: «dreem incluye…», with the name
in lower case even at the start of a sentence.

| English | Rendering | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | archivo de robot, carpeta de robot | |
| robots folder | carpeta de robots | Kept apart from «carpeta de robot». |
| link | eslabón | The kinematics term. Never «enlace», which is the network link. |
| joint | articulación | Also for hand-tracking joints. |
| revolute, continuous, prismatic, fixed | de revolución, continua, prismática, fija | Values inside `<code>` stay English. |
| actuator; rotary, linear | actuador; rotativo, lineal | |
| housing | alojamiento | Kept apart from «carcasa», the shell. |
| motor | motor | The physics engine is «motor de física». |
| sensor | sensor | IMU is feminine and invariable: «la IMU», «IMU». |
| shell | carcasa | «objeto de carcasa» for a shell object. |
| pushrod, rod; crank; crank pin; screw | biela; manivela; pasador de manivela; husillo | «biela accionada por husillo»; a linear actuator's own rod is «vástago». |
| ball joint | rótula | |
| linkage | mecanismo articulado | |
| cable, pulley, spool | cable de transmisión, polea, carrete | «cable de doble tracción» for pull-pull, «transmisión por cable» for a cable drive. Plain «cable» only where the sentence is clearly mechanical. |
| network | red | «la red tsLAN que lleva a bordo» for on-body. |
| network link | enlace de red, enlace tsLAN | |
| endpoint module; endpoint | módulo endpoint; endpoint (m.) | «un endpoint tsLAN propio». |
| zone switch | switch de zona (m.) | |
| compute (node) | ordenador principal | «ordenador de a bordo» for an onboard computer. |
| wire, bus | cable, bus | «cable de bus» for a bus wire. |
| stream | flujo | As in triib. |
| frame | trama (network); sistema de referencia (coordinates) | The robot's physical frame is «estructura»; a simulation or recording frame is «fotograma». |
| fault, fault injection | fallo, inyección de fallos | «entra en fallo», «provocar un fallo». |
| safety group | grupo de seguridad | |
| soft stop, safe torque off | parada suave, desconexión segura del par | |
| teleoperation, teleop | teleoperación | «Teleop» only as the tab's label. |
| policy | política | «control por política», «servidor de políticas». |
| vision-language-action model | modelo de visión-lenguaje-acción | |
| recording | grabación | |
| pose, zero pose, home pose | pose, pose cero, pose inicial | «mantener la posición inicial» for the holding-home pattern. |
| gait | marcha | |
| physics | física | «con física simulada» for under physics. |
| library, object | biblioteca, objeto | |
| part, parts catalog | componente, catálogo de componentes | «número de modelo» for model number. An object's moving part is «parte» («partes móviles»). |
| piece (of an object's shape) | pieza | «piezas convexas». |
| layer, prim, property, schema, API schema, namespace, metadata | capa, prim (m.), propiedad, esquema, esquema de API, espacio de nombres, metadatos | «esquema de API de aplicación única»; «scope», «kind», «purpose», «uniform», «over» kept as USD writes them. |
| attribute, relationship, default prim, sublayer | atributo, relación, prim predeterminado, subcapa | |
| fallback | valor por defecto | Table header «Por defecto». |
| exchange folder | carpeta de intercambio | |
| pull, push (exchange) | pull, push (m.) as nouns; extraer, devolver as verbs | Heading «Pull y push». |
| fingerprint, digest | huella, hash | |
| shipped (robot, object, data) | incluido; que viene con dreem | «el robot original» for the robot as shipped. |
| rating, rated | valores nominales | «dentro de los valores nominales de las articulaciones». |
| torque; peak | par; de pico | «par o fuerza de pico». |
| roll, pitch, yaw | alabeo, cabeceo, guiñada | |
| headset | visor; visor VR | VR stays VR. Controllers «mandos», stick «joystick». |
| tour; release | recorrido; versión | «Haz el recorrido», «Notas de la versión». |

## dreem's labels

Labels stay in English, as the glossary asks: «Settings, Storage», «pulsa
Import», «activa Table Scene», «la pestaña Objects», «el panel Robot», «el
botón dreem view». A view keeps its label after «vista»: «la vista X-ray»,
«la vista Network»; the Blender view is «la dreem view». The headset menu
items stay in English, as the headset's own button labels. The settings tabs,
which the English names in lower case, are translated as ordinary words. On-screen messages and labels quoted in alt texts stay in
English, such as «left_knee_joint: turns about Y, -10° to 145°, at 52°».

## Punctuation and style

- Quotation marks « », period after the closing mark.
- Decimal comma in prose (−0,22); numbers in untranslated table cells stay
  as written.
- «u» before 11 («Windows 10 u 11»). Sentence case for headings, no dashes.
- Plural type names stay invariable: «los Xform», «24 Cube».
