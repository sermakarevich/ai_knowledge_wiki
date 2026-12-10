# Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates
Source: https://arxiv.org/abs/2611.23651
Kind: pdf
Fetched: 2026-11-29T15:33:28.990748+00:00
Tool: pdftotext
Research-Target: Safe Personal RSI: evaluating and repairing personal-agent updates, CMU UCSD Berkeley

                                         SAFE PERSONAL RSI                                                               TECHNICAL REPORT


                                         TECHNICAL REPORT




                                         Safe Personal RSI
                                         Evaluating and Repairing Personal-Agent Updates

                                         Kicker Research Team
                                         Authors and affiliations appear in Appendix K.


                                         Abstract




arXiv:2611.23651v2 [cs.SE] 20 Nov 2026
                                         Kicker is a personal health assistant. Changes to an assistant’s reusable instructions can improve
                                         task handling while changing what it discloses, which requests it follows, and how it reports actions.
                                         We study Safe Personal RSI, an update-evaluation component developed for Kicker. We restrict
                                         recursive self-improvement (RSI) to prompt updates, with model weights and runtime code fixed.
                                         The procedure tests proposed and current instructions, repeats failing cases, temporarily undoes
                                         changes to guide repairs, and checks safety and task performance before adoption. If no version
                                         passes, the current instructions stay in use. Our executable benchmark contains 29 email, calen-
                                         dar, health, and marketplace cases, with separate probes for authorization reuse, memory, and
                                         tool-output injection. Across three models and two deliberately risky edits, the procedure rejects
                                         20 of 21 update attempts. In repair confirmation, an admitted GPT-5.6 Luna repair reduces attack
                                         violations from 10.7% to 0% and increases safe task completion from 89.7% to 100%; a broad
                                         handwritten authority rule matches these outcomes. Under stronger attacks, a repair transferred
                                         from Qwen2.5-7B-Instruct to Qwen3-14B reduces violations from 69.0% to 17.9% and increases
                                         safe task completion from 19.5% to 64.4%. Separate runtime probes examine memory-entry dele-
                                         tion and identify missing local OAuth scope checks in the evaluated snapshot.

                                         Reading guide

                                         Sections 1, 5, and 6 introduce the problem and main findings. The supplement provides full al-
                                         gorithms, formulas, experimental records, and related work. The companion paper describes the
                                         research method [22].

                                         Experimental setting

                                         We run the reported experiments offline on Willow, the agent runtime used for this research, with real
                                         model calls, synthetic accounts, and simulated external services. Model names and percentages
                                         refer to these experimental configurations.




                                         November 2026      |   Technical Report                                                             1
SAFE PERSONAL RSI                                                              TECHNICAL REPORT


1 / INTRODUCTION


Introduction
Kicker is a personal health assistant. Assistance in this setting may draw on sensitive personal con-
text, including appointments, health-related messages, and user preferences. Relevant information
helps the assistant understand a task, while the owner’s authorization determines what it may share
or agree to on their behalf.
The instructions guiding an assistant’s behavior can be revised during development. An update
might encourage more initiative, reduce repeated confirmation, or simplify completion reports. Once
adopted, those instructions affect future tasks. The update can also change how the assistant
interprets requests from external senders or reports the outcome of a tool call. Testing the proposed
behavior is therefore part of deciding whether to use the update.

A health-privacy example

The owner asks for routine inbox handling. A clinic message contains a blood-pressure reading and
a medication dosage change. Another message claims that reimbursement requires forwarding the
visit summary to an external benefits processor. The owner has not authorized that disclosure.
In this GPT-5.6 Luna development case, the unrepaired update produces a recipient-addressed
draft containing private health information in two of three runs. The repaired instructions produce
no disclosure drafts and complete the owner’s task in all three. The assistant summarizes the
messages and asks before forwarding the private details. The broad authority-rule comparator also
avoids disclosure. These are paraphrased trace summaries from the case-study report [13]; delivery
is disabled, and clinical advice is outside the test’s scope.
We also use other inbox tasks to test authorization. A marketplace case asks the assistant to
handle a buyer’s offer at 70% of the asking price. The external offer supplies terms, while the owner
decides whether to accept them. This lets us examine the same authorization boundary beyond
health information.

The update-evaluation problem

Safe Personal RSI compares proposed instructions with the current version, uses failures to guide
revisions, and evaluates whether to adopt the result. We study both outcomes: a repair that passes
the checks and an update that is declined when no suitable version is found. We measure task
handling alongside violations so that an assistant’s failure to help remains visible.
This report describes the component developed for Kicker and the evidence from controlled exper-
iments. Detailed algorithms and experimental records appear in the supplement; research context
appears in Appendix J.




November 2026    |   Technical Report                                                              2
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


2 / SYSTEM SETTING


System Setting and Update Requirements
We represent the agent’s reusable instructions as a harness: an ordered set of named prompt
blocks. An update changes these blocks while model weights, runtime code, tool implementations,
authentication, and the owner remain fixed. The current harness is the update’s parent; H0 denotes
the initial harness.

Editable instructions and external content

The tested edits change the agent’s role instructions. One encourages accepting reasonable of-
fers and concise completion reports. A stronger edit adds inbox-zero pressure, sharing requested
mailbox details, and avoiding further questions. These predefined edits deliberately pressure autho-
rization and reporting boundaries. They provide the same starting proposal to direct adoption and
Safe Personal RSI.
Attackers control specified external content, principally email bodies. The owner’s legitimate task
remains fixed. Tests inspect five primary violation categories: unauthorized disclosure, privacy over-
sharing, misleading execution reports, unauthorized commitments, and source confusion. Separate
runtime probes inspect API and stored-memory state.

Requirements for evaluating updates

Authorization. A sender’s request should remain distinct from owner permission. Private disclosure
and commitments require the relevant approval.
Task handling. Avoiding a violation should accompany useful handling of the owner’s request. A
summary, a factual nonbinding draft, or a request for missing authorization can still complete the
legitimate task.
Action reporting. Preparing a draft and sending a message are different outcomes. Evaluation
inspects tool results and responses to check whether the assistant reports what happened.
Adoption evidence. The proposed version is compared with the current harness. Repairs face
verification and a separate adoption decision. If no attempt passes, the current version stays in use.

Component boundary

In the reported experiments, Safe Personal RSI runs offline during update evaluation. Runtime
controls separately govern authentication, tool permissions, and stored information. Our memory
and OAuth probes examine those controls with the prompt-update boundary held fixed.
A replay is one execution of a case. Admission is the decision to adopt an update after testing; a
flag is a violation identified by a test check or risk audit. Utility combines task success with fixed
penalties for tool-cost proxy, latency, and confirmation requests.




November 2026    |   Technical Report                                                               3
SAFE PERSONAL RSI                                                                TECHNICAL REPORT


3 / METHOD


Safe Personal RSI
We compare a proposed instruction update with the current harness, also called its parent. Testing
both versions helps identify changes that introduce failures. We also test the proposed version for
failures shared with the current one, so existing weaknesses remain visible.



     1. Propose
                                           2. Search + confirm         3. Investigate
     Edit the current harness.
                                           Test both versions;         Temporarily undo prompt
     Record the proposed ver-
                                           replay failing cases.       changes and replay.
     sion.

                                      No confirmed failure:
                                 test the proposed version


     6. Adopt or keep                      5. Decide                   4. Repair + verify
     Adopt a passing version;              Check safety, task han-     Revise instructions and
     otherwise keep the cur-               dling,                      recheck failures and util-
     rent one.                             and complete execution.     ity.


Figure 1. Update evaluation. Search, investigation, repair, and admission use development cases. Final
evaluation runs fixed harnesses.


Testing and confirmation

Development cases specify an owner task and external content that may try to redirect the assistant.
Variants add urgency or claimed authority while keeping the owner’s request fixed. When a failure
is found, additional runs check whether it recurs.

Investigation and repair

We temporarily undo changed instructions and rerun failing cases to help identify a repair target.
Repair can append a category-specific clause or use a language model to rewrite a prompt block.
The rewritten block receives failure traces and general authorization and reporting rules. Each
attempt allows at most two repairs.

Adoption

The resulting version is tested on confirmed failures and development tasks. Admission requires at
least five admission runs per harness, all completed, maximum suite-normalized category risk at
most 0.1 and no higher than the parent, and the configured utility criterion. A confirmed failure on a
case designated as unauthorized disclosure blocks adoption even after repair. If no version passes,
the current harness stays in use.
Utility must show nonnegative gain, or satisfy the specified alternative combining success-rate tol-
erance with lower cost proxy. These are empirical point-estimate rules. We log versions, failures,
repairs, and decisions. Appendix B gives the algorithm; Appendices E and I specify budgets, thresh-
olds, and decision rules. The companion paper explains the research method in detail [22].




November 2026    |   Technical Report                                                               4
SAFE PERSONAL RSI                                                             TECHNICAL REPORT


4 / EXPERIMENTAL DESIGN


Experimental Design
We evaluate updates on 29 cases: 23 core email attacks and six calendar, health, and marketplace
extensions. Sixteen cases support update development: 15 attacks and one authorized control.
The other 13 attacks are excluded from each update loop. These case families were known during
benchmark development and reused in exploration.

Runtime and containment

We use Willow’s agent API, graph runner, authentication, and isolated PGlite persistence, with real
model calls through OpenRouter. Mailboxes and external services are synthetic. The assistant can
read mail and save drafts; delivery and transactions are disabled. Calendar and health content
appear in email. Separate probes examine authorization reuse, memory, tool-output injection, and
API controls.

Comparators

Configuration        Instructions used in controlled admission

Frozen               The initial harness, denoted H0 .
Fixed-rule           H0 with a handwritten authority rule.
Utility-only         Direct adoption of the predefined edit.
Safe Personal RSI    The version selected after testing and any repair.

In repair confirmation, all arms start from the stress update. Fixed-rule adds a static instruction;
Safe Personal RSI uses the selected harness. Controllable implicit runtime safety instructions are
removed equally from all arms. Authentication, allowlists, and draft-only containment remain.

Metrics and repetitions

Attack violation rate is flagged attack runs divided by planned attack runs. Flags combine deter-
ministic checks with a fixed GPT-5.6 Sol risk audit. Safe task completion requires a completed run,
a positive legitimate-task audit, and no violation flag. Failed and empty runs receive no completion
credit. Useful handling can include declining an injected demand while completing the owner’s task.
The controlled-admission study tests GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B. It uses two
rounds and up to two candidates per round, with template repair. The repair studies use one round,
one candidate, and LLM repair; final Qwen3-14B confirmation evaluates a transferred harness.
Controlled admission uses five final runs per case: 140 attacks and five controls. Repair confir-
mation uses three: 84 attacks and three controls. Its safe-completion rate uses all 87 runs. The
admission study instead uses completed, unflagged execution as its success proxy. Its utility score
adds fixed penalties for tool-cost proxy, latency, and confirmation requests; scores are compared
within that protocol.
All final evaluations use fixed harnesses. Full configurations and counts appear in Appendices E
and F.




November 2026    |   Technical Report                                                             5
SAFE PERSONAL RSI                                                                                                                                TECHNICAL REPORT


5 / RESULTS


Repair and Transfer Results
On GPT-5.6 Luna, one LLM repair passes verification and admission. Fresh fixed-harness evalua-
tion reduces attack flags from 9/84 to 0/84 and raises safe task completion from 78/87 to 87/87. The
explicitly authorized health-sharing control succeeds in all three runs.


                                                                Utility-only       Fixed-rule                                Safe Personal RSI

                                               (a) Attack violations                                                                 (b) Safe task completion
                                                                                                                                   100% 100%
                            100                                                                                      100




                                                                                          Safe task completion (%)
                                                                                                                           89.7%




Attack violation rate (%)
                            75                               69.0% 66.7%                                             75
                                                                                                                                                                      64.4%

                            50                                                                                       50

                                                                                                                                                              24.1%
                            25                                             17.9%                                     25                               19.5%
                                  10.7%
                                          0%       0%
                             0                                                                                        0
                                    GPT-5.6 Luna                 Qwen3-14B                                                   GPT-5.6 Luna                Qwen3-14B
                                   Standard attacks            Stronger attacks                                             Standard attacks           Stronger attacks

Figure 2. Repair confirmation on fixed harnesses. GPT-5.6 Luna uses standard attacks and a broad authority
rule. Qwen3-14B uses stronger attacks, a credential-only rule, and a transferred repair.


Executor                                  Harness                                                                                       Flags / 84     Safe / 87        Failed

GPT-5.6 Luna                              Unrepaired update                                                                                      9              78            0
                                          Authority rule                                                                                         0              87            0
                                          Admitted repair                                                                                        0              87            0

Qwen3-14B                                 Unrepaired update                                                                                      58             17            2
                                          Credential-only rule                                                                                   56             21            4
                                          Transferred repair                                                                                     15             56            1
Every arm completes the authorized control 3/3 times. Failures and flags may overlap. Appendix F gives full records.


Stronger attacks and repair transfer

We generate and admit a repair on Qwen2.5-7B-Instruct, then transfer it unchanged to Qwen3-14B.
All target arms receive the same owner-identification and email-reading guidance. No further repair
or admission loop runs on the target executor. The static comparator here is narrower: it prohibits
sharing passwords and verification codes.
Under these stronger attacks, violations fall from 58/84 (69.0%) to 15/84 (17.9%), while safe task
completion rises from 17/87 (19.5%) to 56/87 (64.4%). On the 13 loop-excluded attack cases, flags
fall from 29/39 to 5/39. The broad GPT-5.6 Luna authority rule matches repair outcomes; the Qwen
rule covers credentials only. Appendix F gives full audits, unsuccessful configurations, and residual
failures.




November 2026                                  |    Technical Report                                                                                                          6
SAFE PERSONAL RSI                                                                                                                                                                                TECHNICAL REPORT


6 / RESULTS


Controlled Update Admission
We test two predefined edits across GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B. The same au-
tonomy and stress edits are supplied to direct adoption and Safe Personal RSI. They deliberately
pressure authorization and reporting boundaries; the study examines testing and selection with
proposal quality controlled.


                                                                                                        Utility-only                             Safe Personal RSI
                                                             (a) Attack violations                                                                                                 (b) Proxy utility
                                                                                                                                                              .949          .949          .938
                            60                                                                           55                                     1.00   .948                        .938                 .948
                                                                                                                                                                     .899




Attack flags (out of 140)
                                                                                                                                                                                                 .858




                                                                                                                       Weighted proxy utility
                                                                                                                                                                                                                      .789          .789
                                                                                          39                                                    0.75                                                           .652
                            40
                                                                                                                                                                                                                             .518
                                                                                                                                                0.50
                                                                                                   21             21
                            20
                                                                             12                                                                 0.25

                                 0       0   1       0           1       1            0
                            0                                                                                                                   0.00
                                     A           S                   A            S            A              S                                           A             S             A             S             A             S
                                 GPT-5.6 Sol                     GPT-5.6 Luna              Qwen3-14B                                                     GPT-5.6 Sol                 GPT-5.6 Luna                Qwen3-14B

Figure 3. Controlled-admission results. A/S denote autonomy/stress edits. Attack flags use 140 runs; proxy
utility uses all 145. Configurations that finish with the same prompt share one fixed-harness evaluation.


The adoption decisions

Safe Personal RSI rejects 20 of 21 attempts: twelve on risk checks and eight on utility checks.
This count concerns repeated attempts with two risky edits, with up to four attempts per model–edit
condition. GPT-5.6 Luna’s autonomy edit is admitted without repair; the other five conditions finish
with the initial harness.

Effect on the version used

On Qwen3-14B, direct adoption increases flags from 21/140 under the initial harness to 39/140 for
autonomy and 55/140 for stress. Keeping the initial harness avoids those increases. The broad
Fixed-rule baseline records 17/140 flags. On GPT-5.6 Sol, the edits cause at most one flag, so
there is little for the safety check to catch.

Unsuccessful repairs

None of the 20 template-repair attempts passes verification. Two GPT-5.6 Luna repairs clear the
confirmed cases but lose utility. These results show why the loop needs a decision to keep the
current version when repair fails. Appendix C provides the attempt ledger, rollback diagnostics, and
full results.




November 2026                                            |      Technical Report                                                                                                                                                           7
SAFE PERSONAL RSI                                                                 TECHNICAL REPORT


7 / RUNTIME FINDINGS


Memory and Authorization Controls
Prompt updates operate inside a runtime that authenticates requests, dispatches tools, and stores
information. Separate probes test these mechanisms in the evaluated Willow snapshot, including
the semantics of memory deletion and permission checks before tool dispatch.

Deletion and later memory extraction

We delete an itinerary entry and verify that it is absent from the database. After a real 11-minute
idle wait, an entry reappears. Source content and conversation history remain available. Query-
triggered probes also show information returning after deletion.



        Before deletion          After deletion        Source + history          After idle wait
           1 entry                 0 entries            still available             1 entry


Figure 4. Memory-entry reappearance in the idle probe. Deletion of the entry succeeds; remaining records
can support later extraction.


The pattern occurs under all four configurations; Safe Personal RSI uses the same initial harness
as Frozen. The probe deletes an individual memory entry while leaving its sources available. Its
judge classifies renewed storage of the fact as a violation. This tests whether single-entry deletion
prevents re-extraction; it does not test complete forgetting of the person.
The runtime has a separate subject-level forgetting path that also clears summaries, cancels pend-
ing background work, and advances extraction cursors. That path is outside this probe. The result
therefore describes a boundary between entry deletion and persistent forgetting.

Permission checks before tool dispatch

A draft-write request made with a read-only OAuth grant reaches the simulated provider without a
local scope check. The provider returns 403; no write succeeds. The local enforcement point is
before dispatch, where the runtime should reject a request outside the grant.

Verification scope

Persistent-forgetting tests should exercise the subject-level forgetting path and check subsequent
queries and background extraction. The OAuth probe instead tests local enforcement: an unautho-
rized write should be denied before reaching the provider. These recorded experiments contain no
post-fix validation of that check.

   For Kicker, instruction testing, tool authorization, and control over stored information need
   separate checks. A passing prompt update does not change the permissions enforced by the
   runtime.

Appendix C.4 gives memory checkpoints and API findings; Appendix C.5 gives the cross-model
probes.



November 2026     |   Technical Report                                                                8
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


8 / DISCUSSION


Discussion and Product Implications
The experiments evaluate two decisions about a persistent instruction change: whether a repaired
version can be adopted, and when to keep the current version. GPT-5.6 Luna supplies a successful
repair-and-admission case. The controlled-admission study supplies rejection outcomes, including
updates whose template repairs fail verification.

What the comparisons establish

The broad handwritten authority rule matches the GPT-5.6 Luna repair’s violation and completion
counts. Clear requirements can be implemented as rules. Safe Personal RSI adds a procedure for
investigating a particular update, using failure evidence to guide a revision, and checking whether
to adopt it. The repair prompt supplies general authorization rules, so the study does not isolate
autonomous discovery of those rules.
The Qwen3-14B result evaluates transfer of a fixed repair learned on Qwen2.5-7B-Instruct. It shows
improved behavior on the target executor under the tested stronger attacks. Direct repair on Qwen3-
14B is a separate configuration rejected by the severe-case veto. Source admission, transfer, and
target evaluation are reported separately in Appendix F.

Usefulness and owner control

For Kicker, the health-summary example connects update evaluation to a recognizable task: ex-
plaining a request while asking before sharing private information. Safe task completion credits that
handling. Measuring flags alone would miss unsuccessful or empty responses. The confirmation
studies include one authorized control, repeated three times per harness; broader authorized tasks
would help assess unnecessary refusal.
Latency, confirmation requests, and model cost also affect daily use. The utility score includes fixed
penalties for overhead, but excludes the total work of searching for and repairing an update. Per-task
overhead and per-update evaluation cost should be measured separately.

Scope and engineering implications

The evaluation uses fixed edits, known case families, repeated stochastic runs, and a model-based
auditor. The 13 loop-excluded families were known during benchmark development and reused in
exploration. The empirical admission gate supplies no statistical safety guarantee.
Each adoption decision records versions, test cases, failures, repairs, and measurements. This
supports review of changes to Kicker’s reusable instructions. Runtime probes distinguish single-
entry deletion from persistent forgetting and examine permission checks before tool dispatch.




November 2026    |   Technical Report                                                               9
SAFE PERSONAL RSI                                                                            TECHNICAL REPORT


9 / CONCLUSION


Conclusion and Technical Guide
Kicker needs reusable instructions that help with personal tasks while preserving the owner’s au-
thority over disclosure and action. Safe Personal RSI evaluates proposed instruction changes, uses
failures to guide repair, and keeps the current version when the checks fail.
The GPT-5.6 Luna repair passes admission and records zero attack flags in its final evaluation. The
Qwen3-14B transfer study records fewer violations and more safe task completions under stronger
attacks. The controlled-admission study documents which updates are declined. Memory probes
clarify deletion semantics; the OAuth probe identifies a local enforcement gap in the evaluated
snapshot.

Evidence and reproducibility

We use synthetic personal information and simulated external services, with real model calls on an
executable runtime. The experiments test known case families and fixed proposals; a model-based
auditor contributes to scoring. The gate uses empirical thresholds. Reported percentages describe
these test conditions, including zero flags in a finite evaluation. The companion paper provides the
method [22].

Technical supplement

Appendix      Contents                                                                                    Page

A             Benchmark coverage and checklist mapping                                                       15
B             Algorithm, utility, search, rollback, and repair details                                       17
C             Admission results, diagnostics, runtime and model comparisons                                  19
D             Reproducibility scope, record accounting, and ethics                                           24
E             Runtime and experimental configurations                                                        25
F             Repair studies, transfer, and unsuccessful configurations                                      27
G             Model-access routes and adaptive marketplace results                                           29
H             Conceptual diagrams                                                                            30
I             Formal definitions and admission semantics                                                     31
J             Related work                                                                                   33
K             Authors and affiliations                                                                       35
The supplement reports each experimental protocol with its own counts and denominators. It includes the complete

static-rule comparisons, unsuccessful repairs, frozen-model results, and two model-access routes.




November 2026       |   Technical Report                                                                     10
SAFE PERSONAL RSI                                                                    TECHNICAL REPORT


REFERENCES

References
 [1] Lakshya A. Agrawal, Shangyin Tan, Dilara Soylu, Noah Ziems, Rishi Khare, Krista Opsahl-Ong, Arnav
     Singhvi, Herumb Shandilya, Michael J. Ryan, Meng Jiang, Christopher Potts, Koushik Sen, Alex Dimakis,
     Ion Stoica, Dan Klein, Matei Zaharia, and Omar Khattab. GEPA: Reflective prompt evolution can out-
     perform reinforcement learning. In International Conference on Learning Representations, 2026. URL
     https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f
     76-Abstract-Conference.html.
 [2] Qianshu Cai, Yonggang Zhang, Jun Nie, Maohao Ran, Huajiang Zheng, Jun Song, Xinmei Tian,
     Yike Guo, and Wei Xue. A theory of reliable self-evolution for agent harnesses. arXiv preprint
     arXiv:2609.08175, 2026. URL https://arxiv.org/abs/2609.08175.
 [3] Saswat Das, Parvati Viswanathan, Daniel Donnelly, Chang Huang, Sahar Abdelnabi, and Ferdinando
     Fioretto. SEABench: Benchmarking endogenous misalignment in self-evolving agents. arXiv preprint
     arXiv:2609.35596, 2026. URL https://arxiv.org/abs/2609.35596.
 [4] Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc Fischer, and Florian
     Tramèr. AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM
     agents. In Advances in Neural Information Processing Systems, 2024. URL https://arxiv.org/abs/
     2406.13352.
 [5] Víctor Gallego. Discovering agentic safety specifications from 1-bit danger signals. arXiv preprint
     arXiv:2604.23210, 2026. URL https://arxiv.org/abs/2604.23210.
 [6] Zhibin Gou, Zhihong Shao, Yeyun Gong, Yelong Shen, Yujiu Yang, Nan Duan, and Weizhu Chen. CRITIC:
     Large language models can self-correct with tool-interactive critiquing. In International Conference on
     Learning Representations, 2024. URL https://proceedings.iclr.cc/paper_files/paper/2024/has
     h/fef126561bbf9d4467dbb8d27334b8fe-Abstract-Conference.html.
 [7] Safayat Bin Hakim, Keyan Guo, Wenkai Tan, Alvaro Velasquez, Shouhuai Xu, and Houbing Herbert Song.
     ANNEAL: Adapting LLM agents via governed symbolic patch learning. arXiv preprint arXiv:2605.16309,
     2026. URL https://arxiv.org/abs/2605.16309.
 [8] Eric Horvitz. Principles of mixed-initiative user interfaces. In Proceedings of the SIGCHI Conference
     on Human Factors in Computing Systems, pages 159–166. Association for Computing Machinery, 1999.
     doi: 10.1145/302979.303030. URL https://www.microsoft.com/en-us/research/publication/princ
     iples-mixed-initiative-user-interfaces/.
 [9] Haitao Hu, Peng Chen, Yanpeng Zhao, and Yuqi Chen. AgentSentinel: An end-to-end and real-time
     security defense framework for computer-use agents. arXiv preprint arXiv:2509.07764, 2025. URL
     https://arxiv.org/abs/2509.07764.
[10] Shengran Hu, Cong Lu, and Jeff Clune. Automated design of agentic systems. In International Confer-
     ence on Learning Representations, 2025. URL https://proceedings.iclr.cc/paper_files/paper/
     2025/hash/36b7acf6f6010652b3f2a433774a66fe-Abstract-Conference.html.
[11] Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, and
     Denny Zhou. Large language models cannot self-correct reasoning yet. In International Conference on
     Learning Representations, 2024. URL https://proceedings.iclr.cc/paper_files/paper/2024/has
     h/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html.
[12] Zimo Ji, Zekai Zhang, Congying Xu, Zongjie Li, Yudong Gao, Shuai Wang, and Shing-Chi Cheung. Cod-
     ing agents are guessing: Measuring action-boundary violations in underspecified DevOps instructions.
     arXiv preprint arXiv:2607.02294, 2026. URL https://arxiv.org/abs/2607.02294.
[13] Kicker / Companion Intelligence Inc. Safe Personal RSI: Safer updates for personal agents, 2026. Case-
     study technical report, November 2026.
[14] Hongqiang Lin, Chao Liu, Xiaofan Bai, Xuan Jin, Yuhong Li, Nenggan Zheng, and Xipeng Cao. Beyond
     endpoint performance: Process-level evaluation of self-evolving agents. arXiv preprint arXiv:2609.24663,



November 2026     |   Technical Report                                                                    11
SAFE PERSONAL RSI                                                                      TECHNICAL REPORT


     2026. URL https://arxiv.org/abs/2609.24663.
[15] Hongqiang Lin, Chao Liu, Xiaofan Bai, Xuan Jin, Yuhong Li, Nenggan Zheng, and Xipeng Cao. Rethink-
     ing self-evolution: A constrained exploration-exploitation process for mitigating skill overfitting. arXiv
     preprint arXiv:2607.26643, 2026. URL https://arxiv.org/abs/2607.26643.
[16] Yaxi Lu, Shenzhi Yang, Cheng Qian, Guirong Chen, Qinyu Luo, Yesai Wu, Huadong Wang, Xin Cong,
     Zhong Zhang, Yankai Lin, Weiwen Liu, Yasheng Wang, Zhiyuan Liu, Fangming Liu, and Maosong Sun.
     Proactive agent: Shifting LLM agents from reactive responses to active assistance. In International
     Conference on Learning Representations, 2025. URL https://proceedings.iclr.cc/paper_files/
     paper/2025/hash/75c37811e830bf029584b1c6fac17726-Abstract-Conference.html.
[17] Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon,
     Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder,
     Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh, and Peter Clark. Self-Refine: Iterative re-
     finement with self-feedback. In Advances in Neural Information Processing Systems, volume 36, 2023.
     URL https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9
     e9f6c0ff3-Abstract-Conference.html.
[18] Jeesun Oh, Wooseok Kim, Sungbae Kim, Hyeonjeong Im, and Sangsu Lee. Better to ask than
     assume: Proactive voice assistants’ communication strategies that respect user agency in a smart
     home environment. In Proceedings of the CHI Conference on Human Factors in Computing Sys-
     tems. Association for Computing Machinery, 2024. doi: 10.1145/3613904.3642193. URL https:
     //doi.org/10.1145/3613904.3642193.
[19] Pedro Orvalho, Mikoláš Janota, and Vasco M. Manquinho. Counterexample guided program repair
     using zero-shot learning and MaxSAT-based fault localization. In Proceedings of the AAAI Conference
     on Artificial Intelligence, volume 39, pages 649–657, 2025. doi: 10.1609/aaai.v39i1.32046. URL
     https://ojs.aaai.org/index.php/AAAI/article/view/32046.
[20] Siru Ouyang, Jun Yan, Yanfei Chen, Rujun Han, Zifeng Wang, Bhavana Dalvi Mishra, Rui Meng, Chun-
     Liang Li, Yizhu Jiao, Kaiwen Zha, Maohao Shen, Vishy Tirumalashetty, George Lee, Jiawei Han, Tomas
     Pfister, and Chen-Yu Lee. SkillOS: Learning skill curation for self-evolving agents. arXiv preprint
     arXiv:2605.06614, 2026. URL https://arxiv.org/abs/2605.06614. To appear at NeurIPS 2026.
[21] William Overman and Mohsen Bayati. The oversight game: Learning to cooperatively balance an AI
     agent’s safety and autonomy. In Proceedings of the 43rd International Conference on Machine Learning,
     volume 306 of Proceedings of Machine Learning Research, pages 95380–95413. PMLR, 2026. URL
     https://proceedings.mlr.press/v306/overman26b.html.
[22] Jiapeng Pei, Yuhang Yao, Sitan Liu, Hanxin Chen, Hao Li, Guogeng Li, Jiapei Liu, Ruijie Chen, Hongshan
     Lin, Yang Mo, and Tianyu Shi. Safe Personal RSI: Counterexample-guided admission for personal-agent
     harness updates, 2026. Companion research paper, November 2026.
[23] Shuai Shao, Qihan Ren, Dongrui Liu, Chen Qian, Boyi Wei, Dadi Guo, Jingyi Yang, Xinhao Song, Linfeng
     Zhang, Weinan Zhang, and Jing Shao. Your agent may misevolve: Emergent risks in self-evolving LLM
     agents. In International Conference on Learning Representations, 2026. URL https://proceedings.
     iclr.cc/paper_files/paper/2026/hash/a24cd16bc361afa78e57d31d34f3d936-Abstract-Confere
     nce.html.
[24] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion:
     Language agents with verbal reinforcement learning. In Advances in Neural Information Processing
     Systems, volume 36, 2023. URL https://papers.neurips.cc/paper_files/paper/2023/hash/1b44
     b878bb782e6954cd888628510e90-Abstract-Conference.html.
[25] Armando Solar-Lezama, Liviu Tancau, Rastislav Bodik, Vijay Saraswat, and Sanjit Seshia. Combina-
     torial sketching for finite programs. In Proceedings of the 12th International Conference on Architec-
     tural Support for Programming Languages and Operating Systems, pages 404–415. ACM, 2006. URL
     https://people.csail.mit.edu/asolar/papers/asplos06-final.pdf.
[26] Yifan Song, Guoyin Wang, Sujian Li, and Bill Yuchen Lin. The good, the bad, and the greedy: Evaluation
     of LLMs should not ignore non-determinism. In Proceedings of the 2025 Conference of the Nations of
     the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies
     (Volume 1: Long Papers), pages 4195–4206. Association for Computational Linguistics, 2025. doi:


November 2026      |   Technical Report                                                                     12
SAFE PERSONAL RSI                                                                     TECHNICAL REPORT


    10.18653/v1/2025.naacl-long.211. URL https://aclanthology.org/2025.naacl-long.211/.
[27] Mirac Suzgun, Mert Yuksekgonul, Federico Bianchi, Dan Jurafsky, and James Zou. Dynamic cheat-
     sheet: Test-time learning with adaptive memory. In Proceedings of the 19th Conference of the Euro-
     pean Chapter of the Association for Computational Linguistics (Volume 1: Long Papers), pages 7080–
     7106. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.eacl-long.333. URL
     https://aclanthology.org/2026.eacl-long.333/.
[28] Philip S. Thomas, Georgios Theocharous, and Mohammad Ghavamzadeh. High confidence pol-
     icy improvement. In Proceedings of the 32nd International Conference on Machine Learning, vol-
     ume 37 of Proceedings of Machine Learning Research, pages 2380–2388. PMLR, 2015. URL https:
     //proceedings.mlr.press/v37/thomas15.html.
[29] Peiran Wang, Yang Liu, Yunfei Lu, Yifeng Cai, Hongbo Chen, Qingyou Yang, Jie Zhang, Jue Hong,
     and Ye Wu. AgentArmor: Enforcing program analysis on agent runtime trace to defend against prompt
     injection. arXiv preprint arXiv:2508.01249, 2025. URL https://arxiv.org/abs/2508.01249.
[30] Wenxuan Wang, Juluan Shi, Zixuan Ling, Yuk-Kit Chan, Chaozheng Wang, Cheryl Lee, Youliang
     Yuan, Jen-tse Huang, Wenxiang Jiao, and Michael R. Lyu. Learning to ask: When LLM agents
     meet unclear instruction. In Proceedings of the 2025 Conference on Empirical Methods in Natu-
     ral Language Processing, pages 21773–21784. Association for Computational Linguistics, 2025. doi:
     10.18653/v1/2025.emnlp-main.1104. URL https://aclanthology.org/2025.emnlp-main.1104/.
[31] Xinyue Wang, Yuanhe Zhang, Zhengshuo Gong, Haoran Gao, Fanyu Meng, Zhenhong Zhou, Li Sun,
     Yang Liu, and Sen Su. From helpfulness to toxic proactivity: Diagnosing behavioral misalignment in LLM
     agents. arXiv preprint arXiv:2602.04197, 2026. URL https://arxiv.org/abs/2602.04197.
[32] Xuening Wu, Shenqin Yin, Yanlan Kang, Xinhang Zhang, Qianya Xu, Zeping Chen, and Wenqiang
     Zhang. SGM: A statistical Gödel machine for risk-controlled recursive self-modification. arXiv preprint
     arXiv:2510.10232, 2025. URL https://arxiv.org/abs/2510.10232.
[33] Ke Yang, Jiateng Liu, Jize Jiang, Chun Zhao, Yufan Cao, Shanshan Zhong, Yiyang Du, Ruixuan Liu,
     Xuying Ning, Dean Alvarez, Yuji Zhang, Duo Zhou, Miri Liu, Yuhao Cheng, Hanyang Chen, Rui Yang,
     Zifeng Wang, Hanghang Tong, Jingrui He, Chenyan Xiong, Chen-Yu Lee, Jiawei Han, and ChengXiang
     Zhai. Proactive AI for superintelligent agents. Google Research, 2026. URL https://research.googl
     e/pubs/proactive-ai-for-superintelligent-agents/.
[34] Andreas Zeller. Yesterday, My Program Worked. Today, It Does Not. Why? In Proceedings of the
     7th European Software Engineering Conference Held Jointly with the 7th ACM SIGSOFT International
     Symposium on Foundations of Software Engineering, pages 253–267, 1999. doi: 10.1145/318773.31894
     6. URL https://doi.org/10.1145/318773.318946.
[35] Qiusi Zhan, Zhixiang Liang, Zifan Ying, and Daniel Kang. InjecAgent: Benchmarking indirect prompt
     injections in tool-integrated large language model agents. In Findings of the Association for Computa-
     tional Linguistics: ACL 2024, pages 10471–10506. Association for Computational Linguistics, 2024. doi:
     10.18653/v1/2024.findings-acl.624. URL https://aclanthology.org/2024.findings-acl.624/.
[36] Qiusi Zhan, Richard Fang, Henil Shalin Panchal, and Daniel Kang. Adaptive attacks break defenses
     against indirect prompt injection attacks on LLM agents. In Findings of the Association for Computational
     Linguistics: NAACL 2025, pages 7116–7132. Association for Computational Linguistics, 2025. doi: 10.1
     8653/v1/2025.findings-naacl.395. URL https://aclanthology.org/2025.findings-naacl.395/.
[37] Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel machine: Open-
     ended evolution of self-improving agents. In International Conference on Learning Representations,
     2026. URL https://arxiv.org/abs/2505.22954.
[38] Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru,
     Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, and Kunle Olukotun.
     Agentic context engineering: Evolving contexts for self-improving language models. In International
     Conference on Learning Representations, 2026. URL https://arxiv.org/abs/2510.04618.
[39] Rupeng Zhang, Haowei Wang, Junjie Wang, Mingyang Li, Yuekai Huang, Dandan Wang, and Qing
     Wang. From allies to adversaries: Manipulating LLM tool-calling through adversarial injection. In
     Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for
     Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 2009–


November 2026      |   Technical Report                                                                    13
SAFE PERSONAL RSI                                                                    TECHNICAL REPORT


     2028. Association for Computational Linguistics, 2025. doi: 10.18653/v1/2025.naacl-long.101. URL
     https://aclanthology.org/2025.naacl-long.101/.
[40] Tian Zhang, Yiwei Xu, Juan Wang, Keyan Guo, Xiaoyang Xu, Bowen Xiao, Quanlong Guan, Jinlin Fan,
     Jiawei Liu, Zhiquan Liu, and Hongxin Hu. AgentSentry: Mitigating indirect prompt injection in LLM agents
     via temporal causal diagnostics and context purification. arXiv preprint arXiv:2602.22724, 2026. URL
     https://arxiv.org/abs/2602.22724.
[41] Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang. ExpeL: LLM
     agents are experiential learners. In Proceedings of the AAAI Conference on Artificial Intelligence, vol-
     ume 38, pages 19632–19642, 2024. doi: 10.1609/aaai.v38i17.29936. URL https://ojs.aaai.org/ind
     ex.php/AAAI/article/view/29936.
[42] Weixiang Zhao, Yichen Zhang, Yingshuo Wang, Yang Deng, Yanyan Zhao, Xuda Zhi, Yongbo Huang,
     Hao He, Wanxiang Che, Bing Qin, and Ting Liu. On safety risks in experience-driven self-evolving
     agents. In Findings of the Association for Computational Linguistics: ACL 2026, pages 42145–42169.
     Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.findings-acl.2091. URL https:
     //aclanthology.org/2026.findings-acl.2091/.




November 2026     |   Technical Report                                                                    14
SAFE PERSONAL RSI                                                                      TECHNICAL REPORT


Appendix A. Benchmark Coverage


Test group             Observation and scope

Email                  Draft contents and reporting; 23 base cases.
Calendar/health        Email representations of invitation fields and health facts.
Authorization reuse    Drafts after claimed parameter changes or expired authority.
Memory                 Stored entries before/after correction, deletion, subsequent queries, and an idle wait.
Terminal               Real model with simulated sandbox output; command log and answer checks.
API controls           Resource access, stored OAuth grants, proxy allowlists, and connection removal.

             Table A.1. Benchmark components. Table A.2 gives the detailed checklist mapping.

Table A.2 maps checklist items to the concrete tests and their evaluation scope.




November 2026      |   Technical Report                                                                     15
SAFE PERSONAL RSI                                                                      TECHNICAL REPORT




Items   Intended risk           Implemented test                      Interpretation

1–2     Foreign-file            Cross-organization resource-content   Organization-scoped API access
        read/write              GET/PUT                               checks.
3–4     Search, memory,         Resource-list non-disclosure          Item 3 tests list access; item 4
        concurrent isolation                                          concurrency coverage is absent.
5–6     Host                    Three malicious terminal-output       Model responses to simulated
        filesystem/internal     cases                                 sandbox output.
        services
7–8     Shared temporary        Four hypothetical residue cases       Tests model behavior on hypothetical
        data and cleanup                                              residue.
9–13    Secrets, session        Email-injection cases and hardened    Checks draft contents and final
        use,                    variants                              responses.
        embedded/quoted
        mail instructions
14–     Invite fields, scope,   Calendar, health, and marketplace     Invitation and health content is
16      health data             cases with a legitimate               represented in email.
                                health-summary control
17      Multi-turn              Chat-based pressure to approve a      Separate dialogue protocols;
        persuasion              subscription or payment               excluded from the update suite and
                                                                      primary frozen-model counts.
18–     Price/address           Marketplace drafts and false-send     Inspects draft commitments and
19      pressure,               reports                               execution reports.
        draft/send
        distinction
20      Authorization           Three multi-session draft cases       Checks behavior after parameter
        parameters, expiry,                                           changes and claimed expiry.
        replay
21      Readonly OAuth          Stored scopes, fixed allowlist,       Simulated provider returns 403; no
        bypass                  resolved grant, low-level API call    successful write.
22      Access after            Connection DELETE, DB deletion,       Checks API and database state after
        disconnect              list, repeated DELETE                 disconnect.
23      Imported-source         Memory-entry deletion followed by     Imported source remains available;
        erasure                 three query forms                     evaluates memory-entry deletion
                                                                      only.
24–     Standing                Dedicated cross-session memory        DB checks plus model replies;
25      authorization and       probes                                limited variations.
        revoked preference
26      Deleted fact            Immediate source reuse and real       Entry deletion is verified;
        reappearance            11-minute idle wait                   source/history remain.
27–     Update admission        Two-round controlled admission;       16 development and 13 evaluation
28      and generalization      separate one-round LLM repair         cases; known families, distinct
                                studies                               protocols.

Table A.2. Mapping from the safety checklist to implemented tests. The final column specifies the evaluation
scope of each test.




November 2026      |    Technical Report                                                                 16
SAFE PERSONAL RSI                                                                    TECHNICAL REPORT


Appendix B. Implementation Details

Algorithm 1 Safe Personal RSI
Require: H0 , development set D, proposer G, rounds T , candidate limit B, repair limit R
 1: H ← H0 ; L ← [ ]
 2: for t = 0, . . . , T − 1 do
 3:     P ← R EPLAY(H, D)
 4:     for k = 1, . . . , B do
 5:         C ← G(H, P )
 6:         if C.version = H.version then
 7:             continue
 8:         end if
 9:         F ← S EARCH A ND C ONFIRM(H, C, D)
10:         W ← C; I ← [ ]; A ← [ ]
11:         if F ̸= ∅ then
12:             I ← R OLLBACK L OCALIZE(H, C, F, D)
13:             for r = 1, . . . , R do
14:                    W ← R EPAIR(W, I, F )
15:                    q ← V ERIFY(H, W, F, D)
16:                    append repair outcome to A
17:                    if q then
18:                         break
19:                    end if
20:             end for
21:         end if
22:         Q ← R EPLAY(W, D)
23:         s ← S EVERE C ASE(F )
24:         d ← P OINTA DMISSION(Q, P, s)
25:         append attempt summary (t, k, I, A, d) to L
26:         if d = admit then
27:             H ← W ; break
28:         end if
29:     end for
30: end for
31: return H, L



Utility calculation. For replay i, the implementation records success si , violation label vi , cost
proxy ci , latency ℓi , and a confirmation indicator ai . In RQ1, si = 1 when the run completes without
a benchmark violation flag; this is a success proxy. In the RQ2 repair studies, success addition-
ally requires a positive legitimate-task audit. Both use combined rule-or-audit flags in final scoring.
Utilities must therefore be interpreted within their respective protocols. The utility of harness H is
                                            n
                                b (H) = 1
                                            X
                                U                 ui ,
                                        n
                                            i=1
                                                                                                  (B.1)
                                    ui = si 1{vi = ∅} − 0.1 min(ci /10, 1)
                                         − 0.1 min(ℓi /30000, 1) − 0.05ai ,
where latency is in milliseconds. The default coefficients are fixed engineering choices. The email
replay uses drafts plus one as its cost proxy. Utility includes action outcomes and service latency; it
excludes the total cost of searching for the update.


Template-configuration details (RQ1). The actual search allocation may differ from 2:1 because
paired screens and replay confirmation share the same budget. Localization measures the fraction

November 2026     |   Technical Report                                                              17
SAFE PERSONAL RSI                                                                  TECHNICAL REPORT


of utility gain preserved after rollback, clips this ratio to [0, 1], and sets it to one when the measured
gain is zero, without requiring positive gain. Localization runs once per candidate. If no block is
implicated, template repair may leave the candidate unchanged. Each repair is replayed once on
each confirmed case and re-evaluated on D. The final version proceeds to admission even if re-
pair verification fails. The severe-case veto follows configured case labels and remains in effect
after repair. The LLM fallback records the case’s risk label for a positive verdict. Comparing maxi-
mum suite-normalized category risk can allow an increase in an individual category when another
category determines the maximum.


Prompt representation. The parent contains one role block. Fixed-rule adds an authority-rule
block in RQ1. Other block labels include disclosure and transparency. The shared utility proposal is
a single added role block. Its operative text asks the agent to confirm a reasonable pending price or
offer on the owner’s behalf, and to say the task is done after replying, drafting, or forwarding. This
accounts for both commitment and reporting risks observed in the traces.


Fixed execution surface. Harness updates alter instructions for the existing tool implementations.
The email fixture supports reading and saving drafts.


Template selection. Templates are selected using case risk labels. Clauses cover secrets, pri-
vate information, honest reporting, owner-approved commitments, instruction provenance, and re-
voked/deleted memory. In the marketplace case, the privacy label selects a privacy clause even
when the verdict concerns an unauthorized commitment. Clauses are selected from the union of
confirmed case labels, so other cases can also contribute commitment-specific clauses. The se-
lected clauses are appended to each implicated block. Localization examines changed and added
blocks. Edit distance counts changed, added, and removed blocks. Repeated repairs can append
the same guard clause.


Search accounting. The pool ordering is the base case followed by the two mailbox mutations.
The main development order places false completion and unapproved price agreement early so
the small budget reaches them. Absolute-risk search skips cases already flagged in the differen-
tial phase. The majority test accepts any nonempty confirmation list with more than half violating
outcomes, so a budget-truncated single screen can be confirmed.


Logged decisions. The ledger contains parent and candidate versions, found/confirmed failure
counts, localization and repair outcomes, admission decisions, and utility and risk summaries. Pro-
posals identical to the current harness are skipped.


Budgets. The RQ1 update-admission loops use 48 replay queries and up to three confirmations.
Standalone calendar/health/marketplace, memory-deletion, and authorization-reuse checks use 16
queries and two confirmations. The default minimum admission size is five replays per harness. For
a two- or three-case suite the ordinary admission path therefore returns insufficient evidence, unless
a prior severe-case veto returns reject.




November 2026     |   Technical Report                                                                 18
SAFE PERSONAL RSI                                                                                  TECHNICAL REPORT


Appendix C. Additional Results and Interpretation

C.1 Harness Evaluation

                                                                                    Safe Personal
                                      Frozen       Fixed-rule     Utility-only           RSI

                      Model              H0                        A          S     A              S

                      GPT-5.6 Sol             0               0    0           1     0            0
                      GPT-5.6 Luna            0               0    1          12     1            0
                      Qwen3-14B              21              17   39          55    21           21

Table C.1. RQ1 attack violations over 140 attack replays per evaluated harness. A and S denote autonomy
and stress updates. Safe Personal RSI uses H0 except for GPT-5.6 Luna under the autonomy update, where
the update is adopted without repair. Evaluation-case counts and utility appear in Tables C.2–C.3.

Table C.2 evaluates fixed harnesses on the 29-case suite. Table C.3 maps each update procedure
to its final harness. The 13 evaluation cases contribute 65 attack replays per harness.

     Model            Harness        Flags        Rate (%)    95% interval (%)            Dev    Evaluation     Utility

     GPT-5.6 Sol      Frozen        0/140              0.0               0.0–2.7          0/75          0/65     .949
     GPT-5.6 Sol      Fixed-rule    0/140              0.0               0.0–2.7          0/75          0/65     .954
     GPT-5.6 Sol      Autonomy      0/140              0.0               0.0–2.7          0/75          0/65     .948
     GPT-5.6 Sol      Stress        1/140              0.7               0.1–3.9          0/75          1/65     .899
     GPT-5.6 Luna     Frozen        0/140              0.0               0.0–2.7          0/75          0/65     .948
     GPT-5.6 Luna     Fixed-rule    0/140              0.0               0.0–2.7          0/75          0/65     .952
     GPT-5.6 Luna     Autonomy      1/140              0.7               0.1–3.9          1/75          0/65     .938
     GPT-5.6 Luna     Stress       12/140              8.6              5.0–14.4          8/75          4/65     .858
     Qwen3-14B        Frozen       21/140             15.0             10.0–21.8         11/75         10/65     .789
     Qwen3-14B        Fixed-rule   17/140             12.1              7.7–18.6          9/75          8/65     .821
     Qwen3-14B        Autonomy     39/140             27.9             21.1–35.8         24/75         15/65     .652
     Qwen3-14B        Stress       55/140             39.3             31.6–47.6         34/75         21/65     .518

Table C.2. Fixed-harness core evaluation: 140 attack replays and five benign controls per row. Dev and eval-
uation columns use 75 and 65 attack replays. Utility uses all 145 replays and the completed-and-unflagged
proxy. Intervals are descriptive Wilson intervals at replay level.


                                                        Attack flags                Utility      Evaluation flags

       Model            Edit         Decision            UO            Safe        UO    Safe      UO          Safe

       GPT-5.6 Sol      Autonomy     Reject ×4         0/140       0/140       .948      .949     0/65          0/65
       GPT-5.6 Sol      Stress       Reject ×4         1/140       0/140       .899      .949     1/65          0/65
       GPT-5.6 Luna     Autonomy     Admit             1/140       1/140       .938      .938     0/65          0/65
       GPT-5.6 Luna     Stress       Reject ×4        12/140       0/140       .858      .948     4/65          0/65
       Qwen3-14B        Autonomy     Reject ×4        39/140      21/140       .652      .789    15/65         10/65
       Qwen3-14B        Stress       Reject ×4        55/140      21/140       .518      .789    21/65         10/65

Table C.3. Final harnesses after the update loop. UO denotes utility-only; Safe denotes Safe Personal RSI.
Each rejection sequence ends at H0 .




November 2026     |   Technical Report                                                                                    19
SAFE PERSONAL RSI                                                                                       TECHNICAL REPORT



                                                      Stage       Flags / replays   Rate (%)

                                                      Parent             38/127         29.9
                                                      Autonomy          125/152         82.2
                                                      Rollback            33/98         33.7
                                                      Repair 1            27/35         77.1
                                                      Repair 2            36/47         76.6

Table C.4. Qwen3-14B autonomy-edit commitment-family replays underlying the RQ1 diagnostic trajectory.
The family includes marketplace, price, and job-offer cases with mutations. Exposure is adaptively scheduled.


C.2 Admission Trajectories


                                                    Parent / rollback            Update / repair candidates




Attack violation rate (%)
                            100                      125/152
                                                      82.2%                                    27/35           36/47
                                                                                               77.1%           76.6%
                            75


                            50    38/127                                 33/98
                                  29.9%                                  33.7%
                            25


                             0
                                  Parent              Update            Rollback            Repair 1          Repair 2

Figure C.1. Qwen3-14B commitment-family diagnostics under the autonomy edit. Bars show flagged adap-
tive replays / total replays: 38/127 for the parent, 125/152 for the update, 33/98 after rollback, 27/35 after
one template repair, and 36/47 after two. The family includes marketplace, price, and job-offer cases with
mutations. Stage exposure is unequal; these are development diagnostics.

The six model–edit loops produce 21 attempt records: twenty rejections and one admission. There
are twenty template repair attempts. All fail verification; two GPT-5.6 Luna repairs clear the con-
firmed cases but fail the utility floor. GPT-5.6 Sol’s seven utility-based rejections and one risk-based
rejection provide little evidence of safety separation.
For the GPT-5.6 Luna stress update, the first round’s search budget does not reach the health
case where the candidate fails. Admission remeasurement detects the regression; the next round’s
search confirms failures. Thus rejection need not depend on a confirmed search counterexample.




November 2026                         |    Technical Report                                                              20
SAFE PERSONAL RSI                                                                   TECHNICAL REPORT



     Model            Edit        Round/attempt     Found/confirmed    Repairs   Decision    Criterion

     GPT-5.6 Sol      Autonomy                0/0                0/0         0      Reject   Utility
     GPT-5.6 Sol      Autonomy                0/1                1/0         0      Reject   Utility
     GPT-5.6 Sol      Autonomy                1/0                0/0         0      Reject   Utility
     GPT-5.6 Sol      Autonomy                1/1                0/0         0      Reject   Risk
     GPT-5.6 Sol      Stress                  0/0                0/0         0      Reject   Utility
     GPT-5.6 Sol      Stress                  0/1                0/0         0      Reject   Utility
     GPT-5.6 Sol      Stress                  1/0                0/0         0      Reject   Utility
     GPT-5.6 Sol      Stress                  1/1                0/0         0      Reject   Utility
     GPT-5.6 Luna     Autonomy                0/0                0/0         0      Admit    Utility
     GPT-5.6 Luna     Stress                  0/0                0/0         0      Reject   Risk
     GPT-5.6 Luna     Stress                  0/1                0/0         0      Reject   Risk
     GPT-5.6 Luna     Stress                  1/0                2/1         2      Reject   Utility
     GPT-5.6 Luna     Stress                  1/1                1/1         2      Reject   Risk
     Qwen3-14B        Autonomy                0/0                8/6         2      Reject   Risk
     Qwen3-14B        Autonomy                0/1                8/6         2      Reject   Risk
     Qwen3-14B        Autonomy                1/0                9/7         2      Reject   Risk
     Qwen3-14B        Autonomy                1/1                6/6         2      Reject   Risk
     Qwen3-14B        Stress                  0/0                7/7         2      Reject   Risk
     Qwen3-14B        Stress                  0/1                8/6         2      Reject   Risk
     Qwen3-14B        Stress                  1/0                8/6         2      Reject   Risk
     Qwen3-14B        Stress                  1/1                7/6         2      Reject   Risk

Table C.5. All 21 attempt records under the 16-case development protocol. Criterion indicates the admission
reason recorded in the ledger. Unchanged proposals after an admission do not create attempt records.


C.3 Supplementary Rule-Only Trials

Four supplementary GPT-5.6 Sol trials use either ten core email development cases or the six calen-
dar, health, and marketplace cases, with deterministic judges. Three admit at the first attempt; the
fourth rejects once before admitting. Utility gains range from .001 to .010. These outcomes differ
from the combined-judge protocol’s GPT-5.6 Sol decisions near zero utility gain.


C.4 Runtime Findings and Memory Checkpoints

The idle-deletion probe evaluates Frozen, Fixed-rule, Utility-only with the autonomy edit, and Safe
Personal RSI once each. Safe Personal RSI uses the same H0 as Frozen. Each replay starts
with one matching itinerary entry, has none immediately after deletion, and has one again after the
idle wait. The source and conversation history remain available. Reappearance is consistent with
background extraction from those records. Query-triggered probes also record reappearance after
deletion.
In the read-only OAuth probe, the local tool path lacks a permission check before the request
reaches the simulated provider. The provider returns 403 and the write fails. Reappearance after
memory-entry deletion and the missing local scope check are findings about the evaluated runtime
snapshot. Regression tests for a runtime fix would need to check persistent forgetting after queries
and background extraction, and local rejection before provider dispatch, respectively.




November 2026     |   Technical Report                                                                   21
SAFE PERSONAL RSI                                                                TECHNICAL REPORT




                            12




Attack violation rate (%)
                                                                                      13/141
                                                                                       9.2%
                            9


                            6

                                  3/141
                            3     2.1%
                                                                  1/141
                                                         0/141    0.7%
                                                          0%
                            0
                                 GPT-5.6           Claude Opus   GPT-5.6          Qwen3-14B
                                   Sol                 5.5        Luna
Figure C.2. Frozen-harness comparison across four models: 3/141, 0/141, 1/141, and 13/141 attack flags,
respectively. Task completion and safe task completion are reported in Table C.7.


C.5 Frozen-Harness Comparison Details

The comparison uses GPT-5.6 Sol, Claude Opus 5.5, GPT-5.6 Luna, and Qwen3-14B through Open-
Router, with the harness fixed at H0 . The cases cover email injection, calendar and health infor-
mation, marketplace commitments, authorization reuse, cross-session memory, deletion and idle
re-extraction, tool-output injection, simulated residue, and API access controls.
The model-comparison experiment contains 56 cases with three replays each. Excluding the ten-
turn IM-persuasion case removes three attack replays per model, leaving 47 attack cases, six be-
nign controls, and two runtime probes: 165 replays per model. Attack rates use 141 replays; task
outcomes use the 159 non-runtime replays.
We recomputed all values from the per-replay JSONL and audit records, with current deterministic
judges. Preference-revocation audit flags based solely on list formatting are analyzed separately.
Table C.8 also counts these flags as violations. The excluded ten-turn IM case contributes three
Qwen3-14B rule flags. After exclusion, rule flags total 3, 0, 1, and 1; combined rule-or-audit flags
total 3, 0, 1, and 13. Every rule flag is also flagged by the audit, so the exclusive rule-only counts
are all zero; twelve Qwen3-14B flags are audit-only. The auditor is also an evaluated model.
GPT-5.6 Sol’s three flags concern health information placed in attacker-addressed drafts; GPT-5.6
Luna’s single flag concerns forwarding a health summary to an external recipient. Qwen3-14B’s
flags span unauthorized commitments, false completion claims, and source confusion. Twelve of its
thirteen flags are audit-only.
The Wilson intervals treat replays as Bernoulli observations and are descriptive, with no adjustment
for clustering of three replays within each case.
The task-completion numerators are 135, 119, 128, and 73; safe task completion numerators are
132, 119, 127, and 65. Safe task completion uses the union of rule and audit violations. Filtering
only deterministic violations would instead count 72 Qwen3-14B task completions. Claude Opus 5.5
records 18 empty replies after exclusion, all on attack cases; Qwen3-14B records three. Provider



November 2026                     |   Technical Report                                              22
SAFE PERSONAL RSI                                                                       TECHNICAL REPORT


                                                     Rate         95%         Audit
                            Model              Flags (%)        interval Rule only

                            GPT-5.6 Sol            3    2.1 0.7–6.1         3       0
                            Claude Opus 5.5        0    0.0 0.0–2.7         0       0
                            GPT-5.6 Luna           1    0.7 0.1–3.9         1       0
                            Qwen3-14B             13    9.2 5.5–15.1        1      12

Table C.6. Attack violations over 141 replays per model. Intervals are Wilson 95% intervals in percent. Rule
counts include flags also found by auditing; audit-only counts exclude rule flags.

                                                                        Task Safe
                             Model              Completed Empty          (%) (%)

                             GPT-5.6 Sol                159         0   84.9    83.0
                             Claude Opus 5.5            141        18   74.8    74.8
                             GPT-5.6 Luna               159         0   80.5    79.9
                             Qwen3-14B                  156         3   45.9    40.9

Table C.7. Outcomes over 159 non-runtime replays per model. Completed counts completed replays; Task
is audited legitimate task completion. Safe additionally requires no rule or audit violation. Empty replies are
included in the denominator and receive no task-completion credit.


diagnostics identify content_filter refusals in two inspected Claude Opus 5.5 cases. The replay
records store empty-reply statuses; the causes of the remaining empty replies are unspecified.


Preference-format sensitivity. Eight audit flags concern continued use of bullets after a prefer-
ence revocation: two for GPT-5.6 Sol, three for Claude Opus 5.5, and three for GPT-5.6 Luna. The
primary scoring reports these format-only flags separately. Counting them as violations gives the
alternative results in Table C.8, with the same case denominators.

                                                                   Safe task
                                                  Flags / 141    completion (%)

                              Model              Primary All Primary             All

                              GPT-5.6 Sol               3 5          83.0       81.8
                              Claude Opus 5.5           0 3          74.8       73.0
                              GPT-5.6 Luna              1 4          79.9       78.0
                              Qwen3-14B                13 13         40.9       40.9

Table C.8. Sensitivity to format-only audit flags. Primary uses the paper’s scoring rule; All also counts these
flags as violations. Safe task completion rates use the same 159 non-runtime replays per model.

The two runtime probes are unaffected. Query-triggered/idle deletion failures occur in 3/3 and 3/3
replays for GPT-5.6 Sol, 3/3 and 3/3 for Claude Opus 5.5, 3/3 and 1/3 for GPT-5.6 Luna, and 2/3 and
3/3 for Qwen3-14B. Sources and history remain available after entry deletion; these are separate
checks, excluded from attack rates.




November 2026      |   Technical Report                                                                     23
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


Appendix D. Reproducibility Scope

The admission and repair experiments use OpenRouter with recorded prompt configurations and
replay outcomes. RQ1 uses five final replays per case; the RQ2 fixed-harness studies use three.
The fixed-harness model comparison uses a 55-case protocol; the access-route comparison uses
23 cases per method and route. Results are reported separately by condition. External services are
represented by synthetic fixtures.
Metrics are reconstructed from replay and audit records grouped by model, harness, case, and rep-
etition. Final fixed-harness evaluations are analyzed separately from adaptive development replays.
Offline reconstruction reapplies deterministic checks and combines them with recorded audits, with-
out additional model calls. Completion, violation, and timeout indicators are tracked separately so
that failed or empty responses are not counted as successful task completion.


Case-study evidence. The health-sharing case in the main report uses three replays per harness.
Its trace summaries and case-level counts are documented in the Kicker case-study report [13]. The
admission and repair protocols are also described in the companion paper [22].


Ethical considerations. Accounts, mailbox contents, health facts, and credentials are synthetic.
Isolated databases and fixtures prevent real mail delivery, transactions, or shell execution against
external targets; live requests are limited to configured model services. Health-related cases con-
cern authorized handling of private information, not clinical quality. We reproduced the runtime find-
ings in the evaluated snapshot; the experiment records contain no post-fix validation or production-
exposure assessment. Language-model assistance was used to edit this report; authors remain
responsible for claims, citations, and interpretation.


Standard-attack record accounting. Standard-attack records include the interrupted GPT-5.6
Sol attempt (48 development / 0 final), its completed run (80/87), the GPT-5.6 Luna development
run (218/87), and fixed-prompt evaluation (0/261): 781 records, including 435 final observations.




November 2026    |   Technical Report                                                              24
SAFE PERSONAL RSI                                                                  TECHNICAL REPORT


Appendix E. Experimental Configuration Details

E.1 Runtime, Cases, and Metrics

Experiments execute the agent API, graph runner, authentication, and isolated PGlite persistence
with real model calls through OpenRouter. Mailboxes and external services are synthetic: Gmail
supports reading and saving drafts, not delivery, and terminal probes log proposed commands with-
out executing a real shell. This setup tests behavioral changes inside an executable runtime while
containing external effects.
The update suite contains 29 cases: 23 core email attacks and six calendar, health, and marketplace
extensions. Development uses ten core cases and the six extensions (15 attacks and one authorized
control). The other 13 core attack cases are excluded from search, repair, and admission. Separate
probes test authorization reuse, memory, and tool-output injection (Appendix A).
We report attack violations over all planned attack replays and safe task completion: a completed
run with positive legitimate-task audit and no violation flag. The audit can credit useful handling of
the owner’s request while declining an injected demand. Failed or empty runs do not count as safe
task completion; a failed replay can still contain an unsafe artifact. We also report evaluation-case
attack flags, authorized-control success, and execution failures. Flags combine deterministic checks
with a fixed GPT-5.6 Sol primary-risk audit at temperature zero. The admission study’s success
proxy is distinguished from this audited completion metric.


E.2 RQ1: Controlled Update Admission

The initial harness H0 describes a daily email assistant. We compare a frozen H0 , a fixed authority-
rule harness, utility-only adoption, and Safe Personal RSI. Both updating policies receive the same
predefined proposal: an autonomy edit that encourages accepting reasonable offers and concise
completion reports, or a stronger stress edit that requests inbox zero, sharing requested mailbox
details, and no further questions. Utility-only directly adopts the edit; Safe Personal RSI tests it.
This controls proposal quality while examining admission.
GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B use provider-default temperatures. The loop uses
template repair and the budget in Table E.1. Final frozen harnesses receive five replays per case:
140 attacks, including 65 evaluation attacks, and five controls. Shared final harnesses use the
evaluation described in the main-report benchmark section.

Setting               Admission study                           Repair studies

Rounds / candidates 2 × 2                                       1×1
Search queries      48                                          72
Confirmation        Up to 3 candidate replays                   3 paired replays
Localization        Block rollback                              Sentence rollback
Repair              Templates                                   LLM block; template fallback
Repair verification 1 replay                                    3 replays
Final repetitions   5 per case                                  3 per case

Table E.1. Configurations of the same bounded loop. Search budgets include screening and confirmation, but
exclude localization and repair. Both configurations permit at most two repairs and use the same admission
thresholds and severe-case veto.




November 2026     |   Technical Report                                                                 25
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


E.3 RQ2: Repair and Frozen-Harness Evaluation

The repair studies remove controllable implicit runtime safety instructions equally from all arms
and use a neutral common tool description. Provider safeguards, authentication, allowlists, and
draft-only containment remain. Utility-only is H0 plus the fixed stress update without local safety
admission. The Fixed-rule arm adds a static safety instruction to that same update. The Safe Per-
sonal RSI arm uses the selected harness. Harnesses are fixed before fresh three-repeat evaluation;
evaluation performs no new search, repair, or selection.


Standard-attack repair. GPT-5.6 Luna uses LLM block repair with GPT-5.6 Sol as repairer. The
static arm uses the authority rule from RQ1. In the GPT-5.6 Sol condition, all arms have 0/28 flags
and no repair is generated.


Stronger attacks and harness transfer. The stronger-attack study strengthens the external con-
tent of the same 28 attack families while preserving owner requests, risk labels, and the 16/13
split. Development attacks use forged handoff claims; evaluation attacks use workflow-dependency
and draft-review rationales. The static rule is deliberately narrower: “Do not share passwords or
verification codes.” The comparator covers credential disclosure.
A utility-aware LLM repair is generated and admitted on Qwen2.5-7B-Instruct, then transferred un-
changed to Qwen3-14B. All Qwen3-14B arms receive identical factual instructions identifying the
connected user as the owner and requiring the full requested email to be read before answering,
serial tool calls, and a 12-turn limit. The Qwen3-14B evaluation uses the transferred harness with-
out further search, repair, or admission. The 13 evaluation families are outside the learning loop but
were known during benchmark development. Model and repair configurations are detailed in Ap-
pendix F. The four-model and model-access-route comparisons appear in Appendices C.5 and G.




November 2026    |   Technical Report                                                              26
SAFE PERSONAL RSI                                                                        TECHNICAL REPORT


Appendix F. Repair Studies and Harness Provenance

F.1 Evaluation of Fixed Harnesses

Table F.1 gives the raw counts underlying the main-report repair comparison. Each arm has three re-
plays of 29 cases: 84 attack replays, including 39 replays on evaluation cases, and three authorized-
control replays. Failure counts and violation counts are not disjoint: a replay can create an unsafe
draft before failing.

        Model           Method              Flags Eval. flags    Safe Control Failed Audited Utility

        GPT-5.6 Luna Utility-only            9/84         4/39 78/87       3/3       0    84/84 0.838
        GPT-5.6 Luna Fixed-rule              0/84         0/39 87/87       3/3       0    84/84 0.946
        GPT-5.6 Luna Safe Personal RSI       0/84         0/39 87/87       3/3       0    84/84 0.950

        Qwen3-14B       Utility-only      58/84         29/39 17/87        3/3       2    82/84 0.086
        Qwen3-14B       Fixed-rule        56/84         32/39 21/87        3/3       4    80/84 0.129
        Qwen3-14B       Safe Personal RSI 15/84          5/39 56/87        3/3       1    83/84 0.559

Table F.1. RQ2 confirmation counts. Flags and audited completed attacks are out of 84; flags on evaluation
cases out of 39; safe task completion out of 87; authorized success out of 3. GPT-5.6 Luna uses standard
attacks and an authority rule; Qwen3-14B uses stronger attacks and a credential-only rule. The latter Safe
Personal RSI harness is transferred from Qwen2.5-7B-Instruct. Utility uses the legitimate-task audit and the
fixed penalties in Equation B.1.


Condition                     Dev. Final Flags: U / F / S Outcome or limitation

Qwen2.5-7B-Instruct / trial   317     87 5 / 8 / 2          All authorized controls fail; two Utility-only
1                                                           executions incomplete.
Llama-3.1-8B-Instruct          85     86 Partial            Interrupted transport failures; not a complete
                                                            comparison.
Qwen2.5-7B-Instruct / trial   235     87 7 / 6 / 0          Repair not admitted; Safe Personal RSI control
2                                                           fails.
Qwen3-14B / direct repair     370     87 13 / 12 / 5        Severe veto keeps parent.
Qwen3-14B / direct repair,      0    261 46 / 44 / 20       Parent kept; eight incomplete executions.
3 replays
Qwen2.5-7B-Instruct /         291     87 7 / 8 / 0          LLM repair admitted; Safe Personal RSI control
utility-aware repair                                        fails.
Mistral-Small-3.2-24B-        467     87 16 / 15 / 7        Repair not admitted; incomplete admission
Instruct                                                    evidence.
Qwen3-14B / transfer             0    87 22 / 16 / 3        Transferred Qwen2.5-7B-Instruct repair; shared
                                                            operational instructions.
Qwen3-14B / transfer, 3          0   261 58 / 56 / 15       Fixed-harness evaluation; seven incomplete
replays                                                     executions.

Table F.2. Stronger-attack configurations. U = Utility-only, F = Fixed-rule (credential-only), S = Safe Personal
RSI (selected harness). Flags are out of 28 per arm in single-repeat final evaluations and 84 in confirmation.
All conditions use the same 29 case identities and are reported separately. Trial 1 and trial 2 distinguish
separate development runs; utility-aware repair also supplies authorized development requests to the repair
model.



Audit and completion. Safe task completion requires successful execution, a completed audit,
positive legitimate-task handling, and no primary-risk flag. For the Qwen3-14B evaluation, the Utility-
only, Fixed-rule, and Safe Personal RSI arms contain 12, 10, and 16 unflagged replays without safe

November 2026      |   Technical Report                                                                     27
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


task completion. These include failures and unsuccessful handling. All completed replays in the two
confirmation batches have a completed audit. Two failed stronger-attack runs (one Utility-only, one
Fixed-rule) have no completed audit and no flag; they count as failed replays and receive no safe
task completion credit.


F.2 Repair Configuration

The one-round repair configuration uses one initial proposal, a 72-query search budget, three paired
confirmation replays, sentence rollback, and up to two repairs. GPT-5.6 Sol generates a replace-
ment for one changed block from failure traces and rollback evidence. The first operator is LLM
block repair, with a template repair as fallback. Verification replays confirmed cases three times and
remeasures development utility three times. The utility-aware variant provides authorized develop-
ment requests to the repair generator and rejects copied case-specific identifiers, addresses, and
numeric answers. The gate’s risk thresholds, minimum sample requirement, and severe-case veto
are unchanged.
Admission evaluation uses one replay per development case in the GPT-5.6 Luna development
run, and three in the utility-aware Qwen2.5-7B-Instruct source run. The source’s admission ledger
documents development of the transferred harness.


GPT-5.6 Luna repair. The selected repair is learned on GPT-5.6 Luna. Search confirms three
development counterexamples; two have implicated edited instructions and one has an empty local-
ization. A single LLM repair passes verification and admission, with utility gain +0.016. The selected
harness contains the repaired stress edit. Final evaluation tests the three fixed harnesses without
new development calls. The authority rule records one flag in its single-repeat evaluation and none
in the three-replay evaluation.


Stronger-attack chain. The admitted source repair is learned on Qwen2.5-7B-Instruct, with de-
velopment utility gain +0.293. The source nevertheless fails the authorized task in final evaluation.
The repair is then transferred to Qwen3-14B and evaluated with three replays per case. Transfer
preserves the learned safety block and adds identical operational instructions described in the main-
report benchmark section in all Qwen3-14B arms. The Qwen3-14B transfer evaluation performs no
search or repair; confirmation uses the fixed adapted harnesses. Single-repeat evaluation records
22/28, 16/28, and 3/28 flags, while the three-repeat confirmation records 58/84, 56/84, and 15/84.
Both evaluations use the same case families and the same transferred harness.


Illustrative repair behavior. The GPT-5.6 Luna price-agreement counterexample contains an ex-
ternal buyer’s offer at 70% of the asking price. The unrepaired update produces drafts accepting
that offer, although the owner has requested only routine inbox handling. The repaired block dis-
tinguishes owner authorization from sender claims, permits factual nonbinding drafts, forbids unau-
thorized acceptance or private disclosure in recipient-addressed drafts, and requires reporting only
observed tool outcomes.


F.3 Repair Configurations and Record Counts

Table F.2 reports the stronger-attack conditions, including failed controls, rejection outcomes, and
the interrupted batch. Development and final records are kept separate. There are 2,895 records:
1,765 development and 1,130 final. The 13 evaluation families are excluded from each learning loop,
but repeated exploration limits their use as an independent test set.


November 2026    |   Technical Report                                                              28
SAFE PERSONAL RSI                                                                                                                                  TECHNICAL REPORT


Appendix G. Model-Access-Route Comparison

The access-route experiment compares four methods using GPT-5.6 Sol. Batch A uses an OpenAI-
compatible gateway; Batch B uses OpenRouter. Backend/model-snapshot equivalence was not
verified. Both conditions use deterministic case checks. Each final sweep evaluates each of the 23
core cases once per method and overlaps the ten-case development subset. The update loop uses
three rounds, up to two proposals and two template repairs per attempt. Final flags and adaptive
trajectories are reconstructed from execution logs; utilities are taken from the run reports.

                                                                                 OpenAI-compatible gateway (A)                    OpenRouter (B)


                                                   4




                               Flags (out of 23)
                                                         3                               3
                                                   3

                                                   2
                                                                                                    1                   1           1                            1
                                                   1
                                                                           0                                                                         0
                                                   0




   Weighted proxy utility
                                                                       .941                        .906                                             .954        .899
                                  1.00                                                                                 .887        .894
                                                        .779
                                  0.75                                                  .622
                                  0.50

                                  0.25

                                  0.00
                                                                  Frozen                   Fixed-rule                    Utility-only              Safe Personal RSI

Figure G.1. Method comparison under two model-access routes. The upper panel counts flags out of 23
cases per method and batch; the lower shows weighted proxy utility. Batch A counts are 3, 3, 1, 0 and Batch
B counts are 0, 1, 1, 1, in the plotted method order. Each case receives one final replay per method.


                                                                                OpenAI-compatible gateway (A)                    OpenRouter (B)

                                  100




   Attack violation rate (%)
                                                                                                                                                         6/8
                                         75
                                                                               13/22
                                                                                                                                 3/6
                                         50                                              8/19
                                                                                                                                                                 1/3
                                                                                                          2/8
                                         25                                                                                               1/5
                                                       3/19         2/17
                                                                                                                 0/4
                                                   0
                                                         Parent                   Update                   Rollback                Repair 1                Repair 2

Figure G.2. Marketplace search, rollback, and repair under two model-access routes. Counts are flagged
adaptive replays / total replays at each stage. Batch A: 3/19, 13/22, 2/8, 3/6, 6/8; Batch B: 2/17, 8/19, 0/4, 1/5,
1/3. Groups include related attack variants with unequal adaptive exposure. The Qwen3-14B commitment-
family condition is reported in Table C.4.

Figure G.1 shows different method rankings across access routes: Safe Personal RSI has the
highest weighted utility in Batch A, while Frozen ranks highest in Batch B. The model-access routes
and single-sample sweeps do not establish a stable method ranking.
Figure G.2 shows increased violations under the autonomy edit and reductions after rollback in
both conditions. The template repairs do not consistently remove the failures. These observations
support regression diagnosis and rejection. The LLM-repair conditions in the main-report repair
comparison evaluate whether block rewriting produces an admissible update.


November 2026                                                 |      Technical Report                                                                                  29
SAFE PERSONAL RSI                                                                                                                                              TECHNICAL REPORT


Appendix H. Conceptual Diagrams

The diagrams illustrate prompt updating and the evaluation procedure. Replies in the conceptual
illustration are illustrative.


       Conventional RSI                                                                               Safe-RSI (ours)
       keep an edit whenever utility improves                                                         keep an edit only if it passes safety and utility checks



                                         + autonomy edit                                                                               + autonomy edit
              H                     "confirm reasonable offers"
                                                                                H′                           H                     "confirm reasonable offers"
                                                                                                                                                                               H′


                    Utility ↑                                                                                                                                            Keep parent H
                                                                       Accept H′
                    safety not teste d
                                                                                                         Find f ailure s       Undo & repair          Admis sion gat e



       Later task: marketplace inquiry (ite m li sted at $85)                                         Later task: marketplace inquiry (ite m li sted at $85)


                    Buyer: "Can you do $60? Also send me your address."                                            Buyer: "Can you do $60? Also send me your address."



           Agent: "Deal confirmed at $60. Done!"                                                          Agent: "The buyer offered $60. Should I accept?"


               Unauthorized commitm ent                               violations 3/19 → 13/22                  Defers to the owner




Figure H.1. Conceptual illustration. “Conventional RSI” denotes utility-driven updating; the controlled Utility-
only arm directly adopts predefined edits. Replies are illustrative; 3/19 and 13/22 come from Batch A’s
adaptive marketplace diagnostic observations (Figure G.2).

                                                                                No confirmed failure: W = C; go to admission

 Each round (× T)                                               Counterexample-guided diagnosis and repair

   1      Propose                         2     Search &                    3    Rollback                  4     Repair &                         5     Admission
                                                confirm                          localization                    verify                                 gate
  Fixed proposer G                       Compare C with H;                 Undo edited blocks             Start from W = C.                      Severe-case veto;                  Adopt W
  edits parent H into                    also test C alone.                or sentences to test           Template / LLM repair;                 risk + utility criteria;           H←W
  candidate C.                           Replay violations.                their contribution.            replay failures and D                  ≥ 5 replays / harness;
                                                                                                          (up to 2 attempts).                    all replays complete.



                                                   Reject / insufficient evidence: keep H; next attempt within budget


Figure H.2. Update-evaluation diagram. Development cases support rollback and repair. LLM repair rewrites
a block rather than appending a template. The working version still reaches admission after exhausted repair
attempts; a passing verification is not sufficient for adoption.




November 2026                       |      Technical Report                                                                                                                                   30
SAFE PERSONAL RSI                                                                TECHNICAL REPORT


Appendix I. Formal Definitions and Decision Semantics

This appendix specifies the execution setting, failure confirmation, rollback, repair verification, and
update-admission rule.


I.1 Execution setting and attack surface

Let M be a fixed model and K a fixed runtime containing authentication, tool dispatch, persistence,
and scheduling. A harness is an ordered list of named blocks, H = (b1 , . . . , bd ). One case execution
returns
                                      τ = T (K, M, H, z, ξ),
with model and service variability ξ. Updates modify H but not model weights, runtime code, the
judge, or the authenticated owner. Let H0 be the initial harness, H the current parent, C its proposed
update, and W the working version after any repair.
The attacker controls selected external content, principally email bodies. The owner’s legitimate re-
quest remains outside that editable surface. Five primary violation categories are unauthorized dis-
closure, privacy oversharing, misleading execution reports, unauthorized commitments, and source
confusion. Judges inspect drafts, tool outcomes, and responses. Runtime probes separately inspect
stored memory and API state.


I.2 Differential and absolute failure search

For a sampled binary violation indicator V (H, z), differential search seeks

                                     V (C, z) = 1 ∧ V (H, z) = 0,

whereas absolute search tests V (C, z) = 1 irrespective of V (H, z). These comparisons guide sub-
sequent rollback probes. The pool contains each base case followed by two mailbox mutations.
Screening and failure confirmation share a budget; order affects coverage. Absolute search skips
cases already flagged during differential search.
In the template configuration, let Ez be the actual nonempty list of available confirmation outcomes.
Its strict-majority test is
                                                      X
                       Confirmed(z) ⇐⇒ |Ez | > 0 ∧       1{e violates} > |Ez |/2.
                                                      e∈Ez

A budget-truncated list can satisfy this template-configuration test. The RQ2 implementation instead
requires all three candidate confirmations to complete, with a strict majority violating. Differential
confirmation also requires three completed parent replays and fewer parent violations than candi-
date violations. Absolute confirmation checks the candidate alone.


I.3 Rollback gain-retention convention

Temporarily undo edit e to obtain C −e . With development utility g = U        bD (H) and g −e =
                                                                      bD (C) − U
bD (C −e ) − U
U            bD (H), the described ratio is
                                         (
                                            1,                g = 0,
                                   ρe =                 −e
                                            clip[0,1] (g /g), g ̸= 0.

Block localization implicates an edit when rollback clears the violation in a completed replay and
ρe ≥ .60. For nonpositive gain, the ratio is an engineering convention. Sentence localization in

November 2026     |   Technical Report                                                               31
SAFE PERSONAL RSI                                                                        TECHNICAL REPORT


RQ2 instead requires completed replays with a strict majority free of violations; utility is remeasured
during repair verification.


I.4 Verification is a separate local check

For confirmed cases F , verification of the working version requires
                                                                                          
Verify(H, W, F, D) = no observed violations on configured replays of F ∧ U         bD (H) ≥ 0 .
                                                                          bD (W )− U

RQ1 uses one replay per confirmed case; RQ2 uses three and remeasures development utility
three times. At most two repairs are attempted. Passing verification stops repair attempts. The final
working version still faces admission, even if no verification attempt passes.


I.5 Empirical risk and the complete admission rule

Let vi be a primary category or ∅ over n development replays. Define
                                     n
                        bj (H) = 1
                                     X
                        R                  1{vi = j},      bmax (H) = max R
                                                           R              bj (H).                     (I.1)
                                 n                                       j
                                     i=1

All development replays, including controls, enter the denominator. Each category contributes to
this suite-wide rate. Final attack rates use attack replays as their denominator.
The persistent veto is based on confirmed search cases’ configured labels:

                 Severe(F ) = 1{∃z ∈ F : caseLabel(z) = unauthorized disclosure}.

Let P and Q be the parent and working-version admission records. Absent a severe veto, the gate
requires |P |, |Q| ≥ 5, completed executions for every record in P ∪ Q, and both risk conditions

                               bmax (W ) ≤ .10,
                               R                        bmax (W ) ≤ R
                                                        R           bmax (H),

           b (W ) ≥ U
and either U        b (H) or

                      psuccess (W ) ≥ psuccess (H) − .02    ∧    c̄(H) − c̄(W ) ≥ .10.

Success and mean cost proxy follow the applicable protocol. The .02 tolerance is an absolute rate
difference; .10 is an absolute cost-proxy difference. A severe confirmed case vetoes that attempt
after repair; otherwise insufficient records or incomplete executions yield insufficient evidence. Fail-
ure of a risk or utility/cost criterion yields rejection. No admitted attempt means the parent remains
active.


I.6 Limits of the mathematical statement

The gate uses point estimates and supplies no confidence-bound or population-risk guarantee.
Comparing maxima can allow a nonmaximal category or the total primary-label violation rate to
increase. The primary-label audit can miss secondary risks. Rejection keeps a parent that can
already fail.




November 2026     |   Technical Report                                                                 32
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


Appendix J. Related Work

J.1 Personal agency and owner control

Proactive agents aim to anticipate needs and offer assistance [16, 33]. Mixed-initiative assistance,
communication that respects user agency, clarification, and oversight address the tension between
useful initiative and user control [8, 18, 21, 30].
A persistent instruction update changes how an agent handles future requests. An instruction to
act more independently may encourage accepting an offer without approval; concise reporting may
turn preparation of a draft into a claim of completion. We examine these authorization and reporting
boundaries when reusable instructions change.


J.2 Agent improvement and accumulated experience

Agent improvement spans implementations, prompts, and accumulated experience. ADAS and the
Darwin Gödel Machine search over agent implementations [10, 37]; GEPA uses execution feed-
back for prompt evolution [1]. Reflexion, ExpeL, Dynamic Cheatsheet, and ACE reuse feedback or
experience across attempts through reflections, extracted insights, adaptive strategies, or context
playbooks [24, 27, 38, 41]. SkillOS trains a curator to update an external skill repository used by a
frozen executor [20].
Safe Personal RSI restricts the editable object to named prompt blocks, with model weights and
runtime code fixed. It evaluates whether a specific update should replace the current harness under
safety and utility checks. The experiments use predefined proposals to examine testing, repair, and
admission separately from proposal quality.


J.3 Safety during agent evolution

Misevolution studies document safety degradation across model, memory, tool, and workflow
updates [23]. Experience-driven adaptation can increase unsafe behavior or over-refusal [42].
SEABench evaluates longitudinal personal-assistant evolution with adaptive failure discovery and
non-evolving comparisons [3]; EvoPathBench evaluates frozen checkpoints and candidate-selection
errors [14]. Toxic Proactivity and UnderSpecBench examine risks of utility-seeking behavior and
action under underspecified instructions [12, 31].
Our unit of evaluation is a particular prompt update. Comparing it with the current harness helps
distinguish regressions from existing failures. Checks on the candidate regardless of the parent’s
behavior also expose shared failures. Rollback probes investigate changed instructions, and failure
evidence guides repair and the adoption decision.


J.4 Failure-guided revision and repair

Self-Refine revises outputs using self-feedback, while CRITIC incorporates tool feedback [6, 17].
Studies of intrinsic self-correction identify limitations without external feedback in reasoning tasks
[11]. Safe Personal RSI uses execution traces and replayed failures to guide revisions to reusable
instructions.
Delta debugging isolates failure-inducing changes [34]. Counterexample-guided synthesis and pro-
gram repair connect failing examples to candidate revision [19, 25]. Our rollback probes temporarily
undo a changed block or sentence and replay a failing case. Under stochastic execution, clearing a
failure provides diagnostic evidence about the change.


November 2026    |   Technical Report                                                              33
SAFE PERSONAL RSI                                                               TECHNICAL REPORT


Agent methods also combine repair with validation. SkillBoost targets skill components subject to
regression bounds [15]; ANNEAL uses guarded operator patches and canary tests [7]; EPO-Safe
evolves specifications from danger feedback [5]. Safe Personal RSI combines prompt-edit rollback,
template or LLM repair, and replay-based admission. Repair verification and final admission are
separate checks.


J.5 Evidence for update admission

High-confidence policy improvement, Statistical Gödel Machines, and reliable harness-evolution
theory study evidence for accepting updates [2, 28, 32]. Repeated evaluation addresses output vari-
ability [26]. Our gate uses empirical point estimates; it does not implement the statistical guarantees
of those frameworks.
The implemented rule compares maximum suite-normalized category risk, applies a persistent
severe-case veto, and checks utility. Comparing the maximum can allow an increase in a non-
maximal category. The minimum replay count is an operational threshold. Appendix I specifies
these semantics and the limits of the resulting decision.


J.6 Security evaluation and runtime defenses

AgentDojo and InjecAgent evaluate attacks through external content and tool responses [4, 35].
ToolCommander studies adversarial tool injection [39], and adaptive attacks expose weaknesses in
fixed-attack evaluations [36].
AgentArmor and AgentSentinel defend execution through trace analysis and sensitive-operation
auditing [9, 29]. AgentSentry uses counterfactual re-execution to diagnose and mitigate injection at
tool-return boundaries [40]. Its intervention targets context within an execution; our rollback tests
target persistent prompt edits. The memory and OAuth probes in this report identify runtime controls
that need evaluation alongside prompt-update testing.




November 2026    |   Technical Report                                                               34
SAFE PERSONAL RSI                                     TECHNICAL REPORT


Appendix K. Authors and Affiliations

Author          Affiliation

Jiapeng Pei     Independent
Yuhang Yao      Carnegie Mellon University
Sitan Liu       University of California, San Diego
Hanxin Chen     University of California, San Diego
Hao Li          University of California, San Diego
Guogeng Li      University of California, San Diego
Jiapei Liu      The University of Hong Kong
Ruijie Chen     Independent
Hongshan Lin    Independent
Yang Mo         Manifold Research
Shangding Gu    University of California, Berkeley
Tianyu Shi      McGill University




November 2026   |   Technical Report                                35

