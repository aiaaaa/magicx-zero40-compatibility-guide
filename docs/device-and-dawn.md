# Device and Dawn suggestions

A few settings and small changes made the Zero40 nicer to use. Some are ordinary settings; others are additions we made to our own setup and will not appear in an unmodified install.

## Brightness

If the screen seems to dim when darker artwork appears, check **Smart Backlight**. It changes the backlight with the picture content and is separate from Android's automatic brightness. We turned Smart Backlight off and kept automatic brightness off so brightness stays under manual control.

On our firmware, Smart Backlight was controlled by Allwinner's display service rather than a Dawn setting. If your settings app does not expose it, the device-specific ADB check was:

```sh
adb shell getprop persist.display.smart_backlight
```

On the build we checked, `1` meant on and `0` meant off. After checking that build's service interface, we disabled it with `adb shell service call aw_display 6 i32 0`; changing the last value to `1` restored it. Service numbers can differ between firmware builds, so do not assume that command applies to a different firmware. The saved off state was verified; this is not a diagnosis of every brightness fluctuation.

We also added a **Brightness** slider below **Alarm** in the panel opened by **volume button → gear**. It changes and saves the device brightness immediately without changing the volume. This is a small change to our Android Settings app, not a Dawn option or a stock shortcut. It leaves automatic brightness and Smart Backlight alone.

## Favorites and review markers

Our Favorites view now includes **green and red**, with green first and each group alphabetized. Yellow, purple, blue and brown stay out of Favorites. The edit lock prevents accidental marker changes or deletion inside Favorites; use the source list to change a marker. Game settings are still available.

Blue is an extra testing/review marker. Brown marks the SLOW list and is locked against the ordinary marker cycle. These are browsing aids, not performance ratings or instructions to move or delete anything.

The old OMIT/ToFIX arrangement has been retired in our setup. The remaining slow entries live in SLOW; it is useful to keep them available without confusing them with the working recommendations.

## Navigation and restarting

- The search icon now opens the same search dialog as the configured controller shortcut, currently Start.
- Long-list fixes keep the selected row, scroll position and preview in agreement, including when returning from a game.
- Our shoulder-button change pages seven entries at a time and stops at either end. It is installed, but the final manual paging check is still outstanding.
- **Close and restart Dawn** saves pending launcher changes and closes configured game apps before restarting, so an old game does not pop back up. Save your progress first.
- Smaller RetroArch startup notifications are an easy optional change; see [display settings](display.md#smaller-notifications).

## Controls

Keep controller changes per game where possible. A RetroArch controller remap, a core option and a game override are different settings files. Rotating the picture does not necessarily rotate the controls. Check movement, held buttons and release behavior before copying a mapping to anything else.

## Performance and updates

For later-generation games, try turning on **Performance** in Dawn's game settings. We have not done extensive comparisons between modes. See [setup](setup.md#cpu-presets) for where to find it.

When updating a customized Dawn or Settings app, keep a copy of the preceding build and preserve app data. An in-place update needs a compatible signing key and version. Uninstalling or clearing data is not a harmless way around an update failure.
