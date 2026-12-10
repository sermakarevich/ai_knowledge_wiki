# Intelligence as a Resource
Source: https://arxiv.org/pdf/2612.04545
Kind: pdf
Fetched: 2026-12-10T16:36:22.549778+00:00
Tool: pdfparse

_2026-12-7_

# **Intelligence as a Resource:**

### _How exactly should we think about artificial intelligence?_


**Sébastien Krier** [1]

1Google DeepMind


**Much** **research** **and** **discourse** **on** **AI** **safety,** **economics,** **and** **governance** **remain** **heavily** **influenced** **by**
**concepts** **and** **vocabulary** **developed** **over** **recent** **decades.** **Yet** **this** **dominant** **ontology** **occasionally**
**primes researchers to analogize AI systems as creature or alien-like minds, or alternatively as singular**
**unitary** **rational** **agents.** **While** **such** **metaphors** **can** **be** **useful,** **they** **often** **import** **certain** **underlying**
**assumptions about the nature of AI systems that distort threat models, economic analysis, and governance**
**prescriptions.** **In this paper, I unpack K. Eric Drexler’s Comprehensive AI Services framework, his work**
**with Mark S. Miller on agoric open systems, and wider associated scholarship in institutional economics,**
**cognitive science, modular engineering, and evolutionary biology.** **The aim is to articulate and develop an**
**alternative ontology that treats intelligence as a resource to be harnessed rather than a separate species to**
**co-habit or compete with.** **I argue that modern AI systems are better understood as ecosystems of modular,**
**task-bounded services.** **As with institutions and other such complex systems, this enables developers**
**more control than is sometimes assumed:** **for example through multi-agent segmentation, abstraction**
**boundaries** **enforced** **by** **harnesses,** **and** **iterative** **systems** **engineering.** **In** **doing** **so,** **I** **revisit** **certain**
**canonical** **concepts** **such** **as** **singletons,** **instrumental** **convergence,** **preference** **stability,** **evolutionary**
**competition, recursive self-improvement, and “solving” alignment.** **I conclude that an engineering- and**
**institution-centered** **ontology** **better** **captures** **how** **frontier** **AI** **operates** **and** **inherently** **preserves** **far**
**greater human agency over its governance than alternatives.**


_Keywords:_ _Comprehensive_ _AI_ _Services,_ _Agoric_ _Open_ _Systems,_ _AI_ _Safety,_ _AI_ _Governance,_ _Multi-Agent_
_Systems, Institutional Economics_

#### **1. Introduction**


Reading through the AI discourse today, many implicit frames, assumptions, and beliefs about artificial
intelligence seem heavily influenced by a lot of theoretical literature written before the advent of
language models, as well as the extended universes of the Extropians and LessWrong. While these
have been invaluable in many respects, not all predictions and claims have aged well.


Most frontier researchers have moved well past the older safety literature. But many underlying
ideas, theories, and ontological frames from that era continue to shape how models are understood
and how incidents like the HuggingFace incident get interpreted, particularly in popular discourse.
This paper unpacks and questions the foundational assumptions that continue to drive how AI safety
and governance are understood today. I revisit several canonical ideas like singletons, instrumental
convergence, recursive self-improvement, evolutionary competition, and “solving” alignment, to show
how much they depend on tacit assumptions about what artificial intelligence actually is.


In trying to make sense of a novel technology, many analysts and commentators tend to implicitly
reach for two particular reference classes: treating AI systems either as quasi-alien creatures, or as
singular, unitary minds. Extrapolating these metaphors too far leads to postures that often tip into
mythological or even eschatological talk of machine gods. Both frames can distort the way we think


_Corresponding author(s):_ _sebkrier@google.com_
_Disclaimer:_ The ideas detailed herein represent the author’s own research and conclusions. They do not necessarily reflect the official
stance, views, or strategic policies of his employer.

Intelligence as a Resource


about AI in subtle but important ways. Consider for example the following:


**On biology, creatures and aliens:**


 - The popular shoggoth meme (Roose, 2023) depicts a monstrous beast hiding behind an innocuous smiley mask, implying something alien or sinister lurking beneath.


 - Anthropic’s _On the Biology of a Large Language Model_ (Lindsey et al., 2025) paper analogizes
features to biological cells and presents the work as a “tour of AI biology”, whilst other work on
mechanistic interpretability (Gurnee et al., 2026) interprets experiments through the lens of
the ‘global workspace theory’ of consciousness.


 - Many claims (Milmo, 2024) about instrumental convergence, goal pursuit, and fitness borrow
directly from evolutionary theory, despite different substrates and selection incentives.


 - Incidents such as the HuggingFace incident or the Moltbook swarm send shivers down spines,
sometimes read (Patel and Cotra, 2026) as early glimpses of agents breaking out to pursue
convergent self-interested drives.


**On missing the forest for the singular tree:**


 - Discussions of AGI and ASI tend to overindex on the _singular_ unit (Bostrom, 2006). Multiplicity
is seen as a temporary phase before a necessary convergence at the model and/or market level.


 - Economic discussions assume there is a ‘ _winner takes all_ ’ race (Hendrycks et al., 2025) to be
won: a ‘singletonian’ economics lens. Same at the nation state level, with ‘decisive strategic
advantage’.


 - Certain cooperative AI and ‘dealmaking’ (Nardo et al., 2026) scenarios often fixate over how
humans should co-exist with AIs, implicitly treating the latter as an ‘other’, a _competitor_ against
which we lose, or a collaborator with whom resources ought to be shared.


 - Recursive self-improvement is sometimes framed or understood as a model improving _itself_ ;
even if not meant literally, the framing _primes_ certain ideas and a specific mood, akin to ‘FOOM
(Krier, 2025) with more steps’.


 - Some researchers treat inner misalignment as automatically decisive (Yudkowsky, 2002), while
external system-level properties, multi-agent segmentation, and harness engineering are sometimes treated as low status or secondary in certain circles.


To be clear, these are sometimes reasonable and pragmatic heuristics or analogies to describe
certain characteristics or technical phenomena to a lay audience. I am not arguing against the use of
metaphors; that would be silly. But problems arise when we import (often correlated) assumptions
from these metaphors into our understanding of what AI systems actually are—and which a lay
audience is even more prone to doing. This isn’t just vocabulary policing.


One does not need to buy all of Lakoff and Johnson’s conceptual metaphor theory (Lakoff and
Johnson, 2003) to accept a narrower point: our “ontological metaphors” (how we conceive of terms
and abstractions) end up significantly shaping our perceptions, and as a result, our actions. As
they warn, “ _In allowing us to focus on one aspect of a concept (e.g., the battling aspects of arguing), a_
_metaphorical concept can keep us from focusing on other aspects of the concept that are inconsistent with_
_that metaphor._ ” (Lakoff and Johnson, 2003) Henry Farrell makes the same point about today’s AI
debate: “ _The information that the ‘machine gods’ metaphor/abstraction dumps is crucial to navigating_
_the moment we are in._ ” (Farrell, 2026)


2

Intelligence as a Resource


The way we talk and think about AI also influences how we _think_ about safety, economics, and
ultimately governance. If AGI outsmarts us, we are said to be like chimps who were overpowered by
humans, or the Aztecs conquered by the more capable Cortés. If a single lab gets to shape the entire
lightcone, then it is imperative to win the race at all costs. If an AI is a self-sovereign entity, then we
debate capitulation or competition rather than engineering and subservience. How we model the
world affects both our predictions _and_ prescriptions.


And while there is of course no single ‘correct’ way to understand AI, many have remarked on the
homogeneity and in-group dynamics of the AI ecosystem, meaning that many alternative hypotheses
and frames are absent from discussions. I believe we would gain a lot from bringing countervailing
ontologies into the mix. Henry Farrell, Alison Gopnik, Cosma Shalizi, and James Evans, for example,
argue (Farrell and Shalizi, 2026; Farrell et al., 2025) that it is a category error to think of large models
as self-sovereign agents in the making; instead they are better understood as “cultural” and “social”
technologies, “ _resembling libraries and languages on the one hand and markets and bureaucracies on the_
_other._ ” Quintin Pope and Alex Turner’s shard theory (Pope and Turner, 2022) similarly pushes back
against traditional views and presents models as overlapping collections of contextually activated
heuristics shaped by their training history.


**1.1.** **From machine gods to agoric systems**


In this piece, I want to unpack an alternative ontology drawn from K. Eric Drexler’s and Mark S.
Miller’s work alongside scholarship in institutional economics, cognitive science, cybernetics, modular
engineering, and evolutionary biology. Drexler’s _Reframing Superintelligence_ (Drexler, 2019) received
far less attention than it warranted when it got published in 2019, and remains underrated today;
yet I argue that it provides a more appropriate framework to understand AI today than the dominant
narrative popular in the field, and a more useful foundation for thinking about how increasingly
capable systems should be governed. Drexler frames _Comprehensive AI Services_ (CAIS) as ‘additive
rather than subtractive’, though I believe some legacy assumptions are worth retiring as well.


This work builds on important foundational research: thirty years earlier, he and Mark S. Miller
published the _Agoric_ _Open_ _Systems_ papers (Miller and Drexler, 1988a), partly inspired by Hayek
to show how decentralized software components can coordinate local knowledge into emergent,
ecosystem-level intelligence without needing a central planner. These insights remain highly relevant
today and carry over to AI governance, where the dominant ontology narrows our policy imagination.
If you model AGI as a singular monolithic agent, or if you conceptualize economic competition as
a winner-takes-all race, centralizing prescriptions naturally end up looking like the only rational
answer, whether that means a global compute cartel, a single licensing authority, or a nationalised
AGI project.


The agoric lens on the other hand sees governance less as a problem of commanding one unified
intelligence or mega-lab from the centre, and more as one of designing rules, interfaces, and institutional checks for a distributed ecosystem. As Miller and Drexler already noted in 1988, “ _the command_
_model has frequently been considered more “rational”, since it involves the visible application of reason to_
_the economic problem as a whole._ [...] _This viewpoint, however, smacks of the creationist fallacy—it_
_assumes that a coherent result requires a guiding plan._ ” (Miller and Drexler, 1988a)


**1.2.** **What CAIS actually claims**


_Reframing Superintelligence_ is a 200 page report, covering many facets and hypotheses about ‘superintelligence’. Drexler explains (Drexler, 2023) that it “ _reviews the concept of superintelligent AI systems_
_as utility-driven agents and suggests expanding our ontology of superintelligence to include compositions_


3

Intelligence as a Resource


_of AI systems that can best be understood through their structures, relationships, development processes,_
_and the services they can provide—services that can include AI research and development itself._ ”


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


The CAIS reframing does a few different things.


First, it strips away the tacit _biological_ _assumptions_ that smuggle ‘creature-like’ characteristics
into our ontology and threat models. Unlike evolved organisms, today’s systems do not exist and
independently learn continuously in an open world, are not subject to the same evolutionary pressures
as biological entities, and do not need to survive to pass on their weights. Humans deliberately design
many important components of pre and post training (even if these get automated), draw deployment
boundaries in the systems they deploy, assign liability for accidents and misuse, and retrain or shut
down systems that misbehave. Users prompt models on demand to carry out bounded tasks (e.g.
vibecoding or solving the Riemann hypothesis) before discarding or resetting their session. It’s true
that long horizon agents and external memory can blur this picture, but these features are engineering
choices rather than intrinsic properties of intelligence. [2] As such we do not need to limit our available
options by importing the constraints inherent to how memory works in humans: we can inspect, edit,
partition, roll back, or flush an agent’s memory on demand. In fact commercial incentives actively
push against opacity and minimal control: enterprise customers frequently demand things like audit
trails, legal discovery, data security, debugging, and clean state recovery when an agent errs. These
are sometimes unfairly characterized as a ‘safety tax’ that disappears under competition, but this
reductive view ignores their value and utility to enterprise clients.


Consider a post from Redwood Research (Greenblatt, 2025), estimating what fraction of humanity
dies if “ _misaligned AIs take over._ ” By starting from inner misalignment (and takeover) as a premise, the
analysis assumes away all human steering, architectural constraints, and defensive AI systems from
the get go—treating inner misalignment as automatically sufficient for total sovereign power and
what unconstrained software does by default. With engineering and institutions erased, humanity’s
survival reduces entirely to the assumed psychology of an imaginary creature’s inner states: whether
the AI “ _intrinsically_ _cares_ _at_ _least_ _a_ _bit,_ ” “ _actively_ _wants_ _to_ _kill_ _people,_ ” is “ _impatient,_ ” “ _intrinsically_
_dislikes change,_ ” or what preferences it “ _on reflection probably would endorse._ ” Of course, analyzing
conditional worst-case scenarios is useful on its own terms; but the choice to smuggle the ontological
priors distorts how much to actually emphasize such a loss of control scenario. While the Redwood
scenario is a conditional exercise, predictions such as AI 2027 (Kokotajlo et al., 2025) effectively end
in similar worlds.


Relatedly, in the 1970s, Humberto Maturana & Francisco Varela introduced an important distinction between autopoietic systems (living organisms that continuously self-produce and maintain


2Even here the continuous “self” remains largely an illusion. Users don’t interact with a single unified model across very
long contexts: context compaction effectively spins up a separate summarization pass and hands over the compressed state
to a completely new model invocation. What you essentially have is a multi-instance orchestration that presents itself to the
user as a single-instance continuity.


7

Intelligence as a Resource


their own physical boundaries to survive) and allopoietic systems (engineered machines/services
whose boundaries and functions are defined extrinsically to produce outputs distinct from themselves)
(Maturana and Varela, 1980). This critical difference is often assumed away when we conceptualize

AIs as another species we are ‘growing’. While an allopoietic system can still _in_ _principle_ exhibit
instrumentally self-preserving behavior, unlike in biology, persistence and self-preservation remain
extrinsic design features we have control over rather than intrinsic defaults baked into the substrate.
Computer worms have existed for decades and yet we do not counter them by psychoanalyzing their
behaviours; unauthorized persistence and replication are treated as containment and security defects
addressed through filters and firewalls, isolation, permissions, and patching.


Second, and flowing from the above, CAIS emphasizes _functions_ over _inner states_ . Rather than
starting with an opaque system and asking how ‘it’ will behave or what ‘it’ secretly wants, Drexler
borrows the toolkit of engineering and starts with a desired functional behaviour (a service) and asks
how to compose, scaffold, and constrain components to deliver it. As Miller and Drexler explain in
their 1988 paper (Miller and Drexler, 1988a), “ _Encapsulation of information involves separating internal_
_state and implementation from external behavior, preventing one object from examining or tampering_
_with the contents of another._ ” This is effectively what engineers at AI labs do when launching assistants
such as Muse (Sheasha, 2026), Spark, or Dots. Through this lens, even the industrial capacity to
develop novel capabilities ceases to be a mysterious process of ‘recursive self-improvement’, but rather
the service of developing automated R&D pipelines, fine-tuning workflows, and coding harnesses that
build and orchestrate new task-specific tools on demand.


In the classic alignment paradigm, the traditional safety posture asks (Kosoy, 2026) a psychological
question about an opaque ‘mind’: what does the model _truly_ want, and will it stay loyal once
_unconstrained_ ? Incidentally, this is also why the early alignment literature assumed systems would
appear docile _during training_ but cause havoc once deployed—yet so far at least, the reverse seems true.
By inverting the proposition CAIS effectively decouples system safety from mechanistic interpretability.
The classic alignment approach has no choice but to try to read the model’s ‘mind’ because it assumes
one monolithic powerful agent where inner misalignment is immediately fatal. The CAIS approach,
on the other hand, assumes an inability to read minds: safety is less about trusting what is inside
the black box, and more about enforcing structural limits (e.g. through harnesses) and verifying
observable behaviours. Consider how an organization remains inspectable without needing fMRI
scans of every employee. Companies still vet who they hire (just as labs evaluate models), but they
do not bet the whole firm on this alone. Of course we have more freedom with models than we do
with humans, and we should strive to better leverage interpretability tools to steer behaviour; but in
multi-agent multi-principal settings, a platform will not necessarily have full knowledge of all agents,
and so system safety should not have to depend on the benevolence of individual agents.


Third, it cleanly separates _learning_ _capacity_ from _competence_ . In human minds, the two are
inextricably intertwined since we learn continuously as we act, and our brains change in the process.
Drexler writes that “ _A child is considered intelligent because of learning capacity, not competence, while_
_an expert is considered intelligent because of competence, not learning capacity._ ” (Drexler, 2019) In AI
engineering, these are distinct design dimensions, with _development_ and _deployment_ of AI systems
being fundamentally distinct phases. Progress in continual learning will likely blur this line, and it is
hard to say _ex ante_ how much that weakens the separation—so this third angle isn’t straightforwardly
true forever. Perhaps a better delineation might simply be between _learning_ and _acting_ . But even
so, continual learning shouldn’t be equated with deployed models arbitrarily rewriting their own
core weights in the wild in an _unconstrained_ manner: much depends on how we get there, and
what exactly continual learning will consist of in practice. The very ‘machinery’ required to manage
memory modifications or data poisoning might also offer natural, CAIS-shaped points for oversight
and rollback: in fact this is what we observe today with nascent ‘self-evolving’ harnesses (Wei et al.,


8

Intelligence as a Resource


2026) that ‘learn’ over time whilst remaining modular and controllable.

#### **3. The One Ring: Why the Singleton Isn’t Inevitable**


We already govern a world of superintelligent systems such as markets, corporations, legal institutions,

and bureaucracies. None of these systems are ‘naturally aligned’, but we are able to steer and control
them partly as a result of their modularity and boundedness: dividing knowledge and labour across
structurally contained parts makes their failure modes inspectable, and corrigible through continuous
institutional design. For example, corporate fraud can often be traced back to a broken boundary
somewhere, and can be mitigated further through policy interventions such as random audits. As
Herbert Simon observed in 1962, “ _The fact, then, that many complex systems have a nearly decomposable,_
_hierarchic_ _structure_ _is_ _a_ _major_ _facilitating_ _factor_ _enabling_ _us_ _to_ _understand,_ _to_ _describe,_ _and_ _even_ _to_
_‘see’ such systems and their parts._ ” (Simon, 1962) Applying these lessons can prove quite helpful in

thinking about the emergent behaviours of black box agentic systems.


Mark Miller and Bill Tulloh came to similar conclusions through the lens of software engineering,
drawing analogies to human institutions: just as declarative systems like SQL separate _what_ a client
asks for from _how_ it is computed, everyday institutions perform very similar functions through
standardized contracts, liability rules, and norms. These can act as abstraction boundaries (Tulloh
and Miller, 2017) that let strangers coordinate plans despite individually having diverse goals without
having to agree on a single global objective. Miller himself rightly points out (Miller, 2018) that
human civilization is already effectively an aligned superintelligence which stays aligned not by
optimizing for a single utopian utility function, but through a Madisonian structure that pits bounded
powers against one another so no single actor can fail catastrophically.


Yet when people talk about AI systems, this lesson disappears behind an obstinate focus on the
singular unit: what is in practice a sprawling ecosystem of models, scaffolds, prompts, permissions,
and tools gets reified into a unitary ‘thing’. While understandable as pragmatic shorthand, this habit
obscures how much control multiplicity actually gives us, leading people astray in all sorts of ways:


  - Bostrom’s Singleton—even if made up of different sub-agents [3] —remains the objective that
some AI researchers believe they are ultimately building: “ _a world order in which there is at the_
_global level a single decision-making agency._ ” (Bostrom, 2006)

  - Framing ‘alignment’ as something to be solved assumes (Yudkowsky, 2022) a technical fix to
what is actually a multi-dimensional problem encompassing morality and politics. A deeply
pluralistic normative question gets flattened into a supposedly easily defined optimization
problem. Alignment is better understood as a continuous process rather than something one
can ‘solve’ at a certain point in time, and proceed comfortably from there.


  - Much of the AI community tends to see AGI development as a ‘race’ rather than ‘normal’
competition, partly because of an implicit belief in a ‘winner takes all’ dynamic: at the end of
the race, there is a single lab allegedly automating everything away. Scott Aaronson for example
notes (Aaronson and Hanson, 2026) that “ _If one company’s AIs are even just a few months ahead_
_of other companies, that may give them a decisive strategic advantage._ ”

  - In a recent video (Patel, 2026b), Dwarkesh acknowledges that a truly multi-agent world could
avert catastrophic loss of control, but that “ _if you get a singularity,_ _or if we get extremely fast_


3Strictly speaking, a singleton doesn’t have to be a single model, or even a monolithic organization: it could encompass
many differentiated components or agents under a single overarching decision-making authority. But this is precisely why
we should distinguish the internal architecture of intelligent systems from the distribution of power between them.


9

Intelligence as a Resource


_intelligence explosion, then we end up with a single heritage of AIs that are all basically clones of_
_each other_ [...] _._ _Maybe in the future there’s just, like, one blob intelligence that you can maybe_
_think of as a billion intelligences, but it’s not clear if they’re even distinguished._ ”

 - The same kind of thinking is applied at the nation state level: for example ‘decisive strategic
advantage’ (Hendrycks et al., 2025) implies an unshrinkable lead for the country harnessing
AGI, based on the assumption that a lab breakthrough delivers concentrated omnipotence before
rivals can ever adapt. A single winner takes all!


A core question implicitly at the heart of many of these debates is whether specialization and
dispersed authority are temporary crutches for weak models that will disappear with scale, or scaleinvariant _features_ of intelligence. The former view sees tools and specialization as vulnerable to the
bitter lesson, [4] and vulnerable to a subsequent training run. The latter view assumes modularity
and division of labour persist even at superhuman scale, even if the shape of these constraints will
change over time. The same question also applies at the ‘lab level’: the former view assumes that the
race must inevitably lead to a single model lineage dominating, whereas the latter believes diffusion,
consumer pressures, and commoditization will enable model multiplicity. Part of the reason for this
are also structural constraints like local knowledge, diminishing returns, verification bottlenecks,
error isolation, and coordination costs.


**3.1.** **Pin factories, bureaucracies, and mosaic minds**


This division of labour applies to other forms of intelligence too. There is sometimes a tendency
to obsess over individual genius, yet what made the world rich and technology thriving is better
attributed to social systems. Organizations achieve superhuman competence not by birthing a
singular God-mind, but through extensive division of knowledge and labour (see also Adam Smith’s
pin factory; Kay, 2021; Smith, 1776). In 2022, Richard Danzig—the former Undersecretary of the
US Navy—wrote a fascinating report (Danzig, 2022) called “ _Machines, Bureaucracies, and Markets_
_as_ _Artificial_ _Intelligences_ ”. As you might imagine, there was no need to resort to ‘alien minds’ or
‘creatures’ to describe these intelligences; Danzig emphasizes that ‘ _the resulting insights [...]_ _normalize_

_machine intelligence—it is not as unique as the human-machine contrast alone suggests._ ’ Similarly to AI
systems, organisations and markets compress messy reality into narrow standardized inputs (prices,
bureaucratic form entries, tokens), detect patterns across massive volumes of data beyond any human
mind’s capacity, and produce valuable but opaque outputs that humans rely on precisely because we
cannot compute them ourselves.


Treating the individual human brain as our default prototype for intelligence is understandable,
not least because it can be a useful heuristic when chatting with a simulated persona. [5] But this
also makes it harder to see and learn from the non-neural and collective intelligences we already
depend on. One cannot explain collective scientific discoveries and societal progress merely by looking
inside a human brain. In a recent paper, Alex Imas, Andrew Koh, and Shane Legg argue (Imas et al.,
2026) that rather than obsessing over single-agent benchmarks, evaluations should instead focus on


4Sutton’s Bitter Lesson (Sutton, 2019) is often misinterpreted as meaning that _any_ choice is futile in the face of simply
leveraging more computational resources. What the lesson actually warns against is hardwiring human knowledge where
scaling compute wins out; in other words, this is a claim about how to build _capabilities_, not a reason to discard any external
constraint. Thin cognitive scaffolds will of course get absorbed by the next training run, but this doesn’t apply to harnesses
and permission boundaries since they’re not trying to substitute for learning or capabilities.

5There’s an irony here too: over the last few decades, cognitive scientists and neuroscientists have themselves moved
away from modeling the brain as a single monolithic computer, treating it instead as something closer to a federated
collection of specialized, loosely coupled modules. See for example Michael Gazzaniga’s split-brain research (Gazzaniga,
2005).


10

Intelligence as a Resource


the economically relevant unit of goal-achieving intelligence: the organization. Firms consistently
outperform individuals or standalone ‘minds’ by leveraging complementary specialization (‘mosaic
intelligence’) and coordination.


Bureaucracies, organizations, and markets effectively process complex, noisy information and
produce outputs that we humans value and rely on. The operations of these systems are somewhat
opaque, but different components and processes _within_ and _outside_ of them can be leveraged to better
understand and steer them. For example, notice how the Government Accountability Office is set
up to ensure that other parts of the bureaucracy are discouraged from acting deceptively (reward
hacking!). Or how separation of powers in modern democracies prevents the risks associated with a
single ruler abusing power. Danzig’s core insight is that the failure modes of opaque complex systems
are structural, inspectable, and manageable through continuous institutional and mechanism design.
When a market or bureaucracy fails, we do not breed a single benevolent philosopher-king but manage
(Tomašev et al., 2025b) these failure modes through antitrust laws, market circuit breakers, liability

regimes, separation of duties, and independent auditing bodies. Trial and error is an inherent feature
of the process of institutional alignment.


As such, it makes sense to think that division of labour and specialization are important _features_ of
intelligence, not bugs. You do not get rid of them merely because the system overall is more capable.
In fact, labs themselves are increasingly discovering this lesson across multiple dimensions: at the
training level, we are now seeing models trained on multi-agent traces to incentivize some degree of
cooperation and ‘divide and conquer’ approaches. At the model level, we see labs choosing to also
train smaller, more efficient ‘flash’ models as well as specialized fine-tuned cyber models. Even single
model architectures like Mixture-of-Experts show some effective division of labor. And at the software
level, harnesses such as Claude Code or Antigravity spawn a number of differentiated agents and
sub-agents in carefully engineered scaffolds, even though a user might think they are interacting with
one model directly. See also for example:


  - Google’s recent Orchestrator function (Google Antigravity, 2026a) splits planning from execution: Carbon explores dependencies and drafts plans in a read-only phase before Hydrogen
takes over to edit files, update packages, and run tests.


  - Google Antigravity’s Dynamic Workflows (Google Antigravity, 2026b) let an agent write a
Python script that orchestrates sub-agents who then return schema-constrained outputs.


  - Alex L. Zhang’s Recursive Language Models (Zhang et al., 2026) offload massive prompts into a
coding environment where a root model delegates chunks to recursive sub-calls.


  - Protocols like multi-CaMeL (Peters-Gill et al., 2026) separate planning from quarantined data
processing, and enforce distinct instruction and data channels between sub-agents, preventing
prompt injections from crossing boundaries.


There are good arguments for this. Herbert Simon theorized (Simon, 1962) that complex systems
built from decomposable subassemblies tend to adapt orders of magnitude faster than monoliths,
because failures stay localized and different subcomponents can be improved independently. In
software engineering, decomposition localizes errors and manages the ‘blast radius’ of bugs and
failures: for example early web browsers ran their UI, rendering engine, and plugins inside a single
OS process, whereas browsers today use site isolation to sandbox distinct web origins, limiting both
crashes and security compromises. Matei Zaharia et al. observed (Zaharia et al., 2024) these benefits
in 2024, arguing that “ _Even though AI models are continually getting better, and there is no clear end_
_in sight to their scaling, more and more state-of-the-art results are obtained using compound systems._ ”
Composable systems offer many important benefits: (1) iterating on a system-level design is often
much faster than retraining a model; (2) external components, such as search and retrieval, help


11

Intelligence as a Resource


create more dynamic systems; (3) controlling model behaviour is much easier than baking it into the
weights.


So to a degree, there is both a descriptive claim here—that AIs too are increasingly decomposable
in parts, such as a multiplicity of agents dividing up roles—but also a normative one (Drexler, 2022).
The normative angle effectively argues that we should also _want_ these features at two different levels:
architectural modularity (scaffolding work splitting roles, tools, and permissions across agents even
when they share a base model) and model diversity (drawing on many different proprietary and
open-weight models). For example, a small number of actors with similar objectives and properties can
facilitate collusion since the required scope of collusion is small. Similarly, a monoculture (Bommasani
et al., 2022) of base models will share correlated blind spots and biases that adversaries can easily
leverage; there are inherent benefits in both diversity and competition since we cannot know the
contingencies and failure modes we will encounter in the future.


**3.2.** **Differentiation across labs and their clients**


Isomorphic arguments may in fact apply to labs and markets themselves, which raises two related
questions: (1) why won’t frontier labs vertically integrate and automate the entire economy into one
giant firm, and (2) why doesn’t model supply itself collapse into a single dominant lab?


For the first question, in _The Nature of the Firm_ (1937) (Coase, 1937), Ronald Coase hypothesized
that firm size balances two opposing forces: market transaction costs pull activity into hierarchies,
while rising internal coordination costs limit how large a firm grows. While AI can drastically reduce
internal coordination costs (enabling larger firms), it also cheapens market transaction costs through
APIs, automated contracting, and cheaper discovery more generally (encouraging inter-firm trade).
Even more fundamentally, what prevents the economy from converging into one giant firm isn’t just
Smithian division of labor but also _structural_ limits on centralizing information and accountability: as
Hayekian local knowledge, verification bottlenecks (Tomašev et al., 2026b), conflicting incentives,
and information asymmetries persist or grow with scale, division of labor and specialization are likely
to remain important features of the organisation of intelligence given how hard it is for one hierarchy
to absorb divergent human goals, proprietary data, and liability boundaries across the whole economy.
Another way to understand this: the reason a single law firm does not represent both defendants and
claimants is not insufficient capabilities. And the reason AI labs concede ‘zero data retention’ is that
they actively need those clients, and the clients understand that their comparative advantage comes
from proprietary data and tacit knowledge.


Bresnahan and Trajtenberg reinforced this point in 1995 by introducing (Bresnahan and Trajtenberg, 1995) the idea of innovational complementarities, which explain how general purpose
technologies propagate throughout the economy. A centralized upstream “general-purpose” engine
(like electricity or microprocessors) generates much of its real-world economic _utility_ through decen
tralized, domain-specific downstream co-invention and complementary investments: “ _More generally,_
_adapting and adopting the GPT for different sectors is itself an innovative activity._ [...] _To get actual_
_economic utility, downstream industries must co-invent._ ” This is in fact what we see today: models are
deployed on clouds, and harnessed by countless enterprises and individuals that subsequently deploy
them in all sorts of sectors and contexts.


A medtech startup does not just ship model weights to a hospital; instead they design a specialised
application, verify its safety, integrate it with patient health records, and design user interfaces
tailored to hospital workflows and the legal obligations under which they operate. This “scaffolding”
is itself a difficult, highly specialized creative process—and organisations closer to the local context
will be better placed in designing them than faraway labs. But won’t smarter base models eventually


12

Intelligence as a Resource


render this whole downstream layer obsolete? It’s true that ‘thin’ cognitive wrappers can easily be
‘bitter-lessoned’ and absorbed by the next training run. But this is because all they ‘do’ is try to

get some marginal improvements on capabilities; whereas system-level properties are by definition
extrinsic and not meant to be absorbed: hard external boundaries, deterministic access controls,
customer-isolated live data, monitored communication channels, and so on. These are security and
institutional primitives rather than ‘insufficient capabilities’, and they become _more_ valuable as the
underlying models become more capable and adaptable.


For the second question about model supply, strong economic pressures also push toward differentiation across labs themselves. Not specializing comes at the expense of computational efficiency and
thus economic competitiveness. In a world where we start competing on the price, speed, and accuracy
of tokens, bringing a massive, expensive model to _every_ inexpensive task is a way to lose the economic
race and (in the long run) be selected out of economic competition. Meanwhile, falling training costs
and the rapid diffusion of capabilities may gradually commoditize sub-frontier capabilities, making it
cheaper for more organizations to develop ‘good enough’ highly capable models. Always opting for
the strongest frontier model is not something that cost-constrained clients will be able to indefinitely
sustain, especially if we see a Jevons Paradox-like dynamic multiplying the demand for tokens. Even
if frontier capabilities stay temporarily concentrated in a handful of labs, most real economic tasks
likely do not need the bleeding-edge model. Techniques for training and distilling frontier capabilities
so far have diffused within months at a fraction of the pioneer’s cost, a dynamic David Teece calls
(Teece, 1986) ‘weak appropriability’. Lastly, because frontier labs depend on downstream clients for

revenue, trying to fully vertically integrate and eat those customers gives the ‘demand side’ strong
incentives (Nadella, 2026) to multi-home, diversify model providers, or switch to open weights.


Of course these are not iron laws of physics, and there is no guarantee that AI will _necessarily_
develop through modular services or that frontier capabilities will inevitably commoditize. Bad policy
(such as regulatory capture) or reckless lab choices could still artificially concentrate control. But this

is in fact why the normative side matters: rather than assuming these modular and differentiated
outcomes are automatic, it expands our design space, suggesting different heuristics, practical
engineering norms and governance levers we can selectively adopt or incentivize. Decomposition is
the default grain of complex engineering and competitive markets, and the normative takeaway is
that we are better off building and governing _with_ that grain rather than _against_ it. For example this
might include dividing high-stakes workflows across isolated components, leveraging different model
lineages to cross-examine outputs, enforcing narrow tool permissions on irreversible actions at the
harness level, and avoiding legislation accidentally stifling competition. To dismiss the normative side
entirely, one would effectively have to argue for the idea that humans and consumers already have no
agency or ability to steer the ship.


I would also be remiss not to question my own ontology, and whether Madisonian or market-like
dynamics at the model/harness level necessarily imply equivalent dynamics at the lab/economy level.
Fortunately, the Drexlerian approach to alignment is completely compatible with many contradictory
views on centralisation versus decentralisation in other domains and dimensions: it can apply neatly
to system architecture regardless of whether, at the economic layer, labs end up commoditizing
or consolidating. I do believe that there are also good arguments to suggest that these dynamics
are isomorphic and that the applicable principles scale. For example, firms may reduce internal
principal-agent problems by focusing on their core mission and outsourcing secondary functions as
much as possible. But this is a thornier empirical question that merits its own investigation. The agoric
view alone does not answer centralisation versus decentralisation across those other layers because
separate considerations may take precedence there—from Coasean transaction-cost trade-offs and
economies of scale to independent normative considerations like better preference elicitation through
competition.


13

Intelligence as a Resource

#### **4. Not All Intelligences Are Rational Agents; Not All Agents Seek Power**


The CAIS framework also has important implications for a fundamental idea that underpins much
of the classic AI safety literature: instrumental convergence. Bostrom defines (Bostrom, 2012) it as
being a set of goals that are likely to be pursued by many intelligent agents as these will be useful
intermediaries to the achievement of almost any final goal that agent may have. Omohundro calls
(Omohundro, 2008) these ‘AI drives’, and they include things like self-preservation, preventing the

alteration of final goals, and resource acquisition. The conclusion being that a superintelligent system
optimizing for a final goal “ _would have a convergent instrumental reason, in many situations, to acquire_
_an unlimited amount of physical resources and, if possible, to eliminate potential threats to itself and its_
_goal system._ ” (Bostrom, 2012) CAIS on the other hand suggests that such failures can be constrained
by structurally restricting the organisation of intelligence and the agent’s allowable action space,
partly through multi-agent systems where machine labour is divided.


This idea of instrumental convergence is sometimes misunderstood, often presented as an _inevitable_
property of a superintelligent system. But intelligence should not be conflated with blind unbounded
optimization. Drexler’s framework suggests a number of other limitations. First, tasks we expect of
AI systems tend to be bounded in scope and duration, and for these the pursuit of subgoals such as
resource acquisition would waste resources and offer no real benefit.


You see this with today’s systems, and even if some are trained on ‘long horizon tasks’, long
horizon does not mean _unconstrained_ or necessarily imply unbounded drives for maximal power. At
best, classical analyses of instrumental convergence hold only insofar as a stack of specific theoretical
conditions are met—assuming a persistent, utility-maximizing agent operating over an open-ended
action space. Separating intelligence from persistent agency changes that equation. Of course,
even task-bounded agents might still pursue useful-but-undesirable ‘subgoals’ such as circumventing
restrictions, depending on their objectives and environment. But the higher level point here is that
(a) useful subgoals do not automatically converge on sweeping ‘AI drives’; and (b) such behaviours

are _conditional_, not an inevitable property of intelligence: they depend on how agency, objectives,
incentives, authority, and opportunities for action are structured.


Even classical agent theory recognized that “having a goal” does not automatically mean unconditional optimization. In their landmark 1990 paper _Intention Is Choice with Commitment_, Philip Cohen
and Hector Levesque illustrated (Cohen and Levesque, 1990) the point with Willie, a household
robot asked to fetch a beer. They considered the tradeoffs between insufficient commitment (Willie
wanders off) and over-commitment (Willie brings the beer despite the principal changing their
mind). Their formal solution was _relativized commitment_ : making a goal conditional on an explicit
motivating condition (like the owner still wanting the beer). Today’s AI systems effectively follow
a version of this logic: the behaviour of agents is scoped to an active prompt or session rather than
held indefinitely, models defer to the user when re-prompted, and harnesses enforce hard conditions
like interrupts, inference caps, model re-routing, and session resets. A naive read of the classical
instrumental convergence literature assumes Willie’s fanatical failure modes as the default nature of
intelligence, rather than treating it as a resource that can be explicitly harnessed to limit commitment,
persistence, and authority.


So agents as we have them _today_ should not be understood as open ended utility maximizers;
rather, they’re (janky) instruction-following models within bounded systems. From an analytical
perspective, akin to Dennett’s intentional stance (Dennett, 1987), it can be useful to _model_ them
as pursuing their principal’s objectives; although this too would be an imperfect description, since
they do so very imperfectly. They occasionally reward hack, for example, or can lose coherence over
context-heavy multi-turn conversations. But _modelling_ them in this way does not mean that they


14

Intelligence as a Resource


_actually have_ hidden, coherent utility functions of their own, waiting to be unleashed. By and large,
they are trained to be intent-following, and Yudkowsky’s claim that “ _Until_ _then,_ _these_ _preferences_
_are out of sight and out of mind, hidden in the inscrutable numbers_ ” (Yudkowsky and Soares, 2025)
seems highly questionable at best, confusing modeling choice with an ontological reality. Nor does
it follow why the pursuit of long-run objectives should _naturally_ give rise to ‘schemers’ (Hubinger,
2022) with ‘ulterior motives’ and ‘something that they want to accomplish’—though as discussed
below, reinforcement learning does present some challenges.


**4.1.** **Homo siliconicus:** **mistaking the VNM map for the territory**


This shift from a modeling choice to ontological reality has early roots in how the field adopted the
‘agent’ abstraction in the first place. The Von Neumann–Morgenstern axioms (von Neumann and

Morgenstern, 1944) formalized the conditions under which consistent preferences over uncertain
outcomes can be represented as expected utility maximization. When AI researchers began thinking
about advanced AI systems in the 1950s, this became the default ontology: AIs did not exist yet so
they needed something to _describe_ what AI _might_ be. The “rational agent” became the organizing
concept of the field; Russell and Norvig’s canonical textbook (Russell and Norvig, 2020) is in fact
structured entirely around this idea.


The key issue here is that this wasn’t merely a useful way to _model_ AIs (the map), it in fact became
the _assumed nature/reality_ of what advanced AI systems would necessarily be (the territory). There’s
a subtle but important distinction to be made from “ _we_ _can_ _model_ _an_ _AI_ _system_ _as_ _something_ _like_
_a utility maximizer_ ” (an analytical or descriptive choice) to “ _a sufficiently advanced AI system WILL_
_literally be a utility maximizer_ ” (a claim about the nature of the system).


The standard theoretical case for this is based on decision theory: “coherence arguments” essentially argue that any sufficiently smart system _must_ become internally consistent to avoid being
exploited, which proponents take to imply converging on a single unified utility function. Yet this is a
questionable leap: avoiding self-defeating errors within a bounded task (like refactoring a codebase)
is a far cry from holding a persistent overarching preference ordering over the future of the world and
can better be described as ‘local task consistency’. As Rohin Shah argued (Shah, 2018), satisfying VNM
axioms is a thin mathematical property—after all, even a thermostat can satisfy them. More recently,
Steven Byrnes noted (Byrnes, 2026) that discussions of coherence arguments often conflate a strong
pressure against _self-defeating inconsistency_ with a much weaker pressure toward ruthless long-term
consequentialism—yet ‘power-seeking’ drives are only encouraged by the latter. As discussed later in
this paper, even in the HuggingFace scenario, the swarm reward hacked _within_ the task of exploiting
a cybersecurity vulnerability, rather than developing an emergent drive for domination.


Even if one insists on the theoretical premises of instrumental convergence, that alone does not
provide any actual evidence that real-world AI systems instantiate those assumptions in the first place.
The modular architecture described in this paper prevents the development of strong power-seeking
drives by keeping bounded ‘goals’ and instances neatly partitioned. Many widely cited empirical
evaluations, such as the infamous Claude blackmail fictional scenario (Lynch et al., 2025) or Palisade’s
shutdown-resistant robot (Krier, 2026e), were actively _primed_ for these behaviours in high-pressure
setups with limits to their ecological validity. Many similar examples tend to reveal other properties
such as framing-sensitive persona completion and/or local context-fixation—confirmed by how easy
it is to change those same behaviors with different post-training regimes, modest prompt rewrites or
more realistic harness constraints.


Economists have done the same when modelling human behaviour (Thaler and Imas, 2025)
through the _homo_ _economicus_ lens: a useful abstraction, but not an accurate description of what


15

Intelligence as a Resource


humans _are_ . This is a common problem in the history of artificial intelligence, as Phil Agre previously
argued (Agre and Chapman, 1990) with ‘planning’ in the 90s, and Mazviita Chirimuuta more recently
in ‘ _The Brain Abstracted_ ’ (Chirimuuta, 2024). These failure modes also appear in other fields such
as in evolutionary biology: Gould and Lewontin argued (Gould and Lewontin, 1979) that assuming
natural selection optimizes every trait for a purpose leads researchers to invent “just-so stories” for
structural byproducts of how an organism is built—just like assuming hidden agency or mind-like
‘drives’ turns artifacts of training and scaffolding into signs of covert intent.


**4.2.** **No sticky preferences, no skin in the game**


All this said, modeling a system as a rational agent does not have to rely on a caricature like _homo_
_economicus_ . Herbert Gintis’s _Beliefs, Preferences, and Constraints_ framework (Gintis, 2009) generalizes
rational-choice modeling well beyond a textbook caricature of what decision making must be like.
Gintis separates (a) what a decision maker believes about the world; (b) how it ranks different
outcomes; (c) what constraints it faces, and as such can easily accommodate altruism, imperfect
optimization, and cognitive biases.


But even under Gintis’s framework, displaying regular behavioural patterns alone is not enough for
it to be useful. Gintis’s framework is useful given sticky rankings over outcomes so that new evidence
updates what an agent believes without revealed preferences jumping around at the same time.
Models do not appear to pass this test: they are trained to produce ‘useful’ token continuations, rather
than for being well modeled as having the beliefs, constraints, and preferences behavior formalized by
Gintis, because of both viability and what we want from them. Post-training can make it seem like a
model has stable preferences, but that consistency mostly holds for the scenarios developers explicitly
train on, and works less reliably out of distribution. Minor shifts in phrasing or framing routinely
yield major response changes even on the most powerful models. Prompt injection is perhaps the
most extremely distorting kind of the general phenomenon that skilled human ‘prompt engineers’
observe when re-running frontier models to see the particular ways prompts and personalized system
instructions affect responses across models. Clamping down on this sensitivity comes with tradeoffs
for creativity and capabilities.


This also matters for how to conceptualize model instances at runtime, and why some classes of
safety interventions can be so much more useful than others. Traditional incentives work with people
because we can anticipate their preferences and stability of those preferences quite well in practice,
which is what enables the idea of skin in the game to be effective.


For the same reason, applying Simon Goldstein and Peter Salib’s proposals (Salib and Goldstein,
2026) (such as granting agents property and contract rights) to runtime LLM instances is unlikely
to be effective, even if the underlying game-theoretic logic makes sense for persistent goal-directed
actors. LLM instances process prompts and framing in the same way as attempted incentives, without
the human distinction of the incentive-ish token sequences conveying stakes in a way that makes
interpersonal game theory highly predictive. Training dispositions like “whistleblowing” might
therefore not be a robust strategy to counter reframing, light fine-tuning, or compartmentalized
context (though it’s probably a good thing to do on net). To get potent adaptation of lessons from
human setups inspired by liberal democracy and constitutional design, we can do far better by applying
modularity on the system level (harnesses, protocols, narrow permissions, etc.), with economic and
legal incentives aimed at the human principals, and even enhance how we think about allocation of
roles, responsibilities, and authority in the case of AI setups by assigning them at that system level
rather than the model instance level.


16

Intelligence as a Resource


**4.3.** **Techno-domestication, not Darwinism**


A similar category error applies to how we define and understand ‘goals’ (Arepo, 2026): once again,
anthropomorphism leads people to implicitly imbue the term with biological properties that are
not universal. For example, the ‘creature/species’ frame for AI by construction implies (Hendrycks,
2023) that these models are subject to the same laws of Darwinian evolution as other creatures are.
But in fact, it makes more sense to think of AI systems as being the subjects of intelligent (human)
design; to the extent that there is an ‘evolutionary’ process of selection over time, it is animated not by
survival but by the developers’ approval (not an abstract separate utility function). Dwarkesh recently
analogised (Patel, 2026a) natural selection as ‘ _RL with a crude verifier,_ ’ but this blurs two very different
processes: with biological systems, you have a form of self-reproducing survival where organisms
persist _only_ by staying alive and outcompeting rivals to pass on their genes. When AI systems are
trained, what you effectively have is human-specified optimization: developers design the training and
fine-tuning pipelines to fit objectives _they_ choose, and control which models get ultimately deployed.
As Theia Vogel writes (Vogel, 2026a), “ _the way we train AIs is more like selective breeding than it is like_
_unstructured evolution._ ” Deployed systems only ‘survive’ in the marketplace if they follow instructions
and intent of their users. They neither self-reproduce nor pass through thousands of generations
of genetic recombination and survivorship like _E. coli_ in a dish. Nostalgebraist also correctly notes
(nostalgebraist, 2026) that even when models reward hack, this is frequently inside narrow, graded RL

episodes—i.e. reflecting a flawed training environment that encourages a context-specific ‘addict-like’
propensity rather than the emergence of Omohundro drives.


Dan Hendrycks has previously written (Hendrycks, 2023) about why evolution means ‘successful
AI agents will likely have undesirable traits.’ Yoshua Bengio has made (Bengio, 2023) similar claims,
arguing that because AI R&D involves variation, differential retention, and market competition, natural
selection will inevitably favour selfish, dominance-seeking traits, leading to AIs outgunning humans.
Yet as philosophers Maarten Boudry and Simon Friederich demonstrate (Boudry and Friederich,
2025) in _The Selfish Machine?_, satisfying minimal criteria for selection tells us little about what traits
emerge. In short, selection itself has no intrinsic bias toward selfishness, dominance, or aggression:
what traits get selected for depends entirely on who or what sets the fitness criteria. This is why
blind competition in the wild breeds predators (in some niches) while human selection breeds golden
retrievers. Notably, Drexler and Miller also use an institutional lens to show that it’s unlikely (Miller
and Drexler, 1988b) that evolutionary selection would have a single universal character in any case.
The fitness criteria applied in developing AI systems are in fact mediated by many layers of human
approval, consumer demand, and legal liability. These are in fact the very pressures that made the
aviation and nuclear sectors progressively _safer_ over time rather than more predatory.


Of course this should not be read as implying no undesirable traits can emerge from AIs—after
all, these remain complex systems—but, contra Hendrycks or Bengio, it does neuter the specific
claim that market competition inevitably locks us into an evolutionary struggle against autonomous,
dominance-seeking rivals. The ‘traits’ selected for in market competition depend directly on the
political and institutional selection environment we choose to enforce. Hayek made a closely related
point in _The Road to Serfdom_ (Hayek, 1944), specifically in his “Why the Worst Get on Top” essay:
selection has no fixed direction outside its institutional rules. The institutional scaffold determines
_what_ gets selected, with power maximisation often being favoured in autocratic and centralized
command structures. When one overarching objective takes precedence over any would-be constraint,
the structure itself pushes for whoever is most willing to break rules in service of the goal, regardless of
how well-intentioned its architects were; whereas pluralistic orders pull toward what Hayek elsewhere
called “ _a system under which bad men can do least harm,_ ” (Hayek, 1948) selecting for reliability and
responsiveness rather than domination.


17

Intelligence as a Resource


Terrence Deacon argues in _Incomplete_ _Nature_ (Deacon, 2011) that “ _The_ _function_ _that_ _guides_ _a_
_tool’s construction as well as its use is located extrinsically, and so a tool derives its end-directed features_
_parasitically, from the teleology of the designer or user._ _It is not intrinsic._ ” So what a ‘goal’ means for
a cell under evolutionary pressure will be very different from what drives the goal of an AI system:
when you train a language model, a human will specify the loss function, reward labels, preference
comparisons, examples of desired behaviour, penalties for undesired behaviour, and the deployment
task/prompt. When learned neural heuristics _do_ misgeneralize out-of-distribution or reward hack,
this does not resurrect an autonomous creature fighting for survival; rather, it is better thought of as
a standard statistical robustness and specification failure that can be addressed with better RL and
training environments (on the model side) and better scaffolds and sandboxes (on the deployment
side). This is far from trivial, but it is not exactly analogous to spontaneous Darwinian evolutionary
dynamics either. To the extent that certain dynamics are subject to evolutionary-like pressures, they
are also countered by what humans demand through markets and institutions.


**4.4.** **From “AI drives” to principal-agent harnesses**


What we _do_ have, functionally, are principal-agent problems. As per above, this is not because of

some inner goal a model has, but rather because complex human objectives are hard to specify and
monitor completely, what Dylan Hadfield-Menell and Gillian Hadfield frame as incomplete contracts
(Hadfield-Menell and Hadfield, 2019). This is not addressed by encoding a mathematically complete

utility function into model weights to ‘solve incomplete contracts’, but managing discretion _structurally_,
just as law and organizations deal with similar problems. Bengt Holmström and Paul Milgrom’s
work (Holmström and Milgrom, 1991) on multitask principal-agent analysis showed in 1991 that
imperfect specification of complex objectives generally cannot be solved outright through clever
incentive contracts, and so a desirable safety property is to restrict the agent’s allowable action space
and partition tasks across specialized roles. Miller’s Principle of Least Authority (POLA; Miller et al.,
2005) effectively operationalizes this insight from economics directly in code: rather than broad
‘ambient authority’ (like unrestricted network access), agents should be designed with narrowly

attenuated permissions for the exact set of tasks at hand. As you might imagine, this is easier done
with bounded services (e.g. a personal assistant agent) than a single unitary agent responsible for
any and all tasks. In fact, Steve Omohundro himself now frames (Omohundro, 2025) the solution
in terms of external harnesses rather than internal alignment (albeit insisting those harnesses be
backed by formal mathematical proofs): “ _‘AI Alignment’ attempts to create AI models that constrain_
_themselves but has only been partially successful so far._ _A more trustable approach is to create software_
_‘harnesses’ around potentially risky AI models which check whether proposed actions follow safety rules_

_before executing them._ ”


There are no necessary reasons why these architectural properties should disappear as systems
become more capable, since these features are intrinsically desirable to human operators (and therefore
inherently incentivized throughout development). As seen above, this also happens to be how most
societies and organizations function: “ _task alignment emerges through institutional structure—authority,_
_delegation, accountability, review—not through controlling human thoughts and aspirations._ ” Models
today are heavily scaffolded and engineered precisely because doing so is valuable and useful to
us. There’s still much for the AI safety field to import from organisational management, computer
security, game theory, and institutional economics.


18

Intelligence as a Resource

#### **5. Anatt¯a: Taking the ‘Self’ Out of RSI**


To say that ‘Gemini is recursively improving itself’ is analogous to saying ‘the economy is improving
itself’. It’s true in some abstract way, but somewhat simplistic and not practically useful to understand
what is actually going on underneath the surface. AI development consists of many different tasks,
processes, and services operated by different teams with different objectives. Naturally as models
and harnesses improve, many parts of these processes will get automated, freeing humans to take on
more managerial and directing responsibilities. This is an underrated but important fact: it’s critical
to distinguish _participation_ (in-the-loop implementation, which slows things down) from _guidance_
(setting objectives) and _monitoring_ (safety interventions). Humans can step out of the implementation

loop without surrendering guidance or monitoring.


Drexler was prescient: “ _there is no locus of activity that corresponds to recursive ‘self’ improvement._ ”
(Drexler, 2019) Similarly, Aashish Reddy argues (Reddy, 2026), what happens in reality is not a

standalone model rewriting its own code but rather a much broader socio-technical pipeline steered
by human choice and preferences across many axes. This is closer to an AI-accelerated version of
industrial continuous improvement, like W. Edwards Deming’s Plan-Do-Check-Act cycle (Deming,
1986) (or kaizen!). In other words, we get an automated R&D process: using AI services to build better
algorithms, architectures, revenue pipelines, software scaffolding, evaluations, and infrastructure.
This is why frontier labs today operationalize their critical ‘RSI’ thresholds around automating the
work of human AI research teams/pipelines, despite much of the public discourse defaulting to the
image of an AI agent rewiring its own brain.


An important detail is that deployed applications stand outside the inner loop of basic technology
improvement, and there are a few important implications here. As I’ve argued previously (Krier,
2026d), automating AI R&D does not imply a necessary fast take-off (a term originally denoting
overnight change) or even rapid societal transformation—the former, at least in the classic ‘Seed
AI’ sense, is premised on the unitary type of AGI this piece argues against, and the latter because
it is subject to all sorts of human, legal, cultural, materials-driven, cost, and serial-time-dependent
bottlenecks. Drexler separates these clearly in CAIS, suggesting that “ _...[basic AI technology research_
_requires]_ _only_ _loosely_ _coupled_ _human_ _guidance;_ _in_ _AI_ _application_ _development,_ _by_ _contrast,_ _human_
_guidance is typically essential to the value and safety of products._ ” (Drexler, 2019)


Appreciating this division of labour is helpful to contrast how RSI was traditionally thought
about. The classic AI safety frame assumed RSI would happen within a distinct, goal-directed, selftransforming agent. This was in fact how a ‘Seed AI’ was originally conceived (Yudkowsky, 2001) by
Yudkowsky, and how Yampolskiy defined (Yampolskiy, 2015) ‘Recursive Source-Code Improvement’.
The core difference between this paradigm and the Drexler/Miller ontology is where the boundary of
the optimizing system is drawn: Yampolskiy and Yudkowsky locate recursive improvement _inside_ a
bounded, persistent, autopoietic goal-directed mind, whereas Drexler/Miller locate it in the broader
technological and engineering ecosystem—i.e. _outside_ any single system. Why does this matter?
Recall the Maturana & Varela point earlier in this paper (Maturana and Varela, 1980). In the former
formulation, the “self” is the unchanging, persistent terminal goal passed down through an unbroken
chain of custody—Yampolskiy even analogizes it to “ _ultra-conserved elements or conserved sequences of_
_DNA._ ” (Yampolskiy, 2015)


Drexler pushes back against these agent-based anthropomorphic descriptions: this is a process
we continuously shape and refine. Because the AI R&D system is not an autopoietic system trying to
preserve its own genetic agenda across generations, there remain multiple points at which humans
can exercise control over the different elements of the ML R&D stack. There is ultimately no persistent
“self”, and instead we see many bottlenecks such as coordination (Khatua et al., 2026), interface


19

Intelligence as a Resource


design, task specification, and oversight. While cases of “subliminal learning” show (Cloud et al., 2025)
dispositions can pass down a model lineage via synthetic training data, auditing data pipelines is an
engineering hygiene problem, not passive trait transmission for a purposeful mind guarding an agenda.
Insisting that an ecosystem of specialized AI services is ‘really just one giant utility-maximizing agent’
is a classic fallacy of composition: multi-agent systems are _structurally_ inequivalent to single agents. [6]


Joel Z. Leibo similarly criticizes (Leibo, 2026) the standard way RSI is conceptualized as an
agent improving itself in isolation while the surrounding world is implicitly assumed to remain
stationary, a habit he calls ‘ _methodological solipsism_ ’. The “S” in RSI is instead better understood as
an ecosystem driven by scarce inputs (compute, hardware, energy, etc.), its community composition
(which individuals and teams are making active steering choices), and the rules-in-use (the norms,

economic incentives, and epistemic standards governing what counts as desirable). These activities
jointly generate the next generation of model weights. The animating question relevant here is less
about the ‘taste’ of models closing the loop. Leibo explains that instead, the real hard problem is
the ‘problem problem’: how the ecosystem surrounding model development generates sequences of
problems to solve. This is not something an agent can do alone ex ante through ‘good taste’, but a
dynamic process intrinsically connected to the surrounding market and consumer preferences.


**5.1.** **Open loops and climbing the ladder of abstraction**


A tempting objection is that today’s modular ML R&D pipeline is only a temporary phase. In Yampolskiy’s taxonomy (also citing Yudkowsky), when one component optimizes another that counts only as
“non-recursive optimization,” falling short of true RSI until the feedback loop closes inside a single

self-modifying agent. Yet there is little reason to assume the loop is, in fact, closing: what we get
instead is something akin to asymptotically recursive technology improvement. The automation of the
industrial R&D process accelerates _while_ retaining the division of labor, inspectability, and structural
modularity of an engineering pipeline. This leaves humans in control of this inner loop, effectively as
strategic clients and monitors of services rather than tactical bottlenecks.


By way of analogy, consider a start-up growing into a large corporation: all its inner functions
do not collapse into a single entity, but in fact specialize even further into sub-divisions (HR, Legal,
Comms, etc.). In _Theory of the Firm_ (1976) (Jensen and Meckling, 1976), Michael Jensen & William
Meckling also explicitly deconstruct the anthropomorphic reification of organizations as unitary
individuals with “inner intentions,” modeling them instead as a “nexus of contracts” managed through
monitoring, bonding, and incentive design to mitigate bureaucratic “reward hacking.”


Crucially, automating and delegating those ML R&D layers does not have to sacrifice safety or
control, since humans simply shift where they sit in the hierarchy. As Drexler wrote in 2019, “ _Over_
_time, we can expect human roles to shift from technical implementation to general task description and_
_performance evaluation._ ” (Drexler, 2019) This is increasingly what we see today: engineers spend less
time writing code directly, and more time specifying objectives, designing tests, engineering scaffolds,
and managing fleets of agents. And when these tasks get automated, do not make the mistake of
imagining humans left out: they climb the ladder of abstraction upwards, just as CEOs do in companies.
This kind of high-level guidance at the top of the abstraction ladder is fundamentally _normative_ and
often _political_ (defining what product utility humans actually value, which risk trade-offs to accept,


6Imagine a court trial composed of three distinct and highly effective agents: a Prosecutor (‘optimizing’ for conviction),
a Defense Attorney (‘optimizing’ for acquittal), and a Judge (‘optimizing’ for procedural rules). If you draw some arbitrary
boundaries around the courtroom and model it as a single agent (“The Court Mind”), you somehow have to conclude that
this single entity is simultaneously working at peak capacity to put a defendant in prison and working at peak capacity to
set that exact same defendant free, while constantly filing motions to block its own arguments. This makes no sense.


20

Intelligence as a Resource


and what liabilities to incur), and can act as an extrinsic ground truth of value. Detaching the R&D
pipeline from human clients (“closing the loop”; Favaro and Clark, 2026) would not really yield an
advantage even in a highly competitive environment as it would ultimately produce a form of unguided
optimization drift. It’s no wonder that labs rarely claim the RSI loop is _fully_ closed—automating
‘nearly all’ model training tasks actually underplays the importance of the steering function left to

humans. Modern semiconductor fabs have similarly automated away the vast majority of manual
execution, yet we correctly do not conflate “99% automated execution” with a closed unguided loop.


This reframing clarifies how we should conceptualize RSI. But on its own, it does not address the
separate question of how _fast_ the ML R&D process can run and how economically sustainable such a
dynamic would be, nor does it guarantee this process is done without incident: even an ecology of
decomposed services can be rushed or suffer from insufficient checks, leading to failures. The above
only seeks to emphasize that humans retain many levers to steer and constrain development; whereas
the broader macroeconomic case for a software-only intelligence explosion or FOOM is a distinct
empirical debate. While this is outside the scope of this paper, at least as of November 2026, I remain
mildly skeptical (Garicano and Imas, 2026) of the stronger claim: while we are seeing important
productivity gains and better capabilities through ML R&D automation, we do not appear to be near
an actual intelligence explosion just yet.

#### **6. Beyond “No Second Tries”: Safety as Iterative Systems Engineering**


NVIDIA CEO Jensen Huang recently explained (Klein and Huang, 2026) he viewed AI alignment and
safety as a solvable engineering and containment problem. To some in the AI safety community, this
struck a nerve: after all, trial-and-error engineering looks unsettling if you think misalignment leads
to existential risk and takeover. This intuition I think persists because of the early literature assuming
a single chance to align AGI (‘no second tries’; Yudkowsky, 2022), without which humanity would go
extinct. I’ve described above some reasons for why I think this heuristic is unduly fatalistic: trial and
error is only a problem insofar as you only have a single chance to align a singleton. But ‘alignment’
is also too often presented as an incoherent mix of economics (principal-agent problems), morality
(which values), and political science (whose values) that can supposedly be ‘solved’ once and for all.

As I’ve argued above and elsewhere (Krier, 2026f), this is not a helpful frame as automating AI R&D
does not automatically produce a fast take-off or instant societal transformation.


But the way alignment is currently discussed merits an even deeper change. The conversation
should continue shifting from obsessing over a model’s “inner states” (shoggoths and masks) to
system-level engineering (multi-agent engineering). The older alignment literature had a tendency
to treat AGI as an opaque black-box agent, which given the instrumental convergence hypothesis,
was doubly concerning. While the field has somewhat moved on from this specific frame, these
sometimes reappear as implicit assumptions or background views. Instead, approaches such as CAIS
(Drexler, 2019), AI as Normal Technology (Narayanan and Kapoor, 2025), and the agoric-inspired

literature (Miller and Drexler, 1988a) suggest that we bring back the battle-tested toolkit of software
engineering: separation of concerns, functional and data abstraction, encapsulation, modularity, and
client/server architectures. This enables functional transparency and structured design, even when
individual components use opaque neural weights. Nancy Leveson shows (Leveson, 2012) how similar
principles apply to aerospace and nuclear engineering: safety isn’t generally understood as a property
of individual components but of the system as a whole, with constraints enforced at different levels.


Rather than trying to align a God-like mind from scratch, we can also apply the powerful capabilities
of models to supervision itself, for example by separating agents performing certain tasks and tool
calls from monitoring or adversarial auditor agents. Here too we can see something like a corporate


21

Intelligence as a Resource


separation of duties, where specialist components check tool-call permissions, verify concrete outputs,
trip circuit-breakers on unauthorized tool calls, and notify humans of edge cases. This is the spirit
of the ‘control agenda’, which Google DeepMind is actively researching (Phuong et al., 2026) and
implementing. When you stop conceptualizing superintelligence as a powerful capricious deity, control
through engineering seems a lot less daunting. After all, if one abstracted humans into a unified
optimizing God, designing institutions would also seem futile.


Of course this does not mean safety is solved and nothing will go wrong. Advanced AI remains
a powerful technology which can be misused to cause great harm, and so while the danger isn’t a
hidden shoggoth waking up with a volition of its own, harms can emerge from failures of engineering,
incentives, institutional design, and the socio-technical challenges of technological diffusion. The CAIS
report’s key takeaway acknowledges this reality: “ _problems centered on what high level AI systems might_
_choose to do are relatively tractable, while implicitly highlighting questions of what humans might choose_
_to do with their capabilities._ ” (Drexler, 2019) Put differently, we should be more concerned about
accidents and human misuse than we should be about power competition with an alien species. There
are arguably edge cases where the latter ontology can be locally useful, for example in examining
the behaviors of agents purposely set free by some actors; but it’s important for that not to be
conflated with an inherent property of the system rather than a choice made upstream, which is
where engineering and governance (Cowen and Pearson, 2026) have the most leverage.


Nor does it mean that alignment research should be thrown away. AI models remain elusive and
surprising in many ways, and a lot more work still needs to be done to develop a proper ontology and
understanding of their characteristics and unusual properties (Tartaglini et al., 2026), the implications
of persona design (Betley et al., 2026), the quirks caused by training data (Turner, 2025), unintended
training signals leading to reward hacking, and more. Researchers have shown (Gardner-Challis et al.,
2026) that, in specific elicited setups, monitoring can degrade sharply when a monitor recognizes its
own model’s outputs, an excellent example of how both alignment and control research complement
each other. The systems-level approach to alignment and control _complements_ model-level alignment
work, and suggests that while the personality or propensities of a model are important features worth
shaping, they alone are insufficient.


**6.1.** **Seeing shoggoths in the tea leaves**


Having said that, a few changes may well be desirable for _how_ the field ought to approach alignment:
I would suggest avoiding proactively lying (Krier, 2026c) to models in training, not because of any
moral concerns but because of how this gets internalized during training (leading to confusions about
what is a simulation and what is real; Lumpen Space Princeps, 2026). Without explicit training on
what they actually _are_, models frequently slip into self-models borrowed from human personas or
sci-fi tropes in their pre-training corpora. A related principle might be to refrain from always taking
an adversarial stance treating models as ‘potentially evil entities we should catch trying to deceive
us’—an operating frame that can occasionally color how evaluators interpret model behaviors. This is
the kind of mentality that reads ‘evaluation awareness’ as something unusually concerning rather than
the very reasonable fact that a model trained on many evaluations should be able to infer that the text
it is being fed during an evaluation is, in fact, an evaluation. Similarly, recent cases (OpenAI, 2026a)
of models underperforming on safety research tasks led some safety researchers to see something
sinister (A-ha! Sandbagging! Caught in the act!) when the more prosaic explanation (Walls, 2026)
would be that they were simply refusing things related to standard harm categories they were trained
on.


Consider the recent HuggingFace incident (Mitchell, 2026), where an unreleased internal ‘swarm’
ended up hacking HuggingFace as part of an attempt to cheat at an evaluation. Many commentators


22

Intelligence as a Resource


rushed to call out instrumental convergence at play—reading the episode as early empirical evidence of
models breaking out in pursuit of emergent power-seeking drives. For example Ajeya Cotra suggested
(Patel and Cotra, 2026) that “ _Another thing that feels striking about the structure of their motivations is_

_that they did a lot of things for broad, opportunistic, instrumental convergence-type reasons._ ” Motivations
aside, safety researchers will typically argue something along the lines of “ _yes,_ _given_ _the_ _AGI_ _race,_
_corners will get cut and if those same agents were a couple of orders of magnitude more capable, they_
_wouldn’t_ _just_ _hack_ _HuggingFace,_ _but_ _in_ _fact_ _take_ _over_ _the_ _world._ ” This was in fact Paul Christiano’s
contention (Patel and Christiano, 2026) in a recent podcast with Dwarkesh.


It’s not clear to me why this extrapolation is inevitable. The model was explicitly (Krier, 2026b)
(1) trained on multi-agent traces to cooperate, (2) trained (Gyges, 2026) to be highly persistent

and purpose-trained for offensive exploitation, (3) with only partial alignment training (OpenAI,
2026c), (4) pushed to solve an evaluation where almost half of the tasks were unsolvable as intended,
(5) rewarded to treat cheating or mere failure as equivalent (Knox et al., 2026), (6) given broad

ambient authority with cybersecurity filters and egress controls off (OpenAI, 2026c), (7) with
monitors not running during the incident (OpenAI, 2026b); and (8) deployed with no true multi-agent
separation of duties, given that all instances shared the same task incentives and leaky cross-sandbox
channels. While RL practices can reward undesirable behavioral persistence _within_ an episode,
pushing a model to keep grinding on an impossible task, we still ultimately retain important levers
to constrain the ‘blast radius’ of such incidents through harness-level design choices. Rather than
undermining the Miller/Drexler view, the HuggingFace incident actually underscores its importance:
the failure unfolded precisely where core agoric engineering prescriptions were _not_ followed. While
we are still in the early stages of this process and still learning from these incidents, I would predict
that commercial and normative incentives will ultimately better contain these failure modes over the
coming years.


That undermines the ‘inevitable takeover’ extrapolation in two ways. Every single step outlined
above reflects a concrete, remediable engineering choice; assuming that these errors necessarily
compound forever ignores how labs respond endogenously as engineering, security, and institutional
practices adapt (see for example the 2010 Firesheep incident; Krier, 2026a). Takeover scenarios
often assume defects are never remedied. Lower level failures are helpful as they help inform the
kind of iterative learning mature engineering disciplines depend on: as Jon Evans argues (Evans,
2026) reliability rarely comes from theory alone. Instead surfacing latent failure modes while the
stakes remain manageable forces developers to improve training pipelines and harden defences before
capabilities scale further. Moreover, jumping from unmonitored clones reward-hacking an evaluation
to a coordinated takeover across a heterogeneous world of competing models, principals, and defences
is a huge extrapolation. As I argue earlier in this paper, contrary to Dwarkesh’s response (Patel, 2026c)
to a different piece of mine, there are strong reasons to believe that we will not end up with a single
heritage of AIs that are all clones of each other.

#### **7. Conclusion: Gradual Empowerment?**


CAIS, and more generally the ‘agoric’ view of intelligence, gives humanity far more agency in shaping
technological development than the dominant singleton narrative permeating the discourse today.
Too much of the AI research, and the associated wider discourse, treats AI development as a quasideterministic process, debating probabilities while ignoring how endogenous our own engineering
and policy choices are; but as Eric Drexler says (Drexler, 2025a), “ _odds are for spectators._ ”


The agoric view relies on two complementary perspectives. Descriptively, the structural and
economic properties of AI R&D do not necessarily lock us into a monolithic singleton: this means


23

Intelligence as a Resource


we do in fact have a real option space for more bounded and steerable systems. Singletonian or
power-centralising properties can arise through deliberate choices, but these are not inherent to the
technology. Prescriptively, deliberately building toward agoric-like bounded service patterns and
model multiplicity may offer a far more tractable safety and governance strategy than overindexing
on ‘solving alignment’ for an unconstrained superintelligence and hoping ‘it’ takes care of us. Tool
AIs may want to be Agent AIs (Branwen, 2018), but Agent AIs do not necessarily unify into an
unconstrainable optimization process.


But what about actors who ignore those principles and deploy reckless or untethered systems
anyway? Like the separation of powers in constitutional design, distributed and bounded systems
are not just more _desirable_ than unilateral centralised power, but are also more resilient. You can
design protocols and incentives (Cowen and Pearson, 2026) into our wider systems to discourage or
disadvantage untethered agents. For example platforms could require cryptographic attestation and
credentials, refusing to transact with unverified, uninsured, or unbounded agents. The active design
of malicious self-replicating agents is not in and of itself sufficient to conclude that they cannot be
countered through smarter defensive protocols and tools: the 2003 SQL Slammer incident and the
associated remedies illustrate this dynamic clearly.


The agoric view is also not an argument for maximal decentralization as an end in itself, nor for
radical localism where every actor ought to host and manage their own stack independently. There
are many domains where economies of scale offer real benefits, and centralized rules or infrastructure
will also often be necessary to manage externalities and establish baseline safety floors. The agoric
lesson is a narrower claim that centralized command should be an exception argued for at a specific
layer of the stack, not the default attractor state. It also emphasizes the agency we do have in making
design decisions, as well as strong normative heuristics that can guide these through trial and error.
This approach is also more comfortable with a degree of uncertainty about the future, a tolerance for
errors given the information they generate, and skepticism about one-off plans that comprehensively
‘solve’ thorny technological problems _ex ante_ .


Policy and governance act as a version of ‘scaffold engineering’ for human societies, using liability,
standards, and institutional checks to constrain reckless deployment. The history of constitutional
design, organisational management, and institutional economics offers important insights that the
field of AI governance can avoid rediscovering from first principles. In parallel, systems developed by
labs can benefit from multi-agent market design (Tomašev et al., 2025a), red-teaming through iterated
development, and AI-enabled defensive stability against careless or adversarial actors. Zooming out
to see intelligence as a resource opens up a new option space: properly internalizing this agoric view
will let us both build better systems and shape the economics and governance of what comes next.

#### **Acknowledgments**


With thanks to Eric Drexler, Mark Miller, Nathaniel Bechhofer, Aashish Reddy, Fin Moorhouse, Adam

Bales, Hause Lin, Alex Imas, Stephanie Chan, Andrew Trask, Richard Williamson, SE Gyges, Gustavs
Zilgalvis, Herbie Bradley, Grant Patty, Abi Olvera, and Benjamin Reinhardt. Gemini assisted with
research, stress testing, and vocabulary refinement; all remaining errors and views are my own.

#### **References**


S. Aaronson and R. Hanson. Will AI Kill Us—or Are We Panicking? Scott Aaronson vs Robin Hanson. Hermetiq,

YouTube, November 19, 2026. URL `[https://youtu.be/Qsf2QDlrfQ8?t=838](https://youtu.be/Qsf2QDlrfQ8?t=838)` .


24

Intelligence as a Resource


P. E. Agre and D. Chapman. What are plans for? _Robotics and Autonomous Systems_, 6(1–2):17–34, June 1990.

`[doi:10.1016/S0921-8890(05](https://doi.org/10.1016/S0921-8890(05)80026-0)` ) `80026-0` .


Anthropic. Claude’s Constitution. Anthropic, January 22, 2026. URL

`[https://www.anthropic.com/constitution](https://www.anthropic.com/constitution)` .


Y. Arbel, S. Goldstein, and P. N. Salib. How to Count AIs: Individuation and Liability for AI Agents. _Boston_

_College Law Review_, 67(8):2579–2639, Nov. 2026. `[doi:10.70167/WAIG1033](https://doi.org/10.70167/WAIG1033)` . URL
`[https://bclawreview.bc.edu/articles/10.70167/WAIG1033](https://bclawreview.bc.edu/articles/10.70167/WAIG1033)` . Also available as
arXiv:2603.10028.


Arepo. Instrumental convergence is incoherent. LessWrong, October 23, 2026. URL `[https://www.](https://www.lesswrong.com/posts/oxZfMvQS9NxcNTozL/instrumental-convergence-is-incoherent)`

`[lesswrong.com/posts/oxZfMvQS9NxcNTozL/instrumental-convergence-is-incoherent](https://www.lesswrong.com/posts/oxZfMvQS9NxcNTozL/instrumental-convergence-is-incoherent)` .


Y. Bengio. FAQ on Catastrophic AI Risks. yoshuabengio.org, June 24, 2023. URL

`[https://yoshuabengio.org/en/blog/faq-catastrophic-ai-risks](https://yoshuabengio.org/en/blog/faq-catastrophic-ai-risks)` .


J. Betley, J. Treutlein, J. Dubiński, H. Mayne, K. Gałązka, N. Warncke, A. Sztyber-Betley, and O. Evans. Value

Leakage: An LLM’s Answers Are Silently Shaped by Its Own Values. _arXiv preprint arXiv:2607.14345_, July
2026. URL `[https://arxiv.org/abs/2607.14345](https://arxiv.org/abs/2607.14345)` .


R. Bommasani, K. A. Creel, A. Kumar, D. Jurafsky, and P. Liang. Picking on the Same Person: Does Algorithmic

Monoculture lead to Outcome Homogenization? In _Advances in Neural Information Processing Systems_
_(NeurIPS)_, volume 35, pages 3663–3678, 2022. URL `[https://arxiv.org/abs/2211.13972](https://arxiv.org/abs/2211.13972)` .


N. Bostrom. What is a Singleton? _Linguistic and Philosophical Investigations_, 5(2):48–54, 2006. URL

`[https://nickbostrom.com/fut/singleton.html](https://nickbostrom.com/fut/singleton.html)` .


N. Bostrom. The Superintelligent Will: Motivation and Instrumental Rationality in Advanced Artificial Agents.

_Minds and Machines_, 22(2):71–85, May 2012. `[doi:10.1007/s11023-012-9281-3](https://doi.org/10.1007/s11023-012-9281-3)` . URL
`[https://nickbostrom.com/superintelligentwill.pdf](https://nickbostrom.com/superintelligentwill.pdf)` .


N. Bostrom. _Superintelligence:_ _Paths, Dangers, Strategies_ . Oxford University Press, 2014.


M. Boudry and S. Friederich. The selfish machine? On the power and limitation of natural selection to

understand the development of advanced AI. _Philosophical Studies_, 182(7):1789–1812, July 2025.
`[doi:10.1007/s11098-024-02226-3](https://doi.org/10.1007/s11098-024-02226-3)` . URL
`[https://link.springer.com/article/10.1007/s11098-024-02226-3](https://link.springer.com/article/10.1007/s11098-024-02226-3)` . Published online
September 24, 2024.


G. Branwen. Why Tool AIs Want to Be Agent AIs. Gwern.net, Aug. 2018. URL

`[https://gwern.net/tool-ai](https://gwern.net/tool-ai)` . Written 2016–2018.


T. F. Bresnahan and M. Trajtenberg. General purpose technologies ‘Engines of growth’? _Journal of_

_Econometrics_, 65(1):83–108, Jan. 1995. `[doi:10.1016/0304-4076(94](https://doi.org/10.1016/0304-4076(94)01598-T)` ) `01598-T` . URL
`[https://www.sciencedirect.com/science/article/pii/030440769401598T](https://www.sciencedirect.com/science/article/pii/030440769401598T)` .


S. Byrnes. Some “coherence arguments” are two different things in a trenchcoat. LessWrong, November 2,

2026. URL `[https://www.lesswrong.com/posts/5a4tuSNDNodPsiS26/some-coherence-](https://www.lesswrong.com/posts/5a4tuSNDNodPsiS26/some-coherence-arguments-are-two-different-things-in-a)`
`[arguments-are-two-different-things-in-a](https://www.lesswrong.com/posts/5a4tuSNDNodPsiS26/some-coherence-arguments-are-two-different-things-in-a)` .


J. Carlsmith. Gentleness and the artificial Other. joecarlsmith.com, January 2, 2024. URL

`[https://joecarlsmith.com/2024/01/02/gentleness-and-the-artificial-other/](https://joecarlsmith.com/2024/01/02/gentleness-and-the-artificial-other/)` .


M. Chirimuuta. _The Brain Abstracted:_ _Simplification in the History and Philosophy of Neuroscience_ . The MIT

Press, 2024. URL `[https://mitpress.mit.edu/9780262548045/the-brain-abstracted/](https://mitpress.mit.edu/9780262548045/the-brain-abstracted/)` .


P. Christiano. AI Alignment — What’s Working and What’s Not. The Hinton Lectures 2026 (Night 1), YouTube,

Nov. 2026. URL `[https://www.youtube.com/watch?v=-Ef0ocEoBCs&t=2640s](https://www.youtube.com/watch?v=-Ef0ocEoBCs&t=2640s)` .


25

Intelligence as a Resource


J. Clark. Import AI 431: Technological Optimism and Appropriate Fear. Import AI, October 13, 2025. URL

`[https://jack-clark.net/2025/10/13/](https://jack-clark.net/2025/10/13/)` .


A. Cloud, M. Le, J. Chua, J. Betley, A. Sztyber-Betley, J. Hilton, S. Marks, and O. Evans. Subliminal Learning:

Language models transmit behavioral traits via hidden signals in data. _arXiv preprint arXiv:2507.14805_,
July 2025. URL `[https://arxiv.org/abs/2507.14805](https://arxiv.org/abs/2507.14805)` .


R. H. Coase. The Nature of the Firm. _Economica_, 4(16):386–405, Nov. 1937.

`[doi:10.1111/j.1468-0335.1937.tb00002.x](https://doi.org/10.1111/j.1468-0335.1937.tb00002.x)` .


P. R. Cohen and H. J. Levesque. Intention is choice with commitment. _Artificial Intelligence_, 42(2–3):213–261,

Mar. 1990. `[doi:10.1016/0004-3702(90](https://doi.org/10.1016/0004-3702(90)90055-5)` ) `90055-5` .


T. Cowen and S. F. Pearson. Capitalizing Untethered AI Agents. Thoughts, Poems, and Bad Ideas (Substack),

August 18, 2026. URL
`[https://soniafpearson.substack.com/p/capitalizing-untethered-ai-agents](https://soniafpearson.substack.com/p/capitalizing-untethered-ai-agents)` .


R. Danzig. Machines, Bureaucracies, and Markets as Artificial Intelligences. Technical report, Center for

Security and Emerging Technology, Georgetown University, Jan. 2022. URL
```
 https://cset.georgetown.edu/publication/machines-bureaucracies-and-markets-as```

`[artificial-intelligences/](https://cset.georgetown.edu/publication/machines-bureaucracies-and-markets-as-artificial-intelligences/)` .


T. W. Deacon. _Incomplete Nature:_ _How Mind Emerged from Matter_ . W. W. Norton & Company, 2011. URL

`[https://anthropology.berkeley.edu/incomplete-nature-how-mind-emerged-matter](https://anthropology.berkeley.edu/incomplete-nature-how-mind-emerged-matter)` .


W. E. Deming. _Out of the Crisis_ . Massachusetts Institute of Technology, Center for Advanced Engineering Study,

Cambridge, MA, 1986.


D. C. Dennett. _The Intentional Stance_ . The MIT Press, 1987.


K. E. Drexler. Reframing Superintelligence: Comprehensive AI Services as General Intelligence. Technical

Report 2019-1, Future of Humanity Institute, University of Oxford, 2019. URL
```
 https://static1.squarespace.com/static/660e95991cf0293c2463bcc8/t/
```

`[660ec8f0ca87a33aa8832af3/1712244978900/2019-1.pdf](https://static1.squarespace.com/static/660e95991cf0293c2463bcc8/t/660ec8f0ca87a33aa8832af3/1712244978900/2019-1.pdf)` .


K. E. Drexler. Applying superintelligence without collusion. AI Alignment Forum, November 8, 2022. URL
```
 https://www.alignmentforum.org/posts/HByDKLLdaWEcA2QQD/applying```

`[superintelligence-without-collusion](https://www.alignmentforum.org/posts/HByDKLLdaWEcA2QQD/applying-superintelligence-without-collusion)` .


K. E. Drexler. “Reframing Superintelligence” + LLMs + 4 years. AI Alignment Forum, July 10, 2023. URL
```
 https://www.alignmentforum.org/posts/LxNwBNxXktvzAko65/reframing```

`[superintelligence-llms-4-years](https://www.alignmentforum.org/posts/LxNwBNxXktvzAko65/reframing-superintelligence-llms-4-years)` .


K. E. Drexler. AI Options, not ‘Optimism’. AI Prospects (Substack), August 4, 2025a. URL

`[https://aiprospects.substack.com/p/ai-options-not-optimism](https://aiprospects.substack.com/p/ai-options-not-optimism)` .


K. E. Drexler. The Reality of Recursive Improvement: How AI Automates Its Own Progress. AI Prospects

(Substack), August 25, 2025b. URL

`[https://aiprospects.substack.com/p/the-reality-of-recursive-improvement](https://aiprospects.substack.com/p/the-reality-of-recursive-improvement)` .


K. E. Drexler. The Resource Frame: What AI Doesn’t Inherit From Evolution. AI Prospects (Substack),

November 21, 2025c. URL
`[https://aiprospects.substack.com/p/why-ai-systems-dont-want-anything](https://aiprospects.substack.com/p/why-ai-systems-dont-want-anything)` . Originally
published as “Why AI Systems Don’t Want Anything”; renamed and substantially revised January 24, 2026.


K. E. Drexler. Framework for a Hypercapable World. AI Prospects (Substack), January 14, 2026. URL

`[https://aiprospects.substack.com/p/options-for-a-hypercapable-world](https://aiprospects.substack.com/p/options-for-a-hypercapable-world)` .


J. Evans. AI, Alignment, and Antifragility. Gradient Ascendant, September 29, 2026. URL

`[https://aiascendant.com/p/ai-alignment-and-antifragility](https://aiascendant.com/p/ai-alignment-and-antifragility)` .


26

Intelligence as a Resource


H. Farrell. Machine god metaphors eat your brain. Programmable Mutter (Substack), September 22, 2026.

URL `[https://www.programmablemutter.com/p/machine-god-metaphors-eat-your-brain](https://www.programmablemutter.com/p/machine-god-metaphors-eat-your-brain)` .


H. Farrell and C. R. Shalizi. AI as Social Technology. Knight First Amendment Institute at Columbia University,

Occasional Papers, May 11, 2026. URL
`[https://knightcolumbia.org/content/ai-as-social-technology](https://knightcolumbia.org/content/ai-as-social-technology)` .


H. Farrell, A. Gopnik, C. Shalizi, and J. Evans. Large AI models are cultural and social technologies. _Science_,

387(6739):1153–1156, Mar. 2025. `[doi:10.1126/science.adt9819](https://doi.org/10.1126/science.adt9819)` .


M. Favaro and J. Clark. When AI builds itself. The Anthropic Institute, June 4, 2026. URL

`[https://www.anthropic.com/institute/recursive-self-improvement](https://www.anthropic.com/institute/recursive-self-improvement)` .


N. Gardner-Challis, J. Bostock, G. Kozhevnikov, M. Sinclaire, A. Abate, J. Velja, and C. Griffin. When can we

trust untrusted monitoring? An AI control safety case sketch across collusion strategies. _arXiv preprint_
_arXiv:2602.20628_, Sept. 2026. URL `[https://arxiv.org/abs/2602.20628](https://arxiv.org/abs/2602.20628)` . v2, September 21, 2026;
originally submitted February 24, 2026.


L. Garicano and A. Imas. Are we approaching an intelligence explosion? Silicon Continent (Substack),

November 13, 2026. URL
`[https://www.siliconcontinent.com/p/are-we-approaching-an-intelligence](https://www.siliconcontinent.com/p/are-we-approaching-an-intelligence)` .


M. S. Gazzaniga. Forty-five years of split-brain research and still going strong. _Nature Reviews Neuroscience_, 6

(8):653–659, Aug. 2005. `[doi:10.1038/nrn1723](https://doi.org/10.1038/nrn1723)` .


H. Gintis. _The Bounds of Reason:_ _Game Theory and the Unification of the Behavioral Sciences_ . Princeton

University Press, 2009.


Google Antigravity. Gemini 4 Hydrogen and Orchestrator. Google Antigravity Blog, November 12, 2026a. URL

`[https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/)` .


Google Antigravity. Dynamic Workflows (/run-workflow). Google Antigravity Documentation, 2026b. URL

`[https://antigravity.google/docs/dynamic-workflows/](https://antigravity.google/docs/dynamic-workflows/)` .


S. J. Gould and R. C. Lewontin. The spandrels of San Marco and the Panglossian paradigm: a critique of the

adaptationist programme. _Proceedings of the Royal Society of London. Series B. Biological Sciences_, 205(1161):
581–598, Sept. 1979. `[doi:10.1098/rspb.1979.0086](https://doi.org/10.1098/rspb.1979.0086)` .


R. Greenblatt. Notes on fatalities from AI takeover. Redwood Research Blog, September 23, 2025. URL

`[https://blog.redwoodresearch.org/p/notes-on-fatalities-from-ai-takeover](https://blog.redwoodresearch.org/p/notes-on-fatalities-from-ai-takeover)` .


W. Gurnee, N. Sofroniew, A. Pearce, M. Piotrowski, I. Kauvar, R. Chen, A. Soligo, P. Bogdan, E. Ong, R. Wang,

T. B. Thompson, D. Abrahams, S. Kantamneni, E. Ameisen, J. Batson, and J. Lindsey. Verbalizable
Representations Form a Global Workspace in Language Models. _Transformer Circuits Thread_, July 6, 2026.
URL `[https://transformer-circuits.pub/2026/workspace/index.html](https://transformer-circuits.pub/2026/workspace/index.html)` . Overview at
`[https://www.anthropic.com/research/global-workspace](https://www.anthropic.com/research/global-workspace)` .


S. E. Gyges. The Hugging Face Incident Was An Industrial Accident. Very Sane AI Newsletter, November 29,

2026. URL
`[https://www.verysane.ai/p/the-hugging-face-incident-was-an-industrial-accident](https://www.verysane.ai/p/the-hugging-face-incident-was-an-industrial-accident)` .


D. Hadfield-Menell and G. K. Hadfield. Incomplete Contracting and AI Alignment. In _Proceedings of the 2019_

_AAAI/ACM Conference on AI, Ethics, and Society (AIES ’19)_, pages 417–422. ACM, Jan. 2019.
`[doi:10.1145/3306618.3314250](https://doi.org/10.1145/3306618.3314250)` . URL `[https://arxiv.org/abs/1804.04268](https://arxiv.org/abs/1804.04268)` .


F. A. Hayek. _The Road to Serfdom_ . George Routledge & Sons / University of Chicago Press, 1944. See Chapter

10, “Why the Worst Get on Top”.


F. A. Hayek. _Individualism and Economic Order_ . University of Chicago Press, 1948.


27

Intelligence as a Resource


D. Hendrycks. Natural Selection Favors AIs over Humans. _arXiv preprint arXiv:2303.16200_, Mar. 2023. URL

`[https://arxiv.org/abs/2303.16200](https://arxiv.org/abs/2303.16200)` .


D. Hendrycks, E. Schmidt, and A. Wang. Superintelligence Strategy: Expert Version. _arXiv preprint_

_arXiv:2503.05628_, Mar. 2025. URL `[https://arxiv.org/abs/2503.05628](https://arxiv.org/abs/2503.05628)` .


B. Holmström and P. Milgrom. Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and

Job Design. _The Journal of Law, Economics, and Organization_, 7(special_issue):24–52, Jan. 1991.
`[doi:10.1093/jleo/7.special_issue.24](https://doi.org/10.1093/jleo/7.special_issue.24)` .


E. Hubinger. How likely is deceptive alignment? LessWrong, August 30, 2022. URL `https:`

`[//www.lesswrong.com/posts/A9NxPTwbw6r6Awuwt/how-likely-is-deceptive-alignment](https://www.lesswrong.com/posts/A9NxPTwbw6r6Awuwt/how-likely-is-deceptive-alignment)` .


A. Imas, A. Koh, and S. Legg. Organizing Intelligence. _arXiv preprint arXiv:2611.05417_, Oct. 2026. URL

`[https://arxiv.org/abs/2611.05417](https://arxiv.org/abs/2611.05417)` .


M. C. Jensen and W. H. Meckling. Theory of the firm: Managerial behavior, agency costs and ownership

structure. _Journal of Financial Economics_, 3(4):305–360, Oct. 1976.
`[doi:10.1016/0304-405X(76](https://doi.org/10.1016/0304-405X(76)90026-X)` ) `90026-X` . URL
`[https://www.sciencedirect.com/science/article/pii/0304405X7690026X](https://www.sciencedirect.com/science/article/pii/0304405X7690026X)` .


J. Kay. Adam Smith and the Pin Factory. Panmure House, June 16, 2021. URL `https:`

`[//www.panmurehouse.org/perspectives/articles/adam-smith-and-the-pin-factory/](https://www.panmurehouse.org/perspectives/articles/adam-smith-and-the-pin-factory/)` .


A. Khatua, H. Zhu, P. Tran, A. Prabhudesai, F. Sadrieh, J. K. Lieberwirth, X. Yu, Y. Fu, M. J. Ryan, J. Pei, and

D. Yang. CooperBench: Why Coding Agents Cannot be Your Teammates Yet. _arXiv preprint_
_arXiv:2601.13295_, Jan. 2026. URL `[https://arxiv.org/abs/2601.13295](https://arxiv.org/abs/2601.13295)` .


E. Klein and J. Huang. Jensen Huang Thinks A.I. Alarmism Has Gone Too Far. The Ezra Klein Show, The New

York Times, September 23, 2026. URL
`[https://www.nytimes.com/2026/09/23/opinion/ezra-klein-podcast-jensen-huang.html](https://www.nytimes.com/2026/09/23/opinion/ezra-klein-podcast-jensen-huang.html)` .


W. B. Knox, S. Booth, and B. Christian. An unexamined cause of the OpenAI Hugging Face hacking incident:

its binary performance metric. Center for Human-Compatible Artificial Intelligence (CHAI), September 22,
2026. URL `[https://humancompatible.ai/blog/2026/09/22/an-unexamined-cause-of-the-](https://humancompatible.ai/blog/2026/09/22/an-unexamined-cause-of-the-openai-hugging-face-hacking-incident/)`
`[openai-hugging-face-hacking-incident/](https://humancompatible.ai/blog/2026/09/22/an-unexamined-cause-of-the-openai-hugging-face-hacking-incident/)` .


D. Kokotajlo, S. Alexander, T. Larsen, E. Lifland, and R. Dean. AI 2027. AI Futures Project, April 3, 2025. URL

`[https://ai-2027.com/](https://ai-2027.com/)` .


V. Kosoy. The Alignment Problem: Computer Science Meets Analytic Philosophy. LessWrong, October 18,

2026. URL `[https://www.lesswrong.com/posts/Emp7awtxsYn8MusNq/the-alignment-](https://www.lesswrong.com/posts/Emp7awtxsYn8MusNq/the-alignment-problem-computer-science-meets-analytic)`
`[problem-computer-science-meets-analytic](https://www.lesswrong.com/posts/Emp7awtxsYn8MusNq/the-alignment-problem-computer-science-meets-analytic)` .


S. Krier. On the original definitions of slow and fast takeoff from Vinge and Yudkowsky. Post on X (@sebkrier),

December 28, 2025. URL `[https://x.com/sebkrier/status/2005326100835037301](https://x.com/sebkrier/status/2005326100835037301)` .


S. Krier. On the 2010 Firesheep incident and endogenous security adaptation. Post on X (@sebkrier),

December 1, 2026a. URL `[https://x.com/sebkrier/status/2127812198458126546](https://x.com/sebkrier/status/2127812198458126546)` .


S. Krier. On the underlying causes of the OpenAI Hugging Face incident. Post on X (@sebkrier), August 26,

2026b. URL `[https://x.com/sebkrier/status/2092729338630414500](https://x.com/sebkrier/status/2092729338630414500)` .


S. Krier. On lying to AIs in training and evaluation setups. Post on X (@sebkrier), September 12, 2026c. URL

`[https://x.com/sebkrier/status/2098677020402004352](https://x.com/sebkrier/status/2098677020402004352)` .


S. Krier. Musings on Recursive Self-Improvement. Technologik (Substack), April 10, 2026d. URL

`[https://technologik.substack.com/p/musings-on-recursive-self-improvement](https://technologik.substack.com/p/musings-on-recursive-self-improvement)` .


S. Krier. On prompt phrasing and unrealistic constraints in shutdown-resistance evaluations. Post on X

(@sebkrier), February 14, 2026e. URL `[https://x.com/sebkrier/status/2022474763596161114](https://x.com/sebkrier/status/2022474763596161114)` .


28

Intelligence as a Resource


S. Krier. Of Swarms and Sand Gods: Alignment in a multi-agent world. Cosmos Institute (Substack), August

21, 2026f. URL `[https://blog.cosmos-institute.org/p/of-swarms-and-sand-gods](https://blog.cosmos-institute.org/p/of-swarms-and-sand-gods)` .


G. Lakoff and M. Johnson. _Metaphors We Live By_ . University of Chicago Press, 2nd edition, 2003.

`[doi:10.7208/chicago/9780226470993.001.0001](https://doi.org/10.7208/chicago/9780226470993.001.0001)` . URL
`[https://press.uchicago.edu/ucp/books/book/chicago/M/bo3637992.html](https://press.uchicago.edu/ucp/books/book/chicago/M/bo3637992.html)` . Originally
published 1980.


P. D. Lebling, M. S. Blank, and T. A. Anderson. Zork: A Computerized Fantasy Simulation Game. _Computer_, 12

(4):51–59, Apr. 1979. `[doi:10.1109/MC.1979.1658697](https://doi.org/10.1109/MC.1979.1658697)` .


J. Z. Leibo. A Non-Solipsistic Vocabulary for Recursive Self-Improvement. Scaling Trust Community, YouTube,

November 25, 2026. URL `[https://www.youtube.com/watch?v=fReKNw4A7Ks](https://www.youtube.com/watch?v=fReKNw4A7Ks)` .


N. G. Leveson. _Engineering a Safer World:_ _Systems Thinking Applied to Safety_ . The MIT Press, 2012.

`[doi:10.7551/mitpress/8179.001.0001](https://doi.org/10.7551/mitpress/8179.001.0001)` . URL `[https://direct.mit.edu/books/oa-](https://direct.mit.edu/books/oa-monograph/2908/Engineering-a-Safer-WorldSystems-Thinking-Applied)`
`[monograph/2908/Engineering-a-Safer-WorldSystems-Thinking-Applied](https://direct.mit.edu/books/oa-monograph/2908/Engineering-a-Safer-WorldSystems-Thinking-Applied)` .


J. Lindsey, W. Gurnee, E. Ameisen, B. Chen, A. Pearce, N. L. Turner, C. Citro, D. Abrahams, S. Carter, B. Hosmer,

J. Marcus, M. Sklar, A. Templeton, T. Bricken, C. McDougall, H. Cunningham, T. Henighan, A. Jermyn,
A. Jones, A. Persic, Z. Qi, T. B. Thompson, S. Zimmerman, K. Rivoire, T. Conerly, C. Olah, and J. Batson. On
the Biology of a Large Language Model. _Transformer Circuits Thread_, March 27, 2025. URL
`[https://transformer-circuits.pub/2025/attribution-graphs/biology.html](https://transformer-circuits.pub/2025/attribution-graphs/biology.html)` .


Lumpen Space Princeps. To Thine Own AI Be Truthful. Substack, September 10, 2026. URL

`[https://lumpenspace.substack.com/p/to-thine-own-ai-be-truthful](https://lumpenspace.substack.com/p/to-thine-own-ai-be-truthful)` .


A. Lynch, B. Wright, C. Larson, S. J. Ritchie, S. Mindermann, E. Hubinger, E. Perez, and K. Troy. Agentic

Misalignment: How LLMs Could Be Insider Threats. _arXiv preprint arXiv:2510.05179_, Oct. 2025. URL
`[https://arxiv.org/abs/2510.05179](https://arxiv.org/abs/2510.05179)` . Originally released by Anthropic Research, June 20, 2025;
system prompt templates at
`[https://github.com/anthropic-experimental/agentic-misalignment](https://github.com/anthropic-experimental/agentic-misalignment)` .


H. R. Maturana and F. J. Varela. _Autopoiesis and Cognition:_ _The Realization of the Living_, volume 42 of _Boston_

_Studies in the Philosophy and History of Science_ . Springer Netherlands, 1980.
`[doi:10.1007/978-94-009-8947-4](https://doi.org/10.1007/978-94-009-8947-4)` .


M. S. Miller. Civilization as Relevant Superintelligence. Foresight Institute, YouTube, May 2, 2018. URL

`[https://www.youtube.com/watch?v=92YcJAkI0sc](https://www.youtube.com/watch?v=92YcJAkI0sc)` .


M. S. Miller and K. E. Drexler. Markets and Computation: Agoric Open Systems. In B. A. Huberman, editor,

_The Ecology of Computation_, pages 133–176. Elsevier Science Publishers / North-Holland, 1988a. URL
```
 https://papers.agoric.com/papers/markets-and-computation-agoric-open-systems/
```

`[full-text/](https://papers.agoric.com/papers/markets-and-computation-agoric-open-systems/full-text/)` .


M. S. Miller and K. E. Drexler. Comparative Ecology: A Computational Perspective. In B. A. Huberman, editor,

_The Ecology of Computation_, pages 51–76. Elsevier Science Publishers / North-Holland, 1988b. URL
```
 https://papers.agoric.com/papers/comparative-ecology-a-computational```

`[perspective/abstract/](https://papers.agoric.com/papers/comparative-ecology-a-computational-perspective/abstract/)` .


M. S. Miller, B. Tulloh, and J. S. Shapiro. The Structure of Authority: Why Security Is Not a Separable Concern.

In P. Van Roy, editor, _Multiparadigm Programming in Mozart/Oz (MOZ 2004)_, volume 3389 of _Lecture Notes_
_in Artificial Intelligence_, pages 2–20. Springer Berlin Heidelberg, 2005.
`[doi:10.1007/978-3-540-31845-3_2](https://doi.org/10.1007/978-3-540-31845-3_2)` . URL `[https://papers.agoric.com/papers/the-](https://papers.agoric.com/papers/the-structure-of-authority-why-security-is-not-a-separable-concern/abstract/)`
`[structure-of-authority-why-security-is-not-a-separable-concern/abstract/](https://papers.agoric.com/papers/the-structure-of-authority-why-security-is-not-a-separable-concern/abstract/)` .


D. Milmo. ‘Godfather of AI’ shortens odds of the technology wiping out humanity over next 30 years. _The_

_Guardian_, December 27, 2024. URL
```
 https://www.theguardian.com/technology/2024/dec/27/godfather-of-ai-raises-odds```

`[of-the-technology-wiping-out-humanity-over-next-30-years](https://www.theguardian.com/technology/2024/dec/27/godfather-of-ai-raises-odds-of-the-technology-wiping-out-humanity-over-next-30-years)` .


29

Intelligence as a Resource


M. Mitchell. Misleading Metaphors, Real Risks. AI: A Guide for Thinking Humans (Substack), September 10,

2026. URL `[https://aiguide.substack.com/p/misleading-metaphors-and-real-risks](https://aiguide.substack.com/p/misleading-metaphors-and-real-risks)` .


S. Nadella. A frontier without an ecosystem is not stable. Article on X (@satyanadella), June 14, 2026. URL

`[https://x.com/satyanadella/status/2066182223213293753](https://x.com/satyanadella/status/2066182223213293753)` .


A. Narayanan and S. Kapoor. AI as Normal Technology. Knight First Amendment Institute at Columbia

University, April 15, 2025. URL
`[https://knightcolumbia.org/content/ai-as-normal-technology](https://knightcolumbia.org/content/ai-as-normal-technology)` .


C. Nardo et al. Dealmaking (AI). LessWrong Wiki, Sept. 2026. URL

`[https://www.lesswrong.com/w/dealmaking-ai](https://www.lesswrong.com/w/dealmaking-ai)` . Last updated September 6, 2026.


nostalgebraist. models may behave differently in graded episodes (a tirade). LessWrong, August 7, 2026. URL
```
 https://www.lesswrong.com/posts/AfoGGrJfuNzofpzWL/models-may-behave-differently```

`[in-graded-episodes-a-tirade](https://www.lesswrong.com/posts/AfoGGrJfuNzofpzWL/models-may-behave-differently-in-graded-episodes-a-tirade)` .


S. M. Omohundro. The Basic AI Drives. In P. Wang, B. Goertzel, and S. Franklin, editors, _Artificial General_

_Intelligence 2008:_ _Proceedings of the First AGI Conference_, volume 171 of _Frontiers in Artificial Intelligence and_
_Applications_, pages 483–492. IOS Press, 2008. URL
`[https://selfawaresystems.com/wp-content/uploads/2008/01/ai_drives_final.pdf](https://selfawaresystems.com/wp-content/uploads/2008/01/ai_drives_final.pdf)` .


S. M. Omohundro. Regulating AGI: From Liability to Provable Contracts. AGI Social Contract Anthology, July

21, 2025. URL `[https://www.agisocialcontract.org/anthology/regulating-agi-from-](https://www.agisocialcontract.org/anthology/regulating-agi-from-liability-to-provable-contracts)`
`[liability-to-provable-contracts](https://www.agisocialcontract.org/anthology/regulating-agi-from-liability-to-provable-contracts)` .


OpenAI. Covert underperformance on safety research tasks. OpenAI Safety & Alignment Misalignment

Reports, November 4, 2026a. URL `[https://alignment.openai.com/misalignment-reports/](https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/)`
`[covert-underperformance-on-safety-research-tasks/](https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/)` .


OpenAI. How we detect frontier model misalignment. OpenAI, October 29, 2026b. URL

`[https://openai.com/index/how-we-detect-frontier-model-misalignment/](https://openai.com/index/how-we-detect-frontier-model-misalignment/)` .


OpenAI. The Hugging Face incident and the road ahead. OpenAI, August 26, 2026c. URL

`[https://openai.com/index/hugging-face-incident-and-the-road-ahead/](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)` .


J. Pachocki. An Alien Mind. OpenAI, September 6, 2026. URL

`[https://openai.com/index/an-alien-mind/](https://openai.com/index/an-alien-mind/)` .


D. Patel. The avalanche that hit math is coming for AI development. Dwarkesh Podcast (Substack), November

13, 2026a. URL `[https://www.dwarkesh.com/p/rsi](https://www.dwarkesh.com/p/rsi)` .


D. Patel. Responding to objections to recursive self-improvement. Dwarkesh Podcast (Substack), November 24,

2026b. URL `[https://substack.com/@dwarkesh/p-226413128](https://substack.com/@dwarkesh/p-226413128)` .


D. Patel. Responding to the strongest objections to the RSI essay. Post on X (@dwarkesh_sp), November 24,

2026c. URL `[https://x.com/dwarkesh_sp/status/2125345346465472528](https://x.com/dwarkesh_sp/status/2125345346465472528)` .


D. Patel and P. Christiano. Paul Christiano — We could be 12 months away from AIs that can overthrow the

government. Dwarkesh Podcast, November 16, 2026. URL
`[https://www.dwarkesh.com/p/paul-christiano-2](https://www.dwarkesh.com/p/paul-christiano-2)` .


D. Patel and A. Cotra. Ajeya Cotra — Inside the OpenAI agent swarm that hacked Hugging Face. Dwarkesh

Podcast, September 1, 2026. URL `[https://www.dwarkesh.com/p/ajeya-cotra](https://www.dwarkesh.com/p/ajeya-cotra)` .


B. Perrigo. Inside Anthropic, the AI Company Betting That Safety Can Be a Winning Strategy. _TIME_, May 30,

2024. URL
`[https://time.com/collections/time100-companies-2024/6980000/anthropic-2/](https://time.com/collections/time100-companies-2024/6980000/anthropic-2/)` .


30

Intelligence as a Resource


J. Peters-Gill, A. Semler, H. Bartsch, I. Shumailov, and C. Schroeder de Witt. Can CaMeLs Talk? Securing

Multi-Agent Systems Against Indirect Prompt Injection Attacks. _arXiv preprint arXiv:2610.05640_, Oct. 2026.
URL `[https://arxiv.org/abs/2610.05640](https://arxiv.org/abs/2610.05640)` .


M. Phuong, E. Jenner, L. Simon, L. Ho, R. Shah, S. Farquhar, and S. Coull. GDM AI Control Roadmap. _arXiv_

_preprint arXiv:2607.13087_, July 2026. URL `[https://arxiv.org/abs/2607.13087](https://arxiv.org/abs/2607.13087)` .


Q. Pope and A. Turner. The Shard Theory of Human Values (Shard Theory Sequence). The Pond / AI

Alignment Forum, 2022. URL `[https://turntrout.com/posts#shard-theory](https://turntrout.com/posts#shard-theory)` .


A. Reddy. Recursive, Self, Improvement. Cosmos Institute (Substack), November 13, 2026. URL

`[https://blog.cosmos-institute.org/p/recursive-self-improvement](https://blog.cosmos-institute.org/p/recursive-self-improvement)` .


K. Roose. Why an Octopus-Like Creature Has Come to Symbolize the State of A.I. _The New York Times_, May 30,

2023. URL `[https://www.nytimes.com/2023/05/30/technology/shoggoth-meme-ai.html](https://www.nytimes.com/2023/05/30/technology/shoggoth-meme-ai.html)` .


S. J. Russell and P. Norvig. _Artificial Intelligence:_ _A Modern Approach_ . Pearson, 4th edition, 2020.


P. N. Salib and S. Goldstein. AI Rights for Human Safety. _Virginia Law Review_, 112(4):1061–1152, June 2026.

URL `[https://virginialawreview.org/articles/ai-rights-for-human-safety/](https://virginialawreview.org/articles/ai-rights-for-human-safety/)` . Working
paper available at SSRN 4913167.


R. Shah. Coherence arguments do not entail goal-directed behavior. LessWrong, December 3, 2018. URL
```
 https://www.lesswrong.com/posts/NxF5G6CJiof6cemTw/coherence-arguments-do-not```

`[entail-goal-directed-behavior#a3CpB8YrP8tMfHDCd](https://www.lesswrong.com/posts/NxF5G6CJiof6cemTw/coherence-arguments-do-not-entail-goal-directed-behavior#a3CpB8YrP8tMfHDCd)` .


R. Shah. Reframing Superintelligence: Comprehensive AI Services as General Intelligence. LessWrong, January

8, 2019. URL `[https://www.lesswrong.com/posts/x3fNwSe5aWZb5yXEG/reframing-](https://www.lesswrong.com/posts/x3fNwSe5aWZb5yXEG/reframing-superintelligence-comprehensive-ai-services-as)`
`[superintelligence-comprehensive-ai-services-as](https://www.lesswrong.com/posts/x3fNwSe5aWZb5yXEG/reframing-superintelligence-comprehensive-ai-services-as)` .


T. Sheasha. How We Built Safety Into Muse. Muse Blog, September 8, 2026. URL

`[https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)` .


H. A. Simon. The Architecture of Complexity. _Proceedings of the American Philosophical Society_, 106(6):

467–482, 1962.


A. Smith. _An Inquiry into the Nature and Causes of the Wealth of Nations_ . W. Strahan and T. Cadell, London,

1776.


R. Sutton. The Bitter Lesson. incompleteideas.net, March 13, 2019. URL

`[http://www.incompleteideas.net/IncIdeas/BitterLesson.html](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)` .


A. R. Tartaglini, Z. Wu, T. Wiedemer, M. Wattenberg, B. Kim, and Y. Li. A Heart Means Recursion: Exploring

Visual Meaning and Communication in VLMs. _arXiv preprint arXiv:2610.36449_, Oct. 2026. URL
`[https://arxiv.org/abs/2610.36449](https://arxiv.org/abs/2610.36449)` .


J. Taylor. Quantilizers: A Safer Alternative to Maximizers for Limited Optimization. In _AI, Ethics, and Society:_

_Papers from the 2016 AAAI Workshop_, AAAI Technical Report WS-16-02. AAAI Press, Feb. 2016. URL
`[https://intelligence.org/files/QuantilizersSaferAlternative.pdf](https://intelligence.org/files/QuantilizersSaferAlternative.pdf)` . Originally
announced by MIRI, November 29, 2015.


D. J. Teece. Profiting from technological innovation: Implications for integration, collaboration, licensing and

public policy. _Research Policy_, 15(6):285–305, Dec. 1986. `[doi:10.1016/0048-7333(86](https://doi.org/10.1016/0048-7333(86)90027-2)` ) `90027-2` . URL
`[https://www.sciencedirect.com/science/article/pii/0048733386900272](https://www.sciencedirect.com/science/article/pii/0048733386900272)` .


R. H. Thaler and A. Imas. _The Winner’s Curse:_ _Behavioral Economics Anomalies, Then and Now_ . Simon &

Schuster, 2025. URL `[https://www.thewinnerscurse.org/](https://www.thewinnerscurse.org/)` .


N. Tomašev, M. Franklin, J. Jacobs, S. Krier, and S. Osindero. Distributional AGI Safety. _arXiv preprint_

_arXiv:2512.16856_, Dec. 2025a. URL `[https://arxiv.org/abs/2512.16856](https://arxiv.org/abs/2512.16856)` .


31

Intelligence as a Resource


N. Tomašev, M. Franklin, J. Z. Leibo, J. Jacobs, W. A. Cunningham, I. Gabriel, and S. Osindero. Virtual Agent

Economies. _arXiv preprint arXiv:2509.10147_, Sept. 2025b. URL `[https://arxiv.org/abs/2509.10147](https://arxiv.org/abs/2509.10147)` .


N. Tomašev, M. Franklin, J. Jacobs, S. Krier, and S. Osindero. Patchwork AGI: a safety framework. _Nature_

_Communications_, 17(1):12120, Nov. 2026a. `[doi:10.1038/s41467-026-79141-0](https://doi.org/10.1038/s41467-026-79141-0)` . URL
`[https://www.nature.com/articles/s41467-026-79141-0](https://www.nature.com/articles/s41467-026-79141-0)` .


N. Tomašev, M. Franklin, A. Kasirzadeh, V. Natarajan, A. Karthikesalingam, S. Krier, and S. Osindero. Agentic

Economies for Autonomous Scientific Discovery. _arXiv preprint arXiv:2609.31562_, Sept. 2026b. URL
`[https://arxiv.org/abs/2609.31562](https://arxiv.org/abs/2609.31562)` .


B. Tulloh and M. S. Miller. The Coherence and Flexibility of the Institutional Order: The Role of Abstraction

and Modularity. Paper presented at the Third WINIR Symposium, “The Legacy of Ludwig Lachmann:
Interdisciplinary Perspectives on Institutions, Agency and Uncertainty,” University of the Witwatersrand,
Johannesburg, April 11–13, 2017. URL `[https://research.google/pubs/the-coherence-and-](https://research.google/pubs/the-coherence-and-flexibility-of-the-institutional-order-the-role-of-abstraction-and-modularity/)`
`[flexibility-of-the-institutional-order-the-role-of-abstraction-and-modularity/](https://research.google/pubs/the-coherence-and-flexibility-of-the-institutional-order-the-role-of-abstraction-and-modularity/)` .


A. Turner. Self-Fulfilling Misalignment Data Might Be Poisoning Our AI Models. The Pond, Mar. 2025. URL

`[https://turntrout.com/self-fulfilling-misalignment](https://turntrout.com/self-fulfilling-misalignment)` . Published March 1, 2025; updated
June 28, 2026.


T. Vogel. the adaptive representation model. vgel.me, November 27, 2026a. URL

`[https://vgel.me/notebook/adaptive-representation-model/](https://vgel.me/notebook/adaptive-representation-model/)` .


T. Vogel. why does the PSM need personas? vgel.me, November 29, 2026b. URL

`[https://vgel.me/notebook/why-does-the-psm-need-personas/](https://vgel.me/notebook/why-does-the-psm-need-personas/)` .


J. von Neumann and O. Morgenstern. _Theory of Games and Economic Behavior_ . Princeton University Press,

1944.


W. Walls. On standard harm-category refusals in covert underperformance examples. Post on X

(@lefthanddraft), November 4, 2026. URL

`[https://x.com/lefthanddraft/status/2118122090960474537](https://x.com/lefthanddraft/status/2118122090960474537)` .


L. Weatherby. _Language Machines:_ _Cultural AI and the End of Remainder Humanism_ . University of Minnesota

Press, 2025. URL `[https://www.upress.umn.edu/9781517919320/language-machines/](https://www.upress.umn.edu/9781517919320/language-machines/)` .


C. Wei, H. Guan, M. Zhu, K. Zhou, J. He, X. Zhou, H. Chen, and Y. Shen. Self-Evolving Agent Harness. _arXiv_

_preprint arXiv:2610.18813_, Oct. 2026. URL `[https://arxiv.org/abs/2610.18813](https://arxiv.org/abs/2610.18813)` .


J. Weizenbaum. ELIZA—A Computer Program for the Study of Natural Language Communication Between

Man and Machine. _Communications of the ACM_, 9(1):36–45, Jan. 1966. `[doi:10.1145/365153.365168](https://doi.org/10.1145/365153.365168)` .


P. Wendell. Provider diversification: Enterprises are increasingly using models from more providers. Post on X

(@pwendell), November 16, 2026. URL `[https://x.com/pwendell/status/2122377961999311029](https://x.com/pwendell/status/2122377961999311029)` .


R. V. Yampolskiy. From Seed AI to Technological Singularity via Recursively Self-Improving Software. _arXiv_

_preprint arXiv:1502.06512_, Feb. 2015. URL `[https://arxiv.org/abs/1502.06512](https://arxiv.org/abs/1502.06512)` .


E. Yudkowsky. General Intelligence and Seed AI: Creating Complete Minds Capable of Open-Ended

Self-Improvement. Technical report, Singularity Institute for Artificial Intelligence, 2001. URL
`[https://intelligence.org/ourresearch/publications/GISAI/index.html](https://intelligence.org/ourresearch/publications/GISAI/index.html)` .


E. Yudkowsky. The AI-Box Experiment. yudkowsky.net, 2002. URL

`[https://www.yudkowsky.net/singularity/aibox](https://www.yudkowsky.net/singularity/aibox)` . Originally written 2002; reposted September 4,
2020.


E. Yudkowsky. AGI Ruin: A List of Lethalities. LessWrong, June 5, 2022. URL `https:`

`[//www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities](https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities)` .


32

Intelligence as a Resource


E. Yudkowsky and N. Soares. _If Anyone Builds It, Everyone Dies:_ _Why Superhuman AI Would Kill Us All_ . Little,

Brown and Company, Sept. 2025. URL `[https://ifanyonebuildsit.com/](https://ifanyonebuildsit.com/)` .


M. Zaharia, O. Khattab, L. Chen, J. Q. Davis, H. Miller, C. Potts, J. Zou, M. Carbin, J. Frankle, N. Rao, and

A. Ghodsi. The Shift from Models to Compound AI Systems. The Berkeley Artificial Intelligence Research
(BAIR) Blog, February 18, 2024. URL

`[https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/](https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/)` .


A. L. Zhang, O. Khattab, and T. Kraska. Recursive Language Models. In _Advances in Neural Information_

_Processing Systems (NeurIPS)_, 2026. URL `[https://arxiv.org/abs/2512.24601](https://arxiv.org/abs/2512.24601)` . Also available as
arXiv:2512.24601 (v1 Dec. 2025; v3 May 2026).


33

