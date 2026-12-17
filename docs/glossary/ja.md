# Japanese (ja) term choices

How `site/i18n/ja.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** polite です・ます style throughout running text, as
Japanese software manuals use. No あなた: the reader is left implicit, or is
自分 / 装着者 (the headset wearer) where a subject is needed. Instructions end
in 〜します / 〜してください. Headings, table headers and table cells are
noun phrases (体言止め); cells may end without 。 as the English cells do.

| English | Rendering | Note |
|---|---|---|
| robot | ロボット | Counter 台 (6 台のロボット) |
| robot file, robot folder | ロボットファイル, ロボットフォルダー | |
| robots folder | ロボット保存フォルダー | Never ロボットフォルダー |
| link | リンク | Root link ルートリンク, parent/child link 親リンク/子リンク |
| joint | 関節 | Ball joint (mechanical) is ボールジョイント; joint axis 関節軸 |
| revolute, prismatic | 回転関節, 直動関節 | Where the UI or URDF type name is meant (revolute, continuous, prismatic, fixed), keep the English token, glossed in specs |
| actuator | アクチュエーター | Rotary 回転アクチュエーター, linear 直動アクチュエーター; counter 個 |
| motor | モーター | |
| sensor | センサー | |
| shell | 外装 | Shell object 外装オブジェクト. Housing (actuator) is ハウジング |
| pushrod, crank, linkage | プッシュロッド, クランク, リンク機構 | Crank pin クランクピン |
| cable, pulley | ケーブル, プーリー | Pull-pull cable プルプル式のケーブル; spool スプール |
| network | ネットワーク | The view is Network ビュー |
| network link | ネットワークリンク | tsLAN link: tsLAN リンク |
| endpoint module, zone switch, compute | エンドポイントモジュール, ゾーンスイッチ, メインコンピューター | Network node ネットワークノード; onboard computer 搭載コンピューター |
| wire, bus | 配線, バス | Bus wire バス配線; local bus ローカルバス. A wireframe cylinder is ワイヤーフレームの円柱, never 配線 |
| stream | ストリーム | |
| frame | フレーム / 座標系 | Network frame フレーム; coordinate frame 座標系 (link frame リンク座標系, measurement frame 計測座標系) |
| fault, fault injection | 故障, 故障注入 | Fault a group: 故障させる; re-arm 再アーム |
| safety group | 安全グループ | Safety stack 安全スタック; safe torque off 安全トルク遮断 |
| teleoperation, teleop | 遠隔操作 | The tab and toggle stay Teleop, Teleoperation |
| policy | ポリシー | |
| vision-language-action model | VLA モデル | Glossed 視覚・言語・行動モデル in parentheses on its main mentions |
| recording | 記録 | 記録したモーション where it drives the robot; the page's video clips are 録画 |
| pose, zero pose | 姿勢, ゼロ姿勢 | Home pose ホーム姿勢 |
| gait | 歩容 | |
| physics | 物理演算 | Under physics: 物理演算のもとで |
| library, object | ライブラリ, オブジェクト | Object library オブジェクトライブラリ |
| part, parts catalog | 部品, 部品カタログ | Model number 型番; rating 定格 |
| layer, prim, property, schema | レイヤー, プリム, プロパティ, スキーマ | Attribute アトリビュート; relationship リレーションシップ; scope スコープ; reference リファレンス; sublayer サブレイヤー |
| API schema, namespace, metadata | API スキーマ, 名前空間, メタデータ | single-apply stays in English: single-apply API スキーマ. Fallback フォールバック値 |
| exchange folder | 受け渡しフォルダー | Exchange format 受け渡し形式; pull/push プル/プッシュ |
| shipped (robot, object) | 付属の, dreem に付属する | As shipped: 付属時のまま; shipped data 付属データ |
| format number | 形式番号 | Robot format 2: ロボット形式 2 |
| piece (object) | ピース | Convex piece 凸形状のピース; hull 凸包 |
| material | 材質 / マテリアル | What an object is made of is 材質; a render or physics Material is マテリアル |
| control rate | 制御周波数 | |
| limits, effort, velocity | 可動範囲, エフォート, 速度 | As in ROS writing in Japanese |

## Kept in English

dreem's and its Blender extension's labels stay as the app writes them, with
a Japanese noun after them where the sentence needs one: X-ray ビュー,
Robot パネル, Teleop タブ, Open robot メニュー, dreem view ボタン. Lists of
views follow the app's case: X-ray, Solid, Stick, Skeleton, Network;
Iso, Front, Side, Top. "Settings, Storage" becomes Settings の Storage.
Messages dreem prints are quoted in English inside 「」. Blender's own tool
and object names that are not on screen (3D ビューポート, サイドバー, コレク
ション, エンプティ, 3D カーソル) take the Japanese Blender manual's words.

## Punctuation and style

- Full-width 、 。 （ ） ： 「 」. Ranges use 〜 (500 Hz〜4 kHz), never a dash.
- A half-width space separates Latin words, numbers and `<code>` from kana
  and kanji (dreem は, VR ヘッドセット, 6 台, <code>robots</code> に); no
  space next to full-width punctuation or inside link tags.
- Katakana keeps the final ー on -er/-or words (コンピューター, フォルダー,
  ブラウザー, インターフェイス), but not on -ry words (ライブラリ, ジオメトリ,
  テレメトリ, バイナリ).
- Semicolon-separated key lists in formats.html use 。 between items and ：
  after a key that is explained; plain key lists use 、.
- Trademark line: 各所有者の商標です。各所有者は dreem の制作にも推奨にも関与していません。
