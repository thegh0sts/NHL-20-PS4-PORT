<img width="1672" height="941" alt="EA_SPORTS_NHL_20_Recomp" src="https://github.com/user-attachments/assets/ad9ac9a2-b7e7-4d9b-97d3-55bb39d98a20" />

# NHL 20 PS4 Port for Windows

This project runs the **PS4 version** of *EA SPORTS NHL 20* natively on Windows. It isn't an emulator
running a whole console. It loads the game's own x86-64 code directly, gives it Windows versions of
the PS4 system libraries it calls, and translates its graphics to Vulkan.

NHL 20 runs on EA's Ignite engine, like NHL 19, NHL 21 and UFC 3, so this port starts from the
[NHL 21 port](https://github.com/thegh0sts/NHL-21-PS4-PORT), which grew from the
[NHL 19 port](https://github.com/thegh0sts/NHL-19-PS4-PORT-WINDOWS) (itself a fork of
[GNSB's UFC 3 port](https://github.com/GNSB/UFC-3-PS4-PORT-LINUX-WINDOWS)), and inherits their fixes.

> [!IMPORTANT]
> This project contains **no game files**. You need your own PS4 copy of the game (**CUSA15439**,
> with update 1.20), dumped from your own console. Game files, and files made from them such as
> `boot-linked.bin`, must not be shared.

> [!WARNING]
> **This is an early test version.** The game boots and plays Play Now matches, but most of it
> hasn't been tested yet. Expect bugs and crashes, and back up your saves. If
> you hit a bug, please report it **with your log and saves**: see
> [Reporting problems](#reporting-problems).

<!-- Add a screenshot here, e.g. ![NHL 20 in game](docs/screenshot.png) -->

## Status

The game boots through its menus and team select into Play Now matches, with the arena, players and
crowd drawn correctly. Everything else is still to be checked.

| Area | State |
|---|---|
| Boot, menus | Working |
| Team select | Working (3D players drawn) |
| Play Now matches | Loads into the match and plays; not tested at length |
| Saves | The profile save is created on the first start; game modes not tested yet |
| Other modes (Franchise, Be a Pro, HUT, World of Chel offline...) | Not tested yet |
| Graphics | Arena, players and menus draw correctly with NHL 19's settings |
| Frame rate | Smooth in menus and matches (the port keeps 60) |
| Controller | Detected (Xbox controller tested) |
| Local multiplayer (several controllers) | Not yet |
| Online play | Private 1v1 against a friend in Online Versus, Online Shootout and NHL Threes (beta) (see [Online](#online)) |
| Native 1440p and 4K | Working; only tested briefly, on one PC (RTX 4080 SUPER) |
| Launcher (`NHL20.exe`) | Working |
| Intel CPUs | Working: the game's AMD-only SSE4a instructions are emulated |
| Linux | Test builds only, not tested by the developer (see [Linux](#linux-test-builds)) |

## Features

- **Launcher** (`NHL20.exe`) that sets everything up and starts the game:
  - checks your game folder, and merges a base game and update dumped separately
  - game language, controller for player 1, player name
  - video: game resolution 900p, 1080p, 1440p or 4K, window or screen size, monitor, FSR 1.0
    upscaling with sharpening, FPS limit, presentation mode, fullscreen, FPS counter
  - settings profiles, trophies, save backups and six themes (see [The launcher](#the-launcher))
  - developer switches (frame statistics, Vulkan validation, shader cache, logs)
  - a Steam shortcut, and `--play` to start without the window
- **Native 1440p and 4K**: the game itself draws the bigger picture, menus included. This needs a
  strong graphics card with more than 4 GB of memory, and about 4 GB more PC memory. 900p (the PS4's size) is the default, and 1080p is
  the PS4 Pro's
- **In-game overlay** (Insert, or hold L3+R3 for a second on a controller) to change settings while you play
- **FPS overlay** with frame time and its graph, the clock, graphics memory, processor load, and the
  picture's size with what scales it. Turn it off, or set how solid its box is, in either menu
- **Hold ○ for 2 seconds** on any screen to quit: "Quit NHL 20?", ✕ yes, ○ no
- The Ignite graphics settings that make NHL 19 draw correctly, applied to NHL 20

### What carries over from the NHL 19 and 21 ports

- **Ignite graphics settings** (precise readbacks, linear readbacks, write windows off, background
  pre-upload on)
- **60 FPS throughout**: the game's requests for 30 FPS (team select, matches) are kept at 60
- **Red-zone protection**: the game's short-lived stack data is kept out of reach of Windows'
  exception handling (see [How it works](#how-it-works))
- **Save sizes that add up**, so the game doesn't think its storage is full
- **Network mode without a server**, which the game needs to get past its start-up offline
- **The NHL 21 port's fixes**: the HangMonitor crash fix, the system functions NHL 21 needed for
  its newer SDK (NHL 20's, 6.50, sits between NHL 19's and NHL 21's), and the Linux test builds

## Requirements

- Windows 10 or 11, 64-bit
- A CPU from Intel Haswell (4th generation Core) or newer, or any AMD Ryzen
- A GPU with Vulkan 1.3 support and an up-to-date driver
- Your PS4 dump of *NHL 20* with update **1.20**

### Supported version

| Serial | Region | Update | Status |
|---|---|---|---|
| **CUSA15439** | North America (UP0006) | 01.20 | Plays |

The port recognises the game by a fingerprint of its executable, so other regions or updates are
refused until they're added. Reports with a dump's serial and version are welcome: you can find
them in its `sce_sys\param.sfo` (`TITLE_ID`, `APP_VER`).

## Getting started

1. Download `NHL20Native-windows-x86_64.zip` from the
   [releases](https://github.com/thegh0sts/NHL-20-PS4-PORT/releases) and unzip it into a folder of its
   own, outside OneDrive (e.g. `C:\Games\NHL20Native`).
2. Run **`NHL20.exe`**, choose your game folder (`CUSA15439`; a `CUSA15439-patch` folder beside it is
   merged in automatically, with hard links that take no extra space), and press **Play**.
3. The first start prepares the game, which takes a minute or so. The first matches build the
   shader cache, so the first load into a match can sit on a black screen for a minute or two.

### A panel at the bottom of the picture in matches

The game expects a TV that cuts off the picture's edges, so a monitor can show a panel below the score
clock that's meant to be hidden. In the game, open **Settings > Calibration > Score Clock Calibration**,
press down until the yellow bar is gone, and confirm. It's saved with your profile.

### Where your files are

Logs go to the `logs` folder beside `NHL20.exe` (or to `%LOCALAPPDATA%\NHL20Native\logs` if that
folder can't be written, for example under Program Files; the launcher's Logs setting picks
another). Settings, saves and the shader cache live in `%LOCALAPPDATA%\NHL20Native` (paste that
into the Explorer address bar). Set `BB_DATA_DIR=.` before starting the launcher to keep everything
beside the program instead.

### Updating

Unzip the new release over the old one, or into a new folder. Your settings and saves stay in
`%LOCALAPPDATA%\NHL20Native`.

## The launcher

`NHL20.exe` opens it. It works with a mouse, a keyboard or a controller.

- **Settings** in five tabs, with a search, marks on what you've changed, and an explanation of the
  setting you point at
- **Settings profiles**, for example one for the TV and one for the desk
- **Trophies** you've unlocked, with the game's own pictures. Their names need your own PS4 trophy key:
  the launcher finds the one you've set in shadPS4, or you can add it on the page. It stays on your PC
- **Saves**: back them up, one or all, and restore them
- Six themes, each light and dark
- **Add to Steam**, **Open the old launcher** and **Open logs** in the menu beside Play

The old launcher is still needed to change controller buttons and keys. `NHL20.exe --classic` opens it
too, and it opens by itself if the new one can't start.

The code is in `launcher/imgui` (SDL3 and Dear ImGui, like the in-game menu; `game.h` holds what is
specific to NHL 20). Play starts `NHL20.exe --play`, so the game starts the same from both.

## Linux (test builds)

The code this port grew from also runs on Linux, and NHL 20 test builds for Linux are made by
GitHub (`.github/workflows/linux.yml`) as an AppImage and a tar.gz, the same way as the NHL 19
port's. The developer has no Linux PC, so **these builds have only been compiled, not run**: they're
published as pre-releases, and reports from anyone who tries them are very welcome. See
[`packaging/linux/README-Linux.md`](packaging/linux/README-Linux.md) for how to start them.

- Same game fixes and settings as the Windows version, and the AMD-only instruction emulation for
  Intel CPUs. Red-zone protection isn't needed: Linux leaves the stack's red zone alone.
- No launcher window yet, and no 1440p or 4K setting: the game folder is chosen once, and settings are in
  `~/.local/share/NHL20Native/nhl20.conf`.
- A test build is made by pushing a tag like `v0.1.0-linux-test1`: the workflow builds it and
  publishes a pre-release with `docs/release-notes/linux-test.md` as its notes. The workflow can
  also be run by hand (Actions > linux > Run workflow) to get the files without a release.

## Online

The port doesn't connect to EA's servers. By default the game starts in a network mode with no server
behind it (`BB_ONLINE_SERVER=127.0.0.1`), so it behaves like a PS4 that can't reach EA, and plays offline.

**Private 1v1 (beta):** one player hosts a small server from the Windows launcher, a friend joins, and the
match runs directly between the two PCs. You can play **Online Versus**, **Online Shootout** and **NHL
Threes** (timed periods). So far that has only been tried between two copies on one PC; two real PCs and
an online match to its end are untested. Recent Games and Stats Central show an error there, as no records
are kept.

1. **Host:** Settings > Online > **Host server**, pick your address, send it to your friend, press Play.
2. **Friend:** Settings > Online > **Join server**, type in that address, press Play after the host has.
3. **Both:** open the same mode, pick a team and start the game, the second player within 60 seconds of
   the first. In NHL Threes, both then pick players and press ready, one picks the arena, and both press
   ready again.

Both need this version, their own game with update 1.20 and different player names, and the same home
network or a VPN such as Tailscale. The host's firewall must allow TCP 42230, 40443, 40080, 10041, 10744,
10745, 17502 and UDP 17502; the match itself uses UDP 3659.

From source, two copies on one PC (one MSYS2 window each): `python3 tools/nhl20_server.py`,
`bash scripts/run-private.sh 1`, and once that one is at the main menu `bash scripts/run-private.sh 2`.

## Building from source

The port builds natively on Windows with [MSYS2](https://www.msys2.org/)'s **CLANG64** environment.

1. Install MSYS2, open the **MSYS2 CLANG64** shell and install the tools and libraries (press Enter
   at each group prompt to take all of it):
   ```sh
   pacman -S --needed git mingw-w64-clang-x86_64-{toolchain,cmake,ninja,pkgconf,python,glslang,vulkan-devel,vulkan-memory-allocator,fmt,boost,robin-map,xxhash,sdl3,zydis}
   ```
2. Clone and build:
   ```sh
   git clone --recursive https://github.com/thegh0sts/NHL-20-PS4-PORT.git
   cd NHL-20-PS4-PORT
   bash scripts/build-msys2.sh
   ```
   The first build also builds a few pinned libraries MSYS2 doesn't package (magic_enum, miniz,
   VulkanMemoryAllocator, robin-map, xbyak). Programs and their DLLs go to `out/windows/bin`.
   `BB_LTO=ON` gives a slower build and a faster game.
3. Either package it (`bash scripts/package-msys2.sh` makes `dist/NHL20Native-windows-x86_64.zip`
   with `NHL20.exe`), or run it straight from the repo: put your game dump in `nhl20\` inside the
   repo (it's in `.gitignore`, so it's never committed), then
   ```sh
   bash scripts/run-msys2.sh nhl20
   BB_SKIP_PREPARE=1 bash scripts/run-msys2.sh nhl20   # later runs: skip the preparation
   ```
   The whole log goes to `out/run.txt` as well as the terminal.

If a build stops with `error: patch failed: src/ffx_vk_fsr4_v07.c`, reset that library and build
again: `git -C gpu/third_party/fsr-vulkan reset --hard`.

### Versions and releases

The version comes from git: `git describe --tags`, so a build of the commit tagged `v0.1.0` is
version `v0.1.0`, and later commits read like `v0.1.0-3-g2abb064`. A `-dirty` ending means the build
had uncommitted changes. To make a release, tag the commit, build and package, then upload. With the
[GitHub CLI](https://cli.github.com/):

```sh
git tag v0.1.0 && git push origin v0.1.0
bash scripts/build-msys2.sh && bash scripts/package-msys2.sh
gh release create v0.1.0 dist/NHL20Native-windows-x86_64.zip --title "NHL 20 port v0.1.0" --notes-file docs/release-notes/v0.1.0.md
```

### Settings for testing

`run-msys2.sh` and the launcher set NHL 20's defaults (the same as NHL 19's and NHL 21's). Any of them
can be changed for one run by putting it in front of the command, for example
`BB_FLIP_RATE=-1 BB_SKIP_PREPARE=1 bash scripts/run-msys2.sh nhl20`.

| Variable | Default | Effect |
|---|---|---|
| `BB_READBACKS` / `BB_READBACK_LINEAR` | 2 / 1 | Reads of GPU-written memory. In NHL 19, 1 leaves a streak from bearded players' chins, and without the linear ones the players and rink render black |
| `BB_WRITE_WINDOW` | 0 | UFC 3's write windows. In NHL 19, on makes the jerseys shake |
| `BB_READ_STEP` | 1 | The game's reads next to the GPU's data run without waiting for the GPU. 0 for comparison |
| `BB_WRITE_STEP` | 0 | The same for writes. Faster, but the jerseys jitter in team select |
| `BB_HONEST_LABELS` | 1 | The game hears that GPU work is done only once it is. Keep it on with `BB_READ_STEP` |
| `BB_RING_REUSE` / `BB_READBACK_PREWAIT` | on | Reuse of equal draw data; the thread that needs GPU data waits for it. `0` turns them off |
| `BB_PREUPLOAD` | 1 | Background upload of rewritten memory to the GPU |
| `BB_FLIP_RATE` | 0 | 0: 60 FPS throughout. `-1`: the game's own choice (30 FPS in matches, as on a PS4) |
| `BB_ONLINE_SERVER` | 127.0.0.1 | The network mode without a server. Empty (`BB_ONLINE_SERVER=`) turns it off |
| `BB_REDZONE_SHIFT` | on | Red-zone protection. `0` turns it off, for comparison |
| `BB_HOLD_CIRCLE_QUIT` | 1 | Holding ○ for 2 seconds asks "Quit NHL 20?". `0` turns it off |
| `BB_SSE4A_LOG=1` | off | Logs each emulated AMD-only instruction |
| `BB_LOG_UNRESOLVED=1` | off | Logs every unhandled system call (very large logs) |
| `BB_FRAME_STATS=1` | off | Frame timing in the log |

`python3 tools/module_imports.py <module.prx>` lists what a game module needs from the system and
how much of it the port already provides.

## How it works

1. **Preparation** (`scripts/prepare.py`, `link_libc.py`, `link_modules.py`) reads the game's
   `eboot.bin` and links it with the PS4 libraries the game ships (`libc.prx`, `libSceFios2.prx`)
   into one image, `boot-linked.bin`. `game_check.py` identifies the game by a fingerprint of its
   executable (profile `nhl20`), `gen_import_names.py` names the system functions it imports, and
   `content_profile.py` records its content details. The launcher runs these on each start.
2. **The loader** (`sacredfire-game.exe`, `src/`) maps that image into memory and runs the game's
   code natively. Each call into a PS4 system library (kernel, threads, files, saves, pads, audio,
   video output, network and so on) goes to a Windows implementation in `src/runtime_*.c`.
3. **Red-zone protection:** PS4 code may keep data in the 128 bytes just below its stack pointer.
   Windows writes its exception information there whenever an instruction faults, and the port's
   GPU memory tracking makes the game fault often, on purpose. At start-up the loader moves the
   game's red-zone accesses 64 KiB lower, out of reach (about 11,750 in NHL 20), leaving
   stack-switching code alone.
4. **AMD-only instructions:** the PS4's CPU has AMD's SSE4a extension, which Intel CPUs lack. When
   the game uses one, the loader catches the error and carries out the instruction itself
   (`src/platform/sse4a.inc`).
5. **Graphics** go through a Vulkan backend based on [shadPS4](https://github.com/shadps4-emu/shadPS4)'s
   `video_core` (`gpu/`), which translates the game's GNM command buffers and shaders to Vulkan.

## Reporting problems

The port is at a very early stage, and bug reports are the fastest way to get problems fixed. Open
an issue with:

- your CPU, GPU and driver version, and Windows version
- what happened, in which mode and where (menu, face-off, intermission...), and what you were doing
- the log of that session: the newest file in the `logs` folder beside `NHL20.exe` (or
  `out/run.txt` when running from the repo)
- **your saves**, so the bug can be reproduced: zip the `user` folder in
  `%LOCALAPPDATA%\NHL20Native` (or in the repo); the `cache` folder inside can be left out, it's
  only the shader cache

Please don't attach game files or anything from the `out` folder other than `run.txt`: they're made
from the game and can't be shared. Saves are fine to share: they hold only your progress and settings.

## Version history

### v0.1.7 (2027-01-01)

- **Private 1v1 against a friend (beta)**: Online Versus, Online Shootout and NHL Threes, without EA's
  servers or an account. One player hosts, the other joins (Settings > Online > Host server / Join server)
- The host can write their own welcome text for the "Connect with the NHL" screen

### v0.1.6 (2026-12-26)

- Two crash fixes from NHL 21: "Device lost" from lighting effects that ran too long, and one when
  opening a menu after a long session
- Less waiting for the graphics card and less graphics memory traffic (from NHL 19 and NHL 21)
- The in-game menu opens by **holding** L3+R3 for a second, so not by accident during play

### v0.1.5 (2026-12-23)

- **New FPS overlay**: frame time graph, clock, graphics memory, processor load, and the picture's size
  with what scales it. How solid its box is can be set
- The launcher says that 1440p and 4K need a graphics card with more than 4 GB of memory, and names the
  right update (1.20)

### v0.1.4 (2026-12-23)

- **Native 1440p and 4K**: Game resolution is now 900p, 1080p, 1440p or 4K, and the game itself draws
  that size, menus included. The patches are based on Kravickas's for NHL 19
- PS4 Pro mode is now simply Game resolution **1080p**. If you had it on, you start at 1080p
- **New launcher**: tabs across the top, settings profiles, trophies, save backups, a search and six
  themes (see [The launcher](#the-launcher))
- The language list has the seven languages NHL 20 really has
- Removed: v0.1.3's AMD FSR 3.1 option, which never worked in this game

### v0.1.3 (2026-12-22, withdrawn)

- Withdrawn the same day: its new option, AMD FSR 3.1, never started in the game and only turned
  FSR 1.0 off. If you have v0.1.3, set Upscaling to FSR 1.0; everything else is as in v0.1.2

### v0.1.2 (2026-12-06)

- Fixed: missing reflections on the ice (the same fix as the NHL 19 port's v0.3.2)
- Fixed a rare crash in the graphics code (a texture looked up after it had been moved)
- The SimThread crash fix of v0.1.1 is narrower: only the stack accesses that must stay together
  are left alone, so the rest of those functions stays protected

### v0.1.1 (2026-11-18)

- Fixed the SimThread crash ("Guest fault ... at guest offset 0x710df7")

### v0.1.0 (2026-11-15)

First test release of the NHL 20 port.

**Game**
- Boots through the menus into Play Now matches; the profile save is created as on a PS4
- **Hold ○ for 2 seconds to quit:** a "Quit NHL 20?" box appears on any screen; ✕ (or Enter) quits,
  ○ (or Esc) goes back to the game. A short press of ○ still goes back a screen as usual.
  `BB_HOLD_CIRCLE_QUIT=0` turns it off

**Launcher**
- `NHL20.exe`: checks for NHL 20 CUSA15439 with the 1.20 update (merging a separate update folder
  automatically), and starts it with NHL 20's settings
- Settings and saves in `%LOCALAPPDATA%\NHL20Native`; logs in a `logs` folder beside `NHL20.exe`

**Under the hood**
- Started from the NHL 21 port (v0.1.1): red-zone protection, precise readbacks, 60 FPS throughout,
  realistic save sizes, the depth/stencil and HangMonitor fixes, Linux test builds
- `nhl20` profile: NHL 20 CUSA15439 (North America) 1.20 recognised by a fingerprint of its
  executable; the base game (1.00) is recognised as missing the update

**Known issues**
- Most modes, and matches played to the end, are untested
- The first match after a new install opens on a black screen while the shader cache is built
- One local player only; online play is private 1v1 only (beta); only the North American 1.20 version is recognised

## Credits

This port is built on the work of:

- The **[NHL 21 port](https://github.com/thegh0sts/NHL-21-PS4-PORT)**, which this project starts
  from, and the **[NHL 19 port](https://github.com/thegh0sts/NHL-19-PS4-PORT-WINDOWS)** it grew from
- **[GNSB](https://github.com/GNSB/UFC-3-PS4-PORT-LINUX-WINDOWS)**'s UFC 3 port, which the NHL 19
  port is a fork of
- **SacredFire** (T3CHNOLOG1C): the loader and launcher the UFC 3 port grew from
- **bbport** (deadinside28): the original native PS4 loader approach
- **[Kravickas](https://github.com/Kravickas/ps4_cheats)**: the NHL 19 resolution patch that NHL 20's
  1440p and 4K are based on
- **[shadPS4](https://github.com/shadps4-emu/shadPS4)**: the Vulkan graphics backend and much PS4 knowledge
- SDL3, Dear ImGui, Vulkan, Zydis, xxHash, fmt, sirit, LibAtrac9, miniz, AMD FidelityFX FSR and
  others: see [`licenses/`](licenses/)

## Licence

This project is free software, licensed under the **GNU General Public License v2.0 or later**: see
[`LICENSE`](LICENSE). Third-party components keep their own licences, listed in [`licenses/`](licenses/).

## Legal

This is a fan project and is not affiliated with, endorsed by or connected to Electronic Arts, EA
SPORTS, the National Hockey League, the NHL Players' Association or Sony Interactive Entertainment.
*NHL*, *EA SPORTS* and *PlayStation* are trademarks of their respective owners. The project contains
no copyrighted game code or assets; it only runs a copy of the game you dumped yourself from a
console you own.
