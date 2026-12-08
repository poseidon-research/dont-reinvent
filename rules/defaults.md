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
