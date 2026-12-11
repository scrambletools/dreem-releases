# dreem

dreem is an interactive 3D real-time robot simulator for tsLAN robot control
networks. It shows a robot's joints, actuators, sensors and on-body network
in 3D, runs it under physics at a table with things to pick up, and lets a
VR headset or a recorded motion drive it. It comes with four example robots
(a humanoid, an arm, a dual-arm torso and a quadruped) to explore and edit.

This repository holds dreem's releases and its website,
[dreem.run](https://dreem.run). dreem's source code is not public.

## Requirements

- Linux on x86_64 with glibc 2.39 or later (Ubuntu 24.04, Debian 13,
  Fedora 40 and Arch Linux, or newer)
- A GPU with a Vulkan driver
- Wayland or X11

## Install

Download the file for your system from the latest release, then:

| System | Command |
|---|---|
| Debian, Ubuntu | `sudo apt install ./dreem_VERSION-1_amd64.deb` |
| Fedora | `sudo dnf install ./dreem-VERSION-1.x86_64.rpm` |
| Arch Linux | `makepkg -si` in the folder holding the release's `PKGBUILD` |
| Any other | unpack `dreem-VERSION-x86_64-linux.tar.gz` and run `usr/bin/dreem` |

`SHA256SUMS` in each release lists every file's checksum.

dreem keeps its settings in `~/.config/dreem.toml` and its robots in
`~/.local/share/dreem/robots`. Importing STEP, IGES and other CAD files
into the object library needs a build with OpenCASCADE, which these
packages do not include yet; OBJ and STL files import as usual, and
robot import reads STEP assemblies without it.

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
