> [[index|Wiki]] | [[summary|Summary]]
# Your skills need an evaluation mechanism — Expo blog — Digest

## 1. [[wiki/01-your-skills-need-an-evaluation-mechanism|Your skills need an evaluation mechanism]]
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

## 2. [[wiki/02-giving-the-agent-an-entrypoint-to-expo-skills|Giving the agent an entrypoint to Expo skills]]
**In one sentence:** Expo added an `expo-overview` entrypoint/router skill to lower the activation energy of skill use, which raised sessions loading any downstream skill from ~10% to 55% and Relevant Skill Recall from 2% to 18% while exposing crowding/truncation risks in skill catalogs.
## Key points
- The Expo plugin has more than 20 focused skills (React Native, Expo SDK, Expo Router, Expo Modules, native UI, Cloud Services) to avoid putting the whole ecosystem in context, but the agent must then choose among 20+ skills.
- The fix was a single entrypoint skill, `expo-overview`, whose description marks it as the starting point for any Expo, EAS, or React Native task, with an internal map from common goals to focused skills plus shared setup rules such as detecting the Expo SDK version and installing packages with `npx expo install`.
- The entrypoint does not remove browsing across 20+ skills; it targets the observed failure mode where the agent often invoked no Expo skill at all, hypothesizing that choosing among 20+ skills amid architecture/dependency/navigation/state decisions leads the agent to fall back on innate knowledge.
- PR-level harness evidence on three application scenarios showed `expo-overview` loaded first in all three runs, followed by Notes: `expo-overview → expo-project-structure`; Hot Chocolate: `expo-overview → expo-project-structure → expo-router`; Wiki Reader: `expo-overview → expo-project-structure → expo-router → expo-ui`.
- Broader rerun with Claude Code + sonnet-5-high on 10 greenfield mobile-app PRDs (prompt mentioned Expo, never named a skill; 3 runs each) raised sessions loading ≥1 downstream skill from ~10% baseline to 55%, with every candidate session loading `expo-overview` and 55% continuing to a specialized skill versus 9% baseline loading directly.
- Relevant Skill Recall (share of per-PRD expected useful skills actually invoked) rose from 2% to 18% but stayed incomplete; hits clustered early after reading Overview (scaffolding via `expo-project-structure`, routes via `expo-router`), while later needs were missed (e.g. RSS/Atom work without `expo-data-fetching`; `Dimensions.get()` + RN `SafeAreaView` without `expo-native-ui`).
- In Codex CLI the Skill Catalog after the system prompt is capped at 2% of the context window (5,440 of 272k tokens in the inspected version); over-budget catalogs truncate descriptions to their beginnings, then drop descriptions, then drop whole skills — at 175 installed skills (24 Expo) only ~60 leading characters per Expo description remained visible.

## 3. [[wiki/03-what-we-learned|What we learned]]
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

## The argument in five moves
1. Skills without evals are like code without tests: direct invocation proves usefulness once loaded but cannot show whether an agent will discover a skill from an ordinary broad request.
2. Expo therefore built a CI harness that starts from PRDs, captures trajectory plus build artifacts, and separately measures triggering, uptake, and app behavior against pre-run annotations.
3. The first harness runs revealed the core failure — expected skills were almost never loaded even when apps looked successful — and that tuning names and descriptions alone did not fix it.
4. The architectural fix was a single `expo-overview` entrypoint/router skill, which raised downstream skill loading from ~10% to 55% and recall from 2% to 18%, while crowded-catalog truncation showed discovery must be evaluated under realistic competitive conditions.
5. The general lesson is that individually useful skills do not compose without orchestration, so discovery must be tested from broad requirements with process measures like triggering, inside a CI observe-change-measure loop.
