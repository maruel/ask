# Pending ask release notes

## Features

- `ask -p llamacpp` reads `LLAMA_API_KEY` and `ask -p ollama` reads `OLLAMA_API_KEY` for bearer authentication. This works with protected remote servers, including `-list-models`, without specifying `-api-key-name`.
- `ask -sys` now supplies your system prompt to pi, OpenCode, Antigravity, and dsh.
- When macOS signing is configured, `checksums.txt` also covers `ask.zip` and `ask.dmg`. Both downloads contain the stapled, notarized app.

## Fixes

- `ask -p pollinations -list-models` accepts the newer fields in the Pollinations catalog.
- `ask -p antigravity` keeps Google sign-in across token refreshes in containers that mount `~/.gemini`.

## Upgrading

- If you parse `ask -json`, `usage.input_tokens` counts the whole prompt, including cache reads and writes where reported. Values can increase for providers such as Anthropic, Claude Code, and pi. Treat `input_cached_tokens` as part of that total.
- When `ask -shell -json` runs the tool-call loop, `total_tokens` and `reasoning_tokens` now sum the counts reported across its model calls. Reasoning tokens are part of `output_tokens`.
