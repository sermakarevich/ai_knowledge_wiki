# Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories
Source: https://arxiv.org/abs/2607.27250v1
Kind: pdf
Fetched: 2026-10-19T09:12:42.574606+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                               Do Context Files Help Coding Agents?
                                                           A Two-Agent Ablation Study on Real Repositories

                                                                                   Prakhar Khatri
                                                                                Independent Researcher
                                                                           prakharkhatri123@gmail.com



                                                               Abstract                          The two studies differ in agent (Codex-family vs.
                                                                                                 Claude-family), evaluation method, and experi-
                                             Persistent context files (AGENTS.md,
                                                                                                 mental control—making reconciliation impossible
                                             CLAUDE.md) are standard practice for guid-
                                             ing AI coding agents, yet evidence for their        without a study that varies injection strategy under
                                             effectiveness is contradictory. We present          controlled conditions across both agent families.
                                             a controlled ablation of context-injection             This paper presents such a study. We conduct
                                             strategy across two frontier agents (Claude         a controlled ablation of context-injection strategy
                                             Code and Codex), 17 real tasks from 3               on real merged pull requests, evaluated with hid-




arXiv:2607.27250v1 [cs.SE] 28 Jul 2026
                                             repositories (15 shared + 2 Codex-only), and
                                                                                                 den gold tests (SWE-bench Tier-C style), across
                                             288 evaluated runs with gold-test evalua-
                                             tion. Context strategy does not measurably          two frontier agents from different providers. Our
                                             move correctness on either agent (bounded           three strategies—NONE (no context), ALWAYS ON
                                             to ≤10–15pp via equivalence testing). A             (full AGENTS.md in every system prompt), and
                                             failure-mode triage reveals why: agents fail        SELECTIVE (topic-organized wiki files the agent
                                             on implementation skill—feature design,             retrieves on demand)—vary primarily how context
                                             pattern selection, exact wiring—not missing         is delivered (see §3.3 for a caveat on the SELEC -
                                             repository knowledge that a context file could
                                                                                                 TIVE corpus).
                                             supply; a manipulation probe confirms the
                                             real AGENTS.md never converts a near-miss             Our contributions are:
                                             to a pass on either agent. We further show
                                             that borderline task difficulty is agent-specific
                                             (Spearman ρ=0.75), offering a candidate               1. A controlled, two-agent ablation (288 eval-
                                             explanation for prior contradictions: single-            uated runs: 15 Claude tasks + 17 Codex
                                             agent studies draw tasks from different agents’          tasks, each × 3 strategies × 3 repeats) with
                                             informative bands. We release all code, data,            SWE-bench-style gold-test evaluation on real
                                             and analysis.                                            repositories, yielding a bounded null: the
                                                                                                      correctness effect is ≤10pp (Claude) / ≤15pp
                                         1   Introduction
                                                                                                      (Codex).
                                         Repository       context      files—AGENTS.md,
                                         CLAUDE.md, and similar project-level guides—
                                                                                                   2. A failure-mode triage and manipulation
                                         have become ubiquitous infrastructure for AI
                                                                                                      probe demonstrating that real tasks fail on
                                         coding agents. Platforms like Claude Code auto-
                                                                                                      implementation skill, not missing reposi-
                                         load these files into every session; practitioners
                                                                                                      tory knowledge—the mechanism behind the
                                         invest significant effort authoring coding con-
                                                                                                      null—and that the real AGENTS.md cannot
                                         ventions, architectural constraints, and workflow
                                                                                                      convert a near-miss failure to a pass on either
                                         guidance, expecting agents to produce better code
                                                                                                      agent.
                                         as a result.
                                            Yet empirical evidence is contradictory. Lulla
                                         et al. (2026) report that AGENTS.md files im-             3. Evidence that borderline task difficulty is
                                         prove agent efficiency (lower wall-clock runtime             agent-specific: the same task may be trivially
                                         and fewer output tokens), while Gloaguen et al.              solvable for one agent yet challenging for
                                         (2026) find no significant effect on task comple-            another, explaining why single-agent studies
                                         tion when context files are present versus absent.           reach contradictory conclusions.
2   Related Work                                                     File in        In system       Retrievable
                                                       Strategy     workspace        prompt          wiki files
Coding agents and benchmarks. SWE-
bench (Jimenez et al., 2024) established the           NONE              —                —            —
                                                       ALWAYS ON         —       full AGENTS.md        —
issue-to-PR evaluation paradigm for coding
                                                       SELECTIVE         —          retrieval hint wiki/*.md
agents, and subsequent work on agent–computer
interfaces (Yang et al., 2024) shows that harness      Figure 1: The three context-injection strategies. In ev-
design (tool ordering, context budgets, retry          ery condition the workspace AGENTS.md is removed,
logic) materially affects performance independent      so the injection channel is the only context the agent
of the underlying model. Our work builds on            receives. NONE provides no context; ALWAYS ON in-
this paradigm but studies a different variable:        jects the full file each turn; SELECTIVE places topic-
persistent repository context rather than harness      organized wiki files in the workspace that the agent
mechanics.                                             reads on demand, cued by a system-prompt hint. The
                                                       SELECTIVE corpus equals the AGENTS.md for one
Context and memory for agents. Persis-                 repository (opshin) but is a broader auto-generated wiki
tent memory systems for LLM agents range               for the others (§3.3).
from operating-system-style memory manage-
ment (Packer et al., 2023) to session-accumulated
                                                       codebase at query time, whereas AGENTS.md
skill libraries (Wang et al., 2023), and agent
                                                       files represent a static, author-curated context
loops that interleave reasoning, acting, and self-
                                                       layer orthogonal to retrieval—our study isolates
reflection (Yao et al., 2023; Shinn et al., 2023). A
                                                       whether this layer helps, and how.
separate line of work shows that how long con-
texts are arranged matters: models use informa-        Equivalence testing in empirical SE. Tradi-
tion unevenly across a long prompt, often un-          tional null-hypothesis testing cannot confirm the
derusing material placed mid-context (Liu et al.,      absence of an effect (Schuirmann, 1987). Two
2024a)—directly relevant to whether an always-         one-sided tests (TOST) provide bounded equiva-
on AGENTS.md in the system prompt is actu-             lence claims, but remain rare in agent evaluation.
ally attended to. AGENTS.md files represent the        We adopt TOST alongside permutation tests and
simplest form: a static document loaded at ses-        power analysis to characterize our null, following
sion start. Lulla et al. (2026) study the impact       recommendations from empirical software engi-
of these files on Codex-family agents, measuring       neering methodology (Wohlin et al., 2012).
wall-clock time and token usage; they report effi-
ciency improvements but do not control for injec-      3     Method
tion strategy. Gloaguen et al. (2026) run a larger
naturalistic study with Claude-family agents and       3.1    Overview
find no significant effect on correctness. Neither
study isolates injection strategy as an independent    We measure whether the strategy by which repos-
variable, nor do they test across agent families.      itory context is injected into a coding agent affects
                                                       task correctness or efficiency. The independent
Repository-level context for code gen-                 variable has three levels (NONE, ALWAYS ON, SE -
eration. Retrieval-augmented            generation     LECTIVE); the dependent variables are binary cor-
(RAG) (Lewis et al., 2020) has been applied            rectness (gold tests pass/fail) and continuous ef-
to code tasks by retrieving relevant files, func-      ficiency metrics (tool calls, wall-clock time, out-
tions, or documentation before generation,             put tokens, cache usage). Each task is run under
and repository-level benchmarks and retrieval          all three strategies with 3 independent repeats, on
methods—R EPO C ODER (Zhang et al., 2023),             two agents, yielding a within-task paired design.
C ROSS C ODE E VAL (Ding et al., 2023), and R E -      In total the design comprises 291 completed agent
PO B ENCH (Liu et al., 2024b)—specifically target      runs; 3 Claude runs failed to produce a valid gold-
cross-file and repository-scale context. Recent        test evaluation (crash/timeout) and are excluded
work on SWE-bench Verified (OpenAI, 2024)              from correctness, leaving 288 evaluated cells (ef-
refines the benchmark with human-validated in-         ficiency metrics use all completed runs, so their
stances, raising the evaluation bar. However, these    per-cell n varies slightly). Figure 1 illustrates the
efforts focus on what context to retrieve from the     three injection strategies.
3.2   Task Selection and Evaluation                     against the agent’s code. The task passes if and
                                                        only if all gold tests pass. This follows the SWE-
Repositories. We surveyed ∼40 repositories
                                                        bench evaluation protocol: the agent never sees the
drawn from three sources: our own manual scan,
                                                        test files; they serve as an oracle.
and the repository sets of Lulla et al. (2026) and
Gloaguen et al. (2026). We excluded SWE-bench           Safety and isolation. All runs execute on an
repositories (none maintain AGENTS.md files)            egress-locked pod with GitHub DNS blackholed.
and filtered candidates on four criteria: (1) exactly   Git remotes are scrubbed, credentials are stripped,
one root AGENTS.md with no competing instruc-           and git push/commit commands are denied via
tion stack; (2) file quality rated Good or Excellent    PATH shims. Future commit history is pruned
on a structured rubric (coverage of build/test/style    so the agent cannot read gold solutions from git
conventions, architectural guidance, specificity);      log.
(3) feasible pilot setup (no oversized monorepos);
(4) Python-only, to avoid confounding context ef-       3.3   Independent Variable: Injection Strategy
fects with build-system or language differences.        NONE : The AGENTS.md file is removed from
Six repositories survived; we narrowed to three for           the workspace. No repository context is pro-
budget feasibility: pdm (package manager, 477-                vided in the system prompt or accessible to
word context file), firebase-admin-python (cloud              the agent. The agent works from the code-
SDK, 1236-word file rated “Excellent”), and op-               base alone.
shin (domain-specific compiler, 248-word file).
                                                        ALWAYS ON: The full AGENTS.md content is
These span distinct domains (tooling, cloud infras-
                                                              injected into the system prompt every turn,
tructure, compilers) and AGENTS.md quality lev-
                                                              preceded by a framing sentence (“The fol-
els (248–1236 words).
                                                              lowing is the repository’s AGENTS.md
Tasks. We mine tasks from merged pull requests                guide...”). The file is removed from the
via the GitHub API: the PR description becomes                workspace to prevent double-reading.
the agent prompt, the base commit the starting          SELECTIVE: Topic-organized            wiki      files
state, and the PR’s own test files the gold evalua-           (e.g.,         wiki/architecture.md,
tion. We keep PRs that (1) add or modify test files           wiki/error-handling.md) are placed
(required for gold-test scoring; without tests one            in the workspace, and a system-prompt hint
falls back to fuzzy diff-overlap, which inflates ap-          tells the agent to consult wiki/*.md; the
parent variance), (2) are non-trivial (multiple files         agent retrieves relevant files on demand via
or >50 LOC), and (3) need no external credentials             its Read tool. Caveat on the SELECTIVE
or services (for the egress-locked pod). This yields          corpus. The wiki is content-matched to
an initial batch of 12 tasks (4 per repository, span-         the AGENTS.md for only one repository
ning medium and complex difficulty). To avoid a               (opshin: a single overview.md equal to
floor/ceiling design—where every task is too easy             the 256-word file). For pdm and firebase the
or too hard for any manipulation to register—we               wiki is a broader, auto-generated repository
ran a Codex screening sweep over 84 candidate                 wiki—roughly 10× and 18× the words
tasks (3 strategies × 1 repeat) to locate the border-         of the AGENTS.md, respectively—so for
line band (0<pass<1), adding 4 borderline tasks.              those repositories SELECTIVE varies both
Screening also surfaced a portability bug in our ef-          the delivery channel and the context corpus.
fort classifier (§4.4). The final set is 17 tasks for         We treat this as a known confound: it means
Codex and 15 for Claude; two high-effort tasks are            SELECTIVE is best read as “on-demand
Codex-only, dropped from the Claude arm under                 retrieval from a repository wiki” rather than
an Anthropic budget cap. Because the borderline               a pure re-packaging of the AGENTS.md.
band was calibrated on Codex, the screened tasks              Notably, the larger corpus only strengthens
need not be borderline for Claude—an instance of              the correctness null—it gave the agent
the agent-specific difficulty we analyze in §4.3.             strictly more material and still did not raise
                                                              pass-rates (§4.1).
Evaluation (Tier-C). After the agent completes,
we extract test files from the gold PR diff, apply        In all conditions, the AGENTS.md file itself is
them onto the agent’s workspace, and run them           removed from the workspace, so each strategy de-
livers only what it explicitly provides. The within-    Table 1: Pass-rate by strategy and agent. Omnibus per-
strategy contrasts are clean; the corpus caveat         mutation p-values test whether strategy explains cor-
                                                        rectness beyond task difficulty.
above qualifies the SELECTIVE arm and is revis-
ited in the Limitations.                                    Strategy    Claude (15 tasks)   Codex (17 tasks)
3.4   Agents                                                NONE          53.3% (24/45)      58.8% (30/51)
                                                            ALWAYS ON     55.6% (25/45)      56.9% (29/51)
We run two frontier coding agents from different            SELECTIVE     55.6% (25/45)      52.9% (27/51)
providers:                                                  Omnibus p         1.000               0.66
   • Claude Code (claude-sonnet-4-6,
     Anthropic).     Multi-turn, tool-use agent
                                                            • Paired Wilcoxon signed-rank tests with
     invoked       via       claude --print
                                                              Holm-Bonferroni correction for efficiency
     --bare --output-format
                                                              metrics (family of 12 tests across 3 pairs ×
     stream-json.         Context injected via
                                                              4 metrics).
     --append-system-prompt.              Cost-
     capped at $6/run.                                      • TOST equivalence: task-clustered bootstrap
   • Codex CLI (gpt-5.5, OpenAI, ChatGPT-                     (10k) on paired strategy differences; equiva-
     plan auth). Single-session agent invoked via             lence declared if 95% CI falls within ±δ.
     codex exec --json. Context injected
                                                            • Monte Carlo power: simulate binary out-
     by prepending to the user prompt (Codex
                                                              comes under varying true ∆ and ntasks to de-
     lacks a system-prompt flag). Turn-capped at
                                                              termine minimum detectable effect (MDE)
     120 via watchdog.
                                                              and sample size for 80% power.
  Both agents use the same workspace, task
prompt, and evaluation pipeline. The injection-         4     Results
channel asymmetry (system prompt vs. user-turn
prepend) is a noted confound (see Limitations).         4.1    Correctness: No Strategy Effect (Both
                                                               Agents)
3.5   Efficiency Metrics                                Table 1 presents pass-rates by strategy and agent.
We distinguish portable metrics (comparable             Neither agent shows a statistically significant strat-
across agents) from agent-specific metrics:             egy effect.
   • Portable: tool calls, wall-clock duration,            For Claude, all pairwise strategy differences
     output tokens.                                     are ≤2.3pp. For Codex, the largest difference is
                                                        5.9pp (NONE vs. SELECTIVE), driven by per-task
   • Agent-specific: cache-read tokens, cache-          noise at n=3 repeats. The omnibus permutation
     creation tokens (Claude only; Codex folds          test shows no detectable strategy effect (p=1.00
     cached input into input tokens with no             Claude; p=0.66 Codex). We note this test is in-
     separate accounting).                              trinsically low-power here: the floor/ceiling struc-
   Turns are excluded as a cross-agent metric:          ture (§4.3) leaves little marginal-pass-rate variance
Codex emits exactly 1 turn.completed event              to permute, so the p=1.00 is close to mechanical
per session regardless of work performed (a classi-     and the substantive null is carried by the dynamic-
fier artifact we discovered during screening; §4.4).    range (borderline) subset analyzed below, not by
                                                        the omnibus alone.
3.6   Statistical Analysis                                 Figure 2 makes the null visible at the task level:
The unit of analysis is the task (not the repeat).      for almost every task the three strategy markers
For each (task, strategy) pair, the 3 repeats are av-   coincide at a pass-rate of 0 or 1 (the floor/ceiling
eraged to yield one value per task per strategy. We     structure of §4.3), and the few tasks where the
then apply:                                             markers separate are precisely the agent-specific
                                                        borderline tasks—different tasks for each agent.
   • Omnibus permutation test: strategy labels
     permuted within-task (10,000–20,000 itera-         The null holds with dynamic range. A poten-
     tions); test statistic = variance of marginal      tial objection is that the null reflects floor/ceiling
     strategy pass-rates.                               effects (tasks too easy or too hard for context to
                                        none          always_on           selective
                         Claude Code (sonnet-4-6)                                     Codex (gpt-5.5)
         pdm#3781                                             pdm#3781
         pdm#3769                                            opshin#616
        opshin#616                                           opshin#614
                                                             opshin#609
      firebase#940
                                                             opshin#595
      firebase#939
                                                           firebase#940
      firebase#932                                         firebase#939
        opshin#595                                            pdm#3769
      firebase#906                                         firebase#926
         pdm#3790                                          firebase#906
         pdm#3797                                            opshin#598
                                                           firebase#932
        opshin#610
                                                              pdm#3797
        opshin#605
                                                              pdm#3790
        opshin#598                                           opshin#610
      firebase#926                                           opshin#605
      firebase#920                                         firebase#920

                     0        1/3        2/3          1                   0           1/3        2/3       1
                           pass-rate (3 repeats)                                 pass-rate (3 repeats)

Figure 2: Per-task pass-rate (3 repeats) by injection strategy, one panel per agent, tasks ordered by mean pass-rate.
For the large majority of tasks the NONE/ALWAYS ON/SELECTIVE markers coincide—strategy does not move
correctness—and tasks sit at the floor (0) or ceiling (1). The markers separate only on the handful of borderline
tasks, which differ by agent (e.g. pdm#3790 for Claude; pdm#3769, firebase#926 for Codex), illustrating the agent-
specific difficulty of §4.3.


matter). We address this with borderline-task ex-           mechanically rather than as a strategy benefit:
pansion: on 4 Codex-borderline tasks (17–67%                SELECTIVE keeps only a short retrieval hint
baseline pass rate), NONE achieves 58% vs. AL -             in the system prompt and reads a few files on
WAYS ON 42% and SELECTIVE 42%—context in-                   demand, whereas ALWAYS ON re-presents the
jection does not help even where the design has             whole AGENTS.md each turn—so the footprint
power to detect an effect.                                  difference follows from the delivery mechanics
                                                            (and, for pdm/firebase, from a different wiki
Equivalence bounds. Descriptive equivalence
                                                            corpus; §3.3), not from context making the agent
testing (TOST on the task-clustered bootstrap)
                                                            more capable.
bounds every pairwise strategy difference to
<10pp for Claude and <15pp for Codex—                       Codex. All efficiency metrics are flat across
compatible with the >30pp MDE (§4.5) because                strategies: tool calls 32/32/32, output tokens
the observed point estimates are ≈0, not a pow-             ±3.8%, duration ±3.8% (all |dz |<0.2, negligible
ered equivalence claim given n=15–17 clusters.              effect size).
4.2   Efficiency: Two Narrow Process Signals,               A        within-agent       process         effect
      Otherwise Null                                        (Claude × opshin). A second, narrow effi-
Claude. SELECTIVE uses significantly less                   ciency signal survives. On opshin—the one
cache-creation tokens than NONE (unanimous                  repository whose AGENTS.md carries explicit
11/11 tasks lower; p=0.001, pHolm =0.012).                  runtime/compile-time warnings (“the full test suite
Directional but non-significant trends appear               takes >20 minutes”)—Claude’s within-task wall-
for cache-read (9/11 lower, p=0.067) and AL -               clock time is ∼24% lower under context (NONE
WAYS ON vs. SELECTIVE duration (8/11 lower,                 2689s vs. ALWAYS ON 2066s vs. SELECTIVE
p=0.054). No significant effect on turns or tool            2032s; faster-with-context on 4/5 tasks, sign-flip
calls after correction. We read this cache result           p=0.125, underpowered at n=5). What lifts this
Table 2: Claude on opshin: context reduces blind full-    Table 3: Agent-specific difficulty.     Pass counts
suite test runs and wall-clock time. Full-suite count =   none/always/selective; bold marks the borderline out-
pytest invocations targeting the whole suite per cell.    come. pdm#3790 is borderline for Claude only;
                                                          pdm#3769 for Codex only.
      Strategy    Full-suite runs/cell   Duration (s)
      NONE               3.67               2689                 Task           Claude            Codex
      ALWAYS ON          2.44               2066                 pdm#3790    1/3 · 2/3 · 1/3   0/3 · 0/3 · 0/3
      SELECTIVE          1.67               2032                 pdm#3769    3/3 · 3/3 · 3/3   2/3 · 3/3 · 1/3



above noise is a dose-dependent mechanism:                man ρ=0.75, p=0.001; Pearson r=0.77): diffi-
counting the agent’s pytest invocations, the              culty largely transfers, yet the informative band
number of blind full-suite runs per cell falls mono-      does not. Of the 15 shared tasks, 6 are borderline
tonically NONE 3.67 → ALWAYS ON 2.44 →                    (0<pass<1) for exactly one agent, and 6 differ in
SELECTIVE 1.67 (Table 2), directional under               floor/ceiling status across agents—so for roughly
a within-task paired test (fewer on 3/4 tasks,            40% of tasks, the agent that would reveal a context
p=0.25, n=4; per-task counts in Appendix B).              effect is not the same agent.
Stripped of the AGENTS.md warning, the agent                 This offers a candidate explanation for prior
repeatedly runs the slow full suite; given the            contradictions—a hypothesis we cannot test di-
warning, it runs targeted tests instead. The dose         rectly without their exact task sets: if Paper
ordering      (SELECTIVE < ALWAYS ON < NONE)              1 (Codex-family) and Paper 2 (Claude-family)
matches both the full-suite count and the du-             drew tasks that landed in different agents’ bor-
ration. The scope is deliberately narrow: the             derline bands, they would observe different con-
effect appears only for Claude (Codex duration            text effects—not because context inherently helps
is flat) and only on opshin (firebase shows the           or doesn’t, but because the informative range is
opposite +82s direction—a fast repository with            agent-specific. A practical consequence is that ab-
little to warn about). Like the cache signal, it is       lation studies must screen tasks per agent; a bor-
a process effect (how the agent works), not an            derline set calibrated on one agent gives another
outcome effect (correctness, still null). We report       agent mostly floor/ceiling tasks, where no manip-
it as exploratory: it emerged from a post-hoc             ulation can show an effect.
mechanism analysis rather than the pre-registered
efficiency-metric family, and we therefore do not         4.4   Classifier Portability Lesson
fold it into the Holm-corrected confirmatory tests        During borderline screening, our effort classi-
below.                                                    fier (split on turns≥30) silently misclassified all
                                                          Codex tasks as “trivial” because Codex emits
Cross-agent comparison (portable metrics,                 exactly 1 turn.completed event per ses-
qualitative). Codex is consistently leaner (fewer         sion. Eight genuinely high-effort tasks (18–51
tool calls, less wall-clock time, fewer output            tool calls, 410–1220s) were incorrectly dropped.
tokens) at a slightly lower pass-rate. We re-             Reclassifying on tool calls—the pre-registered
port this only qualitatively: the agents differ           portable metric—recovered them. This demon-
in injection channel (§3.3), tokenizer, and to-           strates that turn-based metrics are non-portable
ken accounting (Codex folds cached input into             across agent architectures.
input tokens), so any between-agent gap is
confounded. Our actual contrast—the within-               4.5   Power Analysis and Detection Limits
agent strategy comparison—is unaffected.                  Our Monte Carlo simulation (§3.6) reveals:

4.3     Agent-Specific Borderline Tasks                      • MDE at n=17, reps=3: even a large
A striking cross-agent finding: the same task oc-              ∆=30pp effect is caught only 57% of the
cupies different difficulty bands depending on the             time; smaller effects fare worse.
agent.                                                       • Detecting ∆=10pp at 80% power requires
   This is not merely anecdotal. Across the 15                 ∼120–200 tasks.
tasks both agents attempted, per-task pass rates
are positively but imperfectly correlated (Spear-            • Adding repeats barely helps (n=17, reps
      3→10: power increases 13%→58% for                 Table 4: Manipulation-validity probe: pass-rate
      ∆=15pp).                                          (none/always/selective) on the two convention-closest
                                                        near-miss tasks. The real AGENTS.md never converts
  Task-level variance dominates: scaling requires       a failure to a pass on either agent; in the single task with
more tasks, not more repeats. This is a method-         cross-agent range (Claude, 907), more context does not
                                                        improve correctness.
ological finding relevant to future ablation study
designs.                                                      Task                Codex             Claude

5     Discussion                                              907 (firebase)   0/3 · 0/3 · 0/3   2/3 · 1/3 · 0/3
                                                              554 (opshin)     0/3 · 0/3 · 0/3   0/3 · 0/3 · 0/3
5.1    Why the Null Holds: Skill, Not
       Knowledge
                                                        not low-quality files. This is our own rubric as-
The failure-mode triage (§5.1) reveals why context      sessment, not a third-party audit. Second, we re-
files do not help. We inspected the near-miss fail-     ran the two convention-closest near-misses (op-
ures (1–4 failing gold tests)—the tasks most likely     shin 554, firebase 907) under all three strategies, 3
to flip with one additional piece of information:       repeats, on both agents (36 cells), to test whether
                                                        the real, unmodified AGENTS.md can flip a near-
    • Task 510 (opshin): requires a subtle union-
                                                        miss to a pass (Table 4).
      expansion optimization. The agent built the
                                                           The result confirms the pre-registration and
      entire optimization pass but introduced a cor-
                                                        sharpens it. (1) No helpful flip anywhere: the real
      rectness bug. Gap: engineering precision, not
                                                        AGENTS.md never rescues a near-miss (Codex
      a missing fact.
                                                        fails 18/18 regardless of strategy; task 907’s NONE
    • Task 907 (firebase): requires proactive auth-     near-miss of 109 pass / 1 fail never crosses). (2) In
      token refresh. The agent implemented reac-        the one task with cross-agent range, more context
      tive retry instead. Gap: architectural pattern    did not help: task 907 is Codex-hard but Claude-
      choice, not secret knowledge.                     borderline, and Claude passes it 2/3 under NONE,
                                                        1/3 under ALWAYS ON, 0/3 under SELECTIVE. We
    • Task 554 (opshin): requires rejecting V2          do not claim a general downward effect—this is a
      validator arguments. The agent knew the V3        single task at n=3 repeats—but the trend is clearly
      rule (from the code) but miswired the check.      non-positive, and no condition on either agent pro-
      Gap: exact behavioral specification.              duced a flip toward passing. (3) Task 554 is
                                                        Claude-floored, another instance of agent-specific
    • Task 593 (opshin): requires type-narrowing        difficulty (§4.3). The probe is a stronger answer
      through isinstance + assert. Gap:                 to “did your manipulation do anything?” than a
      deep type-system reasoning.                       bare null: across both agents the real AGENTS.md
   None of these failures isolate a knowable-fact       never converts a near-miss to a pass. The manipu-
gap that an AGENTS.md could fill. They fail on          lation is not inert (it can perturb behavior, and our
implementation skill—feature design, pattern se-        files rate Good/Excellent on our quality rubric); it
lection, exact wiring—not on missing repository-        simply does not supply the implementation skill
private knowledge.                                      that gates these tasks.

5.2    Manipulation-Validity Probe                      5.3   Reconciling Prior Work

The triage motivates an obvious objection: per-         Our results suggest a reconciliation of the Paper
haps the null reflects an inert manipulation—we         1 / Paper 2 contradiction (offered as a hypothe-
injected text that did nothing measurable. We           sis, since we do not have access to their exact task
address this directly with a pre-registered probe.      sets):
First, we rated our three context files against a         1. Context files do not improve correctness on
structured quality rubric we applied across a 40-            either agent family (confirming Paper 2).
repository AGENTS.md corpus (scoring coverage
of build/test/style conventions, architectural guid-      2. The efficiency gain Paper 1 reports likely re-
ance, and specificity); on this rubric firebase rates        flects the mechanical cost of context injec-
“Excellent,” pdm and opshin “Good”—they are                  tion (larger prompts → more tokens), not a
       task-performance improvement. Notably, Pa-         egy, and a dose-dependent reduction in blind full-
       per 2 reports the opposite sign on its own         suite test runs on the one repository whose con-
       cost metric—context files increase inference       text file warns about test cost—neither changes the
       cost by over 20%—consistent with injec-            correctness outcome.
       tion mechanics, not agent capability, driv-           Our failure-mode analysis and probe reveal the
       ing these numbers in either direction de-          mechanism: real coding tasks fail on implementa-
       pending on setup. Our SELECTIVE strat-             tion skill, not missing repository knowledge that a
       egy achieves a real cache-efficiency reduc-        context file could supply; across both agents the
       tion (pHolm =0.012), but this is likewise an ar-   real context file never converts a near-miss to a
       tifact of injection mechanics, not agent capa-     pass (and in the single Claude task with cross-
       bility.                                            agent dynamic range, at n=3 repeats, the trend
                                                          was non-positive—a single-task observation, not
    3. Prior disagreements may reflect agent-             a general downward effect). The “borderline is
       specific borderline effects (§4.3): a task in      agent-specific” finding explains prior contradic-
       one agent’s informative band appears in an-        tions and implies that future ablation studies must
       other’s floor/ceiling.                             screen tasks per-agent to achieve informative dy-
5.4    Practitioner Implications                          namic range.
                                                             We release our full experimental harness, 291-
The AGENTS.md files in our sample are real-               run dataset (288 evaluated cells), and power anal-
world context files representative of practitioner        ysis code to support future work on scaling this
effort—style guides, architectural notes, error-          design to the ∼120-task threshold needed for pow-
handling conventions. Scoped to our setting—3             ered equivalence at 10pp.
Python repositories, naturalistic style-guide-type
context, and the injection channel rather than            Limitations
content—we detect no correctness benefit: in this
                                                            1. Sample size. 15/17 tasks with 3 repeats.
sample, generic context files do not measurably
                                                               MDE >30pp; a 10pp effect is undetectable.
improve coding-agent correctness (bounded to
                                                               Our TOST bounds the effect to <10–15pp
<10–15pp; see Limitations). We cannot rule out
                                                               but cannot achieve narrower equivalence
benefits for other languages, larger repositories, or
                                                               without ∼120 tasks.
purpose-built task-specific context; the safe read-
ing is that effort spent on generic context docu-           2. Repository diversity. Three Python repos-
ments may pay off less than effort on task de-                 itories. Results may not generalize to other
composition, tooling, or example-driven prompt-                languages, larger codebases, or repositories
ing. One nuance is genuinely actionable, however:              with exceptionally detailed context files.
even when context does not change pass/fail, it
can change how the agent works—our SELECTIVE                3. Injection-channel asymmetry. Claude re-
strategy measurably reduces wasted full-suite test             ceives context via system prompt; Codex via
runs (Table 2)—so context may still earn its place             user-turn prepend (no system-prompt flag).
on cost and latency grounds.                                   This is a confound between the agent arms,
                                                               though the within-agent strategy comparison
6     Conclusion                                               remains clean.
We presented a controlled ablation of context-              4. Ecological validity. Our ALWAYS ON con-
injection strategy for coding agents, spanning 291             dition injects context via system prompt ev-
agent runs (288 evaluated) across two frontier                 ery turn, which is stronger than the natu-
agents and 17 real-world tasks, plus a 36-cell                 ral workflow (agent reads the file once from
manipulation-validity probe. Context-injection                 the workspace). We argue that if guaran-
strategy does not measurably move correctness                  teed presence does not help, natural discov-
(observed effects bounded to <10–15pp via de-                  ery cannot either—but this is an inference,
scriptive TOST equivalence; not a powered equiv-               not a direct measurement. A fourth “natural”
alence claim, §4.5). The two surviving efficiency              condition where the file simply exists in the
effects are both narrow and process-level: a cache-            workspace would strengthen ecological va-
footprint reduction for Claude’s SELECTIVE strat-              lidity.
5. Selective is our construction, and its cor-             result.
   pus is not content-matched. The wiki-split
   design and retrieval hint are specific choices;    Ethics Statement
   alternative selective strategies (e.g., semantic   This study involves no human subjects or personal
   retrieval) might yield different results. More     data. The experimental subjects are AI coding
   importantly, the SELECTIVE wiki equals the         agents operating on public open-source reposito-
   AGENTS.md only for opshin; for pdm and             ries. All agent runs execute in an egress-locked
   firebase it is a broader auto-generated reposi-    sandbox that prevents any modification of exter-
   tory wiki (∼10×/18× larger), so SELECTIVE          nal state (no pushes, commits, or pull requests
   confounds delivery channel with context cor-       reach GitHub); see Appendix A. AI coding agents
   pus for two of three repositories (§3.3). This     (Claude Code, Codex) are the object of study, not
   does not threaten the correctness null (the        authoring tools. Separately, the authors used an AI
   larger corpus, if anything, gave SELECTIVE         assistant for drafting support and code scaffolding;
   an advantage it did not convert into passes),      all experimental results, statistics, and claims were
   but it does mean we cannot cleanly attribute       verified by the authors against the released data.
   the SELECTIVE cache-footprint reduction to
   channel alone, and a content-matched split
   is required before interpreting SELECTIVE          References
   as a pure channel manipulation. We leave           Yangruibo Ding, Zijian Wang, Wasi Uddin Ahmad,
   an equal-content SELECTIVE arm across all            Hantian Ding, Ming Tan, Nihal Jain, Murali Kr-
   repositories to future work.                         ishna Ramanathan, Ramesh Nallapati, Parminder
                                                        Bhatia, Dan Roth, and Bing Xiang. 2023. Cross-
                                                        CodeEval: A diverse and multilingual benchmark
6. Inert-manipulation concern. Our context
                                                        for cross-file code completion. In Advances in
   files are naturalistic (not purpose-built for        Neural Information Processing Systems (NeurIPS).
   specific tasks). The manipulation-validity           ArXiv:2310.11248.
   probe (§5.2) shows the real AGENTS.md can
                                                      Thibaud Gloaguen, Niels Mündler, Mark Müller,
   perturb behavior but never converts a near-          Veselin Raychev, and Martin Vechev. 2026. Eval-
   miss to a pass, and our own rubric assess-           uating AGENTS.md: Are repository-level con-
   ment rates the files Good/Excellent—so the           text files helpful for coding agents?  Preprint,
   null is not an artifact of low-quality or inert      arXiv:2602.11988. ArXiv:2602.11988.
   context. Whether purpose-built, task-specific      Carlos E. Jimenez, John Yang, Alexander Wettig,
   context (a fact the agent provably cannot in-        Shunyu Yao, Kexin Pei, Ofir Press, and Karthik
   fer) would help remains an open question for         Narasimhan. 2024. SWE-bench: Can language
                                                        models resolve real-world GitHub issues? In Inter-
   future work.                                         national Conference on Learning Representations
                                                        (ICLR). ArXiv:2310.06770.
7. Model-version snapshot. All results are
   specific to claude-sonnet-4-6 and                  Patrick Lewis, Ethan Perez, Aleksandra Piktus,
   gpt-5.5 as of this study; agent behavior,            Fabio Petroni, Vladimir Karpukhin, Naman Goyal,
                                                        Heinrich Küttler, Mike Lewis, Wen-tau Yih,
   and hence the null, may shift as these models        Tim Rocktäschel, Sebastian Riedel, and Douwe
   are updated.                                         Kiela. 2020. Retrieval-augmented generation for
                                                        knowledge-intensive NLP tasks. In Advances in
8. Mixed provenance. Claude repeat-0 ran on a           Neural Information Processing Systems (NeurIPS).
   local machine; repeats 1–2 on the pod. A sen-        ArXiv:2005.11401.
   sitivity analysis that drops repeat-0 entirely     Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paran-
   and re-estimates the contrasts from the pod-         jape, Michele Bevilacqua, Fabio Petroni, and Percy
   only repeats leaves the correctness null intact:     Liang. 2024a. Lost in the middle: How language
   Claude’s marginal pass-rates remain 53–55%           models use long contexts. Transactions of the
                                                        Association for Computational Linguistics (TACL).
   under all three strategies, and every paired         ArXiv:2307.03172.
   strategy contrast stays within ±3.3pp (largest
   shift: SELECTIVE − NONE moves from +2.2            Tianyang Liu, Canwen Xu, and Julian McAuley.
                                                         2024b. RepoBench: Benchmarking repository-level
   to 0.0pp). Behavior is also stable on matched         code auto-completion systems. In International
   cross-check cells (e.g. 22 vs. 23 turns). The         Conference on Learning Representations (ICLR).
   provenance split therefore does not drive the         ArXiv:2306.03091.
Jai Lal Lulla, Seyedmoein Mohsenimofidi, Matthias         A    Experimental Harness Details
   Galster, Jie M. Zhang, Sebastian Baltes, and
   Christoph Treude. 2026.     On the impact of           Safety layers. Our harness implements
   AGENTS.md files on the efficiency of AI                defense-in-depth to prevent the agent from
   coding agents.     Preprint, arXiv:2601.20404.         modifying external state: (1) DNS blackhole
   ArXiv:2601.20404.
                                                          for GitHub (egress lock); (2) git remote
OpenAI. 2024.    Introducing SWE-bench veri-              remove on all workspace remotes; (3) git
  fied.   OpenAI blog post and dataset re-                push/commit/remote denied via PATH
  lease.      https://openai.com/index/                   shims and Claude’s --disallowedTools;
  introducing-swe-bench-verified/.                        (4) GH TOKEN/GITHUB TOKEN stripped from
                                                          environment; (5) future git history pruned (agent
Charles Packer, Sarah Wooders, Kevin Lin, Vivian
  Fang, Shishir G. Patil, Ion Stoica, and Joseph E.       cannot git show the gold commit).
  Gonzalez. 2023. MemGPT: Towards LLMs as op-
  erating systems. arXiv preprint arXiv:2310.08560.       Evaluation pipeline. After agent completion:
                                                          (1) capture diff against base sha; (2) restore
Donald J. Schuirmann. 1987. A comparison of the two       gold test files to base state; (3) apply gold test
  one-sided tests procedure and the power approach        patch; (4) run pytest with per-repo configura-
  for assessing the equivalence of average bioavail-      tion; (5) pass iff all gold tests pass with zero fail-
  ability. Journal of Pharmacokinetics and Biophar-
  maceutics, 15(6):657–680.                               ures/errors.

Noah Shinn, Federico Cassano, Edward Berman, Ash-         B   Per-Task Results
  win Gopinath, Karthik Narasimhan, and Shunyu
  Yao. 2023. Reflexion: Language agents with              Figure 2 plots per-task pass-rates for both
  verbal reinforcement learning. In Advances in           agents. The complete per-task pass/fail counts
  Neural Information Processing Systems (NeurIPS).        are available in the supplementary material
  ArXiv:2303.11366.                                       (results summary.csv)         alongside    the
                                                          experiment full.db SQLite database.
Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Man-
  dlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and          Opshin full-suite test runs (§4.1). Per-task
  Anima Anandkumar. 2023. Voyager: An open-
  ended embodied agent with large language mod-
                                                          blind full-suite pytest counts (NONE / mean-
  els. Transactions on Machine Learning Research          context) behind Table 2: task 595 2.50/0.75,
  (TMLR); arXiv:2305.16291.                               task 605 1.20/1.25, task 610 2.50/0.67, task 616
                                                          9.33/6.25. Three of four tasks run fewer full-suite
Claes Wohlin, Per Runeson, Martin Höst, Magnus C.        invocations under context; task 605 runs counter
  Ohlsson, Björn Regnell, and Anders Wesslén. 2012.
                                                          to the trend.
  Experimentation in Software Engineering. Springer.

John Yang, Carlos E. Jimenez, Alexander Wettig, Kil-
                                                          C    Reproduction and Data Availability
  ian Lieret, Shunyu Yao, Karthik Narasimhan, and         We release the full experimental harness, the
  Ofir Press. 2024. SWE-agent: Agent-computer in-
  terfaces enable automated software engineering. In      context-injection    strategy     implementations
  Advances in Neural Information Processing Systems       (NONE/ALWAYS ON/SELECTIVE), the defense-
  (NeurIPS). ArXiv:2405.15793.                            in-depth safety layer, the task specifications, the
                                                          statistical analysis code, the 291-run ablation
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du,                dataset (288 evaluated cells) and 36-cell probe
  Izhak Shafran, Karthik Narasimhan, and Yuan
  Cao. 2023. ReAct: Synergizing reasoning and             (experiment full.db, probe codex.db,
  acting in language models.    In International          probe claude.db), and an aggregated per-
  Conference on Learning Representations (ICLR).          cell results table (results summary.csv).
  ArXiv:2210.03629.                                       Raw agent transcripts are available from the
                                                          authors on request. The repository is public:
Fengji Zhang, Bei Chen, Yue Zhang, Jacky Keung,
  Jin Liu, Daoguang Zan, Yi Mao, Jian-Guang Lou,          https://github.com/codeprakhar25/
  and Weizhu Chen. 2023. RepoCoder: Repository-           context-files-coding-agents.
  level code completion through iterative retrieval and   # Requires: experiment_full.db
  generation. In Conference on Empirical Meth-            python3 power_analysis.py \
  ods in Natural Language Processing (EMNLP).                     experiment_full.db codex
  ArXiv:2303.12570.                                       python3 power_analysis.py \
        experiment_full.db claude_code
python3 efficiency_stats_correct.py

