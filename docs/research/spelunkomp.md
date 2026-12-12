# Spelunkomp / Muchi Muchi Pork! on Zero40

These are completed local experiments from December12,2026, prepared for community discussion. They are not a ready-to-install fix and were not rerun while writing this guide.

## Scope and setup

[Spelunkomp v0.10.4-beta.1](https://github.com/tmcleroy/spelunkomp/releases/tag/v0.10.4-beta.1), commit `f4e1965c43eead4797b69058a582282073783758`; MagicX Zero40, Allwinner A133/four Cortex-A53 cores, PowerVR Rogue GE8300, Android10. Vulkan1.1.114, vendor driver1.11@5516664. Native build used NDKr27c, Cortex-A53 flags, ThinLTO and SDL3.4.16.

Muchi Muchi Pork! was the only game tested through these experimental changes. Modeled slowdown=None; rewind, run-ahead and shaders off; repeatable input with held shot. Audio on unless stated. No overclock, custom GPU driver or system-security change. Working production game routes were left alone. The other unresolved CV1000 titles were not subsequently validated through these patches.

## Texture incompatibility and Vulkan behavior

Both Vulkan and OpenGL ES queries reported a maximum2D dimension of4096 on this driver. The upstream CV1000 representation needs an8192×4096 R16_UINT graphics-memory texture. This is an emulated memory sheet, not the output display.

Rejecting oversized allocation enabled clean software fallback. A local two-layer4096×4096 array prototype got past the previous failure in the exercised tests. Transfer, seam and sampled gameplay comparisons passed. This identifies one concrete incompatibility; it does not prove the cause of every possible Vulkan lockup.

A matched600-frame segment starting at emulated board frame3000 produced:

|Path|Displayed-path throughput FPS|Target extent sum, million pixels/frame|Passes/600frames|
|---|---:|---:|---:|
|NEONv2 software control|41.8|—|—|
|Compatible array Vulkan control|6.3|65.79|52,828|
|Tighter scratch sizes|6.4|45.32|52,828|
|Split areas plus tighter scratch|4.9|1.42|116,052|
|Tight scratch plus exact shift-based shader division|6.4|45.32|52,828|
|Packed areas in shared scratch target|6.8|1.69|52,828|

Every variant executed21,347,168 native blocks and zero interpreted blocks. Sampled output frames120/600 matched software byte-for-byte. The packed variant also matched each frame of a separate120-frame run and full graphics memory at its end. This is bounded validation, not complete support for all games/features.

Target extent sums are **not measured memory traffic or shader invocations**. Packing reduced the extent sum97.4% with only a small FPS gain. Passes are recorded in command buffers; roughly88passes/frame does **not** mean88 separate CPU-to-GPU round trips. Dependent rendering/copy operations and driver synchronization are plausible costs, but individual GPU timings were not measured.

The baseline userspace profile accumulated6.792 CPU-seconds over25 wall-seconds, consistent with substantial waiting. That does not establish full GPU utilization or prove that all stalls have one cause. Software still spends substantial time doing CPU drawing.

## CPU rendering and audio

A separate matched1,200-frame **headless** segment, board frames3000–4200:

|Mode|FPS|
|---|---:|
|Rasterization disabled; game CPU and sound chip still emulated|142–144|
|Scalar software rasterization|52|
|NEON software rasterization|57|
|Experimental large-blit threading|55|

All ran48,153,193 native blocks with zero interpreted blocks. The NEON reference suite passed49,920 whole-buffer cases; the separate threaded path passed3,120 cases but was slower. These are not display/presentation measurements. Removing rasterization is diagnostic, not a usable rendering mode.

Broad headless CPU sample groups, including startup: drawing56.72%; translated game/SH3 dispatch/bus-memory work34.85%; audio2.01%; decompression/checksums6.03%; other1.27%. These percentages describe samples, not utilization of all four cores.

The on-screen1,200-frame audio comparison used identical state/input/native-block counts and matching screenshots:

|Audio|First600frames|Second600frames|Combined approximate FPS|
|---|---:|---:|---:|
|On|43.8|41.2|42.46|
|All processing/output off|44.0|42.1|43.03|
|On, repeat|43.3|40.9|42.07|

The disabled path bypassed sound-chip sequencing/decoding/mixing/register processing as well as output; it was not merely mute. Its small gain does not justify giving up sound for the60FPS objective. Temperature samples were approximately60–61°C; loaded CPU-bound tests sampled1.8GHz. One end-of-run sample at1.608GHz is insufficient to claim sustained thermal throttling.

## What remains open

- Reduce dependent render/copy transitions, perhaps with a compute/storage-buffer drawing design.
- Find a GPU-resident subset that avoids expensive transfer/readback dependencies.
- Improve CPU blitter/cache behavior without changing output.
- Measure GPU timestamps or fence/driver waits to separate suspected costs.

An extra-frame-latency software pipeline was not enabled in gameplay tests. A transparent-block skip experiment was prepared but not device-tested; neither is a demonstrated improvement. The graphics changes were Android/Vulkan experiments, not a validated cross-platform upstream patch. No ROM-derived C++, save states, APKs or private profiling dumps are included.

Going from41 to60FPS requires about7.7ms less elapsed work per frame. It is not merely finding three extra frames beyond the headless57 result. More powerful hardware running Spelunkomp well does not establish the same result on Zero40.

[Turnip is an Adreno driver](https://docs.mesa3d.org/drivers/freedreno.html), so it cannot be used as a PowerVR driver replacement here.

## Community question

Does anyone familiar with PowerVR, CV1000 blitting or SDL GPU see a specific experiment that could distinguish renderer-design overhead from a practical driver/hardware ceiling? A targeted, measurable suggestion is more useful than assuming GPU offload is automatically faster.
