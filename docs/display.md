# Portrait display and lightweight CRT setup

## Geometry

The Zero40 panel is480×800. The reference target is gameplay at x0,y0, width480,height640, leaving160 pixels below. This is a composition/layout choice. Native arcade raster sizes vary:480×640 is not universally an integer multiple or exact aspect ratio. Preserve a correct aspect ratio rather than blindly stretching every game to those numbers.

In RetroArch, use a game-specific custom viewport only where appropriate. The Cho Ren Sha fragment illustrates the tested480×640 top-aligned case, with rotation1 and integer scaling disabled. Different core versions may number aspect-ratio choices differently; select Custom in the UI and verify the saved setting rather than assuming index23 everywhere. The lower region can remain blank.

The reference Dreamcast layout needed a custom Android view arrangement around Flycast's rendering surface. The unchanged native engine does not imply the official application has a matching layout switch. An implementer can constrain the gameplay surface to480×640 at the top and reserve the remaining160px; verify touch-coordinate mapping, orientation, aspect ratio and menus. No image assets or asset locations are part of this guide.

A rotated gameplay image and rotated controls are separate choices. Ikaruga needs its game-specific direction map; applying that map globally would break other titles. Native game rotation may only take effect after leaving a configuration menu and entering play.

## CRT filter

The preset actually benchmarked was **CRT Geom-mini**. “Potato” was mentioned in the draft but is not the preset supported by these measurements. Select an already-installed compatible GLSL preset through RetroArch's Shaders menu; apply it, then save a game or arcade-core shader preset. Do not enable it globally for unrelated systems by accident.

The reference setup required shader enablement plus automatic shader preset loading; setting a shader-path field alone did not reliably activate it in RetroArch1.20. Confirm the loaded preset in the menu/log and visually before benchmarking. Shader code is not bundled here.

Seven FPS samples, five seconds apart, were taken over short matched sequences; values below are medians:

|Game|Shader off|Geom-mini|
|---|---:|---:|
|1943|60.18|60.24|
|1945kIII|60.27|60.16|
|DoDonPachi|60.24|60.29|
|Strikers1945III|60.24|60.26|
|Mushihimesama|60.30|60.21|

Mushihimesama used Performance; the others used the inherited Balanced policy. Vsync limited the readings, so they do not measure spare GPU capacity, power consumption or later-stage thermal behavior. The shader is optional: disable it when isolating a performance problem.

For Vectrex viewport, vector rendering and colored-film options, see the [Vectrex notes](vectrex.md). Brightness settings are with the [device and Dawn suggestions](device-and-dawn.md#brightness).

## Smaller notifications

The reference RetroArch UI uses small top text rather than centered animated loading widgets. The optional fragment is [notifications.cfg](../settings/retroarch/notifications.cfg). It changes notification presentation only; do not confuse it with game-logo removal in Dawn.

Credit for the community's vertical arcade layout approach is in the README. No image pack, image paths or asset-fetching steps are supplied here.
