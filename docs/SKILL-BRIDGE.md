# Skill Bridge: download, install, use in chat

Skill Bridge installs reviewed skill files into local projects for Codex, Claude Code and Cursor. [Open Skill Bridge](https://ai-skill-library.vercel.app/#install).

## Import from your browser

1. Click **Import to project…** on a skill or combination. Choose your local agent and **One project**.
2. Expand the file count to see the included folders and their pinned sources. Click **Choose project & install…**, select the project root and grant folder access when the browser asks.
3. When the site reports **Ready**, open that project in your agent and use the displayed invocation in a new chat. **Open prompt in Codex** and **Open prompt in Cursor** prepare an editable prompt. Select the imported project in the app before sending. Claude Code users can copy the displayed slash command into a project session.

The import uses the browser's directory picker over HTTPS or localhost. Desktop Chrome and Edge support the required APIs. A browser or device policy can restrict folder access and individual file types. The ZIP download and the Codex installer request are available alternatives. Personal installs use those alternatives. [Browser folder access](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access), [Codex chat links](https://learn.chatgpt.com/docs/reference/commands#deep-links), [Cursor prompt links](https://cursor.com/docs/integrations/deeplinks).

The browser fetches the existing reviewed ZIP from the site and checks its SHA-256, the extraction index and every payload file before writing. The index includes only native skill files and their licenses. Project files stay on the device. Matching files can be shared across combinations or reused on retry. Unexpected content in a target skill folder stops the import. Each write is checked after saving. If a write fails, the site reports the affected path and completed count. Completed files and any partially created folders remain available for inspection before retry. Support files are written first and the combination entry point is written last. Importing a package executes no upstream code.

## Codex built-in installer option

**Open installer in Codex** opens a draft containing the pinned GitHub paths for the selected skill or complete combination. Review and send the request in Codex. **Copy Codex install request** is available in Skill Bridge. The direct card action uses the built-in personal destination, normally `$CODEX_HOME/skills` or `~/.codex/skills`. Choosing project scope on the bridge adds `--dest <project>/.agents/skills`. The helper processes folders sequentially. [Native installer guide](CODEX-INSTALLER.md).

## Portable ZIP option

Download the ZIP, extract it and review the included Python installer and payload. The installer requires Python 3.9+. It previews the destination before copying files. The steps below cover project and personal installs.

## Supported local platforms

| Platform | Project skills | Personal skills | Native chat invocation |
|---|---|---|---|
| Codex | `<project>/.agents/skills/` | `~/.agents/skills/` | `$skill-name <your task>` |
| Claude Code | `<project>/.claude/skills/` | `~/.claude/skills/` | `/skill-name <your task>` |
| Cursor | `<project>/.cursor/skills/` | `~/.cursor/skills/` | `/skill-name <your task>` |

These directory and invocation conventions are documented in [official Codex skills documentation](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills) and [Cursor skills](https://prod.cursor.com/help/customization/skills), checked on 2026-11-15. Package structure follows those conventions; upstream runtime behavior in each host is not thereby verified.

Local installation does not sync a cloud account, upload a skill, register an MCP server or configure a remote worker. Install in the environment where the agent actually runs. Platform policies or agent versions may restrict discovery. Start a new chat in the selected project and confirm the skill appears; if native discovery is unavailable, explicitly ask the agent to read the installed SKILL.md. This bridge does not use undocumented deep links to open or submit chat messages.

## Example: one skill

Download `skill-microinteractions.zip`, extract the entire archive, and open a terminal inside `ai-skill-library-skill-microinteractions/`.

Preview the destination and verify the payload without making changes:

```sh
python3 install.py --platform codex --scope project --project "/absolute/path/to/your/project"
```

Review README.md, install.py, PACKAGE.json and the payload. Compare the archive SHA-256 against the website. After review, copy files into the selected project:

```sh
python3 install.py --platform codex --scope project --project "/absolute/path/to/your/project" --reviewed
```

For all local projects, choose personal scope explicitly:

```sh
python3 install.py --platform codex --scope user --reviewed
```

On Windows use `py -3` in place of `python3`, and provide the real Windows project path. The website generates the matching command. For Claude Code or Cursor change `--platform` to `claude` or `cursor`. Do not paste a placeholder project path unchanged.

After installation, open a new Codex chat in that project and use:

```text
$microinteractions Review this form's success, failure and repeated-click feedback.
```

The equivalent native request in Claude Code or Cursor begins `/microinteractions`. A file-based fallback is an explicit request to read the installed SKILL.md; an account's web chat does not automatically see local files.

## Install from the agent chatbox

The website also offers **Copy setup request**. Paste it into a local Codex, Claude Code or Cursor agent with network, filesystem and terminal tools. The request pins the archive URL and SHA-256, asks for archive-path inspection and source review, runs the destination preview, and installs only after those checks pass. Project scope means that agent’s current project; confirm the current project in your session before pasting. User scope means that agent environment’s current user. The agent stops on conflicts, missing permissions or unsuitable code. The website does not send the request, execute it, or claim installation succeeded. Afterward, confirm installed paths and open a new chat to invoke the skill.

## Example: a combination

Download `combination-clear-website-interactions.zip`. Run its installer for the chosen platform and scope. It copies the two original skills and a library-authored `combination-clear-website-interactions` wrapper into the same native skills root. Sibling file references remain valid.

```text
$combination-clear-website-interactions Review the skill download and onboarding flow.
```

Claude Code / Cursor use `/combination-clear-website-interactions`. Unlike the older shared `.agents` ZIP adapters, bridge packages install natively into the chosen host's directory. They do not require editing or replacing a project CLAUDE.md or AGENTS.md. Existing downloads and their CLAUDE.md adapters are preserved unchanged.

## What is available

The bridge publishes 11 standalone skills and five combinations. Nine skills come from the five reviewed MIT packs. The two additional standalone packages contain the complete catalogue-pinned files and license notices for copy-editing (MIT, six files) and audit-xls (Apache 2.0, two files).

| Skill | Codex project chat | Claude Code project chat |
|---|---|---|
| [Copy Editing](https://ai-skill-library.vercel.app/#install/skill/copy-editing?import=project) | `$copy-editing Edit this paragraph while preserving my voice.` | `/copy-editing Edit this paragraph while preserving my voice.` |
| [Audit XLS](https://ai-skill-library.vercel.app/#install/skill/audit-xls?import=project) | `$audit-xls Review the attached workbook and identify suspect formulas by cell.` | `/audit-xls Review the attached workbook and identify suspect formulas by cell.` |

For Claude.ai, choose **Claude.ai · web chat** on either skill’s install page and download the skill ZIP. Open **Customize → Skills**, choose **+ → Create skill → Upload a skill**, upload the ZIP and enable the skill. Start a chat with the example prompt and your text or workbook. These two upload ZIPs have one top-level skill folder with its original files and license. [Claude’s upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Other catalogue entries remain selectable with clear upstream-setup messaging and an MCP/source route. `installable` in the legacy copy-only CLI is not sufficient proof of a complete licensed portable package. The bridge does not infer missing root licenses, silently drop support files or package reference-only presentation skills. More sources can be added after full dependency, license and packaging review.

## Portable installer behavior

- Validates the package inventory and SHA-256 of every payload file before changing destination folders. Hashes detect content drift, not publisher authenticity; keep the downloaded installer itself within your source review.
- Preserves original upstream skill bytes and copies pinned license notices inside each skill's `LICENSES/upstream/` folder. The library-authored workflow wrapper removes Codex-specific invocation wording while retaining stage file references.
- Copies passive files only. No payload module is imported and no upstream script, hook, installer, service, dependency or agent is executed. Once you ask an agent to use a skill, normal host/user instructions and permissions still apply.
- Stops if any target skill folder already exists, including symlinks. It does not merge, overwrite or remove existing skills. A combination whose members are already present will also stop: use that existing setup, a separate project, or the MCP workflow after reviewing requirements.
- Rejects path traversal, unsupported Windows names, symlink sources/targets, conflicting paths and size violations. Reserves new target folders exclusively and rolls back those new folders on a copy failure. Empty parent directories may remain.
- Does not modify credentials, client settings, project instruction files or the existing MCP read-only service. Upstream runtime dependencies are separate from the installer.

## Maintainer build and validation

```sh
python3 bridge.py --reviewed
python3 site/build.py
python3 -m unittest discover -s tests -q
node --test tests/test_library_ui.cjs tests/test_browser_import.cjs
```

`bridge.py` reads the verified archives and the explicitly selected standalone files in `catalog/reviewed/` offline. Standalone inputs can be staged with the catalogue CLI’s reviewed install into that directory. The builder checks each source file and license against its catalogue Git blob before generating archives. It verifies original file/license hashes, builds deterministic self-contained ZIPs under `site/dist/bridge/` and writes their index. `site/build.py` verifies each published bridge ZIP checksum before including its metadata. Rebuild bridge archives whenever the installer, source pins, source packages or workflow definitions change. Do not hand-edit the generated archives or index.

Validation covers all three local directory layouts, project/personal scope, dry-run behavior, conflict and hash failures, symlink rejection, rollback, original file/license preservation, deterministic builds and running a standalone packaged installer outside this repository. It does not claim a successful native skill session inside Codex, Claude Code or Cursor.
