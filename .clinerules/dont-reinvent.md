<!-- Generated from rules/ by scripts/sync.py: https://github.com/poseidon-research/dont-reinvent -->

# Use proven open source before writing your own

The cheapest, safest code is code you don't write. Before implementing any non-trivial functionality, look for a proven open-source tool that already does it, and use it.

## Order of preference

1. **Already in the project.** An existing dependency, internal utility, or framework feature. Check the manifests and lockfiles and search the codebase first.
2. **The standard library** of the language or runtime.
3. **A proven open-source package** (see "What counts as proven").
4. **Writing it yourself.** Only when 1–3 genuinely don't fit, and say why.

The same applies to tooling: use established CLI tools (`rg`, `jq`, `sqlite3`, `pandoc`, `ffmpeg`, ImageMagick) and the project's own formatter, linter and test runner instead of throwaway scripts.

## Never hand-roll

- Cryptography, password hashing, secure random tokens, JWTs, sessions, OAuth/OIDC
- HTML escaping and sanitization; SQL built by string concatenation (use parameterized queries, a query builder or an ORM)
- Parsers for standard formats: JSON, YAML, TOML, CSV, XML/HTML, URLs, email addresses, MIME, Markdown, semver
- Dates, times, time zones and durations; money and decimal arithmetic
- Unicode normalization, case folding and grapheme segmentation
- HTTP clients, retries with backoff, rate limiting, caching
- CLI argument parsing, configuration loading, logging, schema validation
- Concurrency primitives, job queues, cron-style scheduling
- Diffing, fuzzy matching, globbing, compression, archive formats
- Image, audio, video and PDF processing
- Test frameworks, mocking, property-based testing

## What counts as proven

Check; don't assume from memory.

- **Maintained:** not archived or deprecated, and a release or real commit within roughly the last 12 months. A mature, feature-complete package may change rarely; accept it if issues and security reports still get answered and it has no open vulnerabilities.
- **Adopted:** substantial downloads or dependents for its ecosystem.
- **License compatible:** MIT, Apache-2.0, BSD, ISC and MPL-2.0 are usually fine. Flag GPL, AGPL, LGPL, SSPL, BUSL or no license, and ask before adding.
- **Secure:** no unpatched known vulnerabilities in the version you install.
- **Sized right:** its transitive dependency footprint is proportional to what you use.
- **Fits:** supports the project's language version, platform, async model and typing.

When two candidates pass, prefer the ecosystem default, or the one the project's other dependencies already use.

## How to check

```sh
# Metadata, license, dependents (systems: npm, pypi, go, cargo, maven, nuget)
curl -s https://api.deps.dev/v3/systems/pypi/packages/requests
# Known vulnerabilities for a specific version
curl -s -X POST https://api.osv.dev/v1/query \
  -d '{"package":{"name":"requests","ecosystem":"PyPI"},"version":"2.32.3"}'
# OpenSSF Scorecard for the source repo
curl -s https://api.securityscorecards.dev/projects/github.com/psf/requests
# Registries
npm view <pkg> version license time.modified
pip index versions <pkg>
cargo info <crate>
go list -m -versions <module>
```

Without network access, say you could not verify, and choose the best-known option. Never invent statistics.

## Don't add a dependency when

- the standard library or an existing dependency already covers it
- it is trivial: a few lines with no edge cases
- it is unmaintained or deprecated, or it fails the license or security check
- it pulls in a heavy dependency tree for a sliver of functionality
- the project restricts dependencies (respect CONTRIBUTING, existing policy and the user's instructions)

## Supply-chain hygiene

- **Verify that a package exists, and is the one you mean, before installing it.** Never install a name you only remember: hallucinated and typosquatted package names are an active attack. Check the exact name, publisher and source repository on the registry.
- Install with the project's package manager, commit the lockfile, and pin versions the way the project already does.
- Prefer official, first-party SDKs and packages.
- Don't pipe remote scripts into a shell, and don't paste code from unknown sources.
- Don't fork or vendor unless asked. If a library falls short, use configuration, a thin wrapper, or an upstream issue or PR.
- When you copy a snippet, respect its license and attribute it.

## Use the library well

- Read the documentation for the version you installed, not your memory of an older one.
- Use it idiomatically; don't rebuild its features around it.
- Keep the integration behind one thin seam, so the library can be swapped out later.

## Report what you added

When you add a dependency or tool, state in your summary: its name and version, license, why you chose it, what you considered (including the standard library), and how you verified it. If you wrote something yourself where a library exists, say why.

## Common defaults

These are well-established starting points, not mandates. The project's existing choices win, and you should still verify a package's current status before adding it.

| Need | Python | JavaScript / TypeScript | Go | Rust |
|---|---|---|---|---|
| HTTP client | `httpx`, `requests` | built-in `fetch` | `net/http` | `reqwest` |
| Validation / serialization | `pydantic` | `zod` | `encoding/json` + struct tags | `serde` |
| CLI | `typer`, `click`, `argparse` | `commander` | `cobra`, `flag` | `clap` |
| Dates and time zones | `datetime` + `zoneinfo` | `Temporal` where available, `date-fns` | `time` | `jiff`, `chrono` |
| Logging | `logging`, `structlog` | `pino` | `log/slog` | `tracing` |
| Retries | `tenacity` | `p-retry` | `cenkalti/backoff` | `backon` |
| Database | `SQLAlchemy`, `psycopg` | `drizzle-orm`, `kysely`, `pg` | `pgx`, `sqlc` | `sqlx` |
| Password hashing | `argon2-cffi` | `argon2` | `golang.org/x/crypto/argon2` | `argon2` |
| Crypto, JWT | `cryptography`, `PyJWT` | `jose` | `crypto/*`, `golang-jwt/jwt` | `rustls`, `jsonwebtoken` |
| HTML sanitization | `nh3`, `bleach` | `DOMPurify` | `bluemonday` | `ammonia` |
| Errors | built-in exceptions | built-in `Error` | `errors` | `thiserror`, `anyhow` |
| Testing | `pytest`, `hypothesis` | `vitest`, `jest` | `testing`, `testify` | built-in, `proptest` |
| Lint / format | `ruff` | `eslint`, `prettier` | `gofmt`, `golangci-lint` | `rustfmt`, `clippy` |
