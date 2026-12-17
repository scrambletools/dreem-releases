# Glossary for dreem.run's translations

dreem.run is in the same 38 languages as triib.run. The English pages in
`site/` are the source. `site/i18n/en.json` holds their text block by
block, and `site/i18n/LANG.json` holds each language's translation, keyed
by a hash of the English. A tag with attributes stands as a short name
such as `<a1>…</a1>`, and a release number as `{v}`, so a translation holds
only the words. Each language's term choices are in
`docs/glossary/LANG.md`.

The readers build and study robots: researchers, students, engineers and
hobbyists. They know the field's English words. A translation should read
like a good technical manual in their language. It should never be
clever, and never swap a term of art for a lay word that loses its
meaning.

## Kept as written, in every language

These stay in Latin script exactly as the English writes them, case
included:

- **Products and companies:** dreem, dreem-mcp, tsLAN, Scramble Tools,
  Scramble Tools LLC, Scramble Reference Robot (SRR), Scrambox, Unitree,
  G1, H2X, AS2, Z1, Dex1, Inspire, Wuji, Wuji Hand 2, NVIDIA, GR00T,
  UnifoLM, Gemini, Gemini Robotics ER 2, Google, Meta Quest, Blender,
  Apple, Intel, three.js, jsDelivr, Mesa, Newton.
- **Systems and formats:** Linux, Windows, macOS, Debian, Ubuntu, Fedora,
  Arch Linux, glibc, Vulkan, DirectX 12, Wayland, X11, OpenUSD, USD,
  URDF, STEP, OBJ, STL, JSON, TOML, MCP, Ethernet, 100BASE-T1, SPI,
  CAN FD, CRC, VR.
- **The licence's name:** PolyForm Noncommercial License 1.0.0.
- **Code and names in files:** everything in `<code>`, file and folder
  names, schema names (`DreemRobotAPI`, `NewtonMimicAPI`), prim types
  (`Xform`, `Mesh`, `Cube`), USD value types (`string`, `bool`, `int`,
  `float`, `double3`, `token`, `rel`, `asset`) and values (`true`,
  `false`). A table cell that holds only such a name stays as it is.
- **Units and numbers:** units such as m, kg, rad and Hz, and part numbers
  such as N7520-22.5 or 5019-16.

## dreem's labels stay in English

dreem and its Blender extension are in English only, so a reader sees
their labels in English. Wherever the text names something on screen,
keep the English label exactly, as the app writes it, so the reader can
find it. Translate the sentence around it. These include:

- **Views and modes:** X-ray, Solid, Stick, Skeleton, Network, the
  dreem view, Iso, Front, Side, Top.
- **Panels, tabs and menus:** Settings, Storage, Safety, Fault Injection,
  Table Scene, Object Library, Objects, Teleop, Policy, the Blender
  extension's Robot and Add panels, Selected, Show, Open robot, Other
  file….
- **The headset menu:** Pause, View, Limiter, Collisions, Calibrate, Show
  hands, Record, Help.
- **Buttons and fields:** Import, Place, Save robot, Add link, Add
  pushrod, Connect wire, Disconnect, Make shell objects, Zero pose, Axis
  to cursor, Limits, Follows, Position.
- **Keys:** Shift, Ctrl.

Where the English uses a label as an ordinary word too ("open a robot",
"the robot's position"), translate that use. Blender's own menus are
translated by Blender, but the pictures show them in English, so keep
those in English as well.

## Terms of art, translated consistently

Each has one meaning on dreem.run. Use the word robotics and simulation
writing in the language uses. If practitioners use the English word, use
it. Once chosen, use a term everywhere.

| English | Meaning on dreem.run | Guidance |
|---|---|---|
| robot | A whole robot that dreem simulates | The ordinary word |
| robot file, robot folder | The OpenUSD files that describe one robot, and the folder they are in | "robot" plus the language's word for file or folder |
| robots folder | The user's folder of robots | Keep it distinct from "robot folder" |
| link | A rigid body of a robot, between joints (URDF's term) | The kinematics term. Not a hyperlink, not a network link |
| joint | Where two links move against each other | The kinematics term |
| revolute, prismatic | A joint that turns, or one that slides | The kinematics terms |
| actuator | What moves joints: a motor and its gearing | The engineering term |
| motor | The electric motor in an actuator | The ordinary word |
| sensor | An IMU, camera, force sensor and the like | The ordinary word |
| shell | A robot's visible outer body, the meshes it is modelled with | A word for a casing or housing, used the same way everywhere |
| pushrod, crank, linkage | A rod an actuator moves a joint through, the levers at its ends, and the whole mechanism | The mechanical engineering terms |
| cable, pulley | A tendon an actuator pulls a joint with, and the wheel it runs over | The mechanical terms |
| network | The robot's on-body tsLAN network | The networking word |
| network link | A connection between two network nodes | Keep it distinct from a robot's link |
| endpoint module, zone switch, compute | The network's nodes: by the actuators, in each body zone, and the main computer | The networking words for endpoint, switch and computer |
| wire, bus | One connection in the wiring, and a shared one such as CAN FD or SPI | The electrical terms |
| stream | Data flowing from one node to another | The networking word |
| frame | A network frame, a coordinate frame, or a robot's structure inside its shell | Three meanings: use the networking word, the geometry word or the word for a chassis, as the sentence needs |
| fault, fault injection | A failure dreem makes happen on purpose, and doing so | The engineering terms |
| safety group | Actuators that stop together | A short phrase |
| teleoperation, teleop | Driving the robot from a VR headset | The robotics term |
| policy | A model that drives the robot from what it sees | The robotics (reinforcement learning) term |
| vision-language-action model | A model that turns pictures and a task into motions | The term robotics writing uses |
| recording | A saved run of joint motions to play back | The ordinary word |
| pose, zero pose | Where a robot's joints are, and all at zero | The robotics terms |
| gait | A walking pattern | The robotics term |
| physics | The simulation of bodies under forces | The ordinary word |
| library, object | The things dreem puts on the table, and one of them | The ordinary words |
| part, parts catalog | A component with a part number, and the list of them | The ordinary words |
| layer, prim, property, schema, API schema, namespace, metadata | OpenUSD's concepts | The words OpenUSD documentation uses in the language, often the English ones |
| exchange folder | A folder another program edits a robot through | "exchange" plus the language's word for folder |
| shipped (robot, object) | One that comes with dreem | A plain phrase such as "that comes with dreem" |

## Style

- **Voice:** plain and direct, as the English is. No marketing words.
  Address the reader as the language's software manuals do (Sie in
  German, vous in French, and so on).
- **Case:** sentence case for headings, as in English, unless the
  language's rules differ.
- **Punctuation:** the language's own: its quotation marks, its full
  stop, its spacing before colons. Don't reach for dashes where a comma,
  colon or full stop would do.
- **Markup:** keep every tag, `<a1>` or `<code>` alike, around the words
  it marked, moved to where the language needs it. Keep `{v}`.
- **Length:** headings and table headers stay short.

## The website

- After changing the English pages, run `uv run scripts/site.py extract`
  to update `en.json`, then `uv run scripts/site.py check` to list what
  each language now lacks. A changed sentence is a new key, and its old
  translation shows as no longer in the English. Remove those once
  translated again.
- `en-GB.json` holds only the texts British English spells differently.
  The rest come from the US English.
- `scripts/build-site.sh` writes English at the root and each language in
  its own folder, with a language menu, `hreflang` links, and right to
  left for Arabic, Hebrew, Persian and Urdu. A reader who arrives at an
  English page from another site, with a browser that prefers one of the
  languages, is taken to it.
