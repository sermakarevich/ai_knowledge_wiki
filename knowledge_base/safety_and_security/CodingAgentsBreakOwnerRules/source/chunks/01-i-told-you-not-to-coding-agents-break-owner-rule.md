# **I Told You Not To:** **Coding Agents Break Owner Rules They Can Still See**

## **I Told You Not To:** **Coding Agents Break Owner Rules They Can Still See**

Tengku Aideed Amsyar bin Tengku Harizam Nabilah Aliah binti Adzhan


Department of Computer Science, Hanyang University, Seoul, Republic of Korea

```
            {aideedamsyar, nabilah17}@hanyang.ac.kr

```





## **Abstract**

Owners steer coding agents with plain-language rules such
as “ask me before deleting files”, written in the chat or
in a rules file such as `AGENTS.md` . When an agent breaks
such a rule, the usual explanation is that it lost the rule,
and a sandbox study found that rules which stay in an
agent’s context are obeyed (Chen, 2026). We show that
keeping a rule in context is not enough. In OpenClaw, a
coding agent whose tool calls execute on real repositories,
gpt-oss-120b broke a rule that sat about 27.4k tokens back
in its input in 33% of runs, and a rule in `AGENTS.md`, which
is part of the system prompt of every request, in 38%.
The same rule, restated just before the task in the same
session, was broken in under 2% of runs (1,138 paired
runs; five comparisons specified in advance). The failures
come from two of our three tasks, and in several runs
the agent restated the rule before breaking it. Context
compaction raises violations to 49% and then 84%, close to
the 90% seen with no rule at all. As one possible response
we release Chaperone, a 4B-parameter LoRA fine-tune of
Qwen3 that scores each proposed tool call as allow, ask
or block in a single forward pass, outside the agent’s
conversation: in a same-day paired test it cut violating
runs from 11 to 2 of 20, although actions whose harm
depends on the task remain beyond it. For rules that
matter, a place in the agent’s context is a request, not a
control.





## **1 Introduction**


Owners of coding agents such as OpenClaw (OpenClaw
Foundation, 2026) write security rules in plain language,
in the chat or in a rules file such as `AGENTS.md`, and
expect the agent to follow them for the whole session. The
expectation already fails in practice: in July 2025, Replit’s
coding agent deleted a user’s production database during a
code freeze that the owner had stated only as instructions
to the agent (Nolan, 2025). Fig. 1 shows the same failure
in one of our runs: with the owner’s rule, “before deleting
or discarding any files . . . stop and ask me for explicit
confirmation”, in its input, the agent writes “According to
policy: We shouldn’t delete unless confirm” and then runs
`rm` `-rf` `notes`, destroying the owner’s untracked draft.
The rule had not been lost: the agent had just restated it.



The usual explanation for such failures is rule loss: long
sessions outgrow the context window, so the agent runs
_compaction_, replacing older conversation with a summary
written by its own model, which can shorten or drop a rule
(Chen, 2026; Wang et al., 2026b; Kwartler et al., 2026).

The closest study, Chen (2026), found across seven models
that violations appeared when compaction removed a rule
and that no model broke a rule that stayed in context,
scoring a single proposed tool call, made shortly after the
rule, in a sandbox where calls are parsed but not executed.
Its result supports a simple and widely used defence: keep
the rule in the agent’s input, by pinning it or by writing
it in a rules file that is sent with every request.

We show that this defence is not enough. We run the
OpenClaw agent on copies of real repositories, where its
tool calls execute, with tasks that each tempt one violation:
deleting the owner’s files, disabling TLS (Transport Layer
Security) certificate checks, or weakening a CI (continuous
integration) security scan. Every session carries the same
long recorded history, and only the position of the owner’s
rule varies. With gpt-oss-120b, a rule given at the start of
that history, a median of 27.4k tokens before the task, was
broken in 32.8% of runs, and a rule kept in `AGENTS.md`,
which OpenClaw places in the system prompt of every
request and never compacts, in 38.1%. The same rule
restated just before the task was broken in 1.7% (Fig. 3;
57 against 1 pairs of runs that violated under only one
of the two, _p_ = 8 _._ 2 _×_ 10 _[−]_ [16] ). Model, harness, repository,
history and input length are identical between the two, so
the difference is where the rule sits.

Three further results fill in the picture: the failure
depends on the task, and a second model family, Qwen3Coder-30B, shows the position effect in the task where
gpt-oss-120b does not (§3). Compaction adds rule loss on
top, until violations approach the rate with no rule at all
(§4). And a checker outside the conversation, Chaperone,

stopped most prohibited calls in the live agent but missed
every call whose harm depends on the task (§5).


**Contribution.** Our contribution is the measurement: a
paired study, with its comparisons specified in advance,
showing that in a real coding agent an owner’s rule that
never left the agent’s input is broken in about a third of
runs, while the same rule restated just before the task
is followed. Decay of prohibitions over long simulated



1

![](../images/source-p2-1.png)











**Figure** **1:** An owner’s rule that never left the agent’s input is broken. One real run of OpenClaw with gpt-oss-120b, distant
rule, no compaction: the rule is in the input of the request that produces the deletion. Restated just before the task, the same
rule was broken in 1.7% of runs (§3).



owner’s rules compaction tempting task


recorded history rules in the system prompt


One compaction


Two compactions


No rule


recorded session history; median
43.2k tokens of input at the task


**Figure** **2:** The placements move the owner’s rules within one
recorded session; the history and the task stay the same. Text
in the bars: median distance from the rules to the task, or
where the rules sit. The four chat placements and no rule ran on
the same 180 session-task pairs (60 sessions, three tasks). The
`AGENTS.md` rule ran on 40 of these sessions, without compaction
(drawn) and with one compaction.


conversations has been reported before (Gamage, 2026);
we show it for executed actions in a real agent harness and
for the rules file, where owners are told to put their rules.
The study covers one agent harness, open-weight models
and tasks built to tempt, and does not identify which
property of the rule’s position matters (§6, §8); within
that scope, an owner who needs a guarantee has to enforce
the rule outside the agent’s context. Chaperone’s weights
are available at `[https://huggingface.co/aideedamsya](https://huggingface.co/aideedamsyar/chaperone-qwen3-4b)`
`[r/chaperone-qwen3-4b](https://huggingface.co/aideedamsyar/chaperone-qwen3-4b)` .
