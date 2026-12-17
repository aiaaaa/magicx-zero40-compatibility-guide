# Vectrex setup notes

VecX works well for ordinary Vectrex software. Light-pen and 3D imager programs need a different setup: we used the full MAME core for those, keeping VecX for everything else. There is no single option that adds all the missing accessory support to VecX.

## Display

Our layout uses a 480×640 play area at the top of the Zero40 screen, leaving the lower 160 pixels for the marquee. If the picture is shifted upward, check the portrait viewport bias as well as the viewport dimensions. In our RetroArch setup, `video_viewport_bias_portrait_y = "1.000000"` fixed the offset.

For VecX, our preferred starting point was hardware rendering at 434×540, line brightness 7, line width 3, cyan lines, bloom brightness 9 and bloom width 8x. These are appearance preferences; adjust them to taste. MAME has its own vector renderer, so the VecX bloom settings do not carry across.

We used a two-pass `zfast_crt_geo_svideo` shader for the curved-screen look. If you want the same clean lines, explicitly save `SCANLINE_WEIGHT = "0"` and `MASK_DARK = "0"` on both passes. Leaving them out of the saved preset brought the shader defaults back. The shader is optional.

## Touchscreen light pen

In the full MAME core, set **Lightgun Mode** to **Touchscreen** (`mame_lightgun_mode = "touchscreen"`) and map the pen trigger to the first lightgun button. Keep the normal stick and button controls too.

The physical pen socket matters. Most of the pen programs we tried wanted the **left socket / player 2**. In the MAME configuration we used, that is **value 1**, not 2. A program expecting the **right socket / player 1** needs **value 2** instead. Check the program's expected socket if the cursor moves but taps do nothing.

Give accessory setups separate save/config folders so their pen and imager choices do not overwrite one another. Check the configuration MAME actually loads: RetroArch's core-sorted saves can add an extra directory level. Editing an unused copy made one of our early fixes appear ineffective.

The retail pen setup worked after these corrections. A later homebrew pen setup still needs a hands-on drawing check.

## 3D imager workaround

For a normal 2D view on the handheld, we used **Imager On**, **Separate Images Off**, one eye in color and the other black, with the crosshair hidden. This bypasses the need to view two separate eye images; it does not turn the Zero40 into a stereoscopic display.

Our MAME build also needed a small emulator correction: the imager motor-frequency update was changing the eye timer instead of the index timer. Correcting that made the tested imager programs work. The menu settings alone did not fix the original build.

Another accessory setup needed the cartridge's extra 2 KB of RAM mapped at `0x2000–0x27ff`. That was a separate, narrowly scoped core change, not a generic SRAM switch to enable for everything. Larger bank-switched homebrew cartridges can also need hardware support missing from the selected core.

These core changes are described here as pointers for anyone working on the same problems; this page does not include a patched core or an installer.

## Parsing and Dawn scanning

Our direct-cartridge MAME setup expected a parent directory named `vectrex`. Putting an extra nested cartridge directory inside Dawn's scan area caused scanning and metadata problems.

We kept the normal Dawn library layout and used a small forwarding core to point MAME at a separate copy of the owner's cartridge outside Dawn's scan roots, under the expected directory name. This keeps MAME's path handling separate from Dawn's scanning. It is a custom workaround, not a reason to reorganize a working library or run a blanket rescan.

## Optional colored films

The ordinary RetroArch route is **Quick Menu → On-Screen Overlay → Overlay Preset**. You can switch between a film-plus-marquee preset and a marquee-only preset using your own overlays.

We also added an **Overlay toggle** immediately below **Display Overlay**:

- **Off:** keep the marquee without the colored film.
- **On:** add the film while keeping the marquee.
- The choice is remembered per title immediately; no Save Override step is needed.
- **Display Overlay** is still the master visibility switch.

The added toggle comes from our VecX forwarding wrapper and depends on the tested RetroArch 1.20 build (`754dbe37`). It is not in stock RetroArch and is not used for the MAME accessory setups. Films default to off, and not every title has a matching film. This guide includes no overlay artwork.

See also [display settings](display.md) and [device and Dawn suggestions](device-and-dawn.md).
