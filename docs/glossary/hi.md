# Hindi (hi) term choices

How `site/i18n/hi.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** आप, as on triib.run, with polite imperatives (खोलें,
चुनें, दबाएँ, क्लिक करें). dreem is masculine (dreem करता है).

Terms of art that robotics engineers in India say in English stay in Latin
script, in their English singular or plural, with Hindi grammar around them
(हर joint, links का स्केल). Sentence-initial Latin terms are capitalised.
Ordinary words are Hindi or the Devanagari loanword Hindi software already
uses (रोबोट, मोटर, सेंसर, फ़ाइल, फ़ोल्डर, नेटवर्क, इंस्टॉल).

| English | Rendering | Note |
|---|---|---|
| robot | रोबोट | Humanoid ह्यूमनॉइड, quadruped चार पैरों वाला, arm रोबोटिक आर्म. |
| robot file, robot folder | रोबोट फ़ाइल, रोबोट फ़ोल्डर | |
| robots folder | robots फ़ोल्डर | Named after the folder on disk, so it stays apart from रोबोट फ़ोल्डर. |
| link | link (m.) | Never लिंक, which is kept for network links. |
| joint | joint (m.) | Also for hand-tracking joints. |
| revolute, continuous, prismatic, fixed | same, in Latin | "A joint that turns / slides": घूमने वाला / खिसकने वाला joint. |
| actuator; rotary, linear | actuator (m.); rotary, linear | |
| housing | housing | Kept apart from खोल (shell). |
| motor | मोटर (f.) | |
| sensor | सेंसर | Camera कैमरा, depth camera depth कैमरा. |
| shell, shell object | खोल, खोल object | |
| pushrod, rod; crank, crank pin; ball joint; screw | pushrod, rod (f.); crank, crank pin; ball joint; screw | |
| linkage | linkage | |
| cable (tendon), pulley, spool | cable (f.), pulley (f.), spool | Electrical cable in a simile or for a wire is केबल. |
| network, on-body | नेटवर्क, रोबोट के शरीर पर लगा | |
| network link | नेटवर्क लिंक, tsLAN लिंक | |
| endpoint module, zone switch, compute | endpoint module, zone switch, मुख्य कंप्यूटर | Network node: नेटवर्क node. |
| wire, bus | तार, bus (f.) | Local bus: local bus. Physical layer stays English. |
| stream | stream (f.) | As in triib. |
| frame | frame | Network and coordinate frames both stay frame; the robot's structure seen in X-ray is ढाँचा. |
| fault, fault injection | fault, fault injection | fault डालना; fault में रहना. |
| soft stop, safe torque off, re-arm | same, in Latin | |
| safety group | सुरक्षा समूह | Locomotion group: locomotion समूह. |
| teleoperation, teleop | teleoperation | Teleop only as the tab's label. Headset हेडसेट, controller कंट्रोलर. |
| policy | policy (f.) | Heading "Policy control": Policy से नियंत्रण. Action chunk: actions का chunk. |
| vision-language-action model | vision-language-action मॉडल | Model server: मॉडल सर्वर. |
| recording | रिकॉर्डिंग (f.) | |
| pose, zero pose, home pose | pose, zero pose, home pose | |
| gait | gait | |
| motion; speed; velocity | हरकत; गति; velocity (joint field) | हरकत मेन्यू for the motion menu. |
| physics | भौतिकी | "Under physics": भौतिकी सिमुलेशन में. |
| library, object | लाइब्रेरी, वस्तु | Blender and OBJ objects stay object. |
| part, parts catalog, model number | पुर्ज़ा, पुर्ज़ों का कैटलॉग, मॉडल नंबर | A general or moving part of a robot or object: हिस्सा. |
| rating; torque; peak | रेटिंग; टॉर्क; अधिकतम | |
| what it's made of; material | सामग्री; material | material is the USD or shader material. |
| piece; block, disc, ring, hull | टुकड़ा; ब्लॉक, डिस्क, रिंग, hull | convex hull stays Latin. |
| layer, sublayer, prim, property, attribute, relationship, schema, API schema, namespace, metadata, fallback | same, in Latin | Table headers: Property, प्रकार, Fallback, विवरण. |
| exchange folder; pull, push | exchange फ़ोल्डर; pull, push करना | |
| fingerprint, digest, slug | same, in Latin | |
| shipped | dreem के साथ आने वाला | As shipped: dreem के साथ आया मूल रोबोट. Shipped data: साथ आने वाला डेटा. |
| view; scene | व्यू; दृश्य | Table scene: मेज़ वाला दृश्य. Blender's scene stays scene. |
| tour, specs, release | परिचय, विनिर्देश, रिलीज़ | As on triib.run. |

## dreem's labels

Labels stay in English as the glossary lists them, with Hindi around them:
X-ray व्यू, Network व्यू, dreem view (the Blender button and view), Robot
पैनल, Settings, Storage में, Import दबाएँ, Settings के Objects टैब से. The
English lower-case view names in lists stay as the app writes them (X-ray,
Solid, Stick, Skeleton). The headset menu items stay in
English, as the headset's own button labels. On-screen messages and labels quoted in alt texts
stay in English inside “ ”.

## Punctuation and style

- Sentences end with the danda (।); table cells without a full stop in
  English get none. Colons, commas and question marks as in English.
- Quotation marks “ ”. Western digits, decimal point (−0.22).
- No dashes; the check refuses en and em dashes. The minus sign stays.
- `&nbsp;` before the last word of the hero line, as in English.
- Inspire hands: Inspire हाथों वाला Unitree G1, also where the English
  capitalises Hands. Dex1 grippers: Dex1 ग्रिपर वाला Unitree G1.
