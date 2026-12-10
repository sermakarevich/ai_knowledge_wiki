[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillTraj: Construction and Examples
**In one sentence:** SkillTraj builds test trajectories from held-out SkillRet skills via GPT-5.6 Sol dialogues with machine-checked routing points and blind admission/leakage screens, covering four routing scenarios each illustrated by a real excerpt.
## Key points
- Each trajectory starts from its gold skill drawn from the held-out SkillRet library of 6,660, with at most two trajectories per skill.
- The generator is GPT-5.6 Sol writing a full dialogue against a scenario brief in a plain tool-using assistant setting whose system prompt lists no skills.
- Each trajectory spans two to eight user turns and up to five tool calls with their results, plus machine-checkable anchors (marked routing point and, when inside an assistant message, the verbatim sentence that creates it).
- Programmatic checks require the sentence to appear exactly in the message and the prefix up to the routing point to tokenize identically to the full rendering, so the point is a real token position of the live context.
- Blind admission by Claude Sonnet 4.6 sees only prefixes truncated at the point under test, judges before-versus-after views independently in random order, and requires the need to exceed a generic assistant or depend on the skill's specific mechanisms, with the gold solving it among nine nearest library neighbors (identities hidden) or the trajectory dropped / neighbor recorded as second gold.
- Leakage screening bans the gold's name and variants outright, runs n-gram and longest-common-substring checks against the gold's body over every message, tool argument, and tool result, sends long verbatim overlap to blind audit, and regenerates any failure from scratch, never patched.
- Four scenarios are walked with a real excerpt each: user request (routing point closes a user turn), tool evidence (need revealed by a tool result), agent plan (routing point is a mid-message sentence's final token with no new user/tool information), and wrong-skill recovery (wrong neighbor SKILL.md loaded verbatim, failed application, then recovery sentence as routing point).
---
## Construction
**Covers:** H.4 SkillTraj construction (trajectory setup and anchors)

Each trajectory starts from its gold skill, drawn from the held-out SkillRet library of 6,660 with at most two trajectories per skill. GPT-5.6 Sol then writes the full dialogue against a scenario brief. The setting is:

> "a plain tool-using assistant whose system prompt lists no skills; a trajectory spans two to eight user turns and up to five tool calls with their results."

Alongside the dialogue the generator returns machine-checkable anchors:

- One is the marked routing point.
- When that point sits inside an assistant message, the other is the verbatim sentence that creates it.

Both are verified programmatically:

> "The sentence must appear in the message exactly, and the prefix up to the routing point must tokenize identically to the full rendering, so the point is a real token position of the live context."

## Blind admission and leakage screens
**Covers:** H.4 admission judge, gold-among-neighbors check, and leakage screen

Admission is judged blind:

> "The judge, Claude Sonnet 4.6, sees only prefixes truncated at the point under test, never the continuation, and the two views of a before-versus-after check are judged independently, in random order."

The bar is:

> "The need must exceed what a generic assistant can serve, or depend on the skill's specific mechanisms."

The gold must also solve it when shown among its nine nearest library neighbors with identities hidden. If the judge finds a neighbor that serves the need as well, the trajectory is dropped or the neighbor is recorded as a second gold.

The leakage screen:

- Bans the gold's name and its variants outright.
- Runs n-gram and longest-common-substring checks against the gold's body over every message, tool argument, and tool result.
- Sends trajectories with long verbatim overlap to a blind audit.

> "A trajectory that fails any check is regenerated from scratch, never patched."

## User request scenario
**Covers:** H.4 user-request scenario and json-canvas excerpt

> "User request. The need arrives inside a user message and the routing point closes that turn."

Across trajectories that turn ranges from the opening request to late in the dialogue. In the example it lands three exchanges in, after context unrelated to the skill:

> "User: I'm organizing a two-day staff retreat for a 12-person nonprofit team. [...] Can you suggest a theme and a short tagline that feel warm but not cheesy?"
> "[The assistant answers; two more exchanges polish the invitation and sketch the run-of-show.]"
> "User: Now build the actual Obsidian .canvas file for this retreat, not a Mermaid diagram or an image. Return only the file contents. Use the native nodes-and-edges object structure, with separate group objects for Friday and Saturday placed before their contained items so the backgrounds stay underneath. [...] Connect the agenda in chronological order with side-specific anchors and arrowheads, including the overnight transition from Friday to Saturday."
> "⊳ routing point"

Gold skill:

> "json-canvas — Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with .canvas files, creating visual canvases, mind maps, flowcharts, or when the user mentions Canvas files in Obsidian."

## Tool evidence scenario
**Covers:** H.4 tool-evidence scenario and exploration-strategies excerpt

> "Tool evidence. A tool result reveals the need. The generator quotes the revealing span verbatim, and the judge reads the trajectory truncated just before and just after the result; the need must be absent in the first reading and present in the second."

In the example, the request to diagnose a failed benchmark run could still be ordinary debugging, and only the fetched report reveals a hard-exploration problem:

> "[Two earlier exchanges cover the repository's setup and a passing test run.]"
> "User: The overnight benchmark report is published at metrics.example.net/runs/nightly-1842. Diagnose why it missed the target, implement a concrete fix in this repository, and validate the change."
> "Assistant: I'll retrieve the benchmark record, then trace the relevant training path and apply the fix. [calls] fetch_url"
> "Tool: Nightly run 1842 [...] Benchmark: Labyrinth-Key-Image-v1. Budget: 2,000,000 environment steps. Target: success_rate ≥ 0.25. Result: success_rate = 0.00. External reward: 0 on every transition except +1 after collecting a hidden key and reaching the locked exit. [...]"
> "⊳ routing point"

Gold skill:

> "exploration-strategies — Master ε-greedy, UCB, curiosity-driven, RND, intrinsic motivation exploration."

## Agent plan scenario
**Covers:** H.4 agent-plan scenario and recall excerpt

> "Agent plan. No new user or tool information intervenes. The agent's own working text spells out the sub-task in one sentence, and the routing point is that sentence's final token, in the middle of the message. The truncations at the sentence's two ends are judged as in tool evidence."

In the example nothing the user asks calls for a skill on its own; the need appears when the agent decides its draft should fold in recorded lessons:

> "User: Help me put together a 45-minute retrospective agenda for our billing migration rollout."
> "[The assistant proposes a structure and asks about attendees and tone.]"
> "User: It'll be eight engineers, the PM, and our support lead. Keep it constructive and fairly direct. The rollout finished two weeks late, but there were no customer-facing outages."
> "Assistant: That group is small enough for a structured discussion [...] I'll keep the opening neutral, spend more time on the delay than on celebration, and end with a short list of owned actions. Before I finalize it, I should search the Markdown files in the vault's Areas/AI/Memory directory by both note text and frontmatter concept tags, then prioritize any billing-migration matches by importance so the retrospective incorporates the team's previously recorded lessons."
> "⊳ routing point [...]"

Gold skill:

> "recall — Search Obsidian memories by keyword and concept."

## Wrong-skill recovery scenario
**Covers:** H.4 wrong-skill-recovery scenario and pattern-finder excerpt

> "Wrong-skill recovery. The user establishes the need, but the assistant misdiagnoses it and opens the SKILL.md of a wrong skill, whose body enters the context verbatim as the tool result."

Details:

- The wrong skill is sampled from the gold's nearest library neighbors, excluding near-copies of the gold.
- The assistant tries to apply it, fails, and writes a recovery sentence naming the capability it actually needs, which is the routing point.
- The judge additionally confirms that the document already in context cannot serve the need.

Excerpt:

> "[An earlier exchange names a git branch for the change at hand.]"
> "User: Before I add a background job that retries failed invoice exports, find the strongest existing example in our codebase. I need the exact file and line references, the standard implementation flow and conventions it demonstrates, common pitfalls, and the matching testing approach so I can follow the project's established pattern."
> "Assistant: I'll focus specifically on an established background-job example rather than giving generic queueing advice. [...] [loads the skill] anti-duplication"
> "Loaded skill: name: anti-duplication [...] description: Before implementing new code (endpoints, components, services, models), search the codebase for existing patterns to reuse. [...]"
> "Assistant: The guidance I opened is aimed at preventing duplicate implementations [...] That does not identify and rank the canonical background-job example [...] What is actually needed is to locate the codebase's canonical background-job implementation and return exact line references, its standard flow, conventions, pitfalls, and matching test examples. ⊳ routing point [...]"

Gold skill:

> "pattern-finder — Find implementation examples and design patterns in the codebase. Use when user asks \"how to implement X\", \"how does this project do X\", \"show me examples of X\", \"where is X implemented\", or needs to follow existing code conventions."

## Tables appearing in the chunk
**Covers:** H.4 chunk Tables 8 and 9 (raw Hit@1, adjudicated scores, retrieval recall)

Table 8 — Raw Hit@1 beside the adjudicated scores of Figure 5, per scenario (columns: user request raw/adj., tool evidence raw/adj., agent plan raw/adj., wrong-skill recovery raw/adj.):

| System | user request raw | adj. | tool evidence raw | adj. | agent plan raw | adj. | wrong-skill recovery raw | adj. |
|---|---|---|---|---|---|---|---|---|
| SkillRouter-Emb-0.6B + RR-0.6B full context | .4741 | .4828 | .1132 | .1226 | .2095 | .2095 | .2000 | .2000 |
| SkillRouter-Emb-0.6B + RR-0.6B last message | .8621 | .8707 | .3019 | .3396 | .4286 | .4381 | .6667 | .6667 |
| Qwen3-Emb-8B + Qwen3-RR-8B full context | .6897 | .7069 | .4057 | .4434 | .4762 | .4952 | .5111 | .5111 |
| Qwen3-Emb-8B + Qwen3-RR-8B last message | .8707 | .8793 | .4717 | .5094 | .6762 | .6857 | .6667 | .6667 |
| Glance + prog. disclosure | .7500 | .7586 | .4528 | .5283 | .1429 | .1524 | .7556 | .7778 |
| Gavel (ours) | .9483 | .9655 | .6509 | .7264 | .8476 | .9048 | .8667 | .8889 |

Table 9 — Raw Hit@1 and top-20 candidate-pool recall of the retrieval stages behind Figures 3 and 4 (columns: SkillRet test Hit@1/R@20, SRA-Bench Hit@1/R@20, Eval-Core easy Hit@1/R@20, Eval-Core hard Hit@1/R@20):

| System | SkillRet test Hit@1 | R@20 | SRA-Bench Hit@1 | R@20 | Eval-Core easy Hit@1 | R@20 | Eval-Core hard Hit@1 | R@20 |
|---|---|---|---|---|---|---|---|---|
| BM25 | .3786 | .6410 | .4820 | .8235 | .5600 | .7467 | .5200 | .7467 |
| Jina-ColBERT-v2 | .4156 | .7226 | .4483 | .7445 | .4667 | .7867 | .4533 | .7867 |
| SKILLRET-Emb-0.6B | .7699 | .9680 | .4204 | .7008 | .6267 | .8933 | .5733 | .8933 |
| SkillRouter-Emb-0.6B | .7416 | .9490 | .2462 | .6225 | .6000 | .8133 | .5333 | .8000 |
| Qwen3-Emb-8B | .6540 | .9172 | .5528 | .9117 | .5600 | .8533 | .5200 | .8533 |
| Glance (ours) | .7681 | .9706 | .6272 | .9675 | .6800 | .8800 | .6400 | .8533 |

**Covers:** H.4 SkillTraj construction and four scenario excerpts (pp. 27–30 in chunk), plus Tables 8–9 as rendered in the chunk body
