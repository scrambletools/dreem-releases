# Turkish (tr) term choices

How `site/i18n/tr.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** siz, with formal imperatives (açın, seçin, tıklayın,
basın), including the hero and tour buttons ("Tura başlayın"). Short
aria-labels for media buttons use the bare imperative, as Turkish UI does
(Kaydı oynat, Kaydı duraklat). dreem stays in lower case at the start of a
sentence and takes suffixes after an apostrophe: dreem'in, dreem'e, dreem'i.

| English | Rendering | Note |
|---|---|---|
| robot | robot | |
| robot file, robot folder | robot dosyası, robot klasörü | |
| robots folder | robotlar klasörü | Kept apart from robot klasörü |
| link | uzuv | uzvu, uzva, uzvun; kök uzuv, ebeveyn uzuv, çocuk uzuv. "üst/alt uzuv" avoided (anatomical limbs) |
| limb | kol ve bacak | "uzuv" is reserved for link; grouped by limb: kol ve bacaklara göre |
| joint | eklem | ball joint: küresel mafsal |
| revolute, continuous, prismatic, fixed | döner, sürekli, prizmatik, sabit | turning joint: dönen eklem; sliding: kayan eklem |
| actuator | aktüatör | rotary: döner aktüatör; linear: doğrusal aktüatör |
| housing | muhafaza | gövde stays for body |
| motor | motor | engine (physics): fizik motoru |
| sensor | sensör | |
| shell | kabuk | kabuk nesnesi, kabuk mesh'leri |
| pushrod, crank, linkage | itme çubuğu, krank, mekanizma | rod: çubuk; crank pin: krank pimi; screw-driven rod: vidayla tahrik edilen çubuk |
| cable (tendon), pulley, spool | halat, kasnak, makara | pull-pull cable: çift yönlü çekme halatı; cable drive: halat tahriki. kablo is only for an electrical wire |
| network | ağ | on-body: gövde üzerindeki |
| network link | ağ linki | tsLAN linki; network engineers' word, as on triib.run |
| network node | ağ düğümü | |
| endpoint module, zone switch, compute | uç nokta modülü, bölge switch'i, ana bilgisayar | onboard computer: yerleşik bilgisayar |
| wire, bus | kablo, veri yolu | bus wires: veri yolu kabloları; local bus: yerel veri yolu; wiring: kablolama; wire cylinder: tel kafes silindir |
| stream | akış | |
| frame | çerçeve | Network and coordinate frame alike; simulation step: adım; video frame: kare; structural frame: şasi |
| fault, fault injection | arıza, arıza enjeksiyonu | fault a group: bir grupta arıza oluşturmak |
| safety group | güvenlik grubu | soft stop: yumuşak durdurma; safe torque off: güvenli tork kapatma; re-arm: yeniden kurmak |
| teleoperation | teleoperasyon | The Teleop tab and Teleoperation toggle stay English |
| policy | politika | Politika kontrolü for the feature; "Policy control" stays for the toggle |
| vision-language-action model | görme-dil-eylem modeli | action chunk: eylem öbeği |
| recording | kayıt | |
| pose, zero pose | poz, sıfır pozu | home pose: başlangıç pozu |
| gait | yürüyüş | |
| physics | fizik | under physics: fizik simülasyonu altında |
| library, object | kütüphane, nesne | |
| part, parts catalog | parça, parça kataloğu | A moving part of an object is also parça |
| piece (object shape) | katı parça | Kept apart from parça; convex pieces from a mesh: dışbükey parçalar |
| layer, prim, property, schema, API schema | katman, prim, özellik, şema, API şeması | single-apply: tek uygulamalı; prim suffixes: prim'i, prim'ler |
| attribute, relationship, namespace, metadata | öznitelik, ilişki, ad alanı, meta veri | fallback: varsayılan; default prim: varsayılan prim; sublayer: alt katman; scope: kapsam |
| exchange folder, exchange format | değişim klasörü, değişim biçimi | pull, push: çekme, itme |
| format | biçim | robot biçimi 2, biçim 1'de kalır |
| shipped (robot, object) | dreem ile gelen | shipped data: birlikte gelen veriler |
| rating | anma değeri | peak: tepe (tepe tork, tepe hız) |
| headset, controllers | VR gözlüğü, kumandalar | Not başlık, which also means heading |
| drive (a robot) | kumanda etmek | An actuator drives a joint: tahrik etmek |
| gripper, humanoid, quadruped, arm | tutucu, insansı robot, dört ayaklı robot, robot kol | "Inspire elleri olan", not "Inspire elli" (elli is also fifty) |
| mesh | mesh | Turkish ağ is taken by network |
| inspector | inceleyici | As on triib.run |

Kept in English as labels: X-ray, Solid, Stick, Skeleton, Network
(with görünümü after them), Iso, Front, Side, Top, dreem view, and every
label in the glossary's list, plus Robots (Settings tab), Clear & Re-Arm,
Live TSN Telemetry, Liquid in the Pitcher, Save, Selectable, Shell, dreem
Select, Add linear actuator, Shipped, Shipped with your changes, Yours. A
head noun takes the suffix instead of the label: Settings, Storage
bölümünde; Robot panelindeki; Import düğmesine basın. The joint labels in
the Blender pictures (left_knee_joint: turns about Y …) and the app's
error message on the formats page stay English, as the reader sees them.

## Punctuation and style

- Quotation marks “ ”. A semicolon often joins two clauses the English
  joins with "and" or "so"; no dashes.
- Decimal comma in prose (−0,22), suffixes after numbers and codes with an
  apostrophe (biçim 2'dir, X'e basın). Version numbers keep their points.
- Acronyms take suffixes as read with Turkish letter names (URDF'den,
  USD'ye, GPU'ya, IMU'lar).
- Headings are short noun phrases in sentence case (VR gözlüğüyle kumanda,
  Kayıt ve yeniden oynatma). Table cells stay terse: "metre", "radyan".
- Windows and macOS names that the system shows in Turkish are given in
  Turkish: Başlat menüsü, Uygulamalar.
