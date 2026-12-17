# What a result means

The initial arcade pass used short startup/attract/early-gameplay checks. Its screening threshold was roughly95% of the selected game's/core's expected refresh rate, followed by visual review and separate control checks where needed. Later owner play and corrections supersede early probes, including the more cautious CV1000 results in the README.

| Catalogue status | Meaning |
|---|---|
|`user_accepted`|Explicit later gameplay approval in the reference setup; still not a full-game guarantee.|
|`retained_short_check`|Addition retained after short checks and/or review history; read individual evidence.|
|`stock_retained`|Present originally and retained; inclusion in the owner's working list does not mean this project re-benchmarked it.|
|`unresolved`|In SLOW or separately noted as unresolved after later review.|
|`no_longer_reviewed`|Historical entry no longer in the active review setup; no new working claim.|

The old OMIT queue has been retired. SLOW and the additional CV1000 cautions are covered in the [current notes](unresolved-games.md). A startup issue, awkward analog control, corrupt display and low FPS are different problems. Neither an empty heart nor a favorite is a benchmark. Public data deliberately contains no personal favorites, history or review-event log.

## Repeating a meaningful check

Record game/revision, emulator/core version, CPU preset, renderer, shader, frame skipping, sound settings, and any emulated CPU-clock adjustment. Use the same gameplay scene for comparisons. Run long enough to encounter enemies/effects; include heavy scenes and a longer thermal check before making a sustained-performance claim. Record sound glitches and control problems separately.

An FPS overlay is not an independent frame-time recording. Menus, game-over screens and attract scenes may be easier than play. OCR values require visual verification. A display counter near60 can coexist with skipped frames, audio trouble or original-game slowdown. Dreamcast's inherited auto-frame-skip setting is disclosed separately, so its owner-accepted results are not a no-frame-skip certification.

Use the game's expected timing, not60 universally. The recorded PX68k mode runs near55.5Hz. Some MAME2010 titles need the driver's native refresh rather than the core's generic60Hz initial report. Changing a game's emulated clock or modeled arcade slowdown changes behavior; disclose it.

## Confidence limits

The guide does not claim completion of every game, every mode in a compilation, every stage's performance or universal results across firmware builds. The441-entry additions list counts catalogue entries, including compilations and alternate hardware releases. Original stock titles were not all retested. Launcher1.04 installation was checked, but it did not trigger an automatic re-test of the library.

To report an improvement, state the before/after scene, actual settings, sample duration, FPS range and whether audio, shaders or frame skipping changed. Provide text logs stripped of private paths and tokens. Do not attach game files, screenshots containing artwork, copyrighted manuals, save states or ROM-derived generated code to this repository.
