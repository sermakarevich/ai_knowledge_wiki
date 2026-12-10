[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Conclusion and Future Work
**In one sentence:** The paper concludes that exploration contraction limits CoT reasoning, that multi-agent orchestration mitigates it but current open-weight LLMs orchestrate poorly, and that LOrE (synthetic midtraining + multi-turn RL) teaches effective orchestration with gains past 1M test-time tokens — while recovery from failed exploration and RL credit assignment remain open problems.
## Key points
- Exploration contraction — LLMs devoting progressively less CoT reasoning to new directions as reasoning progresses — occurs even in incorrect trajectories where new approaches may be necessary.
- Existing reasoning harnesses do not resolve contraction because they still rely on individual CoTs to implicitly explore and discover new directions.
- Multi-agent orchestration reduces contraction by (1) separating direction selection from execution with explicit "jumps" across calls, (2) exploring multiple directions in parallel, and (3) accumulating compact summaries rather than full traces to slow context growth.
- Existing open-weight LLMs are poor orchestrators of exploration, and this ability does not reliably improve with scale.
- LOrE combines synthetic midtraining with multi-turn RL to teach orchestration across complementary directions; 9B and 27B models improve on CS, mathematics, and natural-science benchmarks with gains continuing beyond 1M tokens of test-time compute.
- A key limitation: learned orchestration delays but does not eliminate contraction — individual trajectories still plateau on problems the same policy can solve from a fresh start, and pass@k sampling over complete LOrE trajectories still shows large headroom.
- As exploration deepens, the orchestrator struggles to abandon unsound approaches even when explicitly told the approach is unsound, motivating training for recovery (revisiting assumptions, larger transitions between approaches).
- RL for such multi-agent systems faces a credit-assignment problem because directions overlap and problems lack natural independent decomposition; outcome-only rewards sidestep it but require substantial sampling compute and learn slower than standard reasoning RL.
---
## Exploration contraction and orchestration
**Covers:** Section 7, summary of findings

The paper characterizes and studies "exploration contraction, the tendency for LLMs to devote progressively less of their CoT reasoning to exploring new directions as reasoning progresses." It shows contraction occurs "even in incorrect trajectories, where exploring qualitatively different approaches may be necessary for further progress," and that "existing reasoning harnesses do not resolve it, as they still rely on individual CoTs to implicitly explore and discover new directions."

Multi-agent orchestration offers a way to reduce contraction by:

1. "separating the decision of which directions to explore from their execution, which allows the orchestrator to reason explicitly about directions and 'jump' between them across model calls;"
2. "enabling multiple directions to be explored in parallel; and"
3. "accumulating only compact summaries of execution findings rather than full reasoning traces," which "slows the growth of context that drives contraction."

However, "existing open-weight LLMs are poor orchestrators of exploration, and ... this ability does not reliably improve with scale."

## LOrE: result summary
**Covers:** Section 7, LOrE recap

> "To address this, we introduced **`LOrE`**, which combines synthetic midtraining with multi-turn RL to teach the orchestrator to orchestrate exploration across complementary directions."

Reported outcomes in the chunk:

| Claim | Detail from chunk |
|---|---|
| Model sizes | 9B and 27B models |
| Benchmark coverage | Challenging benchmarks across computer science, mathematics, and the natural sciences |
| Test-time scaling | Gains continuing beyond 1M tokens of test-time compute |
| Source of benefit | Explicitly exploring diverse directions through orchestration provides benefits beyond additional scaling of sequential/parallel compute |

## Future work: recovery from unsuccessful exploration
**Covers:** Section 7, future-work direction 1 (builds on Section 6 / Section 6.1)

The chunk states: "learned orchestration delays exploration contraction, but individual trajectories still plateau on problems that the same policy can solve from a fresh start." Although "LOrE explores the search space far more effectively than standard CoT (by benefitting from the sampling of parallel directions, as we show in Section 6.1), the substantial gains from pass@k sampling over complete LOrE trajectories suggest that there exists considerable room for improvement."

The specific failure mode: "as exploration deepens, the orchestrator struggles to abandon unsound approaches and pursue new alternatives, even when explicitly told that its current approach is unsound."

Proposed research directions:

- Training the orchestrator explicitly for recovery from unsuccessful exploration, "including learning when to revisit earlier assumptions and when to make larger transitions between approaches."
- Open question: "it remains unclear whether repeatedly alternating between synthetic midtraining and multi-turn RL is the right way to achieve this."
- Alternatives posed: "Can we automate this process, or develop methods that avoid eventual contraction altogether?"
- "One promising direction is adaptive context management for the orchestrator that preserves useful findings while reducing commitment to unproductive directions."

## Future work: RL training and credit assignment
**Covers:** Section 7, future-work direction 2

> "Our problems do not admit a natural decomposition into independent parallel subtasks, and exploration directions often overlap, which complicates credit assignment: how should rewards be attributed to individual directions according to their contributions to eventual success?"

The chunk reports that "relying on outcome rewards alone sidesteps this question, but in our experience requires substantial sampling compute and yields slower learning than standard reasoning RL."

This motivates "developing training mechanisms that help models understand how their proposed directions contribute to downstream progress and to anticipate the consequences of their exploration decisions."
