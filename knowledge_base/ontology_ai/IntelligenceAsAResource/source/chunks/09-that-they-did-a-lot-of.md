# _that they did a lot of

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
