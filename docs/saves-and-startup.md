# Saves, high scores and repeatable startup

A normal in-game save, arcade NVRAM/high-score support and an emulator save state are different mechanisms.

- A game save/VMU records what the game itself chooses to retain. Not every arcade board persisted high scores.
- NVRAM can preserve service settings, calibration and initialized backup memory. High-score support depends on the emulator and the game.
- A save state captures emulated machine state at a point in time. It is tied to emulator/core and game versions and may include persistent device memory.

RetroArch **Close Content** ends the emulation session and ordinarily allows supported save data to flush. It does not automatically create a save state unless that feature is explicitly enabled, and it does not guarantee persistence for arcade games that lack supported saving. An Android Home press by itself may merely background the app. Force-stop/restart recovery can lose unsaved progress.

## First-boot arcade setup

The following procedures were researched against the [MAME game FAQ](https://wiki.mamedev.org/index.php/FAQ:Games) and checked locally where indicated. Translate desktop function keys into the installed core's Test/Service/Reset controls; do not assume the handheld has those keyboard keys bound.

|Game|Procedure / result|
|---|---|
|Pirate Ship|Hold Test through reset to initialize backup RAM. Boot initialization verified; controls still unresolved.|
|Slither|Use Player2 Start at the invalid-CMOS prompt. Initialization verified; controls still unresolved.|
|Konami80's AC Special|Set clock, Save and Exit, then Player1 Start. Saved setup verified; very long boot and poor speed remain.|
|The Electric Yo-Yo|Advance initial configuration with the appropriate service/F1 function. Setup survived normal exit/relaunch.|
|Space Dungeon|Advance initial setup if prompted; reference copy already booted. Separate directional-fire mapping was the useful fix.|
|Gaiapolis|Reference copy already booted. Test+Reset is the documented EEPROM-initialization remedy when that specific error occurs; do not reset healthy NVRAM unnecessarily.|
|Five-A-Side Soccer|Test+Reset moved beyond the first barrier, but later diagnostics still reported bad devices. Not a completed repair.|

Create these files on your own device. No initialized NVRAM or save files are distributed.

## Dreamcast VMUs

Allow the game to complete its own save operation, exit cleanly and cold-launch to confirm persistence. Under Defeat and Psyvariar2 retained native settings through VMU selection in the reference setup; the card-selection prompt can still appear.

Avoid automatically loading an old whole-machine state for every Dreamcast game: Flycast2.4 states can include VMU memory, potentially rolling back newer configuration or scores. Keep native saves for the ordinary titles. Battle Crust's deliberately isolated, no-VMU fixed checkpoint is a specific exception described in its game instructions.

## Recovery

Before configuration changes, back up only the relevant settings and your own saves. After recovery, merge current metadata instead of replacing the whole library with an old copy. Preserve recent review changes and favorite status. Do not distribute raw backup directories: they commonly include private information and game-derived data.
