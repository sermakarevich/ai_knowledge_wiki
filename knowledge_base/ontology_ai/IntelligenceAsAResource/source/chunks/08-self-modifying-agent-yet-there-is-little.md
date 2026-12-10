# self-modifying agent. Yet there is little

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
