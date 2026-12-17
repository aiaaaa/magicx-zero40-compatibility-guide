# Instructions for an agent using or maintaining this guide

This repository contains documentation and settings, not a deployable copy of the reference handheld. Read README.md, docs/testing.md and settings/README.md before proposing device changes. The human owns game launches and control tests unless they explicitly authorize automation for a particular investigation.

## Publication and content boundaries

- Prepare and review the documentation before publishing. When the owner requests browser edits, use the repaired regular macOS Chrome connection and verify the session is `aiaaaa` before remote writes. Do not use local Git to publish. Never submit a PR, including a draft; the owner handles final PR submission.
- Include only original prose, factual compatibility/settings tables and original maintenance tools. No ROMs, BIOS, game APKs, emulator APKs, save states, personal saves, artwork, asset locations or instructions for acquiring game data.
- Do not copy raw deployment folders, logs or catalogues. They can contain source URLs, account information, device identifiers, personal paths, artwork references and ROM-derived generated code. Generate public data from an explicit field allowlist.
- Keep the owner's working/unresolved lists in README. Put the full additions/OMIT tables in their own documents. Keep personal home icons, font choices and publisher/system collections out of this project.
- Avoid permanent claims such as “cannot work.” Preserve version, route, issue type and evidence scope. A retained stock game, short check, user acceptance and unresolved trial are different evidence levels.
- Do not infer promotions from hearts. Use the latest owner corrections: Downwell and Ghost Blade were accepted; two Saturn routes were accepted with minor slowdown. CV1000 slowdown cautions supersede older optimistic checks. The current SLOW list has 42 entries, with three additional CV1000 cautions kept separate. Never restore the retired OMIT/ToFIX arrangement from an old snapshot.

## Read, back up, then merge

1. Identify the actual connected device and installed versions without launching games. Do not hardcode an old ADB serial into published tools.
2. Read current catalogue and pending changes; do not start from a stale private snapshot. Back up the relevant settings and the user's own saves only. Never capture a whole game collection for a configuration edit.
3. Plan a small diff. A core option, RetroArch override, remap, native game setting and Dawn route are separate layers.
4. Preserve unrelated records, favorites, history, save paths and controller maps. Pending records may contain newer values than the main catalogue. Compare effective values when a launcher flushes/clears its pending file.
5. Apply only the authorized change. Do not run blanket rescans, delete apps, clear data, replace game revisions or reset NVRAM as an incidental repair.
6. Verify installed files and launcher health. Leave game launch/play/control acceptance to the human unless separately authorized. Describe exactly what was and was not tested.

## Large-list and library maintenance

Use data/compatibility.json for title/route/status and data/game-settings.json for fragments. They are not import-ready Games.json replacements. Do not publish favoriteStatus, recentStatus, personal paths or review logs.

Titles should be concise `Game Name (System ID)` in the list while full revision/region remains available in details. Do not remove canonical information to shorten a row. Let the UI's two-line sizing/ellipsis handle overflow; avoid changing the underlying record solely for layout.

For an intentionally managed library, insert only the specific record, preserve the rest, and include the new launch route/extension in the appropriate category settings. Explicitly distinguish an Android launch marker from game data. Never claim that a marker contains a game.

## Dawn behavior specification

These describe custom changes; no compiled or decompiled Dawn code is shipped.

### Favorites and review markers

At the beginning of both list adapters' marker-change handlers, detect the Favorites collection and consume the X action before mutation. Guard deletion there as well. Do not block Y/settings or ordinary launch/navigation. Handle both keyboard/controller and click paths consistently.

Ordinary marker cycle:0 Unmarked,1 red,2 green,3 yellow,4 purple,5 blue. Brown6 is locked for SLOW and excluded from that cycle. Favorites includes green2 first, then red1, alphabetically within each group; other markers are excluded. Preserve that ordering in both list adapters, including after ordinary sort functions run. Changing a marker must never move or delete a game automatically. Use a small row/payload refresh so an icon change does not recycle mismatched preview content.

Synchronize pending records before an intentional restart. A journal can record old/new marker state for recovery, but it remains private. Recover only demonstrable accidental changes; never replace a whole favorites list from an old backup.

### Long-list navigation and previews

Maintain one authoritative selected index. Separate logical selection changes from animation/focus changes. Allow the RecyclerView superclass to lay out/find off-screen rows before filtering unwanted non-row focus targets; blocking focus too early previously trapped navigation within visible rows. Test bottom-of-viewport movement, Up, wraparound, rapid scrolling and return from a game. Shoulder paging uses seven entries, clamped to the ends, with selection and scroll targeting the same row. Its final manual paging check remains pending. The search icon shares the configured controller search action.

A larger preview area and reduced list footprint are possible through layout changes. Preserve the native detail/title information and navigation affordances. Animation issues can arise from category-dependent transforms on a shared/recycled carousel view; keep shared transforms stable and reset per-page transforms on reuse. This guide does not prescribe personal category artwork or offsets.

### Launch/return appearance

The cold-start `init_loading` screen and game-transition `launch_loading` screen are separate. The latter contains a horizontal MagicX/Ampown branding row with an ampersand and a separate status text below. Hide the branding container, retaining the ordinary status text, colors and background. The launch activity also briefly resumes on game return before finishing, so the shared layout covers both directions. Keep “About” branding and unrelated screens outside the scope unless requested.

Dark theme/background and boot visuals are separate layers: Android background, Dawn theme, Android boot animation and an earlier firmware splash must not be treated as one file. Describe options to the human; do not flash firmware partitions to implement a cosmetic change. No boot images are distributed here.

### Close and restart Dawn

Place the custom setting below Clear image cache. Keep the existing rescan action unchanged. In examined Dawn1.04, upstream setting type26 is Arcade Name Mapping; use a non-conflicting custom type (the local implementation used27), not the old1.02 assumption.

Persist pending records synchronously. Collect configured game/emulator package names from launch routes plus explicit standalone packages the user wants covered; validate package syntax, deduplicate and exclude Dawn/system packages. Force-stop only that allowlist, not every installed Android app. Tell the user this discards unsaved running-game progress.

Restart Dawn with one instance and the explicit loading activity. Do not rely blindly on an AlarmManager/background activity launch: Android10 blocked that approach in our tests. The local working path stopped configured games and killed the old Dawn PID; Android restored its default HOME launcher. The scripted post-kill activity-start fallback was not independently observed completing, so validate the actual HOME/recovery path on the target firmware. Do not claim an unobserved fallback works.

### Porting an update

Preserve official new behavior when merging custom methods. Remap resource IDs by type/name, not by numeric coincidence. Package the resource table and its matching resource paths together; official builds may use obfuscated filenames. Verify that only intended layouts/methods changed, signing is compatible, and no new permissions were introduced unintentionally.

Keep a rollback package containing the prior code/resources. VersionCode restrictions may require packaging the old behavior at a compatible versionCode using the same signing key. Do not uninstall to force downgrade. Actually verify a data-preserving roundtrip before saying rollback is proven. The local1.04→prior1.02→1.04 test passed; no universal APK compatibility is implied.

## Game-specific implementation work

### Android held-touch bridge

Follow docs/games/android.md. Capture real key-down/up and the working touch region before changing code. Intercept mapped keys before native gamepad handling; aggregate held state; feed DOWN/MOVE/UP on the render/game thread with stable pointer IDs. Clear held state and emit releases on pause/focus loss. Keep sustained presses distinct from repeat key events. Verify movement-plus-jump and multiple Jump keys held together. Coordinates scale to the real game surface. Preserve matching split APKs and signing identity; do not distribute game code or patched packages.

### Standalone Flycast presentation

The reference native engine remains2.4. Presentation wraps/constrains the Android rendering surface to the top480×640 of a480×800 portrait layout, with a separate unused lower region. Apply touch-coordinate translation and viewport/aspect checks. Do not claim an INI-only reproduction of a Java/view-layer change.

Ikaruga's rotated directions are a game-specific map. Battle Crust's Select109→R103 alias must apply to both press and release and only that game. DUX and Battle Crust shareT0000: use an isolated profile for the fixed Battle Crust state. Never autoload a stale state over the shared VMUs.

### Cho Ren Sha native vertical persistence

Read docs/games/x68000.md. XSP VERTICAL ON must occur after game graphics initialization; STK remains OFF. The original1.01 setting reset on cold launch. Recreating the local persistence patch requires the exact user-owned executable, original-image backup and comparison of every unrelated disk file. No game code, binary patch or state is included. The documented manual configuration remains the fallback.

### Spelunkomp

Read docs/research/spelunkomp.md before proposing experiments. Do not mistake57 headless FPS for on-screen performance or the4096 limit for screen resolution. No new tests were run while preparing this guide. Keep experiments isolated from already-working FBNeo routes and production saves. Permission for a documentation project is not permission for game launches, driver installs, clock changes or kernel changes.

## Keeping these notes useful

Keep the front page close to its existing layout. Put Vectrex details in docs/vectrex.md and brightness/device/Dawn suggestions in docs/device-and-dawn.md. Write informally: explain what helped and briefly identify changes that require custom code, without a formal feature-labeling scheme. Keep CPU Performance advice to trying it for later-generation games; no extensive mode comparison was done. Do not add game inventories, personal theme details or media.

## Local quality checks

Run `python3 tools/validate_project.py`. Verify relative links, matching game IDs, the historical 441 additions, current 42 SLOW entries and three additional CV1000 cautions, settings references, text-only content and prohibited/private strings. Keep checks proportional. Review the human-facing README separately for readability and ensure it retains the owner's lists. Never place private reasoning or raw tool output in project documents.
