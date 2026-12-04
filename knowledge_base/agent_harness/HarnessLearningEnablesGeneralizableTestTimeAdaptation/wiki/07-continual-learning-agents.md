[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Continual Learning Agents
**In one sentence:** Continual-learning agents must retain useful experience while acquiring new skills via parametric memory (generative replay, self-distillation, weight regularization with merged LoRA) or program-level skills and world models (Voyager, WorldCoder, Schema), which harness learning complements by revising the program organizing model calls and tool use with model parameters fixed at test time — evaluated here with the Appendix B Reasoning Gym protocol (25 development / 75 held-out instances per family, 8 single-step proposals, 5 multistep rounds), SFT corpus, and single-step RL context pool.
## Key points
- Continual-learning agents are evaluated by AgentOdyssey through procedurally generated, long-horizon text games with diagnostics for exploration, world knowledge, and episodic memory (Zhang et al., 2026c).
- For parametric memory, Zhang et al. (2026d) compose generative replay, self-distillation, and weight regularization with merged LoRA to improve retention across sequential fine-tuning tasks.
- At the program level, Voyager accumulates reusable executable skills (Wang et al., 2023), while WorldCoder and Schema construct and revise executable world models from interaction feedback to support planning (Tang et al., 2024; Zeng et al., 2026).
- Harness learning complements these directions by learning how to revise the program that organizes model calls and tool use, with model parameters fixed at test time.
- Evaluation uses disjoint development (25 per family, used for feedback and harness selection) and held-out (75 per family, hidden from the proposer) sets, with canonical and format-varied questions.
- Single-step evaluation samples 8 independent revisions of the seed harness from a fixed report; multistep evaluation runs 5 revision rounds with 1 proposal per round, retaining the best harness so far only if its development score improves (Eq. 7), with max 3 generation attempts per proposal and 32,768 response tokens per attempt.
- Over all 26 unseen families, mean scores are 0.282 for Base, 0.415 for SFT, 0.528 for Single-step RL, and 0.501 for the teacher; main figures exclude five families both 4B proposers and teacher find hard (knight_swap, letter_jumble, modulo_grid, sokoban, ab, marked †).
- SFT uses 432 retained first-round teacher revisions (Qwen3.6-35B-A3B) with entry threshold J(h′; Qdev) ≥ max{J(h0; Qdev) + 0.08, 0.40}, of which 207/432 (48%) are interpreter loops under the structural audit; LoRA rank 32 / scaling 32, lr 1e-4 cosine with 10% warmup, ~2.9 epochs; single-step RL uses a fixed 640-context pool (440 seed-parent, 200 stronger-parent) over tower_of_hanoi (200), codeio (200), rotten_oranges (100), simple_geometry (100), maze (40).
---
## Continual learning agents
**Covers:** Related-work paragraph (continual learning agents)

Continual learning agents "must acquire knowledge and skills from ongoing interaction while retaining useful experience." AgentOdyssey "evaluates these abilities through procedurally generated, long-horizon text games, with diagnostics for exploration, world knowledge, and episodic memory (Zhang et al., 2026c)."

> "Methods address this challenge at both the parameter and program levels. For parametric memory, Zhang et al. (2026d) show that composing generative replay, self-distillation, and weight regularization with merged LoRA improves retention across sequential fine-tuning tasks. At the program level, Voyager accumulates reusable executable skills (Wang et al., 2023), while WorldCoder and Schema construct and revise executable world models from interaction feedback to support planning (Tang et al., 2024; Zeng et al., 2026). Harness learning complements these directions by learning how to revise the program that organizes model calls and tool use, with model parameters fixed at test time."

## B Reasoning Gym Training and Evaluation — B.1 Evaluation protocol
**Covers:** Appendix B / B.1 (revision on training and unseen families; single-step vs multistep; scoring; unseen-family exclusions; baselines)

"We evaluate revision on training and unseen families, with canonical and format-varied questions (Table 3). Each family has disjoint development and held-out sets. We use development instances for feedback and harness selection, and held-out instances, which remain hidden from the proposer, measure performance."

| Setting | Value |
|---|---|
| Development instances | 25 |
| Held-out instances | 75 |
| Independent proposals, single-step | 8 |
| Revision rounds, multistep | 5 |
| Proposals per revision round | 1 |
| Maximum generation attempts per proposal | 3 |
| Response budget per attempt (tokens) | 32,768 |

Multistep retention rule (Eq. 7): at round t, input xt contains the task description, the retained harness h⋆_{t−1}, and its report on Qdev; applying edit yt ∼ πθ(· | xt) produces candidate h′_t, retained only if development score improves:

> "h⋆_t = h′_t, if J(h′_t; Qdev) > J(h⋆_{t−1}; Qdev), h⋆_{t−1} otherwise. (7)"

Protocol details:
- "Methods share the seed harness and initial report within each comparison. Each subsequent round uses fresh feedback from the retained harness, whose held-out score we measure after every round."
- "We score every proposal, including zero-scoring harnesses, and exclude the seed from proposal counts. Edits are parsed only from the final answer, and a rejected edit receives error feedback and may be retried within the attempt budget. Failed edits and declared no-change proposals retain the parent score."
- "For single-step revision we report mean and best-of-eight held-out scores, and for multistep revision the score of the development-selected harness (Tables 9 and 13)."
- "Single-step figures include the seed baseline. Multistep curves plot retained-harness scores (Eq. (7)), and the multistep columns of Table 16 report the best proposal over rounds; the two scores differ by at most 0.002 in any family mean."
- "Aggregate uncertainty is one standard error across families, computed after averaging repeated runs within each family, and per-family shading gives the range across runs."

Unseen families: "Unseen families exclude all SFT and RL families." "The main figures exclude five unseen families that both the 4B proposers and the teacher find hard to address with an algorithmic harness: knight_swap, letter_jumble, modulo_grid, sokoban, and ab (marked †)." "Over all 26 unseen families, mean scores are 0.282 for Base, 0.415 for SFT, 0.528 for Single-step RL, and 0.501 for the teacher."

Baselines: "The seed harness calls the solver once and extracts its answer. The fixed tool-loop baseline supplies Python execution for up to five turns and is shared across families. The teacher uses the same revision and scoring protocol and the same feedback reports."

Scope caveat (verbatim):

> "Single-step and multistep evaluation differ in proposal budget and prompting. Independent proposals use a branch instruction and regenerate the seed report. Sequential revisions share a fixed initial report and then use feedback from retained harnesses. Our comparisons of successive and independent revision do not isolate the contribution of feedback, because the protocols also differ in parent harness and candidate selection."

Composition audit: "Composition experiments compare standard prompts with prompts augmented by a helper-tool directive (Appendix E.3). Structural composition means that a harness integrates helpers into the solver's tool loop, and functional composition additionally requires a helper to contribute to the answer."

## B.2 SFT corpus and training
**Covers:** Appendix B.2 (families in Table 4; collection; acceptance screens; LoRA training; limitations)

"SFT uses first-round teacher revisions on the task families in Table 4, keeping those that improve seed performance and pass execution checks."

| Phase | Families |
|---|---|
| SFT | advanced_geometry, binary_alternation, bitwise_arithmetic, boxnet, calendar_arithmetic, color_cube_rotation, count_bits, countdown, dice, fraction_simplification, jugs, knights_knaves, largest_island, maze, mini_sudoku, prime_factorization, products, simple_equations, syllogism, tower_of_hanoi, tsumego |
| RL | codeio, maze, rotten_oranges, simple_geometry, tower_of_hanoi |

Collection:
- "Each collection context gives the teacher the seed's development score, outcome counts, and failed questions with trace excerpts, and the teacher independently revises a Python harness that exposes solve(model, question)."
- "Each collection run samples eight first-round teacher proposals and retains one to six of them."
- "Under the structural audit taxonomy (Appendix C.4), 207 of the 432 examples (48%) are interpreter loops."
- "Some collection runs add a directive asking the teacher to give the solver a Python execution tool; SFT training prompts omit this directive."

Acceptance: "To enter the corpus, a candidate must satisfy J(h′; Qdev) ≥ max{J(h0; Qdev) + 0.08, 0.40} and pass screens for answer echoing, duplicate code, and output-interface violations." "Claude Opus 5 reviewers re-execute surviving candidates on development, held-out, and format-varied questions and inspect them for oracle access, memorization, and grader exploitation." "No held-out question text enters the corpus."

| Setting | Value |
|---|---|
| Teacher | Qwen3.6-35B-A3B |
| Development instances per context | 25 (16 generated for largest_island and tsumego) |
| Failed examples in the report | Up to 8, with question text and trace excerpts |
| Teacher proposals per context | 8 |
| Retained examples | 432 |
| Adapter | LoRA, rank 32 and scaling parameter 32 |
| Target modules | All attention and MLP projections, including gated-delta-net projections |
| Context length | 32,768 tokens |
| Learning rate and schedule | 1e-4, cosine decay, 10% warmup |
| Batch size and accumulation | 1 example, 4 accumulation steps |
| Duration selection | Median best epoch from 4-fold cross-validation with disjoint families |
| Final training duration | Approximately 2.9 epochs |

Limitations (verbatim):

> "Our Reasoning Gym SFT corpus contains only first-round revisions from a single teacher and is concentrated in interpreter loops and direct algorithmic solutions. Some collection runs also use explicit directives to encourage tool use. This supervision may limit the range of revision strategies learned during SFT, particularly for improving harnesses over successive rounds."

## B.3 Single-step RL (partial in chunk)
**Covers:** Appendix B.3 opening (fixed context pool; Table 6)

"Single-step RL uses a fixed pool of contexts pairing a task family, parent harness, and execution report. Feedback and reward instances share a family and use disjoint seeds."

| Family | Seed parent | Stronger parent | Total |
|---|---|---|---|
| tower_of_hanoi | 100 | 100 | 200 |
| codeio | 100 | 100 | 200 |
| rotten_oranges | 100 | 0 | 100 |
| simple_geometry | 100 | 0 | 100 |
| maze | 40 | 0 | 40 |
| Total | 440 | 200 | 640 |
