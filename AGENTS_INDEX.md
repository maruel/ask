# File index

Generated from first-line comments by `scripts/update_agents_file_index.py`. Do not edit below the heading.

- `.custom-gcl.yml`: Build the golangci-lint binary with the shared project linters.
- `.github/workflows/ci.yml`: Run cross-platform checks with shared setup, coverage and generation gates.
- `.github/workflows/release-start.yml`: Build CLI archives from the release commit, then sign when configured and publish.
- `.golangci.yml`: Static analysis and formatting rules for the Go code.
- `AGENTS.md`: ask
- `Makefile`: Verify and test the ask command-line tools and file index.
- `README.md`: ask
- `RELEASE_NOTES.md`: Pending ask release notes
- `cmd/ask/ask.go`: CLI flag parsing, provider selection, and streaming output.
- `cmd/ask/ask_test.go`: Tests for the model listing.
- `cmd/ask/main.go`: Tool ask.
- `cmd/ask/version.go`: Reads the binary version from embedded Go build info.
- `cmd/batch/main.go`: batch CLI: enqueue and get batch jobs, async-capable providers, result polling
- `cmd/batch/main_test.go`: Tests for batch provider ownership and cleanup errors.
- `cmd/classy/classy.go`: CLI flag parsing, state loading and answer printing.
- `cmd/classy/classy_test.go`: Tests for the state loading and the answer printing.
- `cmd/classy/main.go`: Tool classy.
- `cmd/classy/questions.go`: Question declaration, from command line flags or from a JSON file.
- `cmd/classy/questions_test.go`: Tests for the question declaration.
- `cmd/classy/replay_test.go`: Smoke test replaying a recorded HTTP session.
- `cmd/mkdoodlegif/main.go`: mkdoodlegif CLI: Gemini image generation, prompt to animated doodle GIF, frame trimming
- `internal/logs.go`: CLI setup: tint slog handler, log level, SIGINT/SIGTERM cancellable context
- `pyproject.toml`: Locked Python development tools and repository script checks.
- `scripts/check-staged.sh`: Checks that the staged snapshot has a current file index.
- `scripts/install-git-hooks.sh`: Configures this checkout to run the repository's versioned Git hooks.
- `scripts/lint_binaries.py`: Lint git-tracked files for unexpected binary data and executable files.
- `scripts/package_release.py`: Build ask's five CLI archives from a local tag in an isolated checkout.
- `scripts/sign-release.sh`: Sign, notarize and verify ask's app ZIP and DMG on macOS.
- `scripts/update_agents_file_index.py`: AGENTS_INDEX.md generation, first-line topic validation
