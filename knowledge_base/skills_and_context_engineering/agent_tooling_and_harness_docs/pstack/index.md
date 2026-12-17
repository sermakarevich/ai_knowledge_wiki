# pstack — main AI / agentic ideas

- **Source:** https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md (Cursor plugin by poteto; also installable in Claude Code)
- **Read:** 2026-12-09 — all 10 guide pages + `skills/swarm`, `skills/poteto-mode`, `skills/principle-guard-the-context-window`
- **What it is:** a plugin of skills, playbooks and 24 named principles. `/poteto-mode` is the front door: you state a goal + a pass/fail check, it routes to one of 22 playbooks and calls other skills as steps need them.

## 1. Fan-out + aggregate (map/reduce) — exploit LLM non-determinism

Three distinct tools, each with a different reduce step:

| Tool | Map (fan-out) | Reduce (aggregate) | Purpose |
|---|---|---|---|
| `/arena` | N agents, **same** brief, each in own worktree | Cross-**vendor** judge scores vs rubric → coordinator picks a base and **grafts the best ideas from the losers** → verify | Best-of-N + synthesis (design/code) |
| `/swarm` | N workers on **different slices** (coverage), or a race on identical briefs | One report from `PASS / ISSUES / BLOCKED`; missing result = gap (never a pass), respawn once; race selection rule (`first pass`, `rank all`, `best-of`) **declared before spawning**; no raw dumps | Coverage / map-reduce |
| `/interrogate` | Several adversaries on different models try to break the change against real code | Finding survives only if **re-running its command reproduces a failure that breaks intent**; dropped findings listed with reasons | Adversarial review |

- "One attempt locks in the first shape the model thought of" → never take the first design.
- **Diversity via different vendors/families**, not just resampling — avoids correlated blind spots and self-preference. "A second opinion is the same prompt on another vendor's model."
- **Prototypes** = cheap fan-out: 2–3 throwaway variants behind a switcher, pick from running evidence, not debate (principle: *Exhaust the Design Space*).
- Pitfall: don't use `/arena` for coverage — arena repeats one brief; swarm partitions.

## 2. Delegation to subagents — keep the main context clean

- **Guard the Context Window:** route bulk reading to subagents; only summaries return to main thread (e.g. `/how` spawns one read-only explorer subagent).
- **Fresh subagents by default:** a retry/fix round goes to a new agent with original brief + later directives + prior report and branch — not the polluted history. Resume an old agent only when it holds costly state (checkout, uncommitted changes, running process).
- **Self-contained briefs:** goal, scope, exact slice, how to verify, what to report. Every worker first reads `worker.md` — skills don't propagate to subagents on their own.
- **Coordinator doesn't code** (Cursor Projects): it directs cloud subagents; work continues with laptop closed.
- **Isolation:** own worktree or cloud VM per agent (*Separate Before Serializing Shared State*) — no shared working tree, no locks.
- Saying **"new task"** forces re-routing so prior-task context doesn't leak.

## 3. Author ≠ judge

- Shipping: "the agent that judges a change is never the one that wrote it" — one fresh verifier per PR.
- Autopilot: no owner agent merges on its own verdict; a swarm of fresh verifiers authorizes.
- `/no-comments`: separate read-only reviewer ("an author defends its comments").
- `/show-me-your-work`: reviewer from a different model family audits the decision log and adds an *Attention* section.

## 4. Verification as the backbone

- Every task needs a **done check that can pass or fail**; a duration ("work 4 hours") is not a finish condition.
- **Prove It Works** on the real artifact (command output, video, stored value, profile) — not a green build. "Inconclusive" is a valid answer; confident-without-evidence is a warning sign.
- **Verification skill** (`/create-verification-skill`): scripted way to launch/drive/collect evidence from your app → removes the human as the bottleneck. Maintained daily (`/maintain-verification-skill`). Without it, more agents = more unchecked work.
- "A check you've never seen fail proves nothing" — formal checks and new lints must be shown failing on a broken variant / past mistake.
- **Formal verification** (TLA+ etc.) for properties tests rarely reach (concurrency, retries, state machines).
- `/benchmark-checklist`: 7 questions before trusting a number (limiter, tuned like prod, physical limits, errors, reproducibility with median/range, end-to-end relevance, work inside timed region).
- Pipelines: **every stage can stop the line** and **every stage hands over evidence**.

## 5. Routing & prompting

- **Router + playbooks:** state the goal, not the ceremony. Playbook steps are copied into a todo list. "Your words carry the intent, the skill carries the rigor." Don't enumerate skills — that reorders/drops steps.
- A good prompt: goal, pass/fail done check, desired proof, what you already know, real constraints ("repro first", "don't change code yet").
- **Principle names as compressed steering** (24 of them, e.g. *prove it works*, *subtract before you add*); the agent must name the decision each principle changed.
- **Restate before acting** (`/in-your-own-words`); **don't lead with your theory of the cause** (anchors the search).
- Meta-prompting: `/sharpen` (what a top expert would ask for), `/reframe` (expert vocabulary + analogies from neighbouring fields).
- Plan **after** design settles, via prototypes; adversarial review of an abstract plan invents risks.

## 6. Autonomous / overnight runs

- **Earn trust before looping:** done it by hand, agent has the right tools, every stage can stop the line, repeated failures turned into tools. "A loop you don't trust just produces unchecked work faster."
- **Overnight contract:** goal + finish condition + permissions + escape hatch ("if truly stuck, stop and write up why").
- **Loop body:** check finish condition → smallest justified change → verify on real artifact → commit or discard → one decision-log row. Plateau = pivot; **finish condition never quietly relaxes** (anti reward-hacking).
- **Hillclimb:** one hypothesis at a time, frozen measurement harness, keep wins, revert the rest.
- **Never Block on the Human** for reversible work; pause safely → WIP commit + resume note → session pickup.
- Queues: Autopilot-full (merge) / Autopilot-stack (verified PRs, human lands).

## 7. Learning & self-improvement

- **Encode Lessons in Structure:** a mistake seen twice gets fixed at the highest level that holds: architecture > types/lint/CI > test > doc/rule ("nothing fails when an agent skips a rule"). `/correct` mines commits/reverts/review comments for mistake classes.
- **Build the Lever:** scripts for deterministic steps, agents for judgment. Agent-friendly CLI: few composable commands, `--dry-run`, progressive subcommands, errors that say what to do, rich `--help`, JSON output.
- **Blind evals for skill changes:** same task per variant, candidates never told they're evaluated (observer effect), neutral labels, grade from files actually read, not claims. `/no-prose` runs a 3-arm blinded ablation and deletes agent-facing prose that doesn't earn its place.
- `/reflect` (session → skill proposals, human approves), `/automate-me` (mine transcripts → personal mode skill).
- Don't edit a skill mid-task; ship it in its own PR so it's reviewable and evaluable.

## 8. Cost control

- Model roles with reasoning budgets (`large`/`medium`/`small`); escalate to a stronger model only after two failures of the same brief.
- Panel size = length of the model list; `auto`/`inherit-parent` reuse the parent model.
- Save `/poteto-mode` for work that needs rigor.

## Relevance to own setup

- Sections 1–3 map onto `af` (fan-out jobs, isolated runners) and harness delegation rules.
- Section 7's blind judging relates to `jev` (see `research_topics/evaluation_and_benchmarks/tutorials/jev`).
- Candidate topics for filing: `multi_agent_systems`, `loop_engineering`, `skills_and_context_engineering`.
