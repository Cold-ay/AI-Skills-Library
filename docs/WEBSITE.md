# AI Skill Library website

AI Skill Library is a static, English-language journal generated from the reviewed repository reports and skill catalogue. Its source is in site/; its deployable files are in site/dist/.

## Read and explore

- Journal: featured video review, searchable report archive and topic filters.
- Articles: full reports, readable comparison tables, original Markdown links and downloads.
- Skill library: keyword search, category filters for every catalogue category (including Education & tutoring and Diagrams & visualization), compatibility filters, evidence details and copyable invocation prompts.
- New note: a browser-local Markdown draft editor with explicit save and export.
- Curation: evidence labels and the manual editorial standard.

The static site includes a bundled star snapshot. Its tracker can also read a newer public data feed without visitor credentials.

## GitHub star tracker

The landing page and `#stars` show the latest count for each skill's source repository. Select a repository in the chart to filter the rankings. The change column compares the two most recent dated observations and shows the comparison date. Expand the last observation to inspect up to 30 recorded days. Skills under the same repository share one history. Historical articles and catalogue evidence keep their original counts.

The [refresh workflow](../.github/workflows/update-stars.yml) runs on the default branch daily at 00:17 UTC with GitHub Actions enabled. **Actions → Update repository stars → Run workflow** also starts a collection. The workflow uses the built-in token with permission to write the `star-history` branch. It publishes a single `stars.json` there. The browser checks that public feed on load and every 15 minutes while visible. Later observations reach an existing site deployment without a rebuild. If hosted from a fork, set the feed URL in `site/dist/star-tracker.js` to that fork.

Failed repository reads retain the last count with its date. If every read fails, the job fails and the published feed stays at its last successful collection. If the browser cannot reach the feed, it uses the newest snapshot available from its cache or the site build. To update the bundled copy, run `python3 scripts/update_stars.py` followed by `python3 site/build.py`. The collector accepts an optional `GH_TOKEN` environment variable for authenticated GitHub API access.

## Write a report

1. Open New note. Enter an English title and Markdown body.
2. Save browser draft to keep it on that browser, or export a Markdown copy. Browser storage can be cleared or unavailable; export important work.
3. Add the exported file to reports/ with a dated filename, for example 2026-10-22-design-review.md. You can use the GitHub link in the editor.
4. Review the report sources and compatibility claims. A saved browser draft is not a published report.
5. Run python3 site/build.py. It regenerates site/dist/data.js from reports/*.md and catalog/skills.json.
6. Commit the source and generated data, then redeploy the site.

The renderer supports headings, paragraphs, bullet lists, fenced code, tables, inline code, bold text and HTTPS/HTTP links. Raw HTML is escaped. Keep documents within this subset for predictable output. Repository links remain the source of truth.

## Preview and test

```sh
python3 site/build.py
python3 -m http.server 8765 --directory site/dist
python3 -m unittest discover -s tests -v
```

Open http://localhost:8765. Article and library filters use hash routes and work on static hosts without rewrite rules. Browser testing should cover article navigation, back behavior, search, category/evidence filters, empty states, copy buttons, browser draft save/restore, Markdown export, mobile layout and horizontal table scrolling.

## Hosting and preview status

The current design is named AI Skill Library. Existing historical Sites identity remains in site/.openai/hosting.json, but it is not used by the Vercel setup or the exported static template.

For later Vercel deployment, use the committed generated files under site/dist/ and the root vercel.json configuration. See [Vercel setup](VERCEL.md). The website has no runtime API, backend or environment-variable requirement. Rebuild after changing repository reports or the catalogue, then include the generated data.js in your eventual commit.

## Combination packs

`catalog/combinations.json` defines stage owners, handoff tasks, requirements, conflict handling and exact license blobs. `bundles.py` produces inert, deterministic ZIPs from pinned GitHub files after explicit source review. The website serves checked-in archives from `site/dist/downloads/`; `index.json` records their sizes and SHA-256 checksums. Update an archive and its index together after reviewing any pin changes. `site/build.py` rejects checksum drift. Unit tests also compare archive members, provenance and license hashes with the current catalogue.

The Combinations page provides workflow search, individual skill links, setup details and downloads. Recipe-only workflows intentionally have no ZIP or synthetic callable integration skill. The research playbook, configuration and review template live in `docs/RESEARCH.md` and `research/`. New manual collector runs use unique filenames to preserve previous snapshots.

### Claude Code / CLAUDE.md

Each downloadable pack also contains a root `CLAUDE.md` adapter. Keep the shared `.agents/skills` directory in the project and merge the adapter into an existing project CLAUDE.md rather than replacing that file. The adapter loads the chosen workflow explicitly by file path; it does not register native Claude slash commands or assume `.agents/skills` is automatically discovered by Claude Code.

Choose **Claude Code · CLAUDE.md** in the combination page to copy an explicit file-based prompt. CLI equivalent: `python3 bundles.py call react-motion --agent claude`. The default Codex prompt remains available. The adapter does not change upstream instructions, grant tool permissions or install dependencies. Neither host has an end-to-end runtime verification claim.

Reference: [Claude Code project memory](https://code.claude.com/docs/en/memory). CLAUDE.md supplies project instructions; a copied prompt requests a specific workflow.

## Skill sorting and member purposes

The Skills page supports curated order, latest tracked GitHub stars (descending/ascending), alphabetical name, newest research observation, and documentary Codex evidence level. Sorting applies after category, evidence and text filters, preserves the source catalogue order, and uses names to break ties. The URL's `sort` parameter restores the selection on reload. Research date uses the catalogue's original `observed_at`. Each card's evidence details include the count recorded during that review.

Combination members display their catalogue category, general purpose and task-specific workflow role as separate fields. **Contains skills for** selects workflows containing at least one skill in that category; all stages remain visible and in their original order. It intersects with the existing workflow search and works with either host prompt option.

Pure sorting and purpose-filter logic lives in `site/dist/library-ui.js`. Run `node --test tests/test_library_ui.cjs` (Node 18+) for its regression checks. `site/build.py` versions stylesheet and script URLs with content hashes so UI changes are not hidden by cached assets.

## MCP section and guided setup

`#mcp` opens the dedicated MCP section in the main navigation; the original `#connect` route remains an alias. The home page links to it through a connection callout. It explains the protocol and the distinction between skills and connectivity, then offers task previews using real catalogue entries. Previews do not contact the MCP server.

The four-step wizard lets users select Codex/Claude Code and macOS/Linux/Windows. Commands come from the tested `mcpSetupPlan` helper. Configuration generation prints settings for a user to merge; no web control executes commands or claims a connected client. The final step separates the terminal smoke test from the request to paste into the AI client. Full documentation remains in a collapsed technical reference.

## Education & tutoring and Diagrams & visualization

The 2026-11-29 weekly land adds `education-tutoring` (`#library/education-tutoring`) and `diagrams-visualization` (`#library/diagrams-visualization`) to the living category filters. `socratic-tutor` is the tutoring entry. `diagram-design` is the diagrams entry and stays reference-first. `review-animations` and `animate` stay under Website & UI. See the dated weekly report for pins, licenses, and the four new recipes.

## Planning & specs

The 2026-12-06 weekly land adds `planning-specs` (`#library/planning-specs`), labeled Planning & specs. It is for skills that turn a fuzzy idea into settled decisions and specs before code. `grilling` is the entry, and the `grill-me` alias is recorded with it. `grill-to-prd` appears in the combinations purpose filter for that category because `grilling` is a member. Combination records have no category field of their own. `make-interfaces-feel-better` stays under Website & UI. `file-pr` stays under Coding. `simple-english` stays under Writing & communication. `site/build.py` does not keep a category list; the filter labels live in `site/dist/app.js`.

## Presentations & PPT category

The 2026-11-15 round adds six presentation entries under `#library/presentations`. Summaries and requirements distinguish HTML delivery, native editable PowerPoint objects and image-only PPTX. All six are reference-only: the evidence manifests support source reading through MCP but do not constitute complete installations or new downloadable packs. Three recipes retain one deck-authoring owner and explicit review handoffs. See the dated presentation report for source identities, licensing, model requirements and verification limits.

## Skill Bridge

`#install` is the platform-selection and local installation page. Skill cards and combination cards link directly to `#install/skill/<id>` or `#install/combination/<id>`. Choose Codex, Claude Code or Cursor; project or user scope; macOS/Linux or Windows. Available portable packages expose archive hashes, preview/install commands and matching native chat prompts. Unavailable entries expose upstream requirements and an MCP reading route. Downloads and copy buttons do not install or send messages. Build packages with `python3 bridge.py --reviewed` before the website build; see [the complete guide](SKILL-BRIDGE.md).

## Native Codex install actions

Eligible skill and combination cards expose **Open installer in Codex**, which opens a full-SHA `$skill-installer` request in the composer. The Skill Bridge page adds a scope-aware native option when Codex is selected. Direct card requests use the built-in personal default; project requests require the real project path. Source links point to the same immutable GitHub commit. `site/dist/codex-installer.json` is generated only after committing the exported tree; `site/build.py` validates its local index and content hashes. See [Codex installer publication](CODEX-INSTALLER.md). Existing portable ZIPs and other-platform flows are preserved.

## Browser project import

Eligible cards link to the project import screen with `?import=project`. A click on **Choose project & install…** requests a directory handle and imports the selected package under the chosen agent’s project skills directory. After completion, the page shows the invocation and supported chat links. Browsers without directory access offer the ZIP installer.

`site/build.py` generates `bridge/browser-index.json` from the existing reviewed archives, checks the file list and every hash against the native export, and pins the index digest in `data.js`. The browser verifies both downloads, preflights all target skills and writes only package payloads. The fetches use static same-origin assets. There is no installation server.

Run `node --test tests/test_browser_import.cjs` for byte comparisons across all published packages. With Playwright and Chromium available, run `node scripts/smoke_browser_import.cjs` for the button flow, all three agent directories, shared members, conflicts, cancellation and fallback. Set `CHROME_PATH` to use an existing Chrome binary. The smoke test substitutes an isolated browser directory for the operating system’s folder picker.

## Traditional Chinese reading notes

**繁體中文解說** shows editorial explanations alongside the original English. It follows Traditional Chinese browser preferences on first visit and remembers an explicit choice on that device. Readers can switch while retaining filters, drafts and installation choices. Both English and Chinese search terms work in the catalogue, combinations and report index.

Maintain the explanations in `catalog/zh-Hant.json`, keyed by the original skill or workflow ID and report slug. Store a full translated report at `reports/translations/zh-Hant/<slug>.md`. The site renders that version and exports its Markdown while reading notes are enabled. Older reports have a Chinese synopsis and retain their original English body. Rebuild with `python3 site/build.py`.

With the site served locally and Playwright available, run `node scripts/smoke_reading_notes.cjs` to check Chinese search, language preference, draft preservation and the translated Markdown download.
