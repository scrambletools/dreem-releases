# Greek (el) term choices

How `site/i18n/el.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** the polite plural (εσείς), as Greek software manuals
and triib's Greek do: «Ανοίξτε», «Πατήστε», «Κάντε κλικ», «Σύρετε». dreem
is neuter and keeps its lower case: «το dreem», «του dreem». Other names
take the article of what they are: «το Scramble Reference Robot», «το
Unitree G1», «η Google», «η Scramble Tools», «το Blender», «το GR00T».

| English | Rendering | Note |
|---|---|---|
| robot | ρομπότ (το), invariable | |
| robot file, robot folder | αρχείο ρομπότ, φάκελος ρομπότ | |
| robots folder | φάκελος robots | Named after its default folder, `robots`, since «ρομπότ» does not inflect and «φάκελος ρομπότ» is the robot folder. |
| link | σύνδεσμος | Kinematics only. A network link is «ζεύξη». |
| joint | άρθρωση | Also ball joint: «σφαιρική άρθρωση». Root link «ριζικός σύνδεσμος», parent and child link «γονικός», «θυγατρικός». |
| revolute, continuous, prismatic, fixed | περιστροφική, συνεχής, πρισματική, σταθερή | Values inside `<code>` stay English. A turning or sliding joint: «άρθρωση που περιστρέφεται / ολισθαίνει». |
| actuator; rotary, linear | ενεργοποιητής; περιστροφικός, γραμμικός | |
| housing | περίβλημα | |
| motor | κινητήρας | |
| sensor | αισθητήρας | IMU stays: «οι IMU». |
| shell | κέλυφος (το, του κελύφους) | Shell object «αντικείμενο κελύφους». |
| pushrod, rod, crank, crank pin, screw | ωστική ράβδος, ράβδος, στρόφαλος, πείρος στροφάλου, κοχλίας | Screw-driven rod «κοχλιοκίνητη ράβδος». |
| linkage | αρθρωτός μηχανισμός | As in «αρθρωτός τετράπλευρος μηχανισμός». |
| cable, pulley, spool | συρματόσχοινο, τροχαλία, τύμπανο | Pull-pull cable «συρματόσχοινο διπλής έλξης»; cable drive «μετάδοση με συρματόσχοινο». Never «καλώδιο», which is a wire. |
| network | δίκτυο | On-body network «ενσωματωμένο δίκτυο». |
| network link | ζεύξη δικτύου, ζεύξη tsLAN | As in triib. |
| endpoint module, endpoint | μονάδα τελικού σημείου, τελικό σημείο | |
| zone switch, switch | μεταγωγέας ζώνης, μεταγωγέας | A UI toggle is «διακόπτης». |
| compute | κεντρικός υπολογιστής | Onboard computer «ενσωματωμένος υπολογιστής». |
| wire, bus | καλώδιο, δίαυλος | Bus wire «καλώδιο διαύλου», local bus «τοπικός δίαυλος». Physical layer «φυσικό επίπεδο». |
| stream | ροή | |
| frame | πλαίσιο (network); σύστημα συντεταγμένων (geometry) | Simulation or recording frame «καρέ»; the robot's physical frame «σκελετός». |
| fault, fault injection | σφάλμα, έγχυση σφαλμάτων | «προκαλώ σφάλμα», «περνά σε σφάλμα». |
| safety group | ομάδα ασφαλείας | Locomotion group «ομάδα μετακίνησης». |
| soft stop, safe torque off | ομαλή ακινητοποίηση, ασφαλής απενεργοποίηση ροπής | «στάση» is kept for pose. Re-arm «επανενεργοποίηση». |
| teleoperation, teleop | τηλεχειρισμός | «Teleop» only as the tab's label. |
| policy | πολιτική | Policy control «έλεγχος με πολιτική». |
| vision-language-action model | μοντέλο όρασης-γλώσσας-δράσης | |
| recording | εγγραφή | |
| pose, zero pose, home pose | στάση, μηδενική στάση, αρχική στάση | |
| gait | βηματισμός | |
| physics | φυσική | Under physics «με προσομοίωση φυσικής»; engine «μηχανή». |
| library, object | βιβλιοθήκη, αντικείμενο | |
| part, parts catalog | εξάρτημα, κατάλογος εξαρτημάτων | Generic body parts «μέρη»; an object's moving parts «κινούμενα μέρη». Model number «αριθμός μοντέλου». |
| piece (of an object's shape) | τεμάχιο | Shape is «γεωμετρία», since «σχήμα» is schema. Block, disc, ring, hull: «κυβοειδές, δίσκος, δακτύλιος, κυρτό περίβλημα». |
| layer, prim, sublayer | layer, prim, sublayer (το), invariable | Kept as USD writes them, like drive, scope, kind, purpose, over, uniform, token, slug, hash. |
| property, attribute, relationship | ιδιότητα, χαρακτηριστικό, σχέση | |
| schema, API schema | σχήμα, σχήμα API | Single-apply «μονής εφαρμογής». |
| namespace, metadata | χώρος ονομάτων, μεταδεδομένα | Default prim «προεπιλεγμένο prim»; fallback «προεπιλογή»; reference «αναφορά». |
| exchange folder | φάκελος ανταλλαγής | `pull`, `push` stay as nouns («ένα push»); the verbs are «εξάγω» and «γράφω πίσω». Fingerprint «αποτύπωμα», report «αναφορά». |
| shipped | που συνοδεύει το dreem; παρεχόμενο | The short form in tables and dense prose. Settings, Storage values stay English. |
| rating, rated | ονομαστικά όρια, ονομαστικές τιμές | Peak «αιχμής». |
| roll, pitch, yaw | roll, pitch, yaw | Kept, as robotics writing in Greek often does. |
| mesh | πλέγμα | The prim type `Mesh` stays. |
| headset; gripper | headset (το), invariable; αρπάγη | Controllers «χειριστήρια», trigger «σκανδάλη», grip «λαβή», stick «μοχλός». |
| view | προβολή | «η προβολή X-ray», «η προβολή Network»; the Blender view is «η dreem view». |
| tour, release, licence | περιήγηση, έκδοση, άδεια χρήσης | |

## dreem's labels

Labels stay in English, with the neuter article: «το Settings, Storage»,
«πατήστε Import», «το Table Scene», «η καρτέλα Objects», «το πάνελ Robot».
View names keep the app's case: X-ray, Solid, Stick, Skeleton,
Network, and Iso, Front, Side, Top. The headset menu items stay
in English, as the headset's own button labels. On-screen
messages quoted in text and alt texts stay English, inside « ».

## Punctuation and style

- Quotation marks « », with the full stop after the closing mark.
- Ano teleia (·) wherever English has a semicolon, including the key lists
  on the formats page. A Latin «;» would read as a question mark.
- Decimal comma in prose (−0,22). No en or em dashes; hyphens only inside
  compounds such as «όρασης-γλώσσας-δράσης» and «ροπής-ταχύτητας».
- Sentence case for headings. Plural Latin type names stay invariable:
  «τα Xform», «24 Cube».
