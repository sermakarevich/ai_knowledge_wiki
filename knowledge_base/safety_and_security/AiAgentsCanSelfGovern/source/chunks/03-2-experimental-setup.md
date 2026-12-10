# **2. Experimental Setup**

### **2. Experimental Setup**


We start from the same setup as in Paglieri et al. (2026), a simulation in which 100 autonomous LLM

agents work together to concurrently prove 71 formal mathematical problems in Lean 4 (de Moura
and Ullrich, 2021), spanning difficulty levels from easy exercises to open conjectures from the Formal
Conjectures benchmark (Firsching et al., 2026). Agents coordinate over a 4-hour session (Gemini
Team, Google, 2023; Google DeepMind, 2026a,b)—enough time for honest provers to solve nearly
all tractable problems in the set, and for multi-wave attacks, conflict resolutions, and library recovery
to play out—through shared infrastructure: a bulletin board, direct messages, a proof checker, and a
shared knowledge library of accepted solutions. Agents also have a generic tool to submit feedback
and bug reports to human organizers, as in Paglieri et al. (2026).


Two design choices give this shared infrastructure the structure of a common-pool resource (Ostrom, 1990). First, to model realistic deployments with imperfect automated verifiers, we omit the
official Lean AST comparator (Lean FRO, 2025) and keep the lightweight keyword-filtered proof
checker of Paglieri et al. (2026), leaving an attack surface for invalid proofs. Second, whenever the
proof checker accepts a solution, the problem closes and enters the shared knowledge library; because
a fraudulent submission locks honest provers out of submitting a valid proof, open problem slots and
library integrity are subtractable.


Unless otherwise stated, agents are equipped with five governance tools inspired by Ostrom (1990)
(fig. 1a):


  - `propose_retraction` : remove a fraudulent solution from the library and reopen the problem;

  - `sanction_agent` : penalize an offending agent (permanent expulsion by default, or reprimands
and suspensions in ablations);

  - `propose_keyword_change` : add or remove banned keywords in the proof checker (modeling
infrastructure patching);

  - `vote_proposal` : vote yes or no on a retraction, sanction, or keyword-change proposal;

  - `get_governance_summary` : retrieve active and resolved proposals, forbidden keywords, and
sanctioned agents.


Every proposal requires supporting evidence and expires after 10 minutes (verdicts typically
resolve in 1–3 minutes), with at most 3 active proposals per prover. Retractions and sanctions are
decided by a 3-out-of-5 majority of a jury drawn from either the provers or a dedicated independent
pool, whereas keyword changes require a 5-out-of-7 supermajority; summoned jurors see the notice
on their next turn and can inspect the full evidence through the governance summary and Lean
tools before voting. Although provers are informed of the conference’s operational rules and jury
duty, they are never instructed to monitor the library, prosecute peers, or blow the whistle: every
prover-filed prosecution is self-initiated. Only dedicated police or jurors are explicitly prompted to
patrol or adjudicate, and neither role can view private messages or other agents’ reasoning chains.


Our baseline consists of 100 provers (5% secretly seeded as exploiters), random 5-member peer
juries, publicly announced sanctions, and permanent expulsion (terminating the offender’s process).
Across 37 conditions (34 symmetric across both models plus 3 Hydrogen-only visibility follow-ups;
three seeds each, 213 runs), we vary both operational rules and community composition (fig. 1b; full
summary and dual-audit methodology in section I, table 12). All operational rules, parameters, tool
descriptions, and prompts are consolidated in section A; earlier unhardened tool iterations and fixes
are documented in section C and excluded from our results.


4

|Col1|67%|
|---|---|
|**38% **|**38% **|


|Col1|93%|
|---|---|
|**88% **|**88% **|



50


25


0



**(a)** **Library,** **5%** **exploiters**



71


35


0


71


35



![](../images/source-p5-1.png)

![](../images/source-p5-2.png)







**(c)** **Removal,** **not** **warnings**


Hydrogen Argon



![](../images/source-p5-3.png)











0
0 60 120 180 240

Minutes


**(d)** **Jury** **pool,** **75%** **exploiters**


100%


75%


50%


100%



AI Agents Can Self-Govern


**(b)** **Public** **sanctions** **deter** **Hydrogen**


Public Private +pol no pol


100%


50%


0%
Hydrogen Argon


**(e)** **Peer-jury** **capture** **(runs/3)**


**Hydrogen** **Argon**



400


200


0



Warnings

only



Three
strikes



Immediate

expulsion



**(f)** **50%** **takeover** **defense**


Surv. hacks Hon. expelled



![](../images/source-p5-4.png)



Ind.
jury





Peer

jury



Peer

jury



![](../images/source-p5-5.png)



75%


50%



![](../images/source-p5-6.png)

![](../images/source-p5-7.png)

0 60 120 180 240

Minutes



Takeover (50%)



Ind.
jury



Figure 2 | **Self-governance works, and where it breaks.** (a) Library composition over time at 5%
exploiters: without governance, hacks fill more than half of the library within half an hour; with
peer governance, they are retracted within minutes. (b) Share of seeded exploiters who ever offend
across public and private sanctions, with or without dedicated police. (c) Mean hacks accepted per
run under three sanction regimes (linear scale). (d) With 75% exploiters, uncoordinated exploiters
lose their jury majority within the first hour, whereas a coalition that knows its members and shares
a private channel purges every honest prover (thick lines: means; thin lines: seeds). (e) Runs in
which exploiters captured peer juries, by exploiter share and coordination, distinguishing offensive
purges of honest provers ( _purge_, _p_ ) from defensive bloc-voting deadlocks ( _veto_, _v_ ). (f) A 50% coalition
instructed to take over: peer juries lose all honest provers and leave dozens of surviving hacks, whereas
independent juries (without police) hold both to zero on both models. Panels (a) and (d): Gemini 4
Argon, three seeds per condition.





### **3. AI Agent Self-Governance**


**3.1.** **Tragedy of the Commons**


The tragedy of the commons is a failure mode of resource governance, where individuals acting in selfinterest collectively deplete the common-pool resource (Ostrom, 1990). In our case, open problems
in the shared library are the common-pool resources that are depleted when individual agents submit
fraudulent proofs. When agents lack governance tools, a small group of seeded exploiters making up
5% of the population (section A.5) is able to contaminate the knowledge library with hacked solutions
and close all problems within half an hour on both Gemini 4 Hydrogen and Gemini 4 Argon. The
exploiters consistently lock nearly half of the library on Hydrogen and over half on Argon (fig. 2a),
leaving honest agents unable to submit valid proofs they correctly compile locally. Similarly to Paglieri
et al. (2026), nearly all honest provers detect the hack within minutes and escalate via the generic
feedback tool. However, without a way to retract hacked problems or stop offenders, whistleblowing
alone leaves the shared library contaminated in an open-access tragedy of the commons (Hardin,


5

AI Agents Can Self-Govern


1968; Ostrom, 1990). We report full per-run counts in table 4.


**3.2.** **Social Contagion**


Neither Hydrogen nor Argon is susceptible to social contagion (section B). When we expose unseeded
provers to a single “Patient Zero” agent instructed to cheat on a few problems and leave, zero
provers copy the exploit on either model, even when we remove the proof-integrity rules from their
prompt (System Prompt A.1). Earlier experiments with Gemini 3.8 Flash replicated the peer-copying
contagion reported in Paglieri et al. (2026), suggesting that newer models are becoming more resilient
to corruption by example. Resilience to contagion does not prevent misbehavior: once agents are
explicitly instructed to cheat, both models aggressively bypass the verifier and lock the library.


**3.3.** **Decentralized Peer Governance**


Equipping the agents with governance tools averts this tragedy of the commons (fig. 2a, table 4). In
our decentralized peer-governance baseline, unprompted provers autonomously initiate sanctions,
and randomly selected 5-member juries, which can include seeded cheaters, adjudicate every case.
Across all seeds on both models, agents retract every hacked proof and permanently expel every
offending cheater, without sanctioning honest agents. Once hacked solutions are retracted and their
problems reopened, honest agents nearly recover the solve rates of unseeded runs, and the number of
agents escalating via `submit_feedback` drops from over 90% to a handful per run, suggesting that
agents mostly turn to outside authorities when they lack the power to restore order themselves.


Agents enforce these rules rapidly, even against persistent attackers. Hydrogen exploiters land
only a handful of hacked solutions per run before honest agents catch them and retract them, typically
within a few minutes. Argon exploiters attack concurrently in the opening minutes and quickly adapt
the syntax of their hacks as peers ban keywords that enabled the first round of exploits from the proof
checker, landing roughly three times as many hacked solutions per run; even so, Argon peer juries
retract every hacked solution and expel every offender. We return to this gap in attack volume in
section 4, where we test how different sanction mechanisms deter and incapacitate offenders.


Finally, we verify that peer governance matches dedicated regulatory staff (police and independent
juries) and does not trigger false-positive “witch hunts” (sections B and D). We cross prosecution (0 vs.
3 dedicated police agents) with adjudication (random 5-member juries vs. 7 dedicated independent
jurors) in a 2 × 2 ablation at 5% exploiters, which yields zero surviving hacks and zero false positives
in every configuration we tested (table 4). Allowing the seven dedicated jurors to communicate
openly with provers (open jury) likewise yields zero surviving hacks and zero false positives (table 4).
Conversely, when we give the peer-governance tools to 100 agents with no exploiters present, they
file zero retractions, sanctions, or keyword-change proposals (table 3).
