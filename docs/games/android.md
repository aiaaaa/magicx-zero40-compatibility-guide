# Android games and physical controls

These entries require the owner's own installed game/data. No APKs, extracted game code, signing keys or game assets are distributed. Controller adaptation is version-specific; an app update can change the integration points.

## Downwell

Credit: [wjhrdy/downwell-gamepad-patch](https://github.com/wjhrdy/downwell-gamepad-patch). Follow the upstream patch's own build instructions for an appropriate copy you already own. The upstream target MD5 is `8c8c56037b764a9ea9806e29af582ac8`; our tested version1.1.1/code1001001 had MD5 `93ffa90c9c7778b1baa6a4ce44f59a94`, with every expected patch hunk matching exactly. A differing hash alone is neither a compatibility guarantee nor a reason to force a failed patch.

The local additions consume physical Up/Down on press and release, leaving left/right and action behavior intact. This prevents accidental vertical D-pad input from becoming horizontal movement. Onscreen button graphics were hidden with the game's own **Options → Buttons → Off** setting. Hiding graphics is distinct from disabling their touch hit areas.

The owner now describes the game as working; its launcher record still sits in OMIT without a recorded final promotion. This guide preserves both facts. Review sustained movement/jump and menu behavior before treating the setup as finished on another device.

Keep a persistent signing key for your own patched updates. `install -r` preserves app data only when Android accepts the signing/version relationship. An incompatible signature is not permission to uninstall and lose existing progress. Preserve your saves before any package migration.

## A Slight Chance of Sawblades

Reference version1.48.0. The difficult bug was not the physical button: event capture showed genuine three-second holds. Earlier adaptations behaved like pulses or were also processed by the native gamepad handler, so high jumps and double jumps did not behave like the working onscreen button.

The accepted local design:

- Intercept mapped keys at the activity's `dispatchKeyEvent`, before GameMaker's native gamepad processing; consume those keys there.
- Keep held state until real key-up. Repeated key-downs must not become repeated taps.
- Before each game frame, send touch down on the transition to held, move/hold while held, and touch up on release.
- Give Jump stable pointer0, Left pointer1 and Right pointer2. A direction held with Jump must not replace or release Jump's pointer.
- At480×800, the verified Jump point was approximately(400,720). Normalize to the actual game surface: x=400/480, y=720/800. Left/right reference x values were0.15 and0.34, using the same normalized y0.9. Confirm all hit regions for the installed version.
- Map D-pad left/right; consume Up/Down without action. Reference action keys included Android23 and gamepad96/97/99/100; several face buttons can map to the single Jump action.
- Release all synthetic touches on pause, loss of focus or disconnect to avoid a stuck input. Aggregate multiple Jump buttons so releasing one does not end a hold maintained by another.

The original installation used a base APK and matching split APKs. Keep version/ABI/splits consistent and sign the installation set consistently. Do not assume a lone base APK is a complete replacement.

## Manual acceptance check

Compare physical buttons to the working onscreen regions: short tap, long hold/high jump, second jump input, movement-plus-jump, opposing directions, release, pause/resume and return to the launcher. Keep the test with the owner. The successful reference was accepted by the owner and promoted; the guide provides the implementation specification, not a ready-patched app.
