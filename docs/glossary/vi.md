# Vietnamese (vi) term choices

How `site/i18n/vi.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** bạn, as on triib.run, used sparingly. Steps are plain
imperatives (Mở, Nhấp, Nhấn, Chọn, Kéo), with hãy where a step could read
as a statement. dreem takes no classifier and stays lower case, also at the
start of a sentence. Nav: Tính năng, Tải xuống, Hướng dẫn (tour), Thông số,
Bản phát hành; "Take the tour" is Xem hướng dẫn.

| English | Rendering | Note |
|---|---|---|
| robot | robot | Humanoid robot hình người, quadruped robot bốn chân, arm cánh tay. |
| robot file, robot folder | tệp robot, thư mục robot | |
| robots folder | thư mục robots | Named after the folder on disk, to keep it apart from thư mục robot. |
| link, root link | khâu, khâu gốc | The kinematics term. Never liên kết, which is the network link. |
| joint | khớp | Also the hand-tracking joints. Kinematic tree cây động học. |
| revolute, continuous, prismatic, fixed | khớp quay, khớp quay liên tục, khớp tịnh tiến, khớp cố định | Turning / sliding joint: khớp quay / khớp tịnh tiến. Values in `<code>` stay English. |
| actuator; rotary, linear | cơ cấu chấp hành; kiểu quay, tuyến tính | A linear actuator's own rod is cần đẩy. |
| housing | vỏ hộp | Kept apart from vỏ ngoài (shell). |
| motor | động cơ | Encoder stays encoder. |
| sensor | cảm biến | Touch array mảng cảm biến chạm, load cell cảm biến tải. |
| shell, shell object | vỏ ngoài (lớp vỏ ngoài), đối tượng vỏ ngoài | |
| pushrod, rod; crank, crank pin | thanh đẩy; tay quay, chốt tay quay | |
| linkage | cơ cấu thanh truyền | |
| ball joint; screw, screw lead | khớp cầu; vít me, bước vít | The schema table spells the lead out as độ dài thêm sau mỗi vòng quay. |
| cable (tendon), pull-pull cable | cáp, cáp kéo hai chiều | Cable drive bộ truyền động cáp. Spool tang cuốn, pulley puli, tendon gân. Cáp is only the mechanical cable; a harness is bó dây. |
| network, on-body, network node | mạng, gắn trên thân robot, nút mạng | |
| network link | liên kết mạng, liên kết tsLAN | |
| endpoint module; endpoint | mô-đun điểm cuối; điểm cuối | |
| zone switch | switch vùng | Switch as triib's Vietnamese says it. Zonal layout bố cục theo vùng. |
| compute (node) | máy tính chính | Onboard computer máy tính trên robot. |
| wire, bus, bus wire | dây dẫn, bus, dây bus | A wire's end (place) điểm nối. Wiring (Blender section) đi dây. Local bus bus cục bộ, physical layer lớp vật lý. |
| stream | luồng | As in triib. |
| frame | khung (network); hệ tọa độ (coordinates) | Structural frame in X-ray khung thân; simulation or recording frame khung hình. |
| fault, fault injection | lỗi, chèn lỗi | gây lỗi, rơi vào trạng thái lỗi. |
| soft stop, safe torque off, re-arm | dừng mềm, ngắt mô-men an toàn, kích hoạt lại | |
| safety group | nhóm an toàn | Locomotion group nhóm di chuyển. |
| teleoperation, teleop | điều khiển từ xa | Teleop only as the tab's label. Headset kính VR, controllers tay cầm, stick cần điều khiển. |
| policy | chính sách | Policy control điều khiển bằng chính sách; action chunk khối hành động. |
| vision-language-action model | mô hình thị giác-ngôn ngữ-hành động | Hyphens, no spaces. |
| recording | bản ghi | Record (verb) ghi, ghi lại. |
| pose, zero pose, home pose | tư thế, tư thế 0, tư thế ban đầu | |
| gait; step response | dáng đi; đáp ứng nấc | |
| physics | vật lý, mô phỏng vật lý | "Under physics" có mô phỏng vật lý. Physics engine Engine vật lý. |
| library, object | thư viện vật thể, vật thể | Đối tượng is kept for OBJ, Blender and shell objects. |
| part, parts catalog, model number | linh kiện, danh mục linh kiện, mã model | A robot's parts in general bộ phận; an object's moving part bộ phận chuyển động. |
| rating, torque, peak, effort | định mức, mô-men xoắn, cực đại, lực tối đa | |
| material | vật liệu (what it is made of); chất liệu (render or USD Material) | Physics material vật liệu vật lý. |
| piece; block, disc, ring, hull | mảnh; khối hộp, đĩa, vòng, bao lồi | Ring wall thành vòng; the library's cube khối lập phương. |
| roll, pitch, yaw | roll, pitch, yaw | Kept, as practitioners say them. |
| layer, sublayer | lớp, lớp con | |
| prim, schema, API schema, scope, token, class, kind, purpose, uniform, over | kept in English | Single-apply API schema: API schema single-apply. Default prim prim mặc định. |
| property, attribute, relationship | thuộc tính, thuộc tính, quan hệ | Nothing on the site needs property and attribute apart. |
| namespace, metadata, fallback | không gian tên, siêu dữ liệu, giá trị mặc định | Table header Mặc định. |
| exchange folder; pull, push | thư mục trao đổi; pull, push | Kept as the command names: lệnh push, lúc pull. |
| slug, fingerprint, digest | slug, dấu vân tay, mã băm | |
| shipped | đi kèm dreem | "The robot as shipped" robot gốc đi kèm. |
| tour; release, release notes | hướng dẫn; bản phát hành, ghi chú phát hành | |

## Kept in English

Every label in the glossary's list stays in Latin script, also where the
English writes a view in lower case. A view keeps its label after chế độ
xem: chế độ xem X-ray, chế độ xem Network; the Blender view is chế độ dreem
view. Panels: bảng Robot, bảng Add; tabs: tab Objects, tab Teleop. Settings
tabs are written "Settings, Storage" as in English. The headset menu items
stay in English, as the headset's own button labels.
Messages and on-screen labels quoted in alt texts stay in English.

## Punctuation and style

- Quotation marks “ ”. Sentence case for headings. No dashes.
- Decimal comma in prose (−0,22); version numbers, part numbers and
  untranslated table cells stay as written. 256 × 256 điểm ảnh.
- Dates: Tháng 12 năm 2026. Units after the value with a space (500 Hz).
- Robot names stay as written, with no classifier: Scramble Reference
  Robot, Unitree G1 với bàn tay Inspire, Unitree G1 với tay kẹp Dex1.
