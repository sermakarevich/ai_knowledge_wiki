# The CAIS reframing does a few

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
