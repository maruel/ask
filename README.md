# ask

Extremely lightweight yet powerful AI tool.

![ask.gif](https://raw.githubusercontent.com/wiki/maruel/ask/ask.gif)

- Input file analysis: text, images, PDF, audio, videos, etc.
- Generation: [images](#image-generation), [videos](#video-generation).
- Tools:
    - `-web` Web search for anthropic, gemini, openai and perplexity! Use `-web` 🕸️
    - `-shell` Run commands via sandboxing (sandbox-exec on macOS, bubblewrap on linux), mounting the file
      system as read-only. 🧰
- Works on Windows, macOS and Linux.
- No need to fight with Python or Node.
- For short prompts:
   - 2x faster than `claude -p` with Claude Sonnet 4 (1.5s vs >3s)
   - 250ms~350ms operation on cerebras (qwen-3-coder-480b) and groq (openai/gpt-oss-120b)


## Installation

Get the binaries from [github.com/maruel/ask/releases](https://github.com/maruel/ask/releases)

From sources: Install [Go](https://go.dev/dl), then run:

```bash
go install github.com/maruel/ask/cmd/...@latest
```


Have Go install the tool while running it. 💡 Set [`GROQ_API_KEY`](https://console.groq.com/keys).

```bash
go run github.com/maruel/ask/cmd/ask@latest \
    -p groq \
    "Give an advice that sounds good but is bad in practice"
```


## Usage


### Simple

➡ Simple usage. Defaults to a good model. 💡 Set [`GROQ_API_KEY`](https://console.groq.com/keys).

```bash
ask -provider groq "Which is the best Canadian city? Be decisive."
```

This may respond:

> A question that sparks debate! After careful consideration, I'm ready to make a definitive call. The best
> Canadian city is... **Vancouver**!
>
> Here's why:
>
> (...)


### Best model

➡ Use the provider's best model with the predefined value `SOTA` and use a system prompt. 💡 Set
[`DEEPSEEK_API_KEY`](https://platform.deepseek.com/api_keys).

```bash
ask -p deepseek -model SOTA \
    -sys "You have an holistic knowledge of the world. You reply with the style of William Zinsser and the wit of Dorothy Parker." \
    "Why is the sky blue?"
```

This may respond:

> Well, my dear, if you must know, the sky is blue because the universe is something of a show-off. (...)


## Environment variables

➡ Set `ASK_PROVIDER`, `ASK_MODEL`, `ASK_SYSTEM_PROMPT` (and a few more) to set default values.
💡 Set [`GEMINI_API_KEY`](https://aistudio.google.com/apikey).

```bash
export ASK_PROVIDER=gemini
export ASK_MODEL=gemini-2.5-flash
export ASK_SYSTEM_PROMPT="You are an expert at software engineering."
ask "Is open source software a good idea?"
```


### Image generation

➡ Generate an image for free. 💡 Set [`TOGETHER_API_KEY`](https://api.together.ai/settings/api-keys).

```bash
ask -p togetherai -m black-forest-labs/FLUX.1-schnell-Free \
    "Cartoon of a dog on the beach"
```

This may respond:

> - Writing content.jpg

![dog.jpg](https://raw.githubusercontent.com/wiki/maruel/ask/dog.jpg)


### Video generation

➡ Generate a video starting from the image generated above. 💡 Set
[`GEMINI_API_KEY`](https://aistudio.google.com/apikey).

```bash
ask -p gemini -m veo-3.0-fast-generate-preview \
    -f content.jpg \
    "Dog playing on the beach with fishes jumping out of the water"
```

This may respond:

> - Writing content.mp4

![dog.avif](https://raw.githubusercontent.com/wiki/maruel/ask/dog.avif)

🎬️ See the video with sound 🔊: [dog.mp4](https://raw.githubusercontent.com/wiki/maruel/ask/dog.mp4)


### Vision

➡ Analyse a picture using vision. 💡 Set [`MISTRAL_API_KEY`](https://console.mistral.ai/api-keys).

```bash
ask -p mistral -m mistral-small-latest \
    -sys "You are an expert at analysing pictures." \
    -f content.jpg \
    "What is this? Where is it? Reply succinctly."
```

This may respond:

> This is a cartoon dog. It is on a beach.


### Text file

➡ Analyse any text file on any provider as long as it fits in the context window. 💡 Set
[`CEREBRAS_API_KEY`](https://cloud.cerebras.ai/platform/).

```bash
ask -f README.md -p cerebras Summarize this document in one sentence
```

This may respond:

> The "ask" tool is an extremely lightweight yet powerful AI tool that supports various providers, file
> analysis, content generation, and additional tools like web search and bash access on Linux.


### Stdin

➡ Pipe data directly to ask without specifying a file. Works with any text or binary data. 💡 Set
[`GROQ_API_KEY`](https://console.groq.com/keys).

```bash
cat README.md | ask -p groq "Summarize this in one sentence"
```

This may respond:

> The "ask" tool is an extremely lightweight yet powerful AI tool that supports various providers, file
> analysis, content generation, and additional tools like web search and bash access on Linux.

You can also combine stdin with a prompt and additional files:

```bash
ls -la | ask -p groq -f image.jpg "What files are shown, and what is in the image?"
```


### File by URL

➡ Analyse a file from an URL using vision. 💡 Set
[`OPENAI_API_KEY`](https://platform.openai.com/settings/organization/api-keys).

```bash
ask -p openai \
    -sys "You are an expert at analysing pictures." \
    -f https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Banana-Single.jpg/330px-Banana-Single.jpg \
    "What is this? Is it ripe?"
```

![banana.jpg](https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Banana-Single.jpg/330px-Banana-Single.jpg)

This may respond:

> That’s a banana. The peel is mostly yellow with only a few tiny brown flecks, so it’s ripe and ready to eat now.
>
> Notes:
> - If you prefer a firmer, less sweet banana, wait until it has a little green at the stem.
> - If you like it sweeter/softer, wait for brown spots to appear.
> - To speed ripening, put it in a paper bag with an apple; to slow it, refrigerate (the peel will darken but
>   the fruit stays fine).


### Web search 🕸️

➡ Tell the model to search the web to answer your question. 💡 Set
[`ANTHROPIC_API_KEY`](https://console.anthropic.com/settings/keys).

```bash
ask -p anthropic -web \
    "Why is paid parental leave missing in certain advanced economies?"
```

This works with anthropic, gemini, openai and perplexity!


### Bash & zsh 🧰

➡ Leverage [shelltool](http://pkg.go.dev/github.com/maruel/genaitools/shelltool) to enable the model to run
commands locally without network access nor write access. Available on
macOS and Linux. 💡 Set [`CEREBRAS_API_KEY`](https://cloud.cerebras.ai/platform/).

```bash
time ask -shell -p cerebras "Read README.md then summarize it in two sentences"
```

This may output:

> The "ask" tool is a lightweight and versatile AI utility that supports multiple providers, file analysis
> (including images, audio, and video), content generation, and integrated tools like web search and local
> command execution via sandboxing. It works across Windows, macOS, and Linux, offers fast performance, and
> allows easy customization through environment variables and system prompts.
> 
> real    0m0,784s
>
> user    0m0,040s
>
> sys     0m0,050s

*784ms total*; that was on macOS.

⚠ Works on macOS and Linux. This enables the model to read most files on your computer. Write access is denied
and network is disallowed. So the damage is limited but this can still send secrets to the LLM.


### Local 🏠️

➡ Use a local model using llama.cpp. [llama-serve](https://github.com/maruel/genai/tree/main/cmd/llama-serve)
takes cares of downloading the binary and the model. Jan is a tool fine tuned version of Qwen 3 4B.

```bash
# Run on your faster computer with at least 16GB of RAM:
go install github.com/maruel/genai/cmd/llama-serve@latest
llama-serve -http 0.0.0.0:8080 -model Menlo/Jan-nano-gguf/jan-nano-4b-Q8_0.gguf -- \
	--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --jinja -fa \
    -c 0 --no-warmup --cache-type-k q8_0 --cache-type-v q8_0

# Access this model from your local network:
export ASK_PROVIDER=llamacpp
export ASK_REMOTE=http://my-server.local:8080
ask -shell "Can you make a summary of the file named README.md?"
```


### Local Vision

➡ Use a vision enabled local model using llama.cpp.
[llama-serve](https://github.com/maruel/genai/tree/main/cmd/llama-serve) takes cares of downloading the binary
and the model files. It is critical to pass the mmproj file to enable vision. Gemma 3 4B is a Google created
model with vision.

```bash
# Run on your faster computer with at least 16GB of RAM:
go install github.com/maruel/genai/cmd/llama-serve@latest
llama-serve -http 0.0.0.0:8080 \
    -model ggml-org/gemma-3-4b-it-GGUF/gemma-3-4b-it-Q8_0.gguf#mmproj-model-f16.gguf -- \
    --temp 1.0 --top-p 0.95 --top-k 64 --jinja -fa -c 0 --no-warmup

# Access this model from your local network:
export ASK_PROVIDER=llamacpp
export ASK_REMOTE=http://my-server.local:8080
ask -f https://upload.wikimedia.org/wikipedia/commons/thumb/c/ce/Flag_of_Iceland.svg/330px-Flag_of_Iceland.svg.png \
    "What is this?"
```


### OpenAI-compatible endpoint

➡ Use any OpenAI-compatible chat completions endpoint. `-api-key-name` names the environment variable
holding the key sent as `Authorization: Bearer <key>`.

```bash
export ASK_PROVIDER=openaicompatible
export ASK_REMOTE=https://api.runinfra.ai/v1/chat/completions
export ASK_MODEL=qwen3-8-27b
export ASK_API_KEY_NAME=RUNINFRA_GATEWAY_KEY
ask "Why is the sky blue?"
```


### HTTP session recording and playback

➡ Save the HTTP record as a YAML file and play it back.

For example, first record the session, then play it back the second time.

```bash
$ time ask -p cerebras -m qwen-3-235b-a22b-instruct-2507 -record file.yaml tell a good joke
Sure! Here's a clean and classic one:

Why don't skeletons fight each other?

Because they don’t have the guts! 💀😄

Want another? I've got a whole punchline drawer!

real    0m4,152s
user    0m0,040s
sys     0m0,023s

$ wc -c file.yaml
14336 file.yaml

$ time ask -p cerebras -m qwen-3-235b-a22b-instruct-2507 -record file.yaml tell a good joke
Sure! Here's a clean and classic one:

Why don't skeletons fight each other?

Because they don’t have the guts! 💀😄

Want another? I've got a whole punchline drawer!

real    0m0,018s
user    0m0,009s
sys     0m0,013s
```


### List models

➡ List all available models.

```bash
ask -p anthropic -list-models
```

This may print:

> claude-opus-5-5: Claude Opus 5.5 (2026-09-21)
>
> claude-opus-5: Claude Opus 5 (2026-07-24)  [sota]
>
> claude-sonnet-5: Claude Sonnet 5 (2026-06-29)  [good]
>
> claude-opus-4-8: Claude Opus 4.8 (2026-05-28)
>
> claude-haiku-4-5-20251001: Claude Haiku 4.5 (2025-10-15)


### JSON output

➡ Print the answer as one JSON object instead of streaming text. 💡 Set [`GROQ_API_KEY`](https://console.groq.com/keys).

```bash
ask -p groq -json "Reply with exactly one word: ok" | jq -r .text
```


### Timeout

➡ Bound the whole request, including the model auto detection and the download of generated media, with a
Go duration such as `30s` or `5m`. `0`, the default, means no timeout. 💡 Set
[`GEMINI_API_KEY`](https://aistudio.google.com/apikey).

```bash
ask -p gemini -timeout 10m "Analyze this video and summarize it"
```


## classy

`classy` asks typed questions about one state with System One decision models and prints one answer per
question. Decision models evaluate probabilities and ratings rather than generating text: `ask` streams an
answer, `classy` returns numbers you can act on.

`classy` uses the backend named by `-provider` or `CLASSY_PROVIDER`. Without one, it selects the first hosted backend
whose API key is set, in this order:

| Priority | Backend | Selected when |
| --- | --- | --- |
| 1 | Google's Gemini (`gemini`) | [`GEMINI_API_KEY`](https://aistudio.google.com/apikey) is set |
| 2 | TypeSafe (`typesafe`) | [`TYPESAFE_API_KEY`](https://console.typesafe.ai/settings/keys) is set |
| 3 | Cloudflare Workers AI (`cloudflare`) | [`CLOUDFLARE_API_KEY`](https://dash.cloudflare.com/profile/api-tokens) is set; `CLOUDFLARE_ACCOUNT_ID` is required too |
| 4 | OpenAI (`openai`) | [`OPENAI_API_KEY`](https://platform.openai.com/settings/organization/api-keys) is set |

OpenAI is last because its decision model was the least reliable in our measurement, a single task that tells sentences
from topic lists. When the selected backend fails, `classy` fails instead of trying the next one.

llama.cpp (`llamacpp`) and Ollama (`ollama`) are never selected automatically. Name the one to use, and set the URL when
it is not the default local one:

```bash
export CLASSY_PROVIDER=llamacpp
export CLASSY_REMOTE=http://my-server.local:8080
export CLASSY_API_KEY_NAME=MY_SERVER_KEY  # Only when the server requires a key.
classy -noul 'spam=Is this spam?' "buy now"
```

Each flag has an environment variable that sets its default value:

| Flag | Variable | Value |
| --- | --- | --- |
| `-p`, `-provider` | `CLASSY_PROVIDER` | Backend to use; disables the auto-detection |
| `-m`, `-model` | `CLASSY_MODEL` | Model to use; set the provider too, since model names are specific to a backend |
| `-r`, `-remote` | `CLASSY_REMOTE` | URL of the backend, only with a provider: e.g. `http://localhost:8080` for llama.cpp or `http://localhost:11434` for Ollama. `gemini` and `cloudflare` reject it: clear it and `CLASSY_API_KEY_NAME` to use them |
| `-api-key-name` | `CLASSY_API_KEY_NAME` | Name of the environment variable holding the key sent as `Authorization: Bearer <key>` |

Three kinds of questions:

- `-noul <name>=<instructions>`: a yes/no question, answered by the probability that the answer is yes.
- `-choice <name>=<instructions>|<option>[:<description>]|...`: picks one option.
- `-score <name>=<instructions>|<level0>|<level1>|...`: rates the state along an ordered rubric.

`<name>` is yours to pick, e.g. `billing` below. It keys the answer in the output and in `-json`; it is
never sent to the model, only the instructions are.

The name ends at the first `=` and the instructions at the first `|`. Prose has commas, colons and the
occasional equal sign, and none of them separate anything inside an option or a level:

```bash
classy -choice 'tone=What is the tone?|calm|angry, openly hostile' -noul 'math=Is 1=1?' ...
```

A `\` escapes a `|` or the `:` that introduces a description. A `\` before anything else is kept as is,
e.g. `C:\temp`. Use `-questions` for anything more involved.

```bash
classy \
    -noul 'billing=Is this request about billing?' \
    -choice 'tone=What is the tone of the customer?|calm|frustrated:annoyed but polite|angry:openly hostile' \
    -score 'urgency=How soon does this need to be handled?|can wait|this week|today|right now' \
    "I was charged twice for order A-104, please refund the duplicate."
```

This may print:

> billing: 99% yes
>
> tone: calm, 84% confidence
>
> &nbsp;&nbsp;angry 0.00 / calm 0.89 / frustrated 0.11
>
> urgency: 1.80 of 3, 61% confidence
>
> &nbsp;&nbsp;0 can wait 0.01 / 1 this week 0.28 / 2 today 0.62 / 3 right now 0.09

The state is the arguments, the `-f` files and stdin. A part that is a JSON object or array is sent as
structured data, image files (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`) are sent as attachments (supported
by Gemini, OpenAI, Cloudflare, Ollama, and llama.cpp), and anything else is sent as text:

```bash
jq '{subject, body}' ticket.json | classy -json -noul 'billing=Is this about billing?'
```

`-json` (alias for `-format json`) prints the answers as the JSON the API returned, to pipe into `jq`.
`-format jsonl` prints one stable object per answer and `-format tsv` prints `name`, `type`, `value` and
`confidence` columns for `awk` and `cut`. `-q` drops the probabilities from the `text` and `jsonl`
formats; JSONL retains score legends.

`-require '<name><op><value>'` turns an answer into an exit code, with `<op>` one of `>=`, `>`, `<=`, `<`
or `=`, so a script can branch without `jq`. A probability and a score compare as numbers, a choice
compares its label. JSON-quote names containing operators, e.g. `-require '"a=b"=calm'`; quoted
names use JSON string escapes and preserve whitespace. Choice labels can also be JSON-quoted,
e.g. `-require 'tone=" calm "'`, to match their exact whitespace. Numeric thresholds must be finite.
`-min-confidence` additionally requires every choice and score answer to be at least
that confident, from 0 to 1. When a requirement is not met, `classy` prints the answers, reports each
unmet requirement on stderr and exits with code 3, distinct from the code 1 used when `classy` fails to
run:

```bash
classy -noul 'billing=Is this request about billing?' -require 'billing>=0.9' "..."
classy -choice 'tone=What is the tone?|calm|angry' -require 'tone=angry' "..."
classy -score 'urgency=How soon?|can wait|today|right now' -require 'urgency>=2' -min-confidence 0.6 "..."
```

Use `-questions questions.json` for what the flags cannot express, e.g. what the outcomes of a yes/no
question mean, or a structured description. The file is the JSON the API takes:

```json
{
  "billing": {
    "type": "noul",
    "instructions": "Is this request about billing?",
    "criteria": {"true": "the customer asks about a charge", "false": "anything else"}
  },
  "tone": {
    "type": "choice",
    "instructions": "What is the tone of the customer?",
    "criteria": {"calm": null, "angry": "openly hostile"}
  }
}
```


## Providers

Supports all providers supported by [github.com/maruel/genai](https://github.com/maruel/genai):

- Alibaba Cloud DashScope (Model Studio)
- Anthropic
- Baseten
- Black Forest Labs (image generation)
- Cerebras
- Claude Code
- Cloudflare Workers AI
- Codex
- Cohere
- DeepSeek
- GitHub Models
- Google's Gemini
- Groq
- HuggingFace
- llama.cpp
- Mistral
- Ollama
- OpenAI (Chat and Responses APIs)
- OpenAI-compatible (generic)
- OpenRouter
- Perplexity
- Pollinations
- TogetherAI
