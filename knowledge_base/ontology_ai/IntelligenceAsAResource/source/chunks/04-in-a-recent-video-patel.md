# - In a recent video (Patel,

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
