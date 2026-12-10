> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining — In Plain Language

## What is this about?

Imagine you have thousands of pages of UN and UNESCO resolutions — long,
formal documents full of "Considering...", "Recalling...", "Calls upon...".
Someone wants a machine to read each paragraph and answer three questions:
is this paragraph background talk or an actual decision, what topics does it
cover, and how does it connect to other paragraphs?

That is the UZH Shared Task at ArgMining 2026. For every paragraph a system
must predict a type (preambular vs. operative), a small subset of 141 official
topic tags, and directed links to other paragraphs with one of four relation
labels. All of this must come out as strictly valid JSON, using only
open-weight models with at most 8B parameters.

LLM-INSTRUCT is the winning entry (1st overall, 1st in F1). Its big idea is
simple: do not let the language model pick freely from all 141 tags. First
shrink the choices to a small safe shortlist, then let the model decide, then
check the answer. In the authors' own words, "reducing the decision space
before generation improves both accuracy and submission robustness."

## Why does it matter?

Open-ended language models are fluent but sloppy. When asked to choose from a
large fixed list, they invent labels, pick too many, or break the required
JSON format — and in this contest a format violation means no score at all.

This work matters because it shows a practical fix: treat the job as
constrained prediction, not free writing. Narrow the options before
generation, cap how many answers are allowed, and validate the output.

Concretely, the team's development search lifted Task 1b Micro-F1 from 35.83%
to 40.08% while keeping their internal Task 2 score steady. Their early
recall-hungry versions scored well on the easy type decision but collapsed on
tags, because loose selection created many cross-dimension false positives.
The final constrained design fixed that failure without needing a bigger model.

## How does it work?

Think of it as an assembly line with three workstations plus a final safety
inspection. Only the hard cases get sent to a special debate room.

**1. Type stage: a simple rulebook, not AI.**
Each paragraph is first labeled preambular (background) or operative (action).
The team found a fixed rulebook was "more stable than a pure LLM-based
alternative." If a paragraph starts with a number like "1." or "2)" or uses
action phrases such as "Demande...", "Souligne...", "Calls upon...",
"Takes note...", it is operative. Otherwise it defaults to preambular. This
avoids passing a wobbly early guess downstream.

**2. Tag stage: shortlist first, then choose, with limits.**
There are 141 official tags, each described by dimension, category, and code
(for example, a legal-regulatory code plus its broader theme). The system
embeds both the paragraph and every tag description with the
`intfloat/e5-base-v2` model and retrieves the top 40 most similar tags by
cosine similarity. Because the tag text includes dimension and category
information, this retrieval is metadata-aware.

The generator (Qwen3-8B) then picks only from that retrieved shortlist —
never from the full 141. The prompt also shows up to three similar training
examples when similarity exceeds 0.70. Finally, decoding is capped: at most 5
tags per paragraph and at most 2 tags per dimension. That pair of caps is what
suppresses cross-dimension over-prediction.

**3. Selective debate: three agents only for hard cases.**
Most paragraphs skip this step. A debate is triggered only when uncertain —
for example when the top tag choice wins by a small margin, when the rulebook
and the generator disagree on type, or when candidates overlap strongly across
competing dimensions. Three agents argue and rebut, but the result is
projected back onto the same shortlist. Debate never adds new labels; it only
resolves ties inside the allowed set.

**4. Relation stage: link paragraphs sparingly.**
Instead of scoring every possible pair, each paragraph considers only nearby
targets (one paragraph away) plus the six most similar paragraphs in the same
document. Qwen3-8B scores each candidate as supporting, complemental,
modifying, contradictive, or no edge, keeping links with confidence at least
0.40 and at most five outgoing edges per paragraph. This keeps the relation
graph sparse — about 10% dense in the final submission.

**5. Submission safety: the format guard.**
A final layer normalizes schema variants, checks required keys and paragraph
indices, enforces the official label sets, and retries broken-JSON repair up
to three times. This step is essential because invalid submissions are not
scored.

## Where can this be used?

- Reading formal institutions: automatically mapping which paragraphs of a
  resolution give context and which ones demand action.
- Policy search: tagging resolutions with a fixed vocabulary so analysts can
  filter by theme (law, curriculum, teachers, policy) instead of keywords.
- Argument graphs: showing which paragraphs support, extend, qualify, or
  contradict each other across a long document.
- Any strict-label task: the same shortlist-then-choose plus caps pattern fits
  legal coding, medical coding, or compliance checks where outputs must stay
  inside an official inventory and valid JSON.
- Small-model deployments: the whole pipeline runs on models up to 8B
  parameters (here Qwen3-8B plus a small embedder), so it suits teams without
  access to giant closed models.

## Conclusions & takeaways

- Shrink before you ask: the largest win came from metadata-aware shortlists,
  not from a smarter generator. Dropping dimension and category text cost 7.74
  F1 points on a test subset — the biggest single effect.
- Examples help recall: showing similar paragraphs raised recall from 16.68%
  to 22.76% (a 5.17 F1 gain) without expanding the label set.
- Caps and closed sets are seatbelts: per-dimension caps only moved full-set
  F1 from 40.26% to 39.84%, and closed-set filtering barely moved subset F1,
  but without them the system emitted invalid tags and extra false positives.
- Rare labels stay hard: frequent tags reached 42.43% F1, but tags with 6–20
  examples fell to 16.61% and tags with 5 or fewer to just 2.51%. Broad themes
  like Policy and Teachers dominate the errors.
- Relations and diagnostics are the weak spots: the relation step is
  threshold-sensitive, ablations ran on a 12-document subset with fast
  decoding, and the pipeline prefers English translations — so claims about
  relations, exact scores, and French-only text need care.

## Jargon decoder

| Term | What it means in plain language |
| --- | --- |
| Preambular vs. operative | Background paragraphs ("Considering...") vs. action paragraphs ("Demands...", "1. Decides...") |
| 141-tag inventory | The fixed official list of topic codes; the model must pick from it, not invent new ones |
| Metadata-aware retrieval | Tag search that reads each tag's dimension and category text, not just its short code |
| Closed-set decoding | The model may only choose from the retrieved shortlist, keeping guesses legal |
| Per-dimension cap | A rule allowing at most 2 tags per theme group, stopping the model from ticking every box |
| Cross-dimension over-prediction | The main bug: assigning too many unrelated themes to one paragraph |
| Selective debate | A three-agent argument used only for uncertain paragraphs, still limited to the shortlist |
| Relation labels | How two paragraphs connect: supporting, complemental, modifying, or contradictive |
| Submission safety | Final checks that fix JSON, keys, and paragraph numbers so the entry actually gets scored |
| Micro-F1 | An overall accuracy score balancing missed tags against wrong extra tags |
