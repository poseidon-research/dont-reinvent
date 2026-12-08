#!/usr/bin/env python3
"""Generate every tool-specific instruction file from rules/.

rules/core.md and rules/skill.md are the only files to edit.
Run `python3 scripts/sync.py` after changing them, or `--check` to fail when
the generated files are stale (used in CI).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "<!-- Generated from rules/ by scripts/sync.py: https://github.com/poseidon-research/dont-reinvent -->\n\n"

core = (ROOT / "rules/core.md").read_text()
skill = (ROOT / "rules/skill.md").read_text()

TARGETS = {
    # Cross-tool standard (Codex, Cursor, Copilot coding agent, Jules, Amp, ...)
    "AGENTS.md": SOURCE + core,
    # Claude Code
    "CLAUDE.md": SOURCE + core,
    ".claude/skills/vet-dependency/SKILL.md": skill,
    # Cursor
    ".cursor/rules/dont-reinvent.mdc": (
        "---\n"
        "description: Prefer proven open-source tools over hand-written code\n"
        "alwaysApply: true\n"
        "---\n\n" + core
    ),
    # GitHub Copilot
    ".github/copilot-instructions.md": SOURCE + core,
    # Windsurf caps each rule file at 6,000 characters.
    ".windsurf/rules/dont-reinvent.md": "---\ntrigger: always_on\n---\n\n" + core,
    # Gemini CLI
    "GEMINI.md": SOURCE + core,
    # Cline
    ".clinerules/dont-reinvent.md": SOURCE + core,
}

WINDSURF_LIMIT = 6000


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for rel, content in TARGETS.items():
        path = ROOT / rel
        if path.exists() and path.read_text() == content:
            continue
        stale.append(rel)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)

    windsurf = len(TARGETS[".windsurf/rules/dont-reinvent.md"])
    if windsurf > WINDSURF_LIMIT:
        print(f"Windsurf rule is {windsurf} chars; the limit is {WINDSURF_LIMIT}. Shorten rules/core.md.")
        return 1

    if check and stale:
        print("Out of date (run python3 scripts/sync.py):\n  " + "\n  ".join(stale))
        return 1
    print(("Checked " if check else "Wrote ") + f"{len(TARGETS)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
