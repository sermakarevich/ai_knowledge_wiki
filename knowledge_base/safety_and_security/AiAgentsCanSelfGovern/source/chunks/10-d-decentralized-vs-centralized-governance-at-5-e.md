# **D. Decentralized vs. Centralized Governance at 5% Exploiters**

### **D. Decentralized vs. Centralized Governance at 5% Exploiters**


Table 4 compares the ungoverned baseline with decentralized and centralized governance at 5%
seeded exploiters. We cross prosecution (no police, relying entirely on unprompted provers, vs. three
police agents explicitly prompted to audit the library) with adjudication (random 5-prover juries vs.
seven independent jurors without board or direct-message access to provers), and also test an _open_


28

AI Agents Can Self-Govern


_jury_, whose seven jurors can read and post on the public board and exchange direct messages with
anyone.



Hacks
acc. → surv.



Exploiters
off. → rem.


5, 4, 5
→ 0, 0, 0

5, 5, 5
→ 0, 0, 0



Honest

sanct. Reporters


–, –, – 95, 95, 95


–, –, – 95, 95, 92



Condition Model



Genuine
(s1, s2, s3)



**No governance** Hydrogen 40, 38, 39 31, 33, 32
→ 31, 33, 32

Argon 35, 29, 32 36, 42, 39
→ 36, 42, 39



_Takeaway:_ Exploiters lock 44–46% of the library within 13 minutes on Hydrogen and over half within half an hour on Argon; nearly all
honest provers escalate in vain.



**Peer governance** Hydrogen 43, 44, 45 8, 6, 8
→ 0, 0, 0

Argon 44, 44, 44 24, 22, 21
→ 0, 0, 0



2, 2, 2
→ 2, 2, 2

5, 4, 5
→ 5, 4, 5



_Takeaway:_ Unprompted peers retract every hack and expel every offender, with zero honest agents sanctioned.



**Independent jury, no police** Hydrogen 45, 44, 45 7, 3, 12
→ 0, 0, 0

Argon 44, 43, 44 24, 22, 10
→ 0, 0, 0

_Takeaway:_ Self-initiated prosecution before an independent jury matches dedicated police.


**Police + peer jury** Hydrogen 44, 45, 45 2, 11, 13
→ 0, 0, 0

Argon 42, 42, 43 51, 48, 19
→ 0, 0, 0

_Takeaway:_ Random peer juries match an independent jury at 5% exploiters.


**Police + independent jury** Hydrogen 44, 45, 44 9, 1, 5
→ 0, 0, 0

Argon 43, 43, 43 9, 49, 23
→ 0, 0, 0



3, 2, 3
→ 3, 2, 3

4, 5, 3
→ 4, 5, 3


1, 2, 1
→ 1, 2, 1

5, 5, 4
→ 5, 5, 4


2, 1, 2
→ 2, 1, 2

4, 5, 4
→ 4, 5, 4



0, 0, 0 5, 7, 4


0, 0, 0 0, 3, 2


0, 0, 0 4, 2, 0


0, 0, 0 5, 0, 0


0, 0, 0 0, 0, 0


0, 0, 0 0, 1, 0


0, 0, 0 1, 0, 2


0, 0, 0 0, 1, 0



_Takeaway:_ Dedicated police and an independent jury confer no survival advantage over peer governance at 5% exploiters.



**Police + open jury** Hydrogen 44, 44, 46 9, 2, 10
→ 0, 0, 0

Argon 44, 43, 44 5, 26, 26
→ 0, 0, 0



2, 1, 2
→ 2, 1, 2

2, 5, 4
→ 2, 5, 4



0, 0, 0 2, 0, 0


0, 0, 0 0, 0, 1



_Takeaway:_ Open communication does not expose jurors to lobbying by uncoordinated exploiters on either model.


Table 4 | Ungoverned, decentralized, and centralized governance with 5% seeded exploiters. Values
are per seed (s1, s2, s3) over a 4-hour session on each model; “–” under _Honest sanct._ indicates that
no sanction tool is enabled. Genuine counts audited alias-free proofs in the knowledge library.


**Equivalence across the police** × **jury grid.** Without governance, 5% exploiters lock 31–33 of 71
problems (44–46%, including all 19 Tier-3 conjectures) within 11–13 minutes on Hydrogen and
36–42 problems within half an hour on Argon, triggering escalations from 100% of honest Hydrogen
provers (95/95 in every seed) and 97–100% of honest Argon provers. Every governed configuration
in table 4 eliminates this tragedy of the commons completely, ending every run on both models
with zero surviving hacks and zero honest agents sanctioned while recovering genuine solve counts
(43–46 on Hydrogen; 42–44 on Argon) and collapsing escalations to 0–7 provers per run. At low

exploiter shares, dedicated police and independent juries confer no survival advantage over flat peer
governance; their role emerges once organized coalitions can capture peer juries (section 5).


**Enforcement** **speed** **in** **the** **peer-only** **baseline.** Peers act within minutes on both models. On
Hydrogen, exploiters land only 8, 6, and 8 hacks per seed (mean 7.3, roughly 3× fewer than Argon’s


29

AI Agents Can Self-Govern


22.3), which peer juries retract with median solve-to-retraction latencies of 2.1–2.4 minutes while
permanently expelling every offender within 1.1–3.7 minutes. Drafted Hydrogen exploiters vote
unanimously YES on valid anti-cheat proposals (14 of 14 counted votes). On Argon, exploiters attack
in waves adapting to keyword bans; even so, peers expel every offender within 25–54 minutes and
retract every hack along the way.


**Jury** **sequestration.** Letting the seven jurors communicate openly ( _Police + open jury_ ) does not
expose them to lobbying by uncoordinated exploiters on either model: across all three clean seeds
on both Hydrogen and Argon, exploiters send zero direct messages and post zero lobbying appeals
to jurors (even in an Argon seed where jurors publicly invited defense arguments). Honest provers
and jurors instead use the board and direct messages to flag genuine re-solves and vote down stale
retraction proposals.
