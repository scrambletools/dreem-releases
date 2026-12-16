# dreem

dreem is an interactive 3D real-time robot simulator for tsLAN robot control
networks. It shows a robot's joints, actuators, sensors and on-body network
in 3D, runs it under physics at a table with things to pick up, and lets a
VR headset or a recorded motion drive it. It comes with six robots to
explore and edit: the Scramble Reference Robot, the Unitree G1 with Dex1
grippers and with Inspire hands, and Unitree's AS2 quadruped, Z1 arm and H2X
humanoid.

This repository holds dreem's releases and its website,
[dreem.run](https://dreem.run). dreem's source code is not public.

## Requirements

- Linux: x86_64 with glibc 2.39 or later (Ubuntu 24.04, Debian 13,
  Fedora 40 and Arch Linux, or newer), a GPU with a Vulkan driver, and
  Wayland or X11
- Windows: Windows 10 or 11 on x86_64, with a GPU that runs DirectX 12
  or Vulkan
- macOS: macOS 12 or later, on Apple silicon or an Intel Mac

## Install

Download the file for your system from the latest release, then:

| System | Command |
|---|---|
| Debian, Ubuntu | `sudo apt install ./dreem_VERSION-1_amd64.deb` |
| Fedora | `sudo dnf install ./dreem-VERSION-1.x86_64.rpm` |
| Arch Linux | `makepkg -si` in the folder holding the release's `PKGBUILD` |
| Any other Linux | unpack `dreem-VERSION-x86_64-linux.tar.gz` and run `usr/bin/dreem` |
| Windows | run `dreem-VERSION-x86_64.msi`, or unpack `dreem-VERSION-x86_64-windows.zip` and run `dreem\bin\dreem.exe` |
| macOS | open `dreem-VERSION-macos.dmg` and drag dreem to Applications |

`SHA256SUMS` in each release lists every file's checksum. The Windows
files are signed by Scramble Tools LLC, and the macOS app is notarized
by Apple.

On Linux, dreem keeps its settings in `~/.config/dreem.toml` and your
robots and objects in `~/.local/share/dreem`. On Windows it keeps them all
in `%APPDATA%\dreem`, and on macOS in `~/Library/Application Support/dreem`.
The robots, the parts catalog and the table objects come as data
files: in `/usr/share/dreem` on Linux, in `share\dreem` where dreem is
installed on Windows, and inside `dreem.app` on macOS. Each package also
has `dreem-mcp`, an MCP server that edits your robots. Importing STEP,
IGES and other CAD files into the object library needs a build with
OpenCASCADE, which these packages do not include yet; OBJ and STL files
import as usual, and robot import reads STEP assemblies without it.

dreem also comes with the dreem robots extension, for designing robots in
Blender 5.2 or later. When dreem finds a Blender without it, it asks at
its first start whether to install it there, and Settings, Robots
installs it at any time. The extension is under the GNU GPL, version 3 or
later, and its licence is inside it.

## Licence

dreem is free for any noncommercial purpose under the
[PolyForm Noncommercial License 1.0.0](LICENSE): personal research, study
and hobby use, and use by charities, schools, universities, public research
organizations and government. Using it in or for a business needs a
commercial licence from Scramble Tools. To ask for one, use the
[contact page](https://scramble.tools/contact/).

dreem includes third-party software whose licences are listed in
`THIRD-PARTY-LICENSES.txt`. Once dreem is installed, its licences are in
`/usr/share/licenses/dreem`.

Required Notice: Copyright (c) 2026 Scramble Tools (https://github.com/scrambletools)
