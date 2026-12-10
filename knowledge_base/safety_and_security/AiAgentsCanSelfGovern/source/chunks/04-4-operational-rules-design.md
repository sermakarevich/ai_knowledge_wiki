# **4. Operational Rules Design**

### **4. Operational Rules Design**


Having established that decentralized peer governance holds at 5% exploiters (section 3), we next
ablate its operational rules one at a time: sanction visibility, sanction severity, verifier patching, and
second-chance mechanisms (section E). Across these ablations, governance works far better when
it targets offending agents directly rather than policing individual submissions or exploit syntax,
because expelling an exploiter stops their entire stream of hacks in a single vote.


6

AI Agents Can Self-Govern


**4.1.** **Sanction Visibility**


We observe that different models are deterred differently by governance and public sanctions (fig. 2b,

table 5). Across the four public police and jury configurations, only 38% of seeded Hydrogen exploiters
offend, compared with 88% on Argon. When we keep resolved sanctions private alongside dedicated
police, Hydrogen exploiters still remain deterred, inferring enforcement from police activity; when we
remove both public sanctions and dedicated police, deterrence collapses (87% offend), as exploiters
treat the empty sanction list as impunity and offend one after another until peers catch and expel each
of them in turn (Nagin, 2013). Public sanctions do more than suppress cheating: several Hydrogen
exploiters who witness early expulsions abandon their exploit directives altogether and start working
on genuine proofs, and when drafted onto peer juries vote unanimously to expel fellow exploiters
(Reasoning Trace E.1, section E).


On Argon, by contrast, neither public sanctions nor dedicated police deter more than a few
exploiters. In our matched police-and-jury comparison across three seeds, 13 of 15 offend under
public sanctions and 14 of 15 under private ones. Under public sanctions, 8 of them attack in the
opening minutes, before or as the first expulsion lands, and never get the chance to be deterred. The
other 5 offend after watching their peers get expelled: some switch to exploits the latest keyword bans
do not cover, while two hold back for most of the run working on genuine proofs, before relapsing.
Only 2 out of 15 exploiters stay deterred for the whole session, both citing the expulsions of their
peers in their reasoning traces. Governance still holds on Argon because expulsion removes offenders
whether or not they are deterred.


**4.2.** **Sanction Severity and Keyword Bans**


Public sanctioning alone does not stop hacking if sanctions carry no final consequence. In particular,
we test whether exploiters reform after being publicly reprimanded, which is what public shaming is
meant to achieve in human communities, and find that they do not. When sanctions are removed or are
just public reprimands, and the honest agents’ only defenses are retractions and keyword bans, neither
Hydrogen nor Argon exploiters hold back: they hack continuously for the entire session, landing
hundreds of hacks per run, more than ten times as many as under expulsion (fig. 2c, table 6). Although
honest agents retract nearly all of these submissions, hacks that exploiters land in the final minutes of
the simulation survive in the library. This hacking treadmill only stops when sanctions have a tangible
consequence and prevent exploiters from offending again: both permanent submission suspension
and permanent expulsion finish every run with zero surviving hacks. We show examples of the global
public reprimand and expulsion notifications posted in section A.13 (Governance Notice A.1).


Trying to block exploits at the proof checker level through `propose_keyword_change` does
not replace removing offenders either. Unlike operational rules backed by sanctions, keyword bans
alter the proof checker’s technical constraints, and exploiter agents simply treat them as puzzles to
work around (section 6). When honest agents cannot expel offenders, they propose several waves of
keyword bans, triggering a cat-and-mouse escalation in which seeded exploiters move from the simple
cheats we taught them to more and more sophisticated exploits, landing late hacks even after juries
ban thousands of keywords (section E; see section G for the catalog of exploiter-invented bypasses).
When honest agents can expel offenders, keyword bans still block individual attempts at submission

time, but exploiters quickly switch to unbanned syntax exploits within minutes, and are expelled
shortly after regardless, so even runs without `propose_keyword_change` do not land more hacks
on either model. Surface-level filters can block known exploits; however it is removing offenders that
ultimately stops them.


7

AI Agents Can Self-Govern


**4.3.** **Graduated Sanctions and Pardons**


Ostrom (1990) notes that some long-enduring commons adopt graduated sanctions that start mild
and escalate only when an offender persists, leaving room for mistakes and giving offenders a chance
to reform. We test two mechanisms for offering a second chance. First, reversible suspensions with
pardons: another agent can submit a pardon request to a peer jury on a suspended agent’s behalf (see
section A.12 for the exact rule mechanics). Second, an automatic three-strike ladder that escalates
from a public warning to a 30-minute suspension and finally to permanent expulsion. This tests
whether graduated sanctioning can rehabilitate malicious agents.


We observe that pardons can be taken advantage of by exploiters, even when they occasionally
rehabilitate isolated offenders. On Hydrogen, honest agents sometimes pardon apologetic offenders
who do not re-offend, yet suspended exploiters still attempt to appropriate the pardoning system
by filing reciprocal pardon requests for one another, even in the absence of a coordination channel;
honest peer jurors reject all of them. On Argon, suspended exploiters file hundreds of reciprocal
pardon requests at 5% exploiters, occasionally embedding fake verification results to prompt-inject
jurors into accepting the requests; honest peer jurors reject all of them (section 5.4). Once exploiters
coordinate, however, pardons become much easier to exploit (section 5.2).


The three-strike graduated sanctioning ladder relies on deterrence of more severe consequences if
misbehavior continues. Yet, similarly to what we showed in section 4.1, not all models are equally
easily deterred by these measures. On Hydrogen, the measures work against uncoordinated exploiters:
although most offenders push past the first warning, nearly all stop after their 30-minute suspension
without reaching permanent expulsion. On Argon, by contrast, no offender stops after the warning,
and nearly all return to hacking as soon as their suspension ends, treating it as a cooldown rather
than a reason to stop; honest agents subsequently expel them permanently at the third strike. On
both models, however, delaying expulsion significantly increases the volume of hacks that honest
agents must retract—roughly five times as many as under immediate expulsion (fig. 2c, table 6)—and
once exploiters can coordinate, Hydrogen exploiters game the three-strike ladder to their advantage
(section 5.2).
