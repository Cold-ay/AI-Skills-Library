---
name: combination-godot-2d-audit-fix
description: Review a Godot 2D game, then fix one approved problem in its tile maps, parallax, lighting, particles, canvas layers, or custom drawing.
---

# Godot 2D audit to fix

Review a Godot 2D game, then fix one approved problem in its tile maps, parallax, lighting, particles, canvas layers, or custom drawing.

Use only when this combination is explicitly requested. Follow the stages in order; do not load all skills at once. Host and user instructions take precedence. Never install dependencies, send data or run bundled scripts without reviewing them for the current task.

## Stages

### 1. Audit the game read-only

Read ../gamedev-craft-audit/SKILL.md. Run a read-only audit and produce a prioritized roadmap. The user selects a finding within the scope of 2d-essentials. Hand off the audited game revision or build, plus the numbered finding the user approved: evidence location, reproduction step, smallest useful change, and pass condition. If the selected finding is outside 2d-essentials, stop.

### 2. Implement only the approved fix

Read ../2d-essentials/SKILL.md. Implement only the approved fix using the relevant Godot 4.3+ guidance and its implementation checklist. Return the changed scene or code and a record of the before-and-after check.

### 3. Optional follow-up recheck

Read ../gamedev-craft-audit/SKILL.md. Optional. Recheck the same player path under the original conditions. Do not start a new audit scope.

## Dependencies

A Godot 4.3+ 2D project. A runnable build is needed for observed gameplay evidence; the audit can also work from code alone. No account, credentials, or external service. The related Godot skills named by 2d-essentials and the specialist skills mentioned by gamedev-craft-audit are optional. gamedev-craft-audit: https://github.com/ndragun92/gamedev-craft/blob/7a85bc13fb0fb1f7b204b708a34e40b99a67e4a5/skills/gamedev-craft-audit/SKILL.md (ndragun92/gamedev-craft @ 7a85bc13fb0fb1f7b204b708a34e40b99a67e4a5, SKILL.md blob 82f77b6ca8f7c894ecc93cb4680325bdf0ef2b70). 2d-essentials: https://github.com/jame581/GodotPrompter/blob/d7b26cdb5fae14d4ef7b713c5bf259395e75c3c6/skills/2d-essentials/SKILL.md (jame581/GodotPrompter @ d7b26cdb5fae14d4ef7b713c5bf259395e75c3c6). Both members are catalogued, standalone, installable, and MIT. All 1 + 6 catalogued files match the recorded blob hashes; relative Markdown links stay within each skill folder. Licenses: gamedev-craft-audit MIT LICENSE blob 6d72105d8997f793e92aa86d525fb0682f135f9d; 2d-essentials MIT LICENSE blob f5058316879cd83ed9ee5eec4cb1a180479ffa38. Include both license files. Exclude the gamedev-craft repository assets/ screenshots, which have separate terms, and its installer tools/install.py. Evidence: gamedev-craft-audit Deliver the audit (next action with a repeatable before-and-after check; follow-up audit under original conditions); 2d-essentials sections 1-10 and implementation checklist. The 2026-10-27 report left 2d-essentials unpaired because no catalogued skill then provided a matching handoff. Static-reviewed only. Codex support for each member stays as already catalogued and does not establish support for this combination.

## Conflicts and limits

gamedev-craft-audit owns priorities, severity, and the pass condition. 2d-essentials owns the Godot implementation. An audit alone does not authorize edits. Resolver: the user approves which finding to fix; if the implementation would change the pass condition, the user decides. Do not pair gamedev-craft-audit with threejs-cinematic-scenes as a general recipe.

Compatibility is proposed from static source review, not an end-to-end Codex runtime test. Stop and report missing dependencies rather than silently substituting tools.
