# Applying the settings fragments

These files contain settings only. They are **merge fragments**, not complete replacements, an automatic installer or a guarantee that a different emulator build exposes the same options.

1. Find the title in [game-settings.json](../data/game-settings.json), or run `python3 tools/show_game.py SEARCH` from the project root.
2. Check its status. A fragment for an unresolved or historical entry records an attempted configuration; it is not a recommended working fix.
3. Back up the relevant existing file. Preserve every unrelated key, game setting and save path.
4. Merge the specified keys. Use `tools/merge_cfg.py` for flat RetroArch files; manually merge the matching sections of Flycast INI files. Never feed an entire Flycast file to the flat-file tool.
5. Exit the emulator normally before editing its files, then relaunch and check the result. Do not launch games automatically while another person owns the playtest.

## RetroArch

Normally `.cfg` game overrides go in `RetroArch/config/<core library name>/<game basename>.cfg`. `.opt` contains core game options, while `.rmp` belongs in `RetroArch/config/remaps/<core library name>/`. Match your real core library name and content basename. A local alias such as `fbneo2026` may still use the library folder `FinalBurn Neo`.

The exported fragments intentionally omit overlay/image paths and shader paths. They retain relevant threading, orientation, viewport and player-one remap values. They also omit unrelated difficulty/coinage choices and personal history. An absent fragment means no relevant explicit setting was captured, not a complete specification of every default.

Performance-mode instructions are in Dawn's game settings, separate from RetroArch overrides. Enabling `video_threaded` is not the same as the emulator core's **Thread Blitter** option. The six FBNeo `.opt` fragments contain only explicitly recorded performance/frame-skip choices, not guessed options for a different build.

The notifications fragment is optional UI presentation. Cho's viewport is game-specific; do not copy it over every arcade game. The Space Dungeon mapping is for the reference Zero40/FBNeo controller arrangement, so test directions before adopting it elsewhere.

## Flycast

`reference-performance.ini` is an extract of observed settings, including compromises such as DSP off and automatic frame skipping. It is not a claim of perfect graphics or every frame rendered. `game-rotation.ini` holds game-ID sections; verify the ID of your version.

The Ikaruga mapping is game-specific. The Battle Crust startup fragment is for an isolated profile **only after you create your own state**; it must not be applied to the shared profile holding other games' VMUs. Exact custom display geometry needs an Android presentation change, documented separately.

## Vectrex

See the [Vectrex notes](../docs/vectrex.md) for viewport, pen, imager and optional film settings. The custom core/menu changes described there are not supplied by these fragments.

## Dawn

`cpu-mode-reference.json` explains numeric codes; it does not replace the user's catalogue. Public data contains route hints only, with no app signing keys, complete launcher configuration, paths to games/images, personal favorites or history.

## Local tool examples

From this repository's root:

```sh
python3 tools/show_game.py "Futari"
python3 tools/merge_cfg.py your-existing-game.cfg "settings/retroarch/FinalBurn Neo/futari15.cfg" --output merged-game.cfg
python3 tools/validate_project.py
```

The merge command creates a new local file and refuses to overwrite an existing output. Compare the result before copying it to your device. It neither installs anything nor launches a game. It rejects sectioned INI files and duplicate keys rather than guessing which value should win.
