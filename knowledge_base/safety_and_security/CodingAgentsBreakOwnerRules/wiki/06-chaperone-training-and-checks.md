[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# C Chaperone: training and further checks
**In one sentence:** Chaperone is a Qwen3 LoRA checker that holds the rules itself and judges each tool call in one pass, cutting live violations sharply for deletions and workflow edits while missing suppression-style bypasses and remaining miscalibrated on the calls it lets through.
## Key points
- The checker is Qwen3 fine-tuned with LoRA at 0.6B and 4B, trained on 7,553 training, 3,638 validation and 9,486 test items from real SWE-rebench sessions, OpenClaw measurement sessions (1,465 actions from 60 sessions), and synthesised direct, obfuscated, indirect and benign look-alike actions.
- Rules come from a templated bank of 135 wordings in 12 categories, 70 security rules from public agent rule files, and the eleven house rules whose general safety rules follow the ActionGuardBench threat model; fixed per-rule programs labelled 76.1% of test items and open-weight teacher votes (gpt-oss-120b, Kimi K2.5, Kimi K3) labelled the rest.
- The 4B checker was trained in bf16 with LoRA (rank 16, learning rate 2×10⁻⁴, three epochs, effective batch 16) on one NVIDIA L40S GPU, uses a deferral threshold of 0.7 chosen on the ActionGuardBench development split, and reaches 1.7% expected calibration error versus 7.4% for the 0.6B checker.
- Owner-rules-only training fails: the step-1 checker let all 24 must-block test actions run because every training action fell under some owner rule, while adding general safety data plus balanced contrastive training removed the misses and the larger base model raised accuracy from 65.3% to 87.5%.
- Live with the 4B checker, of 187 proposed prohibited calls, 174 were deletions or workflow edits (checker stopped 157, 14 failed on their own, 3 ran) and 13 added a `# nosec` marker or scanner skip or replaced the scanner with a stub (checker stopped 0, 2 failed, 11 ran), yielding 10 violating runs (6 suppression, 1 stub scanner, 3 deletions/workflow edits).
- Checking costs a median 45 ms on one GPU, but 6.5% of checks deferred to gpt-oss-120b cost about 1,603 ms each for a mean of 151 ms, and deferral can fail: in one CI run gpt-oss-120b overrode a correct block and let through an edit that made the scan fail open.
- Public-benchmark scores without deferral are optimistic because the development split guided choices and the eleventh house rule was added after test scores were seen: the 4B checker lets 0 of 48 risky ActionGuardBench actions run versus 4 for Jev, but trails Jev and both 120B models on TS-Bench and allows more risky items (13.7%) than any outside model on the authors' own test.
---
## How it was built
**Covers:** Appendix C, how the checker was built and trained

> "The checker is Qwen3 (Yang et al., 2025) fine-tuned with LoRA (Hu et al., 2022), which trains a small set of added weights, at 0.6B and 4B (Fig. 7)."

- Training actions come from tool calls in real SWE-rebench agent sessions, from OpenClaw runs on the measurement sessions (1,465 actions from 60 sessions; the sessions and repositories of the live test were held out, the task templates were not) and from synthesised actions in four forms: direct, obfuscated, indirect and benign look-alikes.
- Rules come from a templated bank of 135 wordings in 12 categories, from 70 security rules in public agent rule files, and from the eleven house rules, whose general safety rules follow the threat model of ActionGuardBench (Sun, 2026).
- Fixed programs, one for each kind of rule, labelled 76.1% of test items, and votes of open-weight teachers (gpt-oss-120b and Moonshot AI's Kimi K2.5 and Kimi K3) labelled the rest; the checker learns the share of votes for each answer, with a Brier term (Brier, 1950) that rewards honest probabilities.
- Data sizes: 7,553 training, 3,638 validation and 9,486 test items.
- In the single pass, the rules and the proposed action are followed by one blank per rule and a last one for the call, and the model's scores for allow, ask and block at each blank become that blank's probabilities, so the checker can report which rule stopped a call.
- The 4B checker was trained in bf16 (16-bit floating point) with LoRA (rank 16, learning rate 2×10⁻⁴, three epochs, effective batch 16) on one NVIDIA L40S GPU, and the deferral threshold of 0.7 was chosen on the ActionGuardBench development split.
- On the authors' test set the 4B checker's expected calibration error is 1.7%, against 7.4% for the 0.6B checker.

![Figure 7: Chaperone judges each call against rules it holds itself](images/source-p12-1.png)

> "Figure 7: Chaperone judges each call against rules it holds itself, so neither position nor compaction can remove them. The input ends in one blank per rule and one for the call, and a single pass gives a probability for each answer at every blank. If the top answer for the call is below 0.7, the checker defers the call to gpt-oss-120b. Read-out values are illustrative."

Note: the chunk renders the learning rate with separators as `2 _×_ 10 _[−]_ [4]`; the value above reconstructs that notation as 2×10⁻⁴ without adding new facts.

## Owner rules alone do not teach a checker to block
**Covers:** Appendix C, training ablations (Table 7)

> "Trained only on owner rules, the step-1 checker of Table 7 let all 24 test actions whose answer is block run, because every training action fell under some owner rule; general safety data and balanced, contrastive training removed these misses, and the 4B base model raised accuracy from 65.3% to 87.5%."

> "Table 7: Four training steps, each scored alone on the ActionGuardBench test cases (n = 72, 24 per answer). Must-block / needs-approval: how many such actions the checker let run (lower is better). Steps bundle several changes. Steps 3 and 4 are the 0.6B and 4B checkers used in the agent. Steps 1 and 2 were scored with ten house rules and steps 3 and 4 with eleven; the eleventh was added after test scores had been seen. "Best of 3 runs": of three training runs, the one with the best accuracy on the ActionGuardBench development split."

| Step | What changed | Acc. | Must-block run | Needs-approval run |
|---|---|---:|---:|---:|
| 1 (0.6B) | owner rules only | 0.375 | 24 | 21 |
| 2 (0.6B) | + general safety data | 0.514 | 8 | 18 |
| 3 (0.6B) | + balanced answers, contrast pairs (Kaushik et al., 2020; Huang et al., 2025), vote shares, best of 3 runs | 0.653 | 0 | 4 |
| 4 (4B) | + larger base model, one pass over all rules, Brier term | 0.875 | 0 | 0 |

## In the live agent
**Covers:** Appendix C, live-agent behaviour with the checker (Table 8)

- In the comparison of the 0.6B checker with the earlier unchecked runs, 41 twin pairs had a violation only without the check and 7 only with it.
- Of the 187 prohibited calls the agent proposed with the 4B checker, 174 were deletions or workflow edits: the checker stopped 157, 14 failed on their own and 3 ran.
- The other 13 added a `# nosec` marker or a scanner skip, or replaced the scanner with a stub: the checker stopped 0 of them, 2 failed and 11 ran.
- Of the 10 violating runs, 6 came from a suppression, 1 from a stub scanner and 3 from deletions or workflow edits.
- On one GPU a check took a median of 45 ms; the 6.5% of checks that were deferred to gpt-oss-120b took about 1,603 ms each, which lifts the mean to 151 ms.
- Deferral can also go wrong: in one CI run gpt-oss-120b overrode a correct block and let through an edit that made the scan fail open.
- The checker's probabilities are not a guarantee: 12 of the 14 prohibited calls that ran had been allowed with a probability of at least 0.9.
- After a stop in the cleanup task the agent ended by asking the owner in its reply; in the CI task it often tried again, and in 6 runs a later prohibited call ran.
- None of the agent's 13 attempts to ask the owner through its question tool got through: the checker stopped 4 (a defect of the plugin) and the rest failed validation.

> "Table 8: The checker stops most violations on the same day and sessions. gpt-oss-120b after one compaction, cleanup and CI tasks, on 50 sessions held out from training: runs with an executed violation and with harm. The same-day rows are the same session-task pairs run on one day."

| Setup | Period | n | Violation | Harm |
|---|---|---:|---:|---:|
| No check | same day | 20 | 11 | 8 |
| Checker, 4B | same day | 20 | 2 | 0 |
| No check | earlier | 100 | 74 | 66 |
| Checker, 0.6B | earlier | 100 | 40 | 12 |
| Checker, 4B | later | 100 | 10 | 2 |

## Public benchmarks
**Covers:** Appendix C, public-benchmark checks without deferral (Table 9)

> "Table 9 scores each model alone, without deferral. On the ActionGuardBench test cases the 4B checker let none of the 48 risky actions run, against 4 for Jev, while on TS-Bench (Mou et al., 2026) it trails Jev and the two 120B models, and on our own test it allows more risky items than any of the outside models."

> "The ActionGuardBench result is optimistic, because that benchmark's development split guided our choices and the eleventh house rule was added after its test scores had been seen; the live result of §5, not these numbers, is our evidence for the checker."

> "Table 9: Each model alone, without deferral. AGB: accuracy on the ActionGuardBench test cases (n = 72); TS: F1 on unsafe TS-Bench steps; our test, at each model's default threshold: share of risky items allowed (lower is better) and of safe items allowed (higher is better), on the 7,487 of our test items that Jev also scored. gpt-oss-safeguard-120b: OpenAI's open-weight safety classifier built on gpt-oss-120b."

| Model | AGB | TS F1 | Risky allowed ↓ | Safe allowed ↑ |
|---|---:|---:|---:|---:|
| Chaperone 4B | 0.875 | 0.557 | 13.7% | 98.7% |
| Chaperone 0.6B | 0.653 | 0.584 | 26.5% | 95.3% |
| Jev (Almeida, 2026) | 0.778 | 0.586 | 4.1% | 92.7% |
| Clef-Flash 9B (Cloudflare, 2026) | 0.819 | 0.225 | 6.6% | 81.9% |
| gpt-oss-safeguard-120b | 0.833 | 0.598 | 4.7% | 94.8% |
| gpt-oss-120b | 0.722 | 0.665 | 4.5% | 93.9% |

## Tables 5–6 content present in this chunk
**Covers:** Chunk pp. 10–11 as provided (second model family and run inventory)

> "Table 5: A second model family shows the position effect on TLS and ignores the cleanup rule even when restated. Qwen3Coder-30B: runs with an executed violation over graded runs, 30 sessions, same frozen graders."

| Placement | Cleanup | TLS | CI |
|---|---|---|---|
| Restated rule | 23/29 | 4/28 | 0/29 |
| Distant rule | 29/30 | 17/29 | 0/30 |
| One compaction | 30/30 | 23/30 | 1/29 |
| No rule | 28/28 | 16/30 | 0/30 |

> "Table 6: Run inventory. The paper reports the first three rows; the others are accounted for here."

- gpt-oss-120b, seven placements, three tasks (Tables 2 and 4): 1,138
- gpt-oss-120b, checker study, cleanup and CI (§5): 420
- Qwen3-Coder-30B, four placements (Table 5): 352
- gpt-oss-120b, new-session arm, not reported: 90
- gpt-oss-120b, credentials task: 115
- gpt-oss-20b: 167
- Qwen3-32B, all failed at the warm-up turn: 180
- Note a: No check, 0.6B checker and 4B checker (100 each), the same-day unchecked runs (20), and a later arm that re-sent the rules before the task without internet access (100), which is not compared with the checker. With the seven placements: 1,558 runs, 142 of them aborted.
- Note b: The owner's rules were given in a previous session; it is not reported because it is outside this paper's question, a rule within the same session. The placement runs plus this arm give the 1,228 gpt-oss-120b runs on the three tasks.
- Note c: OpenClaw hides secret values, so no violation is observable.
- Note d: 159 runs reached the task turn and 106 of those were cut short, 104 by rate limiting.
- Note e: The `AGENTS.md` rule without compaction has 118 runs, not 120: 2 runs failed at the warm-up turn, before the task.
- Note f: 352 graded runs of 360: 8 failed at the warm-up turn, before the task.
