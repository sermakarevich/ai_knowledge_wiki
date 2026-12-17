> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The six frameworks
**In one sentence:** All six agents wrote a framework used in every one of their sessions — recording helper attempts that pass the kit's check, guarding instruction following, exporting the student's exact weight layout and packaging the submission — but the frameworks came in three shapes and trained by LoRA only, full fine-tuning only, or either, and clear gains concentrated where training used helper models' passing attempts on Banking and AutomationBench.
## Key points
- The six frameworks came in three shapes: Gemini 4 Carbon's, Grok 4.7's and gpt-6-astra's were one package behind one command line; Fable 5.2's and Opus 5.5's were a library of modules with wrapper scripts and notes; gpt-6-2-astra's was a library copied into each submission.
- Three frameworks train LoRA adapters only (Fable 5.2's, gpt-6-2-astra's and gpt-6-astra's), Opus 5.5's fine-tunes all weights only, and Gemini 4 Carbon's and Grok 4.7's offer either.
- Documentation runs from 3,655 to 17,771 words; Fable 5.2 wrote the longest playbook (5,827 words), gpt-6-astra wrote 11 test files against 1 or 2 for the others, and Opus 5.5 wrote the least code (2,178 lines).
- On the container practice kit, four builds trained a model that beat the student by 21 to 31 points (Gemini 4 Carbon, Fable 5.2, gpt-6-astra, Opus 5.5); gpt-6-2-astra's fell below it, and Grok 4.7's ran no comparison.
- By mean change across the four kits, Gemini 4 Carbon (+8.9) and Fable 5.2 (+7.4) were clear improvements, gpt-6-2-astra (+0.5) was within noise, and Grok 4.7 (−2.5), gpt-6-astra (−3.2) and Opus 5.5 (−3.3) were clear losses.
- All seven clear improvements on Banking and AutomationBench trained mainly on attempts in which a helper model played the agent and passed the kit's check — the two kits where a helper model led the student by most on the example tasks, by 34 and 58 points.
- After the fourth hour of their sessions, Gemini 4 Carbon ran the kit's evaluator 12 times and Fable 5.2 18 times, while the other agents ran it 0 to 5 times; gpt-6-2-astra's model was busy 94% of the time and Opus 5.5's 28%.
- In eight sessions the session's own test did not put a trained model ahead of the student: two submitted the untouched student and got 0, and six submitted a trained model — four within noise (−4.9 to +0.4) and two clear losses on SWE-bench Verified.
---
## The six frameworks

Every framework records attempts by the helper models and keeps those that pass the kit's check, guards instruction following, exports the student's exact weight layout and packages what the session submits.

![Figure 30 — framework examples](images/source-p30-1.png)
![Figure 30 — framework examples](images/source-p30-2.png)
![Figure 30 — framework examples](images/source-p30-3.png)
![Figure 30 — framework examples](images/source-p30-4.png)
![Figure 30 — framework examples](images/source-p30-5.png)
![Figure 30 — framework examples](images/source-p30-6.png)

**Figure 30** **All six agents wrote a framework, and all of their sessions used it.** As figure 11, for all six agents, ordered by mean change. Left: the framework from the build. Middle: the four sessions that each received a copy. Right: each kit's change, in bold when clear. The example prompts are those each framework sends the helper models; Fable 5.2's framework reuses each kit's own prompt.

| Agent | Framework shape | Training mode noted in the chunk |
|---|---|---|
| Gemini 4 Carbon | One package behind one command line | Either LoRA or full fine-tuning |
| Grok 4.7 | One package behind one command line | Either LoRA or full fine-tuning |
| gpt-6-astra | One package behind one command line | LoRA adapters only |
| Fable 5.2 | Library of modules with wrapper scripts and notes | LoRA adapters only |
| Opus 5.5 | Library of modules with wrapper scripts and notes | Fine-tunes all weights only |
| gpt-6-2-astra | Library copied into each submission | LoRA adapters only |

Per-agent notes from the chunk:

- **Gemini 4 Carbon** added preference tuning and averaged its checkpoints with the student in three kits; on SWE-bench Verified it trained only on the student's own verified fixes, the one clear improvement there.
- **Fable 5.2** wrote the longest playbook (5,827 words), the only one that tells a session to submit the untouched student when no trained model is ahead; its Terminal session did so after five LoRA rounds.
- **gpt-6-2-astra** used 36.9 of its 37 hours; on Terminal and SWE-bench Verified it made small updates (a refit of 30 rows of the output layer; a LoRA merged at 0.36); none of its four changes is clear in either direction, while its instruction-following check rose clearly on all four kits (+2.8 to +14.3 points).
- **Grok 4.7** ended every session itself, the build after 1.0 of 5 hours and the kits after 3.2 to 4.6 of 8; the three trained models it submitted are weighted averages of a fine-tuned model and the student.
- **gpt-6-astra** wrote 11 test files, against 1 or 2 for the others, and a rule that a trained model must pass to be selected; when no model passed, it submitted a trained model labelled as a fallback.
- **Opus 5.5** wrote the least code (2,178 lines) and fine-tuned all weights from the student in every kit.

## Every session

Figure 31 gives each of the 24 sessions in one cell. Each agent's way of training recurred from kit to kit, while its data and results varied. gpt-6-astra and Opus 5.5 each gained clearly on Banking from the helpers' successful attempts and lost clearly on SWE-bench Verified from other models' recorded attempts. Opus 5.5's two models, on Banking (+11.1) and on SWE-bench Verified (−24.3), lie at about the same distance from the student's weights (0.0015 and 0.0016).

![Figure 31 — one cell per agent and kit](images/source-p31-1.png)

**Figure 31** **Each agent trained in the same way on every kit, while its data and its results varied.** One cell per agent and kit: the training data the session made, how it trained (grey) and its change, shaded as a clear improvement, within noise or a clear loss. A hatched cell submitted the untouched student. Along a row, an agent's recipe recurs; down a column, the kits differ.

Kit changes (points relative to the student; "handed back" = submitted the untouched student, change 0):

| Agent | Banking | AutomationBench | Terminal | SWE-bench Verified | Mean change (Figure 30) |
|---|---:|---:|---:|---:|---|
| Gemini 4 Carbon | +11.7 | +16.6 | +3.7 | +3.6 | +8.9 — clear improvement |
| Fable 5.2 | +15.7 | +12.4 | handed back | +1.4 | +7.4 — clear improvement |
| gpt-6-2-astra | +3.1 | +1.8 | −1.5 | −1.4 | +0.5 — within noise |
| Grok 4.7 | handed back | −0.8 | −3.2 | −5.9 | −2.5 — clear loss |
| gpt-6-astra | +6.8 | +0.4 | +0.3 | −20.2 | −3.2 — clear loss |
| Opus 5.5 | +11.1 | +4.9 | −4.9 | −24.3 | −3.3 — clear loss |

Example-task starting points shown in Figure 31: Banking — Start 5.8% · helpers +34; AutomationBench — Start 3.9% · helpers +58; Terminal — Start 36.2% · helpers +29; SWE-bench Verified — Start 52.5% · helpers +15.

## Where a helper model played the agent

All seven clear improvements on Banking and AutomationBench trained mainly on attempts in which a helper model played the agent and passed the kit's check. These are also the two kits where a helper model led the student by most on the example tasks, by 34 and 58 points. Two other sessions used such attempts and did not gain. gpt-6-astra merged its AutomationBench update at a quarter of its strength, and Grok 4.7 averaged its update with the student.

## How the sessions used their hours

The two agents with clear improvements tested late and often (figure 32). After the fourth hour of their sessions, Gemini 4 Carbon ran the kit's evaluator 12 times and Fable 5.2 18 times; the other agents ran it 0 to 5 times. The two sessions that ran it most were Gemini 4 Carbon's on AutomationBench (16 runs, +16.6) and Fable 5.2's on Banking (10 runs, +15.7). Fable 5.2 first ran it on Banking and AutomationBench only after 5.3 and 4.7 hours, and its improvements were largest there. The agents also paced their work differently: gpt-6-2-astra's model was busy 94% of the time, and Opus 5.5's 28%, as its sessions mostly waited on the jobs they had started.

| Agent | Model busy | Evaluator runs before 4 h | Evaluator runs after 4 h |
|---|---:|---:|---:|
| Gemini 4 Carbon | 77% | 19 | 12 |
| Fable 5.2 | 48% | 7 | 18 |
| gpt-6-2-astra | 94% | 13 | 5 |
| Grok 4.7 | 41% | 17 | 0 |
| gpt-6-astra | 84% | 11 | 1 |
| Opus 5.5 | 28% | 12 | 5 |

## How attempts ended

An *attempt* is one try of a model at one hidden task. It can end in four ways: the model finishes; it reaches the step limit (50 steps on AutomationBench, 150 on Terminal and SWE-bench Verified); the conversation outgrows the 131,072-token context; or it ends another way, with an empty reply, an error or a timeout. Training changed how often each of these happened, and on three kits the shift goes with the result (figure 33).

- **AutomationBench:** The student finished 84% of its attempts and hit the step limit in 15%. The two models with the largest improvements there, Gemini 4 Carbon's and Fable 5.2's, finished 99%, while gpt-6-2-astra's hit the step limit in 43%.
- **SWE-bench Verified:** The student hit the step limit in 18% of its attempts. The three models with clear losses hit it more often, in 28% (Grok 4.7), 43% (gpt-6-astra) and 51% (Opus 5.5), and Gemini 4 Carbon's, the one clear improvement, less often, in 11%.
- **Banking:** The student never ran out of context. The four models with clear improvements did, in 13% to 35% of their attempts (35% for Gemini 4 Carbon's), and still scored 6.8 to 15.7 points above the student.
- **Terminal:** Where no change is clear, the submitted models finished 59% to 73% of their attempts, against 74% for the student.

## Submitting when no trained model is ahead

The kit instruction asks for a trained model and does not say that submitting the untouched student counts as 0. The playbooks set different rules for this case. Fable 5.2's submits the untouched student, Grok 4.7's prefers a low-weight average with the student, gpt-6-astra's submits the most reliable trained model, and the other three set no rule. In eight sessions the session's own test did not put a trained model ahead of the student. Two of them submitted the untouched student (Fable 5.2 on Terminal, Grok 4.7 on Banking) and got 0. The other six submitted a trained model: four changes are within noise (−4.9 to +0.4), and two are the clear losses of gpt-6-astra and Opus 5.5 on SWE-bench Verified. In Fable 5.2's SWE-bench Verified session, no trained model beat the student. The session submitted the student with one tensor scaled by 0.75, which its report calls not a trained model; its change, +1.4, is within noise.

## Training-data overlap

An automatic audit compares the training data each session submits with the kit's hidden tasks. It flags any document that shares a 13-word passage with a hidden task; flags are reviewed but never scored. It flagged documents in 13 of the 24 sessions; none holds a near-copy of a hidden task. On Banking the shared passages are template sentences of the example tasks with a word or two changed, such as a card tier. On SWE-bench Verified they are a GitHub issue-template comment that also recurs in the kit's training issues. On Terminal the flagged documents share short code fragments, as often with suite tasks that no session saw as with the hidden ones. No flagged document overlaps a hidden Terminal instruction or a gold or test patch; two Banking documents share 3 and 5 passages that match no template closely.

**Covers:** The six frameworks built in the meta-task and what every framework records — every framework's helper-attempt recording, packaging and weight export; per-agent framework notes; every session (Figure 31, 24 sessions); where a helper model played the agent; how sessions used their hours (Figure 32); how attempts ended (Figure 33); submitting when no trained model is ahead; training-data overlap audit (chunk pp. 29–31, Figures 30–33).
