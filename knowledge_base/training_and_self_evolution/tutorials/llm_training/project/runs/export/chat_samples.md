# Chapter 07 — chat samples (Ollama HTTP API, `tiny-qwen35-110m-*`, real output on `rtx`)

All samples via `POST /api/chat`, `stream: false`, default options (`temperature 0.7` from the
Modelfile unless noted). Model is 110M parameters trained on a tiny token budget (chapters 04-06)
— repetition and looping are expected, not a bug in the export pipeline.

## `What is the capital of France?`

**base** (no chat template, no SFT/DPO — raw text completion):
```
six, nine, nine, nine, eight, seven, seven, nine, nine, eleven, nine, nine,
eleven, nine, nine, seven, ten, nine, ten, eight, twelve, seven, seven, seven,
...
```
The base model has no chat template and was never taught to follow instructions — it just
continues the token stream with whatever high-probability text it learned, in this case numbers.

**sft**:
```
Paris, France. The capital is Paris, France. The capital is Paris, France. The
capital is Paris, France. The capital is Paris, France. The capital is Paris,
France. ...
```

**dpo**:
```
The Capital of the country is Paris. The capital is Paris. The capital is Paris.

The Capital of the country is Paris. The capital is Paris. The Capital is Paris.
...
```

Both SFT and DPO answer correctly (Paris) then loop — expected for a 110M model with this little
training; see chapter 05/06 for loss curves and why capacity, not the export step, is the limit.

## `check_template`: `Reply with exactly the word PONG.` (temperature 0, seed 0)

Rendered prompt (identical string sent both ways):
```
<|im_start|>system
You are a helpful assistant.<|im_end|>
<|im_start|>user
Reply with exactly the word PONG.<|im_end|>
<|im_start|>assistant
```

- `chat()` (`/api/chat`, Modelfile `TEMPLATE`) and `generate_raw()` (`/api/generate`, `raw: true`,
  HF `chat_template` rendering) both produced fluent, non-repeating-token-leaking completions —
  neither leaked `<|im_start|>`/`<|im_end|>`/`<|endoftext|>` and neither ran to `num_ctx`.
- `templates_agree` was **False** for both `dpo` and `sft`: the two routes' greedy decodes
  diverged after the first few tokens even though the prompt string is byte-identical and
  `seed`/`temperature` are pinned. See `07_export_to_ollama.md` §"a real template-agreement
  result" for the honest discussion — full JSON in `metrics.json["check_template"]`.

## Intentionally broken template (Troubleshooting demo)

`TEMPLATE """{{ range .Messages }}{{ .Content }}\n{{ end }}"""` (drops all `<|im_start|>`/role
markers) with `stop: []` (no stop tokens at all), same DPO GGUF weights, same prompt:

```
The capital of France is Paris, Paris. The city is the birthplace of French culture, philosophy,
and culture. It is known for its vibrant cultural scene, cultural diversity, and beautiful
architecture. The city has a rich cultural heritage and is known for its lively restaurants,
restaurants, and shops.
The Capital of France is Paris, France. It is the capital of French France and is the hub of
commerce and commerce. The city is known for its famous restaurants, including the famous
Jérémonte, the Château de Paris, and the famous Pouvoir du Seigneur.
The Capital of the United States is Boston,
...
```

It gets the first answer right, then — with no role markers to anchor turn structure and no stop
token to end the turn — keeps rambling and drifts onto an unrelated, wrong claim ("capital of the
United States is Boston") until the context window cuts it off. This is what a template bug looks
like in practice: no crash, no error, just silently worse answers. Demo model deleted after the
test (`ollama rm tiny-qwen35-110m-broken-template`) — not part of the three kept models.
