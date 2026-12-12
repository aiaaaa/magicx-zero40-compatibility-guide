# Setup and reference versions

Start with one game, preserve its existing settings, and change one thing at a time. The provided settings are merge fragments, not replacements for a working configuration or SD card image. This project supplies neither games nor firmware/BIOS files.

## Reference environment

| Component | Reference |
|---|---|
| Handheld | MagicX Zero40; Allwinner A133, four Cortex-A53 cores |
| GPU / OS | PowerVR Rogue GE8300; Android10 |
| Display |480×800 portrait|
| Launcher |Custom Dawn1.04; game work mostly completed on custom1.02|
| RetroArch |1.20-series Android arm64 reference setup|
| Dreamcast |Flycast2.4 engine; local Android presentation/control adaptations|
| X68000 |PX68k arm64 core, C68K fast CPU emulation|
| Spelunkomp experiment |v0.10.4-beta.1, commit `f4e1965c43eead4797b69058a582282073783758`|

Additional core aliases were local names, not separate upstream products. `fbneo2026` means an additional December2026 arm64 FinalBurn Neo build, preserved alongside the bundled `fbneo`. `mame2026` means an additional current MAME arcade core. Do not assume a current nightly is the same build simply because it has the same filename.

| Core alias | Recorded binary SHA-256 |
|---|---|
|`fbneo2026`|`c265fcf5477696c0e663b66328b65d40a4d620f424c5fe31ecbeffb206aad313`|
|`mame2026`|`d310aae2173b926ec0923876607145f7f432b45fbd0586c57321ac6d393e15b5`|

These identify emulator binaries, not game data. Obtain emulator software through its upstream project/RetroArch distribution; record your actual version/hash. Existing `fbalpha`, `fbalpha2012`, `mame2003`, `mame2003_plus` and `mame2010` routes were deliberately retained where they worked. A new core is not automatically faster or compatible with the same game revision. [Libretro's FBNeo documentation](https://docs.libretro.com/library/fbneo/) describes core compatibility and configuration.

## CPU presets

For one game in Dawn's ordinary source list, open its game settings (Y on the reference controller), find the CPU/power mode setting, choose **Performance**, save and launch it normally. Menu wording can vary by Dawn build. Check that the per-game value persisted. Use Dawn's global CPU setting only if intentionally changing the default for every inheriting entry.

| Scope | Inherit | Power save | Balanced | Performance |
|---|---:|---:|---:|---:|
|Per-game `cpuMode`|0|1|2|3|
|Global `system.Cpu_mode`|—|0|1|2|

Do not copy the per-game number into the global field. [Machine-readable reference](../settings/dawn/cpu-mode-reference.json).

On the examined firmware, Power save requests1008–1200MHz, Balanced1200–1800MHz, and Performance1800–1800MHz. These are requested CPU policy limits: thermal or power constraints can reduce the actual clock. Performance does not unlock a higher maximum than Balanced. The CPU preset code was unchanged between the examined Dawn1.02 and1.04 builds. No GPU clock modification, overclock or Turnip installation is part of this guide.

The reference setup inherited the normal global policy for many games, including the approved Dreamcast entries. Do not rewrite that history as “every test used Performance.” Demanding arcade entries explicitly marked Performance should reproduce that choice. Raising clocks is not a fix for bad controls, missing initialization, incompatible game revisions or a graphics bug.

## Adding a title and applying settings

1. Identify your exact version and the corresponding emulator/core. Keep the original files and saved progress untouched.
2. Install/register an additional emulator separately if needed. A label such as `flycast-tate-sa` is a local Dawn launch route, not an emulator you can select before registering it.
3. Add the game to a temporary review collection. Record its route, CPU setting and orientation. Do not replace an entire `Games.json` with someone else's catalogue.
4. In RetroArch, use a **game override** for presentation/performance settings and a **game options file** for core options. A controller remap is a third, separate file. Save these while the intended game/core is active.
5. Merge the matching fragments from [settings](../settings/README.md). The folder uses the core's displayed library name, which can differ from its binary alias.
6. Exit normally and relaunch. Check movement, sustained fire/jump, pause, exit, orientation, save persistence and a busy scene. Preserve the user's controls; a script should not launch a game without permission.
7. Promote only after acceptance. Keep the exact tested version/settings and a route back to the previous configuration.

For a custom Dawn install, preserve the same signing identity for in-place updates. Android versionCode and signing certificates constrain rollback; an APK copy alone does not prove downgrade works. Our custom1.04→prior custom1.02→1.04 roundtrip used matching certificates and compatible version codes. That procedure is not proof that any stock/custom APK pair can be swapped without losing data. Do not uninstall or clear data to work around a signature mismatch casually.

Official launcher reference: [Zero40 Dawn1.04 release](https://github.com/Magicx-Breeze/Zero40/releases/tag/Zero40_Dawn_1.04). This guide does not distribute a customized Dawn APK.
