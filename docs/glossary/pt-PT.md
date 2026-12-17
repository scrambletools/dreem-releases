# European Portuguese (pt-PT) term choices

How `site/i18n/pt-PT.json` renders the terms in `docs/GLOSSARY.md`. The text
follows the 1990 spelling agreement as used in Portugal (atuador, ação,
deteta, ótimo) and Portugal's own vocabulary: ficheiro, ecrã, rato, premir,
transferir, guardar, separador, binário (torque), contacto, câmara.

**Form of address:** the third person of Portuguese software manuals, with no
«você»: imperatives such as «Abra», «Clique em», «Prima», «Defina», and
«o seu», «a sua» for *your*. dreem takes the masculine article in lower
case: «o dreem», «O dreem é gratuito» at the start of a sentence.

| English | Rendering | Note |
|---|---|---|
| robot; robot file, robot folder | robô; ficheiro de robô (do robô for a given one), pasta de robô | |
| robots folder | pasta de robôs | Kept apart from «pasta de robô». |
| link | elo (m.) | Never «link», «ligação». |
| joint | junta | A human hand's tracked joints are «articulações». |
| revolute, continuous, prismatic, fixed | rotativa, contínua, prismática, fixa | |
| actuator; rotary, linear | atuador; rotativo, linear | |
| housing | carcaça | |
| motor, sensor | motor, sensor | The physics engine is «motor de física». |
| shell | carenagem | «objeto da carenagem» for a shell object. |
| pushrod, rod | biela | A linear actuator's own rod is «haste». |
| crank, crank pin, ball joint, linkage | manivela, pino da manivela, rótula, mecanismo articulado | |
| screw (screw-driven rod) | fuso (biela acionada por fuso) | |
| cable, pulley, spool | cabo, polia, carretel | «cabo pull-pull», as practitioners say. |
| network | rede | «de bordo» for on-body. |
| network link | ligação de rede, ligação tsLAN | Kept apart from «elo». |
| endpoint module | módulo de endpoint | «endpoint tsLAN próprio» for a device's own. |
| zone switch | switch de zona (m.) | |
| compute | computador central | «computador de bordo» for an onboard computer. |
| wire, bus | fio, barramento | «fio de barramento» for a bus wire. |
| stream | fluxo | |
| frame | trama (network); referencial (coordinates) | A simulation step is «passo»; the robot's structure is «estrutura». |
| fault, fault injection | falha, injeção de falhas | «provocar uma falha», «entra em falha». |
| safety group | grupo de segurança | |
| ratings | valores nominais | |
| torque | binário | Never «torque». |
| teleoperation, teleop | teleoperação | Teleop stays as the tab's label. |
| headset | headset (m.) | «headset VR»; controllers are «comandos». |
| policy | política | «controlo por política» for policy control. |
| vision-language-action model | modelo visão-linguagem-ação | |
| recording | gravação | Saving is «guardar», never «gravar». |
| pose, zero pose, home pose | pose, pose zero, pose inicial | |
| gait, physics | marcha, física | |
| library, object | biblioteca, objeto | |
| part, parts catalog | peça, catálogo de peças | Also an object's moving part: «peças móveis». |
| piece (solid piece of a shape) | parte | Kept apart from «peça»: a part is made of pieces. |
| hull | invólucro (convexo) | |
| layer, sublayer | camada, subcamada | |
| prim, property, attribute, relationship | prim (f.), propriedade, atributo, relação | |
| schema, API schema, namespace, scope | schema (m.), API schema, namespace, scope | Kept as in USD writing. |
| single-apply | de aplicação única | |
| metadata, default prim, fallback | metadados, prim predefinida, valor por omissão | Table header «Por omissão». |
| exchange folder | pasta de intercâmbio | |
| pull, push | pull, push (m.) | The commands' names; «extrai» and «devolve» as verbs. |
| fingerprint | impressão digital | |
| shipped | que vem com o dreem, fornecido | |
| roll, pitch, yaw | roll, pitch, yaw | Kept, as rpy. |
| download, release | transferir, versão | «Notas da versão». |

## Kept in English

dreem's labels as the app writes them: Settings, Storage; X-ray, Solid,
Stick, Skeleton, Network; Iso, Front, Side, Top; dreem view;
Selected, Show, Open robot and the rest. The surrounding words agree with
the implied Portuguese noun: «a vista Network», «a dreem view», «o painel
Robot», «o separador Objects». The headset menu items stay in
English, as the headset's own button labels. Messages dreem prints, and
labels in Blender pictures, are quoted in English inside « ».

## Punctuation and style

- Quotation marks « ». No en or em dashes. Decimal comma in prose
  (−0,22); version and part numbers as written.
- Month names in lower case, capitalised only at the start of a cell.
- Unit after a comma in schema tables becomes «, em metros».
- «opcionalmente <code>x</code>» for *optional* before a key.
