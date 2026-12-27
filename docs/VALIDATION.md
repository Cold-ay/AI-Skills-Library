# Validation record — 2026-10-21

- Initial remote clone was empty; no existing tracked files were replaced.
- Python unittest: 13 tests passed. Offline tests cover installation integrity/failure paths and report behavior.
- Catalogue validation: 12 entries, all six requested categories.
- CLI smoke: list, show, call and validate. `call react-best-practices` produces `$vercel-react-best-practices`, using the upstream frontmatter name rather than assuming the folder name.
- Live installer smoke: downloaded pinned `anthropics/skills` frontend-design files into a disposable workspace destination; all Git blob hashes matched. No skill instructions or scripts were executed, and the skill was not activated.
- Live report collection: 11 repositories collected, 18 repository HTTP errors. The initial dated report is explicitly incomplete; collector exited 1. This demonstrates failure visibility, not a successful scheduled run.
- Live source review: GitHub metadata, commit/tree manifests, selected SKILL.md files and READMEs inspected for seven sources. Deprecated openai/skills entries were retained only as migration references.
- No end-to-end Codex execution of third-party skills, paid API calls, or live GitHub Actions run is claimed. No report schedule is configured.

## Current revision

Documentation is now English. The weekly report workflow template and report PR template have been removed at the user’s request. Existing snapshot data remains preserved. Nine video-related entries have been added, bringing the catalogue to 21. No downloaded skill scripts, launchers, hooks or instructions have been executed.

## Website checks

- 18 unit tests passed, including raw HTML/script escaping, unsafe link rejection, Markdown code/tables, repository-driven article generation and absence of a scheduled report workflow.
- JavaScript syntax check passed. Site build generated 2 reports and 21 skill records.
- Local browser checks passed: video review navigation, video category filter, keyword search, empty results, evidence disclosure, invocation copy, draft save, draft restoration after reload and Markdown export.
- Layout was visually inspected in the local browser. Responsive styles and reduced-motion handling are included; no physical mobile-device test is claimed.
- Website drafts use browser storage, not a server database. Publishing a new report requires adding its Markdown to the repository and rebuilding/redeploying.

## Deployment

Sites private deployment succeeded on 2026-10-21. Deployed source commit: 061aa1bb430b95b47a282f800026921f49f38a5f (the separate Sites source repository). URL: https://ai-skills-fieldnotes.spicy-dog-4235.chatgpt.site

## AI Skill Library redesign template

The current redesign is local-only and not deployed. It applies the repository’s Frontend Design skill and current Vercel Web Design Guidelines. Existing 18 tests and JavaScript syntax validation pass. Browser checks cover task switching, category navigation, shareable search state and reload persistence. Current branding is AI Skill Library. Vercel static configuration is prepared for later user deployment; no Vercel linking, deployment or Git push was performed for this revision.

## Combinations and research expansion

- Current catalogue: 28 skills, six combinations, four downloadable ZIPs and three articles.
- 24 unit tests passed. New tests verify bundle member/catalogue agreement, every upstream Git blob hash, license hashes, SHA-256 manifests, non-executable file modes, deterministic ZIP bytes, corrupt-download rollback and overwrite rejection. Configurable discovery limits and query substitution are covered.
- Browser preview verified workflow search, requirements expansion, a real React motion ZIP download and navigation to the linked individual skill.
- Research used public primary-source searches, preserved GitHub API metadata and fixed Git checkouts. No newly discovered scripts or skill workflows ran. Package validation does not establish end-to-end Codex compatibility.
- The earlier Vercel preparation note above is historical. The production site is now Git-linked at `https://ai-skill-library.vercel.app`; pushes to main trigger its existing deployment integration.

## CLAUDE.md adapter

- All four ZIPs now include a library-authored root CLAUDE.md adapter; original upstream skill bytes and licenses are preserved.
- 26 unit tests passed, including adapter content, explicit Claude file-path prompts and archive manifest/checksum coverage. CLI `bundles.py call react-motion --agent claude` was verified.
- Browser preview verified host selection switches the displayed prompt and setup instructions to Claude Code. Compatibility badges remain explicitly Codex evidence. Claude Code itself was not executed; this is file-based integration support, not a runtime certification.

## Research round published 2026-10-31

- Reviewed 11 skills from five original repositories; added nine and preserved two already catalogued entries, preserving all earlier catalogue records and reports. Raw star observations retain 2026-10-30 UTC timestamps.
- Added Mobile app design as the thirteenth category, and three recipe-only combinations. Four existing downloadable archives and their hashes remain unchanged.
- 32 unit tests passed after integrating the remote research updates. New checks compare every added star count and repository identity with preserved API responses, verify source pins and host evidence boundaries, and keep plugin/custom-runtime entries out of standalone copying.
- Browser preview verified Mobile app design filtering, SwiftUI search within that category, and the dated article with comparison tables. CLI category filtering and combination listing passed.
- Static inspection only: no third-party code, source feedback commands, mobile builds/simulators, benchmark reproduction or end-to-end agent workflow execution. No token savings or runtime certification claimed.

## Sorting and skill-purpose UI

- 33 Python tests and four Node tests passed. Sorting checks cover numeric star ordering, deterministic ties, alphabetical/date/evidence ordering, invalid modes and source-array preservation. Purpose filtering tests retain every stage of a matched workflow.
- Browser preview verified descending/ascending star order within a category, URL restoration after reload, category-based combination filtering, and separate purpose/workflow-role fields.
- Added content hashes to asset URLs after observing a stale stylesheet during visual verification; the build/test checks these against actual asset bytes.

## MCP connection — 2026-11-05

- Added a local stdio server using the official MCP Python SDK 2.3.0 in an optional isolated environment. Eight read-only tools, three resource routes and two task prompts expose catalogue metadata, ordered combinations, bounded report/source reads and provenance.
- 46 Python tests passed with the MCP environment, including an actual stdio subprocess launched from another working directory. The original Python 3.9 environment passes 44 tests with two SDK protocol tests skipped when the optional dependency is absent. Four JavaScript tests passed.
- Live SDK client/server smoke test discovered all tools/prompts, read the overview, retrieved React motion stages and fetched GSAP core at its catalogue commit. Its Git blob hash matched. No third-party scripts, installers, hooks or agent workflows ran.
- Tests exercise unknown IDs, manifest restrictions, traversal, report symlinks, binary/oversized content, hash mismatch, page bounds, metadata-only search and absolute-path configuration generation.
- Client configuration is generated but host/account settings are not edited. The static Vercel website is not a remote MCP endpoint. No specific Codex/Claude desktop UI connection or full skill runtime certification is claimed.

## MCP introduction and setup wizard — 2026-11-05

- Added an MCP main-navigation section and home-page callout, preserving the old connection route. Visual explanation and interactive task examples are based on current catalogue data; they do not simulate a successful live connection.
- Browser preview verified task switching, Claude/Windows setup selection, step navigation, command copy feedback and the final request step. Five JavaScript tests cover sorting/filtering and platform/client-specific setup commands; 46 Python tests continue to pass.
- Windows commands use an explicit PowerShell relative executable path. Full technical setup and the local-stdio limitation remain available. No client settings or server capabilities were changed by this UI update.

## Website topic research — 2026-11-05

- Preserved all 53 prior skill entries and 21 prior combinations unchanged; added three reviewed website skills, a licensed design pack and a QA recipe. Current totals: 56 skills, 23 combinations, five downloadable packs and eight reports.
- New entries have pinned root license manifests; the copy-only installer verifies and preserves their notices. Offline tests cover copied notices, rollback on hash mismatch and unsafe/colliding paths. Existing entries without that optional manifest retain their prior behavior.
- 51 Python tests and five JavaScript tests passed, including evidence/pin cross-checks and archive integrity checks. Website build and git whitespace checks passed. Packaging verification does not establish upstream runtime skill quality.
- The public topic API search is bounded to 50 star-ranked results. Selected instructions were read, references sampled and 77 selected Markdown blobs hash-verified; no upstream installer, script or skill workflow was executed.

## Presentation research — 2026-11-15

- Added six reference-only presentation entries and three recipes; preserved all 56 previous entries and 23 previous combinations unchanged. Current totals: 62 skills, 26 combinations, five existing ZIP packs and nine reports.
- Verified 43 selected reading-file hashes against pinned Git trees. Source modes include ordinary files and executable script blobs inspected as text; none was executed. Reading manifests are incomplete upstream installations.
- 55 Python tests and five JavaScript tests passed. New checks cover original-source identity, aliases, exact stars/commits, reading manifests, output distinctions, installer refusal, missing/AGPL license boundaries and one authoring owner per recipe. Website build, JavaScript syntax and whitespace checks passed.
- No deck was generated, no image backend configured and no exporter or attribution guard run. Test results establish library integrity, not upstream presentation quality or host runtime compatibility.

## Skill Bridge — 2026-11-15

- Published 14 deterministic offline installation packages: nine standalone skills and five combinations, derived from previously reviewed archives. Original source catalogues and original ZIPs remain unchanged.
- 64 Python tests and seven JavaScript tests pass. New tests cover three platform directory layouts and both scopes, preview-only behavior, hash/collision/symlink/traversal failures, rollback, source/license preservation, reproducible ZIPs and executing the self-contained installer in a temporary Claude project outside the repository. No upstream scripts or actual agent sessions ran.
- Website build, JavaScript syntax and whitespace checks passed. Browser verification was unavailable because the browser tool timed out; no visual/end-to-end UI pass is claimed.

## Native Codex installer — 2026-11-15

- Published nine original skill folders and five library-authored combination wrappers with supporting files and licenses. Each combination request lists all members and the wrapper, pinned to a full source commit.
- 70 Python tests and eight JavaScript tests passed locally. Integration tests exercise the bundled Codex installer validation/copy code for all 14 folders in temporary storage, substituting only its network checkout with the local source tree. Tests also verify provenance, rebuild preservation, registry hashes, scope-specific requests and explicit dependency paths. No actual upstream task workflow ran.
- Five generated wrappers pass frontmatter validation. Two unchanged upstream skills have metadata keys flagged by the bundled validator; the native installer copy test succeeds, but no Codex skill-session behavior is claimed. See docs/CODEX-INSTALLER.md.
- Browser preview was unavailable (browser tool timeout); no visual UI pass is claimed.

## Weekly land — 2026-11-29

- Added five skills and two categories (`education-tutoring`, `diagrams-visualization`) and four recipe-only combinations. Existing 62 entries and 26 combinations were not rewritten. Five downloadable archives stay unchanged. `diagram-design` and `nestjs` are reference-first: documentation blobs were hashed from the pins; scripts were not packaged or executed.
- `python3 skills.py validate` reported 67 skills. `python3 bundles.py list` reported 30 combinations. `python3 -m unittest discover -s tests -v` ran 73 tests, OK, with 3 skips (bundled Codex installer absent; optional MCP protocol tests). `python3 site/build.py` built 10 articles and 67 skill records.
- No third-party installer, hook, script, or skill workflow was executed. No runtime compatibility claim.

## Weekly land — 2026-12-06

- Added four skills and one category (`planning-specs`). `grilling` is in that category. Three recipe-only combinations were added, and `evidence-led-coding` gained an optional `file-pr` tail. Existing pins and star rows were not rewritten. Five downloadable archives stay unchanged. `runtime_tested` is false on the new records.
- `python3 skills.py validate` reported 71 skills. `python3 bundles.py list` reported 33 combinations (5 ZIP, 28 recipe only). `python3 -m unittest discover -s tests -v` ran 77 tests, OK, with 3 skips (bundled Codex installer absent; optional MCP protocol tests). `python3 site/build.py` built 11 articles and 71 skill records.
- No third-party installer, hook, script, or skill workflow was executed. No runtime compatibility claim. `site/build.py` has no category list; the Planning & specs label is in `site/dist/app.js`.

## Weekly land — 2026-12-27

- Added five skills and three categories (`security`, `infrastructure-devops`, `3d-creative-coding`). Existing pins and star rows were not rewritten. Five downloadable archives stay unchanged. No new combinations in that skills land. `runtime_tested` is false on the new records. `gamedev-craft-audit` does not package `assets/` screenshots. `security-audit` requirements record scripts, inherited environment variables, and the container warning. `terrashark` records the 2026-09-13 default-branch pin. `remotion-dev/skills` stays on license watch.
- `python3 skills.py validate` reported 81 skills. `python3 bundles.py list` reported 33 combinations (5 ZIP, 28 recipe only). `python3 -m unittest discover -s tests -v` ran 89 tests, OK, with 3 skips (bundled Codex installer absent; optional MCP protocol tests). `python3 site/build.py` built 13 articles and 81 skill records.
- No third-party installer, hook, script, or skill workflow was executed. No runtime compatibility claim. `site/build.py` has no category list; the new labels are in `site/dist/app.js`.

## Combinations land — 2026-12-27

- Added five static-reviewed combinations. `godot-2d-audit-fix` and `polish-findings-to-icon-fix` shipped as downloadable ZIPs after `bundles.py` validated installable MIT members, pinned license blobs, and the catalogued file manifests. Packs exclude gamedev-craft `assets/` and `tools/install.py`, and icon-design `.githooks/`. `nestjs-security-diff-review`, `terraform-change-to-pr`, and `workbook-build-then-audit` stay recipes. Existing 33 combinations and 5 original ZIPs were not rewritten. Catalogue stays at 81 skills. `runtime_tested` remains false. No combination is marked Codex-supported as a combination.
- `python3 skills.py validate` reported 81 skills. `python3 bundles.py list` reported 38 combinations (7 ZIP, 31 recipe only). `python3 -m unittest discover -s tests -v` ran 90 tests, OK, with 3 skips (bundled Codex installer absent; optional MCP protocol tests). `python3 site/build.py` built 13 articles and 81 skill records.
- No third-party installer, hook, script, or skill workflow was executed. No runtime compatibility claim. No combination was marked Codex-supported as a combination.

### Published GitHub download smoke check

The actual bundled Codex installer subsequently passed network download and installation from the published immutable commit with Python 3.12, using temporary `--dest` directories: Microinteractions (one folder, eight files) and Clear Website Interactions (three folders, 21 files). Every installed file matched the exported source. The initial system-Python archive request was reset by GitHub; the bundled-runtime retry passed. No upstream scripts, personal skill folders or agent task workflows were executed/modified. Machine-readable evidence is in `docs/evidence/codex-native-installer-smoke.json`.

## Browser project imports, 2026-12-07

- The static build and JavaScript tests compare the browser payloads for all nine skills and five combinations with the reviewed export, including the original license files.
- Chrome exercised the catalogue buttons with real, isolated browser directory handles for Codex, Claude Code and Cursor. The picker was substituted in this test. It covered shared members, repeat imports, a mid-write interruption and retry, edited files, permission denial, cancellation and the ZIP fallback.
- The installed Codex CLI (0.174.0-alpha.17) returned all 14 project skills with zero discovery errors from `skills/list` in a temporary Git project containing the matching export. No agent task was submitted. The Claude Code and Cursor checks cover folder layout and invocation generation.
