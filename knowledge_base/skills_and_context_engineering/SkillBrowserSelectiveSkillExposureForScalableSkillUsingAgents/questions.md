---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents

### Q1. What is Selective Skill Exposure and why do skills need it more than tools?
> [!tip]- Answer
> Selective Skill Exposure means exposing only the procedural support needed for the current task while avoiding unnecessary skill information that can disrupt reasoning. Skills differ from callable tools because loaded skills contribute instructions directly to working context and shape subsequent reasoning, including scripts and references. Progressive disclosure still pollutes context with growing metadata, while static retrieval misaligns with emergent needs and injects unneeded contents. See [[wiki/01-selective-skill-exposure-overview|Selective Skill Exposure Overview]].

### Q2. What does Figure 1 show about progressive disclosure, static retrieval, and SkillBrowser?
> [!tip]- Answer
> Figure 1(a) shows progressive disclosure exposing excessive skill metadata that distracts the agent from loading the required skill. Figure 1(b) shows static retrieval being misled by a noisy user query and failing to surface the required skill. Figure 1(c) shows SkillBrowser letting the agent formulate a capability-oriented query and load the required skill on demand to reach a correct solution. See [[wiki/02-motivating-example|Motivating Example (Figure 1)]].

### Q3. How does increasing exposed skill descriptions under progressive disclosure affect accuracy?
> [!tip]- Answer
> Increasing the number of exposed descriptions K consistently lowers both Gold Load and downstream accuracy with only K changing. On MEDICALBENCH with Qwen3-8B, Gold Load falls from 76.1 at K=4 to 48.7 at K=32 while accuracy falls from 68.6 to 58.6, and on THEOREM QA Gold Load falls from 71.2 to 7.1 at K=512. This reveals metadata-level context pollution rather than scalable selective access. See [[wiki/03-retrieval-accuracy-skillgrep-baseline|Retrieval Accuracy and SkillGrep R@5 Baseline]].

### Q4. Why is static retrieval from the initial query insufficient even with stronger matching?
> [!tip]- Answer
> Under a fixed N=16 library, agent-side identification from candidate descriptions is near-perfect while SkillGrep static Recall@5 is only 31.7 on LOGIC BENCH and 32.1 on CHAMP. The gap shows the original query often describes task context or final objectives rather than the intermediate capability needed during solving. Stronger matching alone therefore cannot fix capability misalignment or unconditional injection. See [[wiki/03-retrieval-accuracy-skillgrep-baseline|Retrieval Accuracy and SkillGrep R@5 Baseline]].

### Q5. How does SkillBrowser formalize ideal exposure and approximate it without a separate decision stage?
> [!tip]- Answer
> Ideal exposure is state-dependent with zi* in {0,1} indicating need and Ei* empty when zi*=0 versus F(Sneed) when zi*=1, while progressive disclosure exposes all metadata and static retrieval fixes exposure from the initial query. SkillBrowser provides a reusable Meta-Skill s* with no separate retrieve-or-not stage, so the agent proceeds normally and invokes SkillGrep with structured query qi=QM(P,ci-1;s*) only when a need arises. Actual exposure is Ei^SB=F(R(qi,S,k)) on invocation and empty otherwise, with SkillGrep approximating Sneed via hybrid retrieval. See [[wiki/04-methods-when-skill-is-needed|Methods: When a Skill Is Needed]].

### Q6. How do SkillBrowser, static baselines, LLM Selection, and Gold Exposure differ in setup and pooled results?
> [!tip]- Answer
> Static BM25 and Static SkillGrep retrieve from the initial query before solving, with Static SkillGrep sharing SkillBrowser's backend, while LLM Selection follows SR-Agent selection from a precomputed BM25 top-50 set. Gold Exposure directly provides the annotated gold skill as a relevance-controlled reference, not an upper bound, and SkillBrowser surpasses it in 13 of 30 settings. On pooled valid pairs SkillBrowser beats Static SkillGrep 78.59% to 74.64% and LLM Selection 75.93% to 72.82%, while trailing Gold Exposure 78.59% to 80.52%. See [[wiki/05-skillbrowser-meta-skill-method|SkillBrowser Meta-Skill Method]].

### Q7. What does Table 3 show about exposure and accuracy on beneficial versus unnecessary instances?
> [!tip]- Answer
> On skill-beneficial instances SkillBrowser exposes 30.3-84.0% versus 100% for static SkillGrep, with for example Qwen3-8B at 74.9% exposure and 67.1% accuracy and GLM-5.1 at 84.0% and 85.3%. On skill-unnecessary instances it exposes 43.4-88.2% versus 100% but achieves higher accuracy, such as Qwen3-8B 66.5% exposure with 95.2% versus 85.4% accuracy. Full Meta plus SkillGrep improves over Static plus SkillGrep by 1.76 points on average, concentrated on THEOREM QA and MEDCALC BENCH. See [[wiki/06-exposure-accuracy-tradeoff|Exposure vs Accuracy Tradeoff]].

### Q8. What are SkillBrowser's stated limitations and unevaluated extensibility claims?
> [!tip]- Answer
> Need recognition is imperfect, with under-invocation on problems resembling ordinary internal reasoning, especially LogicBench and CHAMP, and future work names targeted training, preference optimization, or uncertainty modeling. Beneficial and unnecessary partitions are model- and outcome-dependent diagnostics omitting two reference groups and run variability. The fixed 26,262-skill six-subset evaluation does not test continual addition, removal, updating, cross-session reuse, or evolving repositories, and latency comparisons are asymmetric because LLM Selection excludes precomputed BM25 retrieval. See [[wiki/07-references-author-fragment|References Fragment, Limitations, and SkillGrep Indexing Start]].

### Q9. How are skills and retrieval intents structured for hybrid multi-view matching?
> [!tip]- Answer
> Each skill is sj=(mj,fj) with mj as structured retrieval metadata and fj as full instructional content, expanded into views Vj for description, capability, usage, examples, schema, and content sections. Failure and contraindication sections are excluded from positive views and kept as negative evidence for compatibility scoring. The agent-generated intent qi=(qitext,qictx,Creq,Cdes,I,O,P+,P-,constraints) is concatenated for BM25 lexical matching but decomposed into aligned semantic groups for dense matching with bge-base-en-v1.5. See [[wiki/08-structured-metadata-detail|Structured Metadata, Retrieval Intent, and Hybrid Retrieval Views]].

### Q10. How does SkillGrep fuse rankings and decide the final candidate set?
> [!tip]- Answer
> BM25, sparse-view, and dense-view rankings are combined by reciprocal rank fusion s_rrf(j)=sum 1/(60+rank), with capability and type overlaps added so structured requirements are not lost. Final score S(j) weights lexical, sparse, dense, fusion, capability, usage, and type overlaps minus contraindication, negative, and hard-mismatch penalties, defaulting to large dense weight with zero direct additive weights for capability and type signals. Candidates below threshold are removed, top-k skill cards are returned, and the tool abstains when hard requirements cannot be satisfied. See [[wiki/09-ranking-fusion-candidate-selection|Ranking Fusion and Candidate Selection]].

### Q11. What is the scale of the evaluation corpus across SRA-Bench subsets?
> [!tip]- Answer
> The five original subsets total 3,970 instances and 622 skills, with TheoremQA 747 and 320, LogicBench 760 and 19, CHAMP 223 and 89, MedCalcBench 1,100 and 55, and BigCodeBench 1,140 and 139. The full retrieval corpus contains 26,262 candidates including web-collected distractors. Evaluation is single rule-based except CHAMP multi rule-based and BigCodeBench multi execution-based, with ToolQA counted separately. See [[wiki/10-benchmark-capability-table|Benchmark Capability Types and Instances]].

### Q12. What do the full Appendix C results show for UER versus BER?
> [!tip]- Answer
> Skill-beneficial means incorrect without skills but correct with the gold skill, while skill-unnecessary means correct under both, partitioned per model-benchmark pair. On unnecessary instances Meta-Skill lowers exposure in 19 of 20 pairs and improves accuracy in 18 of 20, with micro-averaged UER falling 100.0% to 70.9% and accuracy rising 93.2% to 97.9%. On beneficial instances gains include +15.2 points on GLM-5.1 MEDCALC BENCH and +11.9 on THEOREM QA, but GPT-5.4-mini and Gemini-3.1-Flash-Lite show sharp drops with near-zero exposure on LogicBench and CHAMP. See [[wiki/11-full-results-selective-exposure|Full Results of Selective Skill Exposure (Appendix C)]].

### Q13. What are SkillBrowser's ToolQA retrieval rate, LLM-call cost, and token-latency tradeoffs?
> [!tip]- Answer
> Across 500 valid ToolQA trajectories there are 383 SkillGrep calls for a 76.6% search rate and 0.766 calls per trajectory, with one call and five loaded skills per searching trajectory averaging 3.83 loaded skills overall and 278 of 383 retrieving gold. SkillBrowser uses more LLM calls than LLM Selection for four backbones and fewer for GLM-5.1, since one retrieval call does not equal one extra LLM call. For GLM-5.1 combined tokens are lower on TheoremQA, MedCalcBench, and BigCodeBench but higher on LogicBench, CHAMP, and ToolQA, while latency is higher on all six because online query generation, retrieval, and loading are included. See [[wiki/12-resource-use-latency|F Resource Use and Latency Retrieval]].

### Q14. Evaluation: Should you adopt SkillBrowser for a large evolving skill library despite its pooled wins?
> [!tip]- Answer
> Adopt it only when unnecessary-exposure harm and noisy-query retrieval dominate, since pooled McNemar wins over static SkillGrep and LLM Selection coexist with task-dependent losses from under-invocation on logic-like tasks and uniformly higher latency. Require monitoring of BER and UER by model and task rather than accuracy alone, because correctness transitions show both fixes and regressions versus gold exposure. Pilot continual addition, updating, and symmetric online latency measurement first, since the fixed-corpus evaluation leaves dynamic-repository behavior unevaluated. See [[wiki/13-benchmark-gold-llm-selection|Benchmark SkillBrowser Gold Exposure LLM Selection]].
