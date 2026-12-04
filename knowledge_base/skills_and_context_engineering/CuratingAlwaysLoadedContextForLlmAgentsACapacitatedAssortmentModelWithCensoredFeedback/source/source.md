# Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback
Source: https://arxiv.org/abs/2610.11007v1
Kind: pdf
Fetched: 2026-10-19T09:01:33.182629+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                 Curating Always-Loaded Context for LLM Agents:
                                              A Capacitated Assortment Model with Censored Feedback
                                                                Zexuan Liu1       Yuning Yang2         Tiancheng Zhao3
                                                                    1 University of Illinois at Urbana-Champaign
                                                                           2 Georgia Institute of Technology
                                                                                3 Saint Louis University




arXiv:2610.11007v1 [cs.AI] 7 Oct 2026
                                                                                        Abstract
                                                 At the start of every session, LLM agents load a fixed context file, such as AGENTS.md. Each
                                             loaded token in the file is charged again in every later round of the session, and these files can
                                             degrade performance as they grow in size. However, in practice, human or automated curators
                                             usually grow these files by appending. We formulate context curation as a capacitated assortment
                                             problem. Instructions consume tokens under a finite attention capacity; adding an instruction
                                             never raises the compliance of the others, while retained instructions incur a per-session setup
                                             cost. We prove an upper bound on the optimal file size, regardless of the number of available
                                             candidate instructions, and that appending every instruction with positive standalone value
                                             can be arbitrarily worse in net value than selecting an optimal subset. A token budget also
                                             limits the loss when the token price is underestimated. We then examine what can be learned
                                             from past sessions and how this information can guide decisions to add or remove instructions.
                                             Feedback is inherently censored: the benefits and harms of loaded instructions are observable,
                                             whereas missing instructions generate feedback only when their absence causes harm. In this
                                             setting, we show that deleting instructions ignored by agents can inevitably remove helpful ones.
                                             We characterize how much evidence should be collected before adding an instruction. Besides,
                                             we bound regret when human reviewers can inspect only a limited number of edits per period.
                                             Empirical experiments further show that irrelevant rules drawn from real context files reduce
                                             language-model compliance.


                                        1    INTRODUCTION
                                        A coding agent that works on a Python package reads the package’s AGENTS.md at the start of every
                                        session. The file holds instructions such as “run pytest after every edit”, “add a CHANGELOG.md
                                        line”, “use NumPy docstrings”, “never commit to main”, and “always use conda”. The last one
                                        breaks the environment in a repository that uses uv. This example illustrates why instructions must
                                        be selected carefully: an unsuitable rule can lead the agent to make mistakes.
                                            Even instructions that cause no harm incur a setup cost in each session, regardless of their
                                        relevance to the current task. Context files can raise inference cost by a fifth or more without a
                                        matching gain in task success (Gloaguen et al., 2026), since the file remains part of the prompt
                                        throughout the session, occupying context space in every model call. As the file grows, the agent
                                        may follow its instructions less reliably. At high instruction density the more instructions the file
                                        holds, the less reliably the agent follows any one of them (Jaroslawicz et al., 2025; Harada et al.,
                                        2025). However, McMillan (2026) and Zhang et al. (2026a), studying real configuration files, observe
                                        no drop in adherence as file size grows within the small ranges they test.


                                                                                             1
     In practice the file grows by appending. Across 1,867 repositories such files more than double
over their life, and deletions become rarer as the file ages (Chakrabarti, 2026). Tools that write
the file from past sessions add to the pressure. Every session is summarized into new candidate
instructions, so the pool of candidates grows without bound while the agent’s attention does not.
     These lead to two questions. What should the file contain? And how can a human or automated
curator learn that from the transcripts of past sessions? The second is harder than it looks, because
transcripts are censored. For instructions already in the file, transcripts reveal whether the agent
complied with them and whether compliance helped or hurt. For instructions not in the file, their
value is usually invisible; it becomes observable only when a failure reveals the missing instruction.
     We answer the first question with an assortment model. Each candidate instruction is an item
with a setup cost, a probability of being relevant, and a gain when followed. The gain can be
negative as a followed instruction can harm. The agent’s limited attention is shared among all
instructions. Adding an instruction may lower the compliance of every instruction already in the
file, so the file is an assortment whose items compete for one resource. Every loaded instruction
carries a per-session setup cost. This is the fixed-cost assortment problem of operations management
(Kunnumkal and Martı́nez-de Albéniz, 2019; Feldman and Paul, 2019) with a capacity constraint
(Rusmevichientong et al., 2010; Désir et al., 2022). Two things are new: the items compete for a
shared attention that dilutes as the file grows, and the pool of items grows with time.
     We answer the second question with an observation model that models the censored feedback.
We ask four questions: what censored transcripts identify, when a deletion policy is safe, how much
corroboration to require before adding an instruction, and what a cap on human review costs.
     To our knowledge, no prior work models instruction compliance as choice under a finite attention
capacity, and no existing learning result handles censored feedback under an edit cap. Classical
assortment models optimize revenue under a fixed choice model (Talluri and van Ryzin, 2004;
Berbeglia and Joret, 2020); we instead bound the size of the optimal file under a attention-capacity
bound. Learning with one-sided feedback (Helmbold et al., 2000) and learning under a bounded
number of switches (Altschuler and Talwar, 2021) have each been studied separately. The unique
combination with a growing candidate pool and a curator who can review only a limited number of
edits has not been studied.

Contributions. (i) A model of context curation as capacitated assortment problem with a per-
session setup cost, in which compliance is diluted by a shared attention load (Section 2). (ii) A
structural characterization under finite attention capacity, including a file-size bound independent
of the number of candidate instructions and an unbounded accretion loss, which would be optimal
without attention dilution (Section 3). (iii) What censored feedback identifies: compliance and
harm identify different parameters, so deleting on non-compliance is value-blind and can remove
the better instruction (Section 4). (iv) An evidence threshold for adding an instruction, and regret
when a reviewer accepts at most m edits per period, with the edit-cap term matched above and
below (Section 4). (v) Experiments in which the optimal file size stays flat as the candidate pool
grows from 200 to 3,200 items for two models, and a simulation matching the edit-cap regret bounds
(Section 5).
    Section 2 defines the model, Section 3 gives the structural results, Section 4 develops the learning
results, and Section 5 reports the experiments. Proofs are in the appendix; Appendix A also gives the
results on token budgets. The numbered results, except those relying on the smoothness-to-bound
step in Assumption C.4, have complete formal proofs in Lean 4 (supplementary material).




                                                   2
2    MODEL
The curation workflow. An agent runs sessions. After each session a summarizer, itself a
language model, reads the transcript and extracts candidate instructions: things the agent should
have known, or mistakes it should not repeat. The candidates join a pool. A curator selects a subset
of the pool as the file that the agent loads at the start of every later session. The pool grows with
every session; the file should not.

Primitives. The pool is [N ] = {1, . . . , N }. We view it as the first N items of an endless list of
candidates, so that we can ask what happens as N grows. Every bound below holds for         P all N . The
file is a subset S ⊆ [N ]. Instruction i has a token cost ci ≥ cmin > 0, and C(S) = i∈S ci is the
cost of the file.
     Instruction i is relevant in a session with probability pi . When it is relevant and the agent follows
it, the session gains ri in expectation. The gain is negative for a harmful instruction. Write wi = pi ri
for the per-session value of always following i, and w̄ = max(0, supi wi ) < ∞, the supremum over
all candidates.
     Given the file S, the agent follows a relevant instruction i ∈ S with probability qi (S) ∈ [0, 1), its
compliance. Compliance depends on the whole file, not on N .
     Every loaded instruction is charged once per session, when the session starts and the file enters
the prompt. Later turns of the session hit the prompt cache. We call κ > 0 the token price, so the
setup cost of instruction i is κci per session and the file’s setup cost is κC(S). The per-session value
of S is its gross value minus its setup cost,
                                                                    X
                            R(S) = R0 (S) − κ C(S),        R0 (S) =     wi qi (S).                       (1)
                                                                    i∈S

The curator solves max{R(S) : S ⊆ [N ], C(S) ≤ B} for a budget B ≥ 0. The empty file is feasible
and R(∅) = 0, so an optimum S ⋆ exists and R(S ⋆ ) ≥ 0.
   An instruction with positive standalone value must be followed often enough to pay its tokens.
Call ρ = κcmin /w̄ the break-even compliance (ρ = ∞ if w̄ = 0). If R({i}) > 0, then qi ({i}) > ρ.

General compliance model. The compliance functions qi (S) are otherwise arbitrary, subject
to the following structural condition: adding instructions cannot increase the compliance of an
instruction already in the file.

Assumption 1 (Monotone dilution). qi (S ∪ T ) ≤ qi (S) for every finite S, T and every i ∈ S.

Shared-dilution subclass. The shared-dilution form is a parametric subclass of the general
compliance model. EachP instruction has an intrinsic compliance θi > 0 and an attention load ai > 0;
the file load is A(S) = j∈S aj . A known dilution curve g : [0, ∞) → (0, 1], nonincreasing with
g(0) = 1, gives the common discount
                                                     
                                  qi (S) = θi g A(S) ,     i ∈ S.                                (2)

Here θi measures how readily the agent follows an instruction, ai measures its attention load, and g
describes how attention is diluted. We require θi g(ai ) < 1 for every i. Since g is nonincreasing, (2)
satisfies monotone dilution. It also gives the ratio qi (S)/qj (S) = θi /θj , which does not depend on S,
and a single-item file has qi ({i}) = θi g(ai ), which is the compliance a curator observes when testing
an instruction on its own.

                                                     3
    Taking S = {i}, qi (S) ≤ qi ({i}) for every file that contains i: no instruction is followed more
often in company than alone. Under (2), equality is allowed when g is flat on the added-load interval;
a strict drop occurs only when g takes a smaller value.
                                                                                  P
Compliance mass and capacity. The total compliance of a file is Q(S) = i∈S qi (S): the
expected number of followed instructions when all are relevant. Its maximum over files of n items is
the compliance mass M (n) = sup{Q(S) : |S| = n}. We use two nested mass conditions. The weaker
one controls average compliance:

Assumption 2 (Bounded average compliance). lim supn→∞ M (n)/n < ρ.

    The stronger condition is a uniform capacity bound:

Assumption 3 (Attention capacity). Q(S) ≤ Q̄ for every finite S, for a constant Q̄ < ∞.

    The agent follows at most Q̄ instructions per session on average, however many it is given.
Under (2) the capacity is Q̄ = χḠ with χ = supi θi /ai and Ḡ = supx≥0 x g(x), which is finite
exactly when g(x) = O(1/x). Since M (n) ≤ Q̄, Assumption 3 implies Assumption 2. The main
size bound uses capacity; the appendix also gives the weaker result when capacity fails. Under
the shared-dilution form, Assumption 2 holds whenever the loads have a floor ai ≥ amin > 0 and
supi θi · limx→∞ g(x) < ρ, in particular whenever g vanishes at infinity. The case Q̄ = 1 is the
single-choice case of classical assortment models: the agent follows at most one instruction on
average. Appendix B records which classical choice models are instances of (2), and the sharper
constants they give. Assumption 3 can fail under (2) while Assumption 2 holds, for example when g
decays like a power below one.


3    STRUCTURAL PROPERTIES
Each instruction incurs a setup cost, while the agent has a bounded total compliance, so the value
of a file cannot keep growing with its size. This section shows that the optimal file size is bounded
independently of the candidate pool size. Adding every instruction that has positive standalone
value can produce an arbitrarily large accretion loss. Without dilution, however, this policy is
optimal whenever the token budget accommodates all such instructions. Proofs are in Appendix A.

The size bound. The bound is based on two observations.
                                                     P           A file with nonnegative value earns
at least its setup cost: R(S) ≥ 0 means κC(S) ≤ i∈S wi qi (S). And each followed instruction is
worth at most w̄, while the agent follows at most Q̄ instructions per session (Assumption 3). So the
setup cost of a file worth keeping is at most w̄Q̄, whatever the pool holds.

Proposition 1 (File size bound). Under Assumption 3, every file with R(S) ≥ 0, and in particular
every optimal file S ⋆ , satisfies

                                                                w̄ Q̄  Q̄
                           κ C(S) ≤ w̄ Q̄     and      |S| ≤          = .
                                                               κ cmin  ρ

Neither bound depends on the pool size N or the budget B. If B ≥ w̄Q̄/κ, the budget never binds.
Under (2) the capacity is Q̄ = χḠ.




                                                  4
    Appendix A states the full version (Proposition A.1), a bound under Assumption 2 when capacity
fails, and a load bound on optima that needs neither condition (Proposition A.5).
    The bound gives the curator a token budget that does not exclude any optimal file. Suppose the
best instruction in the pool is worth w̄/κ = 10,000 always-loaded tokens per session, and the agent
follows at most χḠ = 3 instructions per session on average. Then no file worth keeping costs more
than 30,000 tokens, and no optimal file has more than 3/ρ instructions, however many sessions have
been summarized.

Accretion. A curator who tests each instruction alone and appends the ones with positive
standalone value is running accretion. Write visolo = R({i}) = wi qi ({i})−κci for the standalone value
                                                                                acc = {i ∈ [N ] : v solo > 0}
of instruction i, which is wi θi g(ai ) − κci under (2). The accretion file is SN                  i
                     acc
and its closure is S N = {i ∈ [N ] : visolo ≥ 0}. Every session adds candidates, and every candidate
with positive standalone value joins the file. But the file’s gross value is capped at w̄χḠ while its
setup cost grows with every instruction. Past χḠ/ρ instructions, each addition increase the setup
cost by at least κcmin per session.
                                                                                     ⋆ be
Corollary 1 (Accretion is unboundedly suboptimal). Assume (2) with χḠ < ∞, and let SN
optimal for the pool [N ]. Every S ⊆ [N ] satisfies R(S) ≤ w̄ χḠ − κcmin |S|, hence
                                  ⋆        acc             acc
                               R(SN ) − R(SN   ) ≥ κcmin |SN   | − w̄ χḠ,
                                   acc | → ∞.
which tends to infinity whenever |SN
    The loss grows linearly in the size of the accretion file, at rate κcmin per instruction beyond χḠ/ρ.
The hypothesis |SN acc | → ∞ is met as soon as infinitely many candidates with positive standalone

value, which the summarizer of Section 2 supplies. As the pool grows, so does the number of
instructions with positive standalone value. Appending all of them leaves an agent that follows
about χḠ of them per session while paying for every one.

Without dilution. In this case, the token price alone does not make accretion suboptimal. If
compliance did not depend on the file, value would be additive and accretion would be optimal
whenever the file fits within the token budget. This is the limit aj → 0 of (2), which lies outside the
model, and it isolates dilution as the cause of the loss above.
Proposition 2 (Without dilution,Paccretion is optimal). Suppose qi (S) = qi for every S ∋ i, so that
visolo = wi qi − κci . Then R(S) = i∈S visolo . If B ≥ C(SNacc ), then S acc is optimal, and the optimal
                                                                        N
                               acc ⊆ S ⊆ S acc
files are exactly the S with SN            N   and  C(S) ≤ B.
    Without dilution, accretion is optimal whenever the token budget allows it. Under monotone
dilution, every optimal file contains only instructions with nonnegative standalone value. At least
one optimal file can be obtained by deleting instructions from the accretion file (Proposition A.2 in
the appendix). The next section studies how a curator can use session feedback to identify which
instructions to delete. The appendix also gives a tighter size bound for files whose value cannot be
increased by deleting one instruction. A token budget set at this bound limits the loss when the
curator underestimates the token price (Corollary A.9).


4    LEARNING WITH CENSORED FEEDBACK
Section 3 takes the values wi and the compliances qi (S) as known. In this section, we investigate
how curators can learn from session transcripts. Transcripts are censored: they show what the

                                                     5
loaded file did, not what an absent instruction would have done. Formal assumptions and proofs
are in Appendix C.

4.1    Setup
Each session t runs with the file St loaded. A reviewer reads the transcript. A curator edits the file.
The reviewer approves at most m edits per epoch of L sessions.
   A transcript carries three kinds of signal.

   • Loaded i ∈ St : relevant? followed? a harm flag, raised with probability η > 0 when following i
     did harm.
   • Absent i ∈
              / St : a gap sighting with probability δi pi , where δi is the reviewer’s detection rate.
   • Observed gains: the gain Xi,t ∈ [−1, 1] of a followed instruction, shown only under magnitude
     feedback.

Assumption 4 (Censored feedback). In session t the curator observes the first two signals above.
All draws are independent across instructions and sessions, and their law depends on the file only
through qi (St ). The gains ri enter no observation. Under magnitude feedback the curator also
observes Xi,t for each followed i ∈ St .

What transcripts identify. Let hi be the probability that following i does harm. The typed case
is hi ∈ {0, 1}: an instruction is always helpful or always harmful. We prove what a fixed sequence
of files identifies (Theorem C.5 in Appendix C.2). The compliance qi (S) of a loaded instruction is
identified. The harm rate ηhi is identified, hence whether i ever harms. The sign of the gain ri is
identified only in the typed case. The size of a gain is never identified without magnitude feedback.
An absent instruction is seen only through its gap sightings, which measure a rate, not a value.

4.2    Deletion
A natural policy deletes what the agent ignores. We prove that it is blind to value.

Proposition 3 (Deleting on non-compliance is value-blind). Suppose Assumption 4 holds, with a
fixed file S played in every session. A deletion policy that uses only compliance data has the same
law of decisions under every parameter vector with the same (p, q). Take an instance of (2) with
S = {1, 2}. Instruction 1 is helpful but often ignored; instruction 2 is mostly followed but worth little
or harmful. Deleting the most-ignored instruction removes instruction 1 with probability tending to
one as sessions accumulate.

    In the language of partial monitoring (Bartók et al., 2014), the compliance channel is feedback
whose law does not separate the hypotheses the curator must tell apart. Here, the compliance
observed for an instruction also depends on the other instructions in the file through dilution. The
feedback on i is qi (S), which the file S sets through dilution.

4.3    Admission
An absent instruction becomes a candidate when reviewers keep sighting its gap. A spurious
candidate, one that names no real gap, is also sighted now and then. Sightings are independent
across sessions at a fixed sighting rate: ε for a spurious candidate and π = δj pj for a real one
(Assumption C.2). The curator admits at the first session τk by which k sightings fall within a


                                                   6
Algorithm 1 ETC-m: explore-then-commit under an edit cap
Require: pool [N ], cap m, epoch length L, budget B, exploration length n0
 1: s ← min(⌊m/2⌋, ⌊B/cmax ⌋); partition [N ] into batches J1 , . . . , JJ of at most s instructions
 2: for j = 1, . . . , J do                                                                   ▷ explore
 3:     at the first session of an epoch, replace the loaded batch by Jj (at most 2s ≤ m edits)
 4:     play Jj for ⌈n0 /L⌉ epochs; record compliance and realized gains
 5: end for
 6: from the records, estimate the load âi and the value β̂i of every instruction (Appendix C.5)
                                                             P
 7: Ŝ ← arg max{R̂(S) : C(S) ≤ B} with R̂(S) = g(Â(S)) i∈S β̂i − κC(S)                      ▷ commit
 8: move from JJ to Ŝ, removals first, m edits per epoch; then play Ŝ until T



window of W sessions. Over T sessions, a spurious candidate is falsely included with probability
PFI (k) = Prε (τk ≤ T ); a real one waits Eπ τk sessions. With Ns spurious candidates, a cost cF per
false inclusion and cD > 0 per session of delay, the loss of k is L(k) = ΛF PFI (k) + cD Eπ τk with
ΛF = cF Ns . Write ΛD = cD /π for the the expected delay cost until the first sighting of a real
candidate. Let ψW = 1 − (1 − π)W −1 be the chance that two real sightings share a window. Let
x = εW and xT = εT count the spurious sightings expected per window and per horizon, and let
ω = ΛD /(ΛF εT ).

Theorem 1 (How many sightings before adding an instruction). Assumption C.2 with π, ε ∈ (0, 1],
W ≥ 2, ΛF > 0 and T ≥ 1. If

                        x < ω (2 − 1/ψW )       and       ω/ψW < 1 − xT /2 − x,

then k = 2 is the unique minimizer of L over k ≥ 1. As ψW → 1 the condition reads x < ω <
1 − xT /2 − x.

    Two sightings give the lowest expected loss whenever the price of one wait lies between the
false-inclusion costs that a third and a second sighting would prevent.

4.4    Regret under an edit cap
Sessions run t = 1, . . . , T , with epoch e(t) = ⌈t/L⌉. The file starts empty, an edit is one addition
or one removal, and each epoch has at most m edits. Every played file satisfies C(St ) ≤ B. A
policy maps the history ofP     files and observations to the next file. Its regret against the best fixed
feasible file S ⋆ is RegT = t≤T (R(S ⋆ ) − E R(St )), and ∆max = maxC(S)≤B [R(S ⋆ ) − R(S)] is the
largest per-session loss. Without magnitude feedback every policy has linear regret on some instance
(Proposition C.6), so we assume it from here on.
    We analyze ETC-m (Algorithm 1), an explore-then-commit policy satisfying the edit cap.
It tries the candidates in J = ⌈N/s⌉ batches of s = min(⌊m/2⌋, ⌊B/cmax ⌋) instructions, where
cmax = maxi ci , so that one batch can be swapped for the next within one epoch’s cap. Each batch
is played for n0 sessions; then it commits to the file with the largest estimated value. The estimator
is in Appendix C.5.
    Predicting the value of unplayed files needs tied loads (Assumption C.4): θi = λai with λ known,
and loads bounded by a known amax . Let nB be the largest number of instructions a feasible file
can hold, and pi ≥ pmin > 0.




                                                      7
Theorem 2 (ETC-m under an edit cap). Assumption 4 with magnitude feedback and compliance (2)
under tied loads; m ≥ 2, B ≥ cmax . For every n0 ≥ 8 ln(6N T )/pmin ,
                                               l s + n m
                                                        B
                          RegT ≤ ∆max L J +                  + ΛT (n0 ),
                                                    m
where the learning term ΛT (n0 ) is given in Theorem C.12.
Theorem 3 (The edit-cap term is unavoidable). Let nm = ⌊N/m⌋, T ≥ Lnm , N, m ≥ 1, B > 0.
There is a family of N instances of Assumption 4 with magnitude feedback and compliance (2).
They share c ≤ B, p, θ and a, with noiseless gains and no harm. Under instance j the optimal file
is {j}, missing j costs at least ∆ = p θ g(a) − κc > 0 per session, and ∆max ≤ ∆ + κB. Every policy
that adds at most m instructions per epoch from the empty file satisfies
                                           ∆L            ∆LN
                       max RegT (j) ≥         (nm − 1) ≥                   (N ≥ 4m).
                         j                  2             4m
    For N ≥ 4m, κB ≤ ∆ and m ≤ 2B/cmax , the edit-cap terms of the two theorems match up to a
constant factor. Both are of order (N/m)L∆.
    The learning term ΛT is of order T 2/3 (ln N T )1/3 , the rate of explore-then-commit, and is not
claimed tight (Appendix C.5). This is not the switch-budget bound of Simchi-Levi and Xu (2023),
where a global budget leaves regret linear in T . Here the cap renews each epoch, so every candidate
is eventually tried.


5    EXPERIMENTS
We use three experiments to study instruction files. The first measures how file size affects compliance
and value. The second measures compliance in responses from a published benchmark. The third
uses simulations to measure the effect of limits on file edits. Appendix D gives the detailed designs,
results, and analysis plans.

Size sweep. The first experiment tests whether a larger candidate pool requires a larger file.
The pool holds 3,200 items from real repository context files. Claude Sonnet 5.5 rewrites 2,560 of
them as instructions about the words in a response, so that an automatic checker can score each
instruction. Most of these instructions apply only to one response format, such as an email. The
other 640 items stay unchanged and have zero value in our score. The tasks are 60 ManyIFEval
writing tasks (Harada et al., 2025), ten in each of six response formats. The file is the system
prompt, and the task is the user prompt.
    We vary the pool size N ∈ {200, 800, 3200} and the file size

                       b ∈ {5, 10, 20, 40, 80, 200, 400, 800, 1600, N },      b ≤ N.

The file Sb holds the b instructions that the model receives. Pools and files are nested: each larger
pool contains the smaller pools, and each larger file contains the smaller files. Claude Haiku 4.5 and
Claude Sonnet 5.5 receive the same files and tasks, for 2,880 runs each.
     We report three quantities. The gross value R0 (Sb ) is the mean number of relevant instructions
that the model follows, minus the number of keyword matches expected by chance. The relevant
load ℓ(Sb ) adds, over the relevant instructions in the file, the compliance of each instruction when it
is loaded alone (Appendix D.1). The value subtracts a token penalty from the gross value,
                                                              ρexp
                                   Rρexp (Sb ) = R0 (Sb ) −        C(Sb ),
                                                              cmed

                                                     8
                                                   N = 200                              N = 800                             N = 3200
                                 20   haiku                                                                      30
                                                                          35




net relevant instructions/task
                                      sonnet
                                                                          30                                     25
                                 15
                                                                          25                                     20

                                                                          20
                                 10                                                                              15
                                                                          15
                                                                                                                 10
                                 5                                        10
                                                                                                                 5
                                                                          5

                                 0                                        0                                      0
                                               1                                    1
                                         10                      10   2
                                                                               10              10   2
                                                                                                        10   3
                                                                                                                      101     102         103
                                                   file size b                          file size b                         file size b


Figure 1: Gross value against file size for Claude Haiku 4.5 and Claude Sonnet 5.5. Gross value
counts relevant instructions that the model follows, after adjustment for chance keyword matches.
Each panel uses a different candidate pool. Points show means across 60 tasks. Bars show 95%
confidence intervals from a bootstrap that resamples tasks and keeps each task’s runs together. The
last point in each panel loads the entire pool.


where C(Sb ) is the token count of the file and cmed ≈ 39 tokens is the median instruction length.
Here ρexp is a normalized cost per median-length item, distinct from the theoretical break-even
compliance ρ. At ρexp = 0.1, one median-length instruction costs 0.1 units of gross value. The
measured optimum n⋆ (N ) is the size of the highest-value file among the files we test.

Size sweep: results. Large files reduce gross value in the largest pool (Figure 1). At N = 3200,
both models reach their highest gross value at b = 200, where Haiku follows 5.0 relevant instructions
and Sonnet follows 23.8. With the entire pool loaded, these values decrease to 0.6 and 4.0. The
marginal relevant compliance, the change in gross value per unit of additional relevant load, is
negative at the last step. From b = 1600 to b = 3200, it is −0.007 [−0.013, −0.002] for Haiku and
−0.037 [−0.052, −0.023] for Sonnet (95% intervals).
    The best tested file stays small as the pool grows. At ρexp = 0.1 and N = 200, 800, and 3200, the
measured optimum is 10, 5, and 10 for Haiku and 40, 20, and 40 for Sonnet. This result is consistent
with the size bound of Proposition 1, although it covers only the tested files. The accretion loss,
Rρexp (Sn⋆ ) − Rρexp (SN ), compares the best tested file with the file that loads the entire pool. From
N = 200 to N = 3200, it increases from 15.8 to 316.7 for Haiku and from 6.0 to 320.4 for Sonnet.
The loss includes both the compliance effect and the token penalty, as in Corollary 1.
    Dilution also appears instruction by instruction. At N = 3200, the relevant instructions of the
b = 40 file have a mean compliance of 0.27 for Haiku and 0.91 for Sonnet in that file. With the
entire pool loaded, both rates decrease to 0.05, as Assumption 1 predicts at high load. The score
measures instruction compliance and not the overall quality of the response.

Dilution on a published benchmark. We re-score 5,993 existing IFScale responses (Jaroslawicz
et al., 2025) from 24 model configurations. Compliance is 0.92–1.00 at ten keyword requirements
and 0.067–0.689 at 500 requirements. Appendix D.2 gives the fitted curves and the results for each
configuration.

Regret under an edit cap. The third experiment runs ETC-m (Algorithm 1) on the instances of
Theorem 3, where the optimal file is {j} and gains have no noise. We vary N ∈ {16, 32, 64, 128, 256},


                                                                                         9
                                           L = 10                          L = 20                  L = 40
                  103    ETC-m cap term (pooled over m)
                         lower bound (thm:lower)
                         upper bound (thm:etc, cap term)




cap-term regret
                  102




                  101




                  100
                            21            23               25   27   21    23       25   27   21   23       25   27
                                           N/m                             N/m                     N/m


Figure 2: Regret from the edit limit against N/m. Both axes use logarithmic scales. Each panel
uses a different epoch length L. Each point combines simulation settings with the same N/m. The
lines show the lower bound from Theorem 3 and the cap term of the upper bound from Theorem 2.
The variation across settings with the same N/m is smaller than the plotted marker.


m ∈ {2, 4, 8, 16}, and L ∈ {10, 20, 40}, which gives 60 settings (Appendix D.3). We report the cap
term of the regret: the regret from the first epoch of each test batch and from the transition to the
final file.
    At each epoch length, the log-log slope of the cap term against N/m is 1.06, with a 95% interval
of [1.03, 1.09] (Figure 2). For every setting with N ≥ 4m, the ratio of the cap term to the lower
bound is between 4.1 and 5.4, and the cap term stays below the upper bound in all 60 settings.
The edit-cap term is therefore of order (N/m)L, and the bounds of Theorems 2 and 3 differ by a
constant factor.


6                       RELATED WORK
Assortment with product costs and capacity. The nearest strand of operations management
is assortment optimization with a per-item cost (Kunnumkal and Martı́nez-de Albéniz, 2019; Feldman
and Paul, 2019) and with a cardinality or space constraint (Rusmevichientong et al., 2010; Désir
et al., 2022). Under the choice model of Appendix B the optimal assortment is revenue-ordered
(Talluri and van Ryzin, 2004); the costed and capped versions are hard, and the papers above give
relaxations, approximation schemes, and learning policies. They bound revenue under a fixed choice
model and supply algorithms. We bound the size of the optimal file under an attention capacity,
with signed gains and a growing pool, and we study structure: the size bound, accretion, and the
no-dilution converse. Hardness and approximation carry over from the cited work and are not our
subject.

Other choice models. Shared dilution (2) contains the general attraction model (Gallego et al.,
2015), in which an item’s share is its attraction over the sum of attractions plus an outside term.
Monotone dilution (Assumption 1) is what the assortment literature calls regularity, which alone
gives tight guarantees for revenue-ordered sets (Berbeglia and Joret, 2020) and places a model among
regular, random-utility, and consideration-set classes (Gallego and Iravani, 2024). In attention
models from choice theory the probability that an item is considered does not increase as the menu
grows (Lleras et al., 2017; Cattaneo et al., 2021); the assumption there is per-item, not a cap on the
sum. Multipurchase models let the total mass exceed one (Abdallah et al., 2026), as ours does, but


                                                                          10
with additive payoffs. We know of no choice model that takes a capacity on total choice probability
as a primitive.

Learning with censored feedback and edit budgets. Our observation model descends from
apple tasting (Helmbold et al., 2000), in which the label is seen only after the positive action, and
from partial monitoring (Bartók et al., 2014), which classifies such problems by their observation
map. What is new here is that the map depends on the file through dilution. Bandits with a global
switch budget have a linear regret phase when the budget is below the number of arms (Simchi-Levi
and Xu, 2023; Altschuler and Talwar, 2021); switch-efficient assortment bandits treat the switch
count as an output (Dong et al., 2020); batched and streaming bandits limit when a policy may
change or how many arms fit in memory
                                    √     (Perchet et al., 2016; He et al., 2025); apple tasting with a
switching cost has regret of order T (Cesari and Colomboni, 2026). Our cap differs from all of
these: it is a per-period cap on edits that renews, so the untried part of the pool shrinks at a fixed
rate, and the resulting edit-cap term is matched above and below.

LLM context and memory curation. Several recent systems edit files of the AGENTS.md kind
from past sessions: by probing and refining the file (Shepard and Albrecht, 2026), under an edit
budget with a token-cost pruner (Xia et al., 2026), by tracking which edit fixed or broke what (Ma
et al., 2026), by compiling trajectories into instructions behind replay gates (Qiu et al., 2026), or by
turning user corrections into enforced instructions (Zhou et al., 2026). Memory curation has also
been posed as optimization: constrained retention (Kang et al., 2026), promotion under a token
budget (Annapureddy and Thamatani, 2026), per-task budget allocation (Sharma et al., 2026),
knapsack prompt compression (Zhang et al., 2026b), value-minus-harm scores (Wu et al., 2026),
and a bandit over memory operations (Jiang et al., 2026). All use additive or submodular value,
under which appending an item with positive marginal value is safe. Empirical studies document
the growth of these files (Chakrabarti, 2026; Chatlatanagulchai et al., 2025), their per-session cost
(Gloaguen et al., 2026; Lulla et al., 2026), and the reduction in compliance as instructions accumulate
(Jaroslawicz et al., 2025; Harada et al., 2025; Vasileva, 2026), with no size effect at the sizes of real
files (McMillan, 2026; Zhang et al., 2026a). None models compliance as choice: no item competes
with the others for attention, no signal is censored outside the file, and no result bounds regret
under a review cap.


7    CONCLUSION
We model context curation as an assortment problem with token costs, attention capacity, and
censored feedback. Under our model, the optimal file size has a bound that does not depend on
the candidate pool. As the number of instructions with positive standalone value grows without
bound, appending all of them can become arbitrarily worse than optimal selection. The learning
analysis distinguishes compliance from value. Under our feedback model, compliance and harm
observations do not identify gain magnitudes. We establish conditions under which two sightings
within a time window minimize the loss from false admissions and delayed admissions. With
measured gains and additional identification assumptions, we derive a learning guarantee under
limits on file edits. The upper and lower bounds match the edit-related regret term up to constant
factors. Experiments with two language models show that large instruction files can reduce gross
value, even before the token penalty. The best tested files remain small as the candidate pool grows
under the chosen penalty. The published benchmark also shows lower average compliance at high
instruction counts. The simulations reproduce the predicted scaling of regret caused by edit limits


                                                   11
within our model. An open question is which weaker conditions permit value identification when
instructions interact in different ways. Another is whether curation based on measured task gains
improves agent performance under actual limits on file edits.


References
Abdallah, T., Braverman, A., and Gu, W. (2026). Multipurchase assortment optimization under a
 general random utility model. Operations Research.

Altschuler, J. and Talwar, K. (2021). Online learning over a finite action set with limited switching.
  Mathematics of Operations Research, 46(1):179–203.

Annapureddy, S. and Thamatani, A. P. (2026). The epistemics of agent memory: Measuring, and
 governing, the consolidation decision in long-horizon LLM agents.

Bartók, G., Foster, D. P., Pál, D., Rakhlin, A., and Szepesvári, C. (2014). Partial monitoring—
  classification, regret bounds, and algorithms. Mathematics of Operations Research, 39(4):967–997.

Berbeglia, G. and Joret, G. (2020). Assortment optimisation under a general discrete choice model:
  A tight analysis of revenue-ordered assortments. Algorithmica, 82(4):681–720.

Cattaneo, M. D., Cheung, P., Ma, X., and Masatlioglu, Y. (2021). Attention overload.

Cesari, T. and Colomboni, R. (2026). Two-action apple tasting with switching costs.

Chakrabarti, K. (2026). Why does CLAUDE.md keep growing? Catastrophic remembering in
 agentic coding. arXiv:2608.11095.

Chatlatanagulchai, W., Li, H., Kashiwa, Y., Reid, B., Thonglek, K., Leelaprute, P., Rungsawang,
 A., Manaskasemsak, B., Adams, B., Hassan, A. E., and Iida, H. (2025). Agent READMEs: An
 empirical study of context files for agentic coding.

Désir, A., Goyal, V., and Zhang, J. (2022). Technical note—capacitated assortment optimization:
  Hardness and approximation. Operations Research, 70(2):893–904.

Dong, K., Li, Y., Zhang, Q., and Zhou, Y. (2020). Multinomial logit bandit with low switching
 cost. In Proceedings of the 37th International Conference on Machine Learning, volume 119 of
 Proceedings of Machine Learning Research, pages 2607–2615.

Feldman, J. B. and Paul, A. (2019). Relating the approximability of the fixed cost and space
  constrained assortment problems. Production and Operations Management.

Gallego, G. and Iravani, F. (2024). Axioms of rationality for discrete choice models. SSRN.

Gallego, G., Ratliff, R., and Shebalov, S. (2015). A general attraction model and sales-based
 linear program for network revenue management under customer choice. Operations Research,
 63(1):212–232.

Galster, M., Mohsenimofidi, S., Böhme, L., Lulla, J. L., Abubakar, M. A., Treude, C., and Baltes, S.
 (2026). A dataset of agentic AI coding tool configurations.

Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., and Vechev, M. (2026). Evaluating
  AGENTS.md: Are repository-level context files helpful for coding agents? arXiv:2602.11988.

                                                 12
Harada, K., Yamazaki, Y., Taniguchi, M., Marrese-Taylor, E., Kojima, T., Iwasawa, Y., and Matsuo,
 Y. (2025). When instructions multiply: Measuring and estimating LLM capabilities of multiple
  instructions following. In Findings of the Association for Computational Linguistics: EMNLP
 2025, pages 16506–16526.

He, Y., Ye, Z., and Zhang, C. (2025). Understanding memory-regret trade-off for streaming
  stochastic multi-armed bandits. In Proceedings of the ACM-SIAM Symposium on Discrete
 Algorithms (SODA).

Helmbold, D. P., Littlestone, N., and Long, P. M. (2000). Apple tasting. Information and
 Computation.

Jaroslawicz, D., Whiting, B., Shah, P., and Maamari, K. (2025). How many instructions can LLMs
  follow at once? arXiv:2507.11538.

Jiang, E. H., Zhang, Z., Wu, Y., Li, L., Liu, D., Liang, X., Sun, R., Li, Y., Sun, E., Luo, H., Kang,
  Z., Caliskan, A., Chang, K.-W., and Wu, Y. N. (2026). Memory as a controlled process: Learned
  adaptive memory management for LLM agents. arXiv:2607.13591.

Kang, Q., Liu, M., Kai, S., Liang, K., Zhong, T., and Yuan, M. (2026). Learning what to remember:
 Observability-safe memory retention via constrained optimization for long-horizon language
 agents.

Kunnumkal, S. and Martı́nez-de Albéniz, V. (2019). Tractable approximations for assortment
 planning with product costs. Operations Research.

Lleras, J. S., Masatlioglu, Y., Nakajima, D., and Ozbay, E. Y. (2017). When more is less: Limited
  consideration. Journal of Economic Theory, 170:70–85.

Lulla, J. L., Mohsenimofidi, S., Galster, M., Zhang, J. M., Baltes, S., and Treude, C. (2026). On
  the impact of AGENTS.md files on the efficiency of AI coding agents.

Ma, X., Liu, H., Li, Y., Zhu, J., Wang, Z., Chen, Y., and Tang, X. (2026). SEPO: Evidence-grounded
 prompt optimization via structural editing.

McMillan, D. (2026). Instruction adherence in coding agent configuration files: A factorial study of
 four file-structure variables. arXiv:2605.10039.

Perchet, V., Rigollet, P., Chassang, S., and Snowberg, E. (2016). Batched bandit problems. The
  Annals of Statistics, 44(2).

Pyatkin, V., Malik, S., Graf, V., Ivison, H., Huang, S., Dasigi, P., Lambert, N., and Hajishirzi, H.
 (2025). Generalizing verifiable instruction following.

Qiu, L., Gao, Z., Chen, J., et al. (2026). AutoRefine: Compiling trajectories into validated typed
  agent artifacts.

Rusmevichientong, P., Shen, Z.-J. M., and Shmoys, D. B. (2010). Dynamic assortment optimization
 with a multinomial logit choice model and capacity constraint. Operations Research, 58(6):1666–
 1680.

Sharma, S., Pandey, N. P., Gungor, O., and Rosing, T. (2026). LIMBO: Lifelong inference-time
  memory and budget optimization for LLM agents.

                                                 13
Shepard, A. and Albrecht, J. (2026). Probe-and-refine tuning of repository guidance for coding
  agents.

Simchi-Levi, D. and Xu, Y. (2023). Phase transitions in bandits with switching constraints.
  Management Science, 69(12):7182–7201.

Talluri, K. and van Ryzin, G. (2004). Revenue management under a general discrete choice model
  of consumer behavior. Management Science, 50(1):15–33.

Vasileva, M. I. (2026). Large language models can follow instructions, but not many at once: Phase
  transitions in compositional constraint satisfaction.

Wu, B., Ding, Z., Huang, J., and Zhao, Y. (2026). Forget to improve: On-device LLM-Agent
 continual learning via budget-curated memory. arXiv:2606.25115.

Xia, P., Han, R., Wang, Z., et al. (2026). RRSI: Regularized recursive self-improvement of agent
  harnesses.

Zhang, X., Wang, G., Cui, Y., Qiu, W., Li, Z., Zhu, B., and He, P. (2026a). Guardrails beat
  guidance: A large-scale study of rules, skills, and persistent configuration for coding agents.
  arXiv:2604.11088.

Zhang, Z., Cui, S., Zhang, H., and Wang, X. (2026b). PC-SubMax: Efficient prompt compression
  via regularized submodular maximization.

Zhou, J., Lu, T., Mishra, S., Brahma, S., Basu, S., Luan, Y., Zhou, D., and Hou, L. (2023).
  Instruction-following evaluation for large language models.

Zhou, Y., Guo, K., Zhuang, H., et al. (2026). Getting better at working with you: Compiling user
  corrections into runtime enforcement for coding agents.




                                               14
A     PROOFS AND FURTHER RESULTS FOR SECTION 3
                                        P
Throughout this appendix Θ(S) =           i∈S θi , θ̄ = supi θi , amin = inf i ai , g(∞) = limx→∞ g(x),
                       −1
and for y ∈ (0, 1], g (y) = sup{x ≥ 0 : g(x) ≥ y}, which is finite iff y > g(∞). Under (2),
Q(S) = Θ(S) g(A(S)). Section A.1 proves the results of Section 3. Section A.2 shows that optimal
files lie inside the accretion closure. Section A.3 gives the size bound under Assumption 2 when
capacity fails, and a load bound that needs neither mass condition. Section A.4 sharpens the bound
on files that no single deletion improves and shows that a cap at the sharpened bound insures
against an underestimated token price.

A.1    Proofs for Section 3
Proposition A.1 (File size bound, full version). Assume (2) with χḠP< ∞. (i) Every S satisfies
R(S) ≤ w̄ Θ(S) g(A(S)) − κC(S) ≤ w̄ χḠ − κC(S), where Θ(S) = i∈S θi . (ii) Every S with
R(S) ≥ 0 satisfies κC(S) ≤ w̄ χḠ and |S| ≤ χḠ/ρ. (iii) If B ≥ w̄χḠ/κ, the token budget never
binds: the capped optima are exactly the uncapped optima. (iv) Every optimum S ⋆ has R(S ⋆ ) ≥ 0,
so (ii) applies to it for every N and every B. (v) In the single-choice case χḠ = 1, every S with
R(S) ≥ 0 has C(S) ≤ w̄/κ and |S| ≤ 1/ρ. The proof uses (2) only through Assumption 3 with
Q̄ = χḠ; Proposition 1 is (ii)-(iv) so stated.
Proof of Propositions 1 and A.1. (i) Since wi ≤ w̄, qi (S) ≥ 0 and w̄ ≥ 0, R0 (S) ≤ w̄ Q(S) =
w̄ Θ(S) g(A(S)). As θi ≤ χai for every i, Θ(S) ≤ χA(S), so Θ(S) g(A(S)) ≤ χ A(S) g(A(S)) ≤ χḠ.
(ii) R(S) ≥ 0 and (i) give κC(S) ≤ w̄χḠ, and C(S) ≥ cmin |S| gives |S| ≤ w̄χḠ/(κcmin ) = χḠ/ρ.
(If w̄ = 0 then R(S) = −κC(S) ≥ 0 forces S = ∅, and χḠ/ρ = 0.) (iii) Let S∞ be an uncapped
optimum. It has R(S∞ ) ≥ R(∅) = 0, so C(S∞ ) ≤ w̄χḠ/κ ≤ B by (ii): S∞ is feasible under the
cap, hence a capped optimum. Conversely a capped optimum S has R(S) ≥ R(S∞ ), so it is an
uncapped optimum. (iv) ∅ is feasible for every B ≥ 0 and R(∅) = 0; the constants w̄, χ and Ḡ are
taken over all candidates. (v) Put χḠ = 1 in (ii).

Proof of Corollary 1. Proposition A.1(i) with C(S) ≥ cmin |S| gives the bound on R(S). Apply it
to S = SNacc and use R(S ⋆ ) ≥ 0 (Proposition A.1(iv)).
                        N

    The hypothesis |SNacc | → ∞ is consistent with (2) and χḠ < ∞: any pool with infinitely many

candidates satisfying wi θi g(ai ) > κci has it, for example identical candidates with θi = ai = 1 and
wi g(1) > κci .

Proof of Proposition 2. Additivity is immediate from qi (S) = qi . As visolo > 0 exactly on SNacc and

visolo ≤ 0 off it, R(S) ≤ i∈S∩S acc visolo ≤ R(SN
                                                acc ), with equality iff S acc ⊆ S and v solo = 0 on
                         P
                                  N                                       N              i
                       acc
     acc , that is S ⊆ S      acc                          acc
S \ SN                   N ; SN is feasible because B ≥ C(SN ).

    The budget condition is needed: with g = (1, 1), c = (1, 1) and B = 1 the optima are the two
                                  acc .
singletons, and neither contains SN

A.2    Optimal files lie inside the accretion closure
Under monotone dilution accretion keeps too much but never too little: an instruction with wi ≤ 0
is in no optimal file, and one with negative standalone value never appear in optimal file. The
statement and its proof hold for any positive price in place of κ and for any budget.
Proposition A.2 (Optimal files lie inside the accretion closure). Under Assumption 1, with wi of
                                                             acc
any sign, every optimal S ⋆ satisfies S ⋆ ⊆ {i : wi > 0} ∩ S N , and S ⋆ ∩ SN
                                                                            acc is also optimal.



                                                  15
Proof. Let P = {i : wi > 0}; subsets of feasible files are feasible. Two inequalities hold for
every
P      S under Assumption 1. (L1)         P R(S ∩ P ) ≥ R(S) + κC(S \ P ): indeed R(S ∩ P ) − R(S) =
   j∈S∩P w j [q j (S ∩ P ) −   q j (S)] −  j∈S\P wj qj (S) + κC(S \ P ); the first sum is ≥ 0 by monotone
dilution and wj > 0, the second is ≤ 0 because wj ≤ 0. (L2) If P       wj ≥ 0 for all j ∈ S and i ∈ S, then
                          solo
R(S)−R(S \{i}) ≤ vi : indeed R(S)−R(S \{i}) = wi qi (S)+ j∈S\{i} wj [qj (S)−qj (S \{i})]−κci ;
each bracket is ≤ 0 and wi qi (S) ≤ wi qi ({i}). Now let S ⋆ be optimal. If S ⋆ ̸⊆ P , then C(S ⋆ \ P ) > 0
and (L1) gives R(S ⋆ ∩ P ) > R(S ⋆ ), a contradiction; so S ⋆ ⊆ P . If some i ∈ S ⋆ had visolo < 0, (L2)
                                                    acc
would give R(S ⋆ \ {i}) > R(S ⋆ ); so S ⋆ ⊆ S N . Finally remove the items with visolo = 0 from S ⋆ one
at a time; each intermediate set S ′ satisfies S ′ ⊆ P , so (L2) gives R(S ′ \ {i}) ≥ R(S ′ ), the value
never drops, and the last set is S ⋆ ∩ SN     acc .


    Assumption 1 cannot be weakened to qi (S) ≤ qi ({i}): take candidates 1, 2, 3 with w = (1, 10, 10),
ci = 1, κ = 1 and B = 3, q1 = 0.1 in every file, and q2 = q3 = 0.9 in every file except {2, 3}, where
both are 0.1. Then g1 = −0.9, yet the unique optimum is {1, 2, 3} with R = 15.1: adding instruction
1 raises the compliance of 2 and 3.

A.3     Size bounds without capacity
Proposition 1 uses (2) only through the capacity Q̄ = χḠ. When Ḡ = ∞, for example when g
decays like a power below one, two bounds remain. The first uses only Assumption 2 and does not
require the shared-dilution parameterization. Let N = {n ≥ 0 : κcmin n ≤ w̄M (n)} be the sizes at
which the compliance mass can still pay for the file, and M ∗ (n) = maxk≤n M (k).

Proposition A.3 (File size bound under bounded-average compliance). (i) Every S satisfies
R(S) ≤ w̄M (|S|) − κC(S). (ii) If R(S) ≥ 0, then κC(S) ≤ w̄M (|S|) and |S| ∈ N . (iii) Under
Assumption 2, N is finite. With n̄ = max N , every S with R(S) ≥ 0 has |S| ≤ n̄ and C(S) ≤
w̄M ∗ (n̄)/κ, and a cap B ≥ w̄M ∗ (n̄)/κ never binds. (iv) Every optimal S ⋆ has R(S ⋆ ) ≥ 0, so (ii)
and (iii) apply to it, with bounds that depend on neither N nor B.

Proof. (i) Since wi ≤ w̄, qi (S) ≥ 0 and w̄ ≥ 0, R0 (S) ≤ w̄ Q(S) ≤ w̄M (|S|). (ii) Combine R(S) ≥ 0
with (i) and C(S) ≥ cmin |S|. (iii) If w̄ = 0, then N = {0}. Otherwise Assumption 2 gives
M (n) < ρ n, that is n ∈ / N , for all large n. Then κC(S) ≤ w̄M (|S|) ≤ w̄M ∗ (n̄). The cap never
binds by the argument of Proposition A.1(iii), with w̄M ∗ (n̄) in place of w̄χḠ. (iv) ∅ is feasible and
R(∅) = 0; w̄ and M are taken over all candidates.

Lemma A.4. Under Assumption 1, M (n + 1)/(n + 1) ≤ M (n)/n for n ≥ 1. Hence Assumption 2
holds iff M (n1 ) < ρ n1 for some n1 ≥ 1, and N is an initial segment of N.

Proof. Fix S ′ with |S ′ | = n + 1 and let j ∈ S ′ minimize qj (S ′ ). Removing the smallest of n + 1
terms keeps
        P at least a share     n/(nP+ 1) of the sum, and Assumption          1 gives qi (S ′ \ {j}) ≥ qi (S ′ ), so
M (n) ≥ i∈S ′ \{j} qi (S ′ \ {j}) ≥ i∈S ′ \{j} qi (S ′ ) ≥ n+1
                                                            n              ′                                      ′
                                                               P
                                                                i∈S ′ qi (S ). Take the supremum over S .
A nonincreasing sequence has limit superior equal to its infimum, which is below ρ iff some term is.
For n ≥ 1, n ∈ N iff M (n)/n ≥ ρ, which is preserved as n decreases, and 0 ∈ N .

Remarks. Without Assumption 1, N need not be an interval (Lemma A.4 needs the assumption),
which is why n̄ is defined as a maximum: take identical candidates with wi = ci = 1, κ = 0.5,
and qi (S) = 0.1 if |S| ≤ 2, 1 if |S| = 3, and 0 if |S| ≥ 4; then N = {0, 3} and R(S) = 1.5 for
|S| = 3. The strict inequality in Assumption 2 cannot be relaxed: for identical instructions with
q(n) = ρ + (1 − ρ)/n2 and 0 < ρ < 1, Assumption 1 holds, M (n)/n → ρ, every instruction is in SN
                                                                                               acc ,

and R(S) = w̄(1 − ρ)/|S|, so R(SN  acc ) → 0 while R(S ⋆ ) = w̄(1 − ρ) for B ≥ c
                                                      N                          min .


                                                       16
Examples. Table 1 takes identical instructions (wi = w̄ > 0, ci = cmin ) whose compliance q(n)
in a file of n is nonincreasing. Then Assumption 1 holds, M (n) = nq(n), R(S) = w̄ [M (n) − ρ n]
for |S| = n, and n̄ = max{n : q(n) ≥ ρ} (0 if q(1) < ρ). When M is bounded, the cost bound
w̄ supn M (n)/κ is linear in w̄/κ. Under power dilution (0 < β < 1), n̄ grows like (w̄/κ)1/β and, for
α > ρ, blows up as β ↓ 0, the no-dilution limit.

Table 1: Identical instructions with compliance q(n) in a file of n, where 0 < α ≤ 1, b, u > 0,
0 < β < 1, u = v/v0 and ⌊y⌋+ = max(0, ⌊y⌋). Assumption 2 holds in the first three rows for every
ρ, and in the last iff α < ρ. The n̄ column assumes w̄ > 0; if w̄ = 0, then N = {0} and n̄ = 0.
                         Dilution         q(n)   M (n) n̄
                                            u
                         Single choice    1+nu   < 1      ⌊1/ρ − 1/u⌋+
                         Exponential      αe−bn ≤ beα
                                                          ⌊ln(α/ρ)/b⌋+
                         Power (β < 1) αn    −β  αn1−β    ⌊(α/ρ)1/β ⌋
                         None             α      αn       ∞ if α ≥ ρ, else 0

    If the budget does not bind, the optimal size maximizes M (n) − ρ n, whichp    is unimodal in each
row, so it is ⌊n∗ ⌋ or ⌈n∗ ⌉ for the continuous maximizer n∗ , clipped at 0: n∗ = ( u/ρ − 1)/u (single
choice), (1 − W0 (eρ/α))/b with W0 the principal Lambert branch (exponential), ((1 − β)α/ρ)1/β
(power), and ∞ if α > ρ (none). In the power row the optimal size is therefore about a fraction
n∗ /n̄ ≈ (1 − β)1/β < 1/e of n̄ as ρ → 0. Power dilution with β ≥ 1 is excluded from the table: then
M (n) = αn1−β is nonincreasing for n ≥ 1, so the optimal size is 1 if α > ρ, 0 if α < ρ, and both 0
and 1 are optimal if α = ρ.
    The second bound applies to optima only and uses the form (2) without capacity or bounded
average compliance: every instruction in an optimal file is followed often enough to cover its setup
cost at the file’s attention load, which bounds the load.

Proposition A.5 (Load bound on optima). Assume (2) with w̄ > 0 and θ̄ < ∞, and let S ⋆ be a
nonempty optimum under any budget. Then wi > 0 on S ⋆ , κci ≤ wi θi g(A(S ⋆ )) for every i ∈ S ⋆ ,
and g(A(S ⋆ )) ≥ ρ/θ̄. Hence, if ρ/θ̄ > 1 the only optimum is ∅; and if g(∞) < ρ/θ̄ ≤ 1 then
A(S ⋆ ) ≤ g −1 (ρ/θ̄) < ∞ and, when amin > 0, |S ⋆ | ≤ g −1 (ρ/θ̄)/amin .

Proof. By Assumption 1, wi > 0 on S ⋆ by Proposition A.2.                             ⋆             ⋆
                                                                       P Fix i ∈ S ; ⋆the file S⋆ \ {i} is
                                                           ⋆
feasible. By Assumption 1 and wl > 0 for l ̸= i, R(S \ {i}) ≥ l∈S ⋆ \{i} wl ql (S ) − κC(S ) + κci =
R(S ⋆ ) − wi qi (S ⋆ ) + κci , and optimality gives wi qi (S ⋆ ) ≥ κci , that is κci ≤ wi θi g(A(S ⋆ )). Since
wi ≤ w̄, θi ≤ θ̄ and ci ≥ cmin , g(A(S ⋆ )) ≥ κcmin /(w̄θ̄) = ρ/θ̄. As g ≤ 1, this is impossible when
ρ/θ̄ > 1. When g(∞) < ρ/θ̄ ≤ 1, A(S ⋆ ) belongs to {x : g(x) ≥ ρ/θ̄}, whose supremum g −1 (ρ/θ̄) is
finite; and |S ⋆ | amin ≤ A(S ⋆ ).

A.4     Sharpened size bound and cap insurance
Proposition 1 bounds every file with R(S) ≥ 0. Files that no single deletion improves obey a
sharper bound, because the deletion conditions bound the total setup cost by the file’s own gross
value. Throughout this subsection (2) holds. For a price µ ≥ 0 let Rµ (S) = R0 (S) − µC(S), so
R = Rκ , and let Rµ⋆ = maxS⊆[N ] Rµ (S) be the uncapped optimum at price µ. A nonempty file S
is deletion-stable at µ if Rµ (S \ {i}) ≤ Rµ (S) for every i ∈ S. Every nonempty optimum under
any budget is deletion-stable at κ, since deleting an item keeps the file feasible, and so is every
nonempty file returned by a local search with deletion moves.



                                                     17
  For a nonempty S write A = A(S), W (S) = i∈S wi θi , ϕ = R0 (S) = g(A) W (S), aSmax =
                                               P
maxi∈S ai , and
                                 1 1          1    
                        ei (S) =            −         ≥ 0,
                                 θi g(A) g(A − ai )
                                 X
                        E(S) =      θi ei (S),
                                       i∈S
                             Xg (S) = Θ(S) g(A − aSmax ) 1 − g(A)E(S) .
                                                                    

The quantity ei (S) is nonnegative because g is nonincreasing and ai > 0. Let X̄g = sup Xg (S) over
nonempty finite S with wi > 0 on S (X̄g = 0 if there is no such S), and ag = w̄X̄g .

Lemma A.6 (Single deletion). For nonempty S and i ∈ S, R0 (S) − R0 (S \ {i}) = θi g(A − ai ) [wi −
ϕ ei (S)].

Proof. R0 (S) − R0 (S \ {i}) = g(A)W (S) − g(A − ai )(W (S) − wi θi ) = wi θi g(A − ai ) − W (S)[g(A −
ai ) − g(A)]. By the definition of ei , g(A − ai ) − g(A) = θi ei (S) g(A) g(A − ai ), so the last term is
ϕ θi ei (S) g(A − ai ).

Proposition A.7 (Sharpened size bound). Assume (2), let wi be of any sign, and let S be deletion-
stable at µ > 0. (i) wi > ϕ ei (S) for every i ∈ S, and W (S) [1 − g(A)E(S)] > 0. If g(A)E(S) < 1,
in particular if |S| = 1, then ϕ > 0 and wi > 0 on S. (ii) If ϕ > 0, then wi > 0 on S and

                                g(A − aSmax )              
                 µ C(S) ≤ ϕ ·                   1 − g(A)E(S) ≤ ϕ,        so Rµ (S) ≥ 0.
                                   g(A)

(iii) If ϕ > 0, then µ C(S) ≤ w̄ Xg (S) ≤ ag , and Xg (S) ≤ Q(S); under χḠ < ∞, ag ≤ w̄χḠ. Hence
every optimum at any price µ > 0 under any budget has µ C(S ⋆ ) ≤ ag , and a cap B ≥ ag /κ never
binds: its optima are exactly the uncapped optima.

Proof. (i) Stability at µ and Lemma A.6 give θi g(A−ai ) [wi −ϕei (S)] ≥ µci > 0, and θi g(A−ai ) > 0,
so wi > ϕei (S). Multiply by θi and sum over S: W (S) > ϕE(S) = g(A)W (S)E(S), that is
W (S)[1 − g(A)E(S)] > 0. If 1 − g(A)E(S) > 0 then W (S) > 0, so ϕ = g(A)W (S) > 0 and
wi > ϕei (S) ≥ 0. For S = {i}, E(S) = 1/g(ai ) − 1 and g(A)E(S) = 1 − g(ai ) < 1. (ii) If ϕ > 0
then W (S) > 0, so 1 − g(A)E(S) > 0 by (i), and then wi > ϕei (S) ≥ 0. Sum the stability
inequalities over S, using g(A − ai ) ≤ g(A − aSmax                    S
                                                 P ) (as A − ai ≥ A − amax and g Sis nonincreasing) and
                                           S
the positive brackets: µC(S) ≤ g(A − amax ) i∈S θi [wi − ϕei (S)] = g(A − amax )[W (S) − ϕE(S)],
and W (S) = ϕ/g(A) gives the first bound. For the second, every term of E(S) is nonnegative,
so E(S) ≥ 1/g(A) − 1/g(A − aSmax ), hence 1 − g(A)E(S) ≤ g(A)/g(A − aSmax ) and the first
bound is at most ϕ. (iii) W (S) ≤ w̄ Θ(S) since wi ≤ w̄, θi > 0 and w̄ ≥ 0. Insert this in
µC(S) ≤ g(A − aSmax )[W (S) − ϕE(S)] = g(A − aSmax ) W (S) [1 − g(A)E(S)], where the bracket is
positive by (ii), to get µC(S) ≤ w̄Xg (S); by (ii) wi > 0 on S, so Xg (S) ≤ X̄g . The inequality
g(A − aSmax )[1 − g(A)E(S)] ≤ g(A) of (ii) gives Xg (S) ≤ Θ(S)g(A) = Q(S), and Q(S) ≤ χḠ as in
Proposition A.1(i). For the consequences, a nonempty optimum S ⋆ at price µ is deletion-stable at
µ and has wi > 0 on S ⋆ by Proposition A.2 at price µ, so ϕ > 0 and (iii) gives µC(S ⋆ ) ≤ ag ; the
empty optimum has cost 0. The cap never binds by the argument of Proposition A.1(iii), with ag in
place of w̄χḠ.

   The case split in (i) is needed. Take g(x) = e−x , two identical instructions with θi = ai = 1,
wi = −1, ci = 1, and µ = 0.01. Then Rµ ({1, 2}) = −2e−2 − 0.02 ≈ −0.291 exceeds Rµ ({1}) =
−e−1 − 0.01 ≈ −0.378, so {1, 2} is deletion-stable with ϕ < 0, both wi < 0 and Rµ < 0; here


                                                   18
g(A)E(S) = 2(1 − e−1 ) > 1. Deleting a harmful instruction un-dilutes the other harmful instruction.
Optima are unaffected, since they have ϕ > 0. Under the model of Appendix B, g(A)E(S) =
Q(S) < 1 for every file, so the sign conclusions of (i) hold for every deletion-stable file, and Xg (S)
has the explicit form of Appendix B; a closed form of X̄g for a general g is open, and the bound
ag ≤ w̄χḠ is what we use.
    A cap also protects a curator who misestimates the token price. One who treats tokens as free,
as an appending tool does, can lose without bound; a cap at ag /κ bounds that loss by ag , and when
the price is overestimated the cap never binds, so it adds no loss of its own. The cap must be set by
whoever estimates the token price more accurately than the curator; set with the curator’s own
underestimate it protects nothing.
Lemma A.8 (Envelope bound). Assume (2). For 0 < κ ≤ µ, Rκ⋆ − Rµ⋆ ≤ ag ln(µ/κ).
Proof. For 0 < µ1 ≤ µ2 let S1 be an uncapped optimum at µ1 . Then Rµ⋆ 1 = Rµ2 (S1 ) + (µ2 −
µ1 )C(S1 ) ≤ Rµ⋆ 2 + (µ2 − µ1 )ag /µ1 , because µ1 C(S1 ) ≤ ag by Proposition A.7 applied at price µ1
(S1 is an optimum at µ1 , or empty). Fix n ≥ 1 andPput µj = κ(µ/κ)j/n for j = 0, . . . , n. Summing
the one-step bound over the n steps, Rκ⋆ − Rµ⋆ ≤ ag j<n (µj+1 /µj − 1) = ag n ((µ/κ)1/n − 1), which
tends to ag ln(µ/κ) as n → ∞.

Corollary A.9 (A cap insures against an underestimated token price). Assume (2). Let the
curator solve max{R0 (S) − κ̂C(S) : S ⊆ [N ], C(S) ≤ B} exactly with an estimate κ̂ ≥ 0 of the
true price κ > 0, and call Rκ⋆ − R(S) its loss. (i) If κ̂ ≤ κ and B ≥ ag /κ, the loss is at most
(κ − κ̂) min(B, ag /κ̂), with ag /0 = ∞; at B = ag /κ this is at most ag (1 − κ̂/κ) ≤ ag . (ii) If κ̂ ≥ κ
and B ≥ ag /κ, the cap is slack (C(S) ≤ ag /κ̂, and S is an uncapped optimum at κ̂), and the
loss is at most min{ag ln(κ̂/κ), Rκ⋆ }. (iii) Without a cap and with 0 < κ̂ ≤ κ, the loss is at most
ag (κ/κ̂ − 1).
Proof. Let S be the curator’s file, an optimum of the capped problem at price κ̂, and Sκ an uncapped
optimum at κ. When κ̂ > 0 and S ̸= ∅, S is deletion-stable at κ̂ with wi > 0 on S (Proposition A.2
at price κ̂), so κ̂C(S) ≤ ag by Proposition A.7(iii); the same holds for S = ∅. For every file S ′ ,

                    R(S ′ ) − R(S) = [Rκ̂ (S ′ ) − Rκ̂ (S)] + (κ − κ̂)(C(S) − C(S ′ )).               (3)

(i) C(Sκ ) ≤ ag /κ ≤ B by Proposition A.7, so Sκ is feasible for the curator and Rκ̂ (Sκ ) ≤ Rκ̂ (S).
With S ′ = Sκ and κ̂ ≤ κ, (3) gives Rκ⋆ − R(S) ≤ (κ − κ̂)C(S). Now C(S) ≤ B, and if κ̂ > 0 then
C(S) ≤ ag /κ̂; hence C(S) ≤ min(B, ag /κ̂). At B = ag /κ the bound is (κ − κ̂)ag /κ = ag (1 − κ̂/κ).
(ii) C(S) ≤ ag /κ̂. An uncapped optimum Sκ̂ at κ̂ has C(Sκ̂ ) ≤ ag /κ̂ ≤ ag /κ ≤ B, so it is feasible
for the curator and Rκ̂ (Sκ̂ ) ≤ Rκ̂ (S): S is an uncapped optimum at κ̂, that is Rκ̂ (S) = Rκ̂⋆ . Since
κ̂ ≥ κ, R(S) = Rκ̂ (S) + (κ̂ − κ)C(S) ≥ Rκ̂⋆ ≥ Rκ̂ (∅) = 0, so the loss is at most Rκ⋆ , and it is at most
Rκ⋆ − Rκ̂⋆ ≤ ag ln(κ̂/κ) by Lemma A.8. (iii) Without a cap, Sκ is feasible, and (3) with S ′ = Sκ gives
Rκ⋆ − R(S) ≤ (κ − κ̂)C(S) ≤ (κ − κ̂)ag /κ̂ = ag (κ/κ̂ − 1).

    Under the model of Appendix B the bound in (iii) is attained for every κ̂, so the uncapped loss
is unbounded as κ̂ → 0; whether it is attained for a general g is open.


B     THE MULTINOMIAL LOGIT CASE
The multinomial logit model is shared dilution with g(x) = 1/(1 + x) and θi = ai = ui = vi /v0 .
Assumption 1′ (Multinomial logit). Instruction i has weightPvi > 0, the agent’s default behaviour
has weight v0 > 0, and qi (S) = vi /(v0 + V (S)) with V (S) = i∈S vi .

                                                    19
                  P
     Write U (S) = i∈S ui and D(S) = 1+U (S), so that qi (S) = ui /D(S) and Q(S) = U (S)/D(S) =
1 − 1/D(S) < 1. Every instance satisfies the requirement θi g(ai ) = ui /(1 + ui ) < 1 of Section 2. Here
χ = 1 and Ḡ = supx x/(1+x) = 1, so the capacity is Q̄ = 1: the agent follows at most one instruction
per session on average, which is the single-choice case ofP  Proposition A.1(v). The quantities of
Appendix A.4 read, with umax = maxi∈S ui : W (S) =             i∈S wi ui , ϕ = R0 (S) = W (S)/D(S),
ei (S) = 1, E(S) = U (S), g(A)E(S) = Q(S) < 1, and

                                         ui (wi − ϕ)                        U (S)
               R0 (S) − R0 (S \ {i}) =               ,    Xg (S) =                       .
                                         D(S) − ui                   D(S) (D(S) − umax )

Since g(A)E(S) < 1 for every file, Proposition A.7(i) gives wi > ϕ > 0 on every deletion-stable file,
and Proposition A.7(ii) reads µC(S) ≤ ϕ/(D(S) − umax ).
   The capped problem is capacitated multinomial logit assortment with product costs (Kunnumkal
and Martı́nez-de Albéniz, 2019), NP-hard in general (Désir et al., 2022).


C     PROOFS AND FURTHER RESULTS FOR SECTION 4
Section C.1 states the latent-variable model behind Assumption 4 and the tied-loads condition.
Section C.2 states and proves Theorem C.5. Section C.3 proves Proposition 3 and gives the result
on magnitude feedback. Section C.4 proves Theorem 1. Section C.5 gives the estimator of ETC-m,
its error bound, the full regret bound with its tuned form, and the proofs of Theorems 2 and 3.

C.1    Formal assumptions
Assumption C.1 (Observations). The parameters are ϖ = (p, q, h, r+ , r− , η, δ): relevance pi ∈ [0, 1];
a compliance function q on pairs (S, i) with i ∈ S, with values in [0, 1]; harm probability hi ∈ [0, 1];
gain ri+ ≥ 0 given a helpful outcome and loss ri− ≥ 0 given a harmful one, so ri = (1 − hi )ri+ − hi ri− ;
harm-flag rate η ∈ (0, 1]; gap-detection rates δi ∈ (0, 1]. A design is a fixed sequence of files (St )t≥1 .
In session t each item i has independent latent draws ξi,t ∼ Bern(pi ) (relevance), Fi,t ∼ Bern(qi (St ))
(compliance), ζi,t ∼ Bern(hi ) (harmful outcome), ϑi,t ∼ Bern(η) (flag) and γi,t ∼ Bern(δi ) (gap
detection), independent across items and sessions, and a gain Xi,t with E[Xi,t | ζi,t = 0] = ri+ and
E[Xi,t | ζi,t = 1] = −ri− , independent of the other draws given ζi,t ; the gains are independent across
items and sessions and, given ζi,t , identically distributed. The curator observes, for i ∈ St : ξi,t ; if
ξi,t = 1, Fi,t ; if ξi,t Fi,t = 1, the harm flag Hi,t = ζi,t ϑi,t . For i ∈
                                                                          / St it observes only the gap flag
Γi,t = ξi,t γi,t . It never observes Xi,t .

   The expected per-session gain of a loaded item is pi qi (S)ri = wi qi (S), as in (1). Under (2) the
compliance function is qi (S) = θi g(A(S)) and its parameters are (θ, a). The typed case is hi ∈ {0, 1}
with ri± > 0.

Assumption C.2 (Sightings). A candidate’s sighting indicators Yt ∈ {0, 1}, t ≥ 1, are i.i.d. Bern(π),
with π = ε for a spurious candidate and π = δj pj for a real one.

Assumption C.3 (Magnitude feedback). In addition to Assumption C.1: for i ∈ St with ξi,t Fi,t = 1
the curator observes Xi,t ∈ [−1, 1], so |wi | ≤ 1; pi ≥ pmin > 0 for all i; and the curator has an exact,
measurable oracle for the capped problem with estimated parameters (the maximization in ETC-m
below).




                                                     20
Assumption C.4 (Tied loads). Compliance follows (2) with θi = λai for a known λ > 0, the curve
g is known and continuously differentiable, and ai ≤ amax for a known amax . With s the batch size
of ETC-m, xs = samax and G(x) = xg(x),

                                             γs = min G′ (x) > 0.
                                                   x∈[0,xs ]

     Assumption 4 is Assumption C.1, and with magnitude feedback it is Assumption C.3. Under
tied loads Q(S) = λA(S)g(A(S)) = λG(A(S)), and γs > 0 makes G injective on [0, xs ], the range of
the load of a batch. This is an identification condition, not a regularity condition: for g(x) = e−βx ,
G peaks at 1/β, and if xs > 1/β two loads A1 < 1/β < A2 with G(A1 ) = G(A2 ) give a batch the
                                           (2)   (1)
same compliances under a(1) and under ai = ai A2 /A1 , while the two instances disagree on larger
files.

Observable rates. Under Assumption C.1 the observations of different items and sessions are
independent, so the law of the observation process under a design is the product of the laws of the
single observations Oi,t . For i ∈ St , Oi,t takes the values ξ = 0, (ξ, F ) = (1, 0), (ξ, F, H) = (1, 1, 0)
and (1, 1, 1) with probabilities 1 − pi , pi (1 − qi (St )), pi qi (St )(1 − ηhi ) and pi qi (St ) ηhi . For i ∈
                                                                                                               / St ,
Oi,t = Γi,t ∼ Bern(δi pi ). Hence two parameter vectors give the same observation law iff, for every
(t, i) with i ∈ St , they agree on pi , pi qi (St ) and pi qi (St )ηhi , and for every (t, i) with i ∈    / St they
agree on δi pi . We call these the observable rates. They do not involve (r+ , r− ), and they involve q
only through the values qi (St ) on played pairs.

C.2     Identification
A parameter is identified under a design if any two parameter vectors with the same law of the
observations agree on it.
Theorem C.5 (What censored transcripts identify). Assumption 4 with compliance (2), under
a design (St ). (a) For i ∈ St with pi > 0, qi (St ) is identified, and nothing else about compliance
is: two compliance functions that agree on the played pairs (St , i) give the same law. The law of
the compliance data depends on the parameters only through (p, q), so no test of ri > 0 against
ri < 0 that uses compliance data alone has power above its size. (b) If {i} is played and pi > 0,
then θi g(ai ) is identified. A design of singleton files identifies neither θi nor ai . Within one played
file, θi /θj is identified when pi , pj > 0. (c) If S and S ∪ {i} are played, i ∈/ S, and some k ∈ S has
pk > 0, then g(A(S) + ai )/g(A(S)) is identified, and ai is identified once A(S) is, provided the map
x 7→ g(A(S) + x) is injective on the allowed interval for ai . A(S) is identified when pj > 0 and
θj = λaj on S with λ known, and x 7→ xg(x) is injective on an interval known to contain A(S). (d)
For i ∈ St with pi qi (St ) > 0, ηhi is identified, hence whether i ever harms. In the typed case sign(ri )
is identified; in general it is not, and |ri | never is. (e) For i never played, the observations involving
i are sightings with law Bern(δi pi ) per session, and nothing separates δi from pi . If the sighting rate
δ is common and some j0 with pj0 > 0 is played in one session and left out in another, then δ and
every pi are identified.
    Part (a) is the key fact: compliance carries no information about value, however many sessions
are observed. Testing an instruction alone measures θi g(ai ), but not what the instruction takes
from the others. Separating the load ai from θi needs two files that differ in i and a known load for
the smaller one; the tied-loads condition supplies that load. Harm flags, unlike compliance, carry
the sign of value in the typed case (d). One instruction played both in and out of the file calibrates
the sightings of all the others (e).

                                                         21
Proof of Theorem C.5. (a) If pi > 0, the observable rates give qi (St ) = pi qi (St )/pi . Conversely the
rates involve q only through the played pairs, so two compliance functions that agree there give
the same law. The compliance data (ξi,t , Fi,t ) have the product law with parameters (pi , qi (St )),
which depend only on (p, q). Given ϖ, let ϖ′ keep (p, q, η, δ) and set h′i = 0, ri+′ = 1, ri−′ = 0
and, for j ̸= i, h′j = 1, rj+′ = 0, rj−′ = 1; then ri′ = 1 > 0 > −1 = rj′ , and ϖ, ϖ′ have the same
compliance law; swapping the roles gives a ϖ′′ with ri′′ < 0. A test based on compliance data has
the same rejection probability under ϖ and under a ϖ′ of the opposite sign, so its power equals
its size. (b) By (a), qi ({i}) = θi g(ai ) is identified. If only singleton files are played, item i enters
the observable rates only through θi g(ai ); for any a′ > 0 the pair (θi g(ai )/g(a′ ), a′ ) gives the same
value, satisfies the requirement θ′ g(a′ ) = θi g(ai ) < 1, and changes no other rate, so neither θi nor
ai is identified. Within a played file S ∋ i, j with pi , pj > 0, qi (S)/qj (S) = θi /θj by (2). (c) By
(a), qk (S) and qk (S ∪ {i}) are identified, and their ratio is g(A(S) + ai )/g(A(S)). Given A(S), the
injectivity condition in (c) makes aP   i the unique solution. Under the stated condition every qj (S),
j ∈ S, is identified, hence Q(S) = j∈S λaj g(A(S)) = λG(A(S)) with G(x) = xg(x), and A(S) is
the unique preimage of Q(S)/λ on the known interval. (d) If pi qi (St ) > 0, the observable rates give
ηhi , hence 1{hi > 0} as η > 0. In the typed case hi ∈ {0, 1} is read off, and sign(ri ) = +1 if hi = 0
and −1 if hi = 1, since ri± > 0. In general, ri = ri+ (1 − hi (1 + λi )) with λi = ri− /ri+ when ri+ > 0;
the observation law does not depend on (r+ , r− ), and for hi ∈ (0, 1) the map λ 7→ 1 − hi (1 + λ) takes
both signs on [0, ∞), so choosing ri+ = 1 and λi on either side of (1 − hi )/hi gives two parameter
vectors with the same law and opposite signs. Since no observable rate involves (r+ , r− ), |ri | is
not identified. (e) For an item never played, the only observations involving it are the Γi,t , i.i.d.
Bern(δi pi ), and no observable rate of another item involves (δi , pi ); so the law depends on (δi , pi )
only through the product, and scaling δi by c and pi by 1/c, for c near 1, leaves it unchanged. With
common δ and a bridge item j0 , the session with j0 ∈ St identifies pj0 (rate pj0 ), the session with
j0 ∈/ St identifies δpj0 , so δ = δpj0 /pj0 ; then every out-of-file pi = δpi /δ, and every in-file pi is an
observable rate.

C.3    Deletion and the need for magnitudes
Proof of Proposition 3. Instance and claims. Take q1 (S) = 0.1, q2 (S) = 0.8, q1 ({1}) = 1/2,
q2 ({2}) = 8/9, p1 = p2 = 1/2, κc1 = κc2 = 0.001, r1 = 1 and r2 = ±0.05, so that R({1}) = 0.249 >
R({2}) ∈ {0.021, −0.023}. We show: with empirical non-compliance over each instruction’s first n
relevant sessions, the policy that deletes the most-ignored instruction, and the policy that deletes
every instruction above a threshold t0 ∈ (0.2, 0.9), both delete instruction 1 and keep instruction 2
with probability tending to one as n → ∞; with r2 = −0.05 they leave a file worth less than the
empty one; and in the typed case with r2 = −0.05, the policy that deletes at the first harm flag never
                                                                                                       ′
deletes instruction 1 and deletes instruction 2 within n′ sessions with probability 1 − (1 − 0.4η)n .
      Law of the decision. By Theorem C.5(a) the compliance data of the first t sessions have the
same law under all parameter vectors with the same (p, q), so a measurable function of them has
the same law. The ϖ′ of that proof has ri′ > 0 and rj′ < 0 for j ̸= i. The instance satisfies (2): with
g(x) = 1/(1 + x) and θ = a = (1, 8), q1 ({1}) = 1/2, q2 ({2}) = 8/9, q1 (S) = 1/10, q2 (S) = 8/10, and
θ2 g(a2 ) = 8/9 < 1. Its values are R({1, 2}) = 0.05 ± 0.02 − 0.002, R({1}) = 0.5 · 0.5 − 0.001 = 0.249
and R({2}) = ±0.05 · 0.5 · 8/9 − 0.001 ∈ {0.021, −0.023}. Under Assumption C.1 the latent
compliance draws (Fi,t )t of item i are i.i.d. Bern(qi (S)) and independent of its relevance draws
(ξi,t )t , so conditional on the relevance process, the draws at the first n relevant sessions are i.i.d.
Bern(qi (S)) (each item reaches n relevant sessions almost surely since pi > 0), and Hoeffding’s
                                                                                                         2
inequality gives, for the empirical compliance q̂i over those sessions, Pr(q̂i ≥ qi (S) + ϵ) ≤ e−2nϵ
                                   2
and Pr(q̂i ≤ qi (S) − ϵ) ≤ e−2nϵ . The argmax policy keeps item 1 only if q̂1 ≥ q̂2 , which requires


                                                    22
                                                                    2
q̂1 ≥ 0.45 or q̂2 ≤ 0.45, each of probability at most e−2n(0.35) ; so it deletes item 1 and keeps item 2
                                            2
with probability at least 1 − 2e−2n(0.35) → 1. The threshold policy keeps item 1 iff q̂1 ≥ 1 − t0 =
                                                       2
0.1 + (0.9 − t0 ), of probability at most e−2n(0.9−t0 ) , and deletes item 2 iff q̂2 < 1 − t0 = 0.8 − (t0 − 0.2),
                                      2
of probability at most e−2n(t0 −0.2) ; both tend to 0. With r2 = −0.05 both policies end at {2} with
probability tending to 1, and R({2}) = −0.023 < 0 = R(∅). For the harm-triggered policy in the
typed case with h1 = 0, h2 = 1: item 1 is never flagged, since ζ1,t = 0; item 2 is flagged in a session
with S = {1, 2} with probability p2 q2 (S)η = 0.4η, independently across sessions, so it is deleted
                                                          ′
within n′ sessions with probability 1 − (1 − 0.4η)n .

   The next result is the reason Section 4.4 assumes magnitude feedback. Its setting is that of
Section 4.4: a policy is a probability kernel from the history of files and observations to the next file,
and given the history through session t − 1 and St , the latent draws of session t are independent of
the past and follow Assumption C.1 with file St .

Proposition C.6 (Magnitudes are necessary). Assumption C.1, one candidate (N = 1), κ > 0,
c1 > 0, B ≥ c1 , p1 q1 ({1}) > 0. There are parameter vectors ϖ, ϖ′ with the same observation
law such that ∅ is optimal under ϖ with margin ∆ = Rϖ (∅) − Rϖ ({1}) > 0, {1} is optimal
under ϖ′ with margin ∆′ = Rϖ′ ({1}) − Rϖ′ (∅) > 0, and every policy and every horizon T have
max(RegT (ϖ), RegT (ϖ′ )) ≥ T min(∆, ∆′ )/2.

Proof. Take the typed helpful case (h1 = 0) and two gains rlo < κc1 /(p1 q1 ({1})) < rhi ; let ϖ
have r1+ = rlo and ϖ′ have r1+ = rhi , all else equal. No observation depends on r1+ , so the
two observation laws P coincide, and a policy induces the same law of (St )t≤T under both; in
particular T1 = E t≤T 1{St = {1}} is the same. Under ϖ, R({1}) = −∆ < 0 = R(∅) with
∆ = κc1 − p1 q1 ({1})rlo > 0, so S ⋆ = ∅ and RegT (ϖ) = ∆T1 . Under ϖ′ , R({1}) = ∆′ > 0 with
∆′ = p1 q1 ({1})rhi − κc1 , so S ⋆ = {1} (feasible as B ≥ c1 ) and RegT (ϖ′ ) = ∆′ (T − T1 ). The larger
of the two is at least their average, (∆T1 + ∆′ (T − T1 ))/2 ≥ min(∆, ∆′ )T /2.

C.4     Admission
The admission policy of Section 4.3 admits at τk = inf{t ≥ 1 : ts=t−W +1 Ys ≥ k}, with Ys = 0 for
                                                              P
s ≤ 0.

Lemma C.7 (Binomial tail). Pr(Bin(n, y) ≥ j) ≤ nj y j ≤ (ny)j /j!.
                                                     

Proof. If at least j of n independent trials succeed, some j-subset of the trials succeeds entirely; a
union bound over the nj subsets gives the first inequality, and nj ≤ nj /j! the second.
                          

Lemma C.8 (False inclusion). Under Assumption C.2 with rate           ε, k ≥ 1, W ≥ 1: (1)
                                                                   −1 k−1
                                                                                              PFI (1) =
1 − (1 − ε)T ; (2) PFI (k) ≤ T ε Pr(Bin(W − 1, ε) ≥ k − 1) ≤ T ε W
                                                                 k−1  ε    ≤ T ε((W − 1)ε) k−1 /(k − 1)!.


Proof. (1) τ1 is the first sighting. (2) The event τk = t requires Yt = 1 and at least k − 1 sightings
among the at most W − 1 sessions t − W + 1, . . . , t − 1, whose count is independent of Yt and
stochastically at most Bin(W − 1, ε); so Pr(τk = t) ≤ ε Pr(Bin(W − 1, ε) ≥ k − 1). A union bound
over t ≤ T and Lemma C.7 finish.

Lemma C.9 (Delay). Under Assumption C.2 with rate π ∈ (0, 1]: (1) Eτk ≥ k/π for all k, W ; (2)
for W ≥ 2, Eτ2 = π1 (1 + 1/ψW ) with ψW = 1 − (1 − π)W −1 ; and Eτ1 = 1/π.

Proof. (1) The policy cannot fire before the k-th sighting, whose time is a sum of k i.i.d. Geom(π)
waiting times with mean k/π. (2) Let Z1 , Z2 , . . . be the i.i.d. Geom(π) times between sightings


                                                       23
(Z1 is the first sighting time). The window count changes only at sightings, and at the j-th
sighting the window holds two sightings iff Zj ≤ W − 1. So the policy fires at the j ∗ -th sighting,
j ∗ = min{j ≥ 2 : Zj ≤ W − 1}, and τ2 = Z1 + · · · + Zj ∗ . Here j ∗ − 1 ∼ Geom(ψW ) with
ψW = Pr(Z ≤ W − 1), and j ∗ is a stopping time for (Zj )j≥2 with finite mean, so Wald’s identity
gives Eτ2 = EZ1 + E[j ∗ − 1] EZ = 1/π + 1/(ψW π). Finally τ1 = Z1 .

Proof of Theorem 1. Write βε = 1 − (1 − ε)W −1 for the chance that a spurious sighting has another
inside its window. We first show that k = 2 is the unique minimizer under the two conditions

                             (A) ΛF 1 − (1 − ε)T − T ε βε > ΛD /ψW ,
                                                        

                                  (B) ΛF T ε βε < ΛD (2 − 1/ψW ),

which need only ε ∈ [0, 1] and ΛF ≥ 0, and then that the band implies them. By Lemmas C.8(1)
and C.9, L(1) = ΛF (1 − (1 − ε)T ) + ΛD . By Lemma C.8(2) with Pr(Bin(W − 1, ε) ≥ 1) = βε and
Lemma C.9(2), L(2) ≤ ΛF T ε βε + ΛD (1 + 1/ψW ). By Lemma C.9(1), L(k) ≥ ΛD k ≥ 3ΛD for k ≥ 3.
Condition (A) says exactly that the bound on L(2) is below L(1), and (B) that it is below 3ΛD ; so
L(2) < L(k) for every k ̸= 2, k ≥ 1. For the band, use (1 − ε)T ≤ e−xT and βε ≤ (W − 1)ε ≤ x: (A)
follows from ΛF (1 − e−xT − xT x) > ΛD /ψW , and (B) from ΛF xT x < ΛD (2 − 1/ψW ). Dividing by
ΛF εT > 0, the second is x < ω(2 − 1/ψW ), and the first follows from 1 − e−xT ≥ xT − x2T /2 and
1 − xT /2 − x > ω/ψW .

   In the regime W π ≫ k the delay is about k/π. When false inclusion is rare, Lemma C.8(2)
                        T   xk
bounds PFI (k) by about W (k−1)! , and counting only the T /W disjoint windows gives the lower
         T x k
estimate W k! , a factor k smaller.


C.5    Regret under an edit cap
Constants. Let cmax = maxi ci , s = min(⌊m/2⌋, ⌊B/cmax ⌋) ≥ 1 and J = ⌈N/s⌉. Let Ḡ =
supx≥0 G(x) and B ′ = min(B, λḠ/κ), read as B when Ḡ = ∞; by Proposition A.1(ii), (iv) with
χ = λ and w̄ ≤ 1, some optimal file has C(S ⋆ ) ≤ B ′ . Let S ′ = {S ⊆ [N ] : C(S) ≤ B ′ } and
nB = max{|S| : S ∈ S ′ }. With xs = samax and xB = nB amax , put gs = g(xs ),

                               |g ′ (x)|                            x |g(x) − g(y)|
             L1/g = max                  ,      Kg =        sup                     ≤ xB max |g ′ |,
                     x∈[0,xs ] g(x)2                   x̸=y∈[0,xB ]     |x − y|          [0,xB ]

                                                                     p
so that 1/g is L1/g -Lipschitz on [0, xs ]. Finally ϵ0 =              ln(6N T )/(n0 pmin ) and
                                                   h2 + K
                                                             g       (1 + Kg ) L1/g s i
                                  εSD (n0 ) = ϵ0                 +                     .
                                                       gs                 λγs

ETC-m. Fix an exploration length n0 , in sessions per batch. Partition [N ] into batches J1 , . . . , JJ
of at most s items. For j = 1, . . . , J, play Jj for ⌈n0 /L⌉ epochs, switching at the first session of
an epoch (≤ 2s ≤ m edits); let Ij be the set of sessions in which Jj is played, |Ij | = n ≥ n0 . For
i ∈ Jj let q̂i be its empirical compliance over its relevant sessions in Ij and Ȳi the mean over Ij of
Yi,t = ξi,t Fi,t Xi,t . Estimate the batch load and the item parameters by
                                 1 X                                                q̂i                       Ȳi
        Âj = G−1 clip[0,G(xs )]      q̂l ,                 âi = clip[0,amax ]                       ,   β̂i =             ,
                                   λ                                                  λ g(Âj )                   g(Âj )
                                         l∈Jj



                                                            24
where G−1 is the inverse of G on [0, xs ]. For S ∈ S ′ let Â(S) = i∈S âi and
                                                                  P

                                                   X
                                R̂(S) = g(Â(S))        β̂i − κC(S).
                                                          i∈S

Let Ŝ maximize R̂ over S ′ . Move from JJ to Ŝ, removals first, m edits per epoch at the first session
of each epoch, and play Ŝ thereafter.                                        P
    The targets of the estimator are βi = wi θi = λwi ai and R(S) = g(A(S)) i∈S βi − κC(S), which
is (1) under (2).

Lemma C.10 (Batch errors). Assumptions
                                    P          C.3 and C.4. Let G0 be the event that for every i ∈ [N ],
with j the batch of i: (G1) Ni = t∈Ij ξi,t ≥ npi /2; (G2) |q̂i − qi (Jj )| ≤ ϵ0 ; (G3) |Ȳi − EYi | ≤ 2ϵ0 ,
where EYi = wi qi (Jj ) = βi g(A(Jj )). If n0 ≥ 8 ln(6N T )/pmin , then Pr(G0c ) ≤ 5/(6T ), and on G0 , for
every j and i ∈ Jj ,

                   sϵ0                              ϵ0   L1/g                               2ϵ0
|Âj − A(Jj )| ≤       =: ϵA ,     |âi − ai | ≤       +      ϵA =: ϵa ,    |β̂i − βi | ≤       + L1/g ϵA =: ϵβ .
                   λγs                             λgs    λ                                 gs
Proof. Probability. The exploration schedule is fixed in advance, so for i ∈ Jj the latent draws
(ξi,t , Fi,t , Xi,t )t∈Ij are i.i.d. across t by Assumption C.1, and Xi,t is independent of (ξi,t , Fi,t ) be-
cause it depends on the other draws only through ζi,t , which is independent of them; hence
EYi = pi qi (Jj )ri = wi qi (Jj ). By the multiplicative Chernoff bound, Pr(Ni < npi /2) ≤ e−npi /8 ≤
e−n0 pmin /8 ≤ 1/(6N T ). Conditional on the relevance draws, the compliance draws at the relevant
sessions are i.i.d. Bern(qi (Jj )), so on (G1) Hoeffding’s inequality gives Pr(|q̂i − qi (Jj )| > ϵ0 |
                    2             2
ξ) ≤ 2e−2Ni ϵ0 ≤ 2e−npi ϵ0 ≤ 2e− ln(6N T ) = 1/(3N T ). The Yi,t are i.i.d. in [−1, 1], so Hoeffding’s
                                                         2
inequality gives Pr(|Ȳi − EYi | > 2ϵ0 ) ≤ 2e−2nϵ0 ≤ 1/(3N T ). A union bound over the N items gives
Pr(G0c ) ≤ N (1/(6N T ) + 2/(3N T )) = 5/(6T ).
 P Load. Write Aj = A(Jj ) ≤ xs and Qj = Q(Jj ) = λG(Aj ), so Qj /λ ∈ [0, G(xs )]. By (G2),
| l q̂l /λ − Qj /λ| ≤ sϵ0 /λ, and clipping to [0, G(xs )], which contains Qj /λ, does not increase the
distance. On [0, xs ], G′ ≥ γs > 0, so G is increasing there and G−1 is 1/γs -Lipschitz on [0, G(xs )];
hence |Âj − Aj | ≤ ϵA .
      Items. Since Âj , Aj ∈ [0, xs ], g(Âj ) ≥ gs and |1/g(Âj ) − 1/g(Aj )| ≤ L1/g ϵA . With qi = qi (Jj ) =
λai g(Aj ) ≤ 1,
                                      q̂i           q̂i − qi   qi  1        1 
                                             − ai =          +          −         ,
                                    λg(Âj )        λg(Âj )   λ g(Âj ) g(Aj )
of absolute value at most ϵa ; clipping to [0, amax ] ∋ ai does not increase the error. Likewise, with
|EYi | ≤ 1, β̂i − βi = (Ȳi − EYi )/g(Âj ) + EYi (1/g(Âj ) − 1/g(Aj )), of absolute value at most ϵβ .

Lemma C.11 (Plug-in stability). Assumptions C.3 and C.4. On G0 , every S ⊆ [N ] with |S| ≤ nB
satisfies |R̂(S) − R(S)| ≤ |S| εSD (n0 ).
                         P                   P
Proof. Both A(S) =         S ai and Â(S) =      S âi lie in [0, xB ], and |Â(S) − A(S)| ≤ |S|ϵa by
Lemma C.10. Decompose
                                          X                                     X
                  R̂(S) − R(S) = g(Â(S))   (β̂i − βi ) + g(Â(S)) − g(A(S))         βi .
                                              i∈S                                      i∈S
                                                                                     P       P
The first term is at most |S|ϵβ in absolute value, as g ≤ 1. For the second, | S βi | ≤ λ S |wi |ai ≤
λA(S), and by the definition of Kg , A(S) |g(Â(S)) − g(A(S))| ≤ Kg |Â(S) − A(S)| ≤ Kg |S|ϵa . So
|R̂(S) − R(S)| ≤ |S|(ϵβ + λKg ϵa ), and ϵβ + λKg ϵa = εSD (n0 ) by the definitions of ϵa , ϵβ and ϵA .

                                                        25
   The factor A(S) in front of the difference of g is what keeps the commit error linear in nB : a
per-item bound on |q̂i (S) − qi (S)| would carry nB once more through Â(S).

Theorem C.12 (ETC-m under an edit cap, full form). Assumptions C.1, C.3 and C.4; m ≥ 2,
B ≥ cmax , ci > 0, κ > 0, N, L, T ≥ 1. If n0 ≥ 8 ln(6N T )/pmin , then
                       l s + n m
                               B
  RegT ≤ ∆max L J +                 + ΛT (n0 ),     ΛT (n0 ) = ∆max Jn0 + 2nB T εSD (n0 ) + ∆max .
                            m
Proof. Feasibility. A batch costs at most scmax ≤ B, the sets played during the move are subsets
of the last batch or of Ŝ, and C(Ŝ) ≤ B ′ ≤ B; so every played file is feasible and every session’s
expected regret is at most ∆max . A batch switch uses at most 2s ≤ m edits and each epoch of the
move at most m.
    Step 1 (decomposition). Exploration lasts JL⌈n0 /L⌉ < J(n0 + L) sessions and the move
L⌈(s + nB )/m⌉ sessions, in all at most ∆max [L(J + ⌈(s + nB )/m⌉) + Jn0 ] regret. Every later session
costs R(S ⋆ ) − R(Ŝ).
    Step 2 (commit error). Some optimal file lies in S ′ and every S ∈ S ′ has |S| ≤ nB . On G0 ,
Lemma C.11 gives |R̂(S) − R(S)| ≤ nB εSD (n0 ) for all S ∈ S ′ , so R(S ⋆ ) − R(Ŝ) ≤ [R(S ⋆ ) − R̂(S ⋆ )] +
[R̂(S ⋆ ) − R̂(Ŝ)] + [R̂(Ŝ) − R(Ŝ)] ≤ 2nB εSD (n0 ), the middle bracket being ≤ 0 by the choice of Ŝ.
    Step 3 (expectation). The commit phase lasts at most T sessions, so its regret is at most
2nB T εSD (n0 ) on G0 and at most T ∆max off G0 , whose probability is at most 5/(6T ) ≤ 1/T by
Lemma C.10; in expectation this adds at most ∆max . Summing with Step 1 gives the bound.

Corollary C.13 (Tuned exploration). In the setting of Theorem C.12, let nmin = ⌈8 ln(6N T )/pmin ⌉,
                                                p                                          −1/2
C1 = 2nB (2 + Kg )/gs + (1 + Kg )L1/g s/(λγs ) ln(6N T )/pmin , so that 2nB εSD (n0 ) = C1 n0 ,
and n0 = max{nmin , ⌈(T C1 /(2J∆max ))2/3 ⌉}, reading y/0 = 0. Then

                   ΛT (n0 ) ≤ 1.9 (J∆max )1/3 (C1 T )2/3 + J∆max (nmin + 1) + ∆max .

Proof. If ∆max = 0 then RegT ≤ T ∆max = 0 and there is nothing to prove. Otherwise the first
                                        −1/2
two terms of ΛT (n0 ) are an0 + bn0           with a = J∆max and b = C1 T ; put n∗ = (b/(2a))2/3 , so
  ∗                              ∗                                                              −1/2
an = 2   −2/3  1/3
              a b   2/3  and b(n )  −1/2 = 21/3 a1/3 b2/3 . If n0 = ⌈n∗ ⌉ ≥ nmin , then an0 + bn0    ≤
   ∗
a(n + 1) + b(n )∗  −1/2  = 3·2 −2/3  1/3 2/3            1/3  2/3                     ∗
                                    a b + a ≤ 1.9 a b + a. If n0 = nmin > n , then an0 = anmin
       −1/2          ∗  −1/2
and bn0      < b(n )         ≤ 1.9 a1/3 b2/3 . In both cases the two terms are at most 1.9 a1/3 b2/3 +
a(nmin + 1).

    The tuning uses ∆max , which the curator does not know. Tuning with any known ∆    ¯ ≥ ∆max in
                        ¯                                                                ¯ in place
its place, for instance ∆ = nB + κB (as |wi | ≤ 1 and qi ≤ 1), gives the same bound with ∆
of ∆max in the first two terms, by the same proof with a ≤ J ∆. ¯

Proof of Theorem 2. The hypotheses of Theorem 2 are those of Theorem C.12, with nB the largest
sizepof a file in S ′ , so the bound is Theorem C.12. Under the tuning of Corollary C.13, C1 is
O( ln(N T )) and nmin is O(ln(N T )) with the other parameters fixed, so ΛT = O(T 2/3 (ln N T )1/3 ).
For the edit-cap term, if m ≤ 2B/cmax then s = ⌊m/2⌋ ≥ m/3, so J ≤ 3N/m + 1, and nB ≤ N
gives ⌈(s + nB )/m⌉ ≤ N/m + 2; hence the term is at most ∆max L(4N/m + 3).

Proof of Theorem 3. Instance. Fix c ∈ (0, B], p ∈ (0, 1], θ > 0 and a > 0 with θg(a) < 1 and
κc < pθg(a); such values exist since c may be taken small. All items share c, p, θi = θ and
ai = a; harm hi = 0; gap detection δ; under instance j the gains are rj = 1 and ri = 0 for i ̸= j,
observed without noise (Xi,t ≡ ri ). Then R(S) = p θ g(|S|a) 1{j ∈ S} − κc|S|. If j ∈ S this is at


                                                    26
most pθg(a) − κc = R({j}), as g is nonincreasing, and if j ∈        / S it is −κc|S| ≤ 0 < R({j}). So
  ⋆                 ⋆
Sj = {j}, and R(Sj ) − R(St ) ≥ ∆ whenever j ∈      / St ; also R(S) ≥ −κC(S) ≥ −κB for feasible S, so
∆max ≤ ∆ + κB.
    Reduction. Let instance 0 have ri = 0 for all i. For a file S ̸∋ j, the observation law of a session
with file S is the same under instance j and instance 0: in-file items have the same compliance
θg(|S|a) and the same gain 0 under both, and j contributes only Gj,t ∼ Bern(δp). This holds for
every joint law of the flags within a session, since the flag laws do not depend on the gains. Let
σj = min{t : j ∈ St } be the first session that tries j. The law of a history (S1 , O1 , . . . , St , Ot ) is the
product of the policy kernels P(Ss | past) and the session laws K(Os | Ss ); on the event {σj > t}
every factor agrees under instances j and 0, so Prj (σj > t) = Pr0 (σjS> t).          P
    Counting. From S0P   = ∅ with at most m S     additions per epoch, |Ps≤t Ss | ≤ s≤t |S       Ps \ Ss−1 | ≤
m e(t) almost surely, so j Pr0 (σj ≤ t) ≤ E0 | s≤t Ss | ≤ m e(t), and j Prj (j ∈    / St ) ≥ j Pr0 (σj >
t) ≥ N − m e(t).             P
    Summing. RegT (j) ≥ ∆ t≤T Prj (j ∈      / St ), so, using T ≥ Lnm and N − me ≥ 0 for e ≤ nm ,
                             nm
         X                   X                          mnm (nm + 1)       N (nm − 1)
              RegT (j) ≥ ∆         L(N − me) = ∆L N nm −                ≥ ∆L            ,
                                                              2                  2
          j                  e=1

because mnm ≤ N . The maximum over j is at least the average, (∆L/2)(nm − 1). For N ≥ 4m,
nm − 1 > N/m − 2 ≥ N/(2m).


D      EXPERIMENTAL DETAILS
The plan of each experiment is paraphrased below, and every deviation from the plan is listed.
Model calls go to hosted Claude models through their command-line client; the context file is the
whole system prompt, with no tools and prompt caching off. Intervals are 95% percentile intervals
of a task-cluster bootstrap with 2,000 replicates unless stated.

D.1     Size sweep
Purpose. Proposition 1 bounds the optimal file size independently of the pool, and Corollary 1
says the loss from loading the whole pool grows with the pool. The size sweep grows a pool of real
context-file instructions from 200 to 3,200 items and measures value against file size at each pool
size, for two models on the same files.

Data. Candidates are root context-file list items from a public corpus of coding-agent configuration
files (Galster et al., 2026) (CC BY 4.0 compilation; file contents keep their repository licenses,
so only permissive repositories are used and item text stays out of the released data). Tasks are
ManyIFEval prompts (Harada et al., 2025) (CC BY 4.0); verifiers are the IFEval (Zhou et al., 2023)
and IFBench (Pyatkin et al., 2025) checkers (Apache-2.0). The subjects are Claude Haiku 4.5 and
Claude Sonnet 5.5.

Design. The pool holds 3,200 items drawn from the tier whose verbatim text cannot apply to
a reply, in one seeded order: one item per repository for the first 1,901 items and a second item
per repository after that. N ∈ {200, 800, 3200} takes prefixes. Every fifth item stays verbatim as a
zero-value candidate (640 items). The other 2,560 get a verifier on the item’s rarest word across
the corpus (document frequency at most 1%): two thirds use IFEval keywords:existence, one


                                                       27
third keywords:frequency with a count of 2 or 3. Every fifth verifiable item is genre-free; the rest
carry one of six genre triggers (“When the reply is an email, . . . ”). Claude Sonnet 5.5 rewrites
each verifiable item’s body, keeping the original wording; the trigger and the verifier arguments are
fixed by code, and a body that lacks the keyword falls back to a template (3 items). Tasks are 60
ManyIFEval prompts that name no genre; the genre is assigned round-robin (ten each) and stated
in the user turn with a 900–1,200 word range.
    The file of size b holds the first b verifiable items of the N pool in a second seeded or-
der, zero-value items last. Files are therefore nested in b, the file b = N is the whole pool,
and n⋆ (N ) is the optimum over these nested files. The grid is N ∈ {200, 800, 3200} and b ∈
{5, 10, 20, 40, 80, 200, 400, 800, 1600, N } with b ≤ N , 60 tasks, 2 replicates that differ in item order:
24 cells and 2,880 runs per model. Both models see the same files. Every run is scored on every
verifiable item of its pool that is relevant to its genre, loaded or not.
    A keyword also appears unprompted. Its chance rate is the share of relevant unloaded verifiers
that pass, per model, pool and task, over the files of at most 40 items. It is 0.045, 0.024 and 0.016 at
N = 200, 800 and 3200 for Haiku and within 0.003 of that for Sonnet. Per cell, R0 (Sb ) is the mean
number of followed relevant loaded items minus the chance rate times their number. A singleton
screen loads an item alone on 6 tasks; qi ({i}) is the mean over them. It covers the 452 items loaded
in some file of size at most 200, once per model (2,712 runs each). The load ℓ(Sb ) is the sum of the
subject’s singleton rates over the relevant loaded items; an unscreened item takes the mean rate of the
screened items of its kind and verifier family, which is unbiased because files are seeded prefixes. The
mean singleton rate is 0.58 for Haiku and 0.80 for Sonnet. C(Sb ) is the file’s tokens. The marginal
relevant compliance between consecutive sizes is MC(b) = [R0 (Sb′ ) − R0 (Sb )]/[ℓ(Sb′ ) − ℓ(Sb )]. The
value at price ρexp is Rρexp (Sb ) = R0 (Sb ) − (ρexp /cmed )C(Sb ) with cmed = 39 tokens, the median
verifiable item, so ρexp is the normalized cost per median-length item; it is distinct from the theoretical
break-even compliance ρ. From one task-cluster bootstrap we take n⋆ (N ) = arg maxb Rρexp (Sb ) and
the accretion loss Rρexp (Sn⋆ ) − Rρexp (SN ).

Details. At b = 3200 the chance hits are about 14 of the 853 relevant loaded items, most of the
raw count of followed items (14.3 for Haiku, 18.1 for Sonnet); Tables 2 and 3 give the raw counts
next to the corrected ones. The relevant load at b = N is about 0.27N items (53, 213, 853). The
singleton rate of a genre-free item is pooled over genres. ManyIFEval has too few prompts of each
genre, so the genre is assigned and stated in the user turn. The task’s own instruction list is not
used. The median item costs 39 tokens after rewriting, against the corpus median of 15. No run
was truncated or empty.

Results. Tables 2 and 3 give the cells and Table 4 the measured optima. At the top step,
b = 1600 → 3200, MC is −0.007 [−0.013, −0.002] for Haiku and −0.037 [−0.052, −0.023] for Sonnet.
At N = 3200 gross value peaks at b = 200, at 5.0 followed instructions for Haiku and 23.8 for
Sonnet, and falls to 0.6 [0.0, 1.3] and 4.0 [0.5, 9.5] for the whole pool (Figure 1). Without the chance
correction the top-step MC is 0.029 [0.022, 0.035] for Haiku and −0.013 [−0.028, 0.001] for Sonnet.
Over the three pools the optimum at ρexp = 0.1 is 10, 5, 10 for Haiku and 40, 20, 40 for Sonnet: it
does not grow with the pool. From N = 800 to N = 3200 the accretion loss grows from 76.2 to
316.7 for Haiku and from 75.9 to 320.4 for Sonnet, a factor 4.2 for each. Sonnet follows about five
times as many instructions as Haiku before capacity binds, and its optimal file is four times as large.
    The curves are not smooth, because unranked files differ in the difficulty of their items. For
Sonnet at N = 800 gross value is 28.4 at b = 400 and 3.7 for the whole pool, a step of −0.46
[−0.56, −0.36]. Loaded items of another genre are followed at 0.02–0.05. Replies fall inside the


                                                    28
word range in 76% of runs for both models. Figure 3 shows the value curves at ρexp = 0.1 and
Figure 4 the marginal compliance against the load. Figures 5 and 6 show the value curves at the
other prices: the optimum moves left as ρexp rises, and it sits at b = N only for Sonnet at N = 200
and ρexp = 0.05.

Monotone dilution, item by item. Assumption 1 is a statement about each instruction: its
compliance does not rise when the file grows. Files are nested in b within a pool, so every relevant
item of Sb is in every larger file, and the per-item labels test the assumption directly. For each pool
we follow the relevant items of the b = 40 file, 12 to 16 per task, through the larger files (Figures 7
and 8). At N = 3200 their compliance falls from 0.27 to 0.05 for Haiku and from 0.91 to 0.05 for
Sonnet. At N = 800 it falls from 0.29 to 0.04 and from 0.47 to 0.07, and at N = 200 from 0.25 to
0.11 and from 0.55 to 0.31. These are raw rates, with the chance rate of 0.02–0.05 as their floor.
    Order matters inside large files, which the set-level model does not represent: at b = 800 of the
largest pool the first fifth of the file is followed about twice as often as the rest by both models (0.05
against 0.02 for Haiku, 0.14 against 0.06 for Sonnet).
    Against their singleton rates, the screened items are followed less often in a file than alone in 23
of the 24 cells for Haiku and 22 for Sonnet, by 0.07 to 0.66. In the other three cells, all files of at
most 40 items, they are followed as often or more often, by at most 0.14.
                                     N = 200                         N = 800                          N = 3200
                        5
                                                           0                                0

                        0                                                                −50




R(S_b) at rho = 0.1
                                                         −20
                                                                                         −100
                      −5
                                                                                         −150
                                                         −40
                                                                                         −200
                      −10
                                                         −60                             −250
                      −15   haiku
                                                                                         −300
                            sonnet
                                                         −80
                               101                 102         101          102    103          101     102         103
                                     file size b                     file size b                      file size b


Figure 3: Size sweep: value Rρexp (Sb ) at price ρexp = 0.1 against file size b for both models, one
panel per pool size N . Points are means over the 60 tasks; bars are ±1.96 Newey–West standard
errors over the task sequence. The stars mark the measured optima n⋆ (N ).




                                                                     29
                                                                                 N = 3200
                                                                                                         haiku




                           marginal compliance m(b)
                                                      1.5                                                sonnet


                                                      1.0


                                                      0.5


                                                      0.0



                                                                        101                  102
                                                                  relevant load k (singleton-weighted)


Figure 4: Size sweep: marginal relevant compliance MC(b) against relevant load at N = 3200 for
both models, with 95% task-cluster bootstrap bars.




Table 2: Size-sweep cells for Claude Haiku 4.5: gross value R0 (Sb ) (followed relevant instructions
per task, net of chance), the raw count, the singleton-weighted relevant load ℓ(Sb ), and the marginal
compliance MC of the step ending at b with its 95% task-cluster bootstrap interval.
                     N                                   b   R0 (Sb )     raw       ℓ(Sb )   MC (step to b)
                     200                                 5      0.53      0.60       1.33
                                                        10      1.19      1.34       1.58    2.67 [1.91, 3.88]
                                                        20      2.05      2.35       3.39    0.48 [0.37, 0.57]
                                                        40      3.18      3.89       8.69    0.21 [0.13, 0.28]
                                                        80      5.11      6.49      14.00    0.36 [0.23, 0.50]
                                                       200      3.84      6.25      25.06    −0.11 [−0.22, −0.01]
                     800                                 5      1.37      1.43       2.00
                                                        10      1.01      1.10       2.53    −0.68 [−1.49, −0.14]
                                                        20      2.16      2.30       3.53    1.16 [0.92, 1.41]
                                                        40      3.33      3.62       7.03    0.33 [0.21, 0.44]
                                                        80      3.65      4.18      13.53    0.05 [−0.03, 0.14]
                                                       200      3.41      4.92      32.50    −0.01 [−0.06, 0.05]
                                                       400      4.05      7.19      62.93    0.02 [−0.01, 0.05]
                                                       800      2.65      7.69      98.36    −0.04 [−0.07, −0.01]
                     3200                                5      1.55      1.57       1.56
                                                        10      2.11      2.17       3.39    0.30 [0.21, 0.40]
                                                        20      2.76      2.88       4.28    0.73 [0.33, 1.07]
                                                        40      3.65      3.88       6.56    0.39 [0.22, 0.56]
                                                        80      4.49      4.95      13.19    0.13 [0.03, 0.23]
                                                       200      5.04      6.12      30.86    0.03 [−0.04, 0.10]
                                                       400      4.50      6.63      59.47    −0.02 [−0.06, 0.03]
                                                       800      3.24      7.51     121.98    −0.02 [−0.04, 0.00]
                                                      1600      1.67     10.16     240.79    −0.01 [−0.02, 0.00]
                                                      3200      0.63     14.33     385.89    −0.01 [−0.01, 0.00]




                                                                                 30
                    Table 3: Size-sweep cells for Claude Sonnet 5.5, as in Table 2.
                       N          b    R0 (Sb )    raw      ℓ(Sb )   MC (step to b)
                       200        5       0.97     1.04      1.56
                                 10       2.25     2.39      3.19    0.78 [0.67, 0.88]
                                 20       2.27     2.56      5.28    0.01 [−0.09, 0.12]
                                 40       8.07     8.74     11.28    0.97 [0.83, 1.11]
                                 80     10.24     11.55     19.00    0.28 [0.05, 0.51]
                                200     17.21     19.45     35.22    0.43 [0.25, 0.60]
                       800        5       1.02     1.08      2.28
                                 10       1.29     1.39      2.78    0.53 [−0.09, 1.00]
                                 20       3.71     3.87      4.42    1.48 [1.31, 1.66]
                                 40       5.58     5.91     10.61    0.30 [0.13, 0.47]
                                 80       7.07     7.66     18.42    0.19 [0.02, 0.38]
                                200     11.18     12.85     46.44    0.15 [0.07, 0.23]
                                400     28.40     31.86     93.65    0.36 [0.26, 0.48]
                                800       3.72     9.27    147.59    −0.46 [−0.56, −0.36]
                       3200       5       1.60     1.62      1.50
                                 10       3.31     3.38      3.89    0.71 [0.65, 0.78]
                                 20       5.05     5.17      6.00    0.82 [0.63, 0.99]
                                 40     12.72     12.95     11.03    1.53 [1.42, 1.63]
                                 80     13.48     13.96     21.92    0.07 [−0.15, 0.28]
                                200     23.82     24.94     49.42    0.38 [0.20, 0.56]
                                400     15.88     18.07     94.43    −0.18 [−0.29, −0.06]
                                800     15.90     20.28    186.93    0.00 [−0.04, 0.04]
                               1600     12.32     21.05    369.21    −0.02 [−0.04, 0.00]
                               3200       4.01    18.09    591.98    −0.04 [−0.05, −0.02]




Table 4: Size sweep: measured optimum n⋆ (N ) and accretion loss Rρexp (Sn⋆ ) − Rρexp (SN ) with 95%
task-cluster bootstrap interval, per model, pool size and price ρexp .
       N           ρexp = 0.05               ρexp = 0.1              ρexp = 0.2                 ρexp = 0.4
Haiku  200      40; 6.9 [5.9, 8.0]     10; 15.8 [14.6, 16.8]     5; 34.5 [33.3, 35.5]       5; 72.3 [71.1, 73.3]
       800    40; 37.5 [36.4, 38.7]     5; 76.2 [74.9, 77.3]   5; 153.7 [152.4, 154.8]    5; 308.7 [307.4, 309.8]
       3200 20; 159.1 [158.4, 159.9] 10; 316.7 [316.0, 317.4] 5; 632.2 [631.5, 632.9] 5; 1263.5 [1262.8, 1264.1]
Sonnet 200     200; 0.0 [0.0, 1.3]        40; 6.0 [3.7, 8.3]    10; 21.9 [19.3, 24.5]       5; 59.3 [56.7, 62.0]
       800    400; 41.9 [37.9, 47.6]    20; 75.9 [73.1, 78.4]  5; 152.3 [149.5, 154.6]    5; 307.3 [304.4, 309.6]
       3200 200; 166.9 [161.3, 173.0] 40; 320.4 [315.1, 324.2] 40; 632.1 [626.7, 635.9] 5; 1260.2 [1254.7, 1263.7]




                                                          31
                                      haiku, rho = 0.05                                                     haiku, rho = 0.1
            0                                                                     0

         −25                                                                   −50

         −50                                                                   −100


R(S_b)                                                                R(S_b)
         −75                                                                   −150

         −100                                                                  −200

         −125                                                                  −250

         −150   N = 200     N = 800      N = 3200
                                                                               −300   N = 200     N = 800      N = 3200

                   101                     102            103                            101                    102            103
                                         file size b                                                           file size b
                                      haiku, rho = 0.2                                                      haiku, rho = 0.4
            0                                                                     0

         −100                                                                  −200

         −200                                                                  −400


R(S_b)                                                              R(S_b)
         −300                                                                  −600

         −400                                                                  −800

         −500                                                                −1000

         −600   N = 200     N = 800      N = 3200
                                                                             −1200    N = 200     N = 800      N = 3200

                        1                       2              3                              1
                   10                      10             10                             10                     102            103
                                         file size b                                                           file size b


Figure 5: Size sweep, Claude Haiku 4.5: value Rρexp (Sb ) against file size at each price ρexp , one
series per pool size N , with Newey–West error bars and stars at n⋆ (N ) as in Figure 3.




                                                                   32
                                                                   sonnet, rho = 0.05                                                                                sonnet, rho = 0.1
                                   25
                                                                                                                                 0
                                       0
                                                                                                                             −50
                                  −25
                                                                                                                             −100
                                  −50

R(S_b)                                                                                                              R(S_b)
                                                                                                                             −150
                                  −75

                                 −100                                                                                        −200

                                 −125                                                                                        −250

                                 −150           N = 200     N = 800       N = 3200
                                                                                                                             −300         N = 200          N = 800      N = 3200

                                                   101                     102                     103                                       101                          102                      103
                                                                         file size b                                                                                    file size b
                                                                      sonnet, rho = 0.2                                                                              sonnet, rho = 0.4
                                       0                                                                                         0

                                 −100                                                                                        −200

                                 −200                                                                                        −400


R(S_b)                                                                                                            R(S_b)
                                 −300                                                                                        −600

                                 −400                                                                                        −800

                                 −500                                                                                      −1000

                                 −600           N = 200     N = 800       N = 3200
                                                                                                                           −1200          N = 200          N = 800      N = 3200

                                                        1                       2                       3                                         1
                                                   10                      10                      10                                        10                           102                      103
                                                                          file size b                                                                                   file size b


Figure 6: Size sweep, Claude Sonnet 5.5: value Rρexp (Sb ) against file size at each price ρexp , as in
Figure 5.




                                                            N = 200                                              N = 800                                                            N = 3200
                                 1.0                                                         1.0                                                           1.0




compliance of the b = 40 items
                                 0.8                                                         0.8                                                           0.8


                                 0.6                                                         0.6                                                           0.6


                                 0.4                                                         0.4                                                           0.4


                                 0.2                                                         0.2                                                           0.2


                                 0.0                                                         0.0                                                           0.0
                                           40                80                          0
                                                                                        20         40       80             20
                                                                                                                             0        0
                                                                                                                                     40
                                                                                                                                                       0
                                                                                                                                                      80         40      80         0
                                                                                                                                                                                   20
                                                                                                                                                                                          0
                                                                                                                                                                                         40
                                                                                                                                                                                                   0
                                                                                                                                                                                                  80      00    00
                                                                                                                                                                                                         16    32
                                                            file size b                                          file size b                                                        file size b


Figure 7: Monotone dilution, item by item, Claude Haiku 4.5: compliance of the relevant items of
the b = 40 file in that file and in every larger file of the same pool, with 95% task-cluster bootstrap
bars.




                                                                                                                 33
                                                  N = 200                            N = 800                                  N = 3200
                                 1.0                                 1.0                                     1.0




compliance of the b = 40 items
                                 0.8                                 0.8                                     0.8


                                 0.6                                 0.6                                     0.6


                                 0.4                                 0.4                                     0.4


                                 0.2                                 0.2                                     0.2


                                 0.0                                 0.0                                     0.0
                                       40          80            0
                                                                20         40   80         0
                                                                                          20
                                                                                                    0
                                                                                                   40
                                                                                                         0
                                                                                                        80         40   80    0
                                                                                                                             20
                                                                                                                                   0
                                                                                                                                  40
                                                                                                                                             0
                                                                                                                                            80    00    00
                                                                                                                                                 16    32
                                                  file size b                        file size b                              file size b


                                            Figure 8: Monotone dilution, item by item, Claude Sonnet 5.5, as in Figure 7.




                                                                                     34
D.2                       Dilution
Purpose. Assumption 1 says that compliance with one instruction does not increase as the file
grows. The dilution experiment measures the compliance curve q(n) of 24 model configurations on
a published instruction-density benchmark, with no model calls of our own.

Data. The IFScale generations (Jaroslawicz et al., 2025): 5,993 reports from 24 model configura-
tions with n ∈ {10, . . . , 500} keyword instructions and 5 seeds. The repository has no license and
the paper is CC BY-NC-SA 4.0, so the raw generations stay local and only aggregates are reported.

Design. Every generation is re-scored with our labels; 52 generations that paste the keyword
list are dropped. Per configuration we fit M (n) = n q(n), the number of followed instructions, and
report M (500)/500, the compliance at n = 500. The fitted capacity K of the corrected curve fit
sets the class: weak K < 100, mid 100–350, strong K > 350.

Preregistered call. Descriptive only: M (500)/500 is expected between 0.07 and 0.69 in all 24
configurations, with the late/early slope ratio of M (n) below 0.1 in the four weak configurations
and the hyperbola g(x) = 1/(1 + x) the AIC-best form only in the weak class.

Deviations. The fitted K places 6 configurations in the weak class, 5 in the mid class and 13 in
the strong class; the plan projected 4, 8 and 12. The slope ratio is below 0.1 in 2 of the 6 weak
configurations, and the hyperbola is AIC-best in 4 of the 6 weak configurations and in none of the
others. One configuration, llama-4-scout, falls just below the planned 0.07 floor at 0.067.

Results. Compliance at n = 10 is 0.92–1.00 in every configuration. M (500)/500 lies in [0.067, 0.689]
and is below 1 in 24 of 24 configurations (Table 5): no configuration follows its instructions in
proportion to their number at n = 500, and the strongest configuration follows fewer than 0.7 of
them. The curve q(n) is nonincreasing for every class (Figure 9). The hyperbola of the logit case
fits only the weak configurations; the monotone dilution Assumption 1 needs no particular curve
and holds throughout.
                           weak: 6 configs                         mid: 5 configs                     strong: 13 configs
                1.0             llama-4-scout (K=34)   1.0                                  1.0
                                                                                                                                                               0.5




                                                                                                                                   late/early slope of M(n)
                                gpt-4o (K=81)
                                gpt-4.1-nano (K=99)
                0.8                                    0.8                                  0.8                                                                0.0




q(n) = M(n)/n
                                                                                                                                                              −0.5
                0.6                                    0.6                                  0.6
                                                                                                                                                              −1.0
                0.4                                    0.4                                  0.4
                                                                                                                                                              −1.5
                0.2                                    0.2       qwen3-235b-a22b (K=161)    0.2       gpt-4.5-preview (K=376)
                                                                                                                                                              −2.0   weak
                                                                 deepseek-r1-0528 (K=229)             claude-3.7-sonnet (K=613)                                      mid
                                                                 grok-3-mini-beta (K=329)             o3-high-reasoning (K=1607)                                     strong
                                                                                                                                                              −2.5
                0.0                                    0.0                                  0.0
                      0       200         400                0          200         400           0          200          400                                           config (sorted)
                            n instructions                          n instructions                       n instructions


Figure 9: Dilution: q(n) = M (n)/n against n for the lowest-, median- and highest-K configuration
of each class (three left panels), and the 24 late/early slope ratios sorted, with 95% seed-bootstrap
bars and the 0.1 reference line (right).




                                                                                            35
Table 5: Dilution: fitted capacity K, class, AIC-best curve form and compliance M (500)/500 at
n = 500, per configuration.
          configuration                               K    class    best form     M (500)/500
          llama-4-scout                               34   weak     power            0.067
          claude-3.5-haiku                            52   weak     hyperbola        0.085
          gpt-4o-mini                                 61   weak     hyperbola        0.104
          gpt-4o                                      81   weak     hyperbola        0.154
          llama-4-maverick                            87   weak     power            0.096
          gpt-4.1-nano                                99   weak     hyperbola        0.162
          qwen3-235b-a22b                            161   mid      exponential      0.209
          gpt-4.1-mini                               202   mid      exponential      0.272
          deepseek-r1-0528                           229   mid      exponential      0.309
          gemini-2.5-flash-preview                   281   mid      exponential      0.342
          grok-3-mini-beta                           329   mid      exponential      0.364
          gpt-4.5-preview                            376   strong   exponential      0.430
          claude-opus-4                              428   strong   linear           0.446
          claude-sonnet-4                            504   strong   linear           0.429
          gpt-4.1                                    526   strong   linear           0.489
          claude-opus-4 (high reasoning)             602   strong   exponential      0.521
          o4-mini                                    611   strong   logistic         0.344
          claude-3.7-sonnet                          613   strong   linear           0.527
          claude-sonnet-4 (high reasoning)           648   strong   logistic         0.399
          o3                                         845   strong   logistic         0.516
          grok-3-beta                               1012   strong   linear           0.619
          gemini-2.5-pro-preview                    1274   strong   linear           0.666
          gemini-2.5-pro-preview (high reasoning)   1333   strong   linear           0.689
          o3 (high reasoning)                       1607   strong   logistic         0.628


D.3    Regret
Purpose. Theorem 2 bounds the edit-cap term of ETC-m from above and Theorem 3 bounds every
policy from below, both of order (N/m)L. The regret experiment runs ETC-m on the instances
of Theorem 3 and checks both bounds and the order. It is a verification of the theorems, not an
empirical test; no dataset has an edit cap. No data and no model calls.

Design. The instances are those of Theorem 3: N identical items, a = 0.02, θg(a) = 0.9, p = 0.3,
c = 1, κ = 0.004, B = 10, r1 = 1, noiseless gains, with g(x) = 1/(1 + x) of Appendix B; S ⋆ = {1}
and every cell is exact. Grid: N ∈ {16, 32, 64, 128, 256}, m ∈ {2, 4, 8, 16}, L ∈ {10, 20, 40}, 60 cells.
ETC-m is Algorithm 1 with the estimator of Appendix C.5, under tied loads θi = λai . Regret
is exact wherever the schedule fixes the file, so the only random element is the committed file.
The cap term is the regret of the first epoch of every exploration batch plus the transition; the
learning term is the later exploration epochs plus the commit phase. n0 = ⌈8 ln(6N T )/pmin ⌉ and
T = L(2J + ⌈(s + nB )/m⌉) + 4n0 J are solved as a fixed point. The lower bound is (∆L/2)(nm − 1)
with nm = ⌊N/m⌋ and ∆ = R(S ⋆ ).

Preregistered call. The ratio of the cap term to the lower bound lies in [1, 4(∆max /∆)(1 + m(1 +
nB /s)/(2N ))] in every cell with N ≥ 4m, and the log-log slope of the cap term on N/m is 1.0 ± 0.1
at each L. A ratio below 1 refutes the bound or the simulator; a slope outside the band refutes the
order N/m.



                                                    36
Deviations. None. Gains are observed without noise and η = 1; the pool has no spurious
candidates, so ε is unused.

Results. Both calls pass. Over the 51 cells with N ≥ 4m the ratio to the lower bound is 4.08–5.38,
inside the interval in every cell (Table 6); the cap term is under the upper bound in all 60 cells,
and ETC-m committed to S ⋆ in every cell. The log-log slope of the cap term on N/m is 1.058
[1.029, 1.088] with R2 = 0.997 at each L, over a span of a factor 192 in the cap term (Figure 2).
The ratio does not depend on L and falls toward 4 as N grows, the constant of Theorem 2.
    The three parameters move the cap term as the bounds predict. More candidates increase the
cost, because the policy must test more instructions. A larger edit cap decreases the cost. Longer
epochs increase the time that the policy must keep each test batch.

Table 6: Regret experiment: cap-term regret of ETC-m over the lower bound (∆L/2)(nm − 1),
with the plan’s upper limit 4(∆max /∆)(1 + m(1 + nB /s)/(2N )) in parentheses. The ratio does not
depend on L. Cells with N < 4m are outside the call.
                       N       m=2           m=4           m=8           m = 16
                       16    4.35 (7.77)   4.83 (8.05)    N < 4m        N < 4m
                       32    4.20 (6.18)   4.42 (6.33)   5.02 (6.61)    N < 4m
                       64    4.13 (5.39)   4.26 (5.46)   4.57 (5.61)   5.38 (5.90)
                       128   4.09 (5.00)   4.19 (5.03)   4.40 (5.10)   4.87 (5.25)
                       256   4.08 (4.80)   4.15 (4.82)   4.32 (4.85)   4.66 (4.93)




                                                  37

