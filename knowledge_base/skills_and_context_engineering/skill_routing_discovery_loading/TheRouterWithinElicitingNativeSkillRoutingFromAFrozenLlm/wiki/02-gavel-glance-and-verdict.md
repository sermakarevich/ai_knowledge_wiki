[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Gavel: Glance and Verdict from a Frozen LLM
**In one sentence:** Gavel routes skills using only the frozen agent LLM's own forward passes — a token-level glance that ranks the full library plus a verdict that re-examines a shortlist — with no skill text in context until one is chosen and no model beside the backbone.
## Key points
- Gavel is defined as "Glance And Verdict from a frozen LLM": it elicits routing from the frozen agent LLM's own forward passes, so it improves as the agent does, with no beside-model and no skill text in context until one is chosen.
- The glance reads a mid layer through two trained linear maps (query map Wq and key map Ws, no value path) against per-skill key banks, and the verdict reads generative and discriminative evidence from a resumed forward pass; all three read-outs are fused as a product of experts.
- The design enforces three requirements: (i) task-only context, (ii) no standalone model, and (iii) installation-time indexing with no training run for a new skill.
- The glance grafts its head at layer l*, chosen at the floor of the model's compression valley where matrix entropy bottoms out — roughly 70% of the way through the backbone — with gradients stopped at h_l* so only the two maps train and M stays frozen.
- At install, each skill is rendered once in a fixed prompt r(s) with one forward pass, storing a unit key per metadata-header and body token; at routing time each task token votes via hard max-similarity m_i(s) = max_j <q_i, d_sj>, contributing only to its top-k skills with k = min(10, max(3, round(0.1N))).
- The paper reports Gavel outperforming progressive-disclosure and retrieve-and-rerank pipelines adding up to 16B external parameters by up to 21.9 points across three public benchmarks and SkillTraj, and in a live harness Qwen3-32B loading the correct skill more often than far larger frontier models.
- SkillTraj, the accompanying benchmark, contains 372 simulated agent trajectories scoring a router at the moment a skill becomes needed under four noisy multi-turn context scenarios.
---
## Proposal overview
**Covers:** opening contribution bullets (pre-Section 2)

> "We propose Gavel (Glance And Verdict from a frozen LLM), a skill router that elicits routing from the frozen agent LLM's own forward passes and thus improves as the agent does, with no model beside it and no skill text in the context until one is chosen."

- Token-level glance: reads a mid layer through two linear maps against skill banks thinned to ε-covers with bounded distortion.
- Verdict: reads generative and discriminative evidence from a resumed forward pass.
- Fusion: all three read-outs combined as a product of experts.
- SkillTraj: 372 simulated trajectories, scored at the moment a skill becomes needed, under four noisy multi-turn scenarios.
- Headline result stated here: up to +21.9 points over progressive disclosure and retrieve-and-rerank pipelines with up to 16B external parameters; live harness has Qwen3-32B load the correct skill more often than far larger frontier models.

## Related work
**Covers:** Section 2

| Strand | What prior work does | Gavel's difference (per chunk) |
|---|---|---|
| Skill/tool selection | Progressive disclosure holds every skill's metadata in context (Anthropic, 2025; OpenAI, 2026a); retrieval stacks built over API pools (Qin et al., 2024a; Lumer et al., 2025), invoked mid-rollout (Fei et al., 2025), or trained on full skill documents (Zheng et al., 2026; Wang et al., 2026); ToolkenGPT (Hao et al., 2023) emits a tool as a token but trains one embedding per tool | Draws routing signal from the agent's own forward passes, with no skill text in context and no model beside the backbone; a new tool does not cost a training run |
| Reading information out of an LLM | Probing hidden states (Alain & Bengio, 2017; Belinkov, 2022); decoder-LLM text embeddings via fine-tuning (Wang et al., 2024; BehnamGhader et al., 2024) or prompting alone (Springer et al., 2025); GRIT (Muennighoff et al., 2025) unifies embedding and generation but fine-tunes the backbone; rerankers score by query likelihood (Sachan et al., 2022; Zhuang et al., 2023) or yes/no relevance judgments (Nogueira et al., 2020; Sun et al., 2023) | Turns these read-outs into a skill router on the frozen agent LLM itself |

## Problem setup and design principles
**Covers:** Section 3.1

- Skill library S = {s_1, ..., s_N}: each skill is a document with a metadata header (name and description) plus a body of instructions.
- Agent: a frozen LLM M decoding a rollout; at a routing point its context x holds the task (user request or mid-rollout execution state); the router observes x and S and decides which skill to load.
- Requirement (i) Task-only context: no skill text may enter context until one is chosen, because preloaded metadata disperses attention and hurts task work (Liu et al., 2024; Modarressi et al., 2025).
- Requirement (ii) No standalone model: selection should inherit the agent LLM's task-need judgment and improve as the agent does, with anything added lightweight (Shi et al., 2025; Kang et al., 2026).
- Requirement (iii) Installation-time indexing: skills are files dropped in a folder and public libraries hold tens of thousands that keep changing (Gao et al., 2026), so no training for a new skill.
- Architecture mapping: glance (Sections 3.2–3.3) ranks the full library by matching M's hidden states on the task against per-skill states from a single installation forward pass; verdict (Section 3.4) re-examines the shortlist with a few forward passes of M over skill and task together; Section 3.5 fuses the three read-outs as a product of experts.
- Notation: h_l(c) denotes layer-l hidden states of M on input c.

## The glance: token-level read-out
**Covers:** Section 3.2 (incl. Figure 2 and Eqs. 1–3)

> "The routing signal has to come out of the hidden states of M, which compress the input into its semantics (Skean et al., 2025) but entangle it with much that serves only the next token (Queipo-de Llano et al., 2026), so no native read-out ranks a library (Appendix A)."

- New attention head grafted onto frozen M: trained query map Wq and key map Ws, no value path, both reading one intermediate layer l*.
- Layer choice: floor of the model's compression valley where matrix entropy bottoms out; roughly 70% through on the authors' backbone; training the read-out at every depth confirms this unsupervised criterion (Appendix B).
- Intuition stated: Wq reads out of a task token's state the capability it asks for; Ws reads out of a skill token's state the capability it offers.
- Query side: task-token states h_l*(x)_i are a byproduct of decoding M performs anyway; each becomes a unit query q_i proportional to Wq h_l*(x)_i.
- Key side: at install, skill s is rendered once in fixed prompt r(s) (Appendix G), one forward pass run, and a unit key d_sj proportional to Ws h_l*(r(s))_j stored for every token j of metadata header and body; the bank {d_sj} is the head's key cache for the skill.
- Cross-sequence attention from live context into elsewhere-encoded documents carries no positional encoding.
- Hard-attention score per task token (Eq. 1): m_i(s) = max_j <q_i, d_sj>, as in late-interaction retrieval (Khattab & Zaharia, 2020).
- Training: Wq and Ws trained once, contrastively, with span mean m-bar(s) = mean_i m_i(s) as match score and a multi-positive contrastive loss (Eq. 2) at temperature tau; gradients stop at h_l* so M stays frozen.
- Routing-time voting (Eq. 3, not the training mean): each token contributes m_i(s) only to its top-k skills T_i, with recency-decay weights w_i and normalization keeping g on the trained-mean scale; k = min(10, max(3, round(0.1N))), i.e. 10 for any library of at least 100 skills. Rationale given: only a handful of task tokens point at the right skill and the rest bury them as span grows.
- Figure 2 pipeline (per caption): Install — Ws maps a new skill's layer-l* states to a key bank thinned by an ε-cover; Glance — Wq reads the same layer during decoding with per-token max-similarity votes ranking the library; Verdict — re-examines each shortlisted skill giving task likelihood L and yes/no log-odds V; Ruling — product of experts over glance and verdict, S = g + αL + γV, picks the skill to load.

## Compressing the skill bank (opening only)
**Covers:** Section 3.3 opening through Proposition 1 statement (chunk ends p. 5)

- Motivation: the glance trains nothing at install but stores a key per token, so the bank grows with total library length; much is redundant since a document dwelling on one capability leaves a cluster of near-parallel keys and every read-out passes through the Eq. (1) max, so one representative serves the cluster.
- Method opening: keep only subset C_s of D_s = {d_sj} with every discarded key within distance ε of a retained one.
- Proposition 1 (Distortion, proved in Appendix D): if C_s is an ε-cover of unit-norm bank D_s in Euclidean distance, then for every unit vector q, max_{d in D_s} <q,d> − ε ≤ max_{c in C_s} <q,c> ≤ max_{d in D_s} <q,d>. (Remainder of section beyond this point is not in this chunk.)
