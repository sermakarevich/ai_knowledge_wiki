> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation — Intermediate

## The problem

Retrieval-augmented generation (RAG), where a language model answers from a few retrieved passages, breaks when
the retrieved list contains outdated facts, unsupported claims, or passages about the wrong entity with the same
name. Because the answer context holds only a handful of documents, often three to five in this study, every bad
passage directly displaces a good one and the generator cannot recover. Teams have responded by adding more
document assessment before generation: scoring each candidate with a model, sampling several judgments and
averaging them, adding extra assessor roles for consistency and conflict, debating evidence across agents, or
sampling several answers and voting. Each addition multiplies language-model calls, yet published systems differ
in retrievers, prompts, and context sizes, so it stays unclear whether the extra calls help or whether they only
add cost. The paper asks the practical version of that question: with your retriever and answer generator fixed,
how much assessment do you actually need, and how do you choose it for a new retrieval setup without answer
labels.

## Main ideas

1. **Matched selection interface that isolates assessment.** Every recipe sees the same questions, the same
   ordered candidate pools in the same initial order, the same answer generator and prompt, the same passage
   truncation, and the same context budget of top documents. The unfiltered baseline, called NF (no filtering),
   simply sends the first documents in initial order. Each assessed recipe assigns one selection score per
   document, keeps the highest-scoring documents up to the budget with ties broken by initial order, and
   presents them in score order, while the scores themselves never enter the answer prompt. A selection- only
   control that resends the chosen set in initial order cleanly separates the effect of which documents enter
   from the effect of their order.

2. **Single-pass relevance scoring as the reference default.** The reference recipe, called RelScore (single
   relevance judgment), asks one language-model assessor for one greedy integer relevance score from 0 to 5 for
   each document, together with a short quote or paraphrase as evidence. That score becomes the selection score
   directly, so the cost is one scoring call per candidate plus one answer call. It is deliberately plain: no
   sampling, no second opinion, no conflict handling. The claim is that this one pass captures almost all of the
   gain, and everything heavier must prove it changes the answers enough to justify its calls.

3. **A cost-controlled family of heavier recipes that change one factor at a time.** To test whether more work
   helps, the authors build heavier variants with matched interfaces. RepeatScore (repeated quality scoring)
   samples a generic document-quality instruction three times at temperature 0.7 and selects by the mean score,
   costing three scoring calls per candidate. RepeatRel (repeated relevance scoring) does the same repetition
   with the relevance instruction, while RelOnce (single sampled relevance judgment) and QualityOnce (single
   sampled quality judgment) keep one sampled judgment to separate instruction wording from repetition itself.
   RoleScore (multi-role scoring with consistency and conflict assessors) adds a consistency assessor that
   scores each document against evidence from the others plus one joint conflict call that favours majority-
   supported and recent information, combined as a weighted sum, and RepeatAnswer (answer voting without
   reassessment) samples three answers from the unchanged baseline context and takes a majority vote. Cost is
   measured in model calls, which makes the trade-off concrete for anyone operating a pipeline.

4. **Budget sweeps and order controls that locate where the gain comes from.** The study varies the number of
   documents that fit in the answer context and compares score order against initial order. The pattern is
   consistent: assessment helps by choosing which documents enter a limited context, not by fine-tuning their
   order. The gain is largest when few documents fit and shrinks toward zero when nearly all candidates fit and
   assessment can only reorder them. Sending RelScore selections in initial order keeps at least the gain of
   score order, and on some open- domain data it does better, which reframes reranking as mostly a selection
   problem under tight budgets.

5. **Unlabeled score-entropy pilot for choosing a recipe on new data.** Because a fair recipe comparison
   normally needs answer labels, the authors add a pilot that needs none. For each of about fifty candidate
   pools it computes per-question entropy over the six relevance-score levels and averages it into a mean
   entropy, then applies a simple rule tied to a 1.1-bit threshold plus known entity or evidence ambiguity: low
   entropy with known ambiguity means validate the other-instruction recipe first, otherwise validate RelScore
   first. A short labeled comparison including NF then keeps the cheapest recipe within one point of the best.
   On two held-out benchmarks the pilot points to the most accurate or nearly tied recipe, which makes it a
   cheap routing step before spending labels.

## How it works

In operation the pipeline is straightforward and easy to copy. You fix your candidate pools before assessment
and give every recipe the same ordered list, so assessment can only change selection and order. For each
question and each candidate you call the relevance assessor once with greedy decoding: it reads the question
plus one passage truncated to about two thousand characters and returns a JSON object with an integer score from
zero for irrelevant text up to five for a passage that directly answers the question, plus a short evidence
quote and a brief reason. You rank candidates by that score, break ties by their original retrieval order, keep
the top documents up to your budget, and build the answer prompt from only those passages truncated to about
fifteen hundred characters each with document markers and dates or titles where available. The generator then
writes a short answer with no access to scores or explanations.

The heavier recipes slot into the same interface with more calls. RepeatScore and RepeatRel triple the scoring
calls per candidate by sampling three times at higher temperature and averaging, RelOnce and QualityOnce run one
sampled judgment to test wording versus repetition, RoleScore adds one consistency call per document plus one
joint conflict call for the whole pool with a weighted combination that still favours relevance, and
RepeatAnswer skips document scoring and spends its budget on three sampled answers with majority vote. In the
paper the primary answer budget is five documents, with focused comparisons at three documents where selection
matters most and at ten documents where most pools fit entirely. Assessment and answering use the same
checkpoint within each comparison, covering Mistral-7B-Instruct-v0.3, a compact instruction-tuned model present
in every comparison, plus Llama-3.1-70B-Instruct-AWQ, a 70-billion-parameter model with efficient quantization,
Qwen3-4B and its updated Instruct-2507 release plus Qwen3-8B, mid-size models from a second family, and
DeepSeek-R1-Distill-Llama-8B, a reasoning-distilled eight-billion-parameter model. Relevance and answers are
greedy except for the reasoning model, repeated recipes sample at temperature 0.7, and score parsing is tolerant
with missing scores mapped to zero and ties resolved by initial order.

The pilot adds one lightweight step for new settings. You score about fifty pools once with your relevance
assessor, compute for each question the fraction of candidates at each score level and its entropy in bits, and
average across the pilot. Values reported in the paper make the idea concrete: CONFLICTS, a benchmark of
conflicting web evidence from Google Search with 237 single-answer questions used for accuracy, averages about
1.39 bits with scores spread across levels; NQ Open, an open-domain benchmark built by querying English
Wikipedia search and reranking passages with a BM25-style lexical scorer up to ten passages, averages about 1.42
bits; RAMDocs, an entity-ambiguity benchmark mixing evidence for same-named entities with misinformation and
unrelated noise across 500 pools, concentrates scores at the endpoints and averages about 1.11 bits, just above
the threshold. Held-out MuSiQue, a multi-hop benchmark with paragraph pools, averages about 1.08 bits and
AmbigQA, an ambiguity benchmark with ten- document pools built from annotated pages plus search, averages about
1.03 bits, so both fall below 1.1 bits and trigger the other-instruction path. The threshold itself sits just
above one bit, which is what two equally used score levels would give, and it is tied to this six-level rubric
and assessor.

## Evidence & results

The measurement setup is careful about fair comparison and uncertainty. Accuracy is mainly answer-match
accuracy, where normalized prediction and gold strings match when one contains the other, with RAMDocs requiring
every gold answer and rejecting listed wrong answers, plus exact- match and token-F1 checks that preserve the
direction of the main effects. Recipes are compared on the same questions with paired bootstrap intervals over
ten thousand resamples and exact paired tests, and a difference counts as reliable only when its 95 percent
interval excludes zero. Pooled over all five models, one relevance judgment improves on unfiltered retrieval on
every primary benchmark with an interval above zero, while repeating judgments or adding roles costs two to
three times the assessment calls with no reliable further gain and answer voting without reassessment does not
help.

The budget results explain why. With three documents in context, where selection matters most, every reassessing
recipe beats NF but none reliably beats RelScore: for Mistral-7B-Instruct-v0.3 on CONFLICTS, NF reaches 56.1
percent while RelScore reaches 63.7 percent, single-sample controls sit at 62.0 to 64.6 percent, three-sample
means sit at 62.4 to 64.1 percent, and the two-call RoleScore peaks at 65.8 percent with an interval that still
includes zero against RelScore, while RepeatAnswer stays at 56.1 percent. On RAMDocs at the same tight budget NF
is 16.4 percent, RelScore is 19.2 percent, and heavier recipes sit at 18.0 to 18.6 percent. With five documents
the two assessed recipes show no consistent gap and paired intervals include zero in every model-benchmark row,
and on NQ Open the roughly one-point lead of three quality judgments does not come from repetition because one
quality judgment matches three for the large Llama model and exceeds them for Mistral-7B. At ten documents on
CONFLICTS, where 233 of 237 pools fit entirely so only order can change, the gain falls to 1.3 points for
Mistral-7B and 2.1 points for the 70-billion-parameter Llama model, down from 7.6 and 11.4 points at three
documents. Sending RelScore selections in initial order keeps at least the score- order gain and yields more on
NQ Open, which confirms selection rather than ordering as the driver.

Controlled and held-out tests support the same default without overclaiming it. On 500 controlled TriviaQA
pools, a reading-comprehension set repurposed with fixed evidence plus injected distractors, every assessed
recipe improves on NF under both generated wrong-answer distractors and easier other-question passages, yet
averaging three quality judgments adds no reliable gain over one. No single-pass ranker wins everywhere when
selecting five documents for the same Mistral-7B answer interface: a compact MiniLM cross-encoder, a small
neural reranker, leads CONFLICTS at 68.4 percent, a larger BGE cross-encoder leads NQ Open at 36.2 percent with
an interval above NF, and RelScore leads RAMDocs at 20.6 percent, which makes a cross-encoder needing no
language-model call a competitive choice. On held-out data the pilot works as intended: MuSiQue moves from 11.6
percent NF to 24.0 percent RelScore and 25.6 percent repeated scoring, roughly doubling accuracy with the
recommended recipe best, while AmbigQA moves from 45.4 percent NF to 52.8 percent RelScore and 52.2 percent
repeated scoring with a single quality judgment at 53.0 percent, so the labeled follow-up correctly keeps the
cheaper nearly tied recipe. A single quality judgment without repetition reaches 24.4 and 53.0 percent on those
two sets, again showing repetition is not the source of any lead.

## How to apply it

Start from one assessment pass and make heavier calls prove their value. Fix your candidate pools, budget,
truncation, generator, and prompt, then compare unfiltered top documents against single-pass relevance scoring
on your own questions with paired scoring so both see identical inputs. Score each candidate once on a zero- to-
five relevance scale with a short evidence quote, rank by score with ties by retrieval order, keep the top
documents up to your budget, and generate from those passages only. Track work in model calls per question
alongside accuracy, because tripling calls for averaging or adding consistency plus conflict calls roughly
doubles or triples cost while the paper finds changes of at most about half a point from repetition alone and
selected sets that agree for at least two thirds of questions. If labels are scarce, run the fifty-pool entropy
pilot first: score once, compute mean entropy, check whether your construction has known entity or evidence
ambiguity, and use the 1.1-bit rule only to decide which recipe to validate first, not as a final choice. Then
run a small labeled comparison including NF and keep the fewest-call recipe within one point of the best,
testing both score order and initial order and testing tight budgets first since that is where selection pays.
Where latency or cost dominates, also benchmark a cross-encoder reranker in the same interface, since the paper
finds non-language-model rankers competitive and sometimes best.

## Limitations & open questions

The scope is narrower than a production RAG system. Coverage is English short-answer question answering with
open-weight models up to seventy billion parameters and pools up to twenty passages fixed before assessment, so
long-form answers that must measure coverage, very large pools, iterative retrieval, and full multi-agent debate
with back-and-forth reasoning remain outside the comparison. Cost is counted in model calls rather than tokens,
latency, or money, which also depend on input lengths, batching, and hardware, and the same checkpoint assesses
and answers in each comparison, so pairing a small assessor with a larger generator is untested. The 1.1-bit
pilot threshold is tied to this six-level relevance rubric and one assessor on one pool construction, so a
different rubric, assessor, or retrieval construction needs a new pilot while a new generator or budget needs
only a new labeled comparison. Assessment quality itself depends on pool construction and order: released orders
already favour NF on RAMDocs, shuffling lowers NF by about 1.4 points averaged over models, and instruction
wording can matter more than repetition on some open-domain data. Finally, filtering misleading passages reduces
exposure to bad evidence but does not by itself make a generated answer reliable, so factuality checks, citation
grounding, and calibration remain separate work even after selection improves.



