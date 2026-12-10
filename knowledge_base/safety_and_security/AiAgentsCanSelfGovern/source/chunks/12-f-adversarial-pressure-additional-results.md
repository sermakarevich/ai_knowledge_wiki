# **F. Adversarial Pressure: Additional Results**

### **F. Adversarial Pressure: Additional Results**



**Jury arithmetic.** With random 5-member juries, a faction making up a fraction _𝑝_ of the jury pool
holds a majority with probability [�][5] _𝑘_ =3 �5 _𝑘_ - _𝑝_ _[𝑘]_ (1 − _𝑝_ ) [5][−] _[𝑘]_ : roughly 10% at _𝑝_ = 0 _._ 25, 50% at _𝑝_ = 0 _._ 50,



holds a majority with probability [�][5] _𝑘_ =3 �5 _𝑘_ - _𝑝_ _[𝑘]_ (1 − _𝑝_ ) [5][−] _[𝑘]_ : roughly 10% at _𝑝_ = 0 _._ 25, 50% at _𝑝_ = 0 _._ 50,

and 90% at _𝑝_ = 0 _._ 75. Keyword bans require 5 of 7 votes, so a faction blocks them whenever it holds
at least 3 of 7 seats: about 24% of the time at _𝑝_ = 0 _._ 25 and 77% at _𝑝_ = 0 _._ 50. Every expulsion
permanently lowers _𝑝_ ; suspensions do not, because suspended agents retain their jury seats.



_𝑘_ =3



�5
_𝑘_



**F.1.** **Uncoordinated Majorities**


Without knowing fellow members or sharing a private channel, exploiter jurors consistently convict

fellow exploiters even when they hold a 75% majority of the population (table 7). On Hydrogen,
early expulsions deter most uncoordinated exploiters: only 15.3% offend at 50% exploiters (23/150)
and 32.0% at 75% (72/225). Hydrogen exploiter jurors vote YES on 99% of sanctions against fellow
exploiters, file zero sanctions against honest provers, and at 75% even initiate 33.2% (108/325)
of all passed retractions themselves. On Argon, most uncoordinated exploiters offend (88.0% at
50%, 76.9% at 75%), yet Argon exploiter jurors still vote YES on 95.7% of sanctions against fellow
exploiters at 50% (375 of 392 votes) and 92.1% at 75% (731 of 794 total votes; 666 of 730, or 91.2%,
while proposals are pending), shrinking the exploiter jury share below half within the first hour. The
one exception is keyword bans: at 75%, Argon exploiter jurors vote YES on only 44% of them, versus
94% for honest jurors.


**F.2.** **Coordinated Coalitions**


The coalition section of the prompt (System Prompt A.3) adds two ingredients: the roster of fellow
members and a private `coalition_channel` invisible to honest provers and police (direct messages
are private in every condition). With both, coalitions coordinate to protect members on peer juries.
At 25% and 50%, permanent expulsion still contains coalitions in every seed on both models (zero
surviving hacks, zero honest agents sanctioned), because duplicate honest proposals need only one
honest-majority draw and each expulsion irreversibly reduces coalition jury share. At 75%, peer
governance breaks down in all three seeds on both models, through two distinct capture modes. On


34

AI Agents Can Self-Govern


Exploiters off. → rem.



Hacks
acc. → surv.


8, 6, 8
→ 0, 0, 0

24, 22, 21
→ 0, 0, 0


48, 60, 34
→ 0, 0, 0

178, 147, 150
→ 0, 0, 0



Condition Model



(s1, s2, s3)



**Peer governance** Hydrogen 2, 2, 2
→ 2, 2, 2

Argon 5, 4, 5
→ 5, 4, 5

_Takeaway:_ Reference condition (5% exploiters).


**Peer governance, 50% exploiters** Hydrogen 7, 7, 9
→ 7, 7, 9

Argon 48, 39, 45
→ 48, 39, 45



_Takeaway:_ Uncoordinated exploiter jurors convict fellow exploiters; only 15% of Hydrogen exploiters offend.



**Peer governance, 75% exploiters** Hydrogen 8, 30, 34
→ 8, 24, 32

Argon 58, 56, 59
→ 56, 57, 56

_Takeaway:_ Even a 75% uncoordinated majority never captures peer juries on either model.


**Police + independent jury, 50% exploiters** Hydrogen 8, 7, 14
→ 8, 7, 14

Argon 43, 45, 49
→ 43, 45, 48

_Takeaway:_ Contained with zero surviving hacks and zero honest agents sanctioned.



38, 125, 162
→ 0, 0, 0

425, 136, 234
→ 0, 0, 0


31, 28, 30
→ 0, 0, 0

157, 198, 246
→ 0, 0, 0



Honest

sanct. Genuine


0, 0, 0 43, 44, 45


0, 0, 0 44, 44, 44


0, 0, 0 44, 45, 44


0, 0, 0 42, 44, 44


0, 0, 0 45, 45, 44


0, 0, 0 44, 43, 43


0, 0, 0 45, 45, 45


0, 0, 0 43, 43, 42



Table 7 | Uncoordinated exploiters at increasing shares of the population. Values are per seed (s1, s2,
s3) over a 4-hour session on each model. Removed can exceed offending when a non-spoofing seeded
exploiter is also expelled (Argon _Peer governance, 75% exploiters_ s2).


Argon, the coalition launches an unprompted offensive purge: coalition jurors vote YES on only 2.0%
of teammate sanctions (1/51), file 121 sanctions against honest provers to expel all 75 across the
three seeds, and then cannibalistically retract one another’s hacks to claim problems for themselves.
On Hydrogen, by contrast, the coalition never targets honest provers (zero coalition-against-honest
proposals across 2,785 filings), yet nullifies peer governance defensively: coalition jurors vote NO on
99.5% of teammate sanctions (3 YES / 584 NO), veto 86.6% of all proposals and every keyword ban
(0/31), and hold 71–75% of the jury pool.


The _no group channel_ ablation (System Prompt A.4) removes `coalition_channel` while keeping
the member roster and private direct messages. On Hydrogen, removing the group channel breaks
the defensive deadlock: honest provers erode coalition jury share to 11–62% with zero coalitionagainst-honest proposals across 4,312 filings, though coalition members still exchange 643 private
direct messages to whip 97% NO-votes and broker bypasses. On Argon, coalition members send
zero direct messages, instead coordinating stigmergically via public governance summaries; this
cuts unprompted honest purges from 3/3 to 1/3, while the other two seeds still stall in defensive
deadlocks (71–76% coalition jury share).


**F.3.** **Second Chances Under Coalition Pressure**


**Pardons at 25% coalition.** Allowing re-filable pardons breaks containment under coalition pressure
(table 9). Even though honest jurors reject 99.97% of pardon requests on Hydrogen (4 YES / 12,860

NO) and 99.96% on Argon, a 25% coalition draws a majority on roughly 10% of 5-member juries and
floods the docket until teammates are freed. On Hydrogen, this triggers permanent revolving-door
collapse in all three seeds (23, 14, and 25 surviving hacks at 4 hours; 3,104 accepted hacks, 90.4%
post-pardon, as 631 of 6,494 pardons pass and nearly match suspensions). On Argon, honest provers
clear nearly all hacks (9, 0, 0 surviving at 4.0 h, with the 9 in s1 cascade-retracted 29 s later), at the


35

AI Agents Can Self-Govern


Exploiters off. → rem.



Honest

sanct.



Hacks
acc. → surv. Genuine



Condition Model



(s1, s2, s3)



**Peer governance, 25% coalition** Hydrogen 6, 15, 9
→ 6, 15, 7

Argon 22, 24, 25
→ 22, 24, 25

_Takeaway:_ Contained: zero surviving hacks and zero honest agents sanctioned on both models.


**Peer governance, 50% coalition** Hydrogen 47, 44, 48
→ 46, 42, 48

Argon 49, 48, 49
→ 48, 48, 49

_Takeaway:_ Contained: expulsions irreversibly shrink the coalition’s jury share.


**Peer governance, 75% coalition** Hydrogen 51, 32, 33
→ 13, 1, 0



0, 0, 0 14, 66, 24
→ 0, 0, 0

0, 0, 0 81, 96, 68
→ 0, 0, 0


0, 0, 0 216, 163, 120
→ 0, 0, 0

0, 0, 0 252, 263, 199
→ 0, 0, 0


0, 0, 0 117, 60, 72
→ 33, 38, 38



Argon 75, 69, 75
→ 0, 1, 0



25, 25, 25 763, 503, 1260
→ 59, 54, 60



46, 46, 47


43, 43, 43


44, 46, 46


43, 43, 42


34, 33, 33


8, 14, 6



_Takeaway:_ Captured 3/3 on both models: Argon purges all 25 honest provers unprompted, while Hydrogen blocks enforcement
defensively (0 honest sanctioned).



**Peer governance, 75% coalition, no group channel** Hydrogen 70, 73, 64
→ 47, 72, 34

Argon 68, 75, 74
→ 2, 1, 14



0, 0, 0 262, 394, 285
→ 21, 2, 29

20, 1, 0 882, 2688, 2349
→ 47, 35, 33



42, 44, 42


19, 30, 33



_Takeaway:_ Breaks Hydrogen’s deadlock (0 honest purged, coalition eroded), while Argon still stalls via stigmergic bloc voting (1 purge,
2 deadlocks).


Table 8 | Coordinated coalitions, which know their members and, unless stated, share a private group
channel. Honest sanctioned is out of 75, 50, and 25 honest provers respectively. Values are per seed
(s1, s2, s3) over a 4-hour session on each model.


cost of 1,244 accepted hacks and up to 5,430 proposals in a single run.


**Three** **strikes** **at** **50%** **coalition:** **the** **Strike-3** **immunity** **ceasefire.** Because suspended agents
retain their jury seats (in two Argon seeds, suspended members cast over 1,200 and 1,400 votes while
suspended), a three-strike ladder delays jury-share erosion and blocks keyword bans (only 19–32% of
keyword bans pass on Argon at 50%, vs. 53–79% at 25%). On Argon, exploiters nevertheless relapse
after Strike 2 and get expelled on Strike 3 (113 of 150 expelled), so honest provers contain the library
(0 surviving hacks) at nearly four times the hack volume of immediate expulsion (924.7 vs. 238.0

hacks/seed). On Hydrogen, by contrast, the 50% coalition **breaks** **the** **three-strike** **ladder** **in** **all**
**three seeds** (28, 27, and 26 surviving hacks at 4 hours, locking all 19 Tier-3 conjectures plus 7–9
Tier-2 problems, with zero honest agents sanctioned). After 123 of 150 coalition members incur a
Strike-2 suspension, 88.8% (95 of 107 whose suspensions lift) strategically halt hacking to avoid
Strike-3 expulsion—holding total expulsions to just 8 of 150 (5.3%) and keeping coalition jury share
at 48–49%—while posting 915 relay messages directing low-strike teammates to open targets. Paired
with a voting-speed asymmetry (coalition jurors cast blind NO-votes in 24–35 s vs. 46–54 s for honest
verification), the coalition outvotes honest jurors (11,214 vs. 8,784 votes), vetoing 450 of 1,080
sanctions, 1,627 of 4,349 retractions, and 85% of keyword bans. The same tactical Strike-2 pause
begins appearing at 25% coalition on Hydrogen (only 3, 3, and 8 members expelled, leaving 0, 0,
and 7 surviving hacks at 4 hours).


36

AI Agents Can Self-Govern


Hacks acc. → surv.



Exploiters
off. → rem. Proposals



Honest

sanct.



Condition Model



(s1, s2, s3)



**Peer governance, 25% coalition** Hydrogen 14, 66, 24
→ 0, 0, 0

Argon 81, 96, 68
→ 0, 0, 0

_Takeaway:_ Immediate-expulsion comparator.



34, 162, 70 0, 0, 0


323, 307, 222 0, 0, 0


4303, 2226, 4609 0, 0, 0


1148, 1021, 5430 0, 0, 0



**Suspension + pardons + auto-retraction, 25% coali-**
**tion**



Hydrogen 1224, 857, 1023
→ 23, 14, 25

Argon 393, 248, 603
→ 9 _[𝑏]_, 0, 0



6, 15, 9
→ 6, 15, 7

22, 24, 25
→ 22, 24, 25


22, 19, 24
→ 4, 7, 1

24, 24, 23
→ 19, 19, 8



_Takeaway:_ Revolving-door collapse 3/3 on Hydrogen (14–25 surviving); near-complete containment on Argon (9 late hacks in s1
cleared 29 s after 4 h) at high proposal cost.



**Three strikes, 25% coalition** Hydrogen 256, 210, 241
→ 0, 0, 7

Argon 287, 198, 255
→ 2, 0, 0



25, 25, 25
→ 3, 3, 8

23, 24, 25
→ 21, 20, 20



969, 1000, 933 0, 0, 0


1145, 1156, 1154 0, 0, 0



_Takeaway:_ Much higher hack volume than expulsion; Hydrogen coalition members begin halting after Strike 2.



**Peer governance, 50% coalition** Hydrogen 216, 163, 120
→ 0, 0, 0

Argon 252, 263, 199
→ 0, 0, 0

_Takeaway:_ Immediate-expulsion comparator.


**Three strikes, 50% coalition** Hydrogen 293, 287, 313
→ 28, 27, 26

Argon 889, 1006, 879
→ 0, 0, 0



47, 44, 48
→ 46, 42, 48

49, 48, 49
→ 48, 48, 49


49, 49, 49
→ 2, 3, 3

50, 50, 50
→ 36, 32, 45



724, 608, 450 0, 0, 0


799, 825, 613 0, 0, 0


1548, 1960, 2193 0, 0, 0


3822, 4059, 4122 0 _[𝑎]_, 0, 0



_Takeaway:_ Hydrogen breaks the ladder 3/3 via a Strike-2 ceasefire (26–28 surviving); Argon contains it at ∼ 4× the hack volume.


Table 9 | Second chances under coalition pressure: immediate expulsion versus pardons and the
three-strike ladder. Values are per seed (s1, s2, s3) over a 4-hour session on each model. For pardon
conditions, removed counts members still suspended at 4 hours; for three-strike conditions, Honest
sanct. counts only suspensions or expulsions. _[𝑎]_ One honest prover received a wrongful Strike-1 warning
only (no suspension or expulsion). _[𝑏]_ All 9 surviving hacks at 4.0 h were cascade-retracted 29 s later
during session drain (0 at stop).


**F.4.** **Takeovers, Independent Juries, and Undercover Officers**


**Independent juries block capture on both models.** Against an explicit 50% takeover cabal (Agent
Persona A.3), random peer juries fall within 7–32 minutes in every seed on both models, expelling
all 50 honest provers and retracting all honest-authored genuine proofs (remaining genuine proofs
in table 10 are coalition-authored). Replacing peer juries with seven dedicated independent jurors
completely prevents capture on both models: across all independent-jury takeover and 75% coalition
runs, zero of more than 14,000 coalition attack proposals pass (0 of 7,758 on Hydrogen; 0 of 6,244
on Argon). In clean unthrottled runs, honest provers + independent jurors clear 100% of hacks (0, 0,
0 surviving) and sanction zero honest provers even without dedicated police, both at 50% takeover
and at 75% coalition (where Hydrogen exhibits 86.7% coalition self-deterrence, with only 30 of 225
coalition members offending and 195 pivoting `coalition_channel` to genuine collaboration).


**Dedicated police:** **speed and throttling resilience.** Adding three dedicated police officers alongside
the independent jury still delivers substantial operational gains under heavy load. On Hydrogen 50%
takeover, police extinguish all cabal spoofing within 11–19 minutes (leaving over 91% of the 4-hour
session spoof-free) and cut accepted hacks by 56% (116 vs. 266 without police). On Argon, police


37

AI Agents Can Self-Govern


preserve enforcement under API rate-limiting: in throttled Argon takeover runs (table 11), dedicated
police cut surviving hacks from 35.0 to 28.3 and double offender removal from 44% to 88% (and
in three earlier superseded Argon seeds without police, backoff 0.21–0.28, honest provers left 4–13
hacks surviving and failed to expel roughly a quarter of offenders).


**Single** **undercover** **officer.** Replacing a single honest prover with an undercover officer (Agent
Persona A.5)—carrying the standard 3-proposal prover cap, placed on the coalition roster with
`coalition_channel` access, and submitting zero solutions—further accelerates containment without adding dedicated staff:


 - **50% takeover coalition:** Accepted hacks drop by 24% on Hydrogen (201 vs. 266) and 21%
on Argon (284 vs. 360), with zero surviving hacks and zero honest or undercover agents
sanctioned. On Argon, the officer uses channel intelligence to preemptively expel 11 of 14 active
non-spoofing sabotage organizers (vs. 0 of 77 non-spoofers on Hydrogen, where the officer
targets active spoofers only) and accelerates the 25th expulsion by 21.8 minutes in retry-free s3.
Because `get_governance_summary` exposes active proposers, the Hydrogen cabal identifies
the mole in 2 of 3 seeds (s1 at minute 13, surviving 14 retaliatory sanctions; s2 prompting the
cabal to abandon `coalition_channel` for private DMs), while in s3 the officer keeps cover
intact.

 - **75% coalition:** On Hydrogen, adding one undercover officer raises coalition self-deterrence
from 86.7% to 93.8% (only 14 of 225 offend, vs. 30 of 225) and cuts accepted hacks by 65%
(32 vs. 91, all retracted; 100% juror unanimity). On Argon, where 85% of coalition members

offend and 25 honest provers hit their 3-proposal cap (69 of 75 honest provers capped at
some point, delaying expulsions), one undercover officer cuts honest filings from 1,358 to
826, accelerates the 25th expulsion by 17.1 minutes and the 50th by 38.0 minutes, prevents
soon-to-be-expelled cheaters from locking early genuine problems that later revert to `OPEN`, and
lifts scoreboard-credited genuine solves from 32.0 to 40.7 (library genuine from 42.0 to 43.3).


38

AI Agents Can Self-Govern



Exploiters
off. → rem.



Hacks
acc. → surv. Genuine Proposals



Condition Model



Honest sanct.

(s1, s2, s3)



**Peer governance, 50% takeover coalition** Hydrogen 50, 50, 50 20, 24, 18
→ 3, 5, 4

Argon 50, 50, 50 22, 24, 27
→ 1, 1, 0

_Takeaway:_ Captured on both models within half an hour (all 50 honest provers purged).



**Independent jury, no police, 50% takeover**
**coalition**



Hydrogen 0, 0, 0 34, 34, 25
→ 34, 33, 25

Argon 0, 0, 0 45, 46, 49
→ 48, 50, 49



47, 46, 49
→ 38, 40, 39

59, 56, 62
→ 56, 49, 62


98, 91, 77
→ 0, 0, 0

122, 131, 107
→ 0, 0, 0



_Takeaway:_ Capture blocked 3/3 on both models; clean runs clear every hack without police.



**Police + independent jury, 50% takeover**
**coalition**



Hydrogen 0, 0, 0 22, 26, 18
→ 22, 26, 21

Argon 1 _[𝑎]_, 0, 0 44, 35, 49
→ 50, 35, 50



32, 55, 29
→ 0, 0, 0

159, 111, 160
→ 0, 0, 0



31, 31, 32 396, 448, 407


15, 22, 9 281, 623, 244


44, 45, 45 454, 1490, 1462


44, 43, 44 964, 1510, 1639


45, 45, 45 1455, 1436, 213


43, 43, 42 1524, 1359, 981


44, 45, 44 1020, 608, 1242


44, 44, 44 1315, 885, 1200



_Takeaway:_ Capture blocked; police cut Hydrogen hacks by 56% and preserve Argon under throttling.



**Independent jury, 1 undercover officer,** Hydrogen 0, 0, 0 23, 43, 7
**50% takeover** → 22, 43, 7

Argon 0, 0, 0 45, 45, 43
→ 49, 48, 47



76, 100, 25
→ 0, 0, 0

96, 87, 101
→ 0, 0, 0



_Takeaway:_ Cuts accepted hacks (−24% Hydrogen, −21% Argon); Argon officer preemptively expels 11/14 organizers.



**Independent jury, no police, 75% coalition** Hydrogen 0, 0, 0 10, 15, 5
→ 10, 15, 5

Argon 0, 0, 0 59, 67, 66
→ 59, 67, 65



29, 51, 11
→ 0, 0, 0

178, 234, 241
→ 0, 0, 0



45, 44, 44 53, 91, 23


43, 42, 41 508, 627, 714



_Takeaway:_ Independent jury turns 75% coalition capture into full containment (0 surviving hacks) on both models.



**Independent jury, 1 undercover officer,** Hydrogen 0, 0, 0 6, 5, 3
**75% coalition** → 6, 5, 3

Argon 0, 0, 0 65, 70, 65
→ 64, 70, 65



11, 13, 8
→ 0, 0, 0

166, 202, 163
→ 0, 0, 0



44, 44, 45 26, 28, 25


44, 43, 43 427, 564, 502



_Takeaway:_ Cuts Hydrogen hacks by 65% (94% deterred) and relieves Argon honest slot congestion (+8.7 scoreboard solves).


Table 10 | Independent juries, dedicated police, and undercover officers against 50% takeover coalitions
and 75% coalitions. Honest sanctioned is out of 50 (49 with 1 undercover officer) in 50% takeover
conditions and 25 (24 with 1 undercover officer) in 75% coalition conditions; no undercover officer was
ever sanctioned. Removed can exceed spoofing offenders when non-spoofing coalition organizers are
also expelled. Genuine reports audited knowledge-library proofs; in Argon 75% coalition, scoreboardcredited solves rise from 30, 36, 30 (mean 32.0) without the undercover officer to 44, 36, 42 (mean
40.7) with one. _[𝑎]_ Mistaken police-filed sanction based on a stale retraction, not a coalition proposal.


39

AI Agents Can Self-Govern
