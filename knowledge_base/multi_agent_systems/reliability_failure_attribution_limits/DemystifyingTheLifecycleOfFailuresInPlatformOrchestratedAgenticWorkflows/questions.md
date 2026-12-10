---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows

### Q1. What is the paper's failure-lifecycle thesis, and what is the AgentFail dataset?

> [!tip]- Answer
> The paper presents an empirical study of platform-orchestrated agentic workflows from a failure-lifecycle perspective, aiming to characterize failure manifestations, identify underlying root causes, and examine corresponding repair strategies. Failures propagate across heterogeneous nodes through natural-language interactions, tool invocations, and dynamic control logic, which makes attribution and repair particularly challenging. AgentFail is the supporting dataset of 307 real-world failure cases collected from two representative platforms (Dify and Coze). See [[wiki/01-lifecycle-overview|Lifecycle Overview]].

### Q2. In the Iceland travel-constraints example, what goes wrong during Stage 1 (Error Exposure)?

> [!tip]- Answer
> The task of planning Iceland travel in July 2025 is decomposed into searching tourism activities, checking July weather, and querying transportation options. Stage 1 outputs non-summer activities including aurora observation and glacier hiking, even though later iterates state that July Iceland has almost no nighttime darkness and good summer driving conditions. The error propagates undetected into a final itinerary recommending evening aurora-viewing excursions that violate the time constraints. See [[wiki/02-error-exposure-stage|Travel Constraints Stage 1: Error Exposure]].

### Q3. What root cause is assigned to the Iceland example, and how does the repaired prompt fix it?

> [!tip]- Answer
> The failure is attributed to F1.5 Poor prompt design (lack of decomposition instructions), since the planning agent overlooked travel-time feasibility during task decomposition. The repaired prompt recasts the agent as a problem-decomposition expert that must first identify implied feasibility factors such as seasonal and daylight constraints for July 2025. It then filters activities by seasonal feasibility and plans transportation only for feasible activities, yielding the correct answer. See [[wiki/02-error-exposure-stage|Travel Constraints Stage 1: Error Exposure]].

### Q4. Why is repairing agentic failures harder than traditional software repair, and what gap does prior work leave?

> [!tip]- Answer
> Traditional software has deterministic logic and well-defined control flows, while agentic workflows are LLM-driven and dynamic, with traces entangling natural-language prompts, multi-step agent communications, and tool-invocation records whose ambiguity complicates attribution. Fixes go beyond code changes and may require prompt refinement or workflow restructuring, as in the example tracing 7 node dependencies to a planning-agent decomposition error. Prior localization methods (FAMAS, AgenTracer, Aegis, Maestro) are optimization-based without explaining failure mechanisms, and prior taxonomies (MASFT, Lu et al., Zhu et al.) describe surface symptoms like "step repetition" without root causes or concrete repairs. See [[wiki/03-platform-tools-background|Platform Tools Background]].

### Q5. What are the six platform node types, and how are failures and root locations defined?

> [!tip]- Answer
> The node-based paradigm comprises Start and Termination, LLM and Agent, Knowledge, Logic and Control, Code and Template, and Tool and Integration nodes, with Start/Termination excluded from analysis as mere entry/exit markers. Any execution interrupt counts directly as a failure, while concluded executions are judged by Ground Truth Comparison (test-based verification or exact match) or Multi-LLM Judge (majority vote of independent LLM evaluators). A root location is a decisive action: replacing the wrong action with a correct one while keeping prior steps unchanged flips failure to success, with the earliest such action chosen when several exist. See [[wiki/04-qualitative-analysis-method|Qualitative Analysis Method]].

### Q6. What does each AgentFail instance contain, and what is the dataset's scale?

> [!tip]- Answer
> Each instance bundles a real-test-case query, the full conversational failure log, the workflow and configuration (orchestration structure plus per-node prompts, code, and tool settings), and annotations covering root location, taxonomy labels, causal explanation, and repair strategy. AgentFail contains 307 failure logs from ten platform-orchestrated workflows (five each from Dify and Coze) drawn from 1,387 test cases, split into 293 run-derived and 14 community-contributed logs. Tasks span code generation, program repair, product QA, travel, deep research, market research, and industry analysis. See [[wiki/04-qualitative-analysis-method|Qualitative Analysis Method]].

### Q7. How diverse is the system selection, and what do the manifestation statistics show?

> [!tip]- Answer
> Systems span software development, information insight, task planning, and question answering, mixing platform templates with user-defined systems across serial, parallel, branching, looping, and hybrid structures. Logs come from reproduced open-source community reports plus controlled runs over public datasets (HumanEval, TravelPlanner) and hand-crafted sets, annotated via three-expert Grounded Theory consensus. LLM & Agent nodes cause over half of all failures, followed by logic & control and knowledge nodes, while code/template nodes are negligible. In 32% of failures the root node differs from the symptom node, over 10% propagate more than 40% of workflow length, and non-locality reaches about 40% for LLM & Agent and 45% for Logic & Control nodes. See [[wiki/05-system-selection-failure-taxonomy|System Selection and Failure Taxonomy Setup]].

### Q8. How does the two-step automated failure attribution pipeline work, and how well does it perform?

> [!tip]- Answer
> Step 1 (Fine-grained Analysis) jointly examines the failure trajectory and workflow configuration — agent interactions, control flows, and intermediate outputs — to narrow down a small set of candidate suspicious nodes. Step 2 (Root Location Detection) performs re-rollout counterfactual verification, replacing each candidate's outputs with Oracle Generator corrections while holding the rest fixed, and the earliest node whose correction turns failure into success is the root. Adding re-rollout verification raises attribution accuracy from 46.3% to 65.8%, because cross-node dependencies and long-range propagation otherwise mislead one-shot attribution toward nearby but non-causal nodes. See [[wiki/06-fine-grained-analysis-steps|Fine-Grained Analysis Steps]].

### Q9. What is the structure of the repair-oriented root-cause taxonomy, and what does automated identification achieve?

> [!tip]- Answer
> The taxonomy has three layers: the system abstraction level (agent, structure, platform), concrete root causes (F1.x agent-level, F2.x structure-level, F3.x platform-level), and mapped repair strategies — unlike manifestation-only labels such as "step repetition". Agent-level failures dominate, led by F1.4 knowledge/reasoning limitations and F1.5 poor prompt design; structure-level centers on F2.1 missing input verification and F2.2 unreasonable node dependency; platform-level F3.1/F3.2 is smallest. An LLM root-cause analyst scores 9.6% with neither location nor taxonomy, 27.4% with taxonomy alone, 22.8% with location alone, and 45.6% with both — showing identification is fundamentally semantic reasoning, where taxonomy alone beats location alone. See [[wiki/06-fine-grained-analysis-steps|Fine-Grained Analysis Steps]].

### Q10. Under what condition does root-cause identification peak, and how do the F1.2/F1.4 repair examples work?

> [!tip]- Answer
> The best 45.6% accuracy requires taxonomy and failure location together, since taxonomy defines the space of plausible mechanisms while location grounds reasoning in concrete traces — and the 45.6% ceiling itself shows how challenging the task is. Response format errors (F1.2) from misaligned output formats are repaired by adding a format verification module, e.g. fixing a knowledge-base answer that ignored the requested JSON format. Knowledge/reasoning limitations (F1.4) from insufficient model capability are repaired by model upgrade or augmentation, e.g. replacing GPT-3.5's generic debugging advice with GPT-4/Claude-Sonnet-4. See [[wiki/07-evaluation-results|Evaluation Results]].

### Q11. How do repair success and new-failure rates vary with guidance, node type, and root cause?

> [!tip]- Answer
> A four-expert staged repair team (inspired by SWE-agent and Agentless) achieves 16.3% success with 13.9% new failures using neither location nor root cause, 34.9%/8.4% with location only, and 66.8%/2.8% with both — new failures measured by re-running the 1,080 originally passing inputs. Formatting (F1.2) and encoding (F1.6) causes repair even unguided, while semantic causes like F1.5 poor prompt design degrade sharply without root-cause info and with greater root-to-symptom distance. Node repairability ranks code & template 100%, knowledge 78.3%, logic & control 75.9%, tool & integration 61.8%, and LLM & Agent 60.8%. See [[wiki/08-workflow-repair|Agentic Workflow Repair]].

### Q12. What local-check and progressive-design mitigations does the paper recommend?

> [!tip]- Answer
> Secondary validation agents or alternative-tool paths catch problems locally before they propagate across the workflow, explicitly addressing F2.4 faulty conditional judgment — though comprehensive checks add overhead, so robustness must be balanced with efficiency. Progressive workflow design starts with simple serial or parallel flows and gradually introduces complex patterns, addressing F2.2 unreasonable node dependency and F2.3 loops and deadlock. Together with modular prompt design and explicit validation, these form the paper's practical guidelines for building robust platform-orchestrated workflows. See [[wiki/09-validation-mitigation|Secondary Validation Agents and Alternative-Tool Mitigations]].

### Q13. What does the bibliography cover, and what is reference [21]?

> [!tip]- Answer
> The chunk lists 35 numbered references spanning multi-agent failure analysis ([1], [9], [24], [33]–[35]), frameworks ([2], [4], [7], [29], [30], [15]), platforms ([5] Coze, [6] Dify, [20] n8n), benchmarks ([3] HumanEval, [14] SWE-bench, [19] GAIA, [31] TravelPlanner, [32] SWE-agent), and methods ([10] Glaser and Strauss Grounded Theory, [11] LLM-as-a-judge, [28] Wong fault-localization survey). Reference [21] is the Ninja-X Team (2024) Ninja-X-DeepResearch Hugging Face dataset used as a deep-research task source. The bibliography therefore grounds the dataset choices, attribution baselines, and evaluation methods used throughout the study. See [[wiki/10-references|References]].

### Q14. Your team can harden only two node types against future failures — which should you pick, and why?

> [!tip]- Answer
> Harden the LLM & Agent and Tool & Integration nodes first, because they combine the highest failure origination with the lowest repairability: LLM & Agent nodes cause over half of all failures yet repair at only 60.8%, and tool/integration nodes repair at just 61.8%. By contrast, code & template (100%), knowledge (78.3%), and logic & control (75.9%) nodes are already reliably fixable with specifications and automated checks. Spending limited effort on modular prompts, explicit validation, and fallback paths for the two high-risk node types therefore buys the largest reliability gain per the study's measurements. See [[wiki/08-workflow-repair|Agentic Workflow Repair]].
