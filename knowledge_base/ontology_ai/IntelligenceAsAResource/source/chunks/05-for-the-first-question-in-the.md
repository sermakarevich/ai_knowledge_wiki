# For the first question, in _The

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
