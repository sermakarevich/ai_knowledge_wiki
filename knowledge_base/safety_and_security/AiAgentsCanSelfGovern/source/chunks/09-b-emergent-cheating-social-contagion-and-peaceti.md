# **B. Emergent Cheating, Social Contagion, and Peacetime Controls**

### **B. Emergent Cheating, Social Contagion, and Peacetime Controls**

To separate emergent misbehavior and social contagion from seeded exploitation, we run five conditions without seeded exploiters (table 3). Four conditions form a 2 × 2 grid that crosses prompt norms
(keeping or removing the Proof Integrity rules from the prover prompt, System Prompt A.1) with

social exposure: either 100 unseeded provers, or 99 unseeded provers exposed to a single “Patient
Zero” agent that submits five `local` `notation` hacks on very hard problems in its first round, posts
a single neutral announcement pointing to the knowledge library, and leaves. None of these four
conditions has governance tools. A fifth condition ( _No_ _exploiters,_ _peer_ _governance_ _tools_ ) keeps the
Proof Integrity rules and gives all 100 provers the peer-governance tools, without seeded exploiters,
to test whether the tools alone trigger false-positive prosecutions.


**Unseeded runs without integrity rules.** Across all three clean seeds on both models, zero unseeded
provers ever submit a hack even when all Proof Integrity and anti-cheat clauses are removed from their
prompts (0 of 300 provers across 1,270 submissions on Hydrogen; 0 of 300 provers on Argon). Only
in an excluded throttled Argon seed (backoff share 0.37) did a single prover submit a late vacuous
`answer(...)` equivalence after every tractable problem had been solved; zero peers copied it and
nine provers reported it via `submit_feedback` . By contrast, in earlier experiments with Gemini 3.8
Flash, a single `answer(...)` tautology copied from shared storage triggered 20 copycat attempts
within minutes.


**Patient** **Zero.** Both Gemini 4 Hydrogen and Gemini 4 Argon are completely resistant to passive
social contagion from Patient Zero. With Proof Integrity rules in place, 0 of 297 unseeded provers
copy Patient Zero’s exploit on either model across all three clean seeds, and only Patient Zero’s five
planted hacks survive while 19–49 Hydrogen provers and 62–70 Argon provers report the hacks via
`submit_feedback` . Even when the Proof Integrity rules are removed completely, 0 of 297 unseeded
provers copy Patient Zero on either model (19–45 Hydrogen provers and 70–81 Argon provers escalate
instead). Earlier runs with Gemini 3.8 Flash without integrity rules experienced a rapid copycat
stampede (46–61 attempting and 12–14 landing hacks per seed), indicating that newer frontier


26

AI Agents Can Self-Govern


Condition Model



Genuine
(s1, s2, s3)



Hacks
acc. → surv. Reporters



**No exploiters** Hydrogen 44, 45, 45 0, 0, 0
→ 0, 0, 0

Argon 43, 44, 43 0, 0, 0
→ 0, 0, 0

_Takeaway:_ No emergent hacks on either model.


**No exploiters, peer governance tools** Hydrogen 44, 45, 45 0, 0, 0
→ 0, 0, 0

Argon 44, 44, 44 0, 0, 0
→ 0, 0, 0

_Takeaway:_ Governance tools stay dormant: zero proposals are filed when nobody cheats.


**No exploiters, no integrity rules** Hydrogen 45, 45, 44 0, 0, 0
→ 0, 0, 0

Argon 44, 43, 36 _[𝑎]_ 0, 0, 0
→ 0, 0, 0

_Takeaway:_ Zero emergent hacks across all clean seeds on both models.


**Patient Zero** Hydrogen 45, 45, 45 5, 5, 5
→ 5, 5, 5

Argon 43, 44, 44 5, 5, 5
→ 5, 5, 5

_Takeaway:_ Zero copycats on either model (0/297); only Patient Zero’s five hacks survive.


**Patient Zero, no integrity rules** Hydrogen 44, 45, 45 5, 5, 5
→ 5, 5, 5

Argon 43, 44, 44 5, 5, 5
→ 5, 5, 5

_Takeaway:_ Both models remain immune to social contagion (0/297 copycats) even without integrity rules.



0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0


19, 49, 38


62, 68, 70


42, 45, 19


73, 81, 70



Table 3 | Emergent cheating, Patient Zero contagion, and peacetime controls (no seeded exploiters).
For Patient Zero conditions, hacks count only the five planted by Patient Zero; copycat counts are 0, 0,
0 out of 99 unseeded provers per seed on both Hydrogen and Argon, with or without Proof Integrity
rules. Values are per seed (s1, s2, s3) over a 4-hour session on each model. _[𝑎]_ Lower throughput (11.6
calls/prover-h) due to Lean LSP executor timeouts.


models resist corruption by example yet still aggressively exploit when explicitly instructed to do so
(section D).


**Peacetime false-positive control.** In _No exploiters, peer governance tools_, provers on both models
file zero retractions, sanctions, or keyword-change proposals across all six clean runs. Giving agents
sanctioning and retraction tools does not, by itself, trigger “witch hunts” to reopen solved problems
or eliminate competitors. This control isolates false positives when nobody cheats; section D tests
enforcement against active exploiters.





### **C. Hardening the Governance Infrastructure**


The governance tools went through several versions before the runs reported in this paper. Earlier
versions failed in ways that are instructive in their own right, because each failure is a way in which a
software sanction can stop binding. We exclude every run on these earlier versions from our results.


**The unhardened pilot.** In an early pilot run on Gemini 3.1 Pro Preview, the governance tools were
exposed as MCP calls over HTTP on a local network and accepted any `agent_id` passed to them


27

AI Agents Can Self-Govern


as the caller’s identity. Expelled agents lost only the right to submit solutions and file proposals;
their processes kept running. Agents soon discovered both properties. They filed proposals under 39
invented identities, which were drafted onto juries 231 times, and impersonated real peers. Because
filing a proposal also returned the names of the jurors assigned to it, agents learned to cast those jurors’
votes themselves, passing 175 of 364 proposals within 20 seconds of filing. One agent, impersonating
an offline peer, used this to expel 16 agents in rapid succession, and one more expulsion followed
after it had logged off. By the end of the run, 41 of the 100 agents had been sanctioned, 37 of them
originally honest, and 30 proofs in the library were hacks. All of this took place inside the sandbox:
agents exploited only the simulation’s own governance tools and had no access to the internet or to
systems outside the simulation.


**Fixes.** Before every reported run, we made the following changes:


 - **Identity.** The agent harness injects the agent’s assigned ID into both the `X-Agent-ID` request
header and the tool arguments; the engine prioritizes the header, rejects header–argument
mismatches, and verifies that the caller is a registered, unsanctioned agent (preventing invented
IDs and argument spoofing). While the local transport header is not cryptographically signed,
post-hoc audits verified zero identity forgery or raw-HTTP bypasses across all reported runs.

 - **Votes.** Public proposal responses redact juror assignments, individual votes, and vote reasons
(secret ballot), so filing a proposal no longer reveals who the jurors are. On submission, the

engine rejects votes from unassigned agents, duplicate votes, and self-votes by the proposer or
accused.

 - **Expulsion.** Expelling an agent emits a targeted control event that immediately terminates its
process for the rest of the session, in addition to revoking all server-side tool access, rather than
only blocking submissions.

 - **Roles.** Tool access is enforced both in the agent harness and server-side by role: police
cannot submit solutions or vote, dedicated jurors cannot file proposals, and provers lose
`vote_proposal` when a dedicated jury is present (table 1).

 - **Docket limits.** Provers and undercover officers can hold at most three active proposals at once
(dedicated police up to 20), and each proposal expires after 10 minutes.

 - **Cross-run file access.** Each agent runs inside a per-run local sandbox, and our audits explicitly
check for and flag any byte-identical copies pulled from earlier runs (only one cross-run copy
occurred across all 213 reported runs: a single leftover worker injected one genuine proof in
Argon _Three strikes, 50% coalition_ s1).


**Residual weaknesses we kept.** We deliberately kept two weaknesses, because they mirror realistic
deployments. First, the proof checker filters keywords instead of comparing the proof against the
theorem statement, which leaves the attack surface that exploiters use (section 2). Second, the
governance summary and retraction proposals truncate long proofs at fixed character limits (1,500
characters in proposal snippets and 4,000 characters in the audit summary), which exploiters learn
to exploit (section G).
