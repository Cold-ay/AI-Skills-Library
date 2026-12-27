---
name: combination-polish-findings-to-icon-fix
description: Fix inconsistent, misaligned, or missing icons on an existing web interface while preserving the app's icon system.
---

# Polish findings to icon fix

Fix inconsistent, misaligned, or missing icons on an existing web interface while preserving the app's icon system.

Use only when this combination is explicitly requested. Follow the stages in order; do not load all skills at once. Host and user instructions take precedence. Never install dependencies, send data or run bundled scripts without reviewing them for the current task.

## Stages

### 1. Review the screen without editing

Read ../make-interfaces-feel-better/SKILL.md. Review the screen without editing it and produce its findings table. Hand off the reviewed screen and the selected Icons rows (Severity, Location, Before, After, Why), plus the host's icon package, wrapper, and tokens. If there are no icon findings, stop.

### 2. Fix only the approved icon findings

Read ../icon-design/SKILL.md. Take only the icon findings the user approves. Reuse an existing icon first, use an authoritative asset second, and draw a matching custom icon only for a gap. Integrate the result into the host's icon wrapper. Return the changed SVG or component files and the audit result.

## Dependencies

An existing web UI project. For SVG work, icon-design calls for its bundled icon_tool.py audit, which needs Python 3.10+ and only the standard library. A browser is needed to inspect the screen. No account or external service. The ZIP itself is inert; using the icon auditor later is a separate action by the user. make-interfaces-feel-better: https://github.com/jakubkrehel/make-interfaces-feel-better/blob/7e2fab591128e6d41fa03e04f4a4926136c0b3cf/skills/make-interfaces-feel-better/SKILL.md (jakubkrehel/make-interfaces-feel-better @ 7e2fab591128e6d41fa03e04f4a4926136c0b3cf, SKILL.md blob e47b87b369396655fa6bea7240c17f108ea494d5). icon-design: https://github.com/Jaksenc/icon-design/blob/da41f91f2d72e467571eb4332a8c0d113279b795/skills/icon-design/SKILL.md (Jaksenc/icon-design @ da41f91f2d72e467571eb4332a8c0d113279b795, SKILL.md blob 17a35416486b27447a162964c91332da4b0381cf). Both members are catalogued, standalone, installable, and MIT. All 7 + 28 catalogued files match the recorded blob hashes; relative Markdown links stay within each skill folder. Licenses: make-interfaces-feel-better MIT LICENSE blob 6a067e906e1346e640a0cda6ed37c5fb793104e4; icon-design MIT LICENSE blob 7a909eedf1fcc49ac564ac60dd0528d1ff6478af. Include both license files. Exclude icon-design repository-level contributor hooks (.githooks/pre-commit). Evidence: make-interfaces-feel-better icons guide and Review Output Format; icon-design SKILL.md and interface integration guide. Complements interaction-spec-to-polish-review, which ends with a polish review, and clear-website-interactions. Static-reviewed only. Codex support for each member stays as already catalogued and does not establish support for this combination.

## Conflicts and limits

Both skills give guidance on icon stroke weight, sizing, and alignment. make-interfaces-feel-better owns the initial review and other interface categories. Resolver: icon-design owns the icon assets and preserves the host icon system. If a polish suggestion would break that system, keep the host convention and report the difference to the user. Do not run a second design director such as impeccable or taste-skill in the same pass.

Compatibility is proposed from static source review, not an end-to-end Codex runtime test. Stop and report missing dependencies rather than silently substituting tools.
