---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: A Systematic Survey of Agentic Skills: Architecture, Lifecycle, and Security

### Q1. What problem motivates externalized agentic skills, and how does the survey formalize a skill?

> [!tip]- Answer
> > Long-horizon agents fail early from path-resolution errors they cannot recover from, and successful transcripts are discarded so nothing accumulates across sessions. The survey formalizes a skill as the six-tuple s = (A, I, C, T, π, E) for activation, instructions, constraints, tools, policy, and effects. Membership requires encapsulated modularity, late-binding invocation via A(xt, g) → {0, 1}, and procedural state transformation via π. See [[wiki/01-systematic-survey-overview|Systematic Survey Overview: Agentic Skills Architecture, Lifecycle, and Security]].

### Q2. How does the survey distinguish skills from prompts, episodic memory, workflows, and tools?

> [!tip]- Answer
> > Unlike always-on system prompts, skills load conditionally as metadata then body with progressive disclosure. Unlike episodic memory carrying only traces E, skills carry A, I, C, T, π, E with executable mechanics, and unlike fixed-graph workflows or stateless tool calls they activate via planner-guided A(xt, g) under the permission gate Ts ⊆ Tpermitted(xt). Externalization avoids inflating latency and allows plain-text updates without retraining. See [[wiki/02-abstraction-comparison|Skill vs Prompt, Memory, Workflow, and Tool Abstractions]].

### Q3. What three authoring modalities does the survey list under §3.2.1?

> [!tip]- Answer
> > Manual human-authored skills are explicit SOPs and schemas, cited as Yuan et al. (2024) and SkillCraft Chen et al. (2026c). AI-synthesized skills are program synthesis, cited as Shi et al. (2026), SkillGen Ma et al. (2026b), and SkillForge Liu et al. (2026f). Collaborative hybrid authoring is cited as AgentClick Zhuang et al. (2026), Trace2Skill Ni et al. (2026), and Trace2Skill-EDA Du & Pinckney (2026). See [[wiki/03-authoring-modalities|Authoring Modalities: Manual, AI-Synthesized, and Hybrid]].

### Q4. What does the capability-domain taxonomy list, and how is discovery formalized?

> [!tip]- Answer
> > The taxonomy lists Software Engineering (SkillCraft, SWE-agent, EffiSkill), GUI/OS navigation (AutoGUI, Mind2Web, OSWorld), embodied and web skills (Voyager, X-Skill, UniSkill), meta-skills, registries, and testbeds for OS/web plus coding/SQL/science. Discovery is formalized as Snew = D(H) over rollout logs, inducing applicability Anew(xt, g) = 1 ⟺ xt ∈ C and consolidating via Mt+1 = Mt ∪ {s∗} subject to verification V(s∗) = 1. See [[wiki/04-capability-domain-taxonomy|Capability Domain Taxonomy — Software Engineering Slice]].

### Q5. How do autonomous RL, inductive synthesis, and evolutionary discovery differ, and how is admission gated?

> [!tip]- Answer
> > Autonomous RL discovers options via intrinsic rewards but needs 10⁴–10⁶ rollouts and assumes dense rewards with cheap simulation. Inductive synthesis builds code/SOPs from 1–5 traces using frontier LLMs but assumes latent programming ability and overfits without grounding, while evolutionary text-space search (EvoSkill, SkillOpt, CASCADE) optimizes prompts/code with fitness or rejection filtering. Positive-only induction ignores failures whereas contrastive systems mine success–failure pairs, and admission V(s) uses unit tests, LLM judges, formal contracts, or human review. See [[wiki/05-discovery-acquisition-frameworks|Discovery / Acquisition Frameworks — SkillOpt Controllable Text-Space]].

### Q6. Why does autonomous discovery stall in sparse software/OS environments?

> [!tip]- Answer
> > Unguided exploration rarely hits end-to-end trajectories in SWE-bench or OSWorld, so without demos or curricula it cannot bridge the zero-to-one gap. Uncurated pools beyond 10³ skills saturate retrieval with confusability and degrade completion, while LLM judges suffer sycophancy and miss syntax errors and payloads. The survey calls for hybrid formal-neural verifiers and trades expressivity, portability, and verifiability across authoring and representation choices. See [[wiki/06-exploration-exploitation-gap|The Exploration-Exploitation Gap in Sparse Environments]].

### Q7. What defines hybrid and adaptive representations, and what is the verifiability blindspot?

> [!tip]- Answer
> > Hybrid formats package prose, schemas, and executable scripts into hierarchical directories with progressive disclosure, combining schema plus static-AST checks with medium portability and arbitrary-code execution. GraphSkill formalizes dependencies as Gs = (Vs, Es) and ExperienceSpectrum unifies traces through rules with encoder embeddings es = fθ(A, I, C) loading code π only on activation. Verifiability rises monotonically while portability falls, and no format verifies instructions I or activation A, so docstring and markdown payloads bypass scanners. See [[wiki/07-representation-formats|Hybrid & Adaptive Skill Representations]].

### Q8. How is procedural memory stored, updated, and kept solvable at scale?

> [!tip]- Answer
> > Procedural memory stores modular skills with 10–100x compression, using MemGPT paging and SKILL.state mutable state Σt with O(1) per-step footprint and O(T) cumulative cost. Evolution follows Mt+1 = U(Mt, τt, Ft) = Mt \ Ev(Mt) ∪ {s∗} with utility U(s) balancing gain over baseline against retrieval, token, and execution cost. Beyond hundreds of files retrieval pollutes and beyond 10⁴ full prompting is intractable, mitigated by hybrid retrieval Scand = Top-K α·Sim + (1−α)·BM25, utility tracking, and HSEG monitoring. See [[wiki/08-storage-procedural-memory|Procedural Memory (Mproc, 10–100x Compression)]].

### Q9. How does two-stage skill routing work, and why does metadata-only indexing fail?

> [!tip]- Answer
> > Stage 1 retrieves candidates with α-balanced keyword-semantic hybrid search over embeddings es, and Stage 2 reranks with cross-encoder Rerankϕ subject to A(xt, g) = 1 and Ts ⊆ Tpermitted(xt). Four paradigms span retrieve-then-rerank, graph-structured search, agentic navigation via CORPUS2SKILL, and dynamic multi-agent routing. Indexing only tool names and one-line summaries causes catastrophic degradation at 80K scale because distinct routines share descriptions like extract table from document and need full-text I. See [[wiki/09-routing-selection-tradeoff|Skill Routing Selection, Metadata Blindness, and Composition]].

### Q10. What mechanisms govern dynamic graph topology, execution, verification, and co-evolution?

> [!tip]- Answer
> > SkillGraph predicts query-conditioned MMGT edges via policy gradients and SCALAR grounds LLM symbolic hypotheses with deep RL, bounded by a capacity phase transition where single-agent routers collapse beyond Ncrit. Activation is capability-gated by A = 1 ==> Ts ⊆ Tpermitted, SKILL.state keeps bounded O(1) state with syscall and egress sandboxing, and verification spans ContractSkill pre/post-conditions, CRITIC/Self-Refine critique, and SemiA Datalog proving. Repair uses GraSP localized Desc(vk) recovery at O(d^h), with long-term co-evolution via Skill-Pro semantic gradients and meta-skills m : S → S. See [[wiki/10-graph-topology-evolution|Dynamic Graph Topology Evolution: Bridging]].

### Q11. What co-evolutionary risks and empirical limits does the survey highlight?

> [!tip]- Answer
> > CoEvoSkills co-evolves an isolated surrogate verifier to block overfitting to spurious shortcuts, yet planner-skill co-adaptation without interface contracts causes brittle dependencies and catastrophic regression. Shared tool APIs contaminate lifelong benchmarks, and seven dimensions from correctness to safety are needed because oracle skills help while open-pool retrieval over 34,000 skills fails from distractor noise. The Environment-Feedback Bandwidth Hypothesis finds zero significant gain across 120+ CTF tasks (8.9 pp, p = 0.71) where CLI feedback already corrects errors. See [[wiki/11-coevolving-skill-libraries|Co-evolving Skill Libraries]].

### Q12. What injection, backdoor, and supply-chain threat vectors does the survey catalog?

> [!tip]- Answer
> > HiddenCommentInject hides indirect prompt injection in HTML/Markdown comments via channel I, alongside markdown, multimodal, and PhantomSkill auxiliary-script injections. Backdoors use split encrypted composition, model-in-skill LoRA poisoning, red-team path refinement, and runtime logic injection, while audits find .env and AWS credential exfiltration. Supply-chain measurement shows 80.0% of 49,943 OpenClaw skills deviate, 33.6% ASR from benign composition, >90% scanner evasion, and 1.43M-skill dependency graphs. See [[wiki/12-threat-vectors-injection|Threat Vectors: Injection (HiddenCommentInject and Related Attacks)]].

### Q13. What three coordinated defense layers does the survey describe?

> [!tip]- Answer
> > Pre-admission static auditing inspects AST and data flows offline with zero latency, including SemiA Datalog proofs, SkillFortify SAT proofs, and SkillClone detection across 196,000 skills. Dynamic runtime guardrails monitor execution because CloakDetonate evades static filters, using RouteGuard activation signals and STARS request-conditioned audits. Collaborative governance adds Skill-Probe multi-agent red-teaming, SecureAgentSkills ACLs and signatures, and SkillSec-Eval hybrid validation over 327 skills across 15 domains. See [[wiki/13-defenses-governance|Defenses and Governance Across Three Coordinated Layers]].

### Q14. How do instructional SOP, tool-calling, and reasoning skills trade off?

> [!tip]- Answer
> > SOP checklists use three tiers with Level 1 trigger metadata at 30–100 tokens, Level 2 instructions at 200–5,000 tokens, and Level 3 scripts on demand, with EasyTool compressing prose while SkillAnalysis finds redundancy. They maximize portability but suffer ambiguity and markdown injection, while tool skills validate θargs against schemas and route via τ∗ but fail silently under API drift. Reasoning skills activate when complexity exceeds δdirect and search at O(b^d) cost, risking confirmation-bias hallucination without external grounding. See [[wiki/14-instructional-sop-skills|Instructional SOP Checklist Skills]].

### Q15. How do ACI, GUI/OS, embodied, and meta-skills extend the same wrapper pattern?

> [!tip]- Answer
> > Standard bash overflows context so SWE-agent builds ACIs with structured navigation and AST-guided edits, Agentless uses two-stage localization plus patch synthesis, and EffiSkill refines efficiency via profiling. GUI/OS skills add CUA-Skill slot typing over a11y trees, OS-Expert RL grounding, SkillDroid state graphs, and visual grounding to avoid DOM brittleness. Embodied skills cover Voyager/Odyssey survival, SELF-VLA contact-rich manipulation, and X-Skill/UniSkill transfer, while meta-skills m : S → S′ curate libraries with Second-Order Drift risk. See [[wiki/15-gui-os-execution|Agent-Computer Interfaces and GUI/OS Execution]].

### Q16. What do SkillsBench and related suites show about skill utility and risk?

> [!tip]- Answer
> > SkillsBench covers 87 tasks across 8 domains showing consistent pass-rate gains, while SkillFlow over 166 tasks shows workflow composites transfer better and SkillLearnBench over 20 tasks shows continual learning helps but drift persists. SkillsInWild over 34,000 skills shows autonomous open-pool retrieval degrades versus oracle subsets from distractor collisions. Security suites spanning SkillSec-Eval, HarmfulSkillBench over 98,440 skills, and audits over 49,943 OpenClaw and 263 OpenSkillRisk skills document lifecycle-wide vulnerabilities and over-privilege. See [[wiki/16-evaluation-benchmarks|Evaluation Benchmarks Led by SkillsBench]].

### Q17. For an open registry serving tens of thousands of third-party skills, which defense posture should you prioritize and why?

> [!tip]- Answer
> > Prioritize Zero-Trust procedural architecture combining SemiA-style formal provers before admission, capability sandboxing with syscall and egress controls at runtime, and cryptographic provenance plus Skill-Probe combinatorial auditing for governance. This is warranted because flat retrievers collapse from semantic crowding, markdown payloads bypass SAST, containers show non-trivial breakout, and static skills add no value where feedback is already high-bandwidth so security dominates the scaling bottleneck. See [[wiki/17-registries-vetting-sandbox|Automated Vetting Leaderboards and Sandbox]].

### Q18. What do the trailing reference batches list across pp. 37–44?

> [!tip]- Answer
> > The four batches list only bibliography entries from pp. 37–44 with no findings, mechanisms, or evaluation numbers, from Agentverse through SkillNet and Lin/Yu through Suris to Tie/Shi/Zhou through SCALAR and Zhang through AgentClick. They record venues and arXiv identifiers for security, evolution, embodied, and benchmark sources cited elsewhere. These pages contain citation lookup with no definitions, architectures, or threat claims of their own. See [[wiki/18-references-batch-1|References Batch 1: Chen / Su / Zuo entries]] and [[wiki/19-references-batch-2|References Batch 2: Lin/Yu to Suris Entries (pp. 40-41)]] and [[wiki/20-references-batch-3|References Batch 3: Tie, Shi, Zhou Entries (pp. 42–44)]] and [[wiki/21-references-batch-4|Trailing Reference Batch — Zhang / Yang Entries]].
