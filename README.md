# MagicX Zero40 Compatibility Guide

A practical guide to getting more demanding TATE games running on the MagicX Zero40, and adding vertical games from your own collection that were missing from the STOCK setup.

This is a settings guide, not a ready-made device image. You bring your own games and apply the settings that fit your setup. The aim is to save a lot of manual trial and error, while explaining the occasional compromise needed on this small handheld.

This is neither a completionist list nor a promise of perfect emulation. This guide generally kept games that reached their expected system frame rate, or stayed close enough in the scenes we played. Some games were approved through hands-on play; others passed only short startup/gameplay checks. **“Working” does not mean every stage has been tested.** Original arcade slowdown, skipped frames and emulator performance are different things; see [how we judge results](docs/testing.md).

If you know another title that works, or have better settings for one listed here, please open an issue. Include the emulator version, settings and the scene tested. Contributors will be credited for findings incorporated into the guide.

Only original documentation, settings and small maintenance tools are included. There are no game files, BIOS files, APKs, artwork, artwork locations, save states, personal saves or game-download instructions. Project links below are credits, not a bundled media collection. This guide explains display geometry without distributing images or pointing to individual artwork.

## Projects that made this possible

- **[anthonycaccese's MagicX Zero 40 RetroArch overlays](https://github.com/anthonycaccese/magicx-zero-40-retroarch-overlays)** — the community work behind the vertical arcade overlay/marquee approach. 
- **[wjhrdy's Downwell gamepad patch](https://github.com/wjhrdy/downwell-gamepad-patch)** — the foundation for physical controls in Downwell. Our additional changes suppress unwanted Up/Down actions.
- **[Spelunkomp by tmcleroy](https://github.com/tmcleroy/spelunkomp)** — native recompilations of supported Cave CV1000, Cave 68000 and IGS PGM games. Its game code is translated ahead of time; describing the whole project simply as dynamic recompilation would be misleading. Our Zero40 experiments are documented below and do not establish a full-speed solution yet, but if you know more please reach out, I consider this a potential avenue with enough customization to the zero40 hardware.
- **[Libretro / RetroArch](https://www.retroarch.com/), [FinalBurn Neo](https://github.com/finalburnneo/FBNeo), [MAME](https://www.mamedev.org/) and [Flycast](https://github.com/flyinghead/flycast)** — the emulator projects doing the underlying work.

## Working games

These are the working highlights from our setup, with the exceptions noted below. Exact routes matter: a working arcade version does not establish that its console port works, or vice versa.

### Android APK

- Downwell
- A Slight Chance of Sawblades

### Dreamcast

- Battle Crust
- DUX
- Gunbird 2
- Ikaruga
- Neo XYX
- Psyvariar 2 — generally 60 FPS with small slowdowns
- Under Defeat
- Ghost blade - some frame skipping but enjoyable

These used Flycast 2.4 with game-specific rotation and, for the finished layout, a custom Android presentation layer. Battle Crust also needs its own locally created startup checkpoint for our boot-and-go setup. See the [Dreamcast instructions](docs/games/dreamcast.md); stock Flycast plus an INI file alone does not reproduce every presentation change.

### Sega Saturn

- Kyukyoku Tiger II Plus (minor slowdown)
- Sonic Wings (minor slowdown)

### Sharp X68000

- Cho Ren Sha 68K

### Arcade hardware: demanding TATE titles

**Cave 68000 family / related hardware**

- DonPachi
- DoDonPachi
- ESP Ra.De.
- Guwange
- Dangun Feveron
- Air Gallet — Banpresto/Banpresto-era hardware using the Cave driver family; not a Cave-developed game.
- Mazinger Z — likewise grouped by the emulation hardware family, not developer.

**Cave CV1000** (all Cave 1000 games have slowdown)

- Mushihimesama (least slowdown on system, enjoyable)

**IGS PGM**

- DoDonPachi II: Bee Storm
- DoDonPachi Dai-Ou-Jou
- Ketsui
- Espgaluda

**Taito F3**

- Gekirindan — the tested legacy route uses the `gekirido` identifier and MAME 2003.
- Space Invaders '95 — a bit of slowdown

**Kaneko Super Nova**

- Cyvern

**Sega System 24**

- Gain Ground

### TATE games that were added manually

**See the separate [441-entry additions list](docs/manually-added-games.md)** and [settings files](settings/README.md). That is 432 arcade entries, seven Dreamcast games, Sawblades and Cho Ren Sha 68K beyond our original 480-entry TATE snapshot. It is not a promise that every retail card has the same starting list, or that every entry is a unique game.

## Games that are not working acceptably in our current setup

This means **unresolved on the tested setup**, not “impossible on Zero40.” Some fail on speed; others still need startup, graphics or control work. The [complete 58-entry OMIT document](docs/unresolved-games.md) includes the titles missing from this shorter list and the reason each was retained.

### Sega Dreamcast

- Ghost Blade
- Karous
- Radirgy
- Shikigami no Shiro II / Castle of Shikigami 2
- Triggerheart Exelica
- Trizeal

Trying Redream did not produce an accepted result for these. Performance mode did not rescue Radirgy or Karous in the owner's checks.

### Sega Saturn

- Shienryuu
- Layer Section / RayForce
- Kyuukyoku Tiger II Plus
- Skull Fang
- Crimewave
- Sonic Wings Special

No Saturn title was confirmed for the working list. These are the attempted titles.

### Taito G-NET — PlayStation-derived

- Psyvariar: Medium Unit
- Psyvariar Revision
- Shikigami no Shiro
- XII Stag
- Space Invaders Anniversary

### Sony ZN-1 family — PlayStation-derived

- Brave Blade
- Aero Fighters Special

### Namco System 12 — PlayStation-derived

- Tenkomori Shooting

### Konami System 573 — PlayStation-derived

- Konami 80's AC Special

### Cave CV1000

- Muchi Muchi Pork!
- Espgaluda II
- Mushihimesama Futari 1.5
- Mushihimesama Futari Black Label
- Ibara
- Ibara Kuro Black Label
- Pink Sweets
- DoDonPachi Dai-Fukkatsu Black Label (too much slowdown)
- DoDonPachi Dai-Fukkatsu 1.5 (slowdown on bombs and some bosses)

### Taito F3

- Gunlock / RayForce
- Grid Seeker
- Twin Cobra II

### Kaneko Super Nova

- Sengeki Striker

### Sega System 24

- Scramble Spirits

### Sega ST-V

- Shienryu

### IGS PGM2

- DoDonPachi Dai-Ou-Jou Tamashii

### Namco NB-1

- Nebulas Ray

### Konami Polygonet hardware

- Poly-Net Warriors
- Polygonet Commanders

### Hyperstone-based hardware

- G-Stream G2020
- X2222

Other OMIT entries include Pirate Ship, Slither, Block Gal, Draco, Gaiapolis and several games needing first-boot initialization. These remain visible in the [full review list](docs/unresolved-games.md), rather than being silently dropped.

## Other improvements to the Zero40

**CPU presets.** Use Dawn's per-game Performance setting for demanding games that benefit from it. It requests a 1.8 GHz minimum and maximum on this device; thermal/power management can still reduce actual clock speed. It is the supported preset, not an overclock. We kept lighter games on the inherited policy rather than forcing everything to Performance. [Instructions and numeric mappings](docs/setup.md#cpu-presets).

**Portrait layout.** The reference layout places a 480×640 gameplay area at the top of the 480×800 screen, leaving a 160-pixel strip below. This is a layout target, not a claim of pixel-perfect integer scaling for every game. RetroArch overrides and standalone-emulator presentation need different handling. [Display setup](docs/display.md).

**CRT filtering.** A light CRT filter is optional. Our measured preset was **CRT Geom-mini**. Five short A/B checks found no sustained FPS loss in the tested scenes; this does not establish zero GPU or battery cost. The guide keeps the existing shaders in the emulator and distributes no shader artwork. [Measured results](docs/display.md#crt-filter).

**Dawn and Android usability.** Our setup also explored:

- Darker launcher, launch/return screens and Android backgrounds, with less bright flashing between screens.
- Optional removal of splash/transition branding while keeping the useful text; boot visuals can also be customized separately.
- A **Close and restart Dawn** setting that first closes configured game apps, preventing an old game from reappearing.
- A **Favorites edit lock** that blocks accidental heart changes and deletion inside Favorites while allowing the game-settings button. This protects the favorite list, not save files.
- Multiple review-marker colors: red Favorite, green Ready, yellow Fix, purple as an additional marker, plus Unmarked. Only red belongs in Favorites; a marker alone does not move a game.
- More space for game previews, compact `Game Name (System ID)` list titles, and the full revision/region information retained in the detail area.
- Scrolling, focus and selection fixes for long game lists; pending-change persistence and a review journal to help recover accidental edits.
- Smaller RetroArch startup notifications instead of a large centered banner.
- Preserving customizations through Dawn 1.04, with an in-place return to the preceding custom build tested before settling on 1.04.

These are descriptions of custom work, **not claims that stock Dawn exposes all these options**. Personal home icons, fonts and custom publisher/system browsing collections are deliberately outside this project. Detailed implementation guidance is separate in [the agent instructions](AGENTS.md).

## Spelunkomp notes

Muchi Muchi Pork! was the test case for our [Spelunkomp investigation](docs/research/spelunkomp.md). Neither the working software path nor our experimental Vulkan path reached full-speed displayed gameplay on this Zero40.

The driver reports a **4,096-pixel maximum texture dimension** in both Vulkan and OpenGL ES. Spelunkomp's CV1000 renderer requests an **8,192×4,096** graphics-memory texture. That is emulated graphics memory, not the screen resolution. A local two-layer prototype got past this incompatibility, but was much slower than software.

On this device, the current GPU path's dependent drawing/copy operations and synchronization appear to cost more than software drawing. We have not separately measured every GPU operation, so “CPU waiting for GPU” is a useful description of the symptom, not a complete causal profile.

The promising **57 FPS result was headless**, without screen presentation. Comparable on-screen software tests remained around 42 FPS; fully disabling audio processing only raised that to about 43 FPS. Removing sound is not the missing path to 60 here. Turnip targets Adreno GPUs, so it is not a driver option for this PowerVR device.

A large GPU-resident task, fewer render/copy transitions, or a better CPU blitter may help. We have not yet found a validated approach whose gains overcome the costs. The research document includes measured results and specific questions for people familiar with this hardware. Other unresolved games were not retested through these experiments.

## Contributing and creating the repository

Use the [issue templates](.github/ISSUE_TEMPLATE/compatibility.yml) to report a working title, regression or better configuration. Read [CONTRIBUTING.md](CONTRIBUTING.md) for evidence and credit guidelines.


## Other Starting Documents

- [Setup, CPU presets and emulator versions](docs/setup.md)
- [Arcade settings and per-game exceptions](docs/games/arcade.md)
- [Dreamcast setup, rotation and saved startup requirements](docs/games/dreamcast.md)
- [Android controller adaptations](docs/games/android.md)
- [Cho Ren Sha 68K / X68000](docs/games/x68000.md)
- [Settings files and how to merge them](settings/README.md)
- [Complete compatibility table (CSV)](data/compatibility.csv) and [JSON](data/compatibility.json)
