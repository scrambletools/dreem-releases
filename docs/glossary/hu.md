# Hungarian (hu) term choices

How `site/i18n/hu.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** formal, as in Hungarian software manuals and triib's
Hungarian: imperatives in the formal form («Nyissa meg», «Kattintson»,
«Válassza ki»), «Ön» only where a pronoun is needed («az Ön fejét»).
dreem takes the article and suffixes, in lower case even at the start of a
sentence after the article: «A dreem…», «a dreemmel», «a dreemhez».

| English | Rendering | Note |
|---|---|---|
| robot | robot | Humanoid «humanoid robot», quadruped «négylábú robot», arm «robotkar». |
| robot file, robot folder | robotfájl, robotmappa | |
| robots folder | robots mappa | Named after the folder on disk, kept apart from «robotmappa». |
| link | szegmens | Root, parent, child link: «gyökérszegmens», «szülőszegmens», «gyermekszegmens». Never «link», which is the network link. |
| joint | csukló | Wrist is «kézcsukló» to keep it apart. The tracked joints of a human hand are «ízület». |
| revolute, continuous, prismatic, fixed | forgó, folytonos, prizmatikus, rögzített | Turning / sliding joint: «forgó» / «csúszó csukló». The kind names in the Blender extension's list stay English. |
| actuator; rotary, linear; motor | aktuátor; forgó, lineáris; motor | The physics engine is «fizikai motor». |
| housing | ház | «aktuátorház». Kept apart from the shell. |
| sensor | érzékelő | Touch array «tapintásérzékelő-mátrix», load cell «erőmérő cella». |
| shell, shell object | burkolat, burkolatobjektum | |
| pushrod, rod; crank, crank pin; ball joint | tolórúd, rúd; forgattyú, forgattyúcsap; gömbcsukló | |
| screw, screw lead | orsó, menetemelkedés | Screw-driven rod «orsóhajtású rúd». |
| linkage | mechanizmus | The kinematics term («négycsuklós mechanizmus»). |
| cable, pulley, spool | kábel, csiga, kábeldob (dob) | Pull-pull cable «kétirányú húzókábel», cable drive «kábelhajtás». |
| network, network link | hálózat, hálózati link (tsLAN-link) | On-body: «fedélzeti». |
| endpoint module; endpoint | végpontmodul; végpont | |
| zone switch; switch | zónakapcsoló; kapcsoló | TSN switch «TSN-kapcsoló». |
| compute | központi számítógép | Onboard computer «fedélzeti számítógép». |
| network node | hálózati csomópont | |
| wire, bus | vezeték, busz | Bus wire «buszvezeték», local bus «helyi busz», physical layer «fizikai réteg». |
| stream | adatfolyam | |
| frame | keret (network); koordináta-rendszer (geometry) | The robot's physical frame is «váz»; a simulation frame is «képkocka». |
| fault, fault injection | hiba, hibainjektálás | To fault: «hibaállapotba visz / kerül». Re-arm «újraélesít». |
| safety group | biztonsági csoport | Locomotion group «lokomóciós csoport». |
| soft stop, safe torque off | lágy leállítás, biztonságos nyomatékkikapcsolás | |
| teleoperation, teleop | teleoperáció | «Teleop» only as the tab's label. |
| policy | policy | The word practitioners use. Back-vowel suffixes: «policyt», «policyval», «policynak», «policyk». Heading «Vezérlés policyval». |
| vision-language-action model | látás-nyelv-cselekvés modell | Action chunk «cselekvéscsomag». |
| recording | felvétel | |
| pose, zero pose, home pose | póz, nullpóz, alaphelyzet | «az alaphelyzet tartása» for holding home. |
| gait | járásmód | |
| physics | fizika | «fizikai szimulációban» for under physics. |
| library, object | könyvtár, objektum | «objektumkönyvtár». Folders are always «mappa», never «könyvtár». |
| part, parts catalog | alkatrész, alkatrészkatalógus | Model number «típusszám». An object's moving part is «rész». |
| piece; block, disc, ring, hull | darab; hasáb, korong, gyűrű, burok | |
| layer, prim, property, schema, API schema, namespace, metadata | réteg, prim, tulajdonság, séma, API-séma, névtér, metaadatok | Single-apply «egyszer alkalmazható». |
| attribute, relationship, default prim, sublayer, scope, fallback | attribútum, reláció, alapértelmezett prim, alréteg, scope, alapérték | «scope-jában». Type names stay invariable: «Xform primek», «24 Cube prim». |
| exchange folder, exchange format | cseremappa, csereformátum | |
| pull, push | pull, push | Kept as the commands; avoid inflecting them («a következő push számára»). |
| fingerprint, digest | ujjlenyomat, kivonat | |
| format number | formátumverzió | «a 2-es robotformátum». |
| shipped (robot, object, data) | a dreemmel szállított; szállított | «a szállított robot» for the robot as shipped. |
| rating, rated | névleges értékek | «a csuklók névleges értékein belül». |
| torque, peak | nyomaték, csúcs- | «csúcsnyomaték», «csúcssebesség». |
| roll, pitch, yaw | roll, pitch, yaw | Kept: «pitch- és roll-csukló», «yaw-motor». |
| headset | headset, VR-headset | «headsetet», «headsettel». Limiter «korlátozó». |
| tour; release, release notes | bemutató; kiadás, kiadási megjegyzések | |

## dreem's labels

Labels stay in English: «a Settings, Storage alatt», «nyomja meg az Import
gombot», «kapcsolja be a Table Scene opciót», «a Robot panel», «a dreem view
nézetben». Views keep the app's capitalisation: X-ray, Solid, Stick,
Skeleton, Network; camera views Iso, Front, Side, Top. The headset menu items
stay in English, as the headset's own button labels. The settings tabs, which
the English names in lower case, are translated as ordinary words. On-screen messages quoted
in alt texts and the format text stay English, inside „ ”.

## Punctuation and style

- Quotation marks „ ”, inner » «.
- Decimal comma in prose (−0,22); numbers in untranslated cells as written.
- Suffixes on names follow the pronunciation: «macOS-en», «x86_64-en»,
  «SPI-jel», «UsdPreviewSurface-szel», «az UsdPhysics», «az URDF».
- Sentence case for headings. No dashes; ranges are written out
  («500 Hz és 4 kHz között»).
