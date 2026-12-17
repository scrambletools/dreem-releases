# Romanian (ro) term choices

How `site/i18n/ro.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** *tu*, as triib's Romanian does, with imperatives in that form
(„Deschide”, „Dă clic”, „Apasă”, „Trage”, „Activează”). The navigation follows triib.run
(„Funcții”, „Descărcare”, „Tur”, „Specificații”). dreem stays in lower case, even at the
start of a sentence. Its genitive is „lui dreem” („codul sursă al lui dreem”), or apposition
(„pagina dreem”).

| English | Rendering | Note |
|---|---|---|
| robot; robot file, robot folder | robot, roboți; fișier de robot, folder de robot | „folder”, not „dosar”. |
| robots folder | folderul de roboți | Kept apart from „folder de robot”. |
| link | segment, segmente | Root, parent, child link: segment rădăcină, părinte, copil. Never „legătură”, the network link. A polyline's segments are „segmente de dreaptă”. |
| joint | articulație | |
| revolute, continuous, prismatic, fixed | de rotație, continuă, prismatică, fixă | Values inside `<code>` stay English. |
| actuator; rotary, linear | actuator, actuatoare; rotativ, liniar | |
| housing | corp (corpul actuatorului) | Kept apart from „carcasă”. Sensor bodies are also „corpuri”. |
| motor; sensor | motor, motoare; senzor | The physics engine is „motor de fizică”. „IMU-ul”, „IMU-uri”. |
| shell | carcasă | „obiect de carcasă” for a shell object. |
| pushrod, rod; crank; crank pin; screw; ball joint | bielă; manivelă; bolțul manivelei; șurub; rotulă | A linear actuator's own rod is „tijă”. „rotulă” keeps the ball joint apart from „articulație”. |
| linkage | mecanism articulat | |
| cable, pulley, spool | cablu, scripete, tambur | Pull-pull: „cablu cu dublă tracțiune”; cable drive: „transmisie prin cablu”. |
| network; network link | rețea; legătură de rețea, legătură tsLAN | On-body: „de la bordul robotului”. |
| endpoint module; endpoint | modul endpoint; endpoint (n.), endpointul | |
| zone switch | switch de zonă, switch-uri de zonă | |
| compute | calculatorul principal | An onboard computer is „calculator de bord”. |
| wire, wiring, bus | fir, cablaj, magistrală | „fir de magistrală” for a bus wire; physical layer „nivel fizic”. |
| stream | flux | As in triib. |
| frame | cadru (network, simulation); sistem de referință (coordinates) | The structure seen in X-ray is „structura”. |
| fault, fault injection | defect, injectare de defecte | „intră în defect”, „provoci un defect”. |
| safety group; soft stop, safe torque off | grup de siguranță; oprire lină, oprire sigură a cuplului | Locomotion group: „grup de locomoție”. |
| teleoperation | teleoperare | „Teleop” only as the tab's label. |
| policy | politică, politici | „control prin politică”, „server de politici”. |
| vision-language-action model | model viziune-limbaj-acțiune | |
| pose, zero pose, home pose | postură, postura zero, postura inițială | |
| recording; gait; motion pattern | înregistrare; mers; tipar de mișcare | |
| physics; library, object | fizică; bibliotecă, obiect | „cu fizică simulată” for under physics. |
| part, parts catalog | componentă, catalogul de componente | „număr de model” for model number. A body's physical parts are „părți”; an object's moving part is „parte” („părți mobile”). |
| piece; hull | piesă; înfășurătoare (convexă) | „piese convexe”. |
| layer, sublayer | strat, substrat | |
| prim | prim, prim-ul, prim-uri | Hyphenated so „prim-ul” is not read as „primul”. |
| property, attribute, relationship, namespace, metadata | proprietate, atribut, relație, spațiu de nume, metadate | |
| schema, API schema | schemă, schemă API | „schemă API cu aplicare unică” for single-apply. |
| fallback | valoare implicită | Table header „Implicit”. |
| scope, kind, purpose, uniform, over | as USD writes them | „scope-ul Joints”, „specificatori over”. |
| exchange folder | folder de schimb | |
| pull, push | extrage, scrie înapoi (verbs); pull, push (n.) | „un push”, „următorul push”; heading „Pull și push”. |
| fingerprint, digest | amprentă, hash | |
| shipped | inclus în dreem, care vine cu dreem | „robotul așa cum vine cu dreem” for the robot as shipped; „datele incluse”. |
| rating, rated | valori nominale | „în limitele valorilor nominale ale articulațiilor”. |
| torque; peak | cuplu; de vârf | Torque at rest „cuplu la turație zero”; „caracteristica cuplu-turație”. |
| roll, pitch, yaw | ruliu, tangaj, girație | |
| headset | cască VR, cască | Controllers „controlere”, trigger „trăgaci”, stick „stick”. |
| view; tab; panel | vizualizare; filă; panou | „fila Teleop”, „panoul Robot”, „panoul lateral”. |
| mesh; empty (Blender); gripper | mesh, mesh-ul, mesh-uri; empty; gripper, grippere | |
| tour; release; release notes | tur; versiune; note de versiune | „Vezi turul”; nav „Versiuni”. |
| amber, teal | chihlimbariu, turcoaz | |

## dreem's labels

Kept in English, as the glossary asks: „Settings, Storage”, „apasă Import”, „activează Table
Scene”, „fila Objects”, „panoul Robot”, „butonul dreem view”. A view keeps its label after
„vizualizarea”: „vizualizarea X-ray”, „vizualizarea Network”; the Blender view is plain „dreem
view” („în dreem view”). Iso, Front, Side and Top stay capitalised. The headset menu items
stay in English, as the headset's own button labels. On-screen messages and labels quoted in alt texts stay
English, as do „dreem robots” (the extension), Blender's „3D Viewport” and „Applications”.

## Punctuation and style

- Quotation marks „ ”; ș and ț with the comma below. Decimal comma in prose (−0,22).
- Counts take „de” from 20 on („29 de actuatoare”, „12 actuatoare”).
- Sentence case for headings; month names in lower case („decembrie 2026”).
- No en or em dashes; the check refuses them. Hyphenated compounds are fine.
- Loanwords take a hyphen before endings when not spelled as pronounced („switch-uri”,
  „mesh-ul”, „scope-ul”), otherwise none („endpointul”, „slugul”).
- Type names stay invariable: „24 de Cube”, „prim-urile Xform”.
