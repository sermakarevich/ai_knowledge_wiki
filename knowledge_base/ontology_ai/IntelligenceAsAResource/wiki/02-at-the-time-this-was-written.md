> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# At the Time This Was Written: CAIS Background
**In one sentence:** Drexler's CAIS reframed AGI away from a utility-maximising agent toward task-bounded services coordinated as an ecosystem, an ontology the author argues still applies to modern foundation models and scaffolding.
## Key points
- At the time, the predominant narrative modelled AGI as a utility-maximising agent, with Taylor (2016) quoted: "_In the field of AI, expected utility maximizers are commonly used as a model for idealized agents._"
- CAIS treats deployed models as stable, 'task-bounded' artifacts developed to perform a _service_ for a client (human or computational), not persistent goal-driven creatures or minds.
- Under CAIS, agents are one class of task-oriented product rather than the natural locus of recursive improvement, which is better understood as a wider technological improvement process (Drexler, 2025b); automating the model-development pipeline alone need not lead to fast take-off.
- Superintelligence is an _ecosystem_ property, not a single model: Drexler equates the 'C' in CAIS (Comprehensive) with the 'G' in AGI (General), and _Patchwork AGI_ (Tomašev et al., 2026a) is cited for capabilities arising from coordination of modular, task-bounded instances.
- System-level control does not require opening the black box: neural representations can stay opaque while bounded inputs, compute caps, state resets, predictive models of human (dis)approval, and ensembles of diverse competing agents keep the surrounding architecture inspectable, with collusion structurally fragile.
- Much confusion is semantic: commentators conflate model weights with the full scaffolded system (instances plus prompts, tools, memory, permissions), while persistence, authority, and division of labour belong largely to the harness/environment rather than intrinsic drives in the weights.
- CAIS is argued not to be obsolete: modern multiplicity and differentiation happen through inter-lab competition and _downstream_ post-training, finite context, tool permissions, distillation, and scaffolding, with examples Antigravity (coding) and Harvey (legal), plus Wendell (2026) on enterprises using more providers.
---
## CAIS precepts: rethinking the shape of the technology
**Covers:** CAIS background context at the time of writing.

The chunk contrasts the utility-maximiser default with CAIS precepts:

| Precept | Claim in chunk |
|---|---|
| Task-bounded services | Agents are stable, 'task-bounded' artifacts; a deployed model is a software object performing a _service_ for a client (human or computational). |
| Agents are not the locus of improvement | Agents are one class of task-oriented product; recursive self-improvement is a wider technological improvement process (Drexler, 2025b). |
| Superintelligence as ecosystem | Superintelligent capabilities are more likely to arise from coordination of modular, task-bounded instances than from a single monolithic agent. |
| Capability constrains behavior | Superhuman knowledge and strong optimization can constrain rather than unleash behavior, enabling narrower or episodic tasks without open-ended "AI drives" (Omohundro, 2008). |
| Black boxes allow system control | Internal opacity is compatible with functionally transparent scaffolding: bounded inputs, compute caps, state resets, predictive models of human (dis)approval, and diverse competing-agent ensembles. |
| Differentiated oversight | Differentiated agents with specific oversight duties plus isolated contexts can robustly undermine collusive behaviours, versus homogeneous clones or prompting the same model thousands of times. |

## The resource frame and the CAIS takeaway
**Covers:** CAIS background context at the time of writing.

In more recent posts, Drexler suggests the 'resource frame' (Drexler, 2025c):

> "_understanding AI as a pool of capabilities that can be shaped, composed, and directed—intelligence as a resource rather than an entity. From this frame, the question isn't "what will 'the AI' want?" but "what can we build, and how should we organize it?"_"

The chunk glosses this as: models have quirks and propensities, but it is more productive (Drexler, 2026) to zoom out to wider systems as an expanding capacity to design, develop, produce, deploy, and adapt complex systems at scale.

The stated takeaway: deliberately construct advanced AI through architectures preserving modularity, independent verification, constrained authority, and meaningful human intervention — compatible with highly capable autonomous systems, including superintelligent systems (Figure 1).

![Intelligence and boundaries: nested layers of control — five nested architectural and institutional layers for CAIS oversight, control, and auditing](images/source-p5-1.png)

*Figure 1 — Intelligence and boundaries: nested layers of control. A decomposable systems ontology for Comprehensive AI Services (CAIS), illustrating five nested architectural and institutional layers through which oversight, control, and auditing operate.*

The remainder of the paper is then scoped to five implications: moving past creature metaphors (Section 2), why a Singleton is not inevitable (Section 3), reframing instrumental convergence as a principal-agent engineering problem (Section 4), taking the "self" out of recursive self-improvement (Section 5), and re-centering safety on system-level control and human agency (Section 6).

## But isn't CAIS obsolete?
**Covers:** CAIS background context at the time of writing.

The objection: parts of Drexler's framework feel dated because it was written before general-purpose language models, relied on end-to-end RL and narrow applications like machine translation, and did not foresee foundation models handling ill-defined tasks. Rohin Shah (2019) is quoted:

> "_it seems like the lesson of deep learning is that if you can do something end-to-end, that will work better than a structured approach._"

The reply: the core ontology, arguments, and prescriptions adapt to modern systems. Today we do not deploy raw unspecialized base models as unitary minds; multiplicity and differentiation happen through inter-lab competition and _downstream_ via post-training, finite context, tool permissions, distillation, and scaffolding. This transformation of intelligence into utility creates bounded services and products.

Drexler is quoted as having predicted:

> "_Even in systems that provide strong generalization capacity, we should expect to see diminishing returns from attempts to apply single-system generalization capacity to the full scope and qualitative diversity of human knowledge._" (Drexler, 2019)

Examples given: Antigravity specialized for coding tasks, and Harvey harnessing models for the legal profession. As frontier capabilities commoditize, model multiplicity may accelerate; early evidence (Wendell, 2026) suggests enterprises increasingly use models from more providers. Even if _training_ frontier base models has centralizing pressures (e.g. high capital expenditure), diffused capabilities remain compatible with decentralized deployment and specialized downstream services.

## 2. The Shoggoth Only Exists in Your Head: Intelligence as a Resource (opening)
**Covers:** CAIS background context at the time of writing.

The section opens by listing creature/entity framings: Pachocki's "_An Alien Mind_" (2026), Christiano (2026) on systems as "_kind of like a second species_," Olah on "_we grow them, rather than create them directly_," Clark (2025) on "_a real and mysterious creature, not a simple and predictable machine_," Carlsmith (2024) summarizing risk as "_AGIs would be like a second advanced species on earth_" so "_That's scary_," Hendrycks (2023) applying Darwinian inter-species competition to AI agents, and Claude's Constitution (Anthropic, 2026) describing it as "_a genuinely novel kind of entity in the world._"

The chunk argues this is unsurprising because natural language fluency is understood as a function of human minds; even _ELIZA_ (Weizenbaum, 1966) or _Zork_ (Lebling et al., 1979) triggered projections, and modern models have delinked (Weatherby, 2025) fluent language from biological entities. The result is psychomorphic/anthropomorphic assumptions: treating systems as individuals (with individuation problems; Arbel et al., 2026), as existing continuously rather than on demand, or as pursuing teleonomic 'goals' like biological teleodynamic goals. Bostrom's _Superintelligence_ (2014) is noted for warning against anthropomorphism via the "space of possible minds," yet many intelligent systems need not have mind-like properties.

Before language models, the emphasis was less on alienness and more on the 'rational utility-maximizing agent' from formal decision theory — chosen for mathematical coherence, yet still presupposing an agent shaped like an individual human actor with unified beliefs and coherent (Byrnes, 2026) preferences.

Against this, CAIS conceptualizes intelligence as a resource for services "_both narrow and broad, guided by concrete human goals and informed by strong models of human (dis)approval._" (Drexler, 2019). The 'resource' is problem-solving capacity; harnesses constrain the 'services' providing human utility. Creature-shaped abstractions are not irrelevant — a persona with distinct behavioural properties can usefully predict a model instance's responses — but a persona is a surface label over different underlying mechanisms (Vogel, 2026b): a useful local predictor but a weak foundation for an ontology of what models are.

The closing claim: no researcher believes AI systems are _literally_ biological creatures, but the creature/mind frame has become the default global lens with architecture secondary, causing category errors and narrowed design/governance options. For complex multi-agent systems, the agoric engineering lens should be primary and the entity/persona abstraction a narrow local heuristic.
