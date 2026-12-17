# Simplified Chinese (zh-CN) term choices

How `site/i18n/zh-CN.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** 你, as on triib.run, used sparingly. Instructions are
plain imperatives (打开、点击、选择), with 请 only where a step could read
as a statement.

| English | Rendering | Note |
|---|---|---|
| robot | 机器人 | Humanoid 人形机器人, quadruped 四足机器人, arm 机械臂. |
| robot file, robot folder | 机器人文件, 机器人文件夹 | |
| robots folder | robots 文件夹 | Named after the folder on disk, so it never reads as 机器人文件夹. |
| link, root link | 连杆, 根连杆 | |
| joint | 关节 | Also the hand-tracking joints. |
| revolute, continuous, prismatic, fixed | 旋转, 连续旋转, 移动, 固定 (关节) | Turning / sliding joint: 转动的关节 / 滑动的关节. |
| actuator; rotary, linear | 执行器; 旋转执行器, 直线执行器 | |
| housing | 壳体 | Kept apart from 外壳 (shell). |
| motor | 电机 | |
| sensor | 传感器 | Camera 相机, lidar 激光雷达, touch array 触觉阵列. |
| shell, shell object | 外壳, 外壳对象 | |
| pushrod, rod; crank, crank pin | 推杆; 曲柄, 曲柄销 | |
| linkage | 连杆机构 | The standard term; context keeps it apart from 连杆. |
| ball joint | 球铰 | Not 球关节, to keep 关节 for joints. |
| screw, screw lead | 丝杠, 导程 | |
| cable (tendon), pull-pull cable | 拉索, 双向拉索 | Cable drive 拉索传动. Spool 卷轮, pulley 滑轮. |
| network, on-body, network link | 网络, 机载, 网络链路 | 网络链路 is kept apart from 连杆. |
| endpoint module, zone switch, compute | 端点模块, 区域交换机, 计算单元 | A device's own tsLAN endpoint: 端点. Zonal layout 区域式布局. |
| network node | 网络节点 | |
| wire, bus, bus wire | 导线, 总线, 总线导线 | Local bus 本地总线, physical layer 物理层. |
| place (a wire's end) | 连接点 | |
| stream | 流 | |
| frame | 帧 / 坐标系 | Structural frame seen in X-ray: 框架. |
| fault, fault injection | 故障, 故障注入 | |
| soft stop, safe torque off | 软停止, 安全扭矩关断 | |
| re-arm | 重新使能 | |
| safety group | 安全组 | Locomotion group 行走组. |
| teleoperation | 遥操作 | Headset 头显, controller 手柄, hand tracking 手部追踪. |
| policy | 策略 | Action chunk 动作块, model server 模型服务器. |
| vision-language-action model | 视觉-语言-动作模型 | |
| recording | 录制, 录制内容 | The demo video's play/pause: 播放视频 / 暂停视频. |
| pose, zero pose, home pose | 姿态, 零位姿态, 初始姿态 | |
| gait | 步态 | |
| physics | 物理, 物理仿真 | Simulator 仿真器. |
| library, object | 物体库, 物体 | 对象 is kept for OBJ, Blender and shell objects. |
| part, parts catalog, model number | 零件, 零件目录, 型号 | General parts of a robot 部件; an object's moving part 活动部件. |
| rating, torque, effort | 额定值, 扭矩, 最大出力 | Limits 限位; the limiter 限幅器. |
| material (what it's made of) | 材料 | 材质 is the USD / render material. |
| piece; block, disc, ring, hull | 块; 方块, 圆盘, 圆环, 凸包 | The library's cube is 立方体. |
| layer, sublayer | 层, 子层 | |
| prim, schema, API schema, scope, token, class | kept in English | Single-apply API schema 单应用 API schema. |
| property, attribute, relationship | 属性, 属性, 关系 | Attributes are properties; nothing on the site needs them apart. |
| namespace, metadata, fallback | 命名空间, 元数据, 回退值 | |
| exchange folder; pull, push | 交换文件夹; 拉取, 推送 | |
| shipped | 自带的 | "The robot as shipped" 自带的原始机器人. |
| slug, fingerprint, digest | slug, 指纹, 摘要 | |

## Kept in English

Every label in the glossary's list stays in Latin script, also where the
English writes a view in lower case: X-ray, Solid, Stick, Skeleton
and Network as views, Iso, Front, Side, Top. The dreem view is
"dreem view". Settings tabs are written "Settings 的 Storage" for
"Settings, Storage". Ethernet stays as written, never 以太网. Messages dreem
prints in English are quoted in English inside “”.

## Punctuation and style

- Full-width punctuation: ，。：；（）“”. The enumeration comma 、 joins
  lists of nouns, including lists of `<code>` tokens.
- A space between Chinese and Latin letters or digits (dreem 的,
  500 Hz 至 4 kHz), none beside full-width punctuation or between a tag
  and a following full-width mark.
- A table cell that is only names joined by commas, such as
  "Xform, PhysicsRigidBodyAPI", stays as written; once Chinese words join
  them, the separators turn full-width.
- No dashes. `&nbsp;` is dropped: Chinese doesn't break lines at spaces.
- Units after a value: 单位为米. Dates: 2026 年 12 月.
- Robot names: 配 Inspire 灵巧手的 Unitree G1, 配 Dex1 夹爪的 Unitree G1.
