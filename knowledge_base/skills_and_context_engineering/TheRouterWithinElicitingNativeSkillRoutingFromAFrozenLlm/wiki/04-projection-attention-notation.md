[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Baselines, Ablations, Mid-Rollout Routing, and End-to-End Deployment
**In one sentence:** External retrieve-and-rerank / progressive-disclosure pipelines (1.2B–16B parameters) fail to match the 7.9M-parameter agent-internal Gavel router, every one-at-a-time ablation drops below the full pipeline on every benchmark, and Gavel leads mid-rollout routing on SkillTraj by 8.6–21.9 points and reaches .909 trigger rate end-to-end on Skill-Use.
## Key points
- The untrained Qwen3-Embedding-8B fares well on Eval-Core and SRA-Bench (task-to-skill matching close to its web-scale retrieval training) but trails even far smaller trained embedders on SkillRet, whose conversational requests share little vocabulary with the skill body.
- Widely practiced pipelines place an external model of 1.2B to 16B parameters beside the agent against Gavel's 7.9M, yet "none of them closes the gap to a router read out of the agent itself."
- Ablations replace one design choice at a time and rerun three benchmarks: "Every replacement falls below the unmodified router on every benchmark (Figure 4)."
- SkillTraj is a new 372-trajectory multi-turn benchmark over a held-out SkillRet library of 6,660 skills, split into user request (116), tool evidence (106), agent plan (105), and wrong-skill recovery (45); Gavel "leads every scenario, by 8.6 to 21.9 points over the strongest other system."
- On SkillTraj, Gavel reads context in the agent's own forward pass with glance vote decay 𝑤𝑖 = 2^(−𝑎𝑖/64) where 𝑎𝑖 counts tokens between position 𝑖 and the decision point, so recent messages weigh most.
- In all four SkillTraj scenarios the larger Qwen3 models are better served by the clean last message than by the full context holding all usable evidence, and SkillRouter trained-pipeline models fall behind the larger untrained Qwen3 models furthest under full multi-turn noise.
- End-to-end in mini-swe-agent, a gate trained on SkillTraj decision points (positives) plus never-warranting trajectories (negatives) reads accumulated glance scores plus final-layer next-token state, fires after staying on for two consecutive tokens, and loads nothing if the verdict judges even the winner unfit (𝑉 < 0); on Skill-Use (177 executable tasks, 79 skills) Qwen3-32B + Gavel reaches .909 trigger versus .011 for Qwen3-32B with progressive disclosure alone.
---
## Retrieval baselines (Figure 3 context)
**Covers:** Sections around Figure 3 through §4.2.2 opening (pp. 8–9)

Figure 3 caption (verbatim):

> "Figure 3 | Routing from written tasks. Light fill is the retrieval stage committing its top-1 alone, dark fill the full pipeline built on it, and on Eval-Core the hatched bar is the hard pool. Where BM25 falls below the plotted range its score is printed in place of the bar."

- Chunk header lines 1–10 (`# +Q +Q V V V R` plus scattered `R`, `8`, `A`, `G`, `S K`, `Qw killR wen3` tokens) are garbled OCR noise, not substantive claims.
- Claim (verbatim): "The untrained Qwen3-Embedding-8B exhibits the opposite preference. On Eval-Core and SRA-Bench, matching a task file against a skill document is close to the web-scale retrieval it was trained for, and it fares well."
- Claim (verbatim): "SkillRet's conversational requests share little vocabulary with the skill body (Shi et al., 2025; Kang et al., 2026), and there it trails even the far smaller trained embedders."
- Claim (verbatim): "Whether the shortlist is then handed to progressive disclosure or to a dedicated reranker, these widely practiced pipelines place an external model of 1.2B to 16B parameters beside the agent, against our 7.9M. Yet none of them closes the gap to a router read out of the agent itself."

## Ablations (§4.2.2, Figure 4)
**Covers:** §4.2.2 Ablations, Figure 4 (p. 8–9)

Figure 4 caption (verbatim):

> "Figure 4 | Ablations. Each row replaces one design choice of Gavel and shows how far the full pipeline drops on each benchmark, in points against the unmodified router (red line). On Eval-Core the hollow marker is the easy pool and the filled one the hard pool."

Ablation rows plotted as Hit@1 drop vs. full pipeline (points; axis −20 to 0) on SkillRet test, SRA-Bench, Eval-Core easy, Eval-Core hard:

| Ablation row | What changes | Reported outcome in chunk |
|---|---|---|
| Glance → Jina-ColBERT-v2 | Jina-ColBERT-v2 (Jha et al., 2024) nominates shortlist and stands in for 𝑔 in the ruling, with (𝛼, 𝛾) calibrated exactly as Gavel's | "yet loses badly on every benchmark even with the verdict behind it. The glance profits from the far better compression of the agent LLM it reads, not from how the tokens are compared." |
| Product of experts → pointwise rerank | Ruling commits to 𝑉, backbone's judgment of each candidate alone, discards 𝑔 and 𝐿 (classical retrieval-nominates / reranker-decides) | "runs into the poor calibration of self-reported judgment (Qin et al., 2024b), and on SkillRet it scrambles the ambiguous queries." |
| Verdict → skill body in generation | Appends skill after task, takes mean log-likelihood of its body in place of query-likelihood of Eq. (4), reads 𝑉 with same question | Body likelihood "speaks more to how much the skill resembles the model's own writing than to whether it serves the task"; "the calibration discards the document-likelihood outright, driving 𝛼 to zero, and on the remaining two signals the variant falls visibly behind on every benchmark." |
| Verdict → progressive disclosure | Hands glance's twenty candidates to progressive-disclosure menu | "comes closest on Eval-Core, whose curated skills carry descriptions that summarize them well. But it falls far behind on SRA-Bench, where telling the right skill apart takes the long procedural detail in its body, yet the pick rests on metadata that cannot hold it. This is the information loss Zheng et al. (2026) identify, which the verdict escapes by reading the full body." Placing the twenty full bodies in the menu itself does not close the gap (Appendix F.1). |

## Routing mid-rollout (§4.3, SkillTraj, Figure 5)
**Covers:** §4.3 Routing mid-rollout (pp. 9–10)

- Written-task benchmarks "hand the router a written task that states its need in a single clean turn"; SkillTraj instead tests a live-agent setting where need surfaces mid-task in long multi-turn context.
- SkillTraj: 372 trajectories, each a multi-turn dialogue with tool calls rendered in the backbone's chat template, marking the point a skill from the held-out SkillRet library of 6,660 becomes needed; scored on the committed skill at that point.
- Four scenarios by need source: user request 116, tool evidence 106, agent plan 105, wrong-skill recovery 45 (agent has read the wrong skill and must reroute with misleading document still in context).
- Each trajectory written by GPT-5.6 "Sol (OpenAI, 2026c) and admitted by a Claude judge only if the need is absent before the marked point, present after it, and solved by the gold skill (further checks in Appendix H.4)."
- Gavel setup: "reads the context where it already sits, inside the agent's own forward pass. The glance sets the vote decay to 𝑤𝑖 = 2^(−𝑎𝑖/64), where 𝑎𝑖 counts the tokens between position 𝑖 and the decision point, so recent messages weigh most. The verdict then continues from the most recent message."
- Baselines must choose to render the whole noisy context (embedding mixes every topic touched) or only the latest turn (risks losing evidence); Figure 5 compares Gavel against each retrieve-and-rerank pipeline both ways (hollow = full trajectory, filled = last message only) and against progressive disclosure constrained to decode a menu index.
- Figure 5 caption (verbatim): "Figure 5 | Routing mid-rollout on SkillTraj, a panel per scenario. A retrieve-and-rerank pipeline has two points, hollow when it swallows the full trajectory, filled when it keeps only the last message."
- Compared systems in Figure 5 legend: SkillRouter-Emb-0.6B + RR-0.6B; Qwen3-Emb-8B + Qwen3-RR-8B; Glance + prog. disclosure; GAVEL (ours).
- Result (verbatim): "Gavel leads every scenario, by 8.6 to 21.9 points over the strongest other system."
- "These trajectories sit far from anything SkillRouter was trained on, and it falls behind the larger untrained Qwen3 models in every scenario, furthest when the full multi-turn noise has to be swallowed."
- "Yet the larger models cannot iron the noise out either; in all four scenarios they are better served by the clean last message than by the full context that holds all the usable evidence."
- Progressive disclosure "brings back the coarse, metadata-bound picking that hurt it most on SRA-Bench. It holds its own on wrong-skill recovery, where the agent has just watched a skill fail and sums up the missing capability in a sentence that metadata alone can match, but collapses on agent plan, where the freshly drafted plan carries details only the skill body can confirm."

## End-to-end deployment (§4.4, Table 1)
**Covers:** §4.4 End-to-end deployment, Table 1 (p. 10)

- Integration into mini-swe-agent (Yang et al., 2024), a minimal bash-agent harness.
- Gate: trained taking SkillTraj decision points as positives and same-way-built never-warranting trajectories as negatives; reads glance scores accumulated over the library plus final-layer state for next-token prediction; "Once it stays on for two consecutive tokens, Gavel attempts a selection. If the verdict judges even the winner unfit (𝑉 < 0), it loads nothing."
- Evaluation on Skill-Use (Han et al., 2026): 177 executable tasks over 79 curated skills, built to measure reliable invocation under progressive disclosure.
- Claim: "under the progressive-disclosure prompt (Appendix I) Qwen3-32B almost never reads a skill at all. With Gavel integrated, however, the same frozen model" — followed by Table 1 (trigger rate = fraction of tasks on which correct skill is loaded):

Table 1 (verbatim values):

| System | Trigger |
|---|---|
| Progressive disclosure — GLM-5.1 (in Codex) | .706 |
| Progressive disclosure — MiniMax-M3 (in Codex) | .864 |
| Progressive disclosure — Qwen3.6-Max (in Codex) | .684 |
| Progressive disclosure — DeepSeek-V4-Pro (in Codex) | .650 |
| Progressive disclosure — Qwen3-32B (in mini-swe-agent) | .011 |
| Retrieve and rerank — Qwen3-Emb-8B + Qwen3-Reranker-8B | .897 |
| Retrieve and rerank — SkillRouter-Emb-0.6B + Reranker-0.6B | .800 |
| Ours — Qwen3-32B + Gavel (in mini-swe-agent) | .909 |

- Note: planned page name `04-projection-attention-notation.md` (plan's "Projection / attention notation (Q/V/R maps)") does not describe this chunk's body; the body contains §§4.2.2–4.4 baselines/ablations/SkillTraj/deployment above, and no projection/attention-map definitions.
