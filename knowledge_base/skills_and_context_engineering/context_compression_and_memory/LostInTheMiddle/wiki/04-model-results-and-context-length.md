> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Results and Context Length

**In one sentence:** On multi-document QA, models do best when the answer sits at the start or end of the context (a U-shaped curve), and extended-context versions of the same models are no better at using their input than the standard ones.

## Key points
- Accuracy follows a U-shaped curve over position: models are much better at using information at the very beginning (primacy bias) and very end (recency bias) of the context, and degrade when it is in the middle.
- GPT-3.5-Turbo's multi-document QA performance can drop by more than 20% depending on where the relevant document sits.
- In the worst case, GPT-3.5-Turbo with 20 and 30 documents scores below its closed-book performance of 56.1%, i.e. worse than having no documents at all.
- Extended-context models are not necessarily better: when the input fits in both a model and its extended counterpart (e.g. 10 and 20 documents for GPT-3.5-Turbo vs. GPT-3.5-Turbo (16K)), their position curves are nearly superimposed.
- On the synthetic key-value retrieval task, Claude-1.3 and Claude-1.3 (100K) are nearly perfect at all lengths (75, 140, 300 pairs), while the other models struggle at 140 and 300 pairs, even though the task only needs an exact match.
- GPT-3.5-Turbo, GPT-3.5-Turbo (16K) and MPT-30B-Instruct do worst when the key is in the middle of the context; LongChat-13B (16K) shows a different trend in the 140 key-value setting.
- Key-value retrieval uses random UUIDs to strip out natural-language semantics that could confound results.

---

## Model context lengths (footnotes)
- GPT-3.5-Turbo has a maximum context of 4K tokens; GPT-3.5-Turbo (16K) is the extended version with 16K tokens. The 0613 OpenAI model versions are used.
- Claude-1.3 has a maximum context of 8K tokens; Claude-1.3 (100K) extends it to 100K. Both are evaluated through the Anthropic API.
- GPT-4 (8K) was evaluated on a subset of multi-document QA experiments, with similar results and trends (higher absolute performance). Running GPT-4 on the full multi-document QA and key-value retrieval experiments would cost upwards of $6000. See Appendix D.

## Table 1: closed-book and oracle accuracy (multi-document QA)

| Model | Closed-Book | Oracle |
|---|---|---|
| LongChat-13B (16K) | 35.0% | 83.4% |
| MPT-30B-Instruct | 31.5% | 81.9% |
| GPT-3.5-Turbo | 56.1% | 88.3% |
| GPT-3.5-Turbo (16K) | 56.0% | 88.6% |
| Claude-1.3 | 48.3% | 76.1% |
| Claude-1.3 (100K) | 48.2% | 76.4% |

## 2.3 Results and Discussion
Experiments use input contexts of 10, 20 and 30 total documents. Figure 5 shows accuracy as the position of relevant information varies. Two reference settings give context:
- **Closed-book:** no documents in the input; the model relies on parametric memory.
- **Oracle:** the model gets only the single document containing the answer.

**Position effect.** "Model performance is highest when relevant information occurs at the beginning or end of its input context." The paper describes "a distinctive U-shaped performance curve" and concludes that "current models cannot effectively reason over their entire context window when prompted for downstream tasks."

**Extended context.** "Extended-context models are not necessarily better at using input context." For 10 and 20 documents, which fit both GPT-3.5-Turbo and GPT-3.5-Turbo (16K), the two position curves are nearly superimposed (solid purple and dashed brown series in Figure 5).

## 3 How well can language models retrieve from input contexts?
Since models struggle with the middle in multi-document QA, the paper asks how far they can simply retrieve from the input, using a synthetic key-value retrieval task as a minimal testbed for matching tokens.

### 3.1 Experimental setup
- Input: (i) a string-serialized JSON object with k key-value pairs, all keys and values unique random UUIDs, and (ii) one key from that object.
- Goal: return the value for that key. One pair is relevant; k − 1 are distractors.
- Accuracy: whether the correct value appears in the predicted output.
- Example (Figure 6): key `9f4a92b9-5f69-4725-ba1e-403f08dea695` should return `703a7ce5-f17f-4e6d-b895-5836ba5ec71c`.
- Related to the Little Retrieval Test (Papailiopoulos et al., 2023) and the fine-grained line retrieval task (Li et al., 2023), but simplified by removing natural-language semantics, since language features could confound results (O'Connor and Andreas, 2021).
- Position is varied by moving the target key within the serialized JSON; length is varied by adding or removing distractor pairs.

### 3.2 Results and discussion
- Contexts of 75 (~4K tokens), 140 (~8K tokens) and 300 (~16K tokens) key-value pairs, 500 examples each, with the same models as in §2.2.
- Figure 7: Claude-1.3 and Claude-1.3 (100K) do nearly perfectly at every length; the other models struggle, especially at 140 and 300 pairs.
- As in multi-document QA, GPT-3.5-Turbo, GPT-3.5-Turbo (16K) and MPT-30B-Instruct are lowest when the pair is in the middle.
- LongChat-13B (16K) differs in the 140 setting; the authors qualitatively observe a different behaviour when relevant information is placed in certain positions.
- Models compared in Figure 7: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct, longchat-13b-16k.

**Covers:** Footnotes 5–6 (model context lengths, GPT-4 cost), Table 1, §2.3 Results and Discussion, §3 intro, §3.1 Experimental Setup, start of §3.2 Results and Discussion (Figures 6–7).
