---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: The Router Within: Eliciting Native Skill Routing from a Frozen LLM

### Q1. Why is skill routing load-bearing, and how do the three designs differ?

> [!tip]- Answer
> A well-chosen skill improves task performance while an ill-suited one leaves it worse than no skill at all, and the choice hardens as public libraries reach tens of thousands of entries. Progressive disclosure preloads every skill's name and description into context so metadata crowds the window and accuracy decays logarithmically, while retrieve-and-rerank keeps context clean but outsources judgment to a weaker external embedder plus reranker. Gavel instead elicits routing from the frozen agent LLM's own forward passes with only two trained linear maps and no skill text in context until one is chosen. See [[wiki/01-router-within-overview|The Router Within: Overview and Gavel Framing]].

### Q2. What are Gavel's three design requirements and its glance mechanism?

> [!tip]- Answer
> Gavel enforces task-only context, no standalone model, and installation-time indexing with no training run for a new skill, so it improves as the agent does. The glance grafts a head at layer l* reading mid-layer states through query map Wq and key map Ws with no value path, storing one unit key per metadata-header and body token from a single installation forward pass. Each task token votes via hard max-similarity m_i(s) = max_j <q_i, d_sj>, contributing only to its top-k skills with k = min(10, max(3, round(0.1N))). See [[wiki/02-gavel-glance-and-verdict|Gavel: Glance and Verdict from a Frozen LLM]].

### Q3. How does epsilon-cover compression bound distortion, and how is the ruling formed?

> [!tip]- Answer
> Keeping only subset C_s with every discarded key within distance epsilon of a retained one lowers each glance score by at most epsilon and inflates none, with the Eq. (3) vote inheriting the bound for skills clear of top-k cuts. The cover is built by farthest-first traversal until every key lies within epsilon, sizing each bank by epsilon-distinguishable directions, after which Wq alone takes one short fine-tune against compressed banks with Ws frozen. The ruling S(s|x) = g + alpha L + gamma V fuses glance, mean task log-likelihood L, and yes-over-no log-odds V as a product of experts, with (alpha, gamma) = (1.0, 0.025) and shortlist margin Delta = 0.133 yielding about nine verdict candidates. See [[wiki/03-glance-scoring-compression|Glance Scoring, Compression, Verdict, and Ruling]].

### Q4. What do the baselines, ablations, and mid-rollout SkillTraj results show?

> [!tip]- Answer
> Widely practiced pipelines place a 1.2B to 16B external model beside the agent against Gavel's 7.9M parameters, yet none closes the gap to a router read out of the agent itself. Every one-at-a-time ablation — glance to Jina-ColBERT-v2, product of experts to pointwise rerank, verdict to body likelihood, verdict to progressive disclosure — falls below the unmodified router on every benchmark. On the 372-trajectory SkillTraj benchmark Gavel leads every scenario by 8.6 to 21.9 points using vote decay w_i = 2^(-a_i/64), and end-to-end in mini-swe-agent it reaches .909 trigger versus .011 for Qwen3-32B with progressive disclosure alone. See [[wiki/04-projection-attention-notation|Baselines, Ablations, Mid-Rollout Routing, and End-to-End Deployment]].

### Q5. How does Gavel scale with backbone capability in live rollouts?

> [!tip]- Answer
> In the live harness Gavel triggers the correct skill in more than 90% of tasks and holds its fire in another 5%, letting Qwen3-32B load the correct skill more often than frontier models of up to 1.6T parameters in Codex. On SRA-Bench both the glance stage and full Gavel climb as the backbone grows in size and steps up in generation, with a 0.6B Gavel already beating 32B progressive disclosure and Qwen3.8-27B menu picking trailing same-backbone Gavel by 12.2 points. The paper closes by leaving open whether the same read-out also routes tools, memories, or MCP servers from the agent's own forward passes. See [[wiki/05-routing-accuracy-results|Routing Accuracy Results]].

### Q6. Why do native read-outs fail, and why is layer 44 selected?

> [!tip]- Answer
> Native attention-key matching reaches only Hit@1 .001 on the 10,123-skill SkillRet validation library versus .918 for the trained glance, scores exact zeros on SRA-Bench, and a trained mixer over per-head scores is library-bound, so the glance stays a single randomly initialized map. Initializing or shaping from native heads hurts by 0.6 to 4.6 points, and 64 trained retrieval tokens learn only recency, so the hand-crafted decay is kept. Layer 44 of 64 is chosen as l* because median matrix-based entropy collapses from 4.01 to 1.83 across one block and bottoms there, and the trained scan at layers 32, 44, 55, 58, 60, 63 ranks it first on R@20. See [[wiki/06-related-work-references|Related Work References, Failed Native Read-outs, and Layer Selection]].

### Q7. How are the two projections trained and repaired after compression?

> [!tip]- Answer
> Wq and Ws are 768 x 5120 bias-free matrices totaling 7.9M parameters, initialized at random and trained on the SkillRet training split with the Section 3.2 loss at fixed temperature tau = 40 in fp32. Optimization uses AdamW at constant learning rate 1e-3 and weight decay 0.01 for 24,000 steps with gradients stopped at backbone states computed once and stored, packing up to 256 tasks per step under a 200K-token budget with resampled negatives. After banks are compressed, Wq alone is fine-tuned against compressed keys for 3,000 steps at 1e-4 with Ws frozen, while written-task votes use uniform wi and mid-rollout decay applies only mid-rollout. See [[wiki/07-training-details-projections|Training Details: The Two Projections]].

### Q8. When do full bodies help, and what do the verdict-signal ablations show?

> [!tip]- Answer
> Full-body menus raise both scores by seven points only on SRA-Bench whose procedural pages have uninformative titles, while hurting SkillRet adjudicated score by 2.2 points and costing 28K-52K median prompt tokens with 26 to 124 seconds of prefill. The full ruling g + alpha L + gamma V tops every benchmark, with likelihood carrying SkillRet where queries spell out detail and judgment carrying SRA-Bench and SkillTraj where the question is whether a page or rollout state calls for the skill. Replacing the glance with Qwen3-Embedding-8B still trails Gavel by 2.2 to 9.1 points despite the verdict lifting that shortlist well above Qwen3-Reranker-8B. See [[wiki/08-benchmarks-skillret-sra-bench|Benchmarks: SkillRet, SRA-Bench, Eval-Core]].

### Q9. Why is raw Hit@1 under-annotated, and how is adjudication validated?

> [!tip]- Answer
> Each library holds more than one adequate skill while annotations name only one, so raw Hit@1 counts a fully adequate different skill as wrong, shown by duplicate mcp-builder on SkillRet, adequate distractor web_22564 on SRA-Bench, and a verbatim rdkit copy on Eval-Core. Adjudication by GPT-5.6 Sol comparing committed versus every gold in both orders lifts every system, and in every column the raw Hit@1 of full Gavel still sits above every other row including ablations. Human validation on 200 judged pairs agrees on the credit decision in 171 of 200 (86%), with opposite-side disagreement on only 8 of 132 decisive pairs. See [[wiki/09-under-annotated-golds-examples|H.1 Under-Annotated Golds: Examples from All Three Benchmarks]].

### Q10. How is SkillTraj constructed to test mid-rollout routing without leakage?

> [!tip]- Answer
> Each trajectory starts from a gold drawn from the held-out 6,660-skill SkillRet library with at most two trajectories per skill, generated by GPT-5.6 Sol in a plain tool-using setting whose system prompt lists no skills over two to eight user turns and up to five tool calls. Blind admission by Claude Sonnet 4.6 judges before-versus-after prefixes independently in random order and requires the need to exceed a generic assistant with the gold solving it among nine hidden neighbors. Leakage screening bans the gold name, runs n-gram and longest-common-substring checks over every message and tool artifact, and regenerates any failure from scratch across user-request, tool-evidence, agent-plan, and wrong-skill-recovery scenarios. See [[wiki/10-skilltraj-construction-examples|SkillTraj: Construction and Examples]].

### Q11. What do live gate firings show about timing, abstention, and cost?

> [!tip]- Answer
> Transcripts show the gate firing at the moment of need — pdftk-server after find locates the form, vercel-ai-sdk mid-sentence on migration, pdf-editing-14 over 100 tokens into a message, and two fires for connector hardening — while Qwen3-32B with progressive disclosure reads a skill on only 2 of 175 tasks. If the verdict judges even the winner unfit (V < 0) Gavel loads nothing, and forcing the baseline's first action to read still reaches only .834 versus .909 with Gavel. Cost is C_Gavel ~ $0.080 m independent of library size n and calls T versus C_PD ~ $4e-5 nT, with verdict prefills batched off-path in about half a second and never entering the context window. See [[wiki/11-task-example-employee-onboarding|Live Gate Firings: Worked Task Examples]].

### Q12. How does Gavel deploy behind a cloud API?

> [!tip]- Answer
> Experiments run the backbone locally, so the provider hosts the router by shipping the once-trained projections with the model the way a tokenizer is shipped. A client uploads its skills and the provider builds the compressed bank in one forward pass each as it would write a prompt cache. On each call the glance runs inside the prefill the provider already performs beside the KV cache, the verdict prefills the shortlist off-path from cached skill prefixes, and the response carries the chosen skill or nothing when the verdict abstains. See [[wiki/12-routing-behind-cloud-api|Routing Behind a Cloud API]].

### Q13. Should a team with a large changing skill library adopt Gavel over progressive disclosure or retrieve-and-rerank?

> [!tip]- Answer
> Yes, when routing must scale without crowding context or freezing to an external model: adopt Gavel's frozen-backbone glance plus verdict with epsilon-cover banks, since it leads the strongest 1.2B-16B pipelines by up to 13.4 points written and 21.9 points mid-rollout while improving with backbone size. Do not keep metadata-only menus or pure embedder shortlists by default, given logarithmic decay with library size, information loss on body-dependent tasks, and inability to abstain. Re-validate gate timing and verdict calibration on the team's own rollouts first, especially for tool, memory, or MCP-server routing beyond skills. See [[wiki/05-routing-accuracy-results|Routing Accuracy Results]].
