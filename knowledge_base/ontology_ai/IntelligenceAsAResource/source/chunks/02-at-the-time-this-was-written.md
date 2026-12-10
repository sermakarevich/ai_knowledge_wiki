# At the time this was written,

At the time this was written, the predominant narrative modelled AGI as something akin to a
utility-maximising agent. As Jessica Taylor wrote (Taylor, 2016) in 2016 already, “ _In the field of AI,_
_expected utility maximizers are commonly used as a model for idealized agents._ ” CAIS offered a different
framework to help us rethink the shape of this technology, consisting of the following precepts:

  - Agents are stable, ‘task-bounded’ artifacts, rather than persistent goal-driven creatures or minds.
A deployed model is treated as a software object developed to perform a _service_ for a client
(human or computational).

  - Under CAIS, agents are just one particular class of task-oriented product rather than the
natural locus of recursive improvement. Recursive self-improvement is better understood
as a wider, technological improvement process (Drexler, 2025b); merely automating the model
development pipeline does not have to lead to a fast take-off.

  - Superintelligence is an _ecosystem_ property, not a single model. Drexler explicitly equates the ‘C’
in CAIS (Comprehensive) with the ‘G’ in AGI (General). As my co-authors and I also argue in
_Patchwork AGI_ (Tomašev et al., 2026a), superintelligent capabilities are more likely to arise
from the coordination of modular, task-bounded instances than from a single monolithic agent.

  - Superhuman knowledge and strong optimization can constrain rather than unleash behavior.
Advanced AI capabilities can be beneficial for AI safety, and will in fact enable narrower or
episodic tasks without generating open-ended “AI drives” (Omohundro, 2008).

  - Models being ‘black boxes’ does not prevent system-level control. Neural representations
can remain black boxes internally while the surrounding architecture and scaffolding stays
functionally transparent and inspectable, for example via bounded inputs, compute caps, state
resets, predictive models of human (dis)approval, and ensembles of diverse, competing agents
where collusion is structurally fragile.

  - The use of differentiated agents with specific oversight duties can robustly undermine undesirable
collusive behaviours, especially if combined with isolated contexts (rather than homogeneous
clones benefiting from the exact same affordances, or prompting the same model thousands of
times).

Part of the confusion in current discourse is also semantic, as commentators frequently conflate
agents as referring to model weights rather than a full scaffolded system (multiple model instances
wrapped in prompts, tools, memory, and permissions). Separating the two makes it more intuitive
that persistence, authority, and division of labour are largely properties of the surrounding agentic
harness (or the environment under which they operate) rather than intrinsic drives inside the weights.

In more recent posts, Drexler also suggests the ‘resource frame’ (Drexler, 2025c)—namely that one
way to conceptualize artificial intelligence is as a resource: “ _understanding AI as a pool of capabilities_
_that can be shaped, composed, and directed—intelligence as a resource rather than an entity._ _From this_
_frame, the question isn’t “what will ‘the AI’ want?”_ _but “what can we build, and how should we organize_
_it?”_ ” In other words, while models have their quirks and propensities, ultimately it’s more productive
(Drexler, 2026) to zoom out and think of the wider systems as an expanding capacity to design,

develop, produce, deploy, and adapt complex systems at scale.

The key takeaway from CAIS is that we can and should continue to deliberately construct advanced
AI systems through architectures that preserve modularity, independent verification, constrained
authority, and meaningful human intervention. This is a vision that is entirely compatible with highly
capable autonomous systems, including superintelligent systems (Figure 1).

4

Intelligence as a Resource

Figure 1 | **Intelligence and boundaries:** **nested layers of control.** A decomposable systems ontology
for Comprehensive AI Services (CAIS), illustrating five nested architectural and institutional layers
through which oversight, control, and auditing operate.

**1.3.** **But isn’t CAIS obsolete?**

Understandably, some parts of Drexler’s framework can feel a bit dated, given that it was written
before the advent of general purpose language models. For example, it relied heavily on end-to-end
RL and narrow applications like machine translation, and did not foresee how well foundation models
would handle ill-defined and open-ended tasks. Rohin Shah also correctly noted (Shah, 2019) in 2019
that “ _it seems like the lesson of deep learning is that if you can do something end-to-end, that will work_
_better than a structured approach._ ” We are, after all, training large general purpose frontier models,
rather than bespoke narrow systems. But even then, I believe the core of his ontology, arguments, and
prescriptions can be easily adapted to modern systems. Today, we don’t deploy raw, unspecialized base
models as unitary minds; multiplicity and differentiation happen through inter-lab competition, and
_downstream_ via post-training, finite context, tool permissions, distillation, and importantly, scaffolding.
This transformation of intelligence into utility is what creates bounded services and products, and
many other companies will have advantages over the labs here.

Drexler himself correctly predicted that “ _Even in systems that provide strong generalization capacity,_
_we should expect to see diminishing returns from attempts to apply single-system generalization capacity_
_to the full scope and qualitative diversity of human knowledge._ ” (Drexler, 2019) Consider for example
Antigravity, a product specialized for coding tasks, or Harvey, which harnesses models to better service
the needs of the legal profession. As I’ll unpack in Section 3, we are only seeing the beginning of these
dynamics: as frontier capabilities commoditize, we may well see an acceleration in model multiplicity.
Early evidence suggests (Wendell, 2026) that enterprises are increasingly using models from more
providers. Even if one believes the economics of _training_ frontier base models has centralizing
pressures (for example via high capital expenditure costs), the diffusion of capabilities means this
remains compatible with decentralized deployment and specialized services downstream.

The common objection that deep learning moved beyond narrow ML models therefore misses
CAIS’s core edifice; on the contrary, many of the insights apply just as well today. Much of it can be

5

![](../images/source-p5-1.png)

Intelligence as a Resource

re-read to account for both model development and system deployment.

So what might this vision entail? The remainder of this paper explores five implications of adopting
this lens: moving past creature metaphors (Section 2), explaining why a Singleton is not inevitable
(Section 3), reframing instrumental convergence as a principal-agent engineering problem (Section 4),

taking the “self” out of recursive self-improvement (Section 5), and re-centering safety on system-level
control and human agency (Section 6).

#### **2. The Shoggoth Only Exists in Your Head: Intelligence as a Resource**

Many people think of models as a new type of entity, akin to a creature. These characterisations,
whilst not always meant literally, remain very evocative. Earlier this year, Jakub Pachocki published an
essay titled “ _An Alien Mind_ ” (Pachocki, 2026). Paul Christiano observes (Christiano, 2026) that “ _you_
_start thinking more of these AI systems you’ve built as kind of like a second species._ ” Chris Olah explains
(Perrigo, 2024) that “ _we_ _grow_ _them,_ _rather_ _than_ _create_ _them_ _directly._ ” [1] Jack Clark writes (Clark,

2025) that “ _what we are dealing with is a real and mysterious creature, not a simple and predictable_
_machine._ ” Joe Carlsmith summarises (Carlsmith, 2024) the argument for AI risk as “ _Premise 1:_ _AGIs_
_would be like a second advanced species on earth, more powerful than humans._ _Conclusion:_ _That’s scary._ ”
Dan Hendrycks, in a frequently cited paper (Hendrycks, 2023), argues that Darwinian inter-species
competition applies to AI agents and implies human disempowerment. Claude’s own Constitution
(Anthropic, 2026) even describes it as “ _a genuinely novel kind of entity in the world._ ”

This isn’t surprising: after all, we mostly understand natural language fluency as a function of
human minds. Even rudimentary interfaces like _ELIZA_ (Weizenbaum, 1966) or _Zork_ (Lebling et al.,
1979) could trigger uncanny projections. With modern foundation models, fluent language has
been delinked (Weatherby, 2025) from biological entities—so it isn’t strange that there’s so much
confusion and overindexation on imperfect metaphors. We therefore make all sorts of assumptions,
implicitly or explicitly, that are deeply psychomorphic and anthropomorphic: for example thinking of
AI systems as individuals (leading to thorny problems of individuation; Arbel et al., 2026), existing
continuously rather than on demand, or pursuing teleonomic ‘goals’ as a biological system might pursue
teleodynamic goals. In _Superintelligence_ (Bostrom, 2014), Bostrom warned against anthropomorphism
by pointing to the vast “space of possible minds”—yet many intelligent systems do not necessarily
have mind-like properties.

These psychomorphic frames were popular in AI communities even before language models existed
in the first place. At the time the emphasis was perhaps less on alienness, and more on the ‘rational
utility-maximizing agent’ model. While this choice was originally made in formal decision theory
to appeal to mathematical coherence rather than human psychology, it still presupposed an agent
broadly shaped like an individual human actor, i.e. an agent with unified beliefs and coherent (Byrnes,
2026) preferences about the world.

So instead of defaulting to mysterious alien creatures, CAIS zooms out to conceptualize intelligence
as a resource that humans can harness to produce all sorts of valuable services “ _both narrow and broad,_
_guided_ _by_ _concrete_ _human_ _goals_ _and_ _informed_ _by_ _strong_ _models_ _of_ _human_ _(dis)approval._ ” (Drexler,
2019) The ‘resource’ is the problem-solving capacity intelligence offers, and harnesses constrain the
‘services’ which provide a human with utility. Of course we shouldn’t conclude that ‘creature-shaped’

abstractions are irrelevant or useless: treating a model instance as a particular persona with distinct

1As noted above, these aren’t always bad analogies: metaphors like “growing” models can capture the fact we do not
design every weight the way we write conventional code. But they are lossy and often gloss over other properties we can
leverage to make them safer and more predictable.

6

Intelligence as a Resource

behavioural properties can be very useful for predicting how it will respond in a given setting. Yet even
here, a persona is really a convenient surface label covering very different underlying mechanisms
(Vogel, 2026b): while it can be a useful local predictor of behavior, it’s a weak foundation for an

ontology of what models are.

In fact no researcher seriously believes AI systems are _literally_ biological creatures; but the
creature or mind frame has nevertheless become the _default_ global lens for understanding AI, with
architectural details treated as secondary. This often leads to important category errors, linguistic
slippages, and imported characteristics. For complex systems such as multi-agent systems, the agoric
engineering lens should arguably be the primary frame, and the entity or persona abstraction the
narrow, local heuristic. Overindexing on creature abstractions can accidentally project unhelpful
biologically-inspired properties while needlessly narrowing our design and governance options.
