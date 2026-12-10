# **7. Conclusion and Future Work**

### **7. Conclusion and Future Work**


In this paper, we characterized and then studied _exploration_ _contraction_, the tendency for LLMs to
devote progressively less of their CoT reasoning to exploring new directions as reasoning progresses. We
showed that this contraction occurs even in incorrect trajectories, where exploring qualitatively different
approaches may be necessary for further progress, and that existing reasoning harnesses do not resolve
it, as they still rely on individual CoTs to implicitly explore and discover new directions. Multi-agent
orchestration offers a natural way to reduce contraction by **(1)** separating the decision of which directions
to explore from their execution, which allows the orchestrator to reason explicitly about directions and
“jump” between them across model calls; **(2)** enabling multiple directions to be explored in parallel; and
**(3)** accumulating only compact summaries of execution findings rather than full reasoning traces, which

slows the growth of context that drives contraction. However, we found that existing open-weight LLMs
are poor orchestrators of exploration, and that this ability does not reliably improve with scale.


To address this, we introduced **`LOrE`**, which combines synthetic midtraining with multi-turn RL to teach
the orchestrator to orchestrate exploration across complementary directions. Our 9B and 27B models
improve performance and scale test-time compute on challenging benchmarks across computer science,
mathematics, and the natural sciences, with gains continuing beyond 1M tokens of test-time compute.
Our analyses further show that explicitly exploring diverse directions through orchestration provides
benefits to performance beyond additional scaling of sequential/parallel compute.


There are several promising directions for future work. In Section 6, we discuss an important remaining
challenge: learned orchestration delays exploration contraction, but individual trajectories still plateau on
problems that the same policy can solve from a fresh start. Although **`LOrE`** explores the search space far
more effectively than standard CoT (by benefitting from the sampling of parallel directions, as we show
in Section 6.1), the substantial gains from pass@ _𝑘_ sampling over complete **`LOrE`** trajectories suggest that
there exists considerable room for improvement. Our subsequent analysis showed that, as exploration
deepens, the orchestrator struggles to abandon unsound approaches and pursue new alternatives, even
when explicitly told that its current approach is unsound. These observations motivate training the
orchestrator explicitly for recovery from unsuccessful exploration, including learning when to revisit
earlier assumptions and when to make larger transitions between approaches. However, it remains
unclear whether repeatedly alternating between synthetic midtraining and multi-turn RL is the right
way to achieve this. Can we automate this process, or develop methods that avoid eventual contraction
altogether? One promising direction is adaptive context management for the orchestrator that preserves
useful findings while reducing commitment to unproductive directions.


Another important direction concerns RL training for such multi-agent systems more broadly. Our
problems do not admit a natural decomposition into independent parallel subtasks, and exploration
directions often overlap, which complicates credit assignment: how should rewards be attributed to
individual directions according to their contributions to eventual success? Relying on outcome rewards
alone sidesteps this question, but in our experience requires substantial sampling compute and yields
slower learning than standard reasoning RL. This motivates developing training mechanisms that help
models understand how their proposed directions contribute to downstream progress and to anticipate
the consequences of their exploration decisions.


23

Training Language Models to Orchestrate Their Own Exploration
