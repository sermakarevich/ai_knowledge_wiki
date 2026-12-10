> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What we learned
**In one sentence:** Individually useful skills do not compose into an effective plugin without orchestration, discovery evaluated from realistic broad requirements in a competitive environment, process measures like triggering as a prerequisite, and a CI-connected observe-change-measure loop — as shown by expo-overview.
## Key points
- A group of individually useful skills does not automatically compose into an equally effective plugin once it grows beyond a few skills.
- Beyond a few skills, a plugin likely needs information orchestration so the agent understands what each skill says, how skills relate, and where to begin.
- Direct invocation is useful when developing the contents of one skill but cannot tell whether an agent will discover that skill from a normal request.
- Starting from broad product requirements and reading the resulting traces makes the skill-selection problem directly observable.
- The evaluation environment matters because many other skills may compete for attention, which can change how design choices perform.
- Process measurements such as triggering are useful before a perfect end-to-end score exists, and triggering is a necessary first step because unloaded skill instructions cannot affect a run.
- Connecting the harness to CI turns evaluation into plugin development routine: make a change, run realistic tasks, inspect traces and artifacts, and choose the next intervention.
- In the expo-overview example, the harness showed agents were not finding skills, the team changed the collection architecture rather than tuning skills in isolation, and the next run showed the agent reasoning about the new entrypoint and loading more downstream guidance.
---
## Skills do not automatically compose
**Covers:** lessons learned, including catalog truncation effects on skill retrieval.

> "a group of individually useful skills does not automatically compose into an equally effective plugin."

Once a plugin grows beyond a few skills, it likely needs information orchestration: the agent needs to understand not only what each skill says, but also how the skills relate to one another and where it should begin.

## Evaluate discovery the way users interact
Direct invocation remains useful when developing the contents of one skill, but it cannot tell whether an agent will discover that skill from a normal request.

The team instead started from broad product requirements and read the resulting traces, which let them observe the selection problem directly:

> "By starting from broad product requirements and reading the resulting traces, we were able to observe the selection problem directly."

The setting also matters: when many other skills may compete for attention, design effects can look different, so the environment is an equally important part of evals.

## Process measurements before perfect end-to-end scores
The team is continuing to improve the harness's uptake checks and App Evaluator because the ultimate concern is whether guidance produces a better application, but process measurements are already useful before a perfect end-to-end score exists.

Triggering is the necessary first step:

> "If a skill never enters the agent's context, the quality of the instructions inside it does not matter for that run."

## CI loop and the expo-overview example
Connecting the harness to CI matters because skill evaluation should not be a one-time experiment run only when a positive result is expected; it should become part of plugin development: make a change, run realistic tasks, inspect the traces and artifacts, and use what is learned to choose the next intervention.

expo-overview was the first useful example of that loop: the harness showed agents were not finding the skills, the team changed the architecture of the collection rather than continuing to tune every skill in isolation, and the next run showed the agent reasoning about the new entrypoint as intended and loading more downstream guidance.

This gave the first clear example of the process working: observe where agents struggle, make a targeted change, and measure whether behavior changes.

Closing position from the chunk:

> "There is more work to do. But we now have an evaluation mechanism. You need one too."
