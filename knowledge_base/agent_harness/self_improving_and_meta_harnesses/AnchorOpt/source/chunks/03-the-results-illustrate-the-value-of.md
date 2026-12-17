# The results illustrate the value of

The results illustrate the value of this structured search space. Across six BFCL hosts, Self-Harness
produces successful harness modifications on only two, retaining the native harness on the other four.
On BFCL with MiniMax, Self-Harness retains the native harness, while AnchorOpt improves strict test
success by 4.0 percentage points. On AppWorld with Granite 4.1-30B, Self-Harness again retains 𝐻0,
while a learned AnchorOpt controller improves test TGC by 3.3 points.

By restricting proposals to consequential runtime boundaries and executable local actions, AnchorOpt avoids searching over arbitrary source edits and can evaluate controller activation and downstream value against the current incumbent. The AppWorld controllers illustrate this mechanism:
both act after generation but before tool execution, addressing proposed actions that could otherwise
produce incomplete data or target nonexistent APIs. The detailed intervention comparisons appear in
Appendix D.1.

![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

AnchorOpt: Structured Runtime Optimization 8

Host Split 𝐻0 GEPA AnchorOpt Combined

Granite 4.2-30B TRAIN+DEV (303) 108 145 148 **150**
TEST (84) 21 30 29 **36**

Gemma 4 12B TRAIN+DEV (303) 77 109 137 133
TEST (84) 11 25 27 **38**

Table 4. Complementarity study of GEPA and AnchorOpt on BFCL. The combined configuration pairs the
GEPA-optimized prompt with the frozen AnchorOpt controller portfolio.

Comparison with GEPA: Why local control matters. GEPA provides a different and complementary optimization surface: it learns a shared prompt that can substantially improve overall agent behavior.
On Gemma 4 12B, the five-block AnchorOpt TEST mean (30.0%) is close to GEPA’s single-run score
(29.8%). On BFCL with Qwen, GEPA raises test success from 19.1% to 35.7%. However, this aggregate improvement conceals heterogeneous effects across memory backends. Recursive-summary improves from 7/20 to 17/20 and vector memory from 6/40 to 11/40, while key–value memory falls from
3/24 to 2/24. On Qwen’s TRAIN split, opposing backend changes of −13, +10, and +2 cases nearly
cancel in the aggregate.

These results motivate finer-grained control rather than showing that global prompt optimization
is ineffective. GEPA’s learned prompt can itself contain backend-specific instructions, but the shared
prompt is applied across queries and its execution is mediated by the host model. In contrast, an
AnchorOpt controller specifies a runtime boundary and an explicit activation condition, allowing an
intervention to be dispatched only in the local states for which it was designed. Other states follow
native execution unless affected indirectly through subsequent trajectory or state changes. Thus, local
control offers a way to target heterogeneous residual failures without requiring the same intervention
to be applied throughout the agent’s execution.

When do global and local optimization complement each other? GEPA optimizes a globally applied
prompt, whereas AnchorOpt learns conditional runtime controllers. We first combine independently
optimized, frozen GEPA prompts and AnchorOpt portfolios, without further learning or selection (Table 4). On Granite 4.2-30B, composition reaches 36/84 test successes, versus 30/84 for GEPA and 29/84
for AnchorOpt alone. On Gemma 4 12B, the corresponding single-execution scores are 38/84, 25/84,
and 27/84.

Combining AnchorOpt with GEPA does not always produce additive gains. On TRAIN+DEV, the combination improves over GEPA by only five cases on Granite, while on Gemma it performs four cases
worse than AnchorOpt alone. This suggests substantial overlap in the improvements made by the two
methods. On test, the combination is more promising: adding AnchorOpt to GEPA yields six additional
successes on Granite (paired-bootstrap 95% interval [−2, +14]) and 13 on Gemma ([+7, +20]). However,
Granite’s gain is not statistically significant, and Gemma’s result is based on a single stochastic execution.

The overlap can be explained partly by changes in runtime behavior. On Granite’s TRAIN+DEV
queries, GEPA reduces the number of episodes activating pre-execution controllers from 35 to 0 (key–
value), 43 to 4 (vector), and 61 to 15 (recursive-summary), suggesting that GEPA already addresses
some of the same failures. MiniMax experiments show a similar pattern: a vector retrieval controller
adds no benefit to GEPA, while interventions targeting memory capacity and write-side failures provide additional gains.

These findings suggest that AnchorOpt and GEPA are complementary when they address different
remaining failures, but their improvements can overlap. This motivates AnchorOpt’s approach of identifying residual failures and optimizing against the current harness. The composition experiments use
frozen controllers without re-optimization against GEPA (Appendix C.4).

AnchorOpt: Structured Runtime Optimization 9

TRAIN+DEV (303) TEST (84)

Target host 𝐻0 (%) Δ (pp) 𝐻0 (%) Δ (pp)

Granite 4.2-8B 38.9 +12.5 19.0 +4.8
Gemma 4 12B 27.1 +16.7 19.0 +19.0
MiniMax M2.5 41.5 +4.4 29.3 +3.3
Qwen3.6-35B 28.4 +2.6 32.1 +0.0

Table 5. Zero-shot transfer of Granite 4.2-30B’s frozen BFCL portfolio. See Appendix C.5.

Metric 𝐻0 AnchorOpt Gain (pp)

pass [1] 0.188 **0.350** +16.2
pass [4] 0.000 **0.350** +35.0

Table 6. Repeated-execution reliability on 𝜏-bench with Granite 4.1-30B on airline tasks (𝑛= 20). pass [𝑘] measures
success in all 𝑘 executions of the same task.

Zero-shot cross-host portability. To evaluate whether learned controllers generalize across models,
we install Granite 4.2-30B’s frozen 11-controller BFCL portfolio unchanged on four other hosts, without
relearning or target-specific selection (Table 5). For Gemma and MiniMax, we average five matched
TEST blocks to reduce the effect of run-to-run variability. For Granite 4.2-8B and Qwen, native reruns
reproduced the archived per-query outcomes, and the two transfer runs agreed on every query, so we
report one TEST result per configuration. Across the same five Gemma TEST blocks, the transferred
portfolio gains 19.0 percentage points and the Gemma-trained portfolio gains 11.0 (Table 2). Granite
4.2-8B also benefits, with a smaller TEST gain. Results on MiniMax are mixed, and Qwen shows no net
TEST improvement.

These results demonstrate that controllers learned on one host can improve another without additional optimization, but transfer is not universally beneficial. Its effectiveness depends on whether the
target host encounters similar failures and runtime conditions. Thus, portability concerns the reuse
of learned interventions across compatible hosts, rather than guaranteed performance gains across
models. Experimental details can be found in Appendix C.5.

4.2 Repeated-Execution Reliability on 𝜏-bench

End-to-end task success does not reveal whether an agent succeeds consistently across repeated executions. On 𝜏-bench (Yao et al., 2024), we measure pass [𝑘], the fraction of tasks successful in all 𝑘
repeated trials.

Table 6 illustrates the reliability benefit of learned runtime control. On Granite 4.1-30B airline
tasks, AnchorOpt raises single-run success by 16.2 percentage points and four-run reliability by 35.0
points. Seven of twenty tasks succeed in all four trials under AnchorOpt, compared with none under
the native harness. Across nine matched host–domain cells, AnchorOpt improves mean single-run
success by 3.6 percentage points. Full per-cell results and comparisons with GEPA and Self-Harness
appear in Appendix D.2.

4.3 Constraint Mitigation and Intervention Cost on CCTU

Task success alone does not capture whether an agent respects constraints along the way. In consequential workflows, an invalid action may incur costs or irreversible effects even if the agent eventually
completes the task. CCTU (Ye et al., 2026b) provides a setting to examine whether runtime control can
mitigate violations before a proposed response is committed.

We conduct a focused ablation with one state-conditioned controller on Qwen3.6-35B. At the post

AnchorOpt: Structured Runtime Optimization 10

generation/pre-execution boundary, the controller detects a drafted response that exceeds its length
limit and selects an intervention based on the agent’s tool-use state. This local intervention reduces total constraint violations by 11.6% on training episodes and 8.8% on test episodes, including reductions
in some untargeted constraint classes.

Why intervention frequency matters. More frequent intervention does not necessarily produce a better
runtime policy. On the training set, limiting each controller branch to one activation per episode removes 188 response-length violations while introducing 23 redundant identical tool calls. Intervening
on every eligible turn removes 326 violations but introduces 409 redundant calls. Thus, the additional
violation reduction comes with substantially greater execution overhead.

The experiment illustrates an important feature of decision-local optimization: intervention policies must be evaluated by their downstream consequences, not merely by the number of local violations they prevent. Task solve rate and perfect solve rate remain unchanged in this ablation, so the
results demonstrate selective constraint mitigation rather than complete constraint enforcement or
improved end-to-end task success. They motivate extending the optimization objective to account
jointly for task reward, constraint violations, and intervention cost. The full results and controller specification appear in Appendix E.

4.4 Autonomous Discovery and Human Guidance

We investigate whether AnchorOpt can autonomously identify consequential runtime decisions and
construct effective local controllers. Our BFCL study includes a human-guided progression, in which
an author proposes conditions and interventions from residual trajectories, and a blind autonomous
progression, in which the learner receives no prior controller identities, signals, policies, or reported
gains. Both progressions yield improvements, with the human-guided progression achieving a larger
training gain. Their distinct evaluation results are reported in Appendix F.

Different failure mechanisms discovered. Human-guided search identified a broad range of failures,
including capacity limitations, missing or duplicate identifiers, destructive operations, and weak retrieval similarity. Many of these conditions correspond to explicit errors or recognizable execution patterns. The autonomous learner independently discovered a thin-retrieval-content condition, which
arises when a tool call succeeds but returns insufficient evidence for the downstream task. It learned
to invoke an existing cross-container merge selectively, addressing a failure that produces no explicit
tool error.

The autonomous learner also rediscovered an archived no-tool-call controller without being given
its original condition or intervention. These results illustrate partly overlapping but distinct discovery
paths: human-guided search explored a broader collection of failure mechanisms, while autonomous
search independently recovered useful controller structures and identified a condition based on the
quality of a successful operation. The thin-content condition is related to the human-guided weaksimilarity condition, rather than an entirely unprecedented failure category.

Human–AI collaboration and deployment. At the present stage, the two approaches are complementary. An optimization model can repeatedly analyze residual trajectories, propose local controllers,
and evaluate alternatives against the evolving incumbent. Human guidance remains valuable for interpreting unexpected results, identifying missing adapter capabilities, and distinguishing ineffective
interventions from controllers that never executed. Our audits uncovered boundary mismatches, unavailable signals, and unsupported actions that could otherwise appear as unsuccessful policy proposals.
