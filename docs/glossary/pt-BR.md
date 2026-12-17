# Brazilian Portuguese (pt-BR) term choices

How `site/i18n/pt-BR.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** «você», with imperatives in the form manuals use
(«Abra», «Clique», «Defina»). dreem takes the masculine article: «o dreem»,
«O dreem é gratuito» at the start of a sentence, with the name in lower case.

| English | Rendering | Note |
|---|---|---|
| robot | robô | |
| robot file, robot folder | arquivo de robô (arquivo do robô for a given one), pasta do robô | |
| robots folder | pasta de robôs | Kept apart from «pasta do robô». |
| link | elo (m.) | The Brazilian kinematics term, «elos e juntas». Never «link». |
| joint | junta | Human hand-tracking joints are «articulações». |
| revolute, continuous, prismatic, fixed | rotacional, contínua, prismática, fixa | |
| actuator; rotary, linear | atuador; rotativo, linear | |
| housing | carcaça | |
| motor | motor | The physics engine is «motor de física». |
| shell | carenagem | «objeto de carenagem» for a shell object. |
| pushrod, rod; crank; screw | biela; manivela; fuso | «biela acionada por fuso»; a linear actuator's own rod is «haste». |
| ball joint | rótula | Not «junta esférica», to keep «junta» for joints. |
| linkage | mecanismo articulado | |
| cable, pulley, spool | cabo, polia, carretel | «cabo pull-pull» for a pull-pull cable. |
| network | rede | «embarcada» for on-body. |
| network link | link de rede, link (m.) | Kept apart from «elo». |
| endpoint module | módulo de endpoint | «endpoint» alone for a device's tsLAN endpoint. |
| zone switch | switch de zona (m.) | |
| compute (node) | computador central | «computador de bordo» for an onboard computer. |
| wire, bus | fio, barramento | «fio de barramento» for a bus wire. |
| physical layer | camada física | |
| stream | fluxo | As in triib's pt-BR. |
| frame | quadro (network, simulation step); referencial (coordinates) | A robot's structure seen in X-ray is «estrutura». |
| fault, fault injection | falha, injeção de falhas | «provocar uma falha», «entrar em falha». |
| soft stop, safe torque off | parada suave, desligamento seguro de torque | |
| safety group | grupo de segurança | |
| rating(s) | valor(es) nominal(is) | «A capacidade de cada junta é dada por…» for «each joint is rated by». |
| teleoperation, teleop | teleoperação | |
| headset, VR headset | headset (m.), headset de VR | |
| policy | política | «Controle por política» for policy control. |
| vision-language-action model | modelo visão-linguagem-ação | |
| recording | gravação | |
| pose, zero pose, home pose | pose, pose zero, pose inicial | |
| gait | marcha | |
| physics | física | «com física simulada» for «under physics». |
| library, object | biblioteca, objeto | |
| part, parts catalog | peça, catálogo de peças | A component with a part number. |
| part (of an object: drawer, door) | parte, parte que se move | Kept apart from «peça». |
| piece (of an object's shape) | sólido | «sólidos convexos»; «fecho convexo» for hull. |
| layer, sublayer | camada, subcamada | |
| prim, schema, API schema, namespace, scope, fallback | prim, schema, API schema, namespace, scope, fallback (m.) | Kept in English; «API schema do tipo single-apply». |
| property, attribute, relationship, metadata | propriedade, atributo, relacionamento, metadados | |
| exchange folder | pasta de intercâmbio | |
| pull, push | pull, push (m.) | As nouns; in prose «puxar» and «devolver». |
| fingerprint | impressão digital | |
| shipped (robot, object, data) | que vem com o dreem | «original» where it is set against your changes. |
| release | versão | «Notas da versão», «página da versão». |
| view | vista | «a vista Network», «a vista X-ray». |
| roll, pitch, yaw | roll, pitch, yaw | Kept, as Brazilian robotics writing does. |

## Labels kept in English

dreem's and Blender's labels stay as written, with the article and noun
around them in Portuguese: «a vista Network», «o painel Robot», «a aba
Objects», «em Settings, Storage», «clique em Save robot», «a dreem view».
The headset menu items stay in English, as the headset's own button labels
(Pause, View, Limiter, Collisions, Calibrate, Show hands, Record, Help). On-screen messages quoted in the text stay in English.

## Punctuation and style

- Quotation marks “ ”. No dashes: commas, colons or full stops instead.
- Decimal comma in prose (−0,22); version numbers keep the point
  (Blender 5.2, glibc 2.39). Units after a space, as in English.
- Months in lower case inside a sentence; a table cell starts with a capital.
- Headings in sentence case. Table headers short: «Conteúdo» for Holds,
  «Representa» for Stands for.
- «dele», «dela» rather than «seu», «sua» where «seu» could read as the
  reader's.
