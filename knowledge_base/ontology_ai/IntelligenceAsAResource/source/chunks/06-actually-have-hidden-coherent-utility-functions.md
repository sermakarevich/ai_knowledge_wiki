# _actually have_ hidden, coherent utility functions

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
