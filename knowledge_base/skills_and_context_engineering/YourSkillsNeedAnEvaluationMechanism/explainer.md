> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Your skills need an evaluation mechanism — Expo blog — In Plain Language

## What is this about?

This is a story from the Expo team about testing AI agent skills.

Expo ships a plugin with 20+ focused skills for building mobile apps:
navigation, UI, data fetching, project setup, native modules, cloud services.

Each skill on its own was useful when someone called it directly.
But nobody knew whether agents would actually find and use those skills
during normal work.

So Expo built an evaluation harness: a test rig that gives a coding
agent a realistic product request, watches what it does, and scores
both the process and the finished app.

The headline result: without tests, the team was guessing.
With tests, they found a real discovery failure and fixed it with
a single entrypoint skill called `expo-overview`.

## Why does it matter?

Because "it worked when I tried it" is not proof that a skill works.

When a skill author types `/expo-ui` by hand, that only shows the skill
is helpful once loaded. Real users do not talk like that.

They say things like "Build an iOS todo app with Expo and make it feel native"
or "Add tabs and a settings screen to this app."

Before any guidance inside a skill can help, the agent must first notice
the skill exists and decide to load it.

Expo calls this gap "writing code without tests," where "it worked with
my prompt" is just another version of "it worked on my machine."

Without measuring discovery, the team kept polishing skill text by hand
with no way to tell whether any change actually helped.

## How does it work?

The harness follows three steps: decide what to look for, run the agent,
then compare what happened against expectations.

First, each test scenario is annotated before the run.
The annotation says which skills should help, what evidence of following
the guidance looks like in the code, and which app features the final
product should have.

Second, the harness runs a coding agent on a product requirements document
(PRD), for example a full one-shot app build or a smaller task like fixing
a crashing build. It saves the full trajectory, including which skills were
loaded, plus the zipped app code.

Third, two parallel checks score the run across three evidence layers:

- Skill triggering: did the agent load the relevant skills?
- Skill uptake: is there visible evidence it followed the guidance?
- App behavior: does the app build and do what the PRD asked?

One job does static checks on build health and source code.
The other job uses an agentic evaluator that builds the app, launches it
on iOS, and clicks through it like a user.

The whole rig runs in CI on Expo's workflow system. Adding an eval label
to a pull request runs selected scenarios against the main version versus
the PR version and posts results in the PR. Skill authors own their test
tasks and answer checks the way developers own unit tests.

## Where can this be used?

Anywhere you ship a collection of agent skills, prompts, or plugins.

Use it when you have more than a few skills and agents must choose among
them. That is exactly when hand-testing breaks down and a good skill set
can still fail as a group.

Use it to test discovery from broad requests, not just direct invocation.
Start from a user-style goal, never name the skill, then read the trace
to see what the agent actually loaded.

Use it to compare a change before and after. Expo did this for the
`expo-overview` entrypoint: same PRDs, same agent setup, main versus PR.
Sessions loading any downstream skill rose from about 10% to 55%,
and recall of expected skills rose from 2% to 18%.

Use it to test under realistic crowded conditions too. Expo's clean test
environment had only Expo skills, but real users have 100+ skills competing
for attention and catalog space. In Codex CLI, for example, the catalog is
capped at 2% of context, so long skill lists get truncated.

## Conclusions & takeaways

Good skills do not automatically combine into a good plugin.
Past a handful of skills, you need orchestration: a clear starting point,
a map of how skills relate, and shared setup rules.

Expo's fix was architectural, not just better wording. Tuning individual
names and descriptions helped but "did not get us far enough," so they added
one router skill, `expo-overview`, that says "start here for any Expo task"
and points to the right specialist next.

Measure the process before you demand perfect end results. Triggering comes
first: if a skill never enters context, its quality cannot matter for that run.
Uptake and final app quality come after.

Make evaluation routine, not a one-off demo. The loop is simple: observe
where agents struggle, make one targeted change, re-run realistic tasks,
and inspect traces and artifacts before choosing the next step.

The closing line says it plainly: there is more work to do, but now there
is a mechanism to do it with. You need one too.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Skill | A packaged piece of expert guidance an agent can load for a task |
| Entrypoint / router skill | One starting skill that points the agent to the right specialist next |
| Eval harness | A test rig that runs agents on tasks and scores what happened |
| PRD | A short product description used here as the agent's assignment |
| Trajectory / trace | The step-by-step record of what the agent did and loaded |
| Skill triggering | Whether the agent actually loaded the relevant skill |
| Skill uptake | Visible proof in the code that the agent followed the guidance |
| Relevant Skill Recall | Share of expected helpful skills the agent actually used |
| Catalog truncation | When too many skills crowd the list, descriptions get cut off |
| CI eval loop | Running these tests automatically on every proposed change |
