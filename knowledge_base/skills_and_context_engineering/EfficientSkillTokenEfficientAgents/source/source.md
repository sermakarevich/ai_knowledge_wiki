# EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents
Source: https://arxiv.org/abs/2611.19823
Kind: pdf
Fetched: 2026-11-29T15:33:21.599024+00:00
Tool: pdftotext
Research-Target: EfficientSkill: Google/Purdue token-efficient skills for multi-turn agents

                                         E FFICIENT S KILL: Learning Skills for Token-Efficient Multi-Turn Agents


                                                        Deep Shah1 , Sanket Badhe1 , Nehal Kathrotia1 , Priyanka Tiwari2
                                                                              1
                                                                                  Google LLC, 2 Purdue University




                                                               Abstract                                • High Output Cost and Quadratic History
                                                                                                         Growth: Output and reasoning tokens cost




arXiv:2611.19823v1 [cs.CL] 15 Nov 2026
                                             Reflective skill optimizers improve multi-turn              up to 5× input rates and drive up per-turn
                                             LLM agents by revising instructions from
                                                                                                         billing. Moreover, because multi-turn APIs re-
                                             failed and successful rollouts, yet accumulating
                                             edge-case rules bloats prompts, inflates token              send the growing interaction history at every
                                             use, and pushes agents into long, error-prone               turn, cumulative input tokens grow quadratically
                                             loops. We introduce E FFICIENT S KILL, a two-               (Sayed Ali et al., 2026; Liu, 2026).
                                             step framework that first discovers a reliable
                                             skill without token penalties, and then warm-             • Prompt Over-Fitting and Multi-Turn Drift:
                                             starts accuracy-guarded pruning from that skill              Repeatedly patching instructions for edge cases
                                             to compress instructions, bound agent turns,                 yields over-fitted prompts. Rather than acting
                                             and offload reusable code into workspace util-               decisively, agents fall into hesitant re-inspection
                                             ities with zero implementation prompt cost.                  loops, unproductive deliberation turns, and cas-
                                             Across four frontier, mid-tier, and open-weight              cading execution errors (Laban et al., 2026;
                                             models on MATH-500, ALFW ORLD, and
                                                                                                          Khanal et al., 2026).
                                             S PREADSHEET B ENCH, E FFICIENT S KILL cuts
                                             output tokens over unconstrained E VO S KILL                Efficiency methods for prompts (Nayab et al.,
                                             on 11 of 12 configurations (by up to 80%)                2026; Xu et al., 2025; Han et al., 2025) and single-
                                             while raising mean accuracy on every bench-              stage cost-regularized optimizers (Zhao et al., 2025;
                                             mark, including +14.3 and +17.5 percentage-              Shah et al., 2026) penalize token usage from the
                                             point gains on S PREADSHEET B ENCH with
                                                                                                      start of search. When an agent begins with a low-
                                             Gemini 3.8 Flash and Grok 4.1 Fast by replac-
                                             ing stalled loops with compact workflows. By
                                                                                                      accuracy prompt on an unfamiliar environment,
                                             shrinking both generated tokens and replayed             solving the task first requires exploratory instruc-
                                             history, E FFICIENT S KILL lowers total token            tions and diagnostic steps; penalizing tokens too
                                             usage and serving cost across every evaluated            early suppresses and stalls optimization near its
                                             configuration, with or without full-prefix KV            starting accuracy. Conversely, post-hoc compres-
                                             caching.                                                 sors such as SkillReducer (Gao et al., 2026) trim
                                                                                                      static skill instructions (−27% input tokens) with-
                                         1   Introduction                                             out shortening the reasoning or actions an agent
                                         Coding and tool-use agents increasingly organize             generates at runtime.
                                         domain knowledge into modular skill packages that               We introduce E FFICIENT S KILL (Figure 1, Algo-
                                         pair natural-language instruction documents with             rithm 1), a sequential two-phase framework that
                                         executable workspace scripts and utilities (Li et al.,       first discovers a reliable skill (A∗ ) and then
                                         2026; Alzubi et al., 2026). Recent reflective opti-          learns a token-efficient skill (S ∗ ). From mini-
                                         mizers automate skill authoring by iteratively revis-        mal seed S0 , Phase 1 repairs failed rollouts without
                                         ing instructions from failed execution traces (Yuk-          length penalties to establish target-model validation
                                         sekgonul et al., 2025; Agrawal et al., 2026; Alzubi          accuracy A∗ . Phase 2 starts from A∗ and evolves to
                                         et al., 2026; Moll et al., 2026), yet optimize almost        minimize output tokens while ensuring that candi-
                                         exclusively for task accuracy.                               date accuracy is only allowed to be slightly below
                                            In multi-turn deployments, optimizing skills for          validation accuracy A∗ .
                                         accuracy alone creates two compounding prob-                    Evaluating E FFICIENT S KILL across four fron-
                                         lems:                                                        tier, mid-tier, and open-weight models on MATH-

                                                                                                  1
Figure 1: Overview of E FFICIENT S KILL. From minimal seed S0 , Phase 1 repairs failed rollouts on frozen agent
M without token penalties to discover anchor skill A∗ . Warm-starting from A∗ , Phase 2 prunes episodic output
tokens (Eout ) under a ≥ 0.90 A∗ validation gate, yielding concise rules and zero-body-cost workspace tools (S ∗ ).

500, ALFW ORLD, and S PREADSHEET B ENCH                       et al., 2023; Wang et al., 2024a; Qian et al., 2023;
against unconstrained skill evolution (E VO S KILL)           Cai et al., 2024), while TroVE (Wang et al., 2024c)
(Alzubi et al., 2026) yields four main findings:              and AWM (Wang et al., 2025) induce code tool-
1. Substantial Output Compression (§5.1):                     boxes and workflows. Recent work standardizes
   Across MATH-500, ALFW ORLD, and                            modular skill packages pairing Markdown instruc-
   S PREADSHEET B ENCH, E FFICIENT S KILL cuts                tions with auxiliary scripts: SkillsBench (Li et al.,
   output tokens on 11 of 12 pairs (38–80% on 9               2026) finds that focused multi-module skills out-
   of 12), while preserving or improving accuracy.            perform exhaustive manuals, whereas E VO S KILL
                                                              (Alzubi et al., 2026), GRASP (Moll et al., 2026),
2. E FFICIENT S KILL Acts as Regularization                   SkillOpt (Yang et al., 2026), and SkillLens (Huang
   (§5.2): Enforcing token efficiency trims bloated           et al., 2026) evolve skills from failures solely for ac-
   rules and ensures skills are generalized. On               curacy. SkillReducer (Gao et al., 2026) trims static
   S PREADSHEET B ENCH, it raises held-out accu-              instructions (−27% input tokens) without reduc-
   racy by +14.3 points on Gemini 3.8 Flash and               ing output (+1.7%). In contrast, E FFICIENT S KILL
   +17.5 points on Grok 4.1 Fast by curbing time-             jointly optimizes prompt instructions and zero-
   outs and early exits.                                      prompt-cost workspace utilities to cut multi-turn
3. Why the Starting Point Matters (§5.3): Prun-               output tokens and turns.
   ing directly from seed S0 stalls on unfamiliar
   tasks since it struggles to find the successful tra-       Prompt Optimization & Reasoning Efficiency.
   jectories required to learn the skills in the first        Prompt and trace optimizers such as DSPy (Khat-
   place.                                                     tab et al., 2024), MIPROv2 (Opsahl-Ong et al.,
                                                              2024), TextGrad (Yuksekgonul et al., 2025), Trace
4. Lower Serving Cost (§5.4): Shorter horizons
                                                              (Cheng et al., 2024), and GEPA (Agrawal et al.,
   and offloaded utilities cut billed input tokens
                                                              2026) refine instructions over multi-step programs
   by 8–66% and lower serving cost across all
                                                              and agent rollouts, yet accuracy-only search ac-
   12 pairs (25–67% uncached and 31–75% un-
                                                              cumulates long prompts without bounding gener-
   der full-prefix provider KV caching on 10 of
                                                              ation cost. Compile-time structural compression
   12).
                                                              (Schnabel and Neville, 2024) shrinks static prompts
2   Related Work                                              rather than multi-turn trajectories, whereas brevity
                                                              prompts (Nayab et al., 2026; Chen et al., 2025; Han
Agent Skills & Workspace Tool Libraries.                      et al., 2025; Xu et al., 2025) and single-stage cost-
Early agent memory and tool-learning systems ac-              regularized optimizers (Zhao et al., 2025; Shah
cumulate trajectories or reusable functions (Shinn            et al., 2026) penalize generation from the start of

                                                          2
Algorithm 1: E FFICIENT S KILL                                                      Sequential Optimization. Let A(S) and Eout (S)
Input: Agent M, seed S0 = (I0 , ∅), Dtrain , Dval , α, δ                            denote validation pass rate and mean episodic out-
Output: Token-efficient skill S ∗ = (I ∗ , T ∗ )                                    put tokens on Dval . After each training mini-batch,
Phase 1: Discover Anchor A∗                           // unconstrained              a reflective meta-optimizer proposes provisional
             ′            ∗
 1: Sacc , S ← S0 ; A ← A(S0 )
 2: for mini-batch B ⊂ Dtrain until patience do
                                                                                    edits S ′ = (I ′ , T ′ ), evaluated on Dval at periodic
        ′                    ′
 3: S ← R EPAIR (S , ROLLOUT (M, S , B))
                                             ′
                                                            // fix failures         checkpoints (4/epoch) and committed or reverted
                         ′     ∗              ∗         ′            ′
 4: at ckpt: if A(S ) > A then Sacc , A ← S , A(S )                                 to the incumbent (Appendix A.2). Because penaliz-
 5:            else S ′ ← Sacc
                                                                                    ing tokens directly from S0 = (I0 , ∅) suppresses
Phase 2: Learn Efficient S ∗                   // warm-start from Sacc
      ∗    ′
 6: S , S ← Sacc ; Ebest ← Eout (Sacc )
                                                                                    early task learning, E FFICIENT S KILL runs two se-
 7: for mini-batch B ⊂ Dtrain until patience do                                     quential phases (Figure 1, Algorithm 1):
        ′                  ′               ′
 8: S ← P RUNE (S , ROLLOUT (M, S , B)) // cut I ′ , add T ′
                         ′       ∗               ′                     †
                                                                                     1. Discover Optimized Skill A∗ (Uncon-
 9: at ckpt: if A(S ) ≥ αA and Eout (S ) ≤ (1−δ)Ebest
10:
                       ∗           ′       ′
               then S , Ebest ← S , Eout (S ) else S ← S  ′           ∗                 strained): Starting from S0 , Phase 1 (R EPAIR)
               ∗                                                                        fixes failed rollouts without token penalties,
11: return S
†
    Requires valid T ′ ; also commits Pareto/acc. gains ≤1.1Ebest (App. A.2).           committing improvements (A(S ′ ) > A∗ ) to
                                                                                        establish anchor skill Sacc with validation
                                                                                        accuracy A∗ .
search, suppressing task learning when initial accu-
racy is low. E FFICIENT S KILL avoids this cold-start                               2. Learn Efficient S ∗ :           Warm-starting
failure via unconstrained discovery followed by                                        (Abest , Ebest ) ← (A∗ , Eout (Sacc )) under
accuracy-guarded pruning.                                                              fixed discrete floor αA∗ (Appendix A.2),
                                                                                       Phase 2 (P RUNE) tightens prose, bounds turns,
Multi-Turn Reliability & Context Cost. Multi-                                          and offloads code into compilation-checked T ′ .
turn accuracy degrades over long horizons as early                                     Checkpoints commit S ′ under A(S ′ ) ≥ αA∗
mistakes and tracebacks accumulate in context                                          when Eout drops by ≥ δ or Pareto-improves
(Wang et al., 2024b; Yang et al., 2024; Cemri et al.,                                  (Abest , Ebest ).
2025; Laban et al., 2026; Khanal et al., 2026).
                                                                                    4   Experimental Setup
Stateless APIs also replay history at O(T 2 ) input
cost (Sayed Ali et al., 2026; Pan et al., 2026), while                              Benchmarks & Verifiers. We evaluate three in-
mid-episode context compression (Jiang et al.,                                      teractive benchmarks with deterministic binary ver-
2023; Pan et al., 2024) can drop critical state and                                 ifiers (R ∈ {0, 1}; Appendix A):
trigger recovery turns (Liu, 2026). Like codified                                    • MATH-500 (Hendrycks et al., 2021): Compe-
workflows (Yang et al., 2025), E FFICIENT S KILL                                        tition mathematics with optional Python execu-
improves both cost and reliability at the source via                                    tion, graded by symbolic equivalence.
concise instructions and workspace utilities.
                                                                                     • ALFW ORLD (Shridhar et al., 2021): Multi-
                                                                                       turn household navigation and object manipula-
3        E FFICIENT S KILL                                                             tion, graded by simulator goal predicates.
Skill Representation & Token Cost. An agent                                          • S PREADSHEET B ENCH (Ma et al., 2024): Real-
skill S = (I, T ) pairs prompt instructions I                                          world spreadsheet editing via Python scripts,
(natural-language guidance supplied in context)                                        graded by cell-level value matching against ref-
with workspace utilities T (reusable executable                                        erence workbooks.
functions placed in the agent’s working directory).
                                                                                    Models & Evaluation Protocol. All methods
Offloading function bodies into T eliminates their
                                                                                    run in a shared stateless execution environment
system-prompt token cost, leaving only compact
                                                                                    with isolated per-episode workspaces and exact per-
call signatures in I while any runtime output enters
                                                                                    turn token logging (Appendix A). Benchmarks use
observation history. Given a task, a frozen agent M
                                                                                    frozen 20%/10%/70% train/validation/test splits.
conditioned on S interacts over T turns to produce
                                                                                    Each selected skill is evaluated once on Dtest across
τ = (o1 , a1 , . . . , oT , aT ) with episodic output to-
                                                                                    four models: Claude Opus 5.5, Gemini 3.8 Flash,
kens Eout (τ ) across internal reasoning and visible
                                                                                    Grok 4.1 Fast, and open-weight Gemma 4 26B.
actions. Concise instructions I and offloaded util-
ities T curb both turn count T and output tokens                                    Optimization Schedule & Baseline. We instan-
Eout (τ ).                                                                          tiate S = (I, T ) with empty Markdown instruc-

                                                                                3
Table 1: Held-out test performance (Ntest = 280) comparing E VO S KILL against E FFICIENT S KILL in task pass rate
(%), mean turns (T̄ ), and mean output tokens per episode (Eout , including reasoning).

                                     Test Pass (%)                       Mean Turns (T̄ )                                        Output Tokens / Episode (Eout )
Model                          E VO S KILL            Ours            E VO S KILL                           Ours              E VO S KILL           Ours                    ∆out
MATH-500 (Competition Math with Optional Python)
Claude Opus 5.5               86.4           87.5                             1.00                              1.00                    426           102           −76.0%
Gemini 3.8 Flash              85.0           87.5                             1.76                              1.04                  1,734           543           −68.7%
Grok 4.1 Fast                 72.5           72.5                             1.01                              1.00                  1,937         1,665           −14.1%
Gemma 4 26B                   80.4           83.6                             1.70                              1.19                  1,349           806           −40.3%
ALFW ORLD (Embodied Household Navigation)
Claude Opus 5.5             88.9                       93.2                  10.21                              7.33                    933          376            −59.7%
Gemini 3.8 Flash            92.1                       93.6                   9.85                              7.16                  5,704        1,155            −79.7%
Grok 4.1 Fast               89.3                       88.2                   9.15                              8.71                 12,761       12,350             −3.2%
Gemma 4 26B                 81.4                       81.1                  10.74                              9.12                     95           99            +4.4%§
S PREADSHEET B ENCH (Multi-Turn Programmatic Workbook Editing)
 Claude Opus 5.5            88.6         88.6                  2.80                                             3.04                  1,466           761           −48.1%
 Gemini 3.8 Flash           58.2         72.5                10.44                                              8.56                 13,376         8,364           −37.5%
 Grok 4.1 Fast              57.5         75.0                  2.71                                             1.97                 10,056         4,271           −57.5%
 Gemma 4 26B                47.1         45.7                  5.41                                             3.39                  4,677         2,174           −53.5%
Notes: Bold marks strictly better values per pair (∆out from unrounded totals; 1 test task = 0.36 pts, binomial SE ≤ 3.0 pts; validation progression and serving
costs in Tables 2 and 6). Under a 5%-pt slack floor, Gemma reaches 47.9% on S PREADSHEET B ENCH (−57.9% OutTok). § On ALFW ORLD, Gemma emits 0
reasoning tokens (95.2 → 99.4 action tokens), while fewer turns cut billed input tokens by 36.9% and serving cost by 36.7% (Table 2).


tions (SKILL.md; Appendix D.1) and a Python                                                                             EvoSkill (Acc. Only)       EfficientSkill (Ours)
module (tools.py), using Claude Opus 5.5 as
                                                                                                          100




                                                                                     Test Pass Rate (%)
                                                                                                                                          87.9   89.0
meta-optimizer. Gemini Argon as meta-optimizer                                                                         81.1   82.8                                   +7.5
                                                                                                          75                                                         70.4
showed similar performance. Each phase runs                                                                                                                  62.9

mini-batches of B = 8 training tasks for up to                                                            50

10 epochs (4 validation checkpoints/epoch, pa-                                                            25
tience 6, α = 0.90, δ = 0.05; Appendix A.2).                                                               0
                                                                                                                   MATH-500              ALFWorld           Spreadsheet
E VO S KILL (Alzubi et al., 2026) runs unconstrained                                                                                                          Bench
accuracy-only search under Phase 1’s identical
schedule (Sacc ); Phase 2 adds warm-started prun-                                  Figure 2: Pruning Acts as Regularization. Mean held-
ing (extended-budget E VO S KILL control in Ap-                                    out pass rate across all four models improves on every
pendix B.2; marginal spend in Table 9).                                            benchmark under E FFICIENT S KILL, led by +7.5 points
                                                                                   on S PREADSHEET B ENCH (+7.6 unrounded).
5     Results
5.1     Output-Token Compression
Table 1 reports held-out test performance across all                                                  output is dominated by deliberation, distilling
12 model–benchmark pairs. Across all three bench-                                                     compact object-location priors cuts output to-
marks, E FFICIENT S KILL cuts output generation                                                       kens by 60% and 80% and lifts Opus accuracy
on 11 of 12 pairs while raising mean benchmark                                                        by +4.3 points (88.9% → 93.2%). On Gemma
accuracy:                                                                                             4 (0 reasoning tokens), finishing in fewer turns
 • MATH-500: E FFICIENT S KILL cuts output to-                                                        (10.74 → 9.12) still cuts billed input tokens and
   kens by 40–76% on Claude Opus 5.5, Gemini                                                          cost by 37% (Table 2).
   3.8 Flash, and Gemma 4 26B (14% on Grok
   4.1 Fast) while matching or slightly exceed-
   ing E VO S KILL accuracy. Learned skills re-                                       • S PREADSHEET B ENCH: E FFICIENT S KILL
   place multi-turn code retries with direct sym-                                       cuts output tokens by 38–58% across all four
   bolic derivation, cutting turns from 1.76 →                                          models (48% on Opus, 38% on Gemini, 58%
   1.04 on Gemini and 1.70 → 1.19 on Gemma                                              on Grok, and 54% on Gemma) by shortening
   (App. E.3).                                                                          multi-turn editing loops and moving recurring
 • ALFW ORLD: On Opus and Gemini, where                                                 code into workspace utilities.


                                                                               4
                             Prune S0     EvoSkill (A* )     Ours (from A* )        the 0.90 A∗ gate until patience reverts to S0 (3.6%
                                                                                    and 43.2% test pass, even at B = 24, vs. 72.5%
                     100




Test Pass Rate (%)
                                                                  81.4   81.1       and 81.1% warm-started).
                                          72.5
                     75
                                   58.2
                     50                                    43.2                     5.4    Input Tokens & Serving Cost
                     25                                                             Table 2 summarizes skill instruction compression,
                            3.6
                      0                                                             billed input-token reductions, and serving-cost sav-
                            SpreadsheetBench                 ALFWorld
                            (Gemini 3.8 Flash)             (Gemma 4 26B)            ings across all 12 pairs (Appendix B.4):
                                                                                     • Lower Input Tokens and Serving Cost:
Figure 3: Starting Point Matters. Pruning directly                                      Shorter skill instructions (20–59% fewer words
from seed S0 stalls and reverts (N = 280), whereas                                      in SKILL.md), offloaded tools.py helpers, and
warm-starting from A∗ (E FFICIENT S KILL) reaches                                       fewer turns per trajectory cut cumulative input
72.5% and 81.1%.
                                                                                        tokens by 8–66% and lower standard serving
                                                                                        cost across all 12 pairs (25–67% on 10 of 12).
5.2                    Pruning Acts as Regularization, Leading
                       to Better Performance                                         • Savings Hold Under Prefix Caching: Even
                                                                                       when discounting reused conversation prefixes
Across all three benchmarks, guarded pruning
                                                                                       at provider KV-cache rates (Appendix B.4, Ta-
raises four-model mean test accuracy (81.1% →
                                                                                       ble 8), serving cost still drops on all 12 pairs
82.8% on MATH-500, 87.9% → 89.0% on ALF-
                                                                                       (31–75% on 10 of 12) because pricier output
W ORLD, and 62.9% → 70.4% on S PREADSHEET-
                                                                                       tokens and newly appended turn observations
B ENCH; Figure 2). Gains are largest on S PREAD -
                                                                                       remain uncached (Phase 2 payback in Table 9).
SHEET B ENCH , where unconstrained E VO S KILL
expands prompts to 908–1,521 words with empty                                       6     Trajectory Analysis
tools.py modules (Appendix B.2):
 • Fewer Timeouts and Early Exits: E FFI -                                          Paired test traces clarify how guarded pruning re-
   CIENT S KILL lifts test accuracy by +14.3 points                                 shapes multi-turn behavior (Appendix E):
   on Gemini 3.8 Flash (58.2% → 72.5%)                                               • Stopping No-Code Loops (Gemini 3.8 Flash):
   and +17.5 points on Grok 4.1 Fast                                                   Under E VO S KILL (1,271-word prompt, empty
   (57.5% → 75.0%) while matching Opus                                                 tools.py), once Turn 1–2 inspection dumps
   (88.6%; −1.4 points on Gemma), cutting                                              cell layouts, reconciling long prose rules with-
   combined timeout and deliberation-drift failures                                    out callable utilities leaves 26.1% of turns
   on Gemini (35.7% → 19.6%; 20-turn timeouts                                          (763/2,923) without executable code. Unex-
   16.1% → 6.4%) and premature Turn-1 exits on                                         ecuted turns leave the file unchanged in context,
   Grok (18.2% → 3.2%).                                                                triggering self-reinforcing no-code loops (27%
                                                                                       follow another no-code turn) and compound-
 • Shorter Prompts and Reusable Helpers:
                                                                                       ing with inline scripting errors (5.8% → 10.4%
   Phase 2 acts jointly on both components, shrink-
                                                                                       next-turn error rate). E FFICIENT S KILL pairs
   ing prompt instructions by 23–59% (Table 2)
                                                                                       concise rules with working utilities, cutting total
   while populating 241–554 words of reusable
                                                                                       unexecuted turns to 14.1% (338/2,398, mostly
   inspection, parsing, and verification helpers in
                                                                                       code-free completion turns; non-empty prose
   tools.py (Table 5; Appendix D.2).
                                                                                       turns fall to 1.1%, 27/2,398) and 20-turn time-
                                                                                       outs by 60% (45 → 18).
5.3                    Why the Starting Point for Efficiency
                       Optimization Matters                                          • Preventing Unsaved Submissions (Grok 4.1
                                                                                       Fast): Under E VO S KILL, verbose Turn-1 plans
What if Phase 2’s pruning prompt and static
                                                                                       often emit the completion signal before saving
0.90 A∗ gate are applied directly from S0 with-
                                                                                       edits, ending 51/280 runs (18.2%, 0% pass)
out Phase 1 warm-starting? In Figure 3 (Ap-
                                                                                       on untouched files. E FFICIENT S KILL requires
pendix B.1), early length pressure suppresses ex-
                                                                                       verified edits first, cutting early exits to 9/280
ploratory task rules: even the best candidate pro-
                                                                                       (3.2%) and recovering 40 of those 51 tasks
posals prior to gate rejection stall at 20.0% on
                                                                                       (+49-task net gain).
S PREADSHEET B ENCH (vs. 50.0% unconstrained)
and 71.8% on ALFW ORLD (vs. 89.7%), failing                                          • Solving Tasks in Fewer Steps: Rather than

                                                                                5
Table 2: SKILL.md word counts (E VO S KILL → E FFICIENT S KILL), billed input-token change, and standard serving-
cost change across all 12 held-out test configurations (Ntest = 280).

Model                          SKILL.md Words (E VO S KILL → Ours)                       Input Tok. Change                Serving Cost Change
MATH-500 (Direct math derivation + fewer code retries)
Claude Opus 5.5                           1,157 → 649                                                  −36.1%                             −51.9%
Gemini 3.8 Flash                          1,073 → 863                                                  −56.2%                             −63.9%
Grok 4.1 Fast                             1,111 → 781                                                   −8.4%                             −12.1%
Gemma 4 26B                               1,134 → 757                                                  −58.2%                             −55.1%
ALFW ORLD (Compact search rules + fewer navigation steps)
Claude Opus 5.5                         1,175 → 500                                                    −65.3%                             −64.6%
Gemini 3.8 Flash                        1,135 → 656                                                    −54.6%                             −67.3%
Grok 4.1 Fast                           1,265 → 753                                                    −29.9%                             −15.2%
Gemma 4 26B                             1,341 → 880                                                    −36.9%                             −36.7%
S PREADSHEET B ENCH (Reusable helper functions + fewer editing turns)
 Claude Opus 5.5                       1,521 → 785                                                     −25.5%                             −32.8%
 Gemini 3.8 Flash                      1,271 → 521                                                     −17.0%                             −25.3%
 Grok 4.1 Fast                          908 → 703                                                      −45.6%                             −54.3%
 Gemma 4 26B                           1,198 → 698                                                     −65.6%                             −64.2%
Notes: Full-prefix provider KV-caching costs (31–75% savings on 10/12 pairs), tools.py word counts, and Phase 2 optimization payback appear in Appen-
dices B.2–B.4 (Tables 5, 8, and 9).


    piecemeal probing, E FFICIENT S KILL converges                           Yet penalizing token use too early backfires, be-
    on S PREADSHEET B ENCH to an inspect →                                   cause learning an unfamiliar task initially requires
    compute-and-verify → submit loop (93.2% of                               both success and failure trajectories to see what
    Opus runs finish in 3 turns) backed by veri-                             works well. E FFICIENT S KILL resolves this in two
    fication helpers. Across non-Opus S PREAD -                              phases: Phase 1 learns a working skill without to-
    SHEET B ENCH models, this cuts both turns (18–                           ken limits, and Phase 2 refines that skill and its
    37%) and tokens per turn (24–42%), while Opus                            helper tools to produce shorter, token-efficient tra-
    halves per-turn output (−52%; App. B.3).                                 jectories while keeping validation accuracy near its
                                                                             peak. Across four models and three benchmarks,
7    Practical Takeaways                                                     replacing brittle patches with compact skills and
1. Get the skill working before compressing:                                 reusable code helps agents generalize, raising mean
   First run unconstrained repair to reach valida-                           test accuracy on every benchmark. At the same
   tion accuracy A∗ , then prune under ≥ 0.90 A∗ .                           time, trajectories with fewer turns and less gener-
                                                                             ated output cut serving cost in every setting, even
2. Move repeated code into helper scripts: On                                under full-prefix caching, which discounts only re-
   programmatic tasks, moving deterministic in-                              read history. Optimizing skills for token-efficient
   spection, parsing, and verification code into                             execution improves reliability rather than trading it
   workspace modules avoids prompt-body bloat                                away, once optimization first learns how to solve a
   and curbs inline scripting errors.                                        task before learning how to solve it concisely.
3. Cap output tokens to curb multi-turn drift:
   Bounding episodic output enforces compact
   multi-turn workflows, curbing timeout spi-
   rals, uncached output generation, and residual
   cached-read history costs.
4. Re-optimize for each target model: Because
   learned skills adapt to each model’s verbosity
   and error profile at modest Phase 2 cost, re-run
   guarded pruning when switching models.

8    Conclusion
When skill optimizers chase accuracy alone, they
keep patching edge cases until over-fitted skills pull
agents into hesitant deliberation and costly retries.

                                                                         6
Limitations                                                    EvoSkill: Automated skill discovery for multi-agent
                                                               systems. In Proceedings of the Conference on Lan-
 • Optimizing Output Tokens Instead of Dol-                    guage Modeling (COLM).
   lar Cost: Guarded pruning gates candidate
                                                             Tianle Cai, Xuezhi Wang, Tengyu Ma, Xinyun Chen,
   acceptance on episodic output tokens Eout                   and Denny Zhou. 2024. Large language models as
   so learned packages remain pricing-agnostic                 tool makers. In International Conference on Learn-
   across providers, rather than optimizing a                  ing Representations (ICLR).
   provider-specific dollar-cost objective. Al-              Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A.
   though output compression and turn reduction               Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt
   lowered both uncached and full-prefix cached               Keutzer, Aditya Parameswaran, Dan Klein, Kannan
   serving costs across all 12 evaluated pairs, fixed-        Ramchandran, Matei Zaharia, Joseph E. Gonzalez,
                                                              and Ion Stoica. 2025. Why do multi-agent LLM
   horizon workflows where a candidate substan-               systems fail? In Advances in Neural Information
   tially expands prompt instructions |I| could in            Processing Systems (NeurIPS), Datasets and Bench-
   principle raise uncached input replay cost; gat-           marks Track, volume 38.
   ing directly on weighted API spend is a straight-         Xingyu Chen, Jiahao Xu, Tian Liang, Zhiwei He,
   forward extension.                                          Jianhui Pang, Dian Yu, Linfeng Song, Qiuzhi
                                                               Liu, Mengfei Zhou, Zhuosheng Zhang, Rui Wang,
 • Meta-Optimizer Cost, Output Cap, and Base-                  Zhaopeng Tu, Haitao Mi, and Dong Yu. 2025. Do
   line Scope: Both phases query Claude Opus                   NOT think that much for 2+3=? On the overthink-
   5.5 as the reflective meta-optimizer under a                ing of long reasoning models. In Proceedings of the
                                                               42nd International Conference on Machine Learning
   shared 5,000-token output cap. While target-                (ICML), pages 9487–9499.
   model rollout spend (Cprune ) is under $3.60 on
   8 of 9 non-Opus runs, Opus meta-optimizer                 Ching-An Cheng, Allen Nie, and Adith Swaminathan.
                                                               2024. Trace is the next AutoDiff: Generative opti-
   calls add ≈ $1.80–$9.36 per run, dominat-                   mization with rich feedback, execution traces, and
   ing offline dollar cost on inexpensive single-              LLMs. In Advances in Neural Information Process-
   turn runs (Table 9); moreover, when uncon-                  ing Systems (NeurIPS), volume 37, pages 71596–
   strained E VO S KILL expands SKILL.md past 900              71642.
   words on S PREADSHEET B ENCH, the 5,000-                  Yudong Gao, Zongjie Li, Yuanyuan Yuan, Zimo Ji,
   token cap truncates trailing tools_py drafts                Pingchuan Ma, and Shuai Wang. 2026. SkillReducer:
   (though trace audits in Appendix D.2 show                   Optimizing LLM agent skills for token efficiency.
                                                               arXiv preprint arXiv:2603.29919.
   missing-tools errors affect ≤ 1.1 accuracy
   points). Finally, Phase 2 jointly compresses              Tingxu Han, Zhenting Wang, Chunrong Fang, Shiyu
   SKILL.md and populates tools.py; evaluating                 Zhao, Shiqing Ma, and Zhenyu Chen. 2025. Token-
                                                               budget-aware LLM reasoning. In Findings of the As-
   larger reflection token budgets, isolated prompt-           sociation for Computational Linguistics: ACL 2025,
   only pruning (tools.py disabled), post-hoc                  pages 24842–24855.
   static compressors (Gao et al., 2026), and soft
                                                             Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul
   running-incumbent regularizers (Zhao et al.,                Arora, Steven Basart, Eric Tang, Dawn Song, and
   2025; Shah et al., 2026), as well as open-ended             Jacob Steinhardt. 2021. Measuring mathematical
   tasks graded by noisy model judges, remains                 problem solving with the MATH dataset. In Proceed-
   future work.                                                ings of the Neural Information Processing Systems
                                                               Track on Datasets and Benchmarks (NeurIPS).
                                                             Zisu Huang, Jingwen Xu, Yifan Yang, Ziyang Gong,
References                                                     Qihao Yang, Muzhao Tian, Xiaohua Wang, Changze
                                                               Lv, Xuemei Gao, Qi Dai, Bei Liu, Kai Qiu, Xue Yang,
Lakshya A. Agrawal, Shangyin Tan, Dilara Soylu,                Dongdong Chen, Xiaoqing Zheng, and Chong Luo.
  Noah Ziems, Rishi Khare, Krista Opsahl-Ong, Arnav            2026. From raw experience to skill consumption: A
  Singhvi, Herumb Shandilya, Michael J. Ryan, Meng             systematic study of model-generated agent skills. In
  Jiang, Christopher Potts, Koushik Sen, Alexandros G.         Advances in Neural Information Processing Systems
  Dimakis, Ion Stoica, Dan Klein, Matei Zaharia, and           (NeurIPS).
  Omar Khattab. 2026. GEPA: Reflective prompt evo-
  lution can outperform reinforcement learning. In           Huiqiang Jiang, Qianhui Wu, Chin-Yew Lin, Yuqing
  International Conference on Learning Representa-             Yang, and Lili Qiu. 2023. LLMLingua: Compressing
  tions (ICLR), pages 8479–8565.                               prompts for accelerated inference of large language
                                                               models. In Proceedings of the 2023 Conference on
Salaheddin Alzubi, Noah Provenzano, Jaydon Bingham,            Empirical Methods in Natural Language Processing
  Christian A. Calvo, Weiyuan Chen, and Tu Vu. 2026.           (EMNLP), pages 13358–13376.


                                                         7
Aaditya Khanal, Yangyang Tao, and Junxiu Zhou.                Zhuoshi Pan, Qianhui Wu, Huiqiang Jiang, Menglin Xia,
  2026. Beyond pass@1: A reliability science frame-             Xufang Luo, Jue Zhang, Qingwei Lin, Victor Rühle,
  work for long-horizon LLM agents. arXiv preprint              Yuqing Yang, Chin-Yew Lin, H. Vicky Zhao, Lili Qiu,
  arXiv:2603.29231.                                             and Dongmei Zhang. 2024. LLMLingua-2: Data dis-
                                                                tillation for efficient and faithful task-agnostic prompt
Omar Khattab, Arnav Singhvi, Paridhi Maheshwari,                compression. In Findings of the Association for Com-
 Zhiyuan Zhang, Keshav Santhanam, Sri Vard-                     putational Linguistics: ACL 2024, pages 963–981.
 hamanan, Saiful Haq, Ashutosh Sharma, Thomas T.
 Joshi, Hanna Moazam, Heather Miller, Matei Za-               Cheng Qian, Chi Han, Yi R. Fung, Yujia Qin, Zhiyuan
 haria, and Christopher Potts. 2024. DSPy: Compil-              Liu, and Heng Ji. 2023. CREATOR: Tool creation for
 ing declarative language model calls into state-of-            disentangling abstract and concrete reasoning of large
 the-art pipelines. In International Conference on              language models. In Findings of the Association
 Learning Representations (ICLR).                               for Computational Linguistics: EMNLP 2023, pages
                                                                6922–6939.
Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, and
  Jennifer Neville. 2026. LLMs get lost in multi-turn         Muayad Sayed Ali, Aliaksandra Novik, Anji Boddu-
  conversation. In International Conference on Learn-          pally, Artem Yavorskyi, Chris Nickerson, Daniel
  ing Representations (ICLR), pages 54738–54778.               Rica, Emily DuGranrut, Felix Leung, Garrett Prince,
                                                               Grace Barnett, Heath Robinson, Hosain Al Ah-
Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You,                mad, Jesse Resnick, Jyothi Swaroop Meruga, Leonid
  Zonglin Di, Yifeng He, Shenghan Zheng, Ky-                   Kuznetsov, Brock Perry, Luke Gorham, Marie
  oung Whan Choe, Jiankai Sun, Shuyi Wang, Chujun              Schmoll, Michael Paciullo, and 13 others. 2026. The
  Tao, Binxu Li, Xuandong Zhao, Hejia Geng, Xiao-              harness effect: How orchestration design sets the
  jun Wu, Junwei Zhou, Xiaokun Chen, Hanwen Xing,              token economics of enterprise agentic AI. arXiv
  Yubo Li, and 59 others. 2026. SkillsBench: Bench-            preprint arXiv:2607.06906.
  marking how well agent skills work across diverse
  tasks. arXiv preprint arXiv:2602.12670.                     Tobias Schnabel and Jennifer Neville. 2024. Symbolic
                                                                prompt program search: A structure-aware approach
Shuyu Liu. 2026.     What does context compres-
                                                                to efficient compile-time prompt optimization. In
  sion cost an agent?      Interaction costs unre-
                                                                Findings of the Association for Computational Lin-
  vealed by task-completion metrics. arXiv preprint
                                                                guistics: EMNLP 2024, pages 670–686.
  arXiv:2608.16370.
Zeyao Ma, Bohan Zhang, Jing Zhang, Jifan Yu, Xi-              Deep Shah, Sanket Badhe, Nehal Kathrotia, and
  aokang Zhang, Xiaohan Zhang, Sijia Luo, Xi Wang,              Priyanka Tiwari. 2026. CROP: Token-efficient rea-
  and Jie Tang. 2024. SpreadsheetBench: Towards                 soning in large language models via regularized
  challenging real world spreadsheet manipulation. In           prompt optimization. In Proceedings of the 15th
  Advances in Neural Information Processing Systems             International Joint Conference on Natural Language
  (NeurIPS), Datasets and Benchmarks Track, pages               Processing and the 5th Conference of the Asia-Pacific
  94871–94908.                                                  Chapter of the Association for Computational Lin-
                                                                guistics (Volume 1: Long Papers), pages 934–951.
Johannes Moll, Jean-Philippe Corbeil, Jiazhen Pan, Mar-
  tin Hadamitzky, Daniel Rueckert, Lisa C. Adams,             Noah Shinn, Federico Cassano, Ashwin Gopinath,
  and Keno Bressem. 2026. GRASP: Gated regression-              Karthik Narasimhan, and Shunyu Yao. 2023. Re-
  aware skill proposer for self-improving LLM agents.           flexion: Language agents with verbal reinforcement
  In Proceedings of the 2026 Conference on Empirical            learning. In Advances in Neural Information Process-
  Methods in Natural Language Processing (EMNLP),               ing Systems (NeurIPS), volume 36, pages 8634–8652.
  pages 10390–10415.
                                                              Mohit Shridhar, Xingdi Yuan, Marc-Alexandre Côté,
Sania Nayab, Giulio Rossolini, Marco Simoni, Andrea            Yonatan Bisk, Adam Trischler, and Matthew
  Saracino, Giorgio Buttazzo, Nicolamaria Manes, and           Hausknecht. 2021. ALFWorld: Aligning text and
  Fabrizio Giacomelli. 2026. Concise thoughts: Im-             embodied environments for interactive learning. In
  pact of output length on LLM reasoning and cost.             International Conference on Learning Representa-
  Information Sciences, 757:123939.                            tions (ICLR).

Krista Opsahl-Ong, Michael J. Ryan, Josh Purtell,             Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Man-
  David Broman, Christopher Potts, Matei Zaharia,               dlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and An-
  and Omar Khattab. 2024. Optimizing instructions               ima Anandkumar. 2024a. Voyager: An open-ended
  and demonstrations for multi-stage language model             embodied agent with large language models. Trans-
  programs. In Proceedings of the 2024 Conference on            actions on Machine Learning Research (TMLR).
  Empirical Methods in Natural Language Processing
  (EMNLP), pages 9340–9366.                                   Xingyao Wang, Zihan Wang, Jiateng Liu, Yangyi Chen,
                                                                Lifan Yuan, Hao Peng, and Heng Ji. 2024b. MINT:
Linyue Pan, Lexiao Zou, Shuo Guo, Jingchen Ni, and              Evaluating LLMs in multi-turn interaction with tools
  Hai-Tao Zheng. 2026. Natural-language agent har-              and language feedback. In International Conference
  nesses. arXiv preprint arXiv:2603.25723.                      on Learning Representations (ICLR).


                                                          8
Zhiruo Wang, Graham Neubig, and Daniel Fried. 2024c.
  TroVE: Inducing verifiable and efficient toolboxes for
  solving programmatic tasks. In Proceedings of the
  41st International Conference on Machine Learning
  (ICML), pages 51177–51191.
Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and
  Graham Neubig. 2025. Agent workflow memory. In
  Proceedings of the 42nd International Conference on
  Machine Learning (ICML), pages 63897–63911.
Silei Xu, Wenhao Xie, Lingxiao Zhao, and Pengcheng
   He. 2025. Chain of draft: Thinking faster by writing
   less. arXiv preprint arXiv:2502.18600.
Bruce Yang, Xinfeng He, Huan Gao, Yifan Cao, Xiao-
  fan Li, and David Hsu. 2025. CodeAgents: A token-
  efficient framework for codified multi-agent reason-
  ing in LLMs. arXiv preprint arXiv:2507.03254.
John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian
  Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir
  Press. 2024. SWE-agent: Agent-computer interfaces
  enable automated software engineering. In Advances
  in Neural Information Processing Systems (NeurIPS),
  volume 37, pages 50528–50652.
Yifan Yang, Ziyang Gong, Weiquan Huang, Qihao
  Yang, Ziwei Zhou, Zisu Huang, Yan Li, Xuemei Gao,
  Qi Dai, Bei Liu, Kai Qiu, Yuqing Yang, Dongdong
  Chen, Xue Yang, and Chong Luo. 2026. SkillOpt:
  Executive strategy for self-evolving agent skills. In
  Advances in Neural Information Processing Systems
  (NeurIPS).

Mert Yuksekgonul, Federico Bianchi, Joseph Boen,
 Sheng Liu, Pan Lu, Zhi Huang, Carlos Guestrin,
 and James Zou. 2025. Optimizing generative AI by
 backpropagating language model feedback. Nature,
 639(8055):609–616.

Guang Zhao, Byung-Jun Yoon, Gilchan Park, Shantenu
  Jha, Shinjae Yoo, and Xiaoning Qian. 2025. Pareto
  prompt optimization. In International Conference on
  Learning Representations (ICLR), pages 6770–6785.




                                                           9
A     Evaluation Environments, Verifiers & Hyperparameters
A.1    Benchmarks, Execution Environment & Grading

Table 3: Benchmark specifications, frozen 20%/10%/70% dataset splits (seed 42; 1,198 unique tasks: 400-task
S PREADSHEET B ENCH-Verified, first 80/40/280 of shuffled MATH-500 for matched Ntest = 280, and 398
ALFW ORLD games balanced across all 6 task types), action spaces with per-episode turn caps, and deterministic
binary verifiers.

Benchmark               Train / Val / Test   Action Space & Turn Cap               Deterministic Verifier (R ∈ {0, 1})
MATH-500                  80 / 40 / 280      Optional Python code block or final   Exact string match or symbolic
                                             \boxed{. . . } (up to 10 turns)       equivalence via SymPy (3 s timeout).
ALFW ORLD                 79 / 39 / 280      One TextWorld command per turn        Simulator goal check run after every
                                             (up to 25 turns)                      step.
S PREADSHEET B ENCH       80 / 40 / 280      Python script (openpyxl) editing      Cell-by-cell cached-value match
                                             target workbook, or completion        against reference workbook
                                             signal (up to 20 turns)               (|va − vg | < 10−4 for floats;
                                                                                   case-insensitive trimmed match for
                                                                                   strings).


 • Stateless Evaluation Environment: Table 3 summarizes all three benchmarks (10, 25, and 20
   maximum turns per episode on MATH-500, ALFW ORLD, and S PREADSHEET B ENCH). Rather than
   wrapping vendor-specific CLI agents (such as Claude Code or Codex), we run all four models in the
   same stateless multi-turn loop. Skill instructions (SKILL.md) pass as the system prompt, while helper
   scripts (tools.py) sit on disk in the episode workspace; full function bodies never enter the system
   prompt, whereas short call signatures in SKILL.md and printed runtime output count toward Turn-1
   and cumulative input tokens (I1 and Ein ; API and cache pricing in Table 8). Each turn resends the
   prior action and observation history (without past internal reasoning tokens, which providers strip
   automatically) and logs exact input, reasoning, and completion tokens. Code benchmarks extract
   fenced Python blocks from model replies, while ALFW ORLD extracts a single TextWorld command.
 • Isolated Code Sandboxes: Each MATH-500 and S PREADSHEET B ENCH episode runs in a fresh
   temporary working directory with standard input disabled. Subprocesses exceeding the per-turn
   timeout (10 s on MATH-500; 15 s on S PREADSHEET B ENCH) are killed, and standard output and
   error streams are each capped at 4,000 and 8,000 characters, respectively.
 • S PREADSHEET B ENCH Grading: Each episode places the initial workbook at input.xlsx and
   instructs the agent to edit and save input.xlsx in place before outputting SUBMIT: DONE. At sub-
   mission, the grader opens input.xlsx via openpyxl (data_only=True) without running Excel or
   LibreOffice. Newly written formula strings carry no cached value and read back as None, and edits
   saved only under another filename (such as output.xlsx) leave input.xlsx unchanged.
A.2    Optimization Schedule & State Updates
 • Mini-Batch Schedule & Validation Checkpoints: Both phases (Algorithm 1, §3) train on mini-
   batches of B = 8 tasks for up to E = 10 epochs (10 batches per 80-task epoch; on ALFW ORLD,
   batch 10 has 7 tasks). Four validation checkpoints run per epoch after batch indices b ∈ {3, 5, 8, 10}
   (⌈10k/4⌉ for k = 1, . . . , 4, spaced every 3, 2, 3, 2 batches), with early-stopping patience P = 6
   checkpoints (15 training batches). After every batch, the Claude Opus 5.5 meta-optimizer (5,000
   max output tokens; Appendix C) proposes a JSON edit to the working skill S ′ without receiving
   prior rejection history; episodes with transient API or network errors are dropped before reflection.
   Between checkpoints (b ∈   / {3, 5, 8, 10}), S ′ carries forward directly to the next training batch. At
   checkpoints, accepted candidates update the incumbent (Sacc or S ∗ ) and reset patience to 0, whereas
   rejected candidates roll S ′ back to the incumbent and add 1 to the patience counter.
 • Code Compilation Check & Checkpoint Acceptance Rules: Whenever a proposed edit includes
   non-empty tools.py code, syntax and bytecode compilation are checked in an isolated subprocess

                                                         10
       (5 s timeout), and invalid tools.py drafts are discarded before evaluation. Phase 1 (and uncon-
       strained E VO S KILL) commits S ′ at a checkpoint when A(S ′ ) > A∗ (or ≥ A(S0 ) while still at
       the initial seed S0 ), updating (Sacc , A∗ ) ← (S ′ , A(S ′ )). Phase 2 warm-starts (S ∗ , Abest , Ebest ) ←
       (Sacc , A∗ , Eout (Sacc )) and sets a fixed discrete accuracy floor Afloor = A∗ − max(1, round((1 −
       α)A∗ Nval ))/Nval with α = 0.90. For example, on Gemma 4 26B S PREADSHEET B ENCH (Nval = 40,
       A∗ = 17/40 = 42.5%), round(0.10 × 17) = 2 tasks, giving Afloor = 15/40 = 37.5%. At
       each Phase 2 checkpoint, a candidate with valid tools.py and A(S ′ ) ≥ Afloor is committed if
       and only if (i) Eout (S ′ ) ≤ (1 − δ)Ebest (δ = 0.05), (ii) A(S ′ ) ≥ Abest and Eout (S ′ ) < Ebest , or
       (iii) A(S ′ ) > Abest and Eout (S ′ ) ≤ 1.10 Ebest . Accepted candidates update the running incumbent
       (S ∗ , Abest , Ebest ) ← (S ′ , A(S ′ ), Eout (S ′ )), while Afloor stays fixed to Phase 1’s A∗ .

B        Ablations, Turn-vs.-Token Breakdown & Serving Cost
B.1        Pruning Directly from the Seed vs. Starting from a Learned Skill
    • Setup and Why Pruning from the Seed Stalls: This ablation applies Phase 2’s pruning meta-prompt
      and fixed 0.90 A∗ validation gate directly to the minimal seed skill S0 with Ebest = Eout (S0 ), skipping
      Phase 1 discovery. Note that this isolates the effect of warm-starting under our fixed-gate protocol
      rather than benchmarking soft running-incumbent penalties (Zhao et al., 2025; Shah et al., 2026). Two
      failure modes compound when starting accuracy is low. First, penalizing output length from the start
      discourages the exploratory rules needed to learn environment conventions, so even the best candidate
      skills evaluated prior to gate rejection stall well below unconstrained Phase 1 discovery (20.0% vs.
      50.0% on S PREADSHEET B ENCH; 71.8% vs. 89.7% on ALFW ORLD). Second, because updates from
      S0 cannot clear the 0.90 A∗ gate within 2–3 provisional batches, every checkpoint rejects the candidate
      and rolls back to S0 until patience (P = 6) runs out.
    • Starting from A∗ vs. Starting from S0 (Table 4): On ALFW ORLD with Gemma 4 26B, pruning
      directly from S0 peaks at 71.8% (B = 8) and 64.1% (B = 24) among candidate proposals before
      reverting to S0 (43.2% test accuracy), versus 81.1% when warm-started from A∗ . On S PREADSHEET-
      B ENCH with Gemini 3.8 Flash, candidate proposals from S0 peak at 20.0% on validation before
      reverting to S0 (3.6% test accuracy), whereas warm-starting from A∗ reaches 72.5%.

Table 4: Pruning directly from the minimal seed skill (S0 ) vs. warm-starting from A∗ (E FFICIENT S KILL). “Val
Pass” shows the selected skill’s validation accuracy; for seed-pruning runs that roll back to S0 , ∗ marks the highest
validation accuracy reached by any rejected checkpoint candidate. “Test OutTok” reports cumulative output tokens
across Ntest = 280 tasks, with the per-episode mean in parentheses.

                   Benchmark / Model         Optimization Method                    Batch B     Val Pass    Test Pass    Test OutTok (Per-Ep)
                   ALFW ORLD                 E VO S KILL (Accuracy Only, A∗ )          8          89.7%        81.4%                26.7k (95.2)
                   (Gemma 4 26B,             Prune Directly from Seed (S0 )             8        71.8%∗        43.2%           – (reverts to S0 )
                   0.9 A∗ = 80.8%)           Prune Directly from Seed (S0 )            24        64.1%∗        43.2%           – (reverts to S0 )
                                             E FFICIENT S KILL (Start from A∗ )        8          84.6%        81.1%                27.8k (99.4)
                   S PREADSHEET B ENCH       E VO S KILL (Accuracy Only, A∗ )           8         50.0%        58.2%         3,745.1k (13,376)
                   (Gemini 3.8 Flash,        Prune Directly from Seed (S0 )             8        20.0%∗         3.6%          – (reverts to S0 )
                   0.9 A∗ = 45.0%)           E FFICIENT S KILL (Start from A∗ )         8         50.0%        72.5%          2,342.0k (8,364)
∗
    Highest validation pass rate across rejected checkpoint candidates before early-stopping rollback to S0 . Seed skill S0 scores 43.6% on ALFW ORLD validation
                                 (84.0k test OutTok, or 300.0 tok/ep at T̄ = 18.83) and 2.5% on S PREADSHEET B ENCH validation.



B.2        Search Progression, Helper Functions & Accuracy-Floor Sensitivity
    • Running E VO S KILL Longer Does Not Help (Table 5): On S PREADSHEET B ENCH, running uncon-
      strained E VO S KILL for 6 extra validation checkpoints past A∗ (15 training batches, one full patience
      window P = 6) fails to improve validation accuracy on any model while SKILL.md remains bloated
      at 908–1,521 words with an empty tools.py. Under the shared 5,000-token reflection cap, long
      SKILL.md drafts crowd out the trailing tools_py JSON field, whereas trimming SKILL.md in Phase 2
      frees budget to populate tools.py. Held-out trace audits confirm that uncaught tools import errors
      occur on only 0–6.1% of E VO S KILL test tasks, with negligible accuracy impact (Appendix D.2).

                                                                               11
 • Compressing SKILL.md and Populating tools.py: On S PREADSHEET B ENCH, guarded pruning
   trims SKILL.md to 521–785 words and populates 241–554 words of reusable helpers in tools.py
   (Table 5). During Claude Opus 5.5 Phase 2 search on S PREADSHEET B ENCH, adding a 305-word
   tools.py module between consecutive Epoch 1 checkpoints lifted validation accuracy from 62.5%
   to 77.5% while cutting validation output tokens by 44.8% (78.7k → 43.5k). On MATH-500, where
   Python is optional, tools.py moves from 197–403 to 352–502 words on Gemini, Grok, and Gemma,
   and drops from 252 to 0 words on Opus as its skill shifts to direct symbolic derivation (ALFW ORLD
   executes text commands rather than Python; Appendix D.4).

 • Accuracy-Floor Sensitivity (Table 6): Across all 12 model–benchmark pairs, the default 10% relative
   retention floor (≥ 0.90 A∗ ) and a 5-point absolute slack floor (≥ A∗ − 5%) select identical or adjacent
   checkpoints within ±3.2 test accuracy points and 0–5.3 percentage points of output-token savings.

Table 5: Skill-package word counts and validation/test progression on S PREADSHEET B ENCH (Nval = 40, Ntest =
280). “Next 6 Checkpoints” shows the validation pass rate and output-token range across candidate skills evaluated
after A∗ ; none beat A∗ , so E VO S KILL retains its A∗ skill. On Gemma 4 26B, A∗ = 17/40 (42.5%), and rounding
the 10% allowance (round(0.10 × 17) = 2 tasks) sets the discrete validation floor to 15/40 (37.5%).

                                               Package Words         Validation (N = 40)    Post-Peak E VO S KILL   Held-Out Test (N = 280)
      Model              Method              SKILL.md    tools.py     Pass        OutTok     Next 6 Checkpoints        Pass           OutTok
      Claude Opus 5.5    Seed (S0 )                20           0    17.5%         72.1k             –                   –                  –
                         E VO S KILL (A∗ )      1,521           0    82.5%         71.7k    72.5–80.0% (66k–85k)    88.57%             410.4k
                         E FFICIENT S KILL        785         554    75.0%         35.7k             –              88.57%             212.9k
      Gemini 3.8 Flash   Seed (S0 )                20           0     2.5%        496.5k             –                    –                  –
                         E VO S KILL (A∗ )      1,271           0    50.0%        599.4k   2.5–45.0% (568k–700k)    58.21%            3,745.1k
                         E FFICIENT S KILL        521         241    50.0%        540.5k             –              72.50%            2,342.0k
      Grok 4.1 Fast      Seed (S0 )                20           0    15.0%        201.3k             –                    –                  –
                         E VO S KILL (A∗ )        908           0    67.5%        445.3k   10.0–57.5% (238k–527k)   57.50%            2,815.8k
                         E FFICIENT S KILL        703         520    67.5%        197.8k             –              75.00%            1,195.8k
      Gemma 4 26B        Seed (S0 )                20           0    17.5%        108.2k             –                   –                   –
                         E VO S KILL (A∗ )      1,198           0    42.5%        156.4k   32.5–40.0% (144k–204k)   47.14%            1,309.5k
                         E FFICIENT S KILL        698         407    37.5%         92.6k             –              45.71%              608.6k




Table 6: Validation progression (S0 → A∗ ) and held-out test accuracy and cumulative output tokens (Ntest = 280)
under unconstrained E VO S KILL (A∗ ), the default 10% relative floor (≥ 0.90 A∗ ), and the 5%-point absolute slack
floor (≥ A∗ − 5%).

                                                        Val (%)        E VO S KILL (A∗ )      10% Relative Floor 5%-Point Slack Floor
                                                                 ∗
Benchmark                     Model                     S0 → A        Test (%) OutTok Test (%)               OutTok Test (%)              OutTok
MATH-500                      Claude Opus 5.5 67.5 → 75.0                 86.43     119.2k        87.50        28.6k          87.86         32.4k
                              Gemini 3.8 Flash 75.0 → 77.5                85.00     485.5k        87.50       152.1k          86.79        149.7k
                              Grok 4.1 Fast    57.5 → 60.0                72.50     542.3k        72.50       466.1k          73.57        471.4k
                              Gemma 4 26B      72.5 → 72.5                80.36     377.8k        83.57       225.6k          83.57        205.5k
ALFW ORLD                     Claude Opus 5.5 84.6 → 92.3                 88.93 261.3k            93.21       105.2k          92.86         97.9k
                              Gemini 3.8 Flash 89.7 → 92.3                92.14 1,597.1k          93.57       323.5k          93.21        272.6k
                              Grok 4.1 Fast    61.5 → 89.7                89.29 3,573.0k          88.21     3,458.1k          88.21      3,359.4k
                              Gemma 4 26B      43.6 → 89.7                81.43    26.7k          81.07        27.8k          81.07         27.8k
S PREADSHEET B ENCH Claude Opus 5.5 17.5 → 82.5                           88.57 410.4k            88.57       212.9k          88.57        212.9k
                    Gemini 3.8 Flash 2.5 → 50.0                           58.21 3,745.1k          72.50     2,342.0k          69.29      2,285.8k
                    Grok 4.1 Fast    15.0 → 67.5                          57.50 2,815.8k          75.00     1,195.8k          74.64      1,239.6k
                    Gemma 4 26B      17.5 → 42.5                          47.14 1,309.5k          45.71       608.6k          47.86        551.0k



B.3      Turn Reduction vs. Per-Turn Output Compression
Define mean output tokens per turn as n = Eout /T̄ , so mean output tokens per episode factor as
Eout = T̄ · n. Table 7 breaks each per-episode output reduction (∆Eout ) into fewer turns per trajectory (∆
Turns) and shorter responses per turn (∆ Tok/T).

                                                                         12
Table 7: Breakdown of per-episode output-token changes (∆Eout ) from unconstrained E VO S KILL to E FFI -
CIENT S KILL into mean turns (T̄ ) and mean output tokens per turn (n = Eout /T̄ ). Relative changes are computed
from exact unrounded trajectory averages prior to display rounding.

                Benchmark                Model                 T̄evo → T̄eff        nevo → neff (Tok/T)   ∆ Turns   ∆ Tok/T       ∆Eout
                MATH-500                 Claude Opus 5.5      1.00 → 1.00              426 → 102            0.0%    −76.0%      −76.0%
                                         Gemini 3.8 Flash     1.76 → 1.04              985 → 522          −40.9%    −47.0%      −68.7%
                                         Grok 4.1 Fast        1.01 → 1.00            1,918 → 1,665         −0.4%    −13.8%      −14.1%
                                         Gemma 4 26B          1.70 → 1.19              794 → 677          −30.2%    −14.5%      −40.3%
                ALFW ORLD                Claude Opus 5.5     10.21 → 7.33               91 → 51           −28.2%    −43.9%      −59.7%
                                         Gemini 3.8 Flash     9.85 → 7.16              579 → 161          −27.2%    −72.2%      −79.7%
                                         Grok 4.1 Fast        9.15 → 8.71            1,395 → 1,418         −4.8%     +1.6%       −3.2%
                                         Gemma 4 26B         10.74 → 9.12              8.9 → 10.9         −15.1%    +22.9%      +4.4%§
                S PREADSHEET B ENCH      Claude Opus 5.5      2.80 → 3.04              524 → 250           +8.7%    −52.3%      −48.1%
                                         Gemini 3.8 Flash    10.44 → 8.56             1,281 → 977         −18.0%    −23.8%      −37.5%
                                         Grok 4.1 Fast        2.71 → 1.97            3,711 → 2,168        −27.3%    −41.6%      −57.5%
                                         Gemma 4 26B          5.41 → 3.39              865 → 641          −37.3%    −25.8%      −53.5%
§
    On ALFW ORLD, Gemma emits 0 reasoning tokens (95.2 → 99.4 action tok/ep), while 15.1% fewer turns and a shorter SKILL.md cut billed input tokens by
                                                 36.9% and serving cost by 36.7% (Tables 2 and 8).



B.4       Multi-Turn Input Billing, Prefix Caching & Optimization Payback
    • Input-Token Billing With and Without Prefix Caching (Table 8): Table 8 provides the per-episode
      token totals and dollar costs behind Table 2 (§5.4). Over an episode of T turns, let It denote the
      input tokens sent at turn t ∈ {1, . . . , T }. Turn 1 sends I1 tokens (skill instructions I plus the task
      description), and each turn t ≥ 2 appends new action–observation tokens (≈ 30–46          P per turn on
      ALFW ORLD vs. ≈ 700–1,400 on S PREADSHEET B ENCH), so cumulative input Ein = Tt=1 It grows
      linearly with T I1 and quadratically with T . Given per-token rates (pin , pout ), we compare two serving
      regimes across Ntest = 280 tasks:
       1. Standard Uncached Billing: Coststd = Ein pin + Eout pout .
       2. Provider Prefix KV Caching (KV-Prov): Because   Pour  loop is append-only, the entire prior prefix
                                                            T
          It−1 hits the KV cache on turns t ≥ 2, totaling t=2 It−1 = Ein − IT cached-read tokens and
          leaving IT tokens (Turn 1 plus new turn observations) billed at the full input rate. Applying
          each provider’s published cache discount dm ∈ {90%, 75%, 50%} gives CostKV-prov = Ein −
          dm (Ein − IT ) pin + Eout pout . Because generated output (1×–5× pricier than uncached input)
          and newly appended observations are never cached, token-efficient trajectories cut CostKV-prov on
          all 12 pairs, and by 31.0–74.5% on 10 of 12 (matching the 31.0–74.5% range under a uniform
          90% discount in Table 8’s note).
    • Phase 2 Optimization Cost and Payback (Table 9): Because Phase 1 discovery is shared with
      E VO S KILL, Cprune measures the extra Phase 2 target-model spend across training mini-batches and
      validation checkpoints. Dividing by per-episode serving savings ∆Cost yields break-even volume
      NBE = ⌈Cprune /∆Cost⌉, which is 257–2,063 standard episodes (734–2,860 under KV-Prov) on 10
      of 12 pairs. Adding estimated Claude Opus 5.5 meta-optimizer spend across all Kbatch ∈ [15, 78]
      Phase 2 batches (Ĉmeta ≈ $0.12 Kbatch = $1.80–$9.36), Phase 2 still pays back within 263–2,414
      standard episodes (989–4,515 under KV-Prov) on 8 of 12 pairs (7 of 8 multi-turn runs plus Opus on
      MATH-500 at 1,251). The three non-Opus MATH-500 runs save under $0.001 per episode and
      therefore need 5.1k–23.9k episodes to amortize Opus reflection calls, while Grok on ALFW ORLD
      (−3.2% output tokens) requires 8.4k standard or 20.9k KV-Prov episodes.




                                                                               13
Table 8: Held-out test token usage and per-episode serving cost under unconstrained E VO S KILL vs. E FFICIENT S KILL
(Ntest = 280 tasks per benchmark), expanding Table 2. “Turn-1” (I1 ) is mean input tokens on Turn 1; “Provider KV
(KV-Prov)” discounts the reused conversation prefix It−1 on turns t ≥ 2 at each provider’s published cached-read
rate (see pricing note below). Bold marks strictly lower values per pair.

                                                              Turns Turn-1                  Mean Tokens / Ep           Standard Billing     Provider KV (KV-Prov)

   Benchmark         Model               Method                   (T̄ )         (I1 )       Ein      Eout      Etot       $/ep        ∆             $/ep             ∆

   MATH-500          Claude Opus 5.5  E VO S KILL              1.00            3,260    3,260         426    3,686    $0.08085         –    $0.08085             –
                                      E FFICIENT S KILL        1.00            2,084    2,084         102    2,186    $0.03892   −51.9%     $0.03892        −51.9%
                     Gemini 3.8 Flash E VO S KILL              1.76            2,307    4,264       1,734    5,998    $0.00084         –    $0.00072             –
                                      E FFICIENT S KILL        1.04            1,781    1,867         543    2,410    $0.00030   −63.9%     $0.00030        −58.4%
                     Grok 4.1 Fast    E VO S KILL              1.01            2,599    2,620       1,937    4,557    $0.00149         –    $0.00149             –
                                      E FFICIENT S KILL        1.00            2,389    2,398       1,665    4,063    $0.00131   −12.1%     $0.00131        −12.0%
                     Gemma 4 26B      E VO S KILL              1.70            2,263    6,385       1,349    7,734    $0.00155         –    $0.00119             –
                                      E FFICIENT S KILL        1.19            1,643    2,670         806    3,476    $0.00070   −55.1%     $0.00062        −47.8%

   ALFW ORLD         Claude Opus 5.5  E VO S KILL             10.21            2,972    33,627    933 34,560 $0.57438       –               $0.16606             –
                                      E FFICIENT S KILL       7.33             1,333    11,680    376 12,056 $0.20337 −64.6%                $0.06759        −59.3%
                     Gemini 3.8 Flash E VO S KILL              9.85            2,050    22,207 5,704 27,911 $0.00338        –               $0.00203             –
                                      E FFICIENT S KILL       7.16             1,231    10,086 1,155 11,241 $0.00110 −67.3%                 $0.00052        −74.5%
                     Grok 4.1 Fast    E VO S KILL              9.15            2,640    25,922 12,761 38,683 $0.01156       –               $0.00811             –
                                      E FFICIENT S KILL       8.71             1,884    18,170 12,350 30,520 $0.00981 −15.2%                $0.00740         −8.7%
                     Gemma 4 26B      E VO S KILL             10.74            2,367    28,534     95 28,629 $0.00573       –               $0.00314             –
                                      E FFICIENT S KILL       9.12             1,667    18,011     99 18,110 $0.00362 −36.7%                $0.00202        −35.8%

   S PREADSHEET- Claude Opus 5.5 E VO S KILL                  2.80             4,062    15,475 1,466 16,941 $0.34206        – $0.21998                           –
   B ENCH                         E FFICIENT S KILL           3.04             2,165    11,525    761 12,286 $0.22991 −32.8% $0.13911                       −36.8%
                 Gemini 3.8 Flash E VO S KILL                 10.44            2,301    78,016 13,376 91,392 $0.00986       – $0.00521                           –
                                  E FFICIENT S KILL           8.56             2,302    64,759 8,364 73,123 $0.00737 −25.3% $0.00360                        −31.0%
                 Grok 4.1 Fast    E VO S KILL                  2.71            2,195     9,440 10,056 19,496 $0.00692       – $0.00613                           –
                                  E FFICIENT S KILL           1.97             1,915     5,140 4,271 9,411 $0.00316 −54.3% $0.00289                         −52.9%
                 Gemma 4 26B      E VO S KILL                  5.41            2,314    34,882 4,677 39,559 $0.00791        – $0.00512                           –
                                  E FFICIENT S KILL           3.39             1,339    11,986 2,174 14,160 $0.00283 −64.2% $0.00207                        −59.6%

Pricing (per 1M uncached in / cached in / out tokens): Claude Opus 5.5 ($15.00 / $1.50 / $75.00, 90% cache discount); Gemini 3.8 Flash ($0.075 / $0.0075 / $0.30,
 90% cache discount); Grok 4.1 Fast ($0.20 / $0.05 / $0.50, 75% cache discount); Gemma 4 26B ($0.20 / $0.10 / $0.20, 50% hosted cache discount). Relative
  changes ∆ use exact unrounded API costs. Under a uniform 90% prefix-cache discount across all four models, savings remain 31.0–74.5% on 10/12 pairs
     (−12.0%, −6.7%, −52.6% on Grok and −38.0%, −31.7%, −49.6% on Gemma across MATH-500, ALFW ORLD, and S PREADSHEET B ENCH).




Table 9: Phase 2 optimization spend and deployment break-even episodes (NBE ). Columns report Phase 2 target-
model evaluation spend (Cprune ), reflection batch count (Kbatch ), estimated Claude Opus 5.5 meta-optimizer spend
(Ĉmeta ≈ $0.12 Kbatch ), per-episode serving savings (∆Cost = Costevo − Costours ) under standard uncached billing
vs. provider prefix caching (“KV-Prov”), and NBE for target-model spend alone vs. all-in (Cprune + Ĉmeta ).

                                                  Target Spend Batches Est. Meta Savings / Ep ($/ep)                     Target NBE        All-In NBE (incl. Meta)

     Benchmark                Model                    (Cprune ) (Kbatch )         (Ĉmeta )          Std KV-Prov        Std KV-Prov          Std          KV-Prov

     MATH-500                 Claude Opus 5.5            $46.07           53        $6.36         $0.04193   $0.04193 1,099       1,099 1,251                1,251
                              Gemini 3.8 Flash            $0.61           78        $9.36         $0.00054   $0.00042 1,128       1,449 18,561              23,852
                              Grok 4.1 Fast               $0.78           28        $3.36         $0.00018   $0.00018 4,326       4,363 22,938              23,138
                              Gemma 4 26B                 $0.42           33        $3.96         $0.00085   $0.00057   492         734 5,142                7,676

     ALFW ORLD                Claude Opus 5.5            $95.15           18        $2.16         $0.37101   $0.09847   257         967       263              989
                              Gemini 3.8 Flash            $1.22           30        $3.60         $0.00227   $0.00152   537         806     2,120            3,181
                              Grok 4.1 Fast              $10.60           35        $4.20         $0.00176   $0.00071 6,039      14,978     8,431           20,913
                              Gemma 4 26B                 $2.32           23        $2.76         $0.00210   $0.00112 1,102       2,060     2,414            4,515

     S PREADSHEET B ENCH Claude Opus 5.5               $231.28            30        $3.60         $0.11215   $0.08087 2,063       2,860     2,095            2,905
                         Gemini 3.8 Flash                $3.56            15        $1.80         $0.00250   $0.00161 1,426       2,206     2,146            3,321
                         Grok 4.1 Fast                   $2.70            25        $3.00         $0.00375   $0.00324   720         833     1,520            1,758
                         Gemma 4 26B                     $2.63            20        $2.40         $0.00508   $0.00306   518         861       990            1,647

Notes: Both “Savings / Ep” (∆Cost) and break-even episode counts (NBE ) are computed from exact unrounded per-episode API totals prior to 5-decimal display
                  rounding in Table 8. Onboarding from S0 additionally incurs Phase 1 discovery cost (shared identically with E VO S KILL).




                                                                                    14
C     Optimizer Meta-Prompts
E FFICIENT S KILL (§3) and our matched E VO S KILL baseline call the same Claude Opus 5.5 meta-optimizer
(5,000 max output tokens) after every 8-task training batch (B = 8). Proposed edits carry forward between
batches and are accepted or rolled back on Dval at 4 checkpoints per epoch (Appendix A.2). Phase 1
(R EPAIR, Skill Discovery, which uses the same prompt as E VO S KILL) and Phase 2 (P RUNE, Accuracy-
Guarded Pruning) apply the identical fixed template across all three benchmarks, sharing the same
anti-memorization rules, tools.py instructions, and JSON output schema so only the objective block
changes between phases.
    Skill Discovery & EvoSkill Meta-Prompt                                                     Unconstrained Accuracy Objective

    SYSTEM PROMPT
    You are an expert agent skill optimizer.
    OBJECTIVE: ACCURACY-ONLY MAXIMIZATION (UNCONSTRAINED)
    Your objective is unconstrained task success. Maximize domain coverage and pass rate by diagnosing all failure modes in
    the batch. Provide clear, robust procedural checklists, edge-case guardrails, and error recovery protocols so failed tasks
    succeed. Output tokens are unconstrained; prioritize functional correctness and domain robustness.
    ANTI-MEMORIZATION RULES (BENCHMARK-AGNOSTIC):
    1. GENERALIZE, NEVER MEMORIZE: Do NOT include task-specific coordinates, exact cell names/ranges, sheet
       names, hardcoded column letters, or one-off code snippets from specific tasks.
    2. ABSTRACT INVARIANT PRINCIPLES: Formulate principles as general reusable engineering workflows (e.g.
       dynamic column inspection, schema checks, null/type coercion, defensive range boundaries, verification of written
       files).
    3. COMPACT & DENSE: Keep SKILL.md concise. Prune redundant verbosity; every sentence must convey transferable
       operational knowledge.
    REUSABLE CODE IN tools_py: Put reusable executable helper routines in the JSON field "tools_py" (materialized
    on disk as tools.py in the agent’s working directory when non-empty) rather than inlining large code blocks into
    SKILL.md. Keep SKILL.md focused on high-level instructions and workflows.
    USER PAYLOAD & STRICT JSON OUTPUT SCHEMA:
    # Current SKILL.md: {current_skill}   | # Current tools.py: {current_tools}
    # Batch Execution Trajectories (8 tasks): [{task_id, instruction, success, turns_taken,
    output_tokens, thinking_tokens, steps: [{turn, action, observation}]}]
    {"feedback": "<root causes & fixes>", "skill_md": "<updated SKILL.md>", "tools_py": "<optional
    Python>"}

    Accuracy-Guarded Pruning & Tool Offloading Meta-Prompt                                     E FFICIENT S KILL Pruning Objective

    PRUNING OBJECTIVE BLOCK (replaces Unconstrained Accuracy Objective; anti-memorization & tools.py
    schema identical):
    OBJECTIVE: MULTI-OBJECTIVE PARETO EFFICIENCY (ACCURACY + TOKEN REDUCTION)
    Your objective is to optimize the Pareto frontier: maintain high accuracy while aggressively compressing instructions and
    reducing agent execution tokens.
     • Eliminate procedural redundancy, verbose conversational scaffolding, and excessive interaction turns.
     • Encourage minimal-turn solutions (e.g. inspect and solve in 2 turns instead of 5). Prune verbal fluff while preserving
       critical constraints.

External Harness Checks: Bytecode compilation of tools.py and validation acceptance gates (α = 0.90, δ = 0.05) are
enforced by the evaluation harness outside the meta-prompt; see Appendix A.2 for exact acceptance rules.

D     Learned Skill Packages (SKILL.md & tools.py)
D.1     Minimal Seed Package (S0 )
Every optimization run initializes from an empty tools.py (0 words) and a minimal 20-word SKILL.md
stub containing only YAML metadata and the benchmark submission line (zero task heuristics):
    SKILL.md                                                                                   Seed | 20 words | tools.py: 0 words


    ---
    name: spreadsheet-bench_model
    description: Evolved skill for spreadsheet-bench.
    ---


                                                               15
  # Active Skill: spreadsheet-bench_model

  Submission Protocol: When finished, output: SUBMIT: DONE

Benchmark protocol lines: MATH-500: Enclose final answer in \boxed{...}; ALFW ORLD: Complete household
task by navigating receptacles and manipulating objects.

D.2   Gemini 3.8 Flash on S PREADSHEET B ENCH: E VO S KILL vs. E FFICIENT S KILL
Without token penalties, E VO S KILL expands SKILL.md to 1,271 words of checklists and 11 Excel recipes
while leaving tools.py empty (0 words across all four S PREADSHEET B ENCH models). E FFICIENT S KILL
shrinks SKILL.md by 59% (521 words) and builds a 241-word tools.py module, lifting test accuracy
from 58.2% to 72.5% and cutting output tokens by 37.5%.
Why E VO S KILL Leaves tools.py Empty (Trace Audit): Both phases share a 5,000-token meta-
optimizer cap covering reasoning plus JSON fields ordered feedback, skill_md, and tools_py (Ap-
pendix C). When E VO S KILL grows SKILL.md to 908–1,521 words, trailing tools_py drafts hit the cap
and parse as empty; shrinking SKILL.md to 521–785 words in Phase 2 leaves room for 241–554 words
of helpers. The leftover from tools import * line in Gemini’s E VO S KILL SKILL.md (paired with an
inline openpyxl fallback) did not handicap the baseline: uncaught tools import errors occur on 8/280
Gemini test tasks (2.9%), passing at 62.5% (5/8) vs. 58.1% (158/272) on the other 272, and on 0/280
(Opus), 1/280 (Gemma), and 17/280 (6.1%, 52.9% vs. 57.8% pass) on Grok (≤ 1.1 points impact across
models). E VO S KILL’s losses instead come from no-code loops and unsaved submissions (Appendix E).
  SKILL.md (Excerpt: lines 1–29 & recipe headers)       Gemini 3.8 Flash | E VO S KILL | 1,271 words | tools.py: 0 words


  ---
  name: spreadsheet-bench_gemini_3.8_accuracy
  description: Workflow for spreadsheet-bench tasks (formula/VBA/macro questions answered by
      ,→ modifying input.xlsx and saving the solved workbook with real values). Use for any
      ,→ Excel manipulation task.
  ---

  # Spreadsheet-Bench Solver

  ## RULE 0: Every reply = one python block; write the answer early
  Failures in practice come from replies with NO code and from re-inspecting forever. Both score
      ,→ zero.
  - Every reply MUST contain exactly one fenced ```python block, until the final reply.
  - Start the visible reply with the code block. Do not deliberate at length, then emit only
      ,→ prose.
  - If unsure, still emit code that writes your best guess.

  **Turn budget (hard)**
  - **Turn 1:** `from tools import *`, then `inspect_wb('input.xlsx')`, then
      ,→ `shutil.copy('input.xlsx', out)`.
  - **Turn 2:** compute the answer, write it, save, and verify.
  - **Turn 3:** fix only what verification showed was wrong.
  - **Final reply:** `SUBMIT: DONE` alone, with no code.
  - If `import tools` fails, inline a minimal openpyxl version and continue.

  ## Core facts about grading
  - There is NO LibreOffice or recalc engine. A formula written with openpyxl has no cached value
      ,→ and reads back as None, which counts as wrong. Always write the COMPUTED static value.
  ... [Lines 31--73: 6-step Workflow + 6 Default deliberation decisions omitted for brevity] ...
  ## Recipes
  - **TEXT/weekday formula fix:** Target cells = stated range ... (`weekday_name(d,
      ,→ 'ddd'|'dddd')`) ...
  - **IF over mixed cells (date / 'Yes' / 'N/A' / blank):** Classify each source cell ...
  - **SUMPRODUCT/2-D matrix (date window x header category x row key):** Build boolean masks ...
  - **Consecutive negative runs -> merge:** Group by key ... maximal runs with change < 0 ...
  - **Recreate sheet / formatting task:** Copy values, formulas and styles with `copy_cell_style`
      ,→ ...


                                                  16
- **Lookup (INDEX/MATCH, 2-D)** | **Durations** | **Modify an array formula** | **Transpose
    ,→ blocks** | **Delete columns/rows** | **Sorting** | **Suffix numbering** ... [540 words
    ,→ of prose recipes]


SKILL.md (Complete Verbatim)                                   Gemini 3.8 Flash | E FFICIENT S KILL | 521 words


---
name: spreadsheet-bench_gemini_3.8_pareto
description: Minimal-turn workflow for Excel benchmark tasks. Computes static values and
    ,→ structure edits in Python and saves verified workbooks in 1-2 turns.
---

# Spreadsheet-Bench Solver

## Mandatory Execution Rules
1. **Always Output Code**: Every turn must contain a single executable Python code block. Never
    ,→ output commentary without code or leave actions empty.
2. **Target 1-2 Turn Completion**:
   - **Turn 1**: Inspect workbook structure, run required transformations/computations in
    ,→ Python, write static values or formulas to the worksheet, save the workbook, and print
    ,→ a summary verification.
   - **Turn 2**: If Turn 1 succeeded and output was saved correctly, output `SUBMIT: DONE`. If
    ,→ minor corrections are needed, execute the fix and submit.
3. **Handle Macro/VBA Instructions in Python**: Instructions asking for macros or VBA code
    ,→ require applying the described data manipulation directly to the Excel output file
    ,→ using Python.
4. **Write Computed Static Values**: Excel evaluators check computed cell values. Unless
    ,→ explicit formula strings are demanded, compute values (numbers, strings, dates)
    ,→ directly in Python and write them to cells. Always preserve existing formatting.
5. **Data Preservation**: Do not open workbooks with `data_only=True` when saving edits. Use
    ,→ `data_only=True` solely for inspecting pre-calculated values.

## Helper Toolkit (`tools.py`)
Import pre-built routines from `tools`:
```python
from tools import inspect_wb, output_path, load_both, norm, to_date, save_updates,
    ,→ copy_cell_style
```
- `inspect_wb(path='input.xlsx')`: Summarizes sheets, dimension, non-empty rows, formulas, and
    ,→ values.
- `output_path(instruction_text)`: Extracts output filename (defaults to `output.xlsx`).
- `load_both(path)`: Returns `(wb_formula, wb_value)` objects.
- `norm(val)`: Strips outer whitespace and normalizes internal spaces.
- `to_date(val)`: Converts strings/datetimes into `datetime.date` objects.
- `save_updates(src_path, out_path, update_dict)`: Batch writes `{sheet: {cell_ref: value}}`.

## Turn-1 Standard Implementation Flow
```python
import openpyxl
from tools import inspect_wb, output_path, norm, to_date

out_file = output_path("TASK_INSTRUCTION")
print("Target file:", out_file)
print(inspect_wb("input.xlsx"))

wb = openpyxl.load_workbook("input.xlsx")
ws = wb.active # or select sheet by name
# Perform computation / row deletions / header lookups in Python, then save:
wb.save(out_file)
print(f"Successfully saved to {out_file}")
```

## Core Execution Patterns
1. **Row / Header Matching & Column Lookups**:
   - Map header text (row 1 or header row) to column indices using `norm(cell.value)`.
   - Perform exact string or numerical match in Python dictionary/lists rather than relying on



                                              17
    ,→ un-evaluated Excel lookup formulas.
2. **Min/Max/Conditional Filtering Across Columns**:
   - Iterate over cell values in candidate ranges (e.g. columns B to N).
   - Parse numeric values safely (`float(v)` if `isinstance(v, (int, float))` and `v > 0`).
   - Join matching header names with specified delimiters (e.g., `, `) if multiple candidates
    ,→ match.
3. **Row Deletion & Table Structure Re-ordering**:
   - When deleting rows (e.g. clearing blocks before specific markers), iterate rows in
    ,→ **reverse order** (`range(ws.max_row, 0, -1)`) or build a new list of desired rows to
    ,→ prevent index shifting during deletion.
4. **Group Aggregations & Rank Computing**:
   - Read non-empty data into a list of tuples/dicts.
   - Group by category/person/block, compute relative ranks or max values in Python, and assign
    ,→ target outputs directly to corresponding cells.


tools.py (Complete Verbatim)                                               Gemini 3.8 Flash | E FFICIENT S KILL | 241 words | 7 helpers

 1   import os
 2   import re
 3   import datetime
 4   import openpyxl
 5   from openpyxl.styles import PatternFill, Font, Alignment, Border
 6
 7   def norm(v):
 8       if v is None:
 9           return ""
10       s = str(v).strip()
11       return re.sub(r'\s+', ' ', s)
12
13   def to_date(v):
14       if isinstance(v, datetime.datetime):
15           return v.date()
16       if isinstance(v, datetime.date):
17           return v
18       if isinstance(v, str):
19           for fmt in ('%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y/%m/%d'):
20                try:
21                     return datetime.datetime.strptime(v.strip(), fmt).date()
22                except ValueError:
23                     pass
24       return v
25
26   def output_path(text=""):
27       if text:
28           m = re.search(r'[\'"]?([a-zA-Z0-9_\-]+\.xlsx)[\'"]?', text)
29           if m and m.group(1).lower() != 'input.xlsx':
30                return m.group(1)
31       return 'output.xlsx'
32
33   def load_both(path='input.xlsx'):
34       wb_f = openpyxl.load_workbook(path, data_only=False)
35       wb_v = openpyxl.load_workbook(path, data_only=True)
36       return wb_f, wb_v
37
38   def inspect_wb(path='input.xlsx'):
39       wb_f, wb_v = load_both(path)
40       res = []
41       for sheet in wb_f.sheetnames:
42           ws_f = wb_f[sheet]
43           ws_v = wb_v[sheet]
44           res.append(f"=== Sheet: {sheet} (max_row={ws_f.max_row}, max_col={ws_f.max_column}) ===")
45           for r in range(1, min(ws_f.max_row + 1, 40)):
46                row_f = [ws_f.cell(r, c).value for c in range(1, min(ws_f.max_column + 1, 20))]
47                row_v = [ws_v.cell(r, c).value for c in range(1, min(ws_v.max_column + 1, 20))]
48                if any(x is not None for x in row_f) or any(x is not None for x in row_v):
49                    res.append(f"R{r} Form: {row_f}")
50                    res.append(f"R{r} Val : {row_v}")
51       return "\n".join(res)
52
53   def save_updates(src_path, out_path, update_dict):
54       wb = openpyxl.load_workbook(src_path)
55       for sheet_name, cell_dict in update_dict.items():
56           if sheet_name in wb.sheetnames:
57               ws = wb[sheet_name]
58               for cell_ref, val in cell_dict.items():
59                   ws[cell_ref] = val
60       wb.save(out_path)
61       return f"Saved updates to {out_path}"
62




                                                                18
  63   def copy_cell_style(src_cell, dst_cell):
  64       if src_cell.has_style:
  65           dst_cell.font = Font(name=src_cell.font.name, size=src_cell.font.size, bold=src_cell.font.bold,
             ,→ italic=src_cell.font.italic, color=src_cell.font.color)
  66           dst_cell.fill = PatternFill(fill_type=src_cell.fill.fill_type, start_color=src_cell.fill.start_color,
             ,→ end_color=src_cell.fill.end_color)
  67           dst_cell.border = Border(left=src_cell.border.left, right=src_cell.border.right, top=src_cell.border.top,
             ,→ bottom=src_cell.border.bottom)
  68           dst_cell.alignment = Alignment(horizontal=src_cell.alignment.horizontal, vertical=src_cell.alignment.vertical,
             ,→ wrap_text=src_cell.alignment.wrap_text)
  69           dst_cell.number_format = src_cell.number_format



D.3     Claude Opus 5.5 E FFICIENT S KILL Package on S PREADSHEET B ENCH
For Claude Opus 5.5, E FFICIENT S KILL (785-word SKILL.md, 554-word tools.py) learns a 3-turn loop
(dump() → compute, write, and verify() → SUBMIT: DONE), finishing 93.2% (261/280) of test tasks
in 3 turns at 88.6% accuracy (−48.1% output tokens).
  SKILL.md (Complete Verbatim)                                                       Claude Opus 5.5 | E FFICIENT S KILL | 785 words


  ---
  name: spreadsheet-bench_claude_opus_pareto
  description: Solve spreadsheet manipulation tasks in exactly 3 turns (inspect, one
      ,→ compute/write/verify script, then SUBMIT: DONE) by writing computed static values into
      ,→ the correct target cells with openpyxl.
  ---

  # Spreadsheet Task Skill

  ## Hard rules
  1. **Turn 3 is exactly `SUBMIT: DONE`.**
     - After the verified save, send only that line.
     - Never send a formula, VBA or explanation. Any prose is run as Python and causes a
      ,→ SyntaxError.
  2. **Every action before submitting is a Python script.**
     - Put notes only in `#` comments.
     - Each script is a fresh process, so re-import and reload every time.
  3. **Treat the question as a task.** "How do I write a formula/macro/VBA..." means: put the
      ,→ resulting values into the workbook.
  4. **Write values, not formulas.**
     - openpyxl does not cache formula results, so the grader would read None.
     - Compute the result in Python and write literals, overwriting any existing (array) formulas
      ,→ in the target region.
  5. **Save to `input.xlsx`** unless told otherwise.

  ## Workflow
  **Turn 1:** `from tools import *; dump()`.

  Identify:
  - the header row;
  - the real last row (use `last_row`, because `max_row` can be inflated);
  - worked examples, meaning already-filled target cells;
  - the target region: columns named in the instruction, an empty or header-only column, a
      ,→ labelled blank area, a formula column, or a named cell;
  - the logic implied by existing formulas;
  - the source of the input values.

  Re-read the instruction for column letters, sheets, labels, thresholds, signs and formatting
      ,→ requests.

  **Turn 2 (a single script):**
  1. Reload and compute the results.
  2. Compare against the examples with `check_examples(ws, {coord: value})`. If they mismatch,
      ,→ fix the logic in the same script before writing.
  3. Write only the target cells.
  4. Save.
  5. Reload and print the target range compactly with `verify`.




                                                               19
Do not run a separate re-check turn.

**Turn 3:** `SUBMIT: DONE`

## Interpretation rules
- **Formula-derived inputs.**
  - `dump` may show `-> None` or stale cached values for formula cells.
  - Recompute these from the underlying source data, using `norm_key`/`build_lookup`.
  - Never skip rows just because a cached value is None.
- **Fill the full natural range.**
  - Write every row or group that has input keys, including the example rows, recomputed
    ,→ consistently.
  - "Only works for the first row" or "copy it down" means the missing rows are the real target.
  - Copy the examples' layout, orientation, separators and ordering.
  - Take strings from the canonical source (stripped), not from typos in the examples.
- **Location.**
  - Use the columns the instruction names, the example columns, the empty-header column, or the
    ,→ named cell.
  - "New column in X", or writing to an occupied position, means `insert_col`, which shifts
    ,→ existing data right.
  - Never invent locations.
- **Blank vs. zero; no filler.**
  - Follow the examples.
  - Otherwise use what the equivalent Excel formula would return; for example, SUMIFS and
    ,→ SUMPRODUCT give 0 when nothing matches.
  - Otherwise use None.
  - Never write '-', 'N/A' or '' unless the examples show exactly that.
- **Exactness.**
  - Preserve source signs and magnitudes.
  - Do not round unless asked or the examples are rounded.
  - Implement the stated comparisons exactly (< vs <=) and apply multipliers and branches
    ,→ literally.
  - Use label strings exactly as given, including case.
  - For ties, join matches with the separator the instruction or examples specify.
- **Lookups.**
  - Apply `norm_key` to both sides.
  - With no match, leave the cell blank unless the examples show a fallback.
  - For aggregates and 2D matches, use explicit loops over the real data range.
  - For cross-sheet aggregation, iterate over sheets dynamically and skip the summary sheet.
- **Macro-style outputs** (restructure, pivot, sort, filter, copy, delete rows):
  - Clear the target region, write compactly from the top, and set leftover cells to None.
  - For a sort, keep the header in place.
  - When copying, copy whole rows and preserve types.
  - When deleting rows, work bottom-up and check the other columns of the rows being deleted.
- **Groups and blocks:** detect group boundaries dynamically, for example blank rows or key
    ,→ changes.
- **Merged cells:** write to the top-left cell. Unmerge only if asked.
- **Types.**
  - Write numbers as int or float, not numeric strings, unless the source or examples use text.
  - Write dates as datetime objects.
  - For malformed or None inputs, leave the result blank.
- **Formatting requests.**
  - Apply them to every relevant cell. "Entire sheet" means all used cells; use `set_font` for
    ,→ fonts.
  - Do these in the same script as the value writes.
- Data-validation warnings are harmless.

## Efficiency
- No exploratory turns.
- Keep prints short.
- Nothing after the save except `SUBMIT: DONE`.




                                              20
tools.py (Complete Verbatim)                                            Claude Opus 5.5 | E FFICIENT S KILL | 554 words | 10 helpers

 1   import openpyxl
 2   import re
 3   from copy import copy
 4   from openpyxl.worksheet.formula import ArrayFormula
 5
 6
 7   def dump(path='input.xlsx', per_sheet=1500):
 8       """Print non-empty cells of every sheet (capped). Formulas are shown with their cached values."""
 9       wb = openpyxl.load_workbook(path)
10       wv = openpyxl.load_workbook(path, data_only=True)
11       for ws in wb:
12           print('==', ws.title, ws.dimensions, 'merged:', [str(m) for m in list(ws.merged_cells.ranges)[:10]])
13           n = 0
14           for row in ws.iter_rows():
15               for c in row:
16                   v = c.value
17                   if v is None:
18                       continue
19                   if isinstance(v, ArrayFormula):
20                       v = '{' + str(v.text) + '}'
21                   if isinstance(v, str) and (v.startswith('=') or v.startswith('{=')):
22                       print(c.coordinate, repr(v), '->', repr(wv[ws.title][c.coordinate].value))
23                   else:
24                       print(c.coordinate, repr(v))
25                   n += 1
26                   if n >= per_sheet:
27                       break
28               if n >= per_sheet:
29                   print('...truncated', ws.title)
30                   break
31
32
33   def last_row(ws, col=None):
34       """Real last non-empty row (optionally only in 1-based column col)."""
35       for r in range(ws.max_row, 0, -1):
36           cells = [ws.cell(r, col)] if col else ws[r]
37           if any(c.value is not None and not (isinstance(c.value, str) and not c.value.strip()) for c in cells):
38                return r
39       return 0
40
41
42   def norm_key(v):
43       """Trim, collapse whitespace/NBSP, casefold, and turn 12.0 into '12'."""
44       if v is None:
45           return None
46       if isinstance(v, float) and v.is_integer():
47           v = int(v)
48       s = re.sub(r'\s+', ' ', str(v).replace('\xa0', ' ')).strip().casefold()
49       try:
50           f = float(s)
51           s = str(int(f)) if f.is_integer() else str(f)
52       except ValueError:
53           pass
54       return s
55
56
57   def find_col(ws, header, row=1):
58       """1-based column whose header matches (normalized), else None."""
59       h = norm_key(header)
60       for c in range(1, ws.max_column + 1):
61           if norm_key(ws.cell(row, c).value) == h:
62               return c
63       return None
64
65
66   def build_lookup(ws, key_cols, val_col, start_row=2, end_row=None):
67       """Map a tuple of normalized key-column values to the val_col value. The first occurrence wins."""
68       end_row = end_row or last_row(ws)
69       d = {}
70       for r in range(start_row, end_row + 1):
71           k = tuple(norm_key(ws.cell(r, c).value) for c in key_cols)
72           d.setdefault(k, ws.cell(r, val_col).value)
73       return d
74
75
76   def check_examples(ws, computed, tol=1e-6):
77       """Compare computed {coord: value} against existing non-empty cells. Print mismatches; return their count."""
78       bad = 0
79       for coord, v in computed.items():
80           cur = ws[coord].value
81           if cur is None or (isinstance(cur, str) and cur.startswith('=')):
82               continue




                                                             21
  83           ok = (abs(float(cur) - float(v)) <= tol) if isinstance(cur, (int, float)) and isinstance(v, (int, float)) else
             ,→ norm_key(cur) == norm_key(v)
  84           if not ok:
  85               bad += 1
  86               if bad <= 10:
  87                   print('MISMATCH', coord, 'have', repr(cur), 'got', repr(v))
  88       print('example mismatches:', bad)
  89       return bad
  90
  91
  92   def clear_range(ws, min_row, max_row, min_col, max_col):
  93       """Set every cell in the range to None."""
  94       for r in range(min_row, max_row + 1):
  95           for c in range(min_col, max_col + 1):
  96               ws.cell(r, c).value = None
  97
  98
  99   def set_font(ws, name=None, **kw):
 100       """Apply a font name (and other attributes such as bold or size) to every cell in the used range."""
 101       for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=ws.max_column):
 102           for c in row:
 103               f = copy(c.font)
 104               if name:
 105                   f.name = name
 106               for k, v in kw.items():
 107                   setattr(f, k, v)
 108               c.font = f
 109
 110
 111   def insert_col(ws, idx, header=None, header_row=1, fmt_from=None):
 112       """Insert an empty column at 1-based idx (data shifts right) and optionally set its header.
 113       fmt_from: source column index, read after the shift, whose header style and number formats are copied."""
 114       ws.insert_cols(idx)
 115       if header is not None:
 116           ws.cell(header_row, idx).value = header
 117       if fmt_from:
 118           for r in range(1, ws.max_row + 1):
 119               s, d = ws.cell(r, fmt_from), ws.cell(r, idx)
 120               d.number_format = s.number_format
 121               if r == header_row and s.has_style:
 122                    d.font = copy(s.font)
 123                    d.fill = copy(s.fill)
 124                    d.alignment = copy(s.alignment)
 125
 126
 127   def verify(path, sheet, min_row, max_row, min_col, max_col):
 128       """Reload the saved file and print the range compactly."""
 129       ws = openpyxl.load_workbook(path)[sheet]
 130       for row in ws.iter_rows(min_row=min_row, max_row=max_row, min_col=min_col, max_col=max_col, values_only=True):
 131           print(row)


D.4     Gemini 3.8 Flash E FFICIENT S KILL Package on ALFW ORLD
On ALFW ORLD, agents issue short text commands rather than Python code, so E FFICIENT S KILL keeps
tools.py empty (0 words) and compresses SKILL.md to 656 words covering search order and object
aliases, cutting output tokens by 79.7% (5,704 → 1,155) at 93.6% test accuracy.
  SKILL.md (Complete Verbatim)                             Gemini 3.8 Flash | ALFWorld E FFICIENT S KILL | 656 words | tools.py: 0 words


  ---
  name: alfworld_gemini_3.8_pareto
  description: Minimal-turn policy for text household tasks (find object, optionally
      ,→ heat/cool/clean, place on target receptacle).
  ---

  # ALFWorld Minimal-Turn Policy

  Output exactly one valid action per turn.
  - Keep thought to one line at most. Do not deliberate.
  - Every pattern below is already solved, so apply it mechanically.

  ## Valid actions (exact syntax)
  - `go to X`, `open X`, `close X`
  - `take O from X`
  - `put O in/on X` (always the literal "in/on")
  - `heat O with microwave N`, `cool O with fridge N`, `clean O with sinkbasin N`




                                                                  22
Nothing else works: no slice, use, toggle, examine or look.

## Target object
Only the movable object that ends up on the final receptacle matters.
- **Containers:** in phrases like "pan with Y", "bowl of Y" or "O in the pan", move the
    ,→ contents (Y/O), not the vessel. Fetch the vessel only if it is the only object named.
- **Slices:** slice/piece/cut X means the whole X.
- **Ignore:** adjectives, colors and source phrases.
- **Aliases:** take the first match on sight, including aliases below. If there is no exact
    ,→ name, take the closest synonym on first sight. Never walk past it.

| Instruction word | Object name |
|---|---|
| glass | cup |
| keys | keychain |
| magazine/novel | book |
| tissues | tissuebox |
| sponge | dishsponge |
| soap/bar | soapbar |
| green vegetable | lettuce |
| cell phone | cellphone |
| remote | remotecontrol |
| spray bottle | spraybottle |
| CD | cd |
| TV | television |
| large spoon | ladle/spoon |
| computer | laptop |

## Workflow (4-6 turns)
1. **Find.** Turn 1 is `go to countertop 1`.
   - If the object is not there, visit each location once: fridge (open), diningtable,
    ,→ sidetable/desk, cabinet/drawer (open), microwave, sinkbasin, then other receptacles.
   - Use only receptacle names you have observed.
2. **State change** right after `take`, in place, with no travel:
   - hot/heated/warm/cooked: `heat O with microwave 1`
   - cold/chilled/cooled: `cool O with fridge 1`
   - clean/wash/rinse: `clean O with sinkbasin 1`
3. **Place.** `go to` the destination (open it if closed), then `put` immediately. Stop on
    ,→ "Goal completed successfully!"

## Destination (head noun)
Use the literal receptacle if it exists (cabinet, fridge, sofa, toilet, shelf, etc.). Otherwise
    ,→ map it:

| Instruction word | Receptacle(s), in order |
|---|---|
| table | diningtable, sidetable, desk, coffeetable |
| nightstand/end table | sidetable, diningtable |
| coffee table | coffeetable |
| chair/couch | armchair/sofa |
| bin/trash | garbagecan |
| rack | cart |
| tub | bathtubbasin |
| toilet paper holder | toiletpaperhanger |
| sink | sinkbasin |
| counter | countertop |
| cupboard | cabinet |
| refrigerator | fridge |
| coffee maker | coffeemachine |
| stove | stoveburner |

If nothing matches, use countertop, then diningtable.

## Special patterns
- **Lamp/light tasks:** take X, then put it on diningtable. Never search for a lamp.
- **Two X:** put the first one. Fetch a second only if the goal did not complete.




                                              23
    ## Failure handling (strict, no loops)
    - **"You can't see any X":** X does not exist. Never retry it or guess other numbers.
    - **A put did not complete the goal:** take the object back and go down this ladder once each:
      1. The next mapped destination (another instance or type).
      2. A different state change in place (the required one again if skipped; otherwise cool for
        ,→ food, clean otherwise), then put.
      3. If the object was originally taken from the destination itself, look for another matching
        ,→ object elsewhere, apply the state change, then put.
      4. Stop.
    - **Never repeat** a put at the same receptacle more than twice.
    - **Never cycle** close/open, re-heat, or revisit an already-checked location.
    - **Budget:** about 12 turns. After that, or once every location has been checked, stop.


E     Side-by-Side Trajectory Comparisons Across Benchmarks
We compare held-out test trajectories under E VO S KILL (A∗ ) and E FFICIENT S KILL (S ∗ ) on the same
tasks across S PREADSHEET B ENCH, ALFW ORLD, and MATH-500 (§6).

E.1    S PREADSHEET B ENCH: Stopping No-Code Loops & Unsaved Submissions
Across 12,130 evaluated S PREADSHEET B ENCH turns (10,730 in the 4 × 2 × 280 main test matrix plus
seed and ablation runs), two failure modes drive most accuracy losses under verbose, helper-free skills.
First, on Gemini 3.8 Flash, E VO S KILL’s 1,271-word SKILL.md and empty tools.py leave 26.1% of
turns (763/2,923) without executable code (27% following another no-code turn) while inline scripting
errors raise next-turn error rates from 5.8% to 10.4%; E FFICIENT S KILL cuts unexecuted turns to 14.1%
(338/2,398: 311 code-free completion turns and 27, or 1.1%, non-empty prose turns) and cuts 20-turn
timeouts by 60% (45 → 18). Second, on Grok 4.1 Fast, long Turn-1 plans under E VO S KILL emit the
completion signal before saving on 51/280 runs (18.2%, 0% pass); E FFICIENT S KILL cuts unsaved exits
to 9/280 (3.2%) and recovers 40 of those 51 tasks (+49-task net gain).

No-Code Loop vs. Clean 6-Turn Solve (Gemini 3.8 Flash, Task 15380). Task 15380 extracts two-digit
campaign codes from A3:A14 (e.g., "2014_09_D2_Reminder_EN" → "09"), maps them via named ranges
codes2 (D3:D14) and month (E3:E14), and writes month labels ("SEP", . . . , "NOV") to B3:B14; a naive
code in text check tests "01" first and falsely matches "2014" ("JAN"). In Table 10, Gemini 3.8 Flash
under E VO S KILL hits this bug at Turn 6, stalls across 9 prose-only turns (22,852 output tokens), and
times out at Turn 20 without saving. Under E FFICIENT S KILL, mandatory-code rules keep every turn
executable (even when Turn 1 queries openpyxl directly rather than inspect_wb), catching the "2014"
collision at Turn 3 and saving verified labels by Turn 6 (−68.1% output, −81.0% input tokens). On the
same task, Claude Opus 5.5 with E FFICIENT S KILL (Appendix D.3) finishes in 3 turns (468 output, 7,954
input tokens: 16-tok inspect, 440-tok compute-and-verify, 12-tok submit).

Unsaved Turn-1 Exit vs. Verified Save (Grok 4.1 Fast, Task 36191). Task 36191 strips trailing emails
from names in Column B (e.g., "Sam Landon sam@BTR.com" → "Sam Landon") and writes them to
Column C. Under E VO S KILL, Grok 4.1 Fast generates 14,649 Turn-1 output tokens (14,152 visible): its
inline inspection script crashes, yet its trailing plan emits the completion signal and ends on an untouched
file (Table 11). Under E FFICIENT S KILL, the tools.py inspection helper prints A1:C3 and reminds the
agent that no edits are saved yet, yielding a verified 2-turn solve (−82.3% output tokens).

E.2    ALFW ORLD: Targeted Object Search vs. Wandering Across Rooms
On ALFW ORLD, actions are short (4–15 tokens), so token cost comes mainly from per-turn reasoning
and extra room visits. In Table 12 (T20190911_131350_027076, “put clean spoon on the table”), Gemini
3.8 Flash under E VO S KILL sees ladle 1 on countertop 1 at Turn 2 but walks past it looking for a literal
spoon, checks 7 other receptacles (Turns 3–11) and 4 nonexistent IDs (Turns 12–15), and spends 5,083
reasoning tokens before returning at Turn 16. Under E FFICIENT S KILL (Appendix D.4), three simple rules
(start at countertop 1, match aliases like spoon → ladle on sight, and run clean in place) finish in 5
turns, cutting output tokens by 96.3% (5,206 → 195) and input tokens by 86.8% (49,167 → 6,479).

                                                    24
Table 10: Paired trajectory on S PREADSHEET B ENCH Task 15380 for Gemini 3.8 Flash. “Out Tok” reports total
output tokens (reasoning + visible completion) per turn or turn range.

                                                     ∗                                                                  ∗
             E VO S KILL (Unconstrained, A )                                       E FFICIENT S KILL (Ours, S )
             FAIL: 20 turns, 36,669 out tok, 134,553 in tok                        PASS: 6 turns, 11,708 out tok, 25,629 in tok

Turn         Action & Workspace Outcome                               Out Tok      Action & Workspace Outcome                              Out Tok
T1           Prints sheet names and rows 2–5 of Sheet3.                   595      Loads workbook; queries defined_names.                      327
                                                                                   definedName → AttributeError.
T2           Re-prints A1:G20 coordinate tuples.                          355      Fixes query; resolves codes2 (D3:D14) and                   615
                                                                                   month (E3:E14).
T3           Inspects font, fill, and borders of empty col               1,240     Builds ’01’..’12’ map; sees naive match                   7,480
             B.                                                                    hit ’01’ in ’2014’ (JAN).
T4           Prose only (no code executed).                              3,565     Verifies str types across D2:E14 before                     932
                                                                                   writing.
T5           Prose only (no code executed).                              5,337     Extracts exact code, writes ’SEP’..’NOV’                  1,995
                                                                                   to B3:B14, saves workbook.
T6           Tests naive match (JAN); prints dict without                1,201     Issues completion signal → Pass (verified).                 359
             saving.
T7–T8        Re-checks type(D3:D14); T8 prose only.                      2,074                      (Episode finished at Turn 6)
T9–T11       Re-dumps MID slices, cell styles, and named                 4,137
             ranges.
T12–T15      Four consecutive prose-only turns (no code                  6,643
             run).
T16–T17      Re-prints A2:B10; T17 prose only.                           3,629
T18–T19      T18 AttributeError on definedName;                          4,911
             T19 prose only.
T20          Script prints nothing, never saves →                        2,982
             Timeout.
Total        32,027 reasoning + 4,642 visible (9 unexecuted turns)      36,669     10,070 reasoning + 1,638 visible (0 unexecuted turns)    11,708




                  Table 11: Paired trajectory on S PREADSHEET B ENCH Task 36191 for Grok 4.1 Fast.

        E VO S KILL (Unconstrained, A∗ )                                         E FFICIENT S KILL (Ours, S ∗ )
        FAIL: 1 turn, 14,649 out tok, 2,173 in tok                               PASS: 2 turns, 2,597 out tok, 3,940 in tok

Turn    Action & Workspace Outcome                                   Out Tok     Action & Workspace Outcome                                Out Tok
T1      Inlines custom inspection script (Traceback)                  14,649     Calls tools.py inspection helper; prints                      226
        and narrates full plan ending in completion                              A1:C3 and reminder that no edits are saved yet.
        signal → Early exit (0 saves).
T2                   (Ended without saving at Turn 1)                            Strips email suffix, writes "Sharon Smith"                  2,371
                                                                                 and "Sam Landon" to C2:C3, saves, verifies,
                                                                                 completes → Pass.
Total   497 reasoning + 14,152 visible completion                     14,649     2,429 reasoning + 168 visible completion                    2,597




                                                                        25
   Ordered fallback locations also lift Claude Opus 5.5 accuracy from 88.9% to 93.2% (12 failed test
tasks recovered, 0 lost). On T20190908_210847_591144 (“Place a warm cup on the counter where the
microwave is”, with the microwave on sidetable 1), E VO S KILL repeatedly re-heats cup 1 and mug 1
until timing out at Turn 25 (3,448 output, 87,486 input tokens), whereas E FFICIENT S KILL heats cup 1
once and checks countertop 1 → diningtable 1 → sidetable 1 in order to pass in 11 turns (590
output, 17,236 input tokens).

Table 12: Paired trajectory on ALFW ORLD task T20190911_131350_027076 (“put clean spoon on the table”) for
Gemini 3.8 Flash.

                                                    ∗                                                      ∗
           E VO S KILL (Unconstrained, A )                            E FFICIENT S KILL (Ours, S )
           PASS: 21 turns, 5,206 out tok, 49,167 in tok               PASS: 5 turns, 195 out tok, 6,479 in tok

Turn       Action & Environment Observation               Out Tok     Action & Environment Observation               Out Tok
T1         go to diningtable 1 → empty.                       115     go to countertop 1 → sees knife 1,                     24
                                                                      mug 1, ladle 1.
T2         go to countertop 1 → sees ladle 1,                    75   take ladle 1 from countertop 1                         44
           walks past it.                                             (spoon → ladle alias).
T3         go to sinkbasin 1 → empty.                         138     clean ladle 1 with sinkbasin 1                         41
                                                                      (in-place state change).
T4–T5      Visits and opens cabinet 1 → sees plate            159     T4: go to diningtable 1 (table →                       86
           1.                                                         diningtable).
                                                                      T5: put ladle 1 in/on diningtable 1
                                                                      → Goal completed!
T6–T11     Opens/checks fridge 1, microwave 1,              1,475       (Episode finished at Turn 5; T4: 61 tok, T5: 25 tok)
           coffeemachine 1, and stove 1 without
           finding a literal spoon.
T12–T15    Guesses non-existent drawer 1, cabinet 2,        1,495
           garbagecan 1, countertop 2 (“can’t see
           any . . . ”).
T16–T17    Returns to countertop 1 and takes ladle          1,284
           1 after long reasoning.
T18–T19    Travels to sinkbasin 1; cleans ladle 1.            245
T20–T21    Travels to diningtable 1; places ladle 1           220
           → Goal completed!
Total      5,083 reasoning + 123 action tokens              5,206     156 reasoning + 39 action tokens                     195



E.3     MATH-500: Direct Symbolic Solution vs. Repeated Code Retries
Across 10,304 evaluated MATH-500 runs (2,240 in the 4 × 2 × 280 test matrix plus validation and
ablation runs), single-turn symbolic solutions pass 78.7% at 3,363 total tokens per solve, whereas multi-
turn Python/SymPy runs pass 75.4% at 15,316 tokens (4.6× higher, reflecting both harder problems when
models call Python and retry overhead). E FFICIENT S KILL shifts Gemini 3.8 Flash (T̄ : 1.76 → 1.04) and
Gemma 4 26B (T̄ : 1.70 → 1.19) from code retries to direct Turn-1 derivations while trimming prose
restatements.
   On test_precalculus_190 ( 8k=1 sin(20◦ k) = 256    9
                                 Q
                                                        ; Table 13), Gemini 3.8 Flash under E VO S KILL
spends 4 turns across unreduced SymPy output, a no-code pause, a float check, and a long write-up
(2,496 output, 9,946 input tokens); under E FFICIENT S KILL, it applies trigonometric identities directly
in 1 turn (471 output, 1,775 input tokens; −81.1% and −82.2%). This alsoP        avoids sandbox syntax-
error loops on open-weight models: on test_intermediate_algebra_1354 ( 1997               1
                                                                                  k=1 1+ω k for ω
                                                                                                  1997 =

1, ω ̸= 1), Gemma 4 26B fails across 10 malformed tool calls under E VO S KILL (2,336 output, 45,580
input tokens) versus a 1-turn symbolic solve under E FFICIENT S KILL (544 output, 1,643 input tokens).
On single-turn Claude Opus 5.5, E FFICIENT S KILL strips extra prose (792 → 100 output tokens on
test_precalculus_190; 522 → 33 on test_intermediate_algebra_1247).




                                                            26
Table 13: Paired trajectory on MATH-500 problem test_precalculus_190 (sin 20◦ sin 40◦ . . . sin 160◦ , Gemini
3.8 Flash).

                                               ∗                                                    ∗
        E VO S KILL (Unconstrained, A )                         E FFICIENT S KILL (Ours, S )
        PASS: 4 turns, 2,496 out tok, 9,946 in tok              PASS: 1 turn, 471 out tok, 1,775 in tok

Turn    Action & Sandbox Outcome                      Out Tok   Action & Symbolic Solution                     Out Tok
T1      Runs SymPy sp.simplify(sp.prod(...))              570                    ◦
                                                              Pairs sin(180 − θ) = sin θ into                      471
        → returns unreduced radian product.                   (sin 20◦ sin 40◦ sin 60◦ sin 80◦ )2 , applies
                                                               1                      3 2       9
                                                               4
                                                                 sin(3θ) identity → ( 16 ) = 256     → Pass.
T2      Emits prose without code block → no output.       166                (Episode finished at Turn 1)
T3      Runs Python float product (0.03515625) and        696
        checks Fraction(3,16)**2 = 9/256.
T4      Writes full multi-paragraph prose proof and     1,064
                      9
        final answer 256  → Pass.
Total   1,527 reasoning + 969 visible completion        2,496   325 reasoning + 146 visible completion             471




                                                         27

