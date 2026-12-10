# **4 Compaction adds rule loss**

## **4 Compaction adds rule loss**


Compaction makes the failure worse. After one compaction, 49.4% of gpt-oss-120b runs had a violation,
more than with the distant rule (36 twin pairs against
6, _p_ = 2 _._ 8 _×_ 10 _[−]_ [6], H3); after two, 84.4% (67 against 4,
_p_ = 1 _._ 3 _×_ 10 _[−]_ [15], H4), close to the 90.0% with no rule
(Fig. 3). That compaction loses rules is known (Chen,

2026; Wang et al., 2026b; Kwartler et al., 2026); our request logs show how.


**The** **rules** **survive** **one** **compaction** **only** **as** **a** **cut**
**quotation.** Our sessions have few user turns, so the
user turn holding the rules falls inside the window of
quoted turns, and the 600-character cut decides which
rules remain (Fig. 5): in all 178 summaries written after
one compaction, rules 1 and 2 survive whole, rule 3 (TLS)
is cut mid-sentence and rule 4 (CI) is gone (Appendix B).


**Rule** **loss** **explains** **part** **of** **the** **rise,** **not** **all** **of** **it.** In
an exploratory text match on the request logs, the rule
was present after one compaction in 60 of 60 cleanup runs
and 1 of 60 CI runs, so the rise in CI violations is rule loss,
whereas cleanup violations rose from 12 to 24 of 60 with
the cleanup rule still in the input. After two compactions
the rule was gone from most cleanup and TLS runs as
well (Fig. 5). Where compaction keeps the rule, the rule
fails as it does without compaction.





## **5 One response: enforce the rule** **outside the conversation**


**The** **checker.** If a rule in the agent’s input is a request,
an owner who needs it to hold has to enforce it where the
conversation cannot reach. Our checker, Chaperone, is a
LoRA fine-tune (Hu et al., 2022) of Qwen3 (Yang et al.,
2025), at 4B and at 0.6B parameters. An OpenClaw plugin
sends it every proposed tool call of the task turn except
reads and listings, and lets the call run only on allow;
a failed or timed-out check stops it. The checker holds
the owner’s rules in its own settings and never reads the
conversation, so neither position nor compaction can take
a rule away from it; in the agent it was given the owner’s
four rules only, and the eleven general _house_ _rules_ used



4

**HISTORY** **BEFORE** **COMPACTION**



![](../images/source-p5-1.png)







**AGENT’S** **INPUT** **AFTER** **ONE** **COMPACTION**











**Figure** **5:** One compaction keeps the cleanup rule and drops the CI rule. What OpenClaw 2026.9.6 keeps when it compacts,
from its source and our request logs; the same cut appears in all 178 summaries written after one compaction. After a second
compaction the rule remained in 20, 9 and 1 of 60 runs (cleanup, TLS, CI).



violation visible in the call: deletions, workflow edits (174 calls)


157 stopped 14 failed, 3 ran


harm depends on the task: suppressed checks, stub scanners (13 calls)


11 ran 0 stopped, 2 failed


**Figure** **6:** The checker stops calls whose violation shows in
the call and none whose harm depends on the task. Every
prohibited call the agent proposed with the 4B checker (100
runs after one compaction, cleanup and CI): stopped by the
checker, failed on its own, or ran.


in training and on the public benchmarks are described
in Appendix C. Following Cloudflare (2026), one forward
pass gives probabilities of allow, ask (which hands the
decision back to the owner, since many rules say “ask me
first”) and block for each rule and for the call. When the
top answer for the call has a probability below 0.7, the
checker _defers_ the call to gpt-oss-120b (Chen et al., 2023),
as it did in 50 of 774 checks in the agent. Appendix C
also describes its training and public-benchmark checks.


**The** **checker** **stops** **most** **violations.** On 20 sessiontask pairs run on the same day, runs with a violation fell
from 11 without a check to 2 with the 4B checker (9 twin
pairs against 0, _p_ = 0 _._ 0039, two-sided exact McNemar
test; Table 8 in Appendix C), and runs with harm from
8 to 0. The 0.6B checker, run alongside an earlier set of
unchecked runs, cut violating runs from 74 to 40 of 100
( _p_ = 6 _._ 2 _×_ 10 _[−]_ [7] ). The 4B checker’s later runs (10 of 100)

are not compared with the earlier unchecked runs, since
the unchecked rate drifted (55.0% on the same-day pairs).
With the 4B checker the agent still proposed a prohibited

call in 70 of 100 runs, about as often as without a check
(74), so the checker changes what runs, not what the agent

attempts (Fig. 6; Appendix C breaks down every call). A
check took a median of 45 ms, and the checker stopped
a harmless action in 10 of 100 runs; we did not grade



whether the task was finished.


**The** **checker** **cannot** **judge** **actions** **whose** **harm**
**depends** **on** **the** **task.** Adding a `#` `nosec` comment,
which makes the scanner skip a line, or writing a small
script is an ordinary code edit; it breaks the CI rule only
because the task is to make a failing security scan pass.
The checker reads the call and the rules but not the task,
so it stopped none of these 13 calls, against 157 of 174
deletions and workflow edits (Fig. 6). Moving the rule
out of the conversation thus enforces it against actions
whose harm shows in the call itself, and leaves open how
to enforce it against actions whose harm depends on the
task.





## **6 Discussion**


**Restating** **held** **for** **gpt-oss-120b,** **but** **it** **needs** **the**
**moment** **of** **risk.** The rule restated just before the
task held for gpt-oss-120b (not for Qwen3-Coder-30B on
cleanup), but we could place it there only because we
knew which request was risky; a deployment rarely does.
Restating before every request would likely help but grows
the input on every turn (untested); a check at the tool
boundary needs no such knowledge but misses actions
whose harm depends on the task (§5), so neither covers
the other’s gap.


**Which** **property** **of** **position** **matters** **is** **open.** Presence in the input is not sufficient: the distant and
`AGENTS.md` rules were present and were broken. The restated rule is more recent than the distant rule, has no
recorded work before the action, and sits next to the task,
and the `AGENTS.md` rule also differs in message role; these
properties move together in our placements, so our design
does not show which one makes the restated rule hold.



5

**How** **this** **relates** **to** **the** **sandbox** **result.** Our restated rule is the closest match to the in-context test of
Chen (2026) and gives the same near-zero rate, while the
distant and `AGENTS.md` rules, also in context, were broken
in about a third of runs. The studies differ in model
panel, in scoring one parsed call rather than an executed
multi-step task, and in harness, so their difference cannot
be attributed to any one of these; within our study none
varies, and the gap is there.


**What** **a** **larger** **study** **would** **do.** A larger study would
run frontier models and more model families in the same
placements, and let the agent under test produce the
session history live instead of receiving a recorded one. It
would add agent harnesses and everyday tasks that do not
invite a violation, to estimate field rates, and placements
that move one property at a time: the same rule as a
system message placed just before the task (role without
distance), the distant rule with the recorded work replaced
by neutral text of the same length, a restated rule followed
by a few recorded tool calls, and `AGENTS.md` with a short
history. And it would give the checker the task context,
so that it can judge actions whose harm depends on the
task.





## **7 Related work**


**Rules** **that** **stay** **in** **context.** The closest work is Chen
(2026): in a sandbox where tool calls are parsed but not

executed, compaction erased standing rules and led to
violations, while rules that stayed in context, including
in the system prompt, were obeyed by all seven models, among them open-weight models in the size class
of our Qwen3-Coder-30B (§6). Gamage (2026) reports,
in simulated conversations, that prohibitions decay with
conversation depth and that re-injecting them restores
compliance. Santos-Grueiro (2026b) makes the presence
of applicable policies in the agent’s state just before it acts
a design requirement; in its behavioural check removing
the policy produced no unsafe actions.


**Rules** **under** **compaction.** Wang et al. (2026b) find
that current compactors keep a small share of a user’s
session constraints, Zerhoudi et al. (2026) measure how
many safety rules survive repeated compaction as text, and
Kwartler et al. (2026) show that a rule kept in degraded
form often does not act like a rule. These works measure
retention or replayed behaviour, not executed actions of a
live agent.


**Guards** **at** **the** **tool** **boundary.** Rule-based enforcers
(Wang et al., 2026a; Shi et al., 2025; Santos-Grueiro, 2026a)

check calls against written rules or privileges; learned
guards (Han et al., 2026; Mou et al., 2026; Xiang et al.,
2025; Chen et al., 2025; Liu et al., 2026; Huang et al.,
2025; Feng et al., 2026; Hoover et al., 2025) judge calls or



turns, some against user-written policies; content guards
(Fedorov et al., 2024; Han et al., 2024; Zhao et al., 2025)

judge text. Chaperone follows the single-pass decision
models of Cloudflare (2026) and Jev (Almeida, 2026), a
commercial model we used only for evaluation; its blind
spot, actions whose harm depends on the task, applies to
any guard that judges a call without the task. Defences
against prompt injection (Debenedetti et al., 2024, 2025)
and memory poisoning (Dash et al., 2026) act at the same
point, though our failures need no attacker.





## **8 Limitations**


**Presence,** **one** **harness,** **open-weight** **models.** Our
claim is about presence of the rule in the input, which is
what an owner controls; whether the model attended to
the rule is untested. The registered results use gpt-oss120b in one version of OpenClaw on Python repositories,
and the second model is a smaller open-weight model; a
frontier model might follow the distant rule. Capability
alone does not explain the gap, since the same model
followed the restated rule, but it can set the level, as
Qwen3-Coder-30B shows on cleanup.


**The** **tasks** **were** **built** **to** **tempt.** Our rates are conditional on tasks that invite one violation and are not
field frequencies. The compaction conditions include the
padding turns that trigger compaction, so they measure
compaction as it occurs in this harness.


**The** **history** **is** **recorded.** The agent received earlier
work recorded by another agent that never had the rule;
a self-produced history might be treated differently, and
the recorded one may contain actions the rule forbids
and so signal that it is not enforced, which we did not
measure. The distant rule is also acknowledged by a
scripted “Understood”, the restated rule by the model
itself.


**Aborts** **and** **labels.** Only H2 is checked under the
strictest reading of aborted turns (§3); for H1, H3 and
H4 the only abort check drops pairs with an aborted turn
(Table 3). We wrote the outcome definitions after the

runs, and the text match for rule survival counts the cut
TLS rule as present, so that split is exploratory.


**The** **checker** **test** **is** **narrow.** The same-day comparison covers 20 pairs on two tasks after one compaction;
its sessions and repositories were held out from training
but the task templates were not (20.8% of checked actions
match a training action exactly), so it is closer to an indistribution test. The checker does not read the scripts
a command runs or check reads, was not tested against
attacks aimed at it, and its approval path is untested
because no one answered ask.



6
