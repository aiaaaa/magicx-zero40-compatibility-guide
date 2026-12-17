# Dreamcast setup

The original seven entries used [Flycast2.4](https://github.com/flyinghead/flycast/releases/tag/v2.4). The reference Android app was adapted for a top-aligned portrait game surface and, in Battle Crust, a controller alias. The native engine was unchanged. No APK, game data, VMU, save state or artwork is included here.

## Shared baseline and limitations

[reference-performance.ini](../../settings/flycast/reference-performance.ini) records the selected numeric/boolean settings, excluding device-specific paths, accounts and unrelated games. Important observations: dynarec enabled; SH4 clock100; render resolution480; threaded rendering enabled; DSP disabled; framebuffer emulation, fog and modifier volumes disabled; `pvr.AutoSkipFrame=2`; vsync disabled. These are compromises in the accepted setup, not a fidelity recommendation for every game. The raw renderer value `pvr.rend=4` is recorded rather than silently translated across potentially different builds; verify the corresponding renderer label in your exact version.

Automatic frame skipping means a near60 FPS display does not prove every unique frame was rendered. The acceptance evidence here is the owner's play experience. For later-generation games, you can try Dawn’s Performance setting; we have not compared modes extensively.

## Per-game rotation and boot requirements

|Game|Reference disc ID|Native mode / additional setup|Persistence|
|---|---|---|---|
|Battle Crust|T0000|Cycle the game's display mode to the fourth upright configuration; Flycast Rotate90 on. Select aliases R for credits in the local adaptation.|Fixed local startup state in a separate no-VMU profile; instructions below.|
|DUX|T0000|Flycast Rotate90 on; approved top-aligned presentation. Shares its disc ID with Battle Crust.|Ordinary launch; no shared automatic startup state.|
|Gunbird2|T1213M|Native vertical mode used in the review, Flycast Rotate90 on; nearest-neighbor texture filtering accepted.|Keep normal game/VMU settings. Recheck the visible native mode label in your release.|
|Ikaruga|T38706M|Native Vertical2; Flycast Rotate90 on; game-specific quarter-turn input map.|Use native game saving; no fixed autoload state enabled.|
|Neo XYX|MK1014|Native ARCADE mode; VGA cable (`Dreamcast.Cable=0`), Rotate90 on, nearest-neighbor filtering.|Reference used a working CUE plus its own complete tracks after container-related trouble.|
|Psyvariar2|T9907M|Native Vertical0 plus Rotate90 on; accepted borders and occasional small dips.|Native configuration/ranking saved; card-selection prompt may remain.|
|Under Defeat|T46705M|Native Type4, Control Rotation OFF; Flycast Rotate90 on.|Settings saved to VMU A1 and recognized after selecting that card on a fresh launch.|

Use [game-rotation.ini](../../settings/flycast/game-rotation.ini) only for matching IDs. `TextureFiltering=1` is the recorded forced nearest-neighbor choice for Gunbird2 and Neo XYX. DUX and Battle Crust both usingT0000 is why one game's state/setting changes must not be applied blindly to the other.

Neo XYX and DUX had container/track handling issues in the reference setup. Correcting the CUE/track layout allowed them to work; that does not establish that every CHD is unsupported. Preserve every track and check the CUE's relative filenames. The guide does not supply or locate those files.

## Ikaruga controls

The example [Ikaruga mapping](../../settings/flycast/ikaruga-portrait-controls.cfg) rotates directions only for its game ID. On the reference Android key codes: physical Up19→game Right, Down20→Left, Left21→Up, Right22→Down. Analog directions were rotated consistently. Preserve face-button assignments and the shared default mapping. Confirm each physical direction in play; the correct result depends on your native display mode and controller layout.

## Battle Crust: create your own boot-and-go checkpoint

1. Give Battle Crust a separate emulator profile/app data area, preserving the ordinary Flycast profile and its VMUs. A custom package is one way; no such package is distributed here.
2. In that isolated profile, detach the VMUs. Keep the controller connected. Do not detach or erase cards from the shared profile.
3. Start the game, cycle its native display modes to the accepted upright orientation, and return to the initial menu. The reference checkpoint has Game Start selected, initial three credits and score0, before starting a run.
4. Save a state in slot0 internally (Slot1 in the reference UI). Create this state with your exact game and Flycast build.
5. Enable `Dreamcast.AutoLoadState=yes`, leave `Dreamcast.AutoSaveState=no`, and select slot0. See [the isolated-profile fragment](../../settings/flycast/battle-crust-startup.ini).
6. Exit normally and cold-launch twice. Both launches must return upright without rotation input and must leave the shared profile's VMUs unchanged.

This is a fixed fresh-session checkpoint, **not resume-last-session saving**. Returning to it discards subsequent run progress/high scores contained only in that state. Do not overwrite it accidentally or enable the same behavior globally. To disable it, turn off AutoLoadState in the isolated profile.

The local input adaptation maps Android Select109 to R103, on both press and release, for Battle Crust only. Ordinary R still works. A native control mapping achieving the same behavior is preferable if available; otherwise the agent implementation notes describe the scope of the app change. It is not a generic swap for all Dreamcast games.

## Presentation

The accepted geometry places gameplay480×640 at the top of the480×800 screen. Reproducing that layout required adjusting Flycast's Android view/surface presentation; the INI files alone do not implement it. The lower strip can remain blank. The guide makes no universal integer-scaling claim and includes no images or their locations.

## Later fixes and remaining slow entries

Ghost Blade was later accepted with some frame skipping on a separate, newer Flycast development build with full-MMU support. Its working setup used real BIOS mode, including the per-game `UseReios=no` setting, and rotation. Keep that setup separate from the original Flycast 2.4 profile and its saves; the older unsuccessful Redream trial is no longer the current result.

Karous, Radirgy, Shikigami no Shiro II, Triggerheart Exelica and Trizeal remain in SLOW. Trying Redream did not produce an accepted result for those. See the [current review notes](../unresolved-games.md).
