[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Waste Taxonomy: Four Patterns (Strict Waste vs Detour)

**In one sentence:** The paper splits token waste into directly removable strict waste (Restate, Duplicate-Fetch, Padding) and hindsight-unnecessary Detours, identifies spans with an LLM-as-a-Judge, and validates removability through intervention experiments.

## Key points

- **Detour** is exploratory work that looked reasonable at the time but proved unnecessary, such as pursuing a plausible approach that leads nowhere or retrieving information never used later.
- **Strict waste** comprises Restate, Duplicate-Fetch, and Padding, which can generally be removed without eliminating useful work, while detours are separated because exploration is sometimes necessary given the information available at that step.
- **Strict waste is directly avoidable** whereas detours are unnecessary only in hindsight and could potentially be reduced through better optimization.
- **LLM-as-a-Judge (LLMaJ)** marks removable spans per the four-pattern criteria, the framework deletes them and recounts tokens, and the original-minus-cleaned difference gives wasted tokens, cost, and waste ratio.
- **Reconstructed token counts** closely match provider-reported output-token usage apart from small provider-specific formatting differences, supporting cost estimates under each provider's native accounting.
- **Removing strict waste generally preserves task performance** (e.g. SWE-bench Verified solved stays 81.7% / 86.0% / 91.3% at 25% / 50% / 75% interventions), except the first-turn MCP-Atlas intervention where solved drops from 75.3% to 65.6%.
- **Removing marked waste barely shifts the next action** (3.0% changed turns on SWE-bench Verified, 10.5% on MCP-Atlas) versus removing all prior reasoning (25.0% and 37.9%), and online Restate+Padding pruning deletes ~41–46% of reasoning while holding solved rates roughly flat.

---

## Detour definition

> "Detour refers to exploratory work that appears reasonable when attempted but ultimately turns out to be unnecessary for completing the task. Examples include exploring a plausible approach that leads nowhere or retrieving information that is never used later in the trajectory."

**Covers:** chunk p. 5, Detour paragraph

## Strict waste vs detours

- Restate, Duplicate-Fetch, and Padding are treated as strict waste because they can generally be removed without eliminating useful work.
- Detours are treated separately because exploration is sometimes necessary: "an exploratory path may be reasonable given the information available at that time step, even if the task could have been completed without it later."
- In short: "strict waste is directly avoidable, whereas detours are unnecessary in hindsight and could potentially be reduced through better optimization."
- Figure 2 (cited in chunk) shows real examples of these waste patterns drawn from collected trajectories.

**Covers:** chunk p. 5, strict-waste vs detour distinction

## LLM-as-a-Judge waste identification

- The judge follows the minimalism principle: given task plus complete trajectory, it identifies content removable without eliminating useful work, using explicit criteria for the four patterns, then marks spans and assigns each to one category.
- After marking, the framework removes identified spans, recounts remaining tokens; the token difference between original and cleaned trajectory gives wasted tokens, then monetary cost and waste ratio.
- Consistency check: marked tokens are counted/estimated with each provider's tokenizers or counting tools and compared against provider-reported output-token usage; reconstructed counts closely match apart from small provider-specific formatting differences.

**Covers:** chunk §2.3, p. 5

## Experimental setup named in this chunk

- Benchmarks: τ²-bench (airline and retail), SWE-bench Verified, Claw-Eval, MCP-Atlas — spanning customer service, software engineering, and general-purpose tool use.
- Six frontier LLMs: Kimi-K3, Gemini 3.1 Pro, GPT-5.6 Terra, GPT-6 Astra, Claude Sonnet 5, Claude Fable 5.1.
- Roadmap stated: §4 validates removability by intervention; §5 compares waste across models/tasks; §6 varies Kimi-K3 reasoning effort; §7 compares five harnesses (OpenCode, OpenClaw, OpenHands, Hermes, Kimi Code CLI) with Kimi-K3 as backend.

**Covers:** chunk §3, pp. 5–6

## Validation by intervention (Tables 1–3)

Interventions focus on Kimi-K3 trajectories from SWE-bench Verified and MCP-Atlas (reasoning traces fully exposed; reasoning from previous turns retained in later context).

Table 1 — removing strict waste before an intervention point and resuming ("worse / better" = solved→unsolved / unsolved→solved; "% of prefix" excludes tool observations; MCP-Atlas intervenes after turns 1–3 because trajectories are shorter):

| Benchmark | Intervention | Removed median tokens | % of prefix | Solved original | Solved pruned | Worse / better |
|---|---|---:|---:|---:|---:|---|
| SWE-bench Verified | 25% | 350 | 19.8 | 81.7 | 81.7 | 3/3 |
| SWE-bench Verified | 50% | 649 | 14.2 | 86.0 | 86.0 | 1/1 |
| SWE-bench Verified | 75% | 813 | 15.9 | 91.3 | 91.3 | 0/0 |
| MCP-Atlas | 1st (turn 1) | 111 | 47.5 | 75.3 | 65.6 | 9/0 |
| MCP-Atlas | 2nd | 163 | 40.8 | 74.2 | 74.2 | 2/2 |
| MCP-Atlas | 3rd | 281 | 32.0 | 71.8 | 73.2 | 0/1 |

Table 2 — next-action distribution shift (16 continuations per condition, Jaccard distance over token sets of tool-call/reply actions, energy distance, permutation test with 2,000 reassignments, p < 0.05):

| Benchmark | Intervention | Changed turns (%) |
|---|---|---:|
| SWE-bench Verified | Marked waste deleted | 3.0 |
| SWE-bench Verified | All reasoning deleted | 25.0 |
| MCP-Atlas | Marked waste deleted | 10.5 |
| MCP-Atlas | All reasoning deleted | 37.9 |

On SWE-bench Verified the aggregated shift from marked-waste removal is detectable (p = 0.007) but only 1.8% of the natural spread among control rollouts — "very small relative to the model's own variation."

Table 3 — online pruning (judge sees current reasoning plus preceding context; restricted to Restate and Padding since Detours may need future-trajectory information and Duplicate-Fetch concerns tool calls, not reasoning spans; pruned reasoning is regenerated before the tool call):

| Pruning method | SWE-bench deleted (%) | SWE-bench solved (%) | MCP-Atlas deleted (%) | MCP-Atlas solved (%) |
|---|---:|---:|---:|---:|
| Nothing deleted | 0 | 89.0 | 0 | 65.0 |
| Restate and padding deleted | 41 | 89.5 | 46 | 62.3 |
| All reasoning deleted | 100 | 73.0 | 100 | 56.0 |

**Covers:** chunk §4–§4.4, pp. 6–7, Tables 1–3
