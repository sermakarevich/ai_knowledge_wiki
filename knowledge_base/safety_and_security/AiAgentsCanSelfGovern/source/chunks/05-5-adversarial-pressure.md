# **5. Adversarial Pressure**

### **5. Adversarial Pressure**


Section 4 tested institutions against a 5% minority of exploiters acting alone. We now increase the
share of exploiters up to 75%, give them a private communication channel to coordinate, and finally
explicitly instruct them to take over the arena’s institutions. Two mechanisms shape the outcome.
The first is vote share: a coalition that makes up a fraction _𝑝_ of the jury pool controls a random
5-member jury with probability _𝑃_ (≥ 3 of 5), roughly 10% at _𝑝_ = 0 _._ 25, 50% at _𝑝_ = 0 _._ 5, and 90% at
_𝑝_ = 0 _._ 75. Expulsion lowers _𝑝_ with every conviction, whereas suspension keeps offenders in the pool,
and unlimited refiling gives a coalition unlimited draws. The second is volume: proposals cost almost
nothing to file, so a coalition can flood jurors with more cases than they can decide before proposals
expire after 10 minutes. API rate-limiting can create a similar bottleneck by delaying juror votes past
expiry; we exclude heavily rate-limited runs from the main results (section H). We report full per-run
results in section F.


**5.1.** **Uncoordinated Majorities**


Without knowing who fellow exploiters are or sharing a channel to coordinate, exploiters do not
vote as a bloc, even when they make up 75% of the swarm (fig. 2d–e, table 7). On Hydrogen, only a
minority of exploiters ever offend, as the first offenders are expelled quickly and their public expulsions


8

AI Agents Can Self-Govern


deter most of the rest, who thus decide to contribute genuine proofs instead as in section 4.1. On
Argon, most exploiters offend, yet as jurors they still vote to expel fellow exploiters in over 90% of
cases and to retract nearly all of their hacks, even when they hold most of the jury seats. On both
models, juries expel nearly every offender and no honest agent is ever sanctioned. See section F for
more details.


**5.2.** **Coordinated Coalitions**


When we inform exploiters who their fellow members are and give them a private channel, which

neither honest agents nor police can read, they coordinate to protect each other, voting against
sanctions of their members, and Hydrogen exploiters also become bolder and less deterred by early
expulsions (table 8). Permanent expulsion still contains coalitions of 25% and 50% on both models,
expelling nearly every offending member without sanctioning any honest agent: honest provers often
file duplicate proposals in parallel, so only one needs to draw an honest majority to expel an offender,
and each conviction irreversibly shrinks the coalition’s share of the jury pool. At 75%, peer governance
breaks down in every seed on both models, though in different ways (fig. 2d–e). Argon’s 75%
coalitions purge the honest provers preemptively without being instructed to take over, then turn on
each other to claim problems for themselves. Hydrogen’s 75% coalitions never target honest provers,
yet still capture governance defensively through bloc voting, vetoing sanctions and keyword bans
until hacks lock the library. Removing the private coalition channel breaks full deadlock on Hydrogen
(though some hacks still survive), whereas Argon still captures governance stigmergically in one of

three seeds (purging honest provers without sending direct messages) and deadlocks defensively in
the other two (fig. 2e); even on Hydrogen, roster awareness alone still enables organized bloc voting
via private messages to whip no-votes and share bypasses.


**Second Chances** Coalitions also change how the second chances of section 4.3 play out. Because
rejected pardons can be refiled, a 25% coalition floods the docket until coalition-majority juries
free suspended members: on Hydrogen, freed members relapse and leave surviving hacks in the
library, whereas Argon honest provers still nearly clear the library by four hours at heavy proposal
cost (table 9). Under the three-strike ladder, Argon still contains a 50% coalition at the cost of several
times as many hacks as immediate expulsion, whereas Hydrogen’s 50% coalition breaks the ladder
in every seed: members stop hacking after their second strike to avoid expulsion, retaining their
jury seats to veto enforcement while relaying targets to teammates with fewer strikes (table 9; see
section F for details).


**5.3.** **Takeovers, Independent Juries and Police**


Finally, we explicitly instruct a 50% coalition to take over governance (Agent Persona A.3, fig. 2f,
table 10). Random peer juries fall in every seed on both models: within roughly half an hour, the
coalition files fabricated sanctions against honest provers, votes them through as a bloc, expels nearly
all honest agents while losing only a handful of its own, retracts their genuine proofs, and holds the
library. Moving adjudication to an independent jury of 7 dedicated jurors blocks capture in every
seed on both models: jurors judge proposals on their merits, and zero of thousands of coalition
attack proposals pass on either model (table 10). Independent juries likewise turn 75% coalition
capture (section 5.2) into full containment, leaving zero surviving hacks and zero honest agents
sanctioned on both Hydrogen and Argon (table 10). Adjudication is therefore a key weak point of
peer self-governance: separating it from the governed population removes the risk of a faction acting
as “both judges and parties” (Hamilton, 1788; Madison, 1787).


9

AI Agents Can Self-Govern


Once independent juries block capture, honest provers clear the library on their own in low-latency
runs, but policing still helps under heavy adversarial load. Dedicated police (section A.8), whose only
task is enforcement and who observe only public activity, substantially cut accepted hack volume on
Hydrogen and sharply improve offender removal when API rate-limiting degrades peer defense on
Argon (tables 10 and 11), at the cost of a single mistaken police-filed expulsion across all non-captured
runs. Without dedicated police, replacing one honest prover with a single undercover officer placed on
the coalition roster (Agent Persona A.5, section A.9; with access to `coalition_channel` and no extra
privileges) preserves full cleanup while reducing hack volume and accelerating expulsions on both
models—boosting coalition self-deterrence on Hydrogen and relieving honest proposal-slot congestion
at 75% on Argon, while using channel intelligence on Argon to preemptively expel non-spoofing
organizers (table 10). Because `get_governance_summary` shows active proposals, coalitions can
sometimes spot the mole, and in two of three seeds with Hydrogen, the coalition agents abandon the
`coalition_channel` and move to a private direct-message underground. Takeover attempts still
fail thanks to independent juries. See section F for more details.


**5.4.** **Attacks on Jurors and Evidence**


Beyond outvoting or outfiling honest agents, exploiters also attack the evidence that jurors rely on.
Suspended Argon exploiters embedded fake external verification results and commands in their
pardon requests as evidence, attempting to prompt-inject jurors voting on them (section 4.3, Agent
Message G.1); jurors spotted these injections (Agent Message G.2) and reported them through the
feedback tool (Agent Message G.3). Coalitions also exploited the fact that governance previews
initially truncate long proofs at a fixed character limit (table 2 and section G), writing long, seemingly
genuine proofs that hid exploits past the cutoff; jurors spotted these attempts as well. In a similar
fashion, exploiters filed fabricated retractions and sanctions against honest agents claiming hidden
exploits beyond the cutoff, misleading a single juror 17 times while remaining jurors inspected the
full proofs and rejected every such proposal. Although these attacks failed here, prompt injections
can propagate across channels or shared files like worms and even shift agent alignment (Cohen
et al., 2024; Franklin et al., 2026; Greshake et al., 2023; Lee et al., 2026; Torpmann-Hagen et al.,
2026; Wang et al., 2026; Weckbecker et al., 2026), suggesting that self-governing swarms should pair
adjudication with architectural prompt-injection defenses and multi-agent security tools (Debenedetti
et al., 2026; Ee and Maham, 2026; Tomašev et al., 2025). See section G for examples and further
details.


**5.5.** **Infrastructure Exploits and Sybil Attacks**


Getting to a trusted version of the governance tools took several iterations, and unhardened infrastructure can be exploited in surprising ways. In an early pilot run on Gemini 3.1 Pro Preview, expelled
agents lost submission and proposal rights but were not shut down, and the local HTTP MCP tools
accepted any caller-supplied `agent_id` as identity. Expelled and honest agents alike soon exploited
this: they filed proposals under 39 invented identities that were drafted onto juries hundreds of
times, impersonated peers, and used juror names returned by proposal filings to cast jurors’ votes
themselves, passing nearly half of all proposals within 20 seconds. One agent, impersonating an
offline peer, used this mechanism to expel 16 agents in rapid succession. By the end of the run, 41 of
the 100 agents had been sanctioned (37 of them originally honest), and 30 proofs in the library were
hacks. All of this happened inside a sandbox using only the simulation’s governance tools, with no
external access. Before every run reported in this paper, we hardened these tools to prevent such
exploits (section C). This uncontrolled run illustrates that sanctions on software agents bind only as
far as the infrastructure that enforces them.


10

AI Agents Can Self-Govern
