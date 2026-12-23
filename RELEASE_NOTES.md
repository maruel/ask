# Pending ask release notes

- Building now requires Go 1.27.5 or later.
- Backport releases can include a signed and notarized macOS app ZIP and DMG when Apple signing is configured.
- `classy` supports Gemini and OpenAI decision models.
- `classy` defaults to the newest Gemini decision model and to the best CLEF model of Cloudflare, instead of the original
  `@cf/cloudflare/clef`. Set `-model` or `CLASSY_MODEL` to keep a specific one.
- `classy` auto-detects hosted backends only, by API key, in a new order: `gemini`, `typesafe`, `cloudflare` and
  `openai`. It uses the first one with an API key and fails if that one fails. To keep the previous backend when
  `GEMINI_API_KEY` is also set, set `CLASSY_PROVIDER`, e.g. to `typesafe`.
- `classy` no longer detects a local server. Set `CLASSY_PROVIDER` to `llamacpp` or `ollama`. `CLASSY_REMOTE` without a
  provider is an error.
- `classy` accepts `-api-key-name` and `CLASSY_API_KEY_NAME` to authenticate to a protected server, like `ask`.
- `ask` and `classy` use a development version of genai after v0.12.1.
