# _How exactly should we think about artificial intelligence?_

_2026-12-7_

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
