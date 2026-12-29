// The game this launcher starts (launcher/imgui/nhl_launcher.cpp, shared with the NHL 19 port, which keeps
// its own copy of this file); nothing else in the launcher is game-specific.
#pragma once

#define GAME_NAME "NHL 20"               // shown in the window and the messages
#define GAME_PRODUCT "NHL20Native"       // the data folder: %LOCALAPPDATA%\<this>, ~/.local/share/<this>
#define GAME_TITLE_ID "CUSA15439"        // the PS4 dump the port supports
#define GAME_REGION "North America"
#define GAME_UPDATE "01.20"              // its update (APP_VER in sce_sys/param.sfo)
#define GAME_UPDATE_SHORT "1.20"          // the same, as people write it
#define GAME_REPO_URL "https://github.com/thegh0sts/NHL-20-PS4-PORT"
#define GAME_RELEASES_URL "https://github.com/thegh0sts/NHL-20-PS4-PORT/releases/latest"
#define GAME_STARTER_WINDOWS "NHL20.exe" // started with --play (the Windows launcher's game start)
#define GAME_STARTER_LINUX "nhl20.sh"    // started with --play (the Linux package's game start)
#ifdef _WIN32                            // private games between two PCs (Host server, Join server)
#define GAME_HAS_ONLINE 1
#else
#define GAME_HAS_ONLINE 0
#endif
#define GAME_HAS_OVERTIME 0              // Overtime online is NHL 19's only
#define GAME_RENDERS 4                   // 900p, 1080p, 1440p, 4K (patches/NHL20-Resolution.xml)
#define GAME_RENDER_CREDIT "Based on Kravickas's patch."
// Its languages, and the PS4's number of each.
#define GAME_LANGUAGES "English (US)", "French", "German", "Swedish", "Finnish", "Czech", "Russian"
#define GAME_LANGUAGE_IDS "1", "2", "4", "13", "12", "23", "8"
