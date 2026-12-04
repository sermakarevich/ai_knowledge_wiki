> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: The Router Within: Eliciting Native Skill Routing from a Frozen LLM

## Claims vs. evidence
- Core claim: the frozen agent LLM already carries the routing signal, and two linear maps (Wq, Ws; 7.9M params on Qwen3-32B) suffice to read it with no skill text in context.
- Evidence for readability-through-training is strong: trained glance hits .918 vs .001 for the best of 24 native-key configurations on the 10,123-skill SkillRet validation library.
- The layer story corroborates it: raw cosine at layer 44 is second-worst of 34 depths (R@20 .503 vs .916 at layer 60), yet the trained head makes layer 44 best — compressed states exist but are legible only through learned projections.
- Written-task lead (+3.8 SkillRet, +13.4 SRA-Bench, +1.3–2.7 Eval-Core adjudicated points over 1.2B–16B pipelines) survives the judge critique: adjudication lifts baselines *more* than Gavel (+21.1 vs +10.0 SkillRet; +36.0 vs +25.3 Eval-Core easy).
- Raw Hit@1 corroborates adjudicated rankings: Gavel's raw score tops every column of Tables 6–8, including all four one-at-a-time ablations.
- Mid-rollout lead (8.6–21.9 points on 372-trajectory SkillTraj, four scenarios) is the largest gap, with glance vote decay `w_i = 2^(−a_i/64)` giving recent messages most weight — exactly where embedders forced to swallow full context collapse.
- Live `.909` trigger on Skill-Use (177 tasks, 79 skills) beats frontier models to 1.6T in Codex and both rerank pipelines — but the Qwen3-32B menu baseline fires on only 2/175 tasks, so part of the win is curing "never consult a skill."
- Forced-first-read already reaches .834, isolating the residual .075 as ranking quality rather than invocation habit.
- Scaling claim (Figure 6, SRA-Bench) holds within the tested family: glance and full form climb with size and generation.
- The emblematic cross-point: 0.6B Gavel already beats 32B menu-picking — but the scan is Qwen-only plus one Gemma appendix rebuild.
- Retrieval-stage check favors the glance too: strongest pool recall on SkillRet (R@20 .9706) and SRA-Bench (.9675), within range on Eval-Core.

## Genuinely new vs. repackaged
- Genuinely new: routing *with* the agent's capability but *outside* its context — glance over the full library from mid-layer states produced during decoding, verdict on the shortlist only.
- Genuinely new: installation-time indexing with zero retraining per skill (one forward pass per skill into render `r(s)`), plus ε-cover compression with a one-sided bound (lowers by ≤ε, never inflates; ~8.5× shrink at ≤1.6 points) and a Wq-only refit against compressed banks.
- Genuinely new: layer selection by matrix-entropy compression valley (4.01→1.83 collapse, bottom at layer 44 of 64, ~70% depth), confirmed by a trained scan rather than asserted.
- Genuinely new: the ruling `S = g + αL + γV` treating contrastive glance, generative likelihood, and discriminative yes/no log-odds as one log posterior with fitted exchange-rate/tempering coefficients — any expert can veto.
- Genuinely new as a product behavior: the gate abstains (`V < 0`, ~5% hold-fire), while retrieve-and-rerank loads a skill on every trajectory whether needed or not.
- Repackaged: per-token max-sim is ColBERT late interaction; L is Ponte & Croft / Sachan query-likelihood; V is Nogueira-style yes/no reranking; fusion is Hinton's product of experts; cover is Gonzalez farthest-first; training is multi-positive InfoNCE.
- Credit where due: the appendix turns three failed native read-outs into design fixes — an unusually honest ablation trail.
- Native keys carry signal (best head .084 alone, stable ranking) yet no a priori criterion finds the good heads — attention mass on gold ranks only 29th.
- The mixer-over-heads lesson generalizes: library-bound weights (−1.2 fitted, −24 elsewhere) warn against fitting routers to one library's quirks.

## Weaknesses and blind spots
- Single-family generality: projections, τ=40, ε=0.83, (α,γ)=(1.0,0.025), Δ=0.133 are all fitted on SkillRet/Qwen3-32B; a new backbone needs retraining and a fresh layer search.
- Provider-ships-router "like a tokenizer" and per-call glance-inside-prefill are deployment sketches — experiments run the backbone locally, never behind a real API.
- Headline gaps rest on GPT-5.6 Sol adjudication: human agreement is 86% (171/200) with a +9/200 generosity lean, and ties count as credit.
- Eval-Core gains are 1–3 queries on 75 queries — noise-scale — and likelihood *lowers* the glance by 4 queries per pool there.
- The PoE's "one posterior" story is cleaner than behavior: likelihood carries SkillRet (+5.4), judgment carries SRA-Bench/SkillTraj; they miss different queries and the sum keeps the union.
- Training-test proximity: trained on synthetic SkillRet queries, tested on held-out SkillRet skills; SkillTraj dialogues are GPT-5.6 Sol-written and Claude-admitted, with only 45 wrong-skill-recovery cases.
- Serving costs are modeled, not measured: nine ~2.2K-token verdict prefills (~$0.080/firing, ~0.5s batched) are concrete, but the glance sweep over 78K-bank libraries is waved through as one matrix multiply, and the 30,720-token truncation is unevaluated.
- The gate is the thinnest piece: a linear classifier over accumulated glance scores plus final-layer state.
- It fires after two consecutive on-tokens and was trained once on SkillTraj — timing precision is explicitly out of scope.
- Progressive-disclosure trigger rates swing up to 38 points between harnesses, so gate numbers may not transfer across agent scaffolds.
- Under-annotation cuts both ways: verbatim-copy libraries (Eval-Core rdkit, 4-gram Jaccard .92) inflate the apparent need for adjudication itself.

## Applicability
- Fits any agent whose skill/tool library exceeds ~100 entries, where a 100n-token metadata menu disperses attention and bills `$4×10⁻⁵·nT`; break-even near n ≈ 2,000·m/T favors Gavel for large libraries with sparse firings.
- Mid-rollout needs (tool evidence, agent plan, wrong-skill recovery) are the differentiator: baselines must choose between noisy full context and lossy last-message, while Gavel reads the live context in place.
- Abstention matters wherever a wrong skill is worse than none — production agents, destructive tools, customer-facing actions.
- Least applicable where libraries are small (<20 skills) or descriptions summarize bodies well: on Eval-Core, menu picking comes closest and bodies add nothing.
- The verdict-alone upgrade path is real: grafting L+V onto a Qwen3-Embedding-8B shortlist gains +9.0 to +24.4 points, a cheap retrofit before full glance adoption.
- **Relevance to my work**
  - *AI/ML engineering:* reuse the cheap-sweep-then-expensive-shortlist pattern and the ε-cover plus Wq-only refit recipe for per-document key-bank compression without reinstall training.
  - *Agentic systems:* copy the gate (accumulated cheap scores + next-token state, two-token hysteresis, verdict veto) to fix the "model never pauses to read a skill" failure before tuning ranking.
  - *Elisity data platform:* pilot provider-style hosting — projections versioned with the model, per-tenant connector/pipeline docs banked in one forward pass at install, verdict prefixes prompt-cached — so tenant libraries route with zero tenant skill text in shared context.

## What this changes
- Reframes skill routing from a retrieval problem into a read-out problem: the selector should be the agent's own states, which improve with the agent, not a frozen beside-model.
- The 0.6B-Gavel-beats-32B-menu result is the emblem — small-agent routing stops being an oxymoron.
- Settles the metadata question for procedural skills: on SRA-Bench, menu picking on descriptions fails where body-reading verdict succeeds (+16 gap), while full-body menus cost 28K–52K-token prompts for +7 at best.
- Makes "load nothing" a first-class routing output with a calibrated mechanism (V < 0) rather than a threshold hack.
- Opens the authors' stated next frontier — same read-out for tools, memories, MCP servers.
- The glance-alone endgame: ranking the library costs nothing beyond decoding, with no verdict behind it.
- If that holds on stronger agents, the router disappears into the backbone — routing becomes a free by-product of thinking.

## Verdict
- Strengths are evidence-backed: one 7.9M-param artifact transfers across libraries.
- Every ablation drops on every benchmark; raw scores corroborate adjudicated ones; cost/latency model is concrete and off-path.
- Conditions before platform commitment: replicate outside Qwen (layer search + retrain), measure gate precision/recall on real rollouts rather than SkillTraj, and price the glance sweep at 78K scale.
- For a team with a growing skill/connector library and mid-task skill needs, a scoped replica's expected value exceeds continued watching: **trial**.
