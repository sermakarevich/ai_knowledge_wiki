[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Type-Stage Heuristic Triggers (Table 1)
**In one sentence:** A rule-based type heuristic classifies paragraphs as operative only when they match explicit numbered-clause patterns or operative cue phrases and otherwise defaults to preambular, reducing early variance before tag retrieval and debate.
## Key points
- The final configuration keeps a rule-based type step because the heuristic "was more stable than a pure LLM-based alternative".
- Paragraphs are classified as operative when they match explicit numbered clause patterns or operative cue phrases, and otherwise default to preambular.
- French preambular cues such as "Considérant ...", "Reconnaissant ...", "Rappelant ..." predict preambular type.
- French operative cues such as "Demande ...", "Souligne ...", "Attire ...", "Proclame ..." predict operative type.
- English compound cues such as "Calls upon ...", "Takes note ..." predict operative type.
- Numbering patterns such as "1.", "2)", "(3)" at paragraph start predict operative type.
- The fallback rule is "no cue matched" → preambular, which "reduces variance early in the pipeline and avoids propagating unstable type decisions to later stages".
---
## Rule-based type heuristic
**Covers:** Type stage: heuristic triggers for preambular vs. operative classification

The chunk states the heuristic "was more stable than a pure LLM-based alternative, so the final configuration keeps this step rule-based."

Decision rule (verbatim):

> "Specifically, we classify paragraphs as operative when they match explicit numbered clause patterns or operative cue phrases, and otherwise default to preambular."

Stated pipeline role (verbatim):

> "This reduces variance early in the pipeline and avoids propagating unstable type decisions to later stages."

> "Table 1 gives representative triggers used by the heuristic."

## Table 1 — Representative triggers used by the type heuristic

| Rule type | Example opener | Predicted type |
| --- | --- | --- |
| French preambular cue | Considérant ..., Reconnaissant ..., Rappelant ... | preambular |
| French operative cue | Demande ..., Souligne ..., Attire ..., Proclame ... | operative |
| English compound cue | Calls upon ..., Takes note ... | operative |
| Numbering pattern | 1., 2), (3) at paragraph start | operative |
| Fallback | no cue matched | preambular |

## Adjacent context appearing in this chunk
**Covers:** Type stage: heuristic triggers for preambular vs. operative classification (with overlapping fragments of tag-retrieval and debate stages)

- Tag-stage fragment: the chunk includes that the tag prototype is textualized as `pt = dt ∥ ct ∥ yt`, where `dt`, `ct`, and `yt` denote a tag's released dimension, category, and CODE fields, keeping only rows whose CODE field is neither empty nor `NA`.
- Control fragment: "Together, these controls address the main failure mode observed during development, namely cross-dimension over-prediction."
- Retrieval fragment: "the final tag prompt includes up to three retrieved in-context examples from the training release when their embedding similarity exceeds 0.70" and "they do not expand the official tag inventory, and the final prediction is still projected back to the retrieved closed set."
- Debate fragment: "a debate is triggered only for uncertain paragraphs, namely cases where the top-1 tag margin is low under a development-tuned routing rule, the heuristic and generator disagree on type, or the retrieved candidates show strong overlap across competing tag dimensions"; "debate never expands the admissible label set; it only helps resolve hard cases within the same retrieved closed set."
