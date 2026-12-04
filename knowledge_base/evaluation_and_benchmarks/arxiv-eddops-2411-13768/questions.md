---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture

### Q1. What is EDDOps and why do LLM agents need it?
> [!tip]- Answer
> LLM agents interpret vague goals and run multi-step workflows with tools, data, and other agents, which creates failures like goal drift, tool misuse, and safety breaches. EDDOps is the disciplined use of offline and online evaluation evidence to guide small runtime fixes and larger redevelopment. It treats evaluation as ongoing governance, not a one-time test. See [[wiki/01-evaluation-driven-development|Evaluation-Driven Development and Operations of LLM Agents — Intro and Motivation]].

### Q2. What are the three research questions behind the multivocal literature review?
> [!tip]- Answer
> RQ1 asks what makes evaluating LLM agents hard across their whole lifecycle. RQ2 asks how to build a step-by-step process that embeds offline and online evaluation into runtime fixes and redevelopment. RQ3 asks how to design a system architecture that makes that evaluation possible in practice. See [[wiki/02-systematic-synthesis-method|Systematic synthesis method: MLR, research questions, and background]].

### Q3. How does EDDOps differ from TDD and BDD?
> [!tip]- Answer
> TDD uses unit tests with pass or fail checks and BDD uses stakeholder scenarios, but both mainly check correctness before release against fixed requirements. EDDOps instead runs continuous adaptive evaluation both offline and online for changing, context-driven needs. It aims at system-level performance and safety, with high adaptability, while TDD is rated lower and BDD moderate for LLM agents. See [[wiki/03-comparison-tdd-bdd-edd|Comparison of TDD, BDD, and EDDOps]].

### Q4. What did the review of 134 academic and 27 practitioner sources find about lifecycle coverage and metrics?
> [!tip]- Answer
> Academic work is 93.28% pre-deployment only, while practitioner sources are more balanced with 40.74% continuous evaluation. Academic work also favors end-to-end-only scores at 92.54%, while practitioners favor mixed end-to-end plus step-level metrics at 81.48%. Model-level focus dominates in academia at 66.42%, while integrated system-plus-model focus leads in practice at 55.56%. See [[wiki/04-thematic-synthesis-findings|Thematic Synthesis Findings]].

### Q5. What do the numbers show about static tests, use of results, and who judges?
> [!tip]- Answer
> Static fixed suites dominate in both groups, 97.76% in academia and 81.48% in practice, with only a small share of adaptive signal-driven tests. Academic work is 70.90% checkpoint-only with no linked fix, while practice is 81.48% leverage where findings drive changes. Academic judges are 88.06% AI-only, while practice splits evenly between AI-only and hybrid human-AI. See [[wiki/05-quantitative-results-overview|Quantitative Results Overview]].

### Q6. Why can AI-only judging miss important problems?
> [!tip]- Answer
> AI judges can be less sensitive to reasoning quality, policy context, and user impact, and they can inherit bias and show confidence without accuracy. The risk is larger because academic studies rely so heavily on AI-only judging. Pairing automation with targeted human review and regular calibration against human ratings keeps effort low while catching nuanced errors. See [[wiki/06-ai-judging-limitations|AI-only Judging Can Miss Context]].

### Q7. What are the six evaluation drivers D1-D6 and what does Step 1 planning produce?
> [!tip]- Answer
> The drivers are lifecycle coverage, metric mix beyond aggregates, system-level anchor, adaptive evaluation, closed feedback loops, and meaningful human oversight. Step 1 turns user goals, governance rules, and architecture analysis into a versioned risk-ranked plan with SLO and safety gates. That plan defines the lifecycle map, metric mix, system scope, slice taxonomy, probe triggers, and human-escalation policy. See [[wiki/07-mlr-challenges-to-practices|From MLR Challenges to Evaluation Drivers and Practices]].

### Q8. What must be defined for each benchmark, expert-curated, or synthetic test case?
> [!tip]- Answer
> Each case needs a step-level oracle of pass, fail, or graded score for artifacts like prompts, plans, retrieved knowledge, and tool outputs. It also needs a run mode of offline baseline, online periodic, or signal-triggered probe, plus recorded origin and version and slice tags. Together they form a versioned catalog and risk-ranked suite that mixes pinned regression baselines with domain and synthetic cases. See [[wiki/08-evaluation-cases-benchmark-expert|Evaluation Cases: Benchmark, Expert-Curated, Offline/Online Evaluation and Improvement]].

### Q9. What are the exit criteria for a finding and what are the three architecture layers?
> [!tip]- Answer
> Each finding must map to a concrete change with post-change checks on the affected slices, satisfactory judge reliability, and an updated safety case when risk claims change. The reference architecture has a Supply Chain layer that sets intent and baselines, an Agent layer that exposes traces from context, reasoning, workflow, guardrails, and memory, and an Operation layer that links offline and online evidence to fixes. Three principles guide it: lifecycle integration, evaluation as change driver, and system-anchored adaptive overseen evaluation. See [[wiki/09-exit-criteria-indicators|Exit Criteria and Indicators for Prioritised Findings]].

### Q10. How do the offline and online paths of the Evaluation Backbone differ?
> [!tip]- Answer
> The offline path runs batch benchmarks and curated suites, stores evidence in Evaluation Results, and feeds versioned updates to prompts, tools, planning, guardrails, and test cases before redeployment. The online path uses live observability signals or scheduled probes to adjust prompts, routing, or guardrail thresholds within preset governance limits, deferring bigger changes offline. Both share versioned results, test, and safety cases with IDs and slice tags for replay and audit. See [[wiki/10-evaluation-backbone-control-loop|Evaluation Backbone and Control Loop (§6.3.1)]].

### Q11. How does EDDOps compare to Responsible AI and foundation-model agent designs?
> [!tip]- Answer
> Table 3 shows only EDDOps treats evaluation as a structural backbone linking offline and online loops, versus a validator pattern for audits or continuous risk assessments. It uses pluggable evaluators and full AgentOps observability, plus hybrid human oversight for meaningful control. The paper claims this supports efficiency, compatibility, reliability, security, maintainability, flexibility, safety, and interaction, making evaluation a persistent capability rather than a final checkpoint. See [[wiki/11-comparative-analysis-evaluation|Comparative Analysis Highlighting Evaluation (Table 3)]].

### Q12. Which benchmark and safety sources ground the paper's references [18] to [57]?
> [!tip]- Answer
> Entries [18]-[19] and [36]-[37] cover agent safety, dangerous capabilities, sabotage, and safety cases. Entries [21]-[29] list code, medical, legal, and finance benchmarks such as HumanEval, AgentBench, LawBench, and FinanceBench, while [32]-[34] address contamination with LiveBench and LiveCodeBench. Entries [38]-[45] cover learning from experience and self-refinement, and [46]-[57] cite TDD, BDD, review methods, AgentOps, and LLM-as-a-judge work. See [[wiki/12-references-part-1|References Part 1 — [18] Tang et al. onward]].

### Q13. What does the closing bibliography [58] to [87] contain?
> [!tip]- Answer
> Entries [58]-[60] cite LLM-as-a-judge effectiveness, human oversight, and overconfidence studies. Entries [61]-[69] list compliance and evaluation resources such as the Compl-AI EU AI Act suite, RAGChecker, and safety benchmarks, while [70]-[77] add guides and agent benchmarks like AgentBoard and PlanBench. Entries [79]-[87] cite agent systems and methods including web navigation, RLHF, multi-agent collaboration, and eval FAQs, with no new findings beyond citation details. See [[wiki/13-references-part-2|References batch 2 (Elangovan, Xu et al. onward)]].

### Q14. A team runs only static pre-deployment pass rates with an unchecked AI judge and never links findings to fixes. What do you recommend and why?
> [!tip]- Answer
> Recommend keeping the static suite as a repeatable baseline but adding per-slice step-level checks, small signal-triggered probes for drift and incidents, and shadow then canary online checks with rollback. Recommend hybrid judging with escalation on uncertainty or harm plus regular calibration, and closing the loop by tying each slice finding to a smallest-effective versioned change with re-evaluation and safety-case updates. This restores diagnosis, adaptivity, oversight, and traceability without losing comparability. See [[wiki/08-evaluation-cases-benchmark-expert|Evaluation Cases: Benchmark, Expert-Curated, Offline/Online Evaluation and Improvement]].
