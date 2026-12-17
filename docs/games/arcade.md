# Arcade setup and demanding titles

Use the exact route below as a starting point. Core aliases are explained in [setup](../setup.md). A blank/default Dawn route in the reference resolves to bundled FBNeo; it does not mean the additional FBNeo build. Game identifiers differ across core generations: the legacy Gekirindan route is `gekirido`, while newer MAME uses a different family naming scheme.

|Game / identifier|Reference core|Dawn CPU|Evidence / qualification|
|---|---|---|---|
|DonPachi (US) (`donpachi`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|DoDonPachi (World, 1997 2/ 5 Master Ver.) (`ddonpach`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|ESP Ra.De. (World, 1998 4/22 International Ver.) (`esprade`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|Guwange (Japan, 1999 6/24 Master Ver 16:55) (`guwange`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|Dangun Feveron (Japan, 98/09/17 VER.) (`dfeveron`)|MAME 2003-Plus|inherit|owner working list; not independently re-benchmarked. |
|Air Gallet (Europe) (`agallet`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|Mazinger Z (World) (`mazinger`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|Mushihime-Sama (Japan, 2004/10/12.MASTER VER.) (`mushisam`)|FinalBurn Neo (additional Dec 2026 build)|performance|some slowdown; enjoyable in our play. |
|Mushihime-Sama Futari Ver 1.5 (Japan, 2006/12/8.MASTER VER. 1.54.) (`futari15`)|FinalBurn Neo (additional Dec 2026 build)|performance|slowdown in later play; earlier short checks were too optimistic. |
|Mushihime-Sama Futari Black Label - Another Ver (World, 2009/11/27 INTERNATIONAL BL) (`futaribl`)|FinalBurn Neo (additional Dec 2026 build)|performance|slowdown in later play; earlier short checks were too optimistic. |
|Espgaluda II (Japan, 2005/11/14.MASTER VER.) (`espgal2`)|FinalBurn Neo (additional Dec 2026 build)|performance|slowdown in later play; earlier short checks were too optimistic. |
|DoDonPachi Dai-Fukkatsu Ver 1.5 (Japan, 2008/06/23 MASTER VER 1.5) (`ddpdfk`)|FinalBurn Neo (additional Dec 2026 build)|performance|slowdown in later play; earlier short checks were too optimistic. |
|DoDonPachi II - Bee Storm (World, ver. 102) (`ddp2`)|FinalBurn Neo (additional Dec 2026 build)|performance|short device check; not a full playthrough. |
|DoDonPachi Dai-Ou-Jou (Japan, 2002.04.05.Master Ver, 68k Label V101) (`ddpdoj`)|FB Alpha (bundled)|inherit|owner working list; not independently re-benchmarked. |
|Ketsui: Kizuna Jigoku Tachi (2003/01/01. Master Ver.) (`ket`)|FB Alpha 2012|inherit|owner working list; not independently re-benchmarked. |
|Espgaluda (2003/10/15 Master Ver) (`espgal`)|FinalBurn Neo (bundled)|inherit|owner working list; not independently re-benchmarked. |
|Gekirindan (Japan) (`gekirido`)|MAME 2003 (0.78)|inherit|owner working list; not independently re-benchmarked. |
|Space Invaders '95: The Attack Of Lunar Loonies (Ver 2.5O 1995/06/14) (`spcinv95`)|FinalBurn Neo (additional Dec 2026 build)|performance|playable with some slowdown; sound off is not a requirement. |
|Cyvern - The Dragon Weapons (US) (`cyvern`)|FinalBurn Neo (additional Dec 2026 build)|inherit|short device check; not a full playthrough. |
|Gain Ground (World, 3 Players, Floppy Based, FD1094 317-0058-03d Rev A) (`gground`)|FinalBurn Neo (additional Dec 2026 build)|performance|short device check; not a full playthrough. |
|Space Dungeon (`sdungeon`)|FinalBurn Neo (additional Dec 2026 build)|inherit|user gameplay approval. |

## CV1000

All the CV1000 titles we tried have slowdown on the Zero40. Mushihimesama was the least troublesome and enjoyable in our play; the others listed on the front page remain too compromised to recommend as working well. Earlier short checks looked better than later play, especially around bombs and bosses.

Our FBNeo fragments record the options we tried, including RetroArch threaded video and, in some core options, Thread Blitter. Those are separate controls. The fragments are useful starting points, not a fix for CV1000 performance. Spelunkomp has not yet provided a full-speed displayed alternative here.

## PGM and other boards

DoDonPachiII uses the additional FBNeo build and Performance. Ketsui uses FB Alpha2012, Dai-Ou-Jou uses bundled FB Alpha, and Espgaluda uses bundled FBNeo in this snapshot. Do not replace them all with one newer core just because they share a board family.

Gain Ground uses additional FBNeo, Performance and threaded video. Cyvern uses additional FBNeo with inherited CPU policy. Gekirindan's older MAME2003 route is retained. The exact options matter more than a blanket “newest emulator” recommendation.

Space Invaders '95 is playable with some slowdown. Turning sound off was only an idea, not a confirmed requirement. Keep sound on unless you want to compare it yourself.

## Space Dungeon: movement and directional fire

Keep the D-pad for movement. The successful reference map uses physical X=fire up, B=fire down, Y=fire left and A=fire right. Holds fire continuously; combinations permit diagonal fire. The supplied [game remap](../../settings/retroarch/remaps/FinalBurn%20Neo/sdungeon.rmp) contains the recorded RetroPad action indices. Those indices are core/controller-specific; test actual directions before saving.

## Initial setup and long boots

Some apparent failures need initialized backup RAM or service settings. Follow [saves and startup](../saves-and-startup.md). Completing initialization does not necessarily fix speed or controls. Several older startup/control problems were resolved later; check the current [SLOW notes](../unresolved-games.md) rather than treating an old failed boot as permanent.

## Applying an override without losing existing settings

Find the relevant files using `python3 tools/show_game.py TITLE` from the repository root. Save a game override/options file through RetroArch first, then merge only the documented keys. Do not replace an entire core configuration, erase existing NVRAM or overwrite personal saves. Keep the game under review until the owner accepts gameplay, sound and controls.
