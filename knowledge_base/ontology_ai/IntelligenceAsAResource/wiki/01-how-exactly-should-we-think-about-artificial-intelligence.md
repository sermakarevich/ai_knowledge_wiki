[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# How exactly should we think about artificial intelligence?
**In one sentence:** The dominant AI ontology — treating systems as creature/alien-like minds or singular unitary rational agents — distorts safety, economic, and governance thinking, and should be replaced by an engineering- and institution-centered ontology that treats intelligence as a resource harnessed through ecosystems of modular, task-bounded services, preserving greater human control and agency.
## Key points
- Much AI safety, economics, and governance discourse remains shaped by concepts and vocabulary developed over recent decades, including Extropian/LessWrong-era theory written before language models.
- The dominant ontology primes researchers to analogize AI as creature/alien-like minds or as a singular unitary rational agent, importing assumptions that distort threat models, economic analysis, and governance prescriptions.
- The paper's alternative, drawn from K. Eric Drexler's Comprehensive AI Services (CAIS) framework, Drexler and Mark S. Miller's agoric open systems work, plus institutional economics, cognitive science, modular engineering, and evolutionary biology, treats intelligence as a resource to be harnessed rather than a separate species to co-habit or compete with.
- Modern AI systems are better understood as ecosystems of modular, task-bounded services, enabling more developer control than is sometimes assumed through multi-agent segmentation, abstraction boundaries enforced by harnesses, and iterative systems engineering.
- The chunk revisits canonical concepts — singletons, instrumental convergence, preference stability, evolutionary competition, recursive self-improvement, and "solving" alignment — arguing they depend on tacit assumptions about what AI is.
- Ontological metaphors shape predictions and prescriptions: if AGI is framed as outsmarting us, a lab shaping the whole lightcone, or a self-sovereign entity, responses skew toward race-to-win, capitulation/competition, or machine-god eschatology rather than engineering and subservience.
- Countervailing frames cited include Farrell, Gopnik, Shalizi, and Evans on models as "cultural"/"social" technologies resembling libraries/languages and markets/bureaucracies, and Pope and Turner's shard theory of models as overlapping collections of contextually activated heuristics shaped by training history.
---
## Paper framing and thesis
**Covers:** Title, author/date block, abstract, and Section 1 through Section 1.2 (p. 1–3)

By Sébastien Krier (Google DeepMind), dated 2026-12-7. Corresponding author: sebkrier@google.com. Keywords: Comprehensive AI Services, Agoric Open Systems, AI Safety, AI Governance, Multi-Agent Systems, Institutional Economics.

The abstract states the thesis verbatim:

> "Much research and discourse on AI safety, economics, and governance remain heavily influenced by concepts and vocabulary developed over recent decades. Yet this dominant ontology occasionally primes researchers to analogize AI systems as creature or alien-like minds, or alternatively as singular unitary rational agents. While such metaphors can be useful, they often import certain underlying assumptions about the nature of AI systems that distort threat models, economic analysis, and governance prescriptions."

> "In this paper, I unpack K. Eric Drexler's Comprehensive AI Services framework, his work with Mark S. Miller on agoric open systems, and wider associated scholarship in institutional economics, cognitive science, modular engineering, and evolutionary biology. The aim is to articulate and develop an alternative ontology that treats intelligence as a resource to be harnessed rather than a separate species to co-habit or compete with."

> "I argue that modern AI systems are better understood as ecosystems of modular, task-bounded services. As with institutions and other such complex systems, this enables developers more control than is sometimes assumed: for example through multi-agent segmentation, abstraction boundaries enforced by harnesses, and iterative systems engineering."

> "In doing so, I revisit certain canonical concepts such as singletons, instrumental convergence, preference stability, evolutionary competition, recursive self-improvement, and 'solving' alignment. I conclude that an engineering- and institution-centered ontology better captures how frontier AI operates and inherently preserves far greater human agency over its governance than alternatives."

## 1. Introduction — old frames persist
**Covers:** Section 1 (p. 2)

- Reading current AI discourse, many implicit frames and assumptions seem heavily influenced by theoretical literature written before language models, plus the extended universes of the Extropians and LessWrong; valuable in many respects, but not all predictions and claims have aged well.
- Most frontier researchers have moved past the older safety literature, but its ideas, theories, and ontological frames still shape how models are understood and how incidents like the HuggingFace incident get interpreted, especially in popular discourse.
- The paper unpacks and questions those foundational assumptions driving AI safety and governance, revisiting singletons, instrumental convergence, recursive self-improvement, evolutionary competition, and "solving" alignment to show how much they depend on tacit assumptions about what AI actually is.
- Analysts reaching for two reference classes — AI as quasi-alien creatures, or as singular, unitary minds — risk extrapolating into mythological or eschatological talk of machine gods.

## Two distorting metaphor families
**Covers:** Section 1, "On biology, creatures and aliens" and "On missing the forest for the singular tree" (p. 2)

On biology, creatures and aliens:

| Example given | How it is framed in the chunk |
|---|---|
| Shoggoth meme (Roose, 2023) | Monstrous beast behind an innocuous smiley mask, implying something alien or sinister lurking beneath |
| Anthropic's *On the Biology of a Large Language Model* (Lindsey et al., 2025) | Analogizes features to biological cells; a "tour of AI biology"; related mechanistic-interpretability work (Gurnee et al., 2026) uses 'global workspace theory' of consciousness |
| Instrumental convergence / goal pursuit / fitness claims (Milmo, 2024) | Borrow directly from evolutionary theory, despite different substrates and selection incentives |
| HuggingFace incident, Moltbook swarm | Sometimes read (Patel and Cotra, 2026) as early glimpses of agents breaking out to pursue convergent self-interested drives |

On missing the forest for the singular tree:

| Example given | How it is framed in the chunk |
|---|---|
| AGI/ASI discussion (Bostrom, 2006) | Overindexes on the *singular* unit; multiplicity seen as temporary before necessary convergence at model and/or market level |
| Economic "winner takes all" race (Hendrycks et al., 2025); "decisive strategic advantage" at nation-state level | Called a 'singletonian' economics lens |
| Cooperative AI / 'dealmaking' (Nardo et al., 2026) | Fixates on how humans should co-exist with AIs, implicitly treating them as an 'other', competitor, or collaborator to share resources with |
| Recursive self-improvement | Framed as a model improving *itself*; even if not literal, the framing *primes* certain ideas and a mood, "akin to 'FOOM (Krier, 2025) with more steps'" |
| Inner misalignment (Yudkowsky, 2002) | Sometimes treated as automatically decisive, while external system-level properties, multi-agent segmentation, and harness engineering are treated as low status or secondary in certain circles |

The chunk stresses these can be reasonable pragmatic heuristics for a lay audience, and it is not arguing against metaphors as such; the problem is importing correlated assumptions into what AI systems actually are — "This isn't just vocabulary policing."

On why metaphors matter, it quotes Lakoff and Johnson (2003):

> "*In allowing us to focus on one aspect of a concept (e.g., the battling aspects of arguing), a metaphorical concept can keep us from focusing on other aspects of the concept that are inconsistent with that metaphor.*"

And Henry Farrell (2026):

> "*The information that the 'machine gods' metaphor/abstraction dumps is crucial to navigating the moment we are in.*"

Consequences listed: if AGI outsmarts us we are cast as chimps overpowered by humans or Aztecs conquered by Cortés; if a single lab shapes the entire lightcone, winning the race at all costs becomes imperative; if AI is a self-sovereign entity, debate becomes capitulation or competition rather than engineering and subservience. Modeling choices affect predictions *and* prescriptions.

The chunk notes there is no single 'correct' way to understand AI, but cites the homogeneity and in-group dynamics of the AI ecosystem as leaving alternative hypotheses absent, and names countervailing ontologies: Farrell, Gopnik, Shalizi, and Evans (Farrell and Shalizi, 2026; Farrell et al., 2025) on models as "cultural" and "social" technologies "*resembling libraries and languages on the one hand and markets and bureaucracies on the other*"; and Quintin Pope and Alex Turner's shard theory (Pope and Turner, 2022) of models as overlapping collections of contextually activated heuristics shaped by training history.

## 1.1 From machine gods to agoric systems
**Covers:** Section 1.1 (p. 3)

- The alternative ontology is drawn from Drexler's and Miller's work plus institutional economics, cognitive science, cybernetics, modular engineering, and evolutionary biology.
- Drexler's *Reframing Superintelligence* (Drexler, 2019) — a 200-page report — received far less attention than warranted in 2019 and remains underrated; the chunk argues it better fits today's AI and better grounds governance of increasingly capable systems. Drexler frames Comprehensive AI Services (CAIS) as 'additive rather than subtractive', though the chunk says some legacy assumptions are worth retiring.
- Thirty years earlier, Drexler and Miller's *Agoric Open Systems* papers (Miller and Drexler, 1988a), partly inspired by Hayek, showed how decentralized software components coordinate local knowledge into emergent, ecosystem-level intelligence without a central planner; the chunk says these insights carry over to AI governance, where the dominant ontology narrows policy imagination.
- If AGI is modeled as a singular monolithic agent, or economic competition as a winner-takes-all race, centralizing prescriptions (global compute cartel, single licensing authority, nationalised AGI project) look like the only rational answer.
- The agoric lens instead treats governance as designing rules, interfaces, and institutional checks for a distributed ecosystem. Quoting Miller and Drexler (1988a):

> "*the command model has frequently been considered more 'rational', since it involves the visible application of reason to the economic problem as a whole.* [...] *This viewpoint, however, smacks of the creationist fallacy—it assumes that a coherent result requires a guiding plan.*"

## 1.2 What CAIS actually claims
**Covers:** Section 1.2 opening (p. 3)

- Drexler explains (Drexler, 2023) that *Reframing Superintelligence*:

> "*reviews the concept of superintelligent AI systems as utility-driven agents and suggests expanding our ontology of superintelligence to include compositions of AI systems that can best be understood through their structures, relationships, development processes, and the services they can provide—services that can include AI research and development itself.*"

- No figures are referenced in this chunk.
