> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Can Coding Agents Build Search Engines? — Intermediate

## The problem

Search engines sit behind web search, question answering, advertising, and retrieval-augmented generation, yet
a search system that works in one setting rarely works well unchanged in another. The corpus, the questions
users ask, the evidence that counts as a correct answer, and the latency, memory, and storage budgets all
change the right design. Building that fitted system normally needs scarce specialist knowledge across
indexing, retrieval, ranking, model adaptation, and multi-step orchestration, so customised development is
slow and hard to scale.

Coding agents can now work autonomously for long stretches on ordinary repository tasks, which raises a harder
question: can they design and optimise a complete search system, rather than fix a bug or call a library? The
paper asks verbatim, "To what extent can coding agents autonomously build effective and efficient search
engines?" Answering that needs more than a binary pass test. The agent must choose an architecture, meet an
output contract, survive unseen queries, and trade search quality against speed and memory at the same time.

## Main ideas

1. **Search-Engine Bench, a benchmark of whole-system building.** Its tasks divide into 31 Core Search
   Pipeline tasks compared with 8 Model Training tasks and 8 Retrieval-Augmented Generation tasks, so
   end-to-end pipeline work dominates the total compared with either smaller stage alone. Within the same
   total, 37 tasks start from scratch compared with 10 that start from a working baseline, 24 run on CPU
   compared with 23 on a single GPU, 21 run offline compared with 26 restricted to gateway APIs, and 42 pursue
   quality under fixed limits compared with 5 that use quality-gated efficiency. Sourcing also splits, with 15
   tasks drawn from production experience compared with 32 adapted from recent research papers, and
   development budgets run from one hour compared with six hours at the upper end, depending on the task.

2. **Outcome-driven task packages that fix evaluation while leaving design open.** Each containerised task
   gives the agent a requirement, an initial workspace with corpus and public validation data and an optional
   baseline, a pinned stack of libraries, weights, and permitted APIs, and budgets with integrity rules.
   Against those public inputs sits a private held-out evaluation and an executable deliverable, such as a
   standalone search program, a pipeline component, or a trained model. The method is deliberately not
   prescribed, so the agent must choose architectures and training recipes compared with simply reproducing a
   reference solution.

3. **Expert-audited construction that separates agent limits from task defects.** Candidates are screened
   independently by three domain reviewers and kept only when they reflect a realistic need, admit objective
   held-out scoring, offer clear headroom, avoid duplicating an underlying bottleneck already covered, and
   resist shortcuts that bypass building a generalisable system. Accepted tasks are packaged with pinned
   assets and held-out data isolated in the verifier, then checked against reference, defective, and
   rule-violating submissions. Two rounds of agent pilot trials follow, with experts reviewing scores and
   trajectories; defects are repaired compared with lowering difficulty, and any substantive revision triggers
   full re-verification.

4. **Two-stage execution with gated scoring, Score@1.** In Stage One the agent works in a network-restricted
   container, iterates on public validation data, and exports only the declared deliverable. In Stage Two a
   fresh verifier rebuilds or loads that deliverable, runs it on private queries under strict runtime limits,
   and audits files and trajectory for compliance. A continuous score counts only when validity and compliance
   both pass, and a failed gate earns zero while staying in the average. Regimes cover standalone quality,
   quality improved over a baseline after rescaling, and gated efficiency, where a quality floor must be met
   before speed counts. Variance is controlled by averaging three independent judgments compared with trusting
   one judge, and by taking the median of five timing runs compared with trusting one timing run.

5. **A controlled comparison plus trajectory diagnosis.** Fourteen configurations pair six proprietary models
   compared with eight open-weight models, each at maximum reasoning effort, with Codex CLI for the four GPT
   models compared with Claude Code for the ten remaining configurations. Each configuration makes a single
   attempt per task compared with the multi-run replication that cost ruled out, and results carry bootstrap
   intervals and paired tests. Failure analysis starts from the three lowest runs per configuration, giving 42
   diagnosed runs compared with the single run each was drawn from, synthesises recurring patterns before
   human consolidation, then quantifies the resulting four bottlenecks across all tasks for representative
   configurations using majority voting among three judges compared with a single judge.

## How it works

A benchmark task begins as a production bottleneck or a paper problem, is rewritten as a natural request with
a target interface, and is packaged so prompt, workspace, limits, and verifier stay aligned. During
development the agent inspects the corpus and validation split, chooses how to index and retrieve candidates,
how to rank or rerank them, whether to train or adapt a model, and how to package the result so it rebuilds
cleanly. For retrieval-augmented generation the same loop extends to multi-step evidence gathering and
grounded answering under action and memory budgets. The agent then iterates against public validation data,
while the held-out queries remain hidden compared with the public examples it can inspect directly.

Verification is deliberately stricter than development. Validity means the deliverable builds or loads,
exposes the required interface, produces well-formed output, and respects runtime limits. Compliance means
deterministic checks and audits find no hard-coded answers, unauthorised calls, altered frozen weights, or
verifier tampering. Only then does the held-out metric count, either directly, rescaled between a baseline and
a full-credit anchor, or gated so that a fast system below the quality floor and an accurate system over the
time or memory budget both earn nothing. Keeping the development budget separate from deployment runtime
limits means exploration time is not confused with the cost of serving queries in production.

The trajectory analysis explains how failures happen inside the loop. Reviewers diagnose individual
low-scoring runs with checkable evidence, propose a bottleneck only when the same explanation holds across at
least two different tasks compared with a single-task anecdote, and count a bottleneck on a run when at least
two of three judges agree compared with one judge asserting it. That design turns a leaderboard into specific
engineering lessons about output contracts, hard quality-speed gates, validation discipline, and
generalisation.

## Evidence

The headline is a tier gap compared with a close race. Claude Fable 5.2 with Claude Code leads at 52.7
compared with Claude Opus 5.5 at 48.4, GPT-6.1 Sol at 46.4 compared with GPT-6 Astra at 45.9, and GPT-6.1
Terra at 42.5, while GPT-6 Luna falls to 13.1 compared with the leading proprietary group. The leader is the
only configuration above 50 compared with every other configuration below that level, and every open-weight
model stays below 30 compared with the leader at 52.7, led by DeepSeek V4.1 Flash 1017 at 27.6 compared with
Kimi K3.1 Pro at 26.6 and Kimi K3 at 25.4. Paired per-task tests agree: the top five proprietary
configurations beat every open-weight model and GPT-6 Luna at p < 0.001 on all 45 pairs, compared with margins
of only 1 to 4 points within a tier that are not statistically distinguishable. Cost spreads wider than score
within the leaders, since GPT-6.1 Sol at 46.4 compared with GPT-6 Astra at 45.9 costs $250.79 compared with
$1,339.08, and the cheapest configuration, MiMo-V2.6-Flash at $6.00 for 15.3 points compared with the leader
at $1,154.29 for 52.7 points, sits on the same cost-score frontier compared with configurations dominated on
both axes.

Most attempts run, yet few run well. Out of 658 trials, 541 produced a positive score compared with only 141
that reached 50 points and only 15 that earned full credit, while 117 trials scored zero compared with 541
that scored above zero. Open-weight trials took zero credit on 25.8% of runs compared with 7.1% for
proprietary trials. Among the 117 zero-score runs, 38 missed a quality threshold or baseline compared with 27
that exceeded a time or memory limit and 30 that failed on interface, execution, or input handling, so over
half of the zeros came from quality or resource failure compared with a system that simply would not run. Task
difficulty also spans widely, from a 14-configuration mean of 85.0 on the easiest task compared with 5.1 on
the hardest task, where credit required beating a reference policy under a strict distance-call budget.

The proprietary lead concentrates in system design compared with standard model adaptation. Leading
proprietary agents lead by roughly 20 points on Core Search Pipeline and on Retrieval-Augmented Generation
compared with open-weight models, but on Model Training Kimi K3 at 41.9 finishes ahead of Claude Fable 5.2 at
39.0 compared with stage leader Claude Opus 5.5 at 43.0, because standard fine-tuning recipes narrow the gap
when adapting a fixed backbone. Quality-gated efficiency separates agents far more sharply than quality alone:
on the five efficiency tasks Claude Opus 5.5 at 91.9 and Claude Fable 5.2 at 90.5 clear both gates compared
with GPT-6.1 Sol at 52.7 and an open-weight peak of 31.2, reflecting a group gap of 43.4 points compared with
smaller gaps elsewhere. Embedding-vector tasks show the widest tier gap at 29.0 points compared with
structured data, which is hardest overall at a 14-model mean of 22.3 compared with code tasks, where the tiers
nearly meet.

Four recurring bottlenecks explain the losses in practice. Agents default to a fixed top-k list compared with
the task metric: in one layout-page-search run, returning ten pages instead of the single sufficient page cut
evidence-set F1 to 0.243 compared with 0.578 when the identical ranking was rescored with only the top page,
and a single page sufficed for 299 of 515 held-out questions compared with the ten returned. Agents miss one
side of a hard gate compared with satisfying both: an 18.7-times speedup with Recall@100 of 0.9935 scored zero
because nDCG@10 of 0.8876 fell below the 0.89 floor compared with the required minimum, and a filtered-ann
system found all ten correct neighbours on every held-out query compared with exceeding the 15 ms limit on
every query. Validation misuse is just as costly compared with disciplined checking: one policy logged 0.9283
in-sample compared with 0.8674 held-out and a 0.8863 reference, after an earlier honest out-of-sample check
had shown 0.8615 compared with 0.8933 for the baseline. Overfitting tiny public sets was the broadest
bottleneck, appearing in 40.4% of runs for Claude Opus 5.5 compared with 66.0% for Kimi K3.1 Pro, as when
all six examined submissions matched the eight public biomedical questions
exactly compared with held-out matches on twenty novel queries ranging from 13 for GPT-6.1 Sol down to zero
for Step 5 Preview.

Against that, agents can do genuinely novel modelling work compared with following a published recipe. Claude
Opus 5.5 reached harmonic p-MRR of 0.1202 compared with 0.1065 for the human-designed FollowIR-7B reference on
instruction-following embeddings. The top five proprietary configurations exceeded embedded reference anchors
on 88.5% to 100.0% of the 26 anchored tasks compared with a matching anchor worth only 11.7 points on average,
while open-weight models exceeded anchors on 42.3% to 69.2% of those tasks compared with the proprietary
range. Low absolute scores are not a scaling artefact compared with raw metrics: on the 18 tasks scored
directly without rescaling, Claude Fable 5.2 averages 53.8 compared with an open-weight mean of 24.0, close to
their full-benchmark averages compared with a harsh-formula explanation. Alternative aggregations reproduce
the leaderboard with Spearman correlations between 0.96 and 0.99 compared with the original ranking, with
swaps only inside tightly clustered tiers compared with movement across tiers.

## How to apply it

For a working engineer, the first move is to read the verifier before designing anything. Derive output size,
structure, and stopping behaviour from the scored contract compared with a conventional top-k habit, because
returning extra pages, tables without correct joins, incomplete evidence spans, or the wrong code lines can
waste a correct ranking. Then co-design quality and efficiency from the start and measure end-to-end under
verifier-like conditions, since a gated task pays nothing for speed below the quality floor compared with
speed above it, and nothing for accuracy over the latency or memory budget compared with accuracy inside it.
Low-level choices such as quantization, pruning, and cache-aware layouts matter most exactly where library
wrappers run out.

Validation discipline is the highest-leverage habit compared with adding more optimisation. Evaluate with the
task metric on clean out-of-sample splits compared with training data or a mismatched proxy metric, re-measure
after every change compared with trusting stale outputs, and select checkpoints on a separate development
split compared with repeatedly selecting on the same public queries. When the public set is only a handful of
format checks compared with a real validation distribution, build broader stress tests with novel query
combinations and conditions, and resolve known defects before submitting compared with shipping them. Finally,
choose an agent configuration by task mix and budget compared with overall score alone: near-equal scores were
available at a fraction of the cost compared with the most expensive leader, open-weight models were already
competitive on standardised model training compared with custom pipeline design, and the remaining headroom
lies in multi-stage design, orchestration, and reliable long-horizon experiment design.
