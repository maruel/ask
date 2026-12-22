# ask

Install Go, Python 3.12 or later and uv. Run scripts with `python3` and ruff with `uv run --locked`.
Use `make help` to discover targets and `make git-hooks` to install hooks.
Run `make fix`, `make verify`, and `make test` before committing.
`make test` runs coverage and benchmark smoke checks.

## Release notes

When a change affects users or API consumers, update the affected in-repo docs and record
the outcome and any upgrade steps in [RELEASE_NOTES.md](RELEASE_NOTES.md) in the same change.

## File index

[AGENTS_INDEX.md](AGENTS_INDEX.md) maps source files to their topics; nested
`AGENTS_INDEX.md` files cover large subdirectories. Read it to choose which files to open
before you list directories or search the repository.
