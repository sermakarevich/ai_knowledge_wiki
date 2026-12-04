> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shared-Dilution Subclass
**In one sentence:** The shared-dilution form models compliance as qi(S) = θi g(A(S)) with a common nonincreasing dilution curve, which yields a bounded attention capacity Q̄ = χḠ and implies that optimal files have bounded size while naive accretion of all positive-standalone-value instructions is unboundedly suboptimal.
## Key points
- Each instruction has intrinsic compliance θi > 0 and attention load ai > 0, with file load A(S) = sum over j in S of aj and common discount qi(S) = θi g(A(S)) per equation (2).
- The dilution curve g:[0,∞) → (0,1] is nonincreasing with g(0) = 1, and θi g(ai) < 1 is required for every i.
- The form satisfies monotone dilution with ratio qi(S)/qj(S) = θi/θj independent of S, and single-item compliance qi({i}) = θi g(ai).
- Total compliance Q(S) = sum qi(S) has maximum M(n) = sup{Q(S): |S| = n}; Assumption 2 requires lim sup M(n)/n < ρ while Assumption 3 requires Q(S) ≤ Q̄ for all finite S.
- Under (2), capacity is Q̄ = χḠ with χ = supi θi/ai and Ḡ = supx≥0 x g(x), finite exactly when g(x) = O(1/x); Assumption 3 implies Assumption 2 since M(n) ≤ Q̄.
- Proposition 1 bounds every file with R(S) ≥ 0 by κC(S) ≤ w̄Q̄ and |S| ≤ w̄Q̄/(κcmin) = Q̄/ρ, independent of pool size N or budget B.
- Corollary 1 shows accretion S_N^acc = {i: v_i^solo > 0} loses at least κcmin|S_N^acc| − w̄χḠ relative to optimal, growing linearly without bound as |S_N^acc| → ∞.
- Without dilution (qi(S) = qi), value is additive R(S) = sum v_i^solo and accretion is optimal when B ≥ C(S_N^acc); with monotone dilution every optimal file is obtained by deleting from the accretion closure.
---
## Shared-dilution form
**Covers:** chunk 2/13, eq. (2) and compliance-mass through learning-setup fragment

The shared-dilution form is "a parametric subclass of the general compliance model":

> "Each instruction has an intrinsic compliance θi > 0 and an attention load ai > 0; the file load is A(S) = j∈S aj. A known dilution curve g : [0, ∞) → (0, 1], nonincreasing with g(0) = 1, gives the common discount"

```
qi(S) = θi g(A(S)),  i ∈ S.   (2)
```

Conventions from the chunk:

- "θi measures how readily the agent follows an instruction, ai measures its attention load, and g describes how attention is diluted."
- "We require θi g(ai) < 1 for every i."
- "Since g is nonincreasing, (2) satisfies monotone dilution."
- "It also gives the ratio qi(S)/qj(S) = θi/θj, which does not depend on S."
- "a single-item file has qi({i}) = θi g(ai), which is the compliance a curator observes when testing an instruction on its own."
- "Taking S = {i}, qi(S) ≤ qi({i}) for every file that contains i: no instruction is followed more often in company than alone."
- "Under (2), equality is allowed when g is flat on the added-load interval; a strict drop occurs only when g takes a smaller value."

## Compliance mass and capacity

> "The total compliance of a file is Q(S) = i∈S qi(S): the expected number of followed instructions when all are relevant. Its maximum over files of n items is the compliance mass M(n) = sup{Q(S) : |S| = n}."

| Condition | Statement |
|---|---|
| Assumption 2 (Bounded average compliance) | "lim sup n→∞ M(n)/n < ρ." |
| Assumption 3 (Attention capacity) | "Q(S) ≤ Q̄ for every finite S, for a constant Q̄ < ∞." |

Further claims:

- "The agent follows at most Q̄ instructions per session on average, however many it is given."
- "Under (2) the capacity is Q̄ = χḠ with χ = supi θi/ai and Ḡ = supx≥0 x g(x), which is finite exactly when g(x) = O(1/x)."
- "Since M(n) ≤ Q̄, Assumption 3 implies Assumption 2."
- "The main size bound uses capacity; the appendix also gives the weaker result when capacity fails."
- "Under the shared-dilution form, Assumption 2 holds whenever the loads have a floor ai ≥ amin > 0 and supi θi · limx→∞ g(x) < ρ, in particular whenever g vanishes at infinity."
- "The case Q̄ = 1 is the single-choice case of classical assortment models: the agent follows at most one instruction on average."
- "Appendix B records which classical choice models are instances of (2), and the sharper constants they give."
- "Assumption 3 can fail under (2) while Assumption 2 holds, for example when g decays like a power below one."

## Structural properties and file size bound

> "Each instruction incurs a setup cost, while the agent has a bounded total compliance, so the value of a file cannot keep growing with its size."
> "This section shows that the optimal file size is bounded independently of the candidate pool size."
> "Adding every instruction that has positive standalone value can produce an arbitrarily large accretion loss."
> "Without dilution, however, this policy is optimal whenever the token budget accommodates all such instructions."

Basis stated in chunk:

- "A file with nonnegative value earns at least its setup cost: R(S) ≥ 0 means κC(S) ≤ i∈S wi qi(S)."
- "each followed instruction is worth at most w̄, while the agent follows at most Q̄ instructions per session (Assumption 3)."
- "So the setup cost of a file worth keeping is at most w̄Q̄, whatever the pool holds."

Proposition 1 (File size bound):

> "Under Assumption 3, every file with R(S) ≥ 0, and in particular every optimal file S⋆, satisfies κC(S) ≤ w̄Q̄ and |S| ≤ w̄Q̄/(κcmin) = Q̄/ρ."

- "Neither bound depends on the pool size N or the budget B."
- "If B ≥ w̄Q̄/κ, the budget never binds."
- "Under (2) the capacity is Q̄ = χḠ."
- "Appendix A states the full version (Proposition A.1), a bound under Assumption 2 when capacity fails, and a load bound on optima that needs neither condition (Proposition A.5)."
- Worked calibration: "Suppose the best instruction in the pool is worth w̄/κ = 10,000 always-loaded tokens per session, and the agent follows at most χḠ = 3 instructions per session on average. Then no file worth keeping costs more than 30,000 tokens, and no optimal file has more than 3/ρ instructions, however many sessions have been summarized."
- "The bound gives the curator a token budget that does not exclude any optimal file."

## Accretion is unboundedly suboptimal

Definitions:

- "Write vi^solo = R({i}) = wi qi({i}) − κci for the standalone value of instruction i, which is wi θi g(ai) − κci under (2)."
- "The accretion file is S_N^acc = {i ∈ [N] : vi^solo > 0} and its closure is S̄_N = {i ∈ [N] : vi^solo ≥ 0}."
- "Every session adds candidates, and every candidate with positive standalone value joins the file."
- "But the file's gross value is capped at w̄χḠ while its setup cost grows with every instruction."
- "Past χḠ/ρ instructions, each addition increase[s] the setup cost by at least κcmin per session."

Corollary 1 (Accretion is unboundedly suboptimal):

> "Assume (2) with χḠ < ∞, and let S_N⋆ be optimal for the pool [N]. Every S ⊆ [N] satisfies R(S) ≤ w̄χḠ − κcmin|S|, hence R(S_N⋆) − R(S_N^acc) ≥ κcmin|S_N^acc| − w̄χḠ, which tends to infinity whenever |S_N^acc| → ∞."

- "The loss grows linearly in the size of the accretion file, at rate κcmin per instruction beyond χḠ/ρ."
- "The hypothesis |S_N^acc| → ∞ is met as soon as infinitely many candidates with positive standalone value, which the summarizer of Section 2 supplies."
- "As the pool grows, so does the number of instructions with positive standalone value."
- "Appending all of them leaves an agent that follows about χḠ of them per session while paying for every one."

## Without dilution, accretion is optimal

> "If compliance did not depend on the file, value would be additive and accretion would be optimal whenever the file fits within the token budget."
> "This is the limit aj → 0 of (2), which lies outside the model, and it isolates dilution as the cause of the loss above."

Proposition 2 (Without dilution, accretion is optimal):

> "Suppose qi(S) = qi for every S ∋ i, so that vi^solo = wi qi − κci. Then R(S) = i∈S vi^solo. If B ≥ C(S_N^acc), then S_N^acc is optimal, and the optimal files are exactly the S with S_N^acc ⊆ S ⊆ S̄_N^acc and C(S) ≤ B."

- "Without dilution, accretion is optimal whenever the token budget allows it."
- "Under monotone dilution, every optimal file contains only instructions with nonnegative standalone value."
- "At least one optimal file can be obtained by deleting instructions from the accretion file (Proposition A.2 in the appendix)."
- "The next section studies how a curator can use session feedback to identify which instructions to delete."
- "The appendix also gives a tighter size bound for files whose value cannot be increased by deleting one instruction."
- "A token budget set at this bound limits the loss when the curator underestimates the token price (Corollary A.9)."

## Learning with censored feedback — setup and deletion fragment

> "Section 3 takes the values wi and the compliances qi(S) as known. In this section, we investigate how curators can learn from session transcripts."
> "Transcripts are censored: they show what the loaded file did, not what an absent instruction would have done."

Setup (Section 4.1) as present in this chunk:

- "Each session t runs with the file St loaded. A reviewer reads the transcript. A curator edits the file."
- "The reviewer approves at most m edits per epoch of L sessions."
- Signals: "Loaded i ∈ St: relevant? followed? a harm flag, raised with probability η > 0 when following i did harm." / "Absent i ∉ St: a gap sighting with probability δi pi, where δi is the reviewer's detection rate." / "Observed gains: the gain Xi,t ∈ [−1, 1] of a followed instruction, shown only under magnitude feedback."
- "Assumption 4 (Censored feedback). In session t the curator observes the first two signals above. All draws are independent across instructions and sessions, and their law depends on the file only through qi(St). The gains ri enter no observation. Under magnitude feedback the curator also observes Xi,t for each followed i ∈ St."

Identification claims in chunk:

- "Let hi be the probability that following i does harm. The typed case is hi ∈ {0, 1}: an instruction is always helpful or always harmful."
- "The compliance qi(S) of a loaded instruction is identified."
- "The harm rate ηhi is identified, hence whether i ever harms."
- "The sign of the gain ri is identified only in the typed case."
- "The size of a gain is never identified without magnitude feedback."
- "An absent instruction is seen only through its gap sightings, which measure a rate, not a value."

Deletion (Proposition 3) fragment:

> "A natural policy deletes what the agent ignores. We prove that it is blind to value."
> "Proposition 3 (Deleting on non-compliance is value-blind). Suppose Assumption 4 holds, with a fixed file S played in every session. A deletion policy that uses only compliance data has the same law of decisions under every parameter vector with the same (p, q)."
> "Take an instance of (2) with S = {1, 2}. Instruction 1 is helpful but often ignored; instruction 2 is mostly followed but worth little or harmful. Deleting the most-ignored instruction removes instruction 1 with probability tending to one as sessions accumulate."

**Covers:** shared-dilution model subclass and its functional form; eq. (2), compliance mass/capacity, Proposition 1 size bound, Corollary 1 accretion loss, Proposition 2 no-dilution case, and Section 4 censored-feedback setup/deletion fragment as contained in this chunk
