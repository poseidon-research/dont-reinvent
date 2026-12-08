# dont-reinvent

Drop-in instruction files that push AI coding agents to use proven open-source tools instead of writing their own.

Left alone, coding agents often hand-write their own date parsers, retry loops, HTML sanitizers and password hashing, or install a package name they half-remember. These rules tell the agent to:

- **look before writing:** first the project's existing dependencies, then the standard library, then a proven open-source package, and only then custom code;
- **never hand-roll solved, risky problems** such as crypto, auth, parsing, dates, Unicode, sanitization or retries;
- **verify a package before installing it:** that it exists under that exact name, is maintained, has a compatible license and has no known vulnerabilities, using [deps.dev](https://deps.dev), [OSV](https://osv.dev) and [OpenSSF Scorecard](https://scorecard.dev);
- **follow supply-chain basics:** use the project's package manager, commit lockfiles, and never pipe scripts into a shell;
- **report every new dependency** with its version, license, the alternatives considered and how it was checked.

The full rules are in [`rules/core.md`](rules/core.md), with a table of common defaults per language in [`rules/defaults.md`](rules/defaults.md).

## Install

Copy the file for your tool into the root of your project. If the file already exists, append these rules with `>>` instead of overwriting it.

| Tool | File | Command |
|---|---|---|
| Any tool that reads `AGENTS.md` (Codex, Cursor, Copilot coding agent, Jules, Amp, …) | `AGENTS.md` | `curl -fsSL $BASE/AGENTS.md >> AGENTS.md` |
| Claude Code | `CLAUDE.md` | `curl -fsSL $BASE/CLAUDE.md >> CLAUDE.md` |
| Claude Code skill | `.claude/skills/vet-dependency/SKILL.md` | `mkdir -p .claude/skills/vet-dependency && curl -fsSL $BASE/.claude/skills/vet-dependency/SKILL.md -o .claude/skills/vet-dependency/SKILL.md` |
| Cursor | `.cursor/rules/dont-reinvent.mdc` | `mkdir -p .cursor/rules && curl -fsSL $BASE/.cursor/rules/dont-reinvent.mdc -o .cursor/rules/dont-reinvent.mdc` |
| GitHub Copilot | `.github/copilot-instructions.md` | `mkdir -p .github && curl -fsSL $BASE/.github/copilot-instructions.md >> .github/copilot-instructions.md` |
| Windsurf | `.windsurf/rules/dont-reinvent.md` | `mkdir -p .windsurf/rules && curl -fsSL $BASE/.windsurf/rules/dont-reinvent.md -o .windsurf/rules/dont-reinvent.md` |
| Gemini CLI | `GEMINI.md` | `curl -fsSL $BASE/GEMINI.md >> GEMINI.md` |
| Cline | `.clinerules/dont-reinvent.md` | `mkdir -p .clinerules && curl -fsSL $BASE/.clinerules/dont-reinvent.md -o .clinerules/dont-reinvent.md` |

Set `BASE` first:

```sh
BASE=https://raw.githubusercontent.com/poseidon-research/dont-reinvent/main
```

Windsurf limits each rule file to 6,000 characters, so its file has the core rules without the defaults table.

The Claude Code skill (`vet-dependency`) is a step-by-step vetting procedure that Claude loads when it is about to add a dependency or hand-write a solved problem. Use it alongside `CLAUDE.md` or on its own.

## Customize

Edit the generated file in your project however you like. Common changes:

- add your organization's approved or banned packages;
- tighten the license policy (for example, no copyleft at all);
- require approval before adding any new dependency.

## Contributing

Edit only the files in `rules/`, then regenerate every tool file:

```sh
python3 scripts/sync.py
```

CI runs `python3 scripts/sync.py --check` and fails if the generated files are out of date. Before you add a package to `rules/defaults.md`, check its status on deps.dev, as the rules themselves require.

## License

[MIT](LICENSE)
