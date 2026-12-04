> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Giving the agent an entrypoint to Expo skills
**In one sentence:** Expo added an `expo-overview` entrypoint/router skill to lower the activation energy of skill use, which raised sessions loading any downstream skill from ~10% to 55% and Relevant Skill Recall from 2% to 18% while exposing crowding/truncation risks in skill catalogs.
## Key points
- The Expo plugin has more than 20 focused skills (React Native, Expo SDK, Expo Router, Expo Modules, native UI, Cloud Services) to avoid putting the whole ecosystem in context, but the agent must then choose among 20+ skills.
- The fix was a single entrypoint skill, `expo-overview`, whose description marks it as the starting point for any Expo, EAS, or React Native task, with an internal map from common goals to focused skills plus shared setup rules such as detecting the Expo SDK version and installing packages with `npx expo install`.
- The entrypoint does not remove browsing across 20+ skills; it targets the observed failure mode where the agent often invoked no Expo skill at all, hypothesizing that choosing among 20+ skills amid architecture/dependency/navigation/state decisions leads the agent to fall back on innate knowledge.
- PR-level harness evidence on three application scenarios showed `expo-overview` loaded first in all three runs, followed by Notes: `expo-overview → expo-project-structure`; Hot Chocolate: `expo-overview → expo-project-structure → expo-router`; Wiki Reader: `expo-overview → expo-project-structure → expo-router → expo-ui`.
- Broader rerun with Claude Code + sonnet-5-high on 10 greenfield mobile-app PRDs (prompt mentioned Expo, never named a skill; 3 runs each) raised sessions loading ≥1 downstream skill from ~10% baseline to 55%, with every candidate session loading `expo-overview` and 55% continuing to a specialized skill versus 9% baseline loading directly.
- Relevant Skill Recall (share of per-PRD expected useful skills actually invoked) rose from 2% to 18% but stayed incomplete; hits clustered early after reading Overview (scaffolding via `expo-project-structure`, routes via `expo-router`), while later needs were missed (e.g. RSS/Atom work without `expo-data-fetching`; `Dimensions.get()` + RN `SafeAreaView` without `expo-native-ui`).
- In Codex CLI the Skill Catalog after the system prompt is capped at 2% of the context window (5,440 of 272k tokens in the inspected version); over-budget catalogs truncate descriptions to their beginnings, then drop descriptions, then drop whole skills — at 175 installed skills (24 Expo) only ~60 leading characters per Expo description remained visible.
---
## Giving the agent an entrypoint to Expo skills
**Covers:** entrypoint motivation and `expo-overview` design

The Expo ecosystem covers React Native, the Expo SDK, Expo Router, Expo Modules, native UI elements, and Cloud Services. Focused per-area skills give detailed guidance without loading the entire ecosystem into context every time, at the cost of 20+ choices at discovery time.

`expo-overview` is the router: description establishes it as the starting point for any Expo/EAS/React Native task; inside, a map connects common goals to focused skills; it also owns cross-plugin setup rules such as detecting the Expo SDK version and installing with `npx expo install`. Sentry and Convex later arrived at a similar entrypoint-then-specialist pattern.

> "We needed a single entrypoint: one that could help the agent enter the collection and then navigate it."

The stated failure mode addressed is not browsing cost but non-invocation: "the agent would simply not invoke any Expo skill at all." The speculative mechanism is activation energy amid many concurrent app-development decisions.

## What did the harness show?
**Covers:** PR-level eval traces for three PRDs

The eval label on the PR shipping `expo-overview` ran the same three application scenarios against plugin before vs. after. Encouraging signal was unprompted agent verbalization (user named no skill):

> "I'll start by loading the expo-overview skill, since this task involves building an Expo/React Native app..."

> "I'll start by loading the Expo overview skill, since it must run first for any Expo/EAS task."

| PRD | Skills loaded in order |
|---|---|
| Notes | expo-overview → expo-project-structure |
| Hot Chocolate | expo-overview → expo-project-structure → expo-router |
| Wiki Reader | expo-overview → expo-project-structure → expo-router → expo-ui |

The overview was first in all three runs, each continuing into ≥1 downstream skill. Interpretation in chunk: once the agent crosses the first threshold of loading any Expo skill, the second-order routing decision is much likelier than when all skills compete at once.

## From only 10% of agent sessions loading a skill to more than 50%
**Covers:** 10-PRD × 3-run comparison, uptake and recall numbers

| Condition | Setup | Result |
|---|---|---|
| Baseline (no overview) | 10 greenfield PRDs, Claude Code + sonnet-5-high, prompt mentions Expo but names no skill, 3 runs each | ~10% of sessions loaded any Expo skill; 9% loaded a skill directly |
| With `expo-overview` | Same 10 PRDs × 3 runs | 100% loaded `expo-overview`; 55% loaded ≥1 downstream skill |

Notes from chunk: downstream = any non-`expo-overview` skill (in baseline, any Expo skill); uptake = statically checkable evidence of desired patterns in authored code.

Relevant Skill Recall (per-PRD mapping of skills expected to help vs. actually invoked) rose from 2% to 18% but "remained incomplete."

| Pattern | Evidence |
|---|---|
| Early/concrete hits | Scaffolding → `expo-project-structure`; tab-navigation task → `expo-router`; e.g. "(Let me) check the project-structure skill for scaffolding guidance." and "Now let's convert it to use Expo Router (needed for tabs navigation) and check the router skill for setup steps." |
| Miss after Overview | Loaded overview + router, built RSS/Atom fetching and tested real feeds without ever loading `expo-data-fetching` |
| Paired-skill miss | Loaded `expo-ui` but not `expo-native-ui` despite overview recommending them together; output used `Dimensions.get()` and RN `SafeAreaView` that Native UI guidance would have steered away from |

Chunk inference: relevant-skill invocation clusters at the start right after Overview and decays as the task progresses; `expo-overview` acts as de-facto entrypoint but is not perceived as a general router to re-consult throughout. Chunk flags this as an initial signal from a handful of datapoints needing more work, but a visible behavior change — "the feedback loop we had been missing."

## The pitfalls of too many skills? Truncation!
**Covers:** Codex CLI catalog budget and crowding experiment

Codex CLI presents a Skill Catalog after the system prompt with each skill's name, description, and file path, capped at a fixed total length: exactly 2% of context window in the inspected version, i.e. 5,440 tokens of 272k.

| Catalog load | Observed truncation behavior |
|---|---|
| Slightly over 5.4k budget | Descriptions shortened, beginnings preserved |
| More skills | Descriptions disappear, names only |
| Extreme | Entire skills dropped from catalog |

Test instance: 175 installed skills including 24 Expo skills at 272k window → all Expo skills still listed but only the first ~60 characters of each description visible. Implication: as catalogs grow, the agent chooses among more options with less per-skill information, so the name and opening words matter.

> "TL;DR:if there are too many skills fighting for the same 2% of your context window, some of their descriptions (or even the skills themselves!) might get cut! Make sure yours are robust to this!"

Eval-setup caveat: the harness runs in a clean environment with only the Expo plugin (no cross-vendor competition), good for A/B isolation but unlike real users with many plugins competing for the same catalog budget and attention. Isolated catalogs test legibility alone; crowded catalogs test visibility/distinctness — "skills need to be evaluated under the conditions in which we expect them to be discovered."

**Covers:** entrypoint design for exposing Expo skills to coding agents (chunk sections: entrypoint motivation; harness traces; 10%-to-55% uptake and 2%-to-18% recall; catalog truncation).
