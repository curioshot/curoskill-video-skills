#!/usr/bin/env python3
"""Mirror the canonical skills in <project>/skills/ into every agent
platform's project skills folder, so the same skills work in OpenCode,
Claude Code, Codex, Gemini CLI / Antigravity, and other agents that read
the SKILL.md (.agents/skills) standard.

Canonical source of truth:  skills/reel-short/ , skills/documentary/
Mirrors created (existing mirror skill folders are replaced):
  .opencode/skills/   (OpenCode)
  .claude/skills/     (Claude Code)
  .agents/skills/     (Codex, Antigravity, Gemini CLI, Cursor & other
                        agentskills-standard tools)
  .codex/skills/      (Codex project-local)
  .gemini/skills/     (Gemini CLI)
  .antigravity/skills/(Antigravity project-local)

Usage:  python tools/sync_skills.py [--dry-run]
Edit only the canonical copies under skills/, then re-run this script.
The bundled source engines in source-skills/ are NOT mirrored (large);
see README.md for making them available to a copied/global skill.
"""
import shutil
import sys
from pathlib import Path

TARGETS = [".opencode/skills", ".claude/skills", ".agents/skills",
           ".codex/skills", ".gemini/skills", ".antigravity/skills"]


def mirror(project: Path, dry_run: bool):
    canonical = project / "skills"
    skills = sorted(p for p in canonical.iterdir() if p.is_dir())
    if not skills:
        print(f"No canonical skills found in {canonical}")
        return 1
    for skill in skills:
        for target in TARGETS:
            dest = project / target / skill.name
            print(f"{'would sync' if dry_run else 'sync'}  {skill.name}  ->  {dest.relative_to(project)}")
            if dry_run:
                continue
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(skill, dest,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    print("\nDone. Global (all-projects) install: copy skills/<id>/ into")
    print("  OpenCode:   ~/.config/opencode/skills/   Claude Code: ~/.claude/skills/")
    print("  Codex:      ~/.codex/skills/             Gemini/Antigravity: ~/.gemini/skills/")
    print("  Other agentskills tools: ~/.agents/skills/")
    return 0


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    sys.exit(mirror(project_root, "--dry-run" in sys.argv))
