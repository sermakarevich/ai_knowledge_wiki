> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Not Every Workflow Helps: Discover, Verify, and Assemble Workflows for Agentic RAG — Intermediate

## The problem

Agentic retrieval-augmented generation extends single-shot retrieval into a multi-step
process where an executor searches, repairs, and integrates evidence before answering.
In practice, teams reuse workflows that guide that process, either by handcrafting them
or by training them into executor weights through costly reinforcement learning.

The paper argues that uniform reuse of a once-successful workflow is unsafe because the
value of the same guidance changes sign with the evidence visible only after the first
retrieval. When key facts are missing, continued retrieval or multi-hop completion can
expand coverage and recover the answer. When the evidence is already sufficient, or is
dominated by distractors, those same operations add cost, inject interference, and can
prolong the deficiency they were meant to fix. The authors name this sign change Workflow
Reversal, and show it is a systematic property of evidence-conditioned utility.

Two companion effects make naive reuse more misleading. Success Mismatch means a workflow
can show a high trajectory success rate while contributing little or even negative
incremental gain once compared against the same question, evidence, executor, and budget
without guidance. The Noise Amplification Loop describes what happens when the executor
keeps retrieving to fill a gap in noise-dominated states, where each extra retrieval lowers
relevance, raises contradiction, consumes budget, and invites yet another retrieval.

Tested executor-derived signals such as answer confidence, predictive entropy, verbalized
confidence, sufficiency self-reports, and hidden-state scores do not reliably separate
deficiencies that need opposite repairs. The working-engineer conclusion is therefore
diagnostic: deployment must first characterize the post-retrieval evidence state, then admit
a workflow only where its net benefit under that state has been verified.

## Main ideas

1. **Evidence-conditioned utility with paired controls:** trace utility is accuracy minus
weighted cost, and workflow gain at an evidence state is the expected paired difference
against a no-guidance control sharing the question, evidence, executor, budget, and decoding.
2. **Discover stage for executor-compatible candidates:** complete bare-protocol traces become
de-instantiated operational recommendations omitting question entities, answers, and facts,
then are embedded and clustered into a compact default library that restricts allowed actions
while leaving order and stopping to the executor.
3. **Verify stage with policy-tree partitioning and independent certification:** a shallow
policy tree partitions the frozen evidence state of relevance, coverage, contradiction, and
closed-book confidence for positive regional gain, each leaf provisionally selects its best
positive-gain workflow or no intervention, and frozen choices are tested on disjoint questions
with simultaneous lower bounds over all provisional assignments and minimum support.
4. **Assemble stage as a frozen certified map:** only assignments with positive simultaneous
bounds are stored, all other regions default to no intervention, test time needs one probe plus
one lookup held fixed until execution ends, and the same map can optionally route later training.
5. **Operational reliability and modular transfer rule:** certification controls harmful admission,
query-level regressions, and lower-tail loss at matched coverage, so workflow structure transfers
across settings while admission certificates stay bound to the audited executor and distribution.

## How it works

Discover starts from complete bare-protocol traces run without workflow guidance. A frozen
executor model reads each trace with its reference answer and feedback and writes a short
operational recommendation plus the registry actions it mentions. Only the recommendation
text is embedded, and the embeddings are clustered into groups whose syntheses become candidate
workflows such as query repair, multi-hop completion, denoising, contradiction resolution, and
lightweight confirmation. Question identity, outcomes, identifiers, and evidence never enter
the clustering key, keeping candidates procedural rather than episodic.

Verify measures whether each candidate helps where it would be used. For each tree-growing
question, one candidate is sampled uniformly and run for several matched continuations alongside
the bare-protocol control from the same initial passages. The mean paired utility difference
estimates growing-fold gain, and a shallow policy tree splits the frozen evidence coordinates
into regions concentrating positive gain. Each region provisionally receives its highest-gain
candidate when the mean is positive and no intervention otherwise.

The tree and provisional choices are then frozen and tested on a disjoint certification fold,
where each region is paired only under its proposed workflow versus the control, differences
are averaged within questions first, and simultaneous lower bounds decide admission. Small-support
leaves fall back to no intervention without a bound, and certification never reselects workflows,
which separates hypothesis generation from hypothesis testing.

Assemble stores surviving region-to-workflow pairs in a map and freezes it. At deployment the
system retrieves once, computes the evidence state, looks up the map once, and keeps the assigned
workflow or no intervention fixed for the episode. The workflow supplies guidance text and an
allowed-action mask, while the executor still chooses order, stopping, and the final answer or
abstention within the shared budgets. Optionally the executor is later trained under the fixed
map with group-normalized rollouts, while the paired gains that built the map are not training rewards.

## Evidence

With the executor frozen, the certified map reaches macro F1 of about fifty point eight across
the general-domain suite, compared with about forty-nine point seven for the strongest trained
baseline and about thirty-nine point nine for the bare protocol, a gain of nearly eleven points
over doing nothing under the same executor and suite.

That frozen result uses eight thousand labeled construction questions, compared with twenty-five
thousand six hundred training questions for the strongest trained baselines, and about twenty-seven
point eight GPU-hours of adaptation, compared with about one hundred thirty-nine point eight
GPU-hours for the leading trained baseline, roughly eighty percent less offline adaptation compute.

Three independently reconstructed pipelines score about fifty point eight, fifty-one point five, and
fifty-one point zero, compared with about forty-nine point seven for the trained baseline, with
routing agreement above seven-tenths, compared with zero exact-specification agreement, supporting
performance repeatability without a unique rule set, and the seed-averaged advantage over that
baseline is about one and a half points with an interval entirely above zero, compared with no difference.

Gating one globally verified workflow raises F1 from about forty-seven hundredths to about fifty
hundredths, compared with deploying it everywhere, while regional selection reaches about fifty-two
hundredths, compared with about fifty-one hundredths under point estimates, after certification retains
six of eight leaves with lower bounds between roughly eight and sixteen hundredths and rejects two
uncertified regions with negative bounds, falling back to no intervention there.

That certified map exceeds similarity reuse at about forty-seven hundredths, success-ranked reuse
at about forty-seven hundredths, and executor-chosen routing below fifty hundredths, compared on the
same library, executor, and evidence, and post-training under the frozen map raises F1 from about
fifty point eight to about fifty-three point three, compared with the frozen map before training,
exceeding the strongest trained baseline by more than three points at lower cost, compared with it.

Transfer holds without reconstruction: the smaller-executor map improves unseen OTT-QA by about five
points and MedHop by about four points, compared with their bare protocols and above the trained
baseline there, and improves the larger same-family executor by about six points and the cross-family
flagship model by about five points, compared with each target executor's own bare protocol.

At matched coverage near three-quarters, the simultaneous-bound map gains near fifteen conditional
utility points, compared with near eleven for mean-ranked admission, while cutting query-level
regressions from several percent to below one percent, compared with mean-gain admission, and lowering
tail loss from above thirteen points to below five, compared with that control, with zero harmful
admissions, compared with multiple harmful regions under global and mean-gain rules.

## How to apply it

Treat workflows as region-specific prescriptions, not global skills. Log complete bare-protocol traces
with fixed budgets and keep the question, evidence, executor, decoding, and costs attached, since paired
comparison cannot be reconstructed after the fact. Distill recommendations about the evidence rather
than facts about the question, cluster only that procedural text, and mask rather than script the executor.

Partition a small frozen evidence state instead of the raw query, estimate paired utility gain per region,
freeze the partition before testing it, and admit a workflow only when its simultaneous lower bound on
disjoint questions is positive, defaulting to no intervention elsewhere. Deploy one probe plus one lookup,
hold the assignment fixed for the episode, and monitor per-region gain, regressions, and tail loss separately
from global accuracy, resisting promotion on trajectory success alone.

Reuse the library across executors and domains but recompute the executor-dependent confidence coordinate
and recertify admission on fresh target questions before trusting old certificates, since structure transfers
more readily than validity.
