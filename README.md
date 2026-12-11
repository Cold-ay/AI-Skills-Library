# AI Skills Library

Find an AI agent skill for a task, check its source and requirements, and use it in your project. The library covers 76 curated skills and 33 workflows, including 5 downloadable packs. Each skill card links to the reviewed source and shows its repository’s GitHub star count, refreshed daily.

**[Browse skills](https://ai-skill-library.vercel.app/#library)** · [Explore workflows](https://ai-skill-library.vercel.app/#combinations) · [Install in your agent](https://ai-skill-library.vercel.app/#install) · [Connect via MCP](docs/MCP.md)

**繁體中文入門**　在技能頁搜尋「寫作」或「公式」，開啟「繁體中文解說」即可閱讀技能用途與使用條件。有 **匯入專案…** 按鈕的技能可直接加入本機專案。[瀏覽技能](https://ai-skill-library.vercel.app/#library) · [寫作與 Excel 選用指南](reports/translations/zh-Hant/2026-12-08-writing-excel.md)

## Choose a skill

| What do you want to do? | Where to start |
| --- | --- |
| Edit a draft for clarity and tone | [Copy Editing](https://ai-skill-library.vercel.app/#library?q=copy-editing) |
| Audit formulas in an Excel workbook | [Audit XLS](https://ai-skill-library.vercel.app/#library?q=audit-xls) |
| Review React performance | [React Best Practices](https://ai-skill-library.vercel.app/#library?q=react-best-practices) |
| Choose a presentation format | [Compare six presentation skills](reports/2026-11-15-presentation-skills.md) |
| Combine interaction design and animation | [Clear Website Interactions pack](https://ai-skill-library.vercel.app/#install/combination/clear-website-interactions?import=project) |

## Use a skill in your project

1. Open a skill card and expand **Evidence & installation** to check its pinned source, prerequisites and compatibility evidence.
2. For a reviewed package, choose **Import to project…**, select Codex, Claude Code or Cursor, then **Choose project & install…**. In desktop Chrome or Edge, select the project folder you use with that agent.
3. Open a new chat in that project and use the invocation shown after import. For example, in Codex you can ask `$copy-editing Edit this introduction for clarity.`

Browser import covers 11 skills and 5 workflow packs. Other cards link to upstream setup or source-reading options. For a personal installation, use the ZIP installer or **Open installer in Codex**. Copy Editing and Audit XLS also offer a skill ZIP for Claude.ai under **Claude.ai · web chat**. [Installation guide](docs/SKILL-BRIDGE.md) · [Codex installer](docs/CODEX-INSTALLER.md)

## Use the command line

The catalogue CLI uses Python 3.9+ and the standard library. After cloning, you can search and inspect entries offline.

```sh
git clone https://github.com/Cold-ay/AI-Skills-Library.git
cd AI-Skills-Library
python3 skills.py list --query animation
python3 skills.py show copy-editing
```

After reviewing the source and license, replace `/path/to/project` with your project directory. The installer verifies pinned file hashes before copying. The final command prints the prompt to paste into Codex.

```sh
python3 skills.py install copy-editing --dest /path/to/project/.agents/skills --reviewed
python3 skills.py call copy-editing 'Edit this introduction for clarity.'
```

To inspect a multi-skill workflow and its handoffs, run `python3 bundles.py show react-motion`. To search the library and read pinned instructions from an MCP client, follow the [local MCP setup guide](docs/MCP.md).

## Sources and research

Each entry records the reviewed commit, source files, licensing information and host compatibility evidence. Codex compatibility labels distinguish static evidence, upstream claims and unknown support. End-to-end runtime verification is still pending for these third-party workflows. The 28 workflow recipes document proposed integrations, and the 5 downloadable packs include source manifests and upstream license files. [Curation standards](docs/CURATION.md) · [Skill catalogue](docs/CATALOG.md)

Read the [research reports](https://ai-skill-library.vercel.app/#reports) for comparisons and selection decisions. The [writing and Excel review](reports/2026-12-08-writing-excel.md), [coding and mobile review](reports/2026-10-31-coding-context-mobile.md) and [presentation review](reports/2026-11-15-presentation-skills.md) include the sources behind those recommendations. [Report archive](reports/) · [Research playbook](docs/RESEARCH.md)

## Run the site locally

```sh
python3 site/build.py
python3 -m http.server 8765 --directory site/dist
```

Open [the local Skills page](http://localhost:8765/#library). The source catalogue is in [catalog/skills.json](catalog/skills.json) and the workflows are in [catalog/combinations.json](catalog/combinations.json). [Website and star updates](docs/WEBSITE.md) · [Vercel setup](docs/VERCEL.md) · [Validation](docs/VALIDATION.md)
