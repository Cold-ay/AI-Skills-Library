# AI Skill Library website

AI Skill Library is a static, English-language journal generated from the reviewed repository reports and skill catalogue. Its source is in site/; its deployable files are in site/dist/.

## Read and explore

- Journal: featured video review, searchable report archive and topic filters.
- Articles: full reports, readable comparison tables, original Markdown links and downloads.
- Skill library: keyword search, category filters for every catalogue category (including Education & tutoring, Diagrams & visualization, Security, Infrastructure & DevOps, and 3D & creative coding), compatibility filters, evidence details and copyable invocation prompts.
- **Ask the Library** matches task descriptions against the local catalogue. The example shows a fixed email revision. Queries stay on the device.
- Curation: evidence labels and the manual editorial standard.

The static site includes a bundled star snapshot. Skill cards also read a newer public data feed when available.

## Skill card star counts

On the Skills page (`#library`), each card shows the latest GitHub star count for its source repository. Selecting the count opens the repository on GitHub. Its tooltip includes the observation date. The collection time appears beneath the filters. Both star sort options use the displayed counts. Skills in a shared repository show the same total.

The [refresh workflow](../.github/workflows/update-stars.yml) runs on the default branch daily at 00:17 UTC with GitHub Actions enabled. **Actions → Update repository stars → Run workflow** also starts a collection. The workflow uses the built-in token with permission to write the `star-history` branch. It publishes a single `stars.json` there. The browser checks that public feed on load and every 15 minutes while visible. Later observations reach an existing site deployment without a rebuild. If hosted from a fork, set the feed URL in `site/dist/star-tracker.js` to that fork.

Failed repository reads retain the last count with its date. If every read fails, the job fails and the published feed stays at its last successful collection. If the browser cannot reach the feed, it uses the newest snapshot available from its cache or the site build. To update the bundled copy, run `python3 scripts/update_stars.py` followed by `python3 site/build.py`. The collector accepts an optional `GH_TOKEN` environment variable for authenticated GitHub API access.

## Publish a report from the repository

1. Create a dated Markdown file in `reports/` and check its sources and compatibility claims.
2. Run `python3 site/build.py` to regenerate the catalogue and asset versions.
3. Review and commit the source and updated static files together. The public site has no draft editor.

The renderer supports headings, paragraphs, bullet lists, fenced code, tables, inline code, bold text and HTTPS/HTTP links. Raw HTML is escaped. Keep documents within this subset for predictable output. Repository links remain the source of truth.

## Preview and test

```sh
python3 site/build.py
python3 -m http.server 8765 --directory site/dist
python3 -m unittest discover -s tests -v
```

Open http://localhost:8765. Article and library filters use hash routes and work on static hosts without rewrite rules. Browser testing should cover article navigation, back behavior, search, category/evidence filters, empty states, copy buttons, local task matching, Markdown downloads, mobile layout and horizontal table scrolling.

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

## Security, infrastructure, and 3D categories

The 2026-12-27 weekly land adds three categories. `security` (`#library/security`), labeled Security, is for defensive vulnerability review. `security-audit` is the entry; its card requirements record scripts, inherited environment variables during delegation, and Cloudflare's container warning. `infrastructure-devops` (`#library/infrastructure-devops`), labeled Infrastructure & DevOps, is for cloud and IaC operations. `terrashark` is the entry; its default-branch pin is 2026-09-13. `3d-creative-coding` (`#library/3d-creative-coding`), labeled 3D & creative coding, is for real-time Three.js and WebGL scenes. `threejs-cinematic-scenes` is the entry. `icon-design` stays under Website & UI. `gamedev-craft-audit` stays under Game development and does not package `assets/` screenshots. `site/build.py` does not keep a category list; the filter labels live in `site/dist/app.js`.

## Combinations land — 2026-12-27

The combinations follow-up adds five static-reviewed workflows. `godot-2d-audit-fix` and `polish-findings-to-icon-fix` are downloadable packs. `nestjs-security-diff-review`, `terraform-change-to-pr`, and `workbook-build-then-audit` are recipes. Combination records have no category field of their own. `godot-2d-audit-fix` appears under Game development because `gamedev-craft-audit` and `2d-essentials` are members. `polish-findings-to-icon-fix` appears under Website & UI. `nestjs-security-diff-review` appears under Coding and Security. `terraform-change-to-pr` appears under Infrastructure & DevOps and Coding. `workbook-build-then-audit` appears under Excel & spreadsheets. `threejs-cinematic-scenes` stays solo. The existing `article-to-presentation` pack stays unchanged; the remotion-dev/skills license watch remains a packaging caution only.

## Presentations & PPT category

The 2026-11-15 round adds six presentation entries under `#library/presentations`. Summaries and requirements distinguish HTML delivery, native editable PowerPoint objects and image-only PPTX. All six are reference-only: the evidence manifests support source reading through MCP but do not constitute complete installations or new downloadable packs. Three recipes retain one deck-authoring owner and explicit review handoffs. See the dated presentation report for source identities, licensing, model requirements and verification limits.

## Skill Bridge

`#install` is the platform-selection and local installation page. Skill cards and combination cards link directly to `#install/skill/<id>` or `#install/combination/<id>`. Choose Codex, Claude Code or Cursor; project or user scope; macOS/Linux or Windows. Available portable packages expose archive hashes, preview/install commands and matching native chat prompts. Unavailable entries expose upstream requirements and an MCP reading route. Downloads and copy buttons do not install or send messages. Build packages with `python3 bridge.py --reviewed` before the website build; see [the complete guide](SKILL-BRIDGE.md).

## Native Codex install actions

Eligible skill and combination cards expose **Open installer in Codex**, which opens a full-SHA `$skill-installer` request in the composer. The Skill Bridge page adds a scope-aware native option when Codex is selected. Direct card requests use the built-in personal default; project requests require the real project path. Source links point to the same immutable GitHub commit. `site/dist/codex-installer.json` is generated only after committing the exported tree; `site/build.py` validates its local index and content hashes. See [Codex installer publication](CODEX-INSTALLER.md). Existing portable ZIPs and other-platform flows are preserved.

## Read-only setup guides

Old `?import=project` links open the setup guide. The site offers downloads without requesting access to a project folder. The package reader in `site/browser-import.js` stays outside the public directory.

Run `node --test tests/test_browser_import.cjs` to compare archive contents against reviewed files. With Playwright and Chromium installed, run `node scripts/smoke_browser_import.cjs` to verify local search, setup links, download contents and the absence of write controls. Set `CHROME_PATH` to use an existing browser binary.

## Publishing catalogue updates

The website uses the English descriptions in `catalog/skills.json` and `catalog/combinations.json` for cards, workflow stages, search and setup. Reports and their Markdown downloads come from `reports/*.md`. Only these original sources need editorial updates.

Run `python3 skills.py validate` and `python3 site/build.py`. With the site served locally and Playwright available, run `node scripts/smoke_catalogue.cjs` to check search, navigation and report downloads.
