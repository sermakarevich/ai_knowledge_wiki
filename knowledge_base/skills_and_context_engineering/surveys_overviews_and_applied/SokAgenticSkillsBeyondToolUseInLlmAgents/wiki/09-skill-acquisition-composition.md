> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Acquisition and Composition
**In one sentence:** Skills are acquired via demonstration distillation, self-practice and exploration, curriculum and feedback, and meta-skill bootstrapping, then combined at runtime through hierarchical decomposition, embedding or LLM-mediated routing, and failure-recovery mechanisms.
## Key points
- Manual skill creation costs human labor to create, test, and maintain, but yields skills grounded in domain expertise that can be audited before deployment.
- Demonstration distillation abstracts observed trajectories (human demonstrations, expert agent traces, or the agent's own successful completions) into reusable procedures, e.g. AgentTuning distilling GPT-4 trajectories into Llama and FireAct fine-tuning on ReAct-style trajectories.
- Self-practice (Voyager's propose-attempt-evaluate-store loop, Reflexion's verbal self-reflection, AutoGPT's autonomous sub-goals, DECKARD's language-guided world models) enables continual learning without supervision but risks converging on locally optimal or environment-exploiting procedures.
- Curriculum ordering (Skill-it!) improves sample efficiency over random ordering, while feedback choice trades quality against scalability: human feedback is high-quality but expensive, AI judges are scalable but miss subtle errors, and reward models generalize from limited human data but invite reward hacking.
- Meta-skills generate new skills from existing ones (Self-Instruct bootstrapping from a seed set, CREATOR creating tools on demand, Eureka generating reward functions), and closed-loop self-evolving libraries risk a quality ceiling and error propagation without external grounding.
- Runtime composition uses hierarchical decomposition (planner routing sub-tasks to skills, e.g. HuggingGPT at the tool level), two routing strategies (embedding-based retrieval as in Voyager and AppAgent; LLM-mediated routing via progressive disclosure), or a hybrid of both, plus conflict resolution, failure recovery (LATS tree-search backtracking, Reflexion verbal reflection), and multi-agent sharing (MetaGPT, AutoGen, ProAgent).
- Recovery treated as a first-class skill carries a governance requirement (recovery skill at least as trusted as the failed skill) and shared repositories introduce cross-agent risk (a compromised shared skill affects all consumers).
---
## Demonstration distillation
**Covers:** §6.2

Demonstration distillation "extracts reusable procedures from observed trajectories" whose input "may be human demonstrations [39], expert agent traces [41], or successful task completions from the agent itself [33]." The key challenge is generalization: "a trajectory that solved one specific instance must be abstracted into a skill that handles the broader class."

| System | What is distilled | Into what |
|---|---|---|
| AgentTuning [41] | Interaction trajectories collected from GPT-4 across diverse agent tasks | Fine-tuned Llama models (procedural knowledge into model weights) |
| FireAct [43] | ReAct-style trajectories | Fine-tuned language models with internalized reasoning-acting pattern |

Manual construction (preceding fragment): skills cost "human labor to create, test, and maintain, but the resulting skills are grounded in domain expertise and can be audited before deployment."

## Self-practice and exploration
**Covers:** §6.3

Self-practice "allows the agent to discover and refine skills through autonomous interaction with the environment":

- Voyager [33]: "curriculum-driven exploration loop: the agent proposes tasks, attempts them, evaluates success, and stores verified solutions as skills."
- Reflexion [35]: "refines agent behavior through verbal self-reflection: after a failed attempt, the agent generates a textual analysis of what went wrong and uses this analysis to guide the next attempt"; it "does not explicitly produce persistent skills" but the mechanism "can be viewed as transient skill refinement within an episode."
- AutoGPT [65]: "popularized the paradigm of fully autonomous agents that set their own sub-goals and practice iteratively, though without explicit skill persistence across sessions."
- DECKARD [48]: "combines language-guided world models with embodied exploration, imagining and evaluating plans before executing them in game environments."

Risk stated verbatim: "The self-practice mode enables continual learning [66] without human supervision but introduces quality risk. Without external verification, agents may converge on locally optimal but globally suboptimal procedures, or worse, on procedures that succeed through exploitation of environment quirks rather than genuine task completion."

## Curriculum and feedback
**Covers:** §6.4

- Curriculum: "Skill-it! [38] provides a theoretical framework for curriculum design in skill learning, demonstrating that training on an ordered sequence of skills improves sample efficiency compared to random ordering."
- Feedback sources: "humans (corrections, preferences), AI judges (LLM-based evaluators), or reward models trained on human preferences."
- Trade-off stated verbatim: "human feedback is high-quality but expensive, AI judges are scalable but may miss subtle errors, and reward models generalize from limited human data but can be exploited through reward hacking."

## Meta-skills and self-evolving libraries
**Covers:** §6.5

"The most autonomous acquisition mode uses meta-skills (Pattern-6) to generate new skills from existing ones. A meta-skill might analyze an agent's failure cases, identify missing capabilities, and generate candidate skills to fill those gaps."

| Mechanism | Behavior in chunk |
|---|---|
| Self-Instruct [55] | Uses "an LLM to generate new instruction-following examples from a seed set, effectively bootstrapping a skill library from a small initial collection" |
| CREATOR [56] | "enables LLMs to create new tools on demand" |
| Eureka [47] | "generates reward functions that parameterize robotic skills" |

"Self-evolving libraries combine meta-skill generation with automated quality assessment, creating a closed loop in which the skill library grows and improves without human intervention." Risk stated verbatim: "without external grounding, the library cannot exceed the capability of the meta-skill itself, and errors in early generations may propagate through subsequent ones" (the "quality ceiling problem").

## Skill composition and orchestration
**Covers:** §6.6–6.6.1 (Fig. 4)

"Individual skills rarely suffice for complex tasks. Fig. 4 illustrates the composition architecture," with "Tasks are matched to skills via embedding-based retrieval or LLM-mediated routing. Selected skills decompose hierarchically into sub-skills. Dashed arrows indicate failure recovery paths that trigger re-retrieval or alternative skill selection."

### Hierarchical skill structures
Example hierarchy: high-level skill ("deploy a web application") invokes mid-level skills ("set up database," "configure server," "run tests"), which invoke low-level skills ("execute SQL migration," "write Nginx config"). "This hierarchical structure mirrors the option framework in reinforcement learning [10], where temporally extended actions (options) compose atomic actions into reusable behavioral modules." In LLM agents this is "typically managed through a planning layer that decomposes tasks and routes sub-tasks to appropriate skills"; "HuggingGPT [4] demonstrates this at the tool level, using an LLM planner to decompose requests into sub-tasks routed to specialized Hugging Face models."

### Runtime skill selection and routing
"When multiple skills could apply to a given context, the agent must select the most appropriate one. Two routing strategies dominate:"

- "Embedding-based retrieval: The task description is embedded and compared against skill description embeddings. The top-k matching skills are loaded into the context window for the agent to evaluate. Voyager [33] and AppAgent [39] use this approach."
- "LLM-mediated routing: The agent itself reasons about which skill to invoke, based on skill metadata loaded through progressive disclosure (Pattern-1). This approach is more flexible than embedding retrieval but consumes additional inference tokens and is subject to the agent's reasoning quality."

"Hybrid strategies combine both: embedding retrieval narrows the candidate set, and the agent's reasoning selects the final skill. This two-stage approach balances recall (embedding search surfaces relevant candidates) with precision (LLM reasoning evaluates fit)."

### Skill conflict resolution
"When multiple skills are simultaneously applicable (C1 (o, g) = 1 and C2 (o, g) = 1), the agent requires a tie-breaking mechanism. Current systems typically rely on ranking heuristics such as embedding similarity or ad hoc LLM judgment, but they lack an explicit conflict-resolution policy. A principled approach, analogous to method specificity in HTNs [28] or rule priority in production systems, remains an open research problem."

### Failure recovery
"When the termination condition T signals failure, a recovery skill is invoked to diagnose the cause and decide whether to retry, backtrack to a prior state, or escalate to an alternative strategy."

- "LATS [54] implements recovery through tree search: when a branch fails, the system backtracks and explores alternative action sequences."
- "Reflexion [35] uses verbal reflection as a recovery mechanism, generating natural-language analysis of failures that guides subsequent attempts."

Governance note: "Treating recovery as a first-class skill has governance implications: the recovery skill must be at least as trusted as the skill it is recovering, since it operates in the same execution context and may need to undo or compensate for the failed skill's actions."

### Multi-agent skill sharing
"In multi-agent systems, skills can be shared across agents through common skill repositories":

- "MetaGPT [6] assigns specialized roles (product manager, architect, engineer) to different agents, each equipped with role-specific skills that compose into a software development workflow."
- "AutoGen [7] enables multi-agent conversations where agents with different skill profiles collaborate through structured dialogue protocols."
- "ProAgent [67] builds proactive cooperative agents that anticipate teammates' actions and adapt their skill execution accordingly."

"This enables division of labor: different agents specialize in different skill sets, and tasks are routed to the agent with the most relevant skills. However, shared skill repositories introduce cross-agent security concerns (§7): a compromised skill in a shared repository affects all agents that consume it."
**Covers:** §§6.2–6.6.1 (skill acquisition and composition; §7 threat-model fragment present in chunk but covered by page 10)
