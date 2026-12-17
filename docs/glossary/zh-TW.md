# Traditional Chinese (zh-TW) term choices

How `site/i18n/zh-TW.json` renders the terms in `docs/GLOSSARY.md`. It uses
Taiwan's vocabulary (致動器, 感測器, 馬達, 網路, 串流, 訊框, 介面, 連接埠,
資料夾), not a character conversion of zh-CN.

**Form of address:** 你, as on triib.run's zh-TW pages and in Taiwan's
current software manuals. Steps are plain imperatives (開啟、按一下、選擇),
with 請 where a step could read as a statement.

| English | Rendering | Note |
|---|---|---|
| robot | 機器人 | Humanoid 人形機器人, quadruped 四足機器人, arm 機械手臂, hands 靈巧手, grippers 夾爪. |
| robot file, robot folder | 機器人檔案, 機器人資料夾 | |
| robots folder | 機器人存放資料夾 | Kept apart from 機器人資料夾. |
| link, root link | 連桿, 根連桿 | Parent / child link 父連桿 / 子連桿. |
| joint | 關節 | Also the 25 hand-tracking joints. |
| revolute, continuous, prismatic, fixed | 旋轉, 連續旋轉, 滑動, 固定 (關節) | Values inside `<code>` stay English. |
| actuator; rotary, linear | 致動器; 旋轉致動器, 線性致動器 | Housing 殼體, kept apart from 外殼. |
| motor | 馬達 | Model number 型號. |
| sensor | 感測器 | Camera 攝影機, lidar 光達, load cell 荷重元, touch array 觸覺陣列. |
| shell, shell object | 外殼, 外殼物件 | |
| pushrod (rod), crank, linkage | 推桿, 曲柄, 連桿機構 | Crank pin 曲柄銷, ball joint 球接頭, screw 螺桿. |
| cable, pulley | 拉索, 滑輪 | Pull-pull cable 雙向拉索, cable drive 拉索傳動, spool 捲筒. An electrical cable is 線纜. |
| network, on-body | 網路, 機身上的 | |
| network link | 網路連結 | Never 連桿. |
| endpoint module, zone switch, compute | 端點模組, 區域交換器, 運算主機 | Onboard computer 機載電腦; zonal layout 分區式配置. |
| network node | 網路節點 | A wire's end ("place") is 連接點. |
| wire, bus | 導線, 匯流排 | Wiring 配線, local bus 本地匯流排, bus wire 匯流排導線, physical layer 實體層. A "wire cylinder" in Blender is 線框圓柱體. |
| stream | 串流 | |
| frame | 訊框 / 座標系 | A simulation step is 格 (逐格); the structural frame seen in X-ray is 框架. |
| fault, fault injection | 故障, 故障注入 | Soft stop 軟停止, safe torque off 安全扭矩關閉, re-arm 重新啟用. |
| safety group | 安全群組 | Locomotion group 行走群組. |
| teleoperation, teleop | 遙控操作 | Headset 頭戴裝置, controller 控制器, hand tracking 手部追蹤. |
| policy | 策略 | Action chunk 動作區塊, model server 模型伺服器, "served by" 由 … 提供服務. |
| vision-language-action model | 視覺語言動作模型 | |
| recording | 錄製檔 | Verb 錄製. The demo videos' buttons say 播放影片 / 暫停影片. |
| pose, zero pose, home pose | 姿態, 零位姿態, 原位姿態 | "Holding home" 保持原位. |
| gait | 步態 | Step response 步階響應. |
| physics | 物理, 物理模擬 | "Under physics" 在物理模擬下. |
| library, object | 物件庫, 物件 | OBJ and Blender objects are 物件 too. Library blocks are 積木. |
| part, parts catalog | 零件, 零件目錄 | An object's moving part (drawer, door) is 部件. |
| rating, effort, limits | 額定值, 出力, 限位 | The limiter 限制器; peak 峰值. |
| piece; block, disc, ring, hull | 實體塊; 長方體, 圓盤, 圓環, 凸包 | The library's cube is 立方體. |
| layer, prim, schema, API schema | kept in English | Also sublayer, class prim, scope, token, reference, purpose, kind, uniform. |
| property, attribute, relationship | 屬性, 屬性, relationship | Nothing on the site sets property against attribute. |
| namespace, metadata, fallback | 命名空間, 中繼資料, 後備值 | Not 預設值, which means "default". |
| exchange folder; pull, push | 交換資料夾; 拉取, 推送 | Fingerprint 指紋, digest 摘要值, key 鍵. |
| shipped | 隨附 | "dreem 隨附的機器人"; "the robot as shipped" 隨附的原始機器人. |

## Kept in English

Every label in the glossary's list stays as written, also where the English
writes a view in lower case: X-ray, Solid, Stick, Skeleton, Network,
Iso, Front, Side, Top. A view is "Network 檢視", "X-ray 檢視"; the Blender
button is "dreem view". "Settings, Storage" is written "Settings 的 Storage
分頁"; panels are "Robot 面板", "Add 面板". Ethernet stays as written.

The headset menu items stay in English, as the headset's own button
labels (Pause, View, Limiter, Collisions, Calibrate, Show hands, Record,
Help). On-screen texts in alt text
(`left_knee_joint: turns about Y, …`) and dreem's English messages stay
English, the latter quoted in 「」.

## Punctuation and style

- Full-width punctuation: ，。：；（）「」. The enumeration comma 、 joins
  nouns and `<code>` tokens; 與 / 或 before the last item.
- A half-width space between Han characters and Latin letters or digits,
  also across a tag boundary (`系統上 <a1>dreem …`). None beside
  full-width punctuation.
- No dashes. Ranges use 至 (500 Hz 至 4 kHz); sizes use × (256 × 256).
- Units and numbers stay as in English (m, N m, rad/s, 50 MB); "meters" in
  table cells is 單位為公尺.
- 材質 serves both a USD material and what an object is made of, as in
  Taiwan usage.
- Apple silicon is "Apple 晶片", as Apple Taiwan writes it.
