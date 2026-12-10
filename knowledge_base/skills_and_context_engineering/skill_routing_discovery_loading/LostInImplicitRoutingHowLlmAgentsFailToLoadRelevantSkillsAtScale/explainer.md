> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale — In Plain Language

## What is this about?

This paper asks a simple question: what happens when an AI agent has too many skills to choose from?

Modern agents use "skills" — reusable how-to packages for things like plotting,
spreadsheet work, code audits, or domain calculations.

To save context, agents use progressive disclosure: they first see only a short
list of skill names and one-line descriptions, and open the full instructions
only for skills they judge relevant.

That means choosing a skill happens *while* solving the task.
The authors call this implicit routing — routing folded into execution.

The experiment is tightly controlled.
Tasks, workspaces, checkers, and the correct "golden" skills stay fixed,
while the number of irrelevant extra skills grows from 0 to 1,000 and even 10,000.

The headline result is routing collapse.
With 1,000 irrelevant skills added, the share of correct skills actually opened
falls from about 73.6% to 27.4%, and runs where the agent opens no skill at all
rise from about 9.3% to 51.6%.

In other words: the right instructions are still installed, but the agent
increasingly loads fewer skills or none at all.

## Why does it matter?

Because skill libraries are growing fast.
One cited count went from 2,179 listed skills to 40,285 in about three weeks
in early 2026, so picking the right skill is becoming a scaling problem.

Because final task scores hide the failure.
End-to-end success falls less steeply, from about 51.6% to 38.6%,
since strong agents can sometimes work around a missing skill.
A healthy-looking success rate can therefore mask a broken skill system.

Because the failure is not confusion between similar tools.
When agents do load something at 1,000 distractors, the loads are mostly correct,
and plausible near-duplicates such as pdf-reader for pdf are rare.
The problem is under-loading, not substitution.

Because the same models *can* recognize the right skills.
Asked only to select skills from the same large library, without solving the task,
they retain about 73.9% recall — far above the 27.4% they load during execution.
The knowledge is there; it gets lost when choice competes with doing.

## How does it work?

Think of the agent as a cook with a huge recipe wall trying to cook and choose at once.

Step 1: install everything.
Each task keeps its golden skills, plus a growing pile of randomly sampled
irrelevant skills. The pile is identical across models, fixed with seed 42.

Step 2: run the normal way — implicit routing.
The executor sees the task plus the full metadata list and must plan actions,
inspect files, run commands, and decide which SKILL.md files to open.
Average skills opened fall from 1.72 to 0.66 as distractors grow to 1,000.

Step 3: test two explanations with interventions on a 10-task subset.

First, masking.
Replace distractor names, descriptions, and locations with length-matched
`<mask>` placeholders, keeping the context long but meaningless.
Loading largely recovers, to about 63.9% recall versus 18.6% before.
Masking descriptions alone reaches 63.3%, while masking names or locations helps less.
Conclusion: meaningful descriptions semantically interfere — they look like
competing instructions about what to do.

Second, plan-first prompting.
Keep the full metadata but tell the agent to consider skills before acting.
Planned recall is only 39.9% versus 70.6% for isolated selection,
and traces show planned skills going unopened or no skill planned at all.
Conclusion: choosing while doing creates instruction interference.

Step 4: fix it with explicit preselection.
Add a separate routing step that sees only the task and metadata and exposes
at most five skills to the executor, which must still open a skill before using it.
Three flavors are compared: LLM selection, embedding retrieval (RAG top-5),
and hybrid — multi-query retrieval pooled with fixed quotas, then LLM final choice.

Hybrid is most robust at scale: at 1,000 distractors about 67.1% loaded recall,
and at 10,000 about 55.2% recall and 50.4% success versus 48.5% and 41.5% for RAG.
It also cuts tokens: at 1,000 skills from about 1,952k agent-input tokens
to about 547k total including routing.

The trade-offs are coverage loss and delay: fewer golden skills survive filtering,
and routing adds seconds before execution starts.

## Where can this be used?

- Agent platforms with growing skill stores: put an explicit router in front of execution
  instead of showing every skill to the doing agent.
- Small curated libraries under roughly a hundred skills: implicit routing is still usable,
  but track which skills were loaded, not just whether the task passed.
- Hundred-skill scale: make simple LLM preselection the default while the full
  metadata list still fits in context.
- Thousand-to-ten-thousand-skill scale: use hybrid preselection — retrieval builds
  a compact diverse candidate pool, then an LLM picks the final few.
- Evaluation design: report loaded-skill recall, zero-load rate, and all-gold coverage
  alongside task success, since success alone hides routing failure.
- Operations: monitor omitted-but-later-needed skills and routing latency, and keep
  prompt reminders to consider skills as a complement, not a replacement.

## Conclusions & takeaways

- More skills do not automatically mean more capable agents; without explicit routing,
  agents quietly stop using skills at all.
- Watch skill use, not just task success: recall and zero-load rate deteriorate earlier
  and more sharply than final scores.
- Descriptions do double duty: helpful for matching in isolation, distracting as
  competing instructions during execution.
- Separating "choose the tools" from "do the job" recovers much of the loss and saves
  tokens, but fixed preselection can drop a skill needed later and adds latency.
- The practical rule from the paper: small library, monitor use; ~100 skills, preselect
  with an LLM; thousands, go hybrid retrieval-plus-LLM; always measure skill loading.
- Open direction: routing that revisits the selection mid-run, recovering missed skills
  without re-exposing the whole library.

## Jargon decoder

| Term | Plain meaning |
| --- | --- |
| Skill | A reusable how-to package the agent can open on demand |
| Golden skill | The correct skill(s) a task was designed to need |
| Irrelevant / distractor skill | An extra skill added only to grow the library, not needed for the task |
| Progressive disclosure | Show short names and descriptions first; open full files only if judged relevant |
| Implicit routing | Choosing skills while solving the task, with no separate selection step |
| Explicit preselection | A separate step that picks a small candidate set before execution starts |
| Loaded-skill recall | Share of needed skills the agent actually opened during the run |
| Zero-load rate | Share of runs where the agent opened no skill at all |
| All-gold coverage | Share of runs where every needed skill was loaded or selected |
| RAG preselection | Pick candidates by embedding similarity between task and skill text |
| Hybrid preselection | Retrieve candidates with several queries, then let an LLM pick the final few |
| Pass@3 | Task counts as passed if any of three tries succeeds |
