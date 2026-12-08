---
name: vet-dependency
description: Find and vet a proven open-source package before writing non-trivial code yourself or adding a new dependency. Use when about to implement parsing, crypto, auth, dates, HTTP, retries, validation, CLI parsing or similar solved problems, or when choosing between libraries.
---

# Vet a dependency

Follow these steps before you hand-write a solved problem or add any new package.

1. **Look in the project first.** Read the project's dependency manifests and lockfiles, and search the code for an existing dependency or utility that already does the job. If one exists, use it and stop.
2. **Check the standard library.** If it covers the need cleanly, use it and stop.
3. **List two or three candidates.** Prefer the ecosystem default and anything the project's other dependencies already use.
4. **Verify each candidate exists under that exact name.** Confirm on the registry that the name, publisher and source repository match. Never install a name you only remember.
5. **Check health, license and security.**

   ```sh
   curl -s https://api.deps.dev/v3/systems/<npm|pypi|go|cargo|maven|nuget|rubygems>/packages/<name>
   curl -s -X POST https://api.osv.dev/v1/query \
     -d '{"package":{"name":"<name>","ecosystem":"<OSV ecosystem name, e.g. PyPI, npm, Maven, Packagist, Pub, Hex>"},"version":"<version>"}'
   curl -s https://api.securityscorecards.dev/projects/github.com/<owner>/<repo>
   ```

   Reject a candidate if it is archived or deprecated, looks abandoned (no release or real commit in about 12 months, and issues go unanswered), has unpatched vulnerabilities, or has a license incompatible with the project. Ask the user before adding GPL, AGPL, LGPL, SSPL, BUSL or unlicensed code.
6. **Weigh its footprint.** Count the transitive dependencies it would add, and prefer the smallest candidate that fully fits.
7. **Install it with the project's package manager**, pinned the way the project pins, and commit the lockfile.
8. **Read the documentation for the installed version** before writing code against it.
9. **Report** the package's name and version, license, why you chose it, the alternatives you considered (including the standard library), and how you verified it.

If you have no network access, say that the checks could not be run, and choose the best-known option without inventing statistics.
