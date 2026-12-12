# Suggested GitHub fields and manual publication

|Field|Suggested value|
|---|---|
|Repository name|`zero40-compatibility-guide`|
|Title|MagicX Zero40 Compatibility Guide|
|Description|Practical TATE compatibility notes, per-game settings and startup recipes for the MagicX Zero40. Bring your own game data.|
|Visibility|Public, after reviewing this folder|
|Topics|`magicx`, `zero40`, `tate`, `retroarch`, `emulation`, `dreamcast`, `arcade`, `compatibility`, `spelunkomp`|
|Features|Issues on; Discussions optional; Wiki unnecessary because the detailed docs are in this folder|
|License|MIT supplied for the original prose, settings and tools; review before publishing. Upstream projects retain their own licenses.|
|Initial release title|First compatibility-guide milestone — December2026|
|Suggested release note|Reference setup,441 TATE additions,58 review entries, game settings and startup recipes, and the Muchi Muchi Pork/Spelunkomp investigation. No game data or artwork included.|

## Review first

1. Read README.md; it preserves the owner's working/unresolved lists and points to the long additions list.
2. Review docs/review-notes.md for confidence limits and the few unresolved documentation details.
3. Run `python3 tools/validate_project.py` from this folder. Review the filenames as well as the contents.
4. Choose the repository name/description/license, then create the repository manually in your GitHub browser session. This project has not been published for you.
5. Upload this folder's contents with their directory structure. If GitHub's browser upload limits split the operation, upload the top-level documents/data/tools and the settings subfolders in successive commits. Do not add the private research/deployment workspace.
6. Open README links and check that issue templates appear. Add a release only after your review; no binary download is required.

Do not upload the outer private workspace, emulator backups, APKs, states, signing material or raw source metadata. No PR creation or submission is part of this handoff.
