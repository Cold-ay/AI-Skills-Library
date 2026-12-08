# AI Skills Library

An evidence-based catalogue of useful AI skills, with a small discovery/install CLI and an editorial report website. Covers website/UI, presentations/PPT, mobile app design, video, coding, token/context efficiency, research/automation, skill engineering, writing/editing, product management, electronics/EDA, mobile release, game development, writing/communication, education/tutoring, diagrams/visualization, planning and specs, and Excel workbooks.

**76 curated entries · 33 combinations · 5 downloadable packs · English originals and Traditional Chinese reading notes · Daily GitHub star tracking · Manual reports**

Use **繁體中文解說** on the website for Traditional Chinese explanations of skills, combinations and research reports. Search accepts terms such as 寫作 and 公式. The latest report compares three writing skills and two Excel skills. [English report](reports/2026-12-08-writing-excel.md) · [繁體中文全文](reports/translations/zh-Hant/2026-12-08-writing-excel.md)

## Discover a skill

Python 3.9+; standard library only. No paid API is needed to browse the library.

```sh
git clone https://github.com/Cold-ay/AI-Skills-Library.git
cd AI-Skills-Library
python3 skills.py list
python3 skills.py list --category website-ui
python3 skills.py list --query animation
python3 skills.py show taste-skill
```

[Browse the catalogue](docs/CATALOG.md) · [Read the video analysis](reports/2026-10-21-video-review.md) · [Weekly review 2026-10-21](reports/2026-10-21-weekly.md) · [On-demand review 2026-10-22](reports/2026-10-22-ondemand.md) · [On-demand review 2026-10-27](reports/2026-10-27-ondemand.md) · [Current discovery snapshot](reports/2026-10-21.md) · [Evidence standards](docs/CURATION.md)

## Install and call

Read the complete pinned skill folder, dependencies, compatibility evidence and license before installing. Then copy the reviewed files into your project:

```sh
python3 skills.py install taste-skill --dest /path/to/project/.agents/skills --reviewed
python3 skills.py call taste-skill 'Review the visual direction of this website'
```

`call` prints `$design-taste-frontend Review the visual direction of this website`. Paste it into a new Codex session after confirming the skill is loaded. The invocation uses the skill's frontmatter name, which can differ from its catalogue ID.

Use `--dest ~/.agents/skills` explicitly for a personal destination. Existing skills are never overwritten. Entries needing a full plugin, shared dependencies, binary launchers or hooks point to upstream installation instead of using standalone copying.

Installation only downloads pinned files and verifies Git blob hashes. It does not execute third-party scripts, hooks or skill instructions. Later use inside an agent can invoke tools, so review the source first.

## Where to start

| Task | Suggested entry | Main requirement |
|---|---|---|
| Distinctive website art direction | taste-skill | Node 22+ and a supported browser for its scripts |
| Product UI and design-system choices | ui-ux-pro-max | Upstream Codex installation and Python data search |
| Design critique and polish | impeccable | Review upstream binary launcher and native hooks |
| Layout variety and design audit | hallmark | Review optional service integrations |
| React performance | react-best-practices | Match rules to your framework version |
| Accessibility and interface review | web-design-guidelines | Reads external guidelines at use time |
| Web animation | gsap-core | GSAP in your target project |
| Record-ready article presentations | web-video-presentation | Vite, React and TypeScript; optional TTS |
| Programmatic video | remotion-best-practices | Node.js and Remotion |
| Long-session handoff | context-compression | Measure quality as well as token use |
| Session context setup and handoffs | context-engineering | Instruction-only; keep it separate from context-compression |
| De-AI prose before publishing | humanizer | Instruction-only; the packaging script is not installed |
| Product requirements | deliver-prd | Apache-2.0 skill folder; review optional local project memory before sharing |
| KiCad design review | kicad | Instruction markdown only; upstream Python scripts are not installed |
| Clear explanations | clear-communication | This skill folder only; not the COMPASS personal OS |
| Research citations | zotero | Zotero Desktop and its complete plugin |
| Plugin engineering | plugin-creator | Upstream repository workflow |

Codex labels distinguish static official evidence, upstream support claims and unknown compatibility. **None of the third-party workflows has been runtime-tested in Codex.** Three deprecated `openai/skills` entries remain migration references; current official examples are in [openai/plugins](https://github.com/openai/plugins).

## Reports and website

The redesigned AI Skill Library uses static HTML, CSS and JavaScript. See [Vercel setup](docs/VERCEL.md) for its hosting configuration.

The star tracker opens on the home URL and at `#stars`. Search by skill or repository, sort by total or gain, and expand an observation date to see its history. GitHub Actions collects repository stars daily at 00:17 UTC (08:17 Hong Kong). Each skill from a shared repository uses the same readings. [Star tracking and publishing](docs/WEBSITE.md#github-star-tracker)

Reports are added manually under `reports/`. The existing 2026-10-21 snapshot is preserved, including its collection errors. The video review and the 2026-10-21 weekly review are separate dated articles. No weekly schedule, report automation or scheduling template is included.

The `site/` directory contains the AI Skill Library website: report articles, a searchable skill catalogue, topic filters, and a browser-local Markdown draft editor with export. Published pages are generated from repository reports and catalogue data.

```sh
python3 site/build.py
python3 -m http.server 8765 --directory site/dist
```

Open `http://localhost:8765`. See [website publishing and authoring](docs/WEBSITE.md). Browser drafts stay on that browser until exported; publishing a report requires adding its Markdown to this repository and rebuilding/redeploying the site.

The optional `python3 report.py` collector is **manual only**. It reads public GitHub metadata and writes a dated snapshot; it never modifies the curated catalogue. API failures are recorded and return a failing exit status. The script is not used by the website build.

## Validate

```sh
python3 -m unittest discover -s tests -v
node --test tests/test_library_ui.cjs tests/test_browser_import.cjs
python3 skills.py validate
python3 site/build.py
```

Tests cover catalogue invariants, safe installation, integrity failure rollback, report evidence and safe website generation. See [validation notes](docs/VALIDATION.md).

Official reference: [Build skills](https://learn.chatgpt.com/docs/build-skills). Third-party projects retain their own licenses. This library stores original curation notes, source links and file manifests and reviewed downloadable packs with unchanged third-party files and their licenses.

## Combinations and downloads

Browse [workflow combinations](https://ai-skill-library.vercel.app/#combinations): five downloadable packs and twenty-eight recipes. Recipes describe setup requirements and static integration proposals; they are not ZIPs or runtime-tested integrations. Each explains its stages, handoff artifacts, prerequisites, conflicts and evidence limits. Packs include pinned original skill files, MIT license texts, provenance manifests and a `combination-*` orchestration skill. They are static integration proposals; no end-to-end Codex runtime test is claimed.

```sh
python3 bundles.py list
python3 bundles.py show react-motion
python3 bundles.py call react-motion
# After source/license review, build a fresh archive (never runs upstream code):
python3 bundles.py build react-motion --out /tmp/react-motion-new.zip --reviewed
```

Review and extract downloaded ZIPs in a staging directory. Copy `.agents/skills` into a project after checking existing folders; install runtime dependencies separately. Start a new Codex session and invoke `$combination-react-motion <your task>`. Check archive checksums in `site/dist/downloads/index.json`.

For your own discovery, use the [research playbook](docs/RESEARCH.md), [editable search configuration](research/queries.json), and [review template](research/review-template.md). The [expansion report](reports/2026-10-21-combinations.md) records seven additional skills, decisions and source limitations. Collection remains manual.

### Claude Code support

Packs include `CLAUDE.md` alongside the shared `.agents/skills` source files. Merge the adapter into your project's existing CLAUDE.md, keep the skill folders, then choose **Claude Code · CLAUDE.md** on the website or run:

```sh
python3 bundles.py call react-motion --agent claude
```

Paste the resulting file-based request into Claude Code. This does not install native slash commands, execute code or establish runtime compatibility. See [host setup](docs/WEBSITE.md#claude-code--claudemd).

## Latest research: coding, context and mobile

The [2026-10-31 research round](reports/2026-10-31-coding-context-mobile.md) adds 9 skills and revisits 2 already catalogued workflows across coding quality, durable context and mobile app design. Browse the dedicated [Mobile app design category](https://ai-skill-library.vercel.app/#library/mobile-app). Sources include Superpowers, Context Engineering, Expo, SwiftUI Expert and Vercel. Stars were observed on 2026-10-30; immutable sources, requirements and host evidence are preserved. No runtime compatibility or token-saving percentage is claimed.

Three additional recipes cover evidence-led coding, durable context/handoff and Expo design review. Future manual searches can use `research/queries-coding-context-mobile.json`.

## Connect through MCP

Use the [MCP setup guide](docs/MCP.md) or the [website connection page](https://ai-skill-library.vercel.app/#connect) to connect Codex, Claude Code or another local stdio MCP client. One read-only server exposes skill/workflow search, provenance, hash-verified instruction reads, reports and task prompts. It does not install or execute third-party skills.

Python 3.10+; optional isolated environment:

```sh
python3 -m venv .venv-mcp
.venv-mcp/bin/python -m pip install -r requirements-mcp.txt
.venv-mcp/bin/python scripts/smoke_mcp.py
.venv-mcp/bin/python mcp_server.py --config codex
# Or print Claude-style JSON:
.venv-mcp/bin/python mcp_server.py --config claude
```

Merge the generated configuration into the client and reconnect. Skill cards offer Copy MCP prompt; combination prompts can target MCP. The static Vercel site is not a hosted MCP endpoint. Source retrieval still requires public GitHub access and any upstream plugin/runtime prerequisites. See the guide for Windows setup, protocol tests and limits.

## Website skills topic review — 2026-11-05

Added Design of Everyday Things, Microinteractions and Playwright Best Practices from the GitHub ai-skills topic, plus a licensed design pack and a website QA recipe. See the [dated review](reports/2026-11-05-ai-skills-topic.md) for pinned sources, exact stars, Codex evidence, caveats, deferrals and the reproducible search method. New entries declare root `license_files`; the copy-only installer preserves those pinned notices under each installed skill’s `LICENSES/upstream/` directory.

## Weekly review — 2026-11-29

The [2026-11-29 weekly review](reports/2026-11-29-weekly.md) adds five skills and two categories: Education & tutoring (`socratic-tutor`) and Diagrams & visualization (`diagram-design`). `review-animations` and `animate` are website/UI motion skills. `nestjs` is reference-first official NestJS guidance. Four recipes are static-reviewed only. No new ZIP. Existing catalogue star counts were not rewritten.

## Weekly review — 2026-12-06

The [2026-12-06 weekly review](reports/2026-12-06-weekly.md) adds four skills and one category, Planning & specs (`planning-specs`). `grilling` (with its `grill-me` alias) is the planning entry. `make-interfaces-feel-better` is a website/UI polish review. `file-pr` opens a real, non-draft GitHub pull request only when the user asks, and can fall back to the GitHub REST API when GraphQL is rate-limited. `simple-english` is the skill folder only; its session hook is a separate install and is not shipped. Three recipes are static-reviewed only. `evidence-led-coding` gains an optional file-pr tail; `gh` is not a prerequisite of that base combo. No new ZIP. Existing catalogue star counts and pins were not rewritten.

## Presentation skills research — 2026-11-15

The [dated presentation review](reports/2026-11-15-presentation-skills.md) compares Frontend Slides, Magazine Web PPT, HTML PPT Studio, PPT Master, baoyu-slide-deck and visual-style-ppt. Browse the new [Presentations & PPT category](https://ai-skill-library.vercel.app/#library/presentations). These six entries are reference-only with pinned reading manifests, actual repository stars, output/editability distinctions and upstream-claimed Codex evidence. Three recipes provide staged handoffs; no new ZIP or runtime compatibility claim is made.

## Skill Bridge — use the library in your agent

On an eligible skill or combination card, click **Import to project…**, choose Codex, Claude Code or Cursor, then **Choose project & install…**. Grant the browser access to the same project you open in your agent. The site verifies the selected package, saves its skill folders and shows the invocation to use in a new chat. Try [Clear Website Interactions](https://ai-skill-library.vercel.app/#install/combination/clear-website-interactions?import=project).

Browser import covers 11 reviewed skills and five complete combinations. Use desktop Chrome or Edge with folder access. The ZIP installer supports personal scope and browsers without folder access. Reference-only entries link to their source and MCP setup. [Skill Bridge guide](docs/SKILL-BRIDGE.md)

For writing and Excel, choose [Copy Editing](https://ai-skill-library.vercel.app/#install/skill/copy-editing?import=project) or [Audit XLS](https://ai-skill-library.vercel.app/#install/skill/audit-xls?import=project). Select Codex or Claude Code and import into the project you use for chat. Select **Claude.ai · web chat** for a skill ZIP to upload and enable in Claude’s Skills settings.

## Codex built-in installer

**Open installer in Codex** opens a draft request for the built-in `$skill-installer`. Review and send it in Codex. Card links use personal scope. Skill Bridge also offers project scope and a copyable request. Each request pins the Git commit and lists every required skill directory. [Native Codex guide](docs/CODEX-INSTALLER.md)
