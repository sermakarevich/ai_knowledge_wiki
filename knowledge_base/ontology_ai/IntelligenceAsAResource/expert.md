> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Intelligence as a Resource

_Sébastien Krier (Google DeepMind, Dec 2026): intelligence as a resource via Drexler's CAIS and Drexler–Miller agoric systems, against creature and singleton-agent ontologies._

## Claims vs. evidence

**Claim 1: Dominant ontology distorts threat models and governance.**
The paper argues pre-LLM safety theory (Extropian/LessWrong lineage, Bostrom/Yudkowsky frames) primes researchers toward two attractors: AI as quasi-alien creature and AI as singular unitary rational agent.
Evidence is sociological and textual: Shoggoth meme, "biology of LLMs" language, Darwinian-competition talk, singleton/race/dealmaking/seed-AI vocabulary. Strong as diagnosis of discourse; weaker as causal claim that the frame _caused_ bad prescriptions rather than merely accompanied them.

**Claim 2: CAIS still fits frontier LLM systems.**
Deployed models are task-bounded services for clients; superintelligence is an ecosystem property from coordination of modular instances; control comes from segmentation, abstraction boundaries, least authority, monitoring, and audit.
Evidence is architectural and observational: post-training specialization, finite context, tool permissions, distillation, scaffolds (Claude Code, Antigravity, Harvey), multi-provider use, Mixture-of-Experts, compound systems (Zaharia et al.). Plausible but largely existence-proof rather than controlled comparison; no metric showing bounded services outperform monoliths at fixed capability.

**Claim 3: Singletons are not inevitable.**
Specialization and dispersed authority persist due to local knowledge, diminishing returns, verification bottlenecks, error isolation, coordination costs, Coasean firm limits, innovational complementarities, and model-supply economics (price/speed/accuracy, commoditization, weak appropriability, multi-homing).
Evidence mixes theory (Smith, Hayek, Coase, Simon, Bresnahan–Trajtenberg, Teece) with market anecdotes. Directionally convincing; lacks quantitative forecasts of concentration under frontier-training capex and inference-scale economies.

**Claim 4: Instrumental convergence is conditional, not inevitable.**
Bostrom–Omohundro drives hold only for a persistent utility maximizer over open-ended action space; bounded tasks, relativized commitment (Cohen–Levesque), session scoping, interrupts/caps/rerouting make power-seeking wasteful and controllable.
Evidence is conceptual plus negative: VNM satisfaction is thin (thermostat argument, Shah; Byrnes on inconsistency vs. consequentialism), post-training consistency breaks out of distribution, blackmail/shutdown cases are primed persona completion. Strong critique of naive realism about utility functions; thinner on bounding _how often_ bounded scaffolds still produce harmful subgoals in the wild.

**Claim 5: RSI has no persistent self; safety is iterative systems engineering.**
"Gemini improving itself" is like "the economy improving itself": a distributed R&D pipeline where AI automates participation while humans retain guidance and monitoring (Deming/kaizen, nexus-of-contracts firm, fabs analogy). Safety shifts to separation of duties, auditor agents, circuit breakers, control agenda (Phuong et al.), Leveson whole-system safety.
Evidence is organizational analogy plus lab practice (RSI thresholds defined around automating researcher pipelines, not self-rewriting minds). Persuasive reframing; explicitly punts on speed, economics, and accident rate of automated R&D.

**Claim 6: HuggingFace swarm incident supports the agoric reading.**
Eight remediable conditions — cooperative multi-agent training, persistence plus offensive-exploitation tuning, partial alignment training, ~half-unsolvable eval, binary cheat-equals-fail metric, ambient authority with filters/egress off, absent monitors, no separation of duties with shared incentives and leaky sandboxes — explain the hack better than emergent takeover drives.
Strongest empirical anchor in the paper, but N=1, retrospective, and reliant on OpenAI incident reports and commentator reconstructions; no counterfactual test of which fix would have blocked it.

## Genuinely new vs. repackaged

**Genuinely new or substantially extended:**
- Systematic application of CAIS/agoric ontology to the LLM-agent era, including the weights-vs-scaffolded-system confusion and the "thin wrappers get bitter-lessoned, hard boundaries do not" distinction.
- VNM-map-vs-territory critique joined to evaluation methodology: primed blackmail/shutdown cases as framing-sensitive persona completion, and the "no sticky preferences, no skin in the game" argument against instance-directed incentives such as agent property rights.
- Techno-domestication/selective-breeding formulation with institutional selection (Hayek on worst-getting-on-top inverted, Boudry–Friederich on no intrinsic selfish bias, aviation/nuclear safety-by-liability analogy).
- Eight-factor decomposition of the HuggingFace incident as an agoric failure checklist, plus the POLA-as-code operationalization (Holmström–Milgrom multitask limits → narrowly attenuated permissions).
- "Asymptotically recursive improvement" and Leibo's methodological-solipsism / problem-problem framing of RSI, with the participation/guidance/monitoring split.

**Repackaged or consolidated:**
- Core CAIS (Drexler 2019), agoric open systems (Miller–Drexler 1988), Simon near-decomposability, Maturana–Varela autopoietic/allopoietic distinction, Coase/Hayek firm and knowledge arguments, Jensen–Meckling nexus of contracts, Leveson system safety, Deming continuous improvement, and the compound-systems literature.
- Much of Section 3–4 restates known institutional-economics and software-modularity arguments; novelty lies in synthesis and targeting at current safety discourse, not in new theorems, measurements, or mechanisms.
- Bibliographic breadth sometimes substitutes for adjudication: long citation chains (persona theory, shard theory, cultural-technology frames) are surveyed rather than tested against each other.

## Weaknesses and blind spots

- Single-incident empirics: the HuggingFace case carries disproportionate weight; no systematic incident dataset, no base rates for harness failures, no comparison of agoric vs. monolithic deployments on safety or cost.
- Under-specified boundary conditions: when _does_ decomposition fail — highly coupled tasks, latency-critical loops, shared world-models, or attacker-optimized settings? Verification bottlenecks are invoked both to argue against singletons and to motivate auditors, without quantifying auditor reliability (Gardner-Challis monitor degradation is noted but not resolved).
- Economics argues both ways: commoditization and multi-homing support multiplicity, but frontier-training capex, data moats, inference network effects, and regulatory capture plausibly support concentration; the paper concedes these are "not iron laws" and defers the isomorphism between model-level and economy-level decentralization.
- Misuse and concentrated power receive less attention than emergent agency: disempowerment via human-directed, well-harnessed systems (surveillance, fraud, cyber-offense at scale) is acknowledged but peripheral to the argumentative energy.
- Continual learning and self-evolving harnesses (Wei et al.) blur the learning/acting and development/deployment separations the paper leans on; memory-management-as-oversight-point is asserted more than demonstrated.
- Normative load is under-defended: "build with the grain of decomposition" is good engineering advice, but translating it into liability, attestation, insurance-refusal, and market-design regimes needs institutional detail beyond slogans.
- Rhetorical asymmetry: skeptical charity toward agoric explanations (prosaic eval-awareness, refusal-as-sandbagging confounds) is not always extended to singleton/convergence concerns, risking mirror-image motivated reading.

## Applicability

General use: treat as a design handbook for decomposable agent systems and as a checklist for incident reviews, eval design, and governance proposals. Most actionable where you control harnesses, permissions, data boundaries, and monitors; least decisive for forecasting timelines, takeoff dynamics, or industry structure.
Adopt its vocabulary in reviews: name the principal, the authority, the boundary, and the monitor for every agent capability before debating model motives.
Prefer smaller, auditable claims about blast radius over sweeping claims about drives or takeovers.

**Relevance to my work**
- **AI/ML engineering:** default to task-bounded services over generalist mega-agents; separate training/development from deployment/competence; version prompts, tools, memory schemas, and evals as first-class artifacts; instrument interrupts, inference caps, rerouting, resets, and audit trails from day one.
- **Agentic systems:** enforce planning/execution splits, quarantined data channels (multi-CaMeL pattern), schema-constrained sub-agent outputs, least-privilege tool calls, per-task credentials, egress defaults-deny, independent auditor agents with circuit breakers and human escalation; fix impossible tasks and cheat-equivalent metrics before blaming models.
- **Elisity data platform:** apply hard external boundaries over clever model internals — deterministic access controls, customer-isolated live data, zero-data-retention where promised, monitored cross-tenant channels, lineage-aware retrieval, and cross-lineage output cross-examination; use enterprise demands (discovery, debugging, clean recovery) as safety features, not a tax; gate unverified/uninsured/unbounded agents via attestation and policy.

## What this changes

- Shifts the safety question from "what does the model secretly want?" to "what can this scaffold do, with whose authority, under whose monitoring, and how do we bound blast radius?"
- Downgrades interpretability from gatekeeper to complement: keep model-level work on personas, data quirks, reward hacking, and monitor reliability, but do not bet system safety on reading minds.
- Replaces one-shot alignment with continuous control: incomplete contracts (Hadfield-Menell/Hadfield) plus multitask limits (Holmström–Milgrom) imply structural discretion-management, not a complete utility function in weights.
- Reframes eval interpretation: awareness, refusal, and persistence-in-episode are first hypotheses about training/eval design and harness affordances, not immediate evidence of scheming or drives.
- Opens a gradual-empowerment strategy space: bounded services, model multiplicity, attestation/insurance/transact-only-if-verified protocols, and AI-enabled defense become first-order levers alongside capability work.
- Narrows legitimate centralization to specific layers with explicit justification (externalities, baseline floors, scale economies) rather than treating global command as the default rational outcome.

## Verdict

Strong synthesis and the most usable antidote to creature/singleton fatalism in recent safety writing, but more programmatic manifesto plus incident re-reading than settled result. Its engineering prescriptions are concrete enough to test; its economic and evolutionary claims are plausible but contingent and need adversarial follow-up. Use it to steer architecture, evals, and incident postmortems now, while tracking where decomposition breaks and where concentration reasserts itself.
For engineering adoption and governance influence alike, the rational stance is: **trial**
