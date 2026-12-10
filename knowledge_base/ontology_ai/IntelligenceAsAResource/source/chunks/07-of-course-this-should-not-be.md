# Of course this should not be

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
