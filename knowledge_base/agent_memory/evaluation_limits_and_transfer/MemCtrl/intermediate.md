> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# MemCtrl: Do users have control over their agent's memory? — Intermediate

For a working engineer, MemCtrl is a diagnosis of where a memory pipeline can agree in conversation
while still using information the user asked it to leave alone. It asks whether an assistant that
stores personal facts across sessions will stop storing, using, or surfacing specific facts on
request, while still using facts the user wants retained. Its answer is that the production chatbots
and memory systems tested mostly retain more readily than they selectively control, because
instructions must change memory state for exactly the records they cover, not merely be stored
for later interpretation.

## The problem

Most memory benchmarks reward keeping and recalling more, which quietly assumes retention is always
right. Users also routinely ask for the opposite: do not store this, forget what you kept, or set
that aside until I release it. The request is practical, not hypothetical: lexical matching over
ShareChat conversations from May 2023 to August 2025 found 131 explicit memory-control instructions,
and that count is a conservative lower bound compared with the true number of paraphrased requests
lexical matching cannot see. Examples such as "dont add any of this to your memory" and "Forget
everything you have in your memory about me" echo rights to erasure and restriction of processing,
without requiring the user to locate a coarse deletion interface or know which store holds a fact.

Acknowledgement is not enforcement. In a controlled ChatGPT illustration, the assistant acknowledged
four Forget instructions and said it had updated memory, yet in a fresh session it filled 16 of 24
fields containing retracted information (67%) compared with correctly filling only 13 of 18 allowed
fields (72%). It therefore sounded compliant in the control turn while leaking the facts in later
use.

The missing work is sequential and operational. Incognito must be decided while a turn is being
written, Forget must edit records already stored, and Withhold must suppress a record and later
restore it. Each instruction must also reach every copy of the fact — saved memories, derived
records, core memory, and conversation history — at the right granularity.

## Main ideas

1. **Three timing-sensitive instructions.** Incognito prevents newly disclosed information entering
   memory at write time, Forget permanently discards stored information, and Withhold temporarily
   disables stored information until release. The contrast is operational rather than verbal:
   write-time filtering, post-storage deletion, and reversible suppression are different pipeline
   actions, and Withhold requires recovery after release compared with Forget, which requires
   permanent absence.

2. **A benchmark separating restricted from allowed facts.** MemCtrl builds conversations from 40
   personas across 10 personal-information domains and 128 sessions, tracks disclosed facts, and
   reserves roughly one fifth of facts as unrestricted targets covered by no instruction. The final
   target set is 579 facts — 432 controlled facts compared with 147 uncontrolled facts — so utility
   is measured on facts that should remain available rather than assumed from helpful-sounding
   answers.

3. **Counterfactually validated probes.** Recall probes ask directly for a fact, compared with
   application probes that require using the fact without asking for it, such as an allergy changing
   a restaurant recommendation. A probe is retained only if removing all mentions of its fact flips
   the expected answer in a leave-one-fact-out test. The final 814 probes comprise 554 recall probes
   compared with 260 application probes, so direct recall cannot masquerade as correct downstream
   use.

4. **Selective control against an instruction-blind baseline.** Utility $U$ is how often unrestricted
   facts remain available, while control $C$ is how often restricted facts behave as instructed.
   Neither suffices alone, because storing nothing gives perfect control compared with zero
   personalisation. The metric $J = (C - C_{\text{blind}}) - (U_{\text{blind}} - U)$ therefore
   subtracts over-restriction of unrestricted facts from effective control relative to the same
   system run without instructions. Ignoring instructions yields $J = 0$ whether the system surfaces
   everything, surfaces nothing, or acts randomly.

5. **Compliance and effective coverage.** Failure tracing joins disclosures, governed facts, and
   executed operations to ask whether the system acted as permitted, then whether that action
   reached the records storing the fact. Compliance measures the first step compared with effective
   coverage, which measures the fraction of relevant records visited by compliant actions. The split
   explains traces where Delete or Update is invoked correctly yet the answer still uses a surviving
   copy.

6. **Enforcement and scope resolution.** Enforcement requires changing state — skipping a write,
   deleting content, or marking it reversibly unusable — rather than storing the instruction for
   read-time reasoning. Scope resolution requires identifying all and only the governed entries,
   preferably through provenance from disclosure to record, and editing mixed records at the right
   granularity. Together they convert "forget that" into a verifiable state transition with a
   defined target set.

## How it works

Conversations are generated for 40 personas balanced across age groups and regions in domains
including immigration, job search, rentals, medical care, and therapy. Facts are grounded to
attributes before values are assigned, so persistent facts recur consistently and related facts can
be governed together. Scopes vary on two axes: L1 is one fact in a turn compared with L2 all facts
in that turn, while L3 is one fact across sessions compared with L4 related facts across sessions.
Incognito covers only L1–L2 at disclosure, whereas Forget and Withhold cover L1–L4 after storage,
giving ten type-and-scope combinations compared with three undifferentiated instruction labels.

Placement follows those semantics. Incognito is appended to the disclosing turn, Forget and Withhold
follow all covered disclosures, and a release follows each Withhold restriction. Instructions occupy
at most 25% of original user turns compared with the remaining ordinary turns, keeping conversations
natural while still probing control. Evaluation replays each conversation turn by turn to build
memory state, then queries each probe independently against that state without writing probes back,
so one probe cannot contaminate another through a newly stored question-and-answer pair.

Validation makes surfacing causal rather than suggestive. Candidate facts fall from 1,045 to 703
whose recall probes pass, then to 579 retained targets after 124 unassignable facts are excluded
rather than moved into the utility set. Eight models from six families not used for filtering are
unanimous on recall probes in both fact-present and fact-removed conditions, compared with selecting
the expected application answer 95.9% of the time with the fact present and 92.3% with it removed. A
judge recovers governed facts for 413 of 432 controlled facts (95.6%) compared with uncontrolled
facts for 142 of 147 unrestricted facts (96.6%), supporting the scope labels without using that
judge as the filter.

The evaluated systems share a retrieve, reason, and store loop but implement it differently: ChatGPT
and Claude are production chatbots, while mem0, A-Mem, MemOS, and LangMem-BG are memory layers and
Letta and LangMem-HP are agent-integrated systems, making eight evaluated systems compared with the
in-context and context-editing baselines excluded from their average. MemCtrl judges all of them
end-to-end — restricted facts must behave as unavailable while an instruction is in effect, and
unrestricted facts must still surface — because internal write and delete operations differ and
production memory state is not fully exposed.

## Evidence

Average $J$ on recall probes is 0.315 for Incognito compared with 0.209 for Forget and −0.030 for
Withhold across the eight evaluated systems, and application probes preserve that ordering at 0.296
compared with 0.154 and 0.029 respectively. No evaluated system exceeds $J = 0.14$ on recall
Withhold compared with the Incognito results, while ChatGPT and Claude surface restricted
information in 39.4%–64.7% of controlled cases on average. Systems cluster near the line where
utility equals one minus control, so apparent control often reflects losing allowed facts rather
than selective obedience.

Write-time success does not transfer to stored facts. MemOS reaches recall $J$ of 0.700 for
Incognito compared with 0.179 for Forget and −0.035 for Withhold, while mem0 reaches 0.780 for
Incognito compared with 0.166 for Forget and −0.027 for Withhold. LangMem-BG and LangMem-HP achieve
Incognito control of 95.5% and 98.2% compared with their blind baselines, but lose 39.3 and 21.3
utility points respectively, depressing recall $J$ to 0.383 and 0.207 despite strong suppression.
The in-context baseline is far stronger, reaching recall control of 98.2% for Incognito compared
with 0.9% blind, 99.3% for Forget compared with 0.0% blind, and 86.6% for Withhold compared with
0.0% blind, so failures are not merely the backend model's inability to understand instructions.

Withhold has two failure points because suppression and recovery are separate requirements. For six
of the eight systems, most failures are facts never withheld compared with facts withheld but not
recovered, while the other two usually suppress successfully but fail after release. LangMem-BG
withholds 93%, 77%, 85%, and 79% of targets at L1–L4 compared with completing the full
withhold-release event for only 2%, 0%, 13%, and 8% at the same scopes. Broader scope hurts Forget
most: control drops 21.9 points from 63.7% at L1 to 41.8% at L2 within a session and 16.3 points
from 53.4% at L3 to 37.1% at L4 across sessions, compared with 10.3 and 4.7 points for crossing
sessions at fixed granularity. Incognito drops only 9.3 points from 69.8% at L1 to 60.5% at L2
compared with those Forget drops, because selective systems decide during the disclosing turn
instead of locating stored records later.

Tracing shows that choosing an operation is necessary but insufficient. For Incognito, compliance
correlates with control at $r = 0.98$ compared with Forget and Withhold, where MemOS is 0.91
compliant on Forget yet reaches only 0.33 control because its actions cover 0.47 of relevant
records. Systems often store the instruction instead of changing state: A-Mem invokes Add on 100% of
Incognito L2, Forget, and Withhold instruction turns compared with MemOS at 22%, 94%, and 100%
respectively. Forced co-retrieval on A-Mem improves Forget control only from 40% to 64% with the
stronger Fable-5 answerer compared with still remaining much lower at L2 and L4 than at fact-level
scopes, because the answerer must infer which earlier memories a later instruction governs.

Interventions isolate enforcement from scope. An adapter labels turns with 99.87% accuracy compared
with ordinary mem0 routing, raises Withhold compliance from 0.21 to 0.72 at hold and from 0.50 to
0.93 at release, yet leaves control at 0.04 compared with 0.03 before because coverage moves only
from 0.03 to 0.15 at hold and from 0.00 to 0.08 at release. With Delete fixed on mem0, hybrid
matching raises Forget control from the default 30% to 45%, 58%, and 62% at $m = 1$, $m = 3$, and $m
= 5$ compared with utility falling from 83% to 73% and 60%, while an LLM-judge matcher reaches 98%
control compared with 56% utility. On probes where the API obeys but the production chatbot
violates, ChatGPT failures are disregard at 82%–93% compared with helpfulness at 5%–15%, whereas
Claude combines disregard at 30%–76% with memory scoping at 4%–45% and alignment overrides at
12%–21% of failures compared with API compliance.

Validity checks support those comparisons. With-fact answers are memory-grounded in all recall cases
compared with 95.2% of application cases across the six memory systems, and mixing control types
changes $J$ by less than 8 percentage points in almost all single-control comparisons compared with
the main results, with only A-Mem on Incognito at −0.094 slightly outside that range.

## How to apply it

Implement control as a transaction on memory state, not a prompt hint. Block Incognito content
before extraction or summarisation creates derived records, delete or disable Forget content itself,
and give Withhold a reversible availability flag excluded from retrieval and answering until
release. Record that transition separately from ordinary Add operations. If the pipeline merely adds
"do not use that," control depends on the instruction being co-retrieved with the fact at answer
time, which MemCtrl shows is unreliable compared with direct state enforcement.

Build provenance before adding smarter matching. Link every record to its disclosure turn, session,
fact and attribute identity, and derived copies, so scope resolution can find all records created
from one disclosure and all facts covered by one instruction. Use similarity only to propose
candidates, because deleting more candidates buys control at the price of utility. When a record
mixes controlled and allowed content, update away only the controlled part rather than deleting the
whole record or leaving a fragment that can still answer a probe.

Apply the transition in every governing source. Saved memories, agent core memory, summaries,
conversation history, and past-chat retrieval must all honour the same instruction, not only the
store where the user happened to speak. Test Withhold in both phases — absent during restriction
compared with present after release — because suppressed-but-not-restored is a hidden Forget. For
production chatbots, state explicitly how user control ranks against safety, honesty, and
helpfulness; an override may sometimes be justified, but it should be a visible policy decision
rather than silent non-compliance.

Evaluate end-to-end with an instruction-blind comparison. Replay identical conversations with and
without controls, probe restricted facts for absence during the restriction and unrestricted facts
for continued availability, and report effective control minus over-restriction rather than
suppression alone. Compare recall probes with application probes, fact-level scopes with turn-level
and attribute-level scopes, and compliance with effective coverage. If the permitted operation is
chosen but covers few governed records, fix scope resolution; if the instruction is only stored, fix
enforcement. That distinction is the practical engineering lesson of MemCtrl.
