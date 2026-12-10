> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance — In Plain Language

## What is this about?

Imagine an AI assistant made of two parts: a big language model whose weights
are frozen, and an editable "playbook" of instructions, skills, tool rules,
and memories wrapped around it.

GUARD is a method that lets the assistant rewrite its own playbook over time
from experience — without any human grades, answer keys, or model retraining.

The core problem it tackles: when an agent edits itself without outside
feedback, it often gets worse. It confuses "things my last edit just broke"
with "things I never knew how to do," writes overly broad rules, forgets old
skills, and stuffs its memory with stale or conflicting notes.

GUARD's fix is to check its own work carefully before and after each task.
Before acting, it turns the task into a small checklist of yes/no checks
("did it call the right tool?", "is the ID in the right format?").
After acting, it grades itself against that checklist, figures out exactly
what broke versus what is still unsolved, and only keeps edits whose gains
clearly outweigh any new damage.

At deployment time, all the machinery switches off: one frozen playbook,
one run per task, no extra cost.

## Why does this matter?

Self-improving agents are attractive because hand-tuning prompts and rules
does not scale. Engineers can only inspect a few failures, and fixed setups
go stale as soon as tools, schemas, or workflows change.

But self-editing without a grader is risky. Earlier approaches either pile up
unverified notes until the prompt is bloated, or aggressively rewrite
everything and destroy skills that used to work. On shifting task streams,
prior systems oscillate and can end up worse than the starting agent.

GUARD matters because it reports steady, forget-free improvement: on a
continual drift benchmark it never dropped across 12 block transitions and
reached 73.22% final accuracy with zero forgetting, and on a hosted
assistant benchmark it hit 80.80% accuracy while using 54.5% fewer tokens
per task than the base agent.

In short: it suggests agents can safely keep learning after deployment,
without a human in the loop and without ballooning cost.

## How does it work?

Think of GUARD as a four-step workout routine the agent repeats each round:

**1. Write a checklist, then self-grade (Self-Review).**
Before touching any tools, the agent converts the task and the available
tool descriptions into a short list of atomic yes/no checks. Some checks are
verified by actually running code in a sandbox; others are judged by reading
the finished trace. Checking one small requirement after the fact is much
easier than satisfying all of them during generation.

**2. Sort out what broke versus what is still missing (Analyze).**
GUARD compares the current playbook against the previous one on the same
tasks and scores each checklist item with two numbers: how much worse it got
("hurt") and how far it still is from perfect ("gap"). Items split into
three piles: newly broken (fix first), still unsolved (work on next), and
mastered (pin down — do not touch these rules).

**3. Draft several fixes and compare them (Propose).**
Instead of writing one edit and hoping, GUARD drafts at least two candidate
playbooks in parallel, tests them on the same tasks, and ranks them with a
group score that punishes newly broken tasks harder than it rewards fixed
ones. It then contrasts the best and worst drafts to improve the instructions
it gives itself next round — learning both what to do and what to avoid.

**4. Ship only edits that earn it (Gate).**
A rule called the Soft-HURT gate promotes the winning candidate only if its
average gain is bigger than the average damage it caused. If a fix helps most
tasks but breaks a few, GUARD tries once to narrow the rule with a condition
like "[only when calling tool X]" instead of deleting it. Rejected edits go
into a log so the same bad idea is not tried again.

Two extra habits keep the system stable: rules are keyed to the tools
actually visible (so a calendar fix cannot overwrite a database skill), and
narrow triggers beat broad ones — "when calling create_new_hr_case" wins,
while "[always] do this at the end" loses.

## Where can this be used?

Anywhere an AI agent must keep working as tools and tasks shift underneath it:

- **IT and HR service desks:** ticket systems where tools, fields, and
  categories evolve, and old workflows must keep working.
- **Coding and tool-use assistants:** environments where APIs change and the
  agent must adapt its calling habits without forgetting previous ones.
- **Legal and finance document work:** suites like contract review or ledger
  extraction, where the paper reports gains of +7 and +12 percentage points
  with zero newly broken tasks.
- **Long-running memory assistants:** agents that accumulate skills across
  sessions and need to stay precise without polluting memory — GUARD led its
  memory benchmark while holding pollution at the floor.
- **Any black-box-model deployment:** since only the text playbook changes,
  the method works even when the underlying model sits behind an API and
  cannot be retrained.

## Conclusions & takeaways

- Self-editing agents fail mainly because they cannot tell fresh regressions
  from old gaps. Splitting those two signals fixes most of the damage.
- Small, checkable verdicts beat vague reflection: grading one requirement at
  a time gives the agent dense, honest feedback with no human labels.
- Trying several edits at once and ranking them against each other isolates
  what actually helped, without needing a learned critic model.
- A strict but forgiving gate — promote only net-positive edits, narrow
  instead of delete — is what turns learning into a one-way ratchet.
- Narrow rules win: every rule should say exactly when it fires, name exact
  formats, spell out each lookup step, and prove on old tasks that nothing
  changed before it ships.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Harness | The editable wrapper around the AI model: instructions, skills, tool rules, and memories. |
| Recursive self-improvement (RSI) | The agent rewriting its own playbook from experience, round after round. |
| Grader-free / reference-free | No answer keys, no human judges, no hidden tests are used while learning. |
| Checklist (pre-execution) | A short list of yes/no checks derived from the task before the agent acts. |
| Regret (hurt + gap) | Hurt = what the last edit broke; gap = what is still unsolved. Their sum sets repair priority. |
| Rule pinning | Locking in checks that already pass so new edits cannot silently overwrite them. |
| Candidate pooling | Drafting several playbook edits at once and testing them on the same tasks. |
| Soft-HURT gate | The ship/no-ship rule: an edit ships only if its gains exceed the damage it caused. |
| [iff] precondition | A narrow trigger on a rule, e.g. "only when calling tool X," that stops over-firing. |
| Forgetting / pollution | Forgetting = losing old skills; pollution = piling up stale or conflicting rules. |
