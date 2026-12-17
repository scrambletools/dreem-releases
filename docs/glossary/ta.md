# Tamil (ta) term choices

How `site/i18n/ta.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** நீங்கள் / உங்கள், as triib's Tamil does. Instructions
are bare imperatives (திற, அழுத்து, கிளிக் செய், இழு, தேர்ந்தெடு, இயக்கு, அமை).
dreem stays in lower case even at the start of a sentence.

| English | Rendering | Note |
|---|---|---|
| robot | ரோபோ | |
| robot file, robot folder | ரோபோ கோப்பு, ரோபோ கோப்புறை | |
| robots folder | robots கோப்புறை | Kept apart from ரோபோ கோப்புறை. |
| link | link | The kinematics term, in Latin script. Never இணைப்பு, which is the network link. |
| joint | joint | revolute, continuous, prismatic, fixed stay Latin; a turning or sliding joint is சுழலும் / சறுக்கும் joint. |
| actuator; rotary, linear | actuator; சுழல், நேரியல் | |
| housing | உறை | Kept apart from the shell. |
| motor, sensor | மோட்டார், சென்சார் | |
| shell | வெளிக்கூடு | வெளிக்கூட்டு object for a shell object; Blender's objects stay "objects". |
| pushrod, rod, crank, crank pin, ball joint, linkage | Latin as written | Mechanical terms practitioners write in English. திருகு for the screw. |
| cable, pulley, spool | cable, கப்பி, spool | cable only for the tendon; pull-pull cable and cable drive stay Latin. |
| network; network link | நெட்வொர்க்; நெட்வொர்க் இணைப்பு, tsLAN இணைப்பு | நெட்வொர்க் node for a node. |
| endpoint module, zone switch | Latin as written | |
| compute; onboard computer | முதன்மைக் கணினி; ரோபோவில் உள்ள கணினி | |
| wire, bus | கம்பி, bus | bus கம்பிகள், உள்ளூர் bus. கம்பியமைப்பு for the wiring. |
| stream | stream | |
| frame | frame (network, simulation); ஆயச் சட்டகம் (coordinates); சட்டகம் (structure) | |
| fault, fault injection | கோளாறு, கோளாறு உட்செலுத்தல் | |
| safety group | பாதுகாப்புக் குழு | |
| soft stop, safe torque off | மென்மையான நிறுத்தம் (soft stop), safe torque off | re-arm is மீண்டும் arm செய். |
| teleoperation | தொலை இயக்கம் | Teleop only as the tab's label. |
| policy | policy | policy சர்வர்; the model server is மாடல் சர்வர். |
| vision-language-action model | vision-language-action மாடல் | |
| recording | பதிவு | |
| pose, zero pose, home pose | தோரணை, பூஜ்யத் தோரணை, தொடக்கத் தோரணை | |
| gait; motion | நடை; அசைவு | |
| physics; simulation | இயற்பியல்; உருவகப்படுத்தல் | சிமுலேட்டர் for the simulator. |
| library, object | பொருள் நூலகம், பொருள் | |
| part, parts catalog | பாகம், பாகப் பட்டியல் | மாடல் எண் for a model number; an object's moving part is also பாகம். |
| piece (of an object's shape) | துண்டு | convex துண்டுகள்; கட்டை, வட்டு, வளையம் for block, disc, ring. |
| material | மூலப்பொருள் (what it is made of); material (USD, render) | |
| layer, prim, property, schema, API schema, namespace, metadata | Latin as written | So are attribute, relationship, default prim, sublayer, scope, kind. |
| standard (schema, shape) | தரநிலை | |
| parent, child | தாய், சேய் | |
| exchange folder | பரிமாற்றக் கோப்புறை | |
| pull, push | pull, push | Used as nouns and with செய். |
| fingerprint, digest | fingerprint, digest | |
| shipped | dreem-உடன் வரும் | அசல் ரோபோ for the robot as shipped. |
| ratings, rated; torque; peak | மதிப்பீடுகள், மதிப்பிடப்படுகிறது; முறுக்குவிசை; உச்ச | |
| headset, controllers, hand tracking | ஹெட்செட், controllers, கை தடமறிதல் | |
| tour; release; extension | வழிகாட்டி; வெளியீடு; நீட்டிப்பு | |

## dreem's labels

Labels stay in English, as the glossary asks: Settings, Storage, Import,
Table Scene, the Objects tab, the Robot பலகம், Open robot, Other file….
A view keeps its label before காட்சி: X-ray காட்சி, Network காட்சி; the
view list reads X-ray, Solid, Stick, Skeleton. The headset menu items stay
in English, as the headset's own button labels. The settings tabs, which the
English names in lower case, are translated as ordinary words.
On-screen messages stay in English inside quotation marks.

## Punctuation and style

- A Latin-script word takes its case ending after a hyphen, the same after
  vowels and consonants: NVIDIA-இன், Iso-இல், Joint-ஐ, schema-உம்.
- Latin plurals stay English: joints, links, actuators.
- Lists are joined by commas, without மற்றும், or closed with ஆகியவை.
- Quotation marks “ ”. No dashes; a comma, colon or semicolon instead.
- A Latin term that starts a sentence is capitalised, except dreem.
- Units follow the figure in Latin script (22 cm, N m); "meters" in
  descriptions is மீட்டரில், "radians" ரேடியனில்.
