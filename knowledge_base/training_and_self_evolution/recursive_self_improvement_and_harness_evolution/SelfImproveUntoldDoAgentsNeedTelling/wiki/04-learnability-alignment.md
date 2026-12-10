> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Alignment to Learnability and Generalization of Self-Improvement
**In one sentence:** Models that self-improve on their own concentrate replays on intermediate-difficulty games (20–60% win rate) without being told to, and the resulting context transfers across engines, horizons, and models — though more teacher information about the evaluation setting trades relevance against specialization.
## Key points
- Most generated games are easy but quickly discarded; games with 100% observed win rate have a low chance of being replayed, while replay rates are higher for games with below-50% observed pass rate.
- For Claude Opus-5 and GLM 5.3 in particular, most replays concentrate in games with 20–60% observed win rate, an "inverted-U" resembling learnability rewards in asymmetric self-play and unsupervised environment design.
- These task-selection statistics are less consistent across models that fail to self-improve, partly because they replay games at lower frequency.
- Context optimized under 20-turn PuzzleScript gameplays (Gameplay PS-t20) improves PuzzleScript-t20 by 20%, PuzzleScript-t30 by 9%, ARC-AGI-L1 by 21%, and MazeBench SPL by 0.15, showing transfer across engines, grid sizes, mechanics, 3D navigation, horizons, and state representations.
- Gameplay (t-30) performs best across benchmarks, even outperforming Gameplay (PS-t20) on PuzzleScript-t20; Read-Write outperforms baseline but recovers less than 50% of Gameplay teachers' gain on all benchmarks besides MazeBench, while Read-Write-Bash outperforms Read-Write but not full gameplay.
- Python gameplay recovers nearly all the performance gain of PuzzleScript gameplay in 3 out of 4 cases, so PuzzleScript-awareness is not strictly necessary for transferable context.
- Richer teacher information (detailed PuzzleScript-Narrow summaries via prompt; richer toolsets/constraints via tools) initially improves both approximation and transfer, but at the extreme — highest token counts, or t20-specific token/turn budgets — held-out transfer plateaus or falls while in-setting performance keeps improving.
---
## Alignment to learnability
**Covers:** Alignment to learnability subsection + Figure 7

As a complementary view of teacher behavior, models that effectively self-improve allocate effort to tasks similarly: the majority of generated games are easy but quickly discarded. Games with a 100% observed win rate have a low chance of being replayed; replay rates are higher for games with a lower observed pass rate (below 50%). Particularly for Claude Opus-5 and GLM 5.3, most replays concentrate in games with a 20–60% observed win rate. Full gameplay timelines for each game are in Appendix D.7.

> "Some agents demonstrate an "inverted-U" that resembles the learnability task rewards used in asymmetric self-play and unsupervised environment design to encourage intermediate-difficulty generated tasks [Huang et al., 2026, Rutherford et al., 2024]."

Learnability-based task selection is rooted in the "Zone of Proximal Development" concept in developmental psychology [Vygotsky, 1978, Wang et al., 2022a]. Finding: self-improving LLM agents prefer similar task selection without being steered to do so.

## When does self-organized self-improvement generalize?
**Covers:** Section 5 intro (Figure 11) — transfer across environments, information regimes, and models

Section 4.1 established that capable models self-improve with minimal guidance on PuzzleScript-t20; using Claude Opus-5, generalization is evaluated from three perspectives: transfer across environments, under different information regimes, and across models.

Figure 11: generalization with progressively richer information via context and toolsets. Left: teacher sessions using Python Gameplay with increasingly detailed descriptions of PuzzleScript-Narrow games — performance initially improves on same games and ARC-AGI-3 transfer, but at higher detail transfer plateaus. Right: ablating teacher toolset and Gameplay constraints — performance initially improves on both PuzzleScript-t20 and PuzzleScript-t30 with richer toolsets, but declines on PuzzleScript-t30 after adding t20-specific token and turn budgets. Error bars show ±1 SD over three independent teacher seeds.

## Self-learned artifacts transfer across environments
**Covers:** Section 5.1 (Figures 9–10)

Learned context transfers to increasingly different environments: at context update k a fresh player session with ck is evaluated on held-out benchmarks. Context optimized under Gameplay (PS-t20) improves PuzzleScript-t20 by 20%, PuzzleScript-t30 by 9%, ARC-AGI-L1 by 21%, and MazeBench SPL by 0.15.

Three comparisons at matched teacher budgets, three independent teacher sessions each: (1) Read/Write tools only, (2) Read-Write-Bash, (3) Gameplay tool constrained to 30-turn PuzzleScript games. Gameplay (t-30) performs best across benchmarks, even outperforming Gameplay (PS-t20) on PuzzleScript-t20. Read-Write outperforms baseline — some gain stems from self-reflection on prior knowledge — but on all benchmarks besides MazeBench recovers less than 50% of Gameplay teachers' gain, indicating benefit from generated experience. Read-Write-Bash outperforms Read-Write but not separate gameplay; notably, in one Read-Write-Bash session the teacher still writes and runs game simulators in the sandbox despite no mention of gameplay in its prompt (Appendix E), so for a strong teacher with Bash an explicit Gameplay tool may be unnecessary.

Figure 10: PuzzleScript-specific gameplay is not essential for transfer — Python-Gameplay vs PuzzleScript-Gameplay tool with and without imposed token budgets; Python gameplay recovers nearly all PuzzleScript gameplay's gain in 3 out of 4 cases.

## Teacher information shapes generalization
**Covers:** Section 5.2 (Figure 11, Appendices C.2–C.3)

No external tasks or validation feedback are provided, but evaluation-setting information leaks via teacher context and tools. Two regimes: semantic information via prompt, mechanic information via tools.

| Regime | Setup | Result |
|---|---|---|
| Information via context | Python Gameplay tool (prompt is only semantic source); increasingly detailed generated summaries of PuzzleScript-Narrow (nine Sokoban-style games); evaluate approximation (PuzzleScript-Narrow) vs generalization (ARC-AGI-3) | Richer context initially improves both as teacher steers toward 2D grid games; at highest token counts Narrow improves while ARC-AGI-3 plateaus and slightly declines |
| Information via tools | Ablate teacher awareness of PuzzleScript-t20 token/turn budgets; approximation (PuzzleScript-t20) vs generalization (PuzzleScript-t30) | Performance rises as mutually relevant tools/constraints are added (e.g., PuzzleScript Gameplay tool with teacher-selected budgets); imposing t20-matching turn/token budgets improves t20 while t30 transfer falls |

> "Increased awareness of the evaluation setting biases the teacher towards generating relevant experience, but can also encourage task-specific specialization."

## Self-learned artifacts transfer between models
**Covers:** Section 5.3 + Table 1

Cross-model test on PuzzleScript-t20 using final self-optimized context from GPT 6-Astra vs Claude Opus-5: learned text transfers in both directions despite GPT 6-Astra's higher baseline.

| Player | Text artifact source | Win rate (%) |
|---|---|---|
| Opus 5 | None | 25.4 ± 3.6 |
| Opus 5 | GPT-6 Astra | 47.5 ± 4.5 |
| GPT-6 Astra | None | 67.1 ± 3.8 |
| GPT-6 Astra | Opus 5 | 72.1 ± 4.0 |

Mean ± std over three seeds.

## Related work: asymmetric self-play (opening)
**Covers:** Section 6 opening + asymmetric self-play paragraph

Extended related work is in Appendix A; methods are categorized by which learning components remain externally specified, how learning takes place, and scope of generalization. In asymmetric self-play a teacher generates challenging problems for a student, yielding an emergent adaptive curriculum [Sukhbaatar et al., 2018], with success in post-training reasoning LLMs; the teacher self-generates experience by synthesizing problems while learning proceeds in weight-space, but optimization procedure (update schedules, teacher rewards, batch task counts) remains externally specified. Such methods can suffer diversity/performance collapse [Chae et al., 2025], motivating judges [Bailey et al., 2026], real-data hard-question goalposts [Jana et al., 2026], or rewarding the teacher on external hard-problem student improvement [Sundaram et al., 2026]; recent work has the teacher generate interactive environments rather than QA tasks [Liu et al., 2026] but retains externally specified optimization and task selection.
