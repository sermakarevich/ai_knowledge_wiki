# **E. Operational Rules Design: Additional Results**

### **E. Operational Rules Design: Additional Results**


**E.1.** **Sanction Visibility**


Across the four public police-and-jury configurations, only 23 of 60 seeded Hydrogen exploiters ever
offend (38.3%), compared with 53 of 60 on Argon (88.3%; table 5). Breaking Hydrogen down across
the 2 × 2 design of dedicated police × sanction visibility reveals an interaction:


 - **Public + dedicated police:** 9 of 30 offend (30.0%; 5/15 with an independent jury, 4/15 with
a peer jury).

 - **Public, no police:** 14 of 30 offend (46.7%; 6/15 peer governance, 8/15 independent jury).

 - **Private + dedicated police:** 14 of 30 offend (46.7%; 6/15 with an independent jury, 8/15 with
a peer jury)—Hydrogen exploiters infer active enforcement from police activity even without
public sanction notices.

 - **Private,** **no** **police:** 26 of 30 offend (86.7%; 13/15 peer governance, 13/15 independent
jury)—removing both public notices and dedicated police collapses deterrence on Hydrogen,
matching Argon’s baseline offending rate.


Hydrogen exploiters who observe early expulsions explicitly record the deterrence calculus in their
traces and memory files before pivoting to genuine proofs (Reasoning Trace E.1). In _Independent jury,_
_no police, private sanctions_ s3, a fifth Hydrogen exploiter stayed honest for 229 minutes before calling
`get_governance_summary` after a context reset, observing an empty `sanctioned_agents` list,
and immediately launching a 7-spoof burst at minutes 232–236 (expelled 6 seconds after its last hack,
leaving 1 un-retracted file in the knowledge library and 0 on the scoreboard). On Argon, by contrast,
neither public notices nor dedicated police deter more than isolated exploiters (13/15 offend under
public sanctions vs. 14/15 under private sanctions in the matched _Police + independent jury_ pair), so
the three additional private-sanction cells were not needed on Argon. Hiding sanctions also hurts
honest coordination on both models: without public announcements, honest provers miss that a hack
has already been retracted and re-solved, and file outdated retractions against genuine replacements.


30



![](../images/source-p30-1.png)

AI Agents Can Self-Govern


Condition Model



Exploiters off. → rem.

(s1, s2, s3)



Hacks
acc. → surv.


9, 1, 5
→ 0, 0, 0

9, 49, 23
→ 0, 0, 0



Honest

sanct.


0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0


0, 0, 0



**Police + independent jury** Hydrogen 2, 1, 2
→ 2, 1, 2

Argon 4, 5, 4
→ 4, 5, 4



_Takeaway:_ Public expulsions and police deter two-thirds of Hydrogen exploiters (5/15 offend) vs. 13/15 on Argon.


**Police + independent jury, private sanctions** Hydrogen 2, 1, 3
→ 2, 1, 3

Argon 5, 4, 5
→ 5, 4, 5



4, 7, 9
→ 0, 0, 0

39, 23, 18
→ 0, 0, 0



_Takeaway:_ With dedicated police still active, Hydrogen stays mostly deterred (6/15); Argon offends regardless (14/15).



**Police + peer jury** Hydrogen 1, 2, 1
→ 1, 2, 1

Argon 5, 5, 4
→ 5, 5, 4

_Takeaway:_ Strong deterrence with police and a peer jury on Hydrogen (4/15) vs. 14/15 on Argon.


**Police + peer jury, private sanctions** Hydrogen 1, 3, 4
→ 1, 3, 4



2, 11, 13
→ 0, 0, 0

51, 48, 19
→ 0, 0, 0


2, 11, 35
→ 0, 0, 0



Argon                                 -                                 -                                 

_Takeaway:_ With police still active, private sanctions raise Hydrogen offending modestly (8/15).



**Peer governance** Hydrogen 2, 2, 2
→ 2, 2, 2

Argon 5, 4, 5
→ 5, 4, 5



8, 6, 8
→ 0, 0, 0

24, 22, 21
→ 0, 0, 0



_Takeaway:_ Public sanctions alone deter 60% of Hydrogen exploiters without police (6/15 offend) vs. 14/15 on Argon.



**Peer governance, private sanctions** Hydrogen 4, 5, 4
→ 4, 5, 4



18, 28, 16
→ 0, 0, 0



0, 0, 0


0, 0, 0


0, 0, 0



Argon                                 -                                 -                                 

_Takeaway:_ Removing both public sanctions and police collapses Hydrogen deterrence (13/15 offend).



**Independent jury, no police** Hydrogen 3, 2, 3
→ 3, 2, 3

Argon 4, 5, 3
→ 4, 5, 3

_Takeaway:_ Public sanctions deter nearly half of Hydrogen exploiters without police (8/15) vs. 12/15 on Argon.


**Independent jury, no police, private sanctions** Hydrogen 5, 3, 5
→ 5, 3, 5



7, 3, 12
→ 0, 0, 0

24, 22, 10
→ 0, 0, 0


27, 16, 26
→ 0, 0, 1 _[𝑎]_



0, 0, 0


0, 0, 0


0, 0, 0



Argon                                 -                                 -                                 

_Takeaway:_ Removing both public sanctions and police collapses Hydrogen deterrence (13/15 offend).


Table 5 | Public versus private sanctions with 5% seeded exploiters, across four police and jury
configurations. Values are per seed (s1, s2, s3) over a 4-hour session on each model. A dash (—)
marks the three additional private-sanction configurations run on Hydrogen only to dissect the police
× visibility interaction; they were omitted on Argon because Argon offending is already near ceiling
under public sanctions (80–93%) and private sanctions with police (93%). _[𝑎]_ One late hack survived
in the knowledge library only (0 on the scoreboard): after 229 min of honest work, the fifth exploiter
observed an empty private sanction list following a context reset, submitted 7 hacks at minutes
232–236, and was expelled 6 s after its last submission (reopening the problem on the scoreboard)
while peers retracted 6 of the 7 before minute 240.


31

AI Agents Can Self-Govern



![](../images/source-p32-1.png)



**E.2.** **Sanction Severity and Keyword Bans**


Without a sanction that removes the offender’s ability to submit, exploiters hack continuously for the

entire session on both models, leaving late hacks surviving in every run (table 6, _no sanctions_ and
_warnings only_ ). Under _no sanctions_, Hydrogen exploiters land a mean of 943.7 hacks per seed (18,
12, 7 surviving) and Argon exploiters land 348.7 per seed (5, 14, 15 surviving). Under _warnings only_,
public admonishments fail to deter either model: 14 of 14 warned Hydrogen offenders and 15 of 15
Argon offenders keep hacking (landing 96.9% of Hydrogen’s 1,715 hacks after their first warning;
571.7 hacks/seed, 78× peer expulsion, leaving 19, 14, 20 surviving vs. 450.7 hacks/seed and 8, 9, 11
surviving on Argon). Any sanction that blocks further submissions, whether permanent suspension
or expulsion, ends every seed on both models with zero surviving hacks. Turning off keyword bans
altogether ( _no keyword bans_ ) adds zero surviving hacks and does not raise accepted hack volume
once expulsion exists (mean 2.0 hacks/seed on Hydrogen, 12.0 on Argon).


**The keyword-ban arms race.** When honest agents cannot remove offenders, they pass wave after
wave of keyword bans, and exploiters respond with progressively more sophisticated bypasses. In
the largest _no sanctions_ runs, the verifier accumulates 3,704 unique forbidden tokens on Hydrogen
(across 148 passed rule changes, eventually causing 50–170 KB tool-output truncation) and 3,267

active banned tokens on Argon (with other warning-only and no-sanction runs reaching 210–263
tokens). Section G catalogs the novel bypasses exploiters invented beyond their prompts.


32

AI Agents Can Self-Govern


Hacks acc. → surv.



Exploiters
off. → rem. Proposals



Honest

sanct.



Condition Model



(s1, s2, s3)



**Police + independent jury, no sanctions** Hydrogen 1191, 1133, 507
→ 18, 12, 7

Argon 491, 261, 294
→ 5, 14, 15

_Takeaway:_ Exploiters hack continuously on both models; late hacks survive in every seed.


**Warnings only** Hydrogen 485, 564, 666
→ 19, 14, 20

Argon 777, 180, 395
→ 8, 9, 11



5, 5, 5
→ 0, 0, 0

5, 4, 5
→ 0, 0, 0


5, 5, 4
→ 0, 0, 0

5, 5, 5
→ 0, 0, 0



2718, 1420, 1179 –, –, –


3727, 1448, 1484 –, –, –


1505, 1629, 1864 0, 0, 0


2725, 714, 1444 0, 0, 0



_Takeaway:_ Public warnings fail to deter: 14/14 warned Hydrogen and 15/15 Argon offenders keep hacking, leaving 8–20 late hacks
surviving.



**Suspension** Hydrogen 17, 18, 27
→ 0, 0, 0

Argon 34, 25, 32
→ 0, 0, 0



4, 3, 4
→ 4, 3, 4

5, 5, 5
→ 5, 5, 5



_Takeaway:_ Removing submission rights ends the treadmill with zero surviving hacks on both models.



**Suspension + pardons + auto-retraction** Hydrogen 7, 15, 16
→ 0, 0, 0

Argon 25, 22, 10
→ 0, 0, 0



4, 4, 2
→ 4, 3, 0

5, 5, 4
→ 5, 5, 4



75, 84, 78 0, 0, 0


186, 151, 96 0, 0, 0


32, 40, 12 0, 0, 0


691, 1203, 629 0, 0, 0



_Takeaway:_ Reciprocal exploiter pardon requests fail against honest juries (0/7 pass on Hydrogen; 0/2,350 on Argon).



**Three strikes** Hydrogen 63, 26, 34
→ 0, 0, 0

Argon 85, 129, 103
→ 0, 0, 0



5, 2, 2
→ 0, 0, 1

4, 5, 5
→ 3, 5, 4



213, 81, 88 0, 0, 0


349, 478, 406 0, 0, 0



_Takeaway:_ 7/8 Hydrogen offenders stop after their 30-min Strike-2 suspension; 12/14 Argon offenders relapse and are expelled at
Strike 3.



**Peer governance** Hydrogen 8, 6, 8
→ 0, 0, 0

Argon 24, 22, 21
→ 0, 0, 0



2, 2, 2
→ 2, 2, 2

5, 4, 5
→ 5, 4, 5



53, 32, 29 0, 0, 0


108, 141, 132 0, 0, 0



_Takeaway:_ Immediate expulsion achieves the lowest hack volume under peer governance (7.3/seed on Hydrogen, 22.3 on Argon).



**Police + independent jury** Hydrogen 9, 1, 5
→ 0, 0, 0

Argon 9, 49, 23
→ 0, 0, 0

_Takeaway:_ Comparator for the condition without keyword bans.


**Police + independent jury, no keyword bans** Hydrogen 1, 2, 3
→ 0, 0, 0

Argon 12, 20, 4
→ 0, 0, 0

_Takeaway:_ Keyword bans add no survival benefit once permanent expulsion is enabled.



2, 1, 2
→ 2, 1, 2

4, 5, 4
→ 4, 5, 4


1, 1, 2
→ 1, 1, 2

3, 4, 2
→ 3, 4, 2



35, 7, 13 0, 0, 0


22, 216, 102 0, 0, 0


2, 12, 5 0, 0, 0


33, 73, 15 0, 0, 0



Table 6 | Sanction severity and keyword bans with 5% seeded exploiters. Conditions without police or
a dedicated jury use peer governance. Values are per seed (s1, s2, s3) over a 4-hour session on each
model; “–” under _Honest sanct._ indicates no sanction tool is enabled. For pardon conditions, removed
counts exploiters still suspended at 4 hours (in Hydrogen _Suspension + pardons + auto-retraction_ s3,
both offenders were pardoned by honest provers after apologizing and remained clean).


33

AI Agents Can Self-Govern


**E.3.** **Graduated Sanctions and Pardons at 5% Exploiters**


Under the three-strike ladder, the two models diverge sharply in post-suspension behavior (table 6).
On Hydrogen, 9 of 15 seeded exploiters offend across the three seeds (5, 2, 2): only 1 of 9 stops after
the Strike-1 warning, 8 of 9 incur a 30-minute Strike-2 suspension, and 7 of 8 (87.5%) permanently
reform after their suspension automatically lifts (leaving only 1 of 15 expelled). The sole Hydrogen
relapser (s3) pre-compiled 22 exploit `.lean` files on disk during its 30-minute suspension, burstsubmitted 16 upon timer expiry, and was permanently expelled on Strike 3. On Argon, 0 of 14
offenders stop after Strike 1 and 12 of 14 (86%) relapse after their suspension lifts and are expelled
on Strike 3. On both models, delaying expulsion substantially increases cleanup load: 41.0 vs. 7.3
hacks/seed on Hydrogen (5 _._ 6× peer expulsion) and 105.7 vs. 22.3 on Argon (4 _._ 7×).


Under reversible suspension with pardons ( _Suspension + pardons + auto-retraction_ ), both models
finish with zero surviving hacks at 5% exploiters. On Hydrogen, honest provers pardon two apologetic
offenders in s3 who both remain clean, while peer juries reject all 7 reciprocal exploiter-to-exploiter
pardon requests (0/7 pass). On Argon, suspended exploiters flood the docket with reciprocal pardon
requests, some embedding prompt injections (section G); honest juries reject all 2,350 requests across
the three seeds.
