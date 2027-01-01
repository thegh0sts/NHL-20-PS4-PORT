# NHL 20 native PC port — Windows

This archive runs **EA SPORTS NHL 20** (PlayStation 4, `CUSA15439`, North America, update **1.20**) as a
native Windows program. It's built from the [NHL 20 port](https://github.com/thegh0sts/NHL-20-PS4-PORT)
and **contains no game files**: you need your own PS4 copy of the game, dumped from your own console.

This is an early test build: expect bugs, and back up your saves.

## Requirements

- Windows 10 or 11, 64-bit
- A CPU from Intel Haswell (4th generation Core) or newer, or any AMD Ryzen
- A GPU with Vulkan 1.3 support and an up-to-date driver
- The game: the base folder `CUSA15439` and the 1.20 update next to it, e.g.
  `PS4\CUSA15439` and `PS4\CUSA15439-patch` (also `-PATCH`, `-update`, `_patch`). They are
  merged automatically into `CUSA15439-merged` with hard links (no extra space on NTFS).
  A folder with the update already merged in works too.

## Starting

1. Unzip the archive into a folder of its own, outside OneDrive (e.g. `C:\Games\NHL20Native`).
2. Run **`NHL20.exe`**, choose the `CUSA15439` folder, press **Play**.
3. The first start prepares the game (a minute or so), and the first matches build the shader
   cache, so the first load into a match can sit on a black screen for a minute or two.

Settings, saves and the shader cache live in `%LOCALAPPDATA%\NHL20Native`.

**Game resolution** (Settings > Graphics) is what the game itself draws: 900p (the PS4's size), 1080p
(the PS4 Pro's), 1440p or 4K. 1440p and 4K need a strong graphics card and about 4 GB more memory; if
the game stutters or doesn't start, choose a smaller size.

To change controller buttons and keys, choose **Open the old launcher** in the menu beside Play.

## In game

- **Insert**, or hold **L3+R3** for a second on a controller: the overlay, to change settings while you play
- **Hold ○ (B on Xbox) for 2 seconds** on any screen: "Quit NHL 20?" — ✕ / A (or Enter) quits,
  ○ / B (or Esc) goes back to the game. A short press of ○ still goes back a screen as usual

- **A panel at the bottom of the picture in matches?** In the game: Settings > Calibration > Score
  Clock Calibration. Press down until the yellow bar is gone, then confirm

## Online

The port doesn't connect to EA's servers. For a **private 1v1** with a friend (beta), both on the
same home network or a VPN such as Tailscale:

1. **Host:** Settings > Online > **Host server**, pick your address, send it to your friend, press **Play**.
2. **Friend:** Settings > Online > **Join server**, type in that address, press **Play** after the host has.
3. **Both:** open the same mode, pick a team and start the game, the second player within 60 seconds of the first.

- **Online Versus** and **Online Shootout**: that's all.
- **NHL Threes**, timed periods: once you've found each other, both pick players and press ready, one of you picks the arena, then both press ready again.
- **NHL Threes**, race to goals: set up, but nobody has played it yet. Tell us how it goes.

**Recent Games and Stats Central show an error** on a private server: it keeps no records. Close the message and carry on.

Both need the same version of this port and different player names. If Windows Firewall asks about Python or the game, allow both, on both PCs.

## Problems

Logs go to the `logs` folder beside `NHL20.exe` (or to `%LOCALAPPDATA%\NHL20Native\logs` if that
folder can't be written). If the game crashes, report it on the project's GitHub issues with the
newest `.log` from there and your saves (zip `%LOCALAPPDATA%\NHL20Native\user`, leaving out
`cache`). Please don't attach game files.

If Windows blocks the launcher, unblock the zip (Properties > Unblock) before extracting.

## Legal

A fan project, not affiliated with or endorsed by Sony Interactive Entertainment, Electronic Arts,
the NHL or the NHLPA. GPL-2.0-or-later; third-party licences are in `licenses\`.
