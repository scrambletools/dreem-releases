# Thai (th) term choices

How `site/i18n/th.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** คุณ, as triib.run's Thai uses it, only where a sentence
needs a subject. Plain imperatives (เปิด, คลิก, เลือก, กด), no polite particles,
ให้ after a place: "ในแท็บ Teleop ของ Settings ให้เปิด Teleoperation".

| English | Rendering | Note |
|---|---|---|
| robot | หุ่นยนต์ | Humanoid หุ่นยนต์ฮิวแมนนอยด์, quadruped หุ่นยนต์สี่ขา, arm แขนกล, gripper กริปเปอร์. |
| robot file, robot folder | ไฟล์หุ่นยนต์, โฟลเดอร์หุ่นยนต์ | |
| robots folder | โฟลเดอร์ robots | Named after the folder on disk, so it never reads as โฟลเดอร์หุ่นยนต์. |
| link, root link | ลิงก์, ลิงก์ราก | Parent and child link ลิงก์แม่, ลิงก์ลูก. |
| joint | ข้อต่อ | Also the hand-tracking joints. |
| revolute, continuous, prismatic, fixed | แบบหมุน, แบบหมุนต่อเนื่อง, แบบเลื่อน, แบบตายตัว | Values inside `<code>` stay English. |
| actuator; rotary, linear | แอคชูเอเตอร์; แบบหมุน, เชิงเส้น | |
| housing | ตัวเรือน | Kept apart from เปลือก (shell). |
| motor | มอเตอร์ | |
| sensor | เซนเซอร์ | Touch array อาร์เรย์เซนเซอร์สัมผัส, lidar ไลดาร์. |
| shell, shell object | เปลือก, อ็อบเจกต์เปลือก | |
| pushrod, rod; crank, crank pin | ก้านกระทุ้ง, ก้าน; ข้อเหวี่ยง, สลักข้อเหวี่ยง | |
| linkage | กลไกก้านโยง | |
| ball joint | ลูกหมาก | Keeps ข้อต่อ for joints. |
| cable (tendon), pull-pull cable | สายดึง, สายดึงสองทาง | Cable drive ระบบขับด้วยสายดึง; spool แกนม้วนสาย; pulley รอก. An electrical cable is สายเคเบิล. |
| network, network node | เครือข่าย, โหนดเครือข่าย | On-body: บนตัวหุ่นยนต์. |
| network link | ลิงก์เครือข่าย, ลิงก์ tsLAN | Always qualified, never bare ลิงก์, which is the robot's link. |
| endpoint module, zone switch, compute | โมดูลเอนด์พอยต์, สวิตช์โซน, คอมพิวเตอร์หลัก | An onboard computer คอมพิวเตอร์บนตัวหุ่นยนต์. Zonal layout ผังแบบแบ่งโซน. |
| wire, bus, bus wire | สายสัญญาณ, บัส, สายบัส | Wiring การเดินสาย; local bus บัสภายใน; physical layer ชั้นกายภาพ. |
| stream | สตรีม | |
| frame | เฟรม | Network and coordinate frames alike (เฟรมของลิงก์, เฟรมการวัด). The structural frame seen in X-ray is โครง. |
| fault, fault injection | ความผิดพร่อง, การฉีดความผิดพร่อง | "เกิดความผิดพร่อง" for a part that faults. |
| soft stop, safe torque off | การหยุดแบบนุ่มนวล, การตัดแรงบิดอย่างปลอดภัย | The tour adds "(safe torque off)" once. |
| re-arm | เปิดใช้งานใหม่ | |
| safety group | กลุ่มความปลอดภัย | Locomotion group กลุ่มการเคลื่อนที่. |
| teleoperation | การควบคุมระยะไกล | Headset แว่น VR (แว่น after first mention), controller คอนโทรลเลอร์, hand tracking การติดตามมือ. |
| policy | นโยบาย | Policy control การควบคุมด้วยนโยบาย; action chunk ชุดการกระทำ; task งานที่ต้องทำ. |
| vision-language-action model | โมเดล vision-language-action | Practitioners keep the English. |
| recording | การบันทึก | Save is บันทึก too, so the Blender "Saving" heading is การบันทึกไฟล์. |
| pose, zero pose, home pose | ท่า, ท่าศูนย์, ท่าเริ่มต้น | |
| gait | ท่าเดิน | |
| physics | ฟิสิกส์ | "ภายใต้การจำลองฟิสิกส์". Simulator โปรแกรมจำลอง. |
| library, object | คลังวัตถุ, วัตถุ | อ็อบเจกต์ is kept for OBJ, Blender and shell objects. |
| part, parts catalog, model number | ชิ้นส่วน, แคตตาล็อกชิ้นส่วน, หมายเลขรุ่น | An object's moving part is also ชิ้นส่วน; its solid piece is ชิ้น. |
| rating, torque, effort, velocity | พิกัด, แรงบิด, แรงสูงสุด, ความเร็วสูงสุด | "ภายในพิกัดของข้อต่อ". Limits ขีดจำกัด; limiter ตัวจำกัด. |
| material | วัสดุ | What it's made of วัสดุที่ใช้ทำ. |
| block, disc, ring, hull | บล็อก, แผ่นกลม, วงแหวน, ทรงนูน | Convex hull ทรงนูน (convex hull); convex pieces ชิ้นนูน. |
| rigid body | วัตถุแข็งเกร็ง | |
| layer, sublayer | เลเยอร์, ซับเลเยอร์ | |
| prim, scope, token, class, relationship, identifier | kept in English | Root prim prim ราก; default prim prim เริ่มต้น. |
| schema, API schema | สคีมา, สคีมา API แบบ single-apply | |
| property, attribute | พร็อพเพอร์ตี, แอตทริบิวต์ | |
| namespace, metadata, fallback | เนมสเปซ, เมทาดาทา, ค่าสำรอง | |
| exchange folder; pull, push | โฟลเดอร์แลกเปลี่ยน; การดึง, การส่งกลับ | The commands themselves stay `pull` and `push` in code. |
| shipped | ที่มากับ dreem | "The robot as shipped" หุ่นยนต์ต้นฉบับที่มากับ dreem. |
| slug, fingerprint, digest | slug, ฟิงเกอร์พรินต์, ไดเจสต์ | Release รีลีส, release notes บันทึกประจำรีลีส, tour ทัวร์. |

## Kept in English

Every label in the glossary's list stays in Latin script, also where the
English writes a view in lower case: X-ray, Solid, Stick, Skeleton
and Network as views, written มุมมอง X-ray and so on; Iso, Front, Side, Top.
The Blender view is "dreem view" (ปุ่ม dreem view). Panels take แผง: แผง
Robot, แผง Add. "Settings, Storage" is written "แท็บ Storage ใน Settings" or
"แท็บ Storage ของ Settings". Blender's own UI names (Sidebar, 3D Viewport,
Preferences, Collection, Empty) stay English. Messages dreem prints and
on-screen labels in pictures are quoted in English inside “ ”.

## Punctuation and style

- No full stops. Sentences are separated by a space, as in triib's Thai.
- A space on each side of Latin words, numbers and `<code>`, none between
  Thai text and a tag (ใน<a1>หน้ารีลีส</a1>). ๆ takes a space on each side.
- Lists of Thai words use spaces and และ/หรือ before the last item; commas
  only between Latin names (Linux, Windows และ macOS) or where items with
  their own clauses would run together. Key lists in the formats tables keep
  the English semicolons.
- Quotation marks “ ”. No dashes. `&nbsp;` is dropped. Units after a value
  with a space (500 Hz, หน่วยเมตร). Dates in the Gregorian year: ธันวาคม 2026.
