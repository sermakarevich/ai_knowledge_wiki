[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config
**In one sentence:** The `config` component provides the example YAML template that defines which LLM endpoints AFlow can call.
## Key points
- The component consists of a single file `config/config2.example.yaml` holding the whole LLM endpoint template (config/config2.example.yaml:1-11).
- The file defines one top-level `models:` mapping that holds all configured model entries (config/config2.example.yaml:1).
- It declares two placeholder entries both keyed as `"<model_name>"` to be replaced by the user (config/config2.example.yaml:2, config/config2.example.yaml:7).
- Each model entry sets `api_type: "openai"`, with an inline comment noting `azure / ollama / groq etc.` as alternatives (config/config2.example.yaml:3, config/config2.example.yaml:8).
- Each model entry sets `base_url: "<your base url>"` as the endpoint placeholder (config/config2.example.yaml:4, config/config2.example.yaml:9).
- Each model entry sets `api_key: "<your api key>"` as the credential placeholder (config/config2.example.yaml:5, config/config2.example.yaml:10).
- Each model entry pins `temperature: 0` for deterministic output (config/config2.example.yaml:6, config/config2.example.yaml:11).
- The first entry documents concrete model-name examples via the comment `# model: "gpt-4-turbo"  # or gpt-3.5-turbo` (config/config2.example.yaml:2).
---
## config/config2.example.yaml
Verbatim template (config/config2.example.yaml:1-11):

```yaml
models:
  "<model_name>": # model: "gpt-4-turbo"  # or gpt-3.5-turbo
    api_type: "openai"  # or azure / ollama / groq etc.
    base_url: "<your base url>"
    api_key: "<your api key>"
    temperature: 0
  "<model_name>":
    api_type: "openai"
    base_url: "<your base url>"
    api_key: "<your api key>"
    temperature: 0
```

| Parameter | Value in template | Source |
|---|---|---|
| `models` | top-level mapping for model entries | config/config2.example.yaml:1 |
| `<model_name>` | `"<model_name>"` placeholder (×2) | config/config2.example.yaml:2, config/config2.example.yaml:7 |
| `api_type` | `"openai"` (comment: `azure / ollama / groq etc.`) | config/config2.example.yaml:3, config/config2.example.yaml:8 |
| `base_url` | `"<your base url>"` | config/config2.example.yaml:4, config/config2.example.yaml:9 |
| `api_key` | `"<your api key>"` | config/config2.example.yaml:5, config/config2.example.yaml:10 |
| `temperature` | `0` | config/config2.example.yaml:6, config/config2.example.yaml:11 |

No truncated files are noted in the chunk; the page is grounded only in the single complete file above.

**Covers:** `config/config2.example.yaml`
