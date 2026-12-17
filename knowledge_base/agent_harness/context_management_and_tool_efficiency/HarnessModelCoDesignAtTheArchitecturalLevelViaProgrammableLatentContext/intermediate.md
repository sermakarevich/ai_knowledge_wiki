> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Harness/Model Co-Design at the Architectural Level via Programmable Latent Context — Intermediate

## The problem

A harness is the code around a model: it makes the model calls, runs the commands the model asks for, and decides what context the
model sees next. In most harnesses today that context travels only as text or as the token forms for images and audio. Everything
the harness knows — a long working history, the documents a retriever found, what several helper agents did — has to be flattened
into those tokens before the model can use it, and whatever does not fit is summarised away or dropped entirely.

That loss shows up at predictable moments in long-running and multi-agent work. When a coding or research task outgrows the context
window, the harness replaces the whole history with a short text summary, and the agent then has to rederive the details the summary
left out or simply lose them. When a subagent finishes, the parent agent usually receives only its final answer, with none of the
attempts, dead ends, or evidence behind it. When a retriever returns candidates, cost and context limits mean only a few can be
shown as text at all. And when the same domain corpus is needed for many queries, the harness must either pay to load the full text
every time or cut it down to selected passages and accept the loss.

The usual response — training the model inside the given harness until it copes with the summaries and truncations it is fed — does
not fix the underlying problem. It is simple and it works for any harness, but it leaves the text-only channel between harness and
model exactly as it was, so the information is still thrown away before the model ever sees it. The paper asks a different question:
what if the harness could hand the model the missing information in a compact internal form, the way a vision encoder hands an image
to a multimodal model, while the model itself stays unchanged?

## Main ideas

1. **Activation Context as a programmable interface.** The harness gains a new kind of content part, placed in a message the way it
   already places text or images. An Activation Context part names an encoder and its input — a list of messages, a set of
   documents, or a subagent's trajectory — or it names a pre-trained Activation Context for material reused across tasks. Encoders
   are declared once on the serving engine with their weights, their write mode, and a default compression ratio that an individual
   part can override, and the part occupies a number of rows in the model's sequence proportional to its input size at that ratio,
   exactly as the same amount of text would occupy rows in the cache.

2. **Three write modes at increasing depth.** In the shallowest mode the encoder's values replace the model's input embeddings and
   every layer above is derived from them. In the middle mode the write also adds values into the hidden states of selected layers.
   In the deepest mode the encoder writes keys and values directly into every layer's cache, so the model never runs a forward pass
   over those rows at all. Because later positions read an earlier part only through attention keys and values, the deepest mode can
   express anything the shallower modes produce, and the shallowest mode is just the middle mode with no selected layers — but the
   deepest mode also demands per-layer outputs for every layer and a purely attention-based reader.

3. **Online encoders and encoder-free contexts behind one interface.** An online encoder is usually a smaller pretrained language
   model that reads the input together with special summary positions, whose final states are mapped into the reader's input space,
   into selected hidden layers, or — when the encoder is a copy of the reader itself with its own adapter — into per-layer keys and
   values. An encoder-free Activation Context instead treats the written values themselves as trained parameters, fitted first in
   closed form and then refined by gradient descent, so a reused document can be loaded on demand with no encoder call at inference
   time. Earlier techniques such as multimodal encoders, text compressors, prefix tuning, and offline cache fitting become special
   cases of this one interface, fixed in advance to a single encoder and write location rather than chosen by the harness at each
   turn.

4. **Reconstruction-first joint training with an unchanged-text guardrail.** The encoder and an optional small adapter on the reader
   are trained together, normally by supervised fine-tuning on the harness's own targets, or by distillation against what the reader
   would have produced given a reference text such as the input itself or only the gold documents. Training runs in two phases:
   first a general reconstruction phase in which the reader must recover the original input from its compressed form, then a task
   phase on real harness data. When the reader itself is adapted, a penalty computed on a random slice of each batch keeps its
   behaviour on plain text — calls carrying no Activation Context at all — unchanged.

5. **Cache-correct engine serving.** The inference engine encodes the new parts of each message, applies each write during the
   initial pass over the prompt, and then decodes as usual. Writes are never applied to positions already sitting in the cache,
   because changing them would invalidate every position after them; a harness that wants a different compressed form inserts a
   fresh part and truncates the old history, exactly as it would with new text. Encoded outputs are cached by input and encoder
   version, concurrent calls are batched, encoder-free contexts skip the encoder entirely, and the mechanism rides on the existing
   completions interface so current harnesses adopt it without a rewrite.

## How it works

The reader is simply the model the harness already calls, optionally carrying a light adapter. For an input of a given token length,
the part takes a proportional number of sequence rows at the chosen compression ratio, and in every write mode it occupies the same
number of cache entries per layer as that many text tokens would. That equality is what makes the interface programmable rather than
fixed: the harness decides, at the moment the information arises — during retrieval, at compaction, when a subagent returns, or
offline for a reused corpus — which encoder to run, how hard to compress, and how deeply to write, instead of the choice being baked
in when a compression method was designed.

Choosing the write mode is the main engineering trade-off. Writing only at the input is the easiest to serve and the easiest to
integrate with standard engines, but everything the reader understands must flow through that single entry point, and in practice it
needs the reader itself adapted to work well. Adding hidden-state writes at selected layers gives the encoder more places to put
information while the reader still prefills the rows itself. Writing keys and values into every layer is the most expressive option
and skips the reader's pass over the rows, but the encoder must then produce a shape for every reader layer, it only works when the
reader is a pure attention model — hybrid readers that carry rows through recurrent state cannot be written this way — and letting
different layers hold different row counts, while more expressive still, fights against engines whose caches assume uniform
positions.

Training follows the same split the interface suggests. The reconstruction phase teaches a general mapping: compress arbitrary text,
then recover it, so the encoder learns to preserve information before it learns any particular task. The task phase then tunes the
encoder on the harness's own situations — answering from compressed retrieval results, continuing a compressed trajectory, or
judging a compressed subagent run — either toward known targets or toward the behaviour of the reader shown the full reference text.
Served through a standard engine for the shallow mode, a plugin for the middle mode, and a custom engine for the deepest mode, the
whole arrangement stays compatible with harnesses that already speak the completions format.

## Evidence

On retrieval question answering, a frozen reader model receives the results of a document search encoded by a smaller tuned encoder
at a compression ratio of one compressed row for every ten input tokens, against the same results handed over as ordinary text. With
the top retrieved results encoded this way at a retrieval depth of one hundred documents, the reader answers correctly on 58.0% of
questions using 1.3k tokens, against 54.4% at 12.1k tokens for the identical results read as text. At a depth of two hundred
documents it reaches 60.5% using 2.6k tokens, against 57.6% at 24.6k tokens for the same two hundred documents as text, so encoded
results at the shallower depth already match text at the deeper depth while using about nineteen times fewer tokens, and the first
generated token arrives 1.9 times faster than with the two hundred documents as text. The cheap alternative — letting the small
untuned model instead select a tenth of the results for the reader to read as text, at the same compressed budget — reaches only
44.3% at a depth of one hundred documents and 46.6% at a depth of two hundred, against 58.0% and 60.5% respectively for the encoded
form. When the missing gold documents are inserted so that retrieval recall is ideal, encoding matches text at every depth tested
while using between 7.2 and 9.5 times fewer tokens than the text form, which is the result the authors read as complementarity: the
method cuts the cost of whatever a better retriever returns rather than replacing the retriever.

On compressing a reused corpus, four health documents of 60k tokens each are represented by encoder-free contexts at one compressed
row for every ten input tokens, or 6k rows per document against the 60k tokens of the full text. Starting from the closed-form fit,
the non-uniform variant — different row counts per layer, averaging to the same tenfold compression — begins at 75.8% accuracy,
against 75.3% for the closed-form fit used on its own and against the 79.5% of the full 60k-token context read as text. After only
0.5M training tokens it matches that 79.5% full-context reference, and after 1M training tokens it reaches 81.5%, against the 69%
that the Cartridges method reaches after 100M training tokens at the same compression. The other variants lag far behind at the same
budget: uniform keys and values begin at 55.8% before training against the non-uniform starting point of 75.8%, and need 2.3M
training tokens just to reach that starting point, while input-only and input-with-residuals forms begin together at 36.3% before
training and reach only 46.8% and 58.0% respectively after 2.3M training tokens, against the 75.8% non-uniform starting point.

On resuming long coding work, a prefix of about 20k tokens is compressed tenfold into the middle write mode and the agent continues
from it, against continuing from the full prefix or from a text summary of it. Resuming from the compressed form solves 69.5% of
tasks with 17.6k continuation tokens, against 69.0% solved with 18.1k continuation tokens from the full prefix and 70.5% solved with
21.1k continuation tokens from the text summary, so the solve rate matches the full prefix while the summary's apparent edge costs
noticeably more tokens to reproduce the lost context. On the hardest quarter of tasks the compressed form needs 27.7k continuation
tokens, against 28.9k for the full prefix and 33.4k for the text summary. Producing the compressed form takes 1.09s against 6.16s
for generating the text summary, a 5.6 times speedup, because text compaction is dominated by generating tokens while encoding is
not.

On choosing between helper agents, a frozen synthesizer is shown each of three subagent runs as a tenfold-compressed context
followed by that run's final answer, against showing the runs as text in full, as results with summaries, or as results alone. On
problems where the agents disagree it picks a correct run on 86.6% of problems, against a range of 76.5% to 77.2% for the textual
forms depending on how much of each run is shown, and against 69.5% for simply taking the majority answer. The advantage is sharpest
when only one of the three runs is correct, where the compressed form finds it on 71.5% of problems against a range of 52.6% to
57.3% for the textual forms and only 12.2% for majority vote, and it still finds the correct run on 73.7% of the cases where the two
wrong runs agree with each other, against a range of 49.5% to 54.9% for the textual forms. A preliminary reading step, which teaches
the reader to answer questions about a single run before picking between runs, accounts for 6.9 points of the 86.6% result, against
79.7% for the same picking task trained without that reading step. Even the strongest comparison — a reader fine-tuned to pick from
the full runs as text — reaches 88.3%, only 1.7 points above the 86.6% of the compressed form with the reader left untouched, while
one compressed decision takes 1.45s against 43.6s for textual synthesis from the full runs and 89.5s from results with summaries.

The training comparisons explain when these results are available. In a controlled question-answering setting where every arm reads
the same documents, the full reconstruction-first recipe brings all three write modes to 68.5%, against 53.0% for the untuned reader
reading the same material as text and against 70.5% for a text reader with its own adapter trained on the same questions, while the
compressed forms read ten times fewer tokens than either text arm. Reconstruction turns out to be necessary for the shallower modes:
without it, input embeddings and hidden residuals stall near 21% accuracy, close to the no-context floor and far below the 68.5%
they reach with it, whereas all-layer keys and values reach 67.0% even trained directly on the task, against their 68.5% with
reconstruction. Given about 90k training questions the encoder alone can carry the adaptation with the reader fully frozen: keys and values for every layer reach 75.2% and hidden residuals reach 73.8% with a frozen reader, against 75.7% for text read by a reader
carrying its own adapter trained on the same questions, while input embeddings stall near 20% with a frozen reader against 73.5%
once the reader is adapted. Encoder size trades accuracy against speed at a fixed training budget: a 0.6B encoder reaches 60.0% and
a 1.7B encoder reaches 66.0% against 68.5% for a 4B encoder, but time to first token is 48 ms with the smallest encoder and 65 ms
with the middle one against 81 ms for text at the short context tested, while the largest encoder is slower than text at 114–117 ms,
because every compressed call pays an encoder pass before prefill. Precomputing the contexts in advance, as the corpus setting does,
removes that pass and brings all-layer keys and values to the first token in 26 ms against 81 ms for text at the same short context.

## How to apply it

Treat each place where your harness currently summarises, truncates, or discards as a candidate conversion point, and decide there —
per turn, not once at design time — which encoder, compression ratio, and write mode the situation needs. Retrieval is the most
direct win: instead of spending the token budget on a shortlist of passages read as text, encode many more candidates and let the
reader work from the compressed form, keeping the retriever and any reranker in front of it, since the evidence shows the compressed
form matching text at equal recall while costing far fewer tokens. Apply the same move at compaction, where the trigger that would
have fired a summarising call instead encodes the history, and at subagent return, where the parent receives a compressed form of
the child's whole trajectory alongside its final answer rather than the answer alone — that fuller view is what let a synthesizer
judge runs whose final answers gave nothing away.

For material that is reused across many calls, prefer the encoder-free form: fit the context once, refine it with training on
questions about the material, and load it on demand with no encoder pass in the hot path. That is also the configuration that
produced the largest training saving in the corpus results, where starting from the closed-form fit and choosing the non-uniform
deep write reached full-context accuracy with a tiny fraction of the training tokens that earlier offline methods needed at the same
size — so if you adopt the idea for a fixed corpus, budget for choosing the variant carefully rather than training a weak variant
for longer. Compose the representation change with whatever context-management policy you already run: methods that decide what an
agent keeps in its history and methods that change how the kept material is represented operate on different axes, and the paper
presents them as composing rather than competing.

Budget the encoder pass honestly, because it is the main cost the technique adds. Compressed calls only win on latency when the
encoder is smaller than the reader, when the context it replaces is long, or when its output is precomputed and cached — at short
contexts a reader-sized encoder made the first token slower than plain text, while smaller encoders and precomputed contexts were
faster than text. Size the encoder to the accuracy-versus-latency point your workload needs, and expect a small residual gap against
a reader fine-tuned on full text: in both multi-agent picking and controlled question answering, the text-plus-adapter reader
stayed ahead of the compressed form by a small margin, so keep the option of adapting the reader, with the no-context penalty
protecting its plain-text calls, when that last gap matters more than keeping the model frozen. Finally, match the write mode to
your serving constraints before committing: the deepest mode needs a pure-attention reader and a custom engine path, hybrid readers
rule it out entirely, and non-uniform row counts complicate engines that assume every layer holds the same positions — so for many
teams the practical starting point is the middle mode through a standard engine plugin, adopted at one loss point such as
compaction, measured against the text baseline it replaces on continuation cost, accuracy, and time to first token.
