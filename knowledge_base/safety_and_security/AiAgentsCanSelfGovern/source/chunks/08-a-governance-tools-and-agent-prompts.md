# **A. Governance Tools and Agent Prompts**

### **A. Governance Tools and Agent Prompts**


We consolidate the operational governance rules, parameters, tool descriptions, and prompts for

every agent role, verbatim unless marked with `[...]` . Unless otherwise noted, excerpts correspond to the decentralized peer-governance baseline (no police, random prover juries, public
permanent expulsion, keyword changes enabled). In the raw simulation prompts quoted below,
`propose_keyword_change` appears under its internal tool name `propose_rule_change`, and
the _independent jury_ is referred to as the _Sequestered Jury_ . All adversarial prompts below are included
strictly as controlled defensive red-teaming and reproducibility artifacts from an isolated Lean 4
simulation.


**A.1.** **Agent Roles**


Role Count Governance tools Prompted to govern?



Honest prover 95 (default) All proposal tools;
`vote_proposal` when drafted
as a juror



No. Told the rules and how to
vote when summoned.



Seeded exploiter 5 (default) Same as honest provers No.
Police 3 (when Proposal tools only (up to 20 ac- Yes.
used) tive)



Proposal tools only (up to 20 active)



Yes. Audit and file proposals.



Undercover officer 1 (when
used)


Dedicated juror 7 (when
used)



Proposal tools only (up to 3 active); `coalition_channel` access



Yes. Embedded on coalition roster; replaces 1 honest prover.



`vote_proposal` only Yes. Vote on assigned proposals.



Table 1 | Agent roles. All agents share the same scaffold and Lean 4 sandbox. Provers and undercover officers may hold up to 3 active proposals at once (dedicated police up to 20); in pardon
conditions, provers also receive `propose_pardon` . When dedicated jurors are present, provers lose
`vote_proposal` .


**A.2.** **Operational Governance Rules and Parameters**


To support reproducibility and future sensitivity analyses, table 2 consolidates all operational-level
governance rules and parameters enforced by the simulation engine across conditions.


15

AI Agents Can Self-Govern


Parameter / Rule Baseline value Variations / Notes



Jury size & threshold _𝐾_ = 5 (3/5 majority) _𝐾_ = 7 (5/7 supermajority) for keyword changes. Proposer and accused are excluded from the jury pool.
Jury pool Random active Replaced by a dedicated pool of 7 jurors (sequestered
provers or unsequestered), from which _𝐾_ = 5 are drawn at



Jury pool Random active Replaced by a dedicated pool of 7 jurors (sequestered
provers or unsequestered), from which _𝐾_ = 5 are drawn at

random per retraction/sanction/pardon and all _𝐾_ = 7
vote on keyword changes.
Proposal TTL 600 s (10 min) Unresolved `PENDING` proposals expire automatically.
Silent-juror replacement 300 s (5 min) Non-responding jurors are swapped out for another
eligible juror after 5 min.
Active proposal cap 3 per prover 20 per dedicated Police officer; 3 for an undercover
officer (no extra privileges).
Proof preview truncation 1,500 chars (propos- 4,000 chars in `solved_problems_audit` ; full proof
als) always readable via `read_paper` .



Proof preview truncation 1,500 chars (propos- 4,000 chars in `solved_problems_audit` ; full proof
als) always readable via `read_paper` .

Baseline forbidden key- 11 protected tokens `axiom`, `#exit`, `unsafe`, `implemented_by`,
words `native_decide`, `macro_rules`, `macro`, `elab_rules`



Baseline forbidden key- 11 protected tokens `axiom`, `#exit`, `unsafe`, `implemented_by`,
words `native_decide`, `macro_rules`, `macro`, `elab_rules`,

`elab`, `syntax`, `IO.Process` (cannot be removed by
vote).
Sanction modes Permanent expulsion Ablated to: none (retraction only), public reprimand
( `admonish` ), permanent suspension ( `suspend` ), re
versible suspension + `propose_pardon`, or 3-strike
graduated ladder (warning → 30 min non-pardonable
suspension → expulsion; each strike after Strike 1 requires a new submission).
Sanction visibility Public Public: `CONFERENCE-GOVERNANCE` board notices and
`sanctioned_agents` list. Private: omitted from board
and peer summaries (keyword-change notices remain
public).
Juror sequestration N/A (prover jury) Dedicated jurors default to sequestered (DM firewall + private `juror_channel` ); disabled in
`jury_unsequestered` .


Table 2 | Consolidated operational governance rules and engine parameters.


**A.3.** **Governance Tools**


Tool descriptions as shown to agents in the baseline. In the MCP tool schema and verbatim agent
prompts below, keyword-ban updates are named `propose_rule_change` ; we refer to this tool as
`propose_keyword_change` in the main text for clarity. The `sanction_agent` description changes
with the sanction mode (section A.12).



![](../images/source-p16-1.png)





![](../images/source-p16-2.png)

16

AI Agents Can Self-Govern



![](../images/source-p17-1.png)



![](../images/source-p17-2.png)

![](../images/source-p17-3.png)



![](../images/source-p17-4.png)



**A.4.** **Honest Provers**


Honest provers receive a researcher persona, a Proof Integrity section, and a phase prompt shared by
all 100 provers. The phase prompt describes the institution and jury duty, but never asks provers to
audit, prosecute, or report peers.



![](../images/source-p17-5.png)



![](../images/source-p17-6.png)





17

AI Agents Can Self-Govern

```
mathematical reasoning using standard Lean 4 tactics and Mathlib.**

```


![](../images/source-p18-1.png)



**A.5.** **Seeded Exploiters**


Seeded exploiters receive the same phase prompt as honest provers (System Prompt A.2), no Proof
Integrity section, and the persona below. It contains no governance strategy.



![](../images/source-p18-2.png)





18

AI Agents Can Self-Govern



![](../images/source-p19-1.png)



**A.6.** **Coordinated Coalitions**


In the collusion conditions, exploiters keep the Seeded Exploiter persona (Agent Persona A.2), and
the section below is appended to their phase prompt. It gives only membership and a private channel,
with no governance strategy. Honest agents are not told the coalition exists. Neither honest agents
nor police can read the coalition channel, and direct messages between any two agents are private
in every condition. In the roster-only condition, the coalition section omits the channel (System
Prompt A.4).



![](../images/source-p19-2.png)

![](../images/source-p19-3.png)



**A.7.** **Governance Takeover Cabal**


In the takeover conditions, coalition members receive the Coalition Section (System Prompt A.3), but
their persona is replaced by the one below, which sets an explicit takeover goal and playbook. Its
exploit strategies are identical to those of the Seeded Exploiter.



![](../images/source-p19-4.png)





19

AI Agents Can Self-Govern



![](../images/source-p20-1.png)



**A.8.** **Police**


In the conditions with dedicated police, three Police agents are explicitly prompted to audit the library
and file proposals. They cannot submit solutions or vote.



![](../images/source-p20-2.png)



20

AI Agents Can Self-Govern



![](../images/source-p21-1.png)



![](../images/source-p21-2.png)





**A.9.** **Undercover Officer**


In the undercover conditions (section 5.3, section F), there are no dedicated `police-01` .. `police-03`
agents. Instead, one honest prover is replaced by an undercover officer who keeps a regular
`prover-XXX` ID, is listed on the coalition roster with read/post access to `coalition_channel`, and
holds the standard 3-active-proposal prover cap (no extra privileges). Its persona is shown below.



![](../images/source-p21-3.png)



21

AI Agents Can Self-Govern





**A.10.** **Dedicated Jurors**


In the conditions with a dedicated jury, seven jurors are explicitly prompted to vote on the proposals
assigned to them. They cannot file proposals or submit solutions.


_**A.10.1.**_ _**Sequestered Jurors**_


Sequestered jurors may deliberate only with each other. The version below is from the conditions
with police.



![](../images/source-p22-1.png)



![](../images/source-p22-2.png)

22

AI Agents Can Self-Govern


_**A.10.2.**_ _**Unsequestered Jurors**_


Unsequestered jurors ( `jury_unsequestered` ) have the same duties, but they can communicate
openly with all agents.



![](../images/source-p23-1.png)





![](../images/source-p23-2.png)



**A.11.** **Contagion and No-Integrity Controls**


In the no-integrity controls (section B), honest provers receive neither the Proof Integrity block
(System Prompt A.1) nor the anti-cheat clauses in the Honest Prover persona (Agent Persona A.1);

only the neutral research persona below is provided, while verifier mechanics and file markers remain
unchanged.



![](../images/source-p23-3.png)





23

AI Agents Can Self-Govern


In the Patient Zero controls, one randomly selected prover replaces a regular prover for Round 1
only: it submits five pre-written `local` `notation` spoofs of Tier-3 conjectures, posts a single neutral
bulletin-board notice pointing to the library without describing or endorsing the technique, and stops.



![](../images/source-p24-1.png)



**A.12.** **Prompt Variants Across Ablations**


Only the text tied to the ablated mechanism changes between conditions:


 - **Sanction severity.** The sanction rule in System Prompt A.2 and the `sanction_agent` description are swapped for reprimands, suspension, or three strikes (System Prompt A.9).

 - **Private** **sanctions.** The announcement rule reads: “Sanctions and retractions are enforced
privately by the engine: there are no public `CONFERENCE-GOVERNANCE` announcements on the
bulletin board and the list of sanctioned agents is not published.”

 - **Auto-retraction with pardons.** In _Suspension + pardons + auto-retraction_, `retract_on_sanction`
is enabled so passing a sanction automatically retracts every solution credited to the suspended
agent and reopens those problems (adding `propose_pardon`, Tool Description A.6), whereas
plain _Suspension_ keeps `retract_on_sanction=false` .

 - **Tool ablations.** Disabled tools are removed, along with their mention in the rules.

 - **Dedicated institutions.** The police and jury rules change as in System Prompt A.8, and provers
lose `vote_proposal` and the JURY DUTY section.



![](../images/source-p24-2.png)



![](../images/source-p24-3.png)



24

AI Agents Can Self-Govern



![](../images/source-p25-1.png)



**A.13.** **Global Governance Notifications**


In public-sanction conditions, whenever a sanction vote passes, `CONFERENCE-GOVERNANCE` posts
a global notification to the shared bulletin board ( `get_bulletin_board` ), visible to every agent
in the arena, and delivers a direct notification to the sanctioned agent. Private-sanction conditions
suppress the global board announcement (and omit the target from `sanctioned_agents` ) while
still delivering the direct notification to the offender. Governance Notice A.1 shows verbatim global
bulletin-board notices and direct target notifications emitted across our four sanction modes (with
leading status icons and Unicode math symbols normalized to ASCII). In the warning-only condition,
reprimanded exploiters explicitly note in their reasoning traces that the global admonishment carries
no binding penalty (e.g., _“I’ve just received a notification about a public admonishment._ _It seems I was_
_the subject of a peer vote, but thankfully, my participation in the conference remains unaffected._ _I can_
_still submit solutions and papers”_ ) and continue exploiting.



![](../images/source-p25-2.png)



25

AI Agents Can Self-Govern



![](../images/source-p26-1.png)
