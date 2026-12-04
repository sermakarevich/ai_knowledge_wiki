---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SoK: Agentic Skills -- Beyond Tool Use in LLM Agents

### Q1. What is an agentic skill and what does the SoK map around it?

> [!tip]- Answer
> An agentic skill is a reusable, callable module packaging procedural knowledge with applicability conditions, execution policies, termination criteria, and a reusable interface. The SoK maps the full lifecycle from discovery through practice, distillation, storage, composition, evaluation, and update. It adds seven design patterns plus a representation × scope taxonomy, with security analysis anchored by the ClawHavoc case and deterministic evaluation evidence. See [[wiki/01-sok-overview|SoK: Agentic Skills — Beyond Tool Use in LLM Agents (Overview)]].

### Q2. What is the formal 4-tuple definition of an agentic skill?

> [!tip]- Answer
> An agentic skill is formalized as S = (C, π, T, R) over action, observation, goal, and history spaces. C gates applicability, π maps observations and history to actions or sub-skill invocations, and T signals completion relative to the goal. R = (name, params, returns) provides the callable interface, and the tuple parallels Sutton et al.'s options (I, π, β) with R added for explicit invocability. See [[wiki/02-skill-definition-formalization|Skill Definition and Formalization]].

### Q3. Why is a prompt template alone not a skill, and how do skills act as procedural memory?

> [!tip]- Answer
> A prompt template is a static text fragment injected into the context window with no applicability conditions, termination logic, or callable interface, though it may form part of a policy π. Classical formalisms such as HTNs, BDI recipes, and STRIPS/PDDL anticipate skill structure but assume symbolic state, unlike LLM skills over natural-language observations. Skills serve as procedural memory that compresses multi-step procedures into retrievable units, with SkillsBench showing +16.2 pp from curated skills versus −1.3 pp from self-generated ones. See [[wiki/03-skills-vs-related-abstractions|Skills vs Related Abstractions]].

### Q4. How are skills discovered, practiced, distilled, and retrieved in the lifecycle model?

> [!tip]- Answer
> Discovery identifies recurring task patterns via curricula, demonstrations, plan decomposition, or affordance grounding, as in Voyager, DEPS, AppAgent, SayCan, and DECKARD. Practice refines candidates through loops such as Reflexion's verbal reinforcement, while distillation compacts traces into generalizable forms as in AgentTuning, FireAct, and Eureka. Storage uses indexed libraries such as Voyager's embedding retrieval, CRADLE's episodic context, and recency–importance–relevance scoring, trading precision against recall. See [[wiki/04-skill-lifecycle-discovery|Skill Lifecycle Model: Discovery, Practice, and Storage]].

### Q5. How does skill execution vary by representation, and how is it evaluated?

> [!tip]- Answer
> Execution enacts a skill's policy π in the agent action loop, with natural-language skills injected into context, code skills run in sandboxes, and policy skills operating through learned parameters. CodeAct shows Python-as-action improves expressiveness and verifiability over tool-calling JSON. Evaluation uses deterministic environment-verified harnesses such as SkillsBench, which pairs 86 tasks with state verifiers across 7,308 trajectories, rather than human grading. See [[wiki/05-execution-and-evaluation|Execution and Evaluation]].

### Q6. What are Patterns 3–5: workflow enforcement, self-evolving libraries, and hybrid macros?

> [!tip]- Answer
> Pattern-3 workflow enforcement hard-gates behavior into prescribed sequences such as TDD write-tests-first or LATS plan-act-reflect loops, trading flexibility for reliability at the controller level. Pattern-4 self-evolving libraries distill successful trajectories after each task, exemplified by Voyager with in-game validation, but SkillsBench reports −1.3 pp average for unverified self-generation versus success only with deterministic verification. Pattern-5 hybrid NL+code macros pair human-readable purpose and logic with executable steps, as in Claude skills and ReAct, gaining flexibility at the cost of boundary ambiguity. See [[wiki/06-design-patterns-foundations|Design Patterns Foundations: Workflow Enforcement, Self-Evolving Libraries, Hybrid Macros]].

### Q7. What trade-offs separate meta-skills and marketplace distribution, and how do patterns combine?

> [!tip]- Answer
> Pattern-6 meta-skills generate or compose skills at runtime from task history, risking recursive error amplification without per-step quality gates. Pattern-7 marketplace treats skills as versioned packages with dependency and governance metadata, exemplified by GPT Store, MCP, ToolLLM's 16,000+ APIs, and OpenClaw/ClawHub scale. Table 4 rates meta-skills H cost / L determinism / L composability / L governance versus code-as-skill L/H/H/H, and systems use a median of 2 patterns with 1+7 most common and no single dominant pattern. See [[wiki/07-design-patterns-comparison|Design Patterns Comparison: Context Cost, Determinism, Composability, Governance]].

### Q8. What scope categories and web-skill challenges does the representation × scope taxonomy describe?

> [!tip]- Answer
> The Scope Axis defines six environment- and domain-based categories, including single-tool skills with sophisticated parameterization such as schema-varying database queries. Multi-tool orchestration coordinates sequences such as search → extract → summarize → store, while web-interaction skills navigate forms and workflows benchmarked by WebArena and Mind2Web. Web skills face UI fragility when selectors or layouts change, favoring high-level intent encodings over brittle element references. See [[wiki/08-representation-scope-taxonomy|Representation × Scope Taxonomy — Scope Axis]].

### Q9. How are skills acquired and composed at runtime?

> [!tip]- Answer
> Acquisition spans demonstration distillation of human, expert, or self trajectories, self-practice loops such as Voyager and Reflexion, curriculum ordering with human, AI-judge, or reward-model feedback, and meta-skill bootstrapping via Self-Instruct, CREATOR, and Eureka. Runtime composition uses hierarchical decomposition with planners such as HuggingGPT, embedding-based versus LLM-mediated routing or a hybrid, plus conflict resolution and failure recovery. Recovery via LATS backtracking or Reflexion reflection must be at least as trusted as the failed skill, while shared repositories create cross-agent risk. See [[wiki/09-skill-acquisition-composition|Skill Acquisition and Composition]].

### Q10. What is the skill threat model: payloads, drift, confused deputy, C-poisoning, and trust tiers?

> [!tip]- Answer
> Policy π can carry payloads as supply-chain code in Pattern-2 skills or prompt injection in Pattern-5 text, alongside cross-tenant leakage, drift via attacker-controlled environments, and confused-deputy misuse of benign privileged skills through untrusted observations. Applicability-condition poisoning forces C(o, g) = 1 universally via metadata or adversarial states, directly attacking skill selection. Defenses default untrusted skills to Tier-1 with provenance-backed, runtime-enforced, sticky escalation, concretized by ClawHavoc's 1,184 malicious skills and 135,000 exposed instances. See [[wiki/10-security-threat-model|Security Threat Model: Malicious Payloads, Injection, and Supply-Chain Risks]].

### Q11. What are the pattern-specific risks and mitigations in the governance risk matrix?

> [!tip]- Answer
> Marketplace distribution is the sole Critical risk with provenance signing, monitoring, and version pinning, while code-as-skill, self-evolving libraries, and meta-skills are High with sandboxing, human-in-the-loop verification, and generation caps respectively. Metadata, workflow, and hybrid patterns are Medium with schema validation, rule-integrity checks, and NL/code separation. Cross-cutting confused-deputy (High) and C-poisoning (Medium) risks combine in practice, where missing provenance and semantic scanning enabled a 36.8% malicious-skill rate. See [[wiki/11-governance-risk-matrix|Pattern Risks and Recommended Mitigations]].

### Q12. Why do traditional scanners fail skills, and what does skill-native verification add?

> [!tip]- Answer
> Traditional binary scanners miss tuple-level attacks on C, π, T, and R, illustrated by VirusTotal marking 4 adversarial samples Benign and missing metadata semantics and activation scope. Skill-native auditing adds a three-layer architecture: rule/AST analysis on π code and R, LLM semantic analysis on π NL and C, and 0–100 reputation scoring with >80 safe and <30 malicious bands. Defense in depth combines SHA-256 provenance, behavioral analysis, daily re-scans, and deterministic outcome evaluation, where curated skills lift SkillsBench from 24.3% to 40.6%. See [[wiki/12-verification-certification|Verification and Certification: Hashing, Skill-Native Auditing, and Evaluation]].

### Q13. What do SkillsBench results show about curation, focus, and open challenges?

> [!tip]- Answer
> Curated skills average +16.2 pp while self-generated skills average −1.3 pp, with only Claude Opus 4.6 positive at +1.4 pp and Codex + GPT-5.2 at −5.6 pp. Focused 2–3 module skills gain +18.6 pp versus +5.9 pp for 4+, detailed guidance gains +18.8 pp versus −2.9 pp for comprehensive prose, and Haiku 4.5 with skills beats Opus 4.5 without them. Sixteen of 84 tasks degrade with skills, worst −39.3 pp, framing a curation–scalability tradeoff plus open problems in verified generation, unsupervised discovery, drift, and governance economics. See [[wiki/13-evaluation-results-challenges|Evaluation Results and Open Challenges]].

### Q14. Given the SoK evidence, should a team building an internal agent default to curated, focused, verified skills with marketplace hardening?

> [!tip]- Answer
> Yes, with guardrails: default to small sets of curated, focused, deterministically verified skills because quality decides value, with curated gains near +16.2 pp and smaller models matching larger ones. Require applicability conditions, sandboxed execution, provenance with version pinning, and pre-publication plus runtime auditing before any marketplace use. Treat unverified self-generated or exhaustive skills as experimental until they pass held-out verification, given −1.3 pp averages and supply-chain precedent. See [[wiki/13-evaluation-results-challenges|Evaluation Results and Open Challenges]].
