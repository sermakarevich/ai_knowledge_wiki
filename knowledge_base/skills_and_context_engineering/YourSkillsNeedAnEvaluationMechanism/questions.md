---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Your skills need an evaluation mechanism — Expo blog

### Q1. Why does direct invocation of a skill (e.g. `/expo-ui`) fail to prove the skill works in practice?
> [!tip]- Answer
> Direct invocation only shows the skill is useful once loaded, not whether an agent will discover it from an ordinary request like "Build an iOS todo app with Expo." Writing skills without such discovery evals felt like "writing code without tests," where "It worked with my prompt" is just "it worked on my machine." See [[wiki/01-your-skills-need-an-evaluation-mechanism|Your skills need an evaluation mechanism]].

### Q2. What three evidence layers does the Expo harness measure, and what is annotated before each run?
> [!tip]- Answer
> It measures skill triggering (did the agent load relevant skills?), skill uptake (is there evidence the guidance was followed?), and app behavior (does the app build and perform the PRD behaviors?). Each scenario is annotated before the run with expected helpful skills, the uptake evidence to look for, and feature primitives for end-to-end tasks. See [[wiki/01-your-skills-need-an-evaluation-mechanism|Your skills need an evaluation mechanism]].

### Q3. How does the harness pipeline run, and how is it connected to CI?
> [!tip]- Answer
> The harness runs a coding agent on a PRD, records the trajectory plus zipped build artifacts, then runs two parallel jobs: static evaluation (build health, skill invocation, uptake in source) and app evaluation (an agentic evaluator builds, launches on iOS, and drives the app like a user). It runs on Expo CICD Workflows connected to the Skills repo: an eval label on a PR runs scenarios against main vs. PR version with results surfaced in the PR. See [[wiki/01-your-skills-need-an-evaluation-mechanism|Your skills need an evaluation mechanism]].

### Q4. What was the `expo-overview` entrypoint skill, and what did the three PRD traces show?
> [!tip]- Answer
> `expo-overview` is a single router skill whose description marks it as the starting point for any Expo, EAS, or React Native task, holding a map from common goals to focused skills plus shared setup rules like detecting the SDK version. On three app scenarios it loaded first in every run, followed by Notes: `expo-overview → expo-project-structure`, Hot Chocolate adding `expo-router`, and Wiki Reader adding `expo-ui`. See [[wiki/02-giving-the-agent-an-entrypoint-to-expo-skills|Giving the agent an entrypoint to Expo skills]].

### Q5. What changed in the broader 10-PRD rerun after `expo-overview`, and what remained incomplete?
> [!tip]- Answer
> With Claude Code on 10 greenfield PRDs (Expo mentioned, no skill named, 3 runs each), sessions loading at least one downstream skill rose from ~10% to 55%, and Relevant Skill Recall rose from 2% to 18%. Hits clustered early after Overview (scaffolding, routing) while later needs were missed, such as RSS work without `expo-data-fetching` or `Dimensions.get()` without `expo-native-ui`. See [[wiki/02-giving-the-agent-an-entrypoint-to-expo-skills|Giving the agent an entrypoint to Expo skills]].

### Q6. What truncation risk appears when skill catalogs grow crowded, and why must evals use realistic environments?
> [!tip]- Answer
> In the inspected Codex CLI, the Skill Catalog is capped at 2% of the context window (5,440 of 272k tokens), so over-budget catalogs truncate descriptions to their beginnings, then drop descriptions, then drop whole skills. At 175 installed skills only ~60 leading characters per Expo description remained visible, so names and opening words carry the decision. See [[wiki/02-giving-the-agent-an-entrypoint-to-expo-skills|Giving the agent an entrypoint to Expo skills]].

### Q7. (Evaluation) A team keeps polishing individual skill descriptions but agents still rarely load any skill, though final apps look fine. What would you recommend based on this article?
> [!tip]- Answer
> Recommend stopping isolated description tuning and testing discovery from broad product requirements in a competitive catalog, since Expo found description fixes "did not get us far enough" and success-looking apps can hide zero skill contribution visible only in traces. Add an orchestration entrypoint like `expo-overview`, track triggering as the prerequisite process metric, and run the observe-change-measure loop in CI rather than as a one-off experiment. See [[wiki/03-what-we-learned|What we learned]].
