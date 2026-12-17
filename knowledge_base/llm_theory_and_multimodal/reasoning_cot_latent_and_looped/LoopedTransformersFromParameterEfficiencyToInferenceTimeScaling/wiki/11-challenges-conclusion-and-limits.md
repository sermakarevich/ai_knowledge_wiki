> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Challenges, Conclusion, and Limits: Seeking More Evidence and Reliability Across Exits
**In one sentence:** Extra passes can compose relations, refine an estimate, gather or delay evidence, and change safety by exit, so claims about depth need matched comparisons of outcome, time, and per-input behaviour across independently trained models.
## Key points
- Expert overlap alone does not prove reuse helps: exchange second-pass assignments between tokens with similar router scores — some exchanges preserve overlap and others reduce it, both keep each expert's load fixed, and matching the change in router scores distinguishes reuse from the cost of a less-preferred expert.
- To separate more computation from more evidence, pair each initial image with three alternative views — one repeating visible information, one revealing the answer directly, and one giving a clue requiring both views — and vary encoder depth for each pair; a policy choosing among answering, another pass, and requesting a new image can be tested by changing the occlusion–usefulness relation at test time.
- For a robot, compare a shallow controller delayed to the deeper controller's execution time `t + ds` (`dr < ds` for depths `r < s`): "Comparing both controllers at this common execution time measures the benefit of greater depth at a fixed delay," while shallow-with-vs-without-delay measures the cost of waiting; repeating at different scene speeds shows when stale evidence outweighs prediction gains.
- In generation, two runs from the same noisy image differing only in passes at one step trace whether a change survives sampling; using the same later noise draws reduces variance when outcomes are positively correlated, and in Figure 7 lower Fréchet Inception Distance sometimes coincides with lower recall — possibly favouring typical examples over rare attribute combinations.
- Reliability varies by exit: on 330 HEx-PHI prompts an automated judge rates Ouro less harmful at greater depths within each variant, yet adversarial prompts show higher attack success at an intermediate than the final exit for some Ouro-2.6B policies, and a linear score at the first readout already separates harmful from benign prompts with cross-validated ROC AUC 0.781.
- Supervision placement changes benign refusals at the first exit of Ouro-1.4B low-rank adapters: 89.9% refusal of benign requests with final-pass supervision versus 54.9% when supervised depth is sampled uniformly per example (both averaged over three runs after text-quality filtering, which retained different subsets).
- The conclusion separates composing operations from refining an estimate — extra passes helped camera pose estimation and question answering even with no further relations to compose — and warns that adaptive-depth gains are measurement-sensitive: a benchmark-fitted retrospective schedule nearly matched the adaptive policy when benchmarks counted equally, but the gap widened when each question counted equally.

---
## Testing whether expert reuse actually helps

Even overlap above baseline could arise because both routers respond to the same feature of a token, so overlap alone does not show that reusing an expert improves prediction. The proposed test exchanges second-pass assignments between tokens with similar router scores. Some exchanges preserve the overlap between passes, while others reduce it, and both keep the load on each expert fixed. Matching the change in router scores across the two groups would help distinguish the effect of reuse from the cost of choosing a less preferred expert.

## 9.4. When should the model seek more evidence?

Changing the number of passes or the choice of experts affects how a model interprets the evidence it has; in an interactive setting the model may also gather more evidence. A model examining a partly occluded scene could run another pass over the image or request a view from another angle. If the relevant detail is visible but hard to recognize, more computation may suffice; if it is hidden, a new view could reveal it — and the model must choose before seeing the second view.

### Additional views or additional depth

The experiment pairs each initial image with three alternative views and varies encoder depth for each pair, showing when a model needs additional computation to use the new evidence:

| Alternative view | What it tests |
|---|---|
| Repeats the visible information | Whether another look at the same evidence helps |
| Reveals the answer directly | The ceiling from directly supplying the missing information |
| Supplies a clue requiring both views | Whether depth lets the model combine old and new evidence |

A policy trained to choose among answering, running another pass, and requesting a new image may rely on how much of the scene is occluded. Changing the relation between occlusion and the usefulness of a second view at test time would reveal that reliance. Varying whether the visual encoder sees the question, as in Section 7.1, could test whether the model can identify the particular information it lacks (Hu & Zhang, 2026; Ye et al., 2026b).

### The cost of delayed action

For a robot, a more accurate action may arrive too late. Suppose two controllers see the same frame at time `t`. The shallow controller takes `dr` seconds and the deeper one `ds` seconds, with `dr < ds` for depths `r < s`. A third condition delays the shallow controller's action until `t + ds`. Comparing the shallow controller with and without the delay measures the cost of waiting.

Such a test would extend existing comparisons of recurrent action heads (Tur et al., 2026). In a simulator, the policies could start from identical states, face the same external disturbances, and execute action sequences of equal length. Once their actions diverge, they receive different observations, and success over the full episode captures the consequences of that divergence. Repeating the experiment at different scene speeds would reveal when the cost of acting on stale evidence outweighs the gain in prediction quality.

### Feedback through a generative trajectory

In a robot, an action changes the scene the model will see next; similarly, in image generation each denoising step produces the input to the next. Two runs could start with the same noisy image and differ only in the number of passes at one step. Comparing the immediate predictions and then the final images would show how much of the change survives sampling. In a stochastic sampler, using the same later noise draws reduces the variance of paired differences when the outcomes are positively correlated. Moving a pass from a later step to an earlier one would test the allocation of a fixed budget.

The effect may also depend on what evaluation rewards. In Figure 7, lower Fréchet Inception Distance sometimes coincides with lower recall (Wang et al., 2026g). Improving the quality of individual images may favor typical examples at the expense of rare combinations of attributes. With the distribution of requested classes held fixed, comparing the effects of depth on common and rare combinations could reveal which images become less frequent.

## 9.5. Reliability across exits

### How safety varies with depth

An average improvement in quality may hide failures on particular inputs or at particular exits. One concern is whether safeguards learned at the final exit also apply at earlier exits:

| Setting | Comparison | Result in the chunk |
|---|---|---|
| Ouro on 330 HEx-PHI prompts, automated judge | Base vs. Thinking variants, across depths | Responses rated less harmful at greater depths (Zhu et al., 2025, Sec. 7.1 and Fig. 8); the base and Thinking variants use different decoding settings and output limits, so the trend is clearest within each variant |
| Adversarially modified prompts, Ouro-2.6B | Intermediate vs. final exit | Higher attack success at an intermediate exit than at the final exit for some policies (Wang et al., 2026d, Fig. 3) |
| Tuned Ouro-2.6B-Thinking checkpoint, first readout | Harmful vs. benign prompts, linear score | Cross-validated area under the ROC curve of 0.781 (Wang, 2026); the output head's preference for refusal tokens continues to change across readouts |
| Ouro-1.4B, two low-rank adapters with the same refusal data and training schedule | First-exit refusal of benign requests | 89.9% with supervision at the final pass vs. 54.9% when supervised depth is sampled uniformly for each example (Azizi et al., 2026a, Sec. 7 and Table 15) |

The information needed to recognize a harmful request may become available before the model gives a reliable refusal. The implementation behind the 0.781 result computes all four passes even when evaluating the first readout, leaving any potential time savings unmeasured. Both refusal rates above average three runs after filtering for text quality, and the filter retains different subsets of requests for the two adapters. Scoring every response on the same set of requests would distinguish inappropriate compliance, unnecessary refusal, and unintelligible text. The choice of exit can introduce another source of error: a policy may select an exit disproportionately often on requests it handles poorly, and it can change depths within a response.

### Replaying exit decisions

Small numerical changes due to precision, batching, or cache layout can push a gate score across its threshold. To locate the first discrepancy between runs, one can compare states and gate scores with the tokens and exits fixed. Letting the gate choose the exit while keeping the tokens fixed reveals the first change in depth. Free generation with paired random draws can then reveal the effect on the response.

The cache discrepancies in Table 12 and the deployment failures studied by Kolawole et al. (2026) motivate releasing reference inputs, predictions, exit decisions, and numerical tolerances alongside model weights. Reference cases would help detect a change in an implementation. Estimating how often users would encounter the resulting errors requires a separate sample from the intended workload.

## 9.6. Limits of the available evidence

| Evidence available | What it does not reveal |
|---|---|
| Visual question answering scores in Section 7.5 | Which individual questions benefit from depth; the scores support comparisons at a common budget only |
| Records in Section 8.2, with paired predictions | Timings (the records contain none), and the answer choices are fixed; free generation would need complete responses to the same prompts plus the time each policy took |

Even a complete record of one run leaves open how reliably training produces the observed behaviour. Evaluating a single checkpoint at several depths isolates the effect of changing its inference budget, as in Figures 6, 7, and 9, and repeating across tasks reveals how the value of depth varies with the input. To establish whether a training objective reliably improves the use of depth, the comparison must also span independently trained models.

## 10. Conclusion

Early work asked whether a small set of shared layers could match a deeper network with independent weights. As the emphasis shifted from parameter efficiency to inference-time scaling, the comparison changed: "Once the weights are fixed, what can a model accomplish by running the same layers again?"

Varying the length of a problem independently of the number of passes helps separate two possible gains. In camera pose estimation, a model learned to combine rotations along paths longer than those seen in training, and extra passes also helped when a single view already overlapped every other view. Likewise, a question answering model benefited from more passes even when the question named the entity that the first lookup would have identified. In both tasks, extra passes may help refine an estimate even when the model has no further relations to compose.

The distinction between composing operations and refining an estimate matters for training. In image reconstruction, supervising successive estimates helped preserve image quality over a wider range of depths. In a graph task where evidence could move only one edge per pass, requiring a prediction before the evidence could arrive impaired generalization to longer paths. "The usefulness of an intermediate state depends as much on what the next pass can do with it as on the answer it gives immediately."

When several depths give useful predictions, how much does a model gain by choosing a depth for each input? The two reanalyses show why the answer is sensitive to how accuracy and cost are measured. In visual question answering, a schedule fitted retrospectively by benchmark came close to the adaptive policy when each benchmark counted equally toward accuracy, and the gap widened when each question counted equally. On two-hop text questions, allocating extra passes by confidence lost much of its advantage over prioritizing short questions when the model had to repeat its first pass.

Even a carefully matched budget for a single prediction may give a misleading picture of the cost of a complete task. A software agent can spend more computation per token yet finish in fewer interactions. A robot can lose the benefit of a better prediction if the scene changes while it waits. Measuring both the outcome and the time to achieve it makes it possible to compare another pass with gathering new evidence or acting on the current estimate.

**Covers:** End of the expert-overlap discussion (p. 48), §9.4 When should the model seek more evidence?, §9.5 Reliability across exits, §9.6 Limits of the available evidence, and §10 Conclusion (pp. 48–50), plus the opening of References (pp. 50–51, truncated in the chunk).
