# Korean (ko) term choices

How `site/i18n/ko.json` renders the terms in `docs/GLOSSARY.md`.

**Form of address:** formal polite 합니다체 in running text, as Korean
software manuals write it. Instructions end in 〜하세요 (Import를 누르세요);
numbered steps end in 〜합니다. No 당신: the reader is left implicit, or is
사용자 where a subject is needed ("your robots" is 사용자의 로봇, "your own
objects" 사용자 오브젝트 or 내 오브젝트 in a heading). Headings, table headers
and table cells are noun phrases; cells may end without a full stop, as the
English cells do.

| English | Rendering | Note |
|---|---|---|
| robot | 로봇 | Counter 대 (로봇 여섯 대) |
| robot file, robot folder | 로봇 파일, 로봇 폴더 | |
| robots folder | 로봇 모음 폴더 | Never 로봇 폴더, which is one robot's folder |
| link | 링크 | Root link 루트 링크; parent, child link 부모 링크, 자식 링크 |
| joint | 관절 | A mechanical ball joint is 볼 조인트; joint axis 관절 축 |
| revolute, prismatic | 회전 관절, 직동 관절 | Continuous 연속 회전 관절, fixed 고정 관절. Where the UI or URDF value is meant (revolute, continuous, prismatic, fixed) the English token stays |
| actuator | 액추에이터 | Rotary 로터리 액추에이터, linear 리니어 액추에이터; housing 하우징 |
| motor | 모터 | |
| sensor | 센서 | |
| shell | 외장 | Shell object 외장 오브젝트, shell mesh 외장 메시 |
| pushrod, crank, linkage | 푸시로드, 크랭크, 링키지 | Crank pin 크랭크 핀; rod 로드. Not 링크 기구, which would clash with 링크 |
| cable, pulley | 케이블, 풀리 | Pull-pull cable 풀-풀 케이블; spool 스풀; tendon 힘줄 |
| network | 네트워크 | The view is Network 보기 |
| network link | 네트워크 링크 | A tsLAN link is tsLAN 링크 |
| endpoint module, zone switch, compute | 엔드포인트 모듈, 존 스위치, 메인 컴퓨터 | Network node 네트워크 노드; onboard computer 온보드 컴퓨터; zonal layout 존 방식 배치 |
| wire, bus | 와이어, 버스 | Wiring 배선; bus wire 버스 와이어; local bus 로컬 버스. A wireframe cylinder is 와이어프레임 원기둥 |
| stream | 스트림 | |
| frame | 프레임 / 좌표계 | Network or simulation frame 프레임; coordinate frame 좌표계 (링크 좌표계, 측정 좌표계). The robot's structure behind the shell is also 프레임 |
| fault, fault injection | 결함, 결함 주입 | "Faults" (a joint past its rating): 결함 상태가 됩니다 |
| safety group | 안전 그룹 | Locomotion group 보행 그룹; soft stop 소프트 스톱; safe torque off 안전 토크 차단 |
| teleoperation, teleop | 원격 조작 | The tab stays Teleop; the switch stays Teleoperation |
| policy | 정책 | Policy control 정책 제어; policy server 정책 서버; chunk of actions 액션 청크 |
| vision-language-action model | 비전-언어-행동 모델 | |
| recording | 녹화 | Also for joint-motion recordings. The page's video player says 영상 |
| pose, zero pose | 자세, 영점 자세 | Home pose 홈 자세 |
| gait | 보행 패턴 | Step response 스텝 응답 |
| physics | 물리 | "Under physics": 물리 시뮬레이션이 적용된 |
| library, object | 라이브러리, 오브젝트 | Object library 오브젝트 라이브러리. Never 물체 or 물건 |
| part, parts catalog | 부품, 부품 카탈로그 | An object's moving part (drawer, door) is 가동부, to keep it apart from catalog parts |
| layer, prim, property, schema, API schema, namespace, metadata | 레이어, 프림, 프로퍼티, 스키마, API 스키마, 네임스페이스, 메타데이터 | Attribute 어트리뷰트, relationship 릴레이션십, single-apply 단일 적용, fallback 기본값, default prim 기본 프림, sublayer 서브레이어, reference 레퍼런스 |
| exchange folder | 교환 폴더 | pull, push stay as the command names (pull한, push는) |
| shipped (robot, object) | dreem에 포함된, 기본 제공 | "As shipped": 원래 제공된 그대로. Shipped data 기본 제공 데이터 |

Other recurring words: rating 정격; view 보기; inspector 인스펙터; toolbar
툴바; side panel 사이드 패널; extension 확장 기능; piece 조각; hull 볼록
껍질; rigid body 강체; collider 충돌체; format 형식 (형식 번호, 로봇 형식 2);
fingerprint 핑거프린트; digest 다이제스트; slug 슬러그; telemetry 텔레메트리;
limiter 리미터; amber 호박색; pitcher 피처; model number 모델 번호.

## Labels, punctuation and style

- dreem's labels stay in English, usually followed by the Korean noun for
  what they are: Settings의 Storage 탭, Object Library 버튼, Robot 패널.
  The English "Settings, Storage" path becomes Settings의 Storage 탭.
- View names follow the glossary's spelling: X-ray, Solid, Stick,
  Skeleton, Network, Iso, Front, Side, Top, dreem view.
- The headset menu items stay in English, as the headset's own button
  labels: Pause, View, Limiter, Collisions, Calibrate, Show hands, Record,
  Help.
- Blender's field names are glossed in parentheses where the English names
  them as words: 최대 힘(effort), 최대 속도(velocity), 환경 설정(Preferences).
- Particles after Latin words follow their Korean reading: dreem(드림)은,
  dreem-mcp는, G1으로, Blender를, tsLAN을, Other file…로. Read 0 as 영
  (body0은). Where the reading is unclear, a Korean noun carries the particle
  (`DREEM_DATA_DIR` 환경 변수를).
- Western punctuation without a space before colons. Quotation marks “ ”;
  an English message the app prints stays in English inside them.
- Ranges use ~ (500 Hz~4 kHz, `Wall0`~`Wall23`); no
  dashes. Units keep the English spacing (500 Hz, 22 cm); 0.5리터 and
  1센티미터 are written as words where the English spells them out.
- List cells in the formats tables keep the English semicolons between keys.
