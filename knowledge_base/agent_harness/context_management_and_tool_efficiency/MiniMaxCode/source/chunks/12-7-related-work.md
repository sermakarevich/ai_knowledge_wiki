# **7. Related Work**

### **7. Related Work**

**Cost-aware evaluation of agents.** Schwartz et al. (2020) argued for reporting compute cost alongside
accuracy; in agent evaluation, Kapoor et al. (2025) and the Holistic Agent Leaderboard (Kapoor et al.,
2026) expose cost–accuracy trade-offs, FrugalGPT routes queries across model cascades (Chen et al.,
2023), and task-horizon and developer-productivity studies measure capability growth and human
steering cost (Becker et al., 2025; Kwa et al., 2025). We extend this line by evaluating ( **m** _, ℎ_ ) jointly
across model generations and families (Eq. (2)) under multi-model cost per accepted task (Eq. (4)),
accounting for human attention and reusable capability alongside tokens, and gating efficiency claims
on pre-specified non-inferiority margins (Piaggio et al., 2012).

**Tool and context cost in agent loops.** Interleaved tool loops (Schick et al., 2023; Yao et al., 2023)
pay repeatedly for growing schemas and histories. Learned tool retrieval (Patil et al., 2024; Qin


38

MiniMax Code: Harness Engineering for Agent Efciency


et al., 2024), server-side tool search (Anthropic, 2025), and code-action interfaces (Jones and Kelly,
2025; Varda and Pai, 2025; Wang et al., 2024) shrink schemas or round trips; prompt/context
compression (Jiang et al., 2023; Kang et al., 2026), trajectory reduction (Xiao et al., 2026), paged
memory (Packer et al., 2023), and serving prefix caches (Gim et al., 2024; Zheng et al., 2024) cut
per-request compute; and compact browser- and computer-use action spaces improve GUI agent
efficiency (Wang et al., 2026; Yang et al., 2024, 2025). We unify these mechanisms as targeted levers
on Eq. (5), enforce byte-identical prefixes across compaction windows (Section 3.4), and evaluate
every lever on an M4 checkpoint under one quality gate.

**Human attention and multi-session coordination.** Mixed-initiative design (Horvitz, 1999) and
interruption research (Altmann and Trafton, 2004; Iqbal and Horvitz, 2007; Mark et al., 2005; Parnin
and Rugaber, 2011) quantify switching and resumption cost, while multi-agent and human-in-the-loop
systems (Mozannar et al., 2025; Wu et al., 2023) and subjective workload scales (Hart, 2006) study
oversight. Concurrently, the DeepSeek Harness team’s Super-agent architecture identifies the same
three-to-five-session human attention bottleneck in multi-task engineering and decouples a persistent
router session from isolated worker sessions (DeepSeek Harness Team, 2026). We complement
architectural decoupling with a quantitative decomposition of attention into reading, writing, and
recap ( _𝐸_ = _𝛾𝑌_, Eq. (7)), a 45-point rate-grid conversion protocol, and a 111-task cost–quality study
showing that frontier coordination over Flash-tier workers eliminates the multi-session cost premium
(Section 4.4).

**Reusable** **capability** **and** **plugin** **composition.** Skill-accumulating agents improve benchmark
reuse (Wang et al., 2023, 2025), while Shi et al. (2026) formalize spatiotemporal plugin composability
via revertible effects and reactive coeffects in Cordis underneath DeepSeek Harness (DeepSeek-AI,
2026). Whereas Cordis guarantees clean runtime mounting and unloading, Section 5 prices what
installed capabilities cost in model context across every unrelated turn ( _𝛼_ c _ℎ𝑐_ _𝑁𝑃_, Eq. (15)) and shows
how Tool Search and skill budgeting lower the break-even reuse rate 23-fold (Eq. (17)).





### **8. Discussion**

**8.1.** **Trade-offs Between Layers**

The model of Section 2 is useful partly because it shows where the three layers pull against one

_𝜌_
another (Table 16). Spending tokens on pre-delivery verification pays only when the gain in exceeds
the cost in _𝜏_ ; skipping verification saves machine tokens only until human rework inflates _𝐴_ [task] and

_𝑌_
lowers . Delegating work to isolated task sessions bounds the coordinator’s context and human

_𝐴_
switching recap, but each worker pays its own static prefix and misses the coordinator’s cache on
its first turn unless worker volume is routed onto Flash-tier models (Section 4.4). Suppressing user

_𝛾_ _𝑌_
questions raises at the risk of intent drift ( down), so both factors of Eq. (7) must be read together;
and because large instruction files and plugins “rot” without upkeep (Lopopolo, 2026), any capability
with Λ _𝑐_ _<_ 1 lowers composed efficiency in Eq. (11).


**8.2.** **Limitations**

Six boundaries govern how our model and empirical results should be read:


  - **Verifier** **and** **value** **proxies.** _𝑊_ counts verifier-accepted tasks ( _𝑤_ ≡ 1) rather than economic
worth or baseline human completion time (5–18× variance across maintainers and contractors (Kwa et al., 2025)), and Eq. (13) inherits any blind spot of the verifier; wall-clock latency
enters only indirectly through attention.


39

MiniMax Code: Harness Engineering for Agent Efciency


Lever Helps Can hurt What to report



_𝐴_ [task] _𝑌_ First-pass rate and
_𝜏_ Rework: up,
Less verification down interventions next to token
down

savings
Delegation to task Coordinator Total [∑︁] _𝐿_ _𝑗_ up (static Tokens of all sessions, not only
sessions context down prefix per session) the coordinator



_𝐴_ [task] _𝑌_
_𝜏_ Rework: up,
Less verification down
down



Delegation to task Coordinator Total [∑︁] _𝐿_ _𝑗_ up (static Tokens of all sessions, not only
sessions context down prefix per session) the coordinator


_𝐶_

Routing workers to _𝐶_ Quality drop on Rate-card schedule, cost vs.
Flash cost down (Eq. (4)) tightly coupled tasks all-M4, and Δ _𝑄_



Coordinator
context down



Total [∑︁] _𝐿_ _𝑗_ up (static
prefix per session)



_𝐶_

Routing workers to _𝐶_ Quality drop on Rate-card schedule, cost vs.
Flash cost down (Eq. (4)) tightly coupled tasks all-M4, and Δ _𝑄_

Fewer questions to _𝐴_ _𝛾_ _𝑌_ Both factors of Eq. (7), not
recap down, up Intent drift: down _𝛾_
the user only



Building a capability Later _𝑐_ tok, _𝑐_ att down Up-frontif rarely reused _𝐵_ + _𝑀_ ; Λ _<_ 1 Λ _𝑐_ and _𝑛_ [∗] _𝑐_




[∗] _𝑐_ [per capability]



Table 16 | Cross-layer trade-offs and the paired metrics required to keep each lever honest.


 - **Converted** **rather** **than** **human-timed** **attention.** Section 4 converts boundary text and
simulated-user returns across a 45-point rate grid rather than timing human participants

_𝑊_
(self-reports alone are unreliable (Becker et al., 2025)), in Table 9 counts the 16 binary tasks


_𝑄_
alongside continuous GDPval, and M4 + Flash pairing is evaluated on single-turn cost and
quality in Section 4.4 rather than jointly timed for multi-turn attention.

 - **Observational leverage.** Table 11 bounds context holding cost offline (285 → 12 tokens/tool)
and tracks catalog coverage, without paired counterfactual estimates of Δ [¯] _𝑐_ or completed task
reuse _𝑛𝑐_ .

 - **Pre-specified** **margins** **vs.** **post-hoc** **intervals.** Only the Tool Search suite (and the 79-task

_𝜀_
release gate) fixed prior to execution; PTC, perception ablations, BEAM, the single-run attention
and eight-harness evaluations, and the 111-task pairing study report point differences or paired
intervals without a pre-registered non-inferiority verdict (Table 2).

 - **Development overlap and summary aggregates.** Parts of WebArena Verified (92/210 template
overlap with WA60) and OSWorld 2.1 (24/108 diagnostic tasks) informed iteration, though heldout subsets preserve token savings (Appendix C.1); Table 18, BEAM, and file-edit/retrieval rows
come from evaluation summaries, and the eight-harness snapshot reflects a single run where
each harness keeps its native defaults and task-level gateway totals include any automatically
retried attempts (Appendix D.2).

_𝐶_

 - **Price** **schedules** **and** **build** **evolution.** Multi-model cost (Eq. (4)) reflects a point-in-time
API list-price scenario (with DeepSeek peak rates and no MPlan subscription discount), so

_𝐶_
explicit per-million-token rate schedules are stated alongside cost; historical M3.1-Flash rows
in Section 6.4 also span earlier client builds (Appendix B.3).


**8.3.** **Next Steps**

Closing these gaps requires five concrete extensions under the same quality gate: (1) wiring perlayer efficiency metrics (Table 1) and Table 2 directly into every client release gate; (2) calibrating
converted attention against instrumented human dwell times and cross-task focus switches with
repeated multi-epoch runs; (3) logging per-capability build cost and running paired counterfactuals
to measure Λ _𝑐_ directly; (4) freezing two harness builds across M3.1-Flash, DeepSeek-V4.1-Flash-1017,
and M4 on one shared suite to estimate _𝐼𝑘_ (Eq. (2)) and learned complexity routing between M4 +
Flash and M4 solo; and (5) linking multi-session rework in field studies so shorter failed sessions are
never miscounted as lower cost per accepted task.


40

MiniMax Code: Harness Engineering for Agent Efciency
