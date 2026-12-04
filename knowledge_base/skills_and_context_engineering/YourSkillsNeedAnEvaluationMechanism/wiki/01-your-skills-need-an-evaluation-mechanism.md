[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Your skills need an evaluation mechanism
**In one sentence:** Expo treats agent skills like code needing tests, building a CI eval harness that measures whether coding agents actually discover and follow skills during realistic app-building tasks rather than only whether skills work when directly invoked.
## Key points
- Direct invocation (e.g. `/expo-ui` in Claude Code or `$expo-ui` in Codex) only proves a skill is useful once loaded, not whether an agent will discover it from an ordinary request like "Build an iOS todo app with Expo and make it feel native."
- Writing skills without evals felt like "writing code without tests," where "It worked with my prompt" became another version of "it worked on my machine."
- The harness annotates each scenario before the run with expected helpful skills, evidence of guidance uptake to look for, and feature primitives for end-to-end tasks that the agentic evaluator should QA.
- Three separate evidence layers are measured: skill triggering (did the agent load relevant skills?), skill uptake (is there evidence the guidance was followed?), and app behavior (does the app build and perform the PRD behaviors?).
- The harness runs the agent on a PRD, records trajectory plus zipped build artifacts, then runs two parallel jobs: static evaluation (build health, skill invocation, uptake in source) and app evaluation (agentic evaluator builds, launches on iOS, and drives the app like a user).
- The harness runs on Expo's CICD Workflows connected to the Expo Skills repo: adding an eval label on a PR runs selected scenarios against main vs. PR version and surfaces results in the PR, with skill authors owning tasks and ground-truth checks like unit tests.
- Early traces showed expected Expo skills were almost never loaded even when apps looked superficially successful, because agents already knew enough Expo/React Native to produce code — a failure only visible in the trace, not the final answer.
- Improving individual skill names and descriptions (what the agent sees when deciding relevance) helped clarify purpose but "did not get us far enough," pointing back to catalog navigation as the remaining hypothesis.
---
## Key takeaways
**Covers:** Key takeaways section (chunk 01 thesis summary)

- Test whether agents can find skills, not only whether skills work when called: "Direct invocation does not show whether an agent will discover a skill during ordinary work. Use realistic task prompts and inspect the agent's trace to see what it finds."
- Establish a clear entrypoint skill: "Across 10 app-building tasks, the share of agents loading a relevant Expo skill rose from 9% to 55% after we added expo-overview as an entrypoint skill."
- Design for crowded skill catalogs: "When many skills share a catalog budget, descriptions can be shortened or omitted. Put the most important cues in your skill's title and opening sentence, and test it in a realistic catalog."

## Context: skills without evals
**Covers:** Introduction — Expo plugin scope and the testing problem

At Expo, agent skills are bundled into one plugin for Claude Code and Codex covering native interfaces, navigation setup, data fetching, animations, Expo Modules, and cloud services. The team kept refining skills but had no robust way to tell whether improvements helped — trying a prompt by hand and watching the agent "do something sensible" was not measurement.

This connects to Georgian AI Lab's evaluation lesson (Asna Shafiq in "Your AI Systems Need an Eval Loop"): a final answer cannot show everything that happened along the way; traces let teams observe agent behavior, but evals turn observations into something measurable and improvable.

| Bias in self-testing | Why it misleads |
|---|---|
| Maintainers already know usage patterns and invoke `/expo-ui` / `$expo-ui` directly | Shows the skill is "directionally useful once it has been loaded" |
| Real users describe goals ("Build an iOS todo app with Expo and make it feel native," "Add tabs and a settings screen to this app") | Before in-skill guidance can help, the agent must recognize relevance and decide to invoke it |
| No mechanism existed to measure the many variables across discovery → invocation → use | Motivated the harness |

> "We had no mechanism to measure the many variables across this process."

## Building an eval harness
**Covers:** Building an eval harness — design principles and pipeline (Figure 1)

Developed with Georgian collaborators, the design follows their evaluation-loop pattern: 1) define what evidence would matter before a run, 2) capture the agent's trajectory on a task of interest, and 3) compare behavior under controlled conditions.

At a high level, the harness takes product requirements as a task, runs a coding agent against it, and evaluates both the process (trajectory and skill usage) and the product (the built mobile app).

> "Figure 1. The evaluation harness starts with product requirements and expected behaviors, gives the task to a coding agent, and retains the authored application and agent trace as an artifact. From there, it separately evaluates skill triggering, evidence of skill uptake in the source tree, and the behavior of the app on iOS."

### Define what to measure
**Covers:** Define what to measure — scenario dataset and three evidence layers

Tasks come from a dataset of scenarios representative of real Expo use: end-to-end one-shot full-app builds, or fine-grained tasks like debugging a crashing dev build or adding a feature to an existing app. Each scenario is annotated before the run (not inferred post-hoc) with:

1. what skills are expected to be helpful for the task
2. what evidence to look for if the skill guidance is followed
3. what feature primitives an end-to-end task entails, for the agentic evaluator to QA

| Evidence layer | Question asked |
|---|---|
| Skill triggering | Did the agent load the skills relevant to the task? |
| Skill uptake | Can we see evidence the agent followed the loaded guidance? |
| App behavior | Does the resulting app build and perform the behaviors in the task PRD? |

Rationale given in source:

- "A skill cannot influence an agent if it is never loaded, so skill triggering must be measured."
- "A skill can be loaded and then ignored, though, so measuring evidence of uptake matters too."
- An agent can build a working feature from existing knowledge without the hoped-for skill: "This is perfectly fine! In fact, it's crucial to not penalize the agent for performing the task correctly even if it does not reach for Expo's curated wisdom. If anything, this is a signal that a skill may have been subsumed by increasing frontier capabilities."

### Run the coding agent with your task
**Covers:** Run the coding agent — PRD-driven authoring and trajectory capture

In the first iteration, the harness tests more ambitious end-to-end scenarios: starting from a PRD capturing a high-level user prompt for a mobile app, it deploys a coding agent, records its trajectory including skills invoked, and zips build artifacts for downstream evaluation.

### Evaluate both the process and product
**Covers:** Evaluate both the process and product — static vs. app evaluation jobs

Two parallel jobs answer orthogonal questions:

| Job | What it checks |
|---|---|
| Static evaluation | Deterministic fine-grained checks: build health of the produced app, whether any skills were invoked over the trajectory, and whether skill guidance appears in produced source code |
| App evaluation | Agentic evaluator builds and spins up the produced mobile app, then drives it like a user to validate core feature primitives |

### Run the eval harness in CI
**Covers:** Run the eval harness in CI — PR-triggered main-vs-branch comparison

The harness runs on Expo's CICD Workflows connected to the Expo Skills repository. Anyone shipping a new skill or update can trigger an evaluation from the PR by adding an eval label; the harness runs selected scenarios against the plugin version on main and the PR version, then surfaces results directly in the PR. Skill authors own and maintain tasks and ground-truth checks "just like unit tests" — the plugin is developed like code: "make an intervention, run it against a set of scenarios and inspect the evidence before deciding what to do next."

## How has this helped us? (initial finding)
**Covers:** How has this helped us? up to catalog-navigation hypothesis (chunk 01 cut-off)

One of the first things authoring traces showed: expected Expo skills "were almost never loaded like we would have hoped." Applications could still look superficially successful because the agent knew enough Expo/React Native to produce code, so "looking only at the final answer or scanning a few files would not necessarily reveal that our plugin had contributed nothing to the process. The trace made that visible."

Three hypotheses for why:

1. The agent felt confident it could complete the task and never looked for additional guidance.
2. Skill frontmatter descriptions inadequately described when each skill should be used.
3. The growing number of skills itself made the collection harder to navigate.

Previously the team could debate, update a description, and try prompts by hand; now there was a mechanism to test. The most obvious intervention — improving individual skill names and descriptions ("what the agent sees when it is deciding whether a skill is relevant") — clarified each skill's purpose but "did not get us far enough," leading back to the third (catalog-navigation) hypothesis.
