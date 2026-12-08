# Writing and Excel skills for drafting, editing and checking workbooks

Five additions cover three writing jobs and two Excel jobs. Start with the artifact you have in hand. A blank proposal needs a reader and a decision to explain. A finished sales page needs an editor. A workbook that already exists may need a formula audit before anyone edits it.

## Choose a writing skill

| Skill | Bring this | What to look for in the result |
|---|---|---|
| [doc-coauthoring](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md) | A decision, audience and rough notes | A proposal a new reader can use. Ask someone who missed the discussion to identify the decision, owner and open questions. |
| [content-research-writer](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/content-research-writer/SKILL.md) | An article idea and sources | An outline and draft with sources attached to claims. Open each citation and check that it supports the sentence beside it. |
| [copy-editing](https://github.com/coreyhaines31/marketingskills/blob/b985a4d730746020a35e0cc5b40b41ce09b296d4/skills/copy-editing/SKILL.md) | Existing marketing copy and a description of the reader | Targeted changes with reasons. For a one-line request, check that the rest of the page and the underlying offer survive the edit. |

Use copy-editing on a landing page with a weak opening. Use the library’s existing simple-english for a technical instruction that readers misunderstand. These tasks call for different editorial decisions.

## Choose an Excel skill

| Skill | Job | Practical acceptance check |
|---|---|---|
| [xlsx](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/SKILL.md) | Build or edit a local workbook using Python. Its upstream workflow uses openpyxl or pandas and a LibreOffice recalculation helper. | Create two sales rows of 120 and 180. A formula total should read 300 and become 330 when the first row changes to 150. Open the delivered workbook in the target spreadsheet application to check the result. |
| [audit-xls](https://github.com/anthropics/financial-services/blob/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/statement-auditor/skills/audit-xls/SKILL.md) | Inspect a range, worksheet or model and report affected cell addresses and severity. | On a disposable copy, place a value directly into one cell of a formula column. Ask for an audit of that sheet. Check that the report identifies the cell and leaves the workbook available for the owner’s decision. |

These are suggested acceptance checks. This review did not run either workbook workflow. A calculation engine can produce a valid number from the wrong range. For the xlsx workflow, inspect both the recalculated value and the cells the formula references. For audit-xls, supply formulas as well as displayed values. Macro-driven calculations need separate inspection.

## Codex and availability

| Skill | GitHub repository stars | Codex evidence | Distribution in this library |
|---|---:|---|---|
| doc-coauthoring | 205,787 | Unknown for this Claude-oriented workflow | Source reference. No folder-specific license notice was found. |
| content-research-writer | 81,240 | Collection-level upstream claim | Source reference. The repository describes Apache 2.0 and cautions that individual terms vary. |
| copy-editing | 65,155 | Upstream Codex plugin documentation and local discovery | Browser project import, Claude.ai upload ZIP and copy-only CLI with the MIT notice. |
| xlsx | 205,787 | Unknown | Source reference. The pinned skill has Apache 2.0 terms. Its full helper tree requires a separate runtime review. |
| audit-xls | 41,743 | Local discovery. Workflow compatibility remains unknown. | Browser project import, Claude.ai upload ZIP and copy-only CLI with the Apache 2.0 notice. |

The library CLI copied copy-editing and audit-xls into an isolated project using their pinned Git blob hashes. Codex returned both names through its skills/list API. No agent task was submitted and no upstream helper was executed. [Discovery record](https://github.com/Cold-ay/AI-Skills-Library/blob/main/reports/evidence/2026-12-08/codex-discovery.json)

## Use the reviewed skills in chat

Open [Copy Editing](https://ai-skill-library.vercel.app/#install/skill/copy-editing?import=project) or [Audit XLS](https://ai-skill-library.vercel.app/#install/skill/audit-xls?import=project). For Codex or Claude Code, choose your project folder and use the displayed invocation in a new project chat. For Claude.ai, choose the web chat platform, upload the skill ZIP in Claude’s Skills settings and enable it.

## Search method and one deferred candidate

We checked skills.sh for writing and spreadsheet leads, then searched GitHub for doc-coauthoring, copy-editing, content-research-writer, xlsx and Excel formula audit skills. For each shortlisted folder, we read SKILL.md, checked the repository README and licensing evidence, and recorded the default-branch commit, file blob IDs, UTC observation time and repository stars. The two entries from anthropics/skills share a single repository star count. The audit skill appears in several Anthropic plugin directories. This catalogue links the statement-auditor version once. [Dated GitHub observations](https://github.com/Cold-ay/AI-Skills-Library/tree/main/reports/evidence/2026-12-08)

We deferred Composio’s Excel Automation. It targets connected OneDrive workbooks through Rube MCP and an authenticated Excel toolkit. A local .xlsx file alone cannot supply those capabilities. Its display name contains a space, and we did not verify a portable Codex invocation or a live connection. [Pinned source](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/excel-automation/SKILL.md)
