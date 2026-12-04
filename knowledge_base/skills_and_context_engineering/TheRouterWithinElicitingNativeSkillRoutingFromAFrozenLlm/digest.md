> [[index|Wiki]] | [[summary|Summary]]
# The Router Within: Eliciting Native Skill Routing from a Frozen LLM — Digest

## 1. [[wiki/01-router-within-overview|The Router Within: Overview and Gavel Framing]]
**In one sentence:** The frozen agent LLM already carries the skill-routing signal in its own forward passes, so Gavel (Glance And Verdict from a frozen LLM) routes with only two trained linear maps and no skill text in context, outperforming progressive-disclosure and 1.2B–16B-parameter retrieve-and-rerank pipelines by up to 13.4 points on written tasks and up to 21.9 points mid-rollout on Qwen3-32B.
## Key points
- Skill choice is load-bearing: a well-chosen skill improves task performance while an ill-suited one leaves it worse off than no skill at all, and the choice hardens as public libraries reach tens of thousands of entries.
- Progressive disclosure (Claude Code, Codex) preloads every skill's name and description into the system prompt, so metadata crowds the context in proportion to the library; Codex caps skill metadata at 2% of the context window and routing accuracy still decays logarithmically with the number of skills.
- Retrieve-and-rerank (embedding model + reranker) keeps the context clean but moves selection outside the agent's capability, judging what a task needs less reliably than the agent LLM itself, especially amid noisy mid-rollout context, and it does not improve as the agent does.
- Gavel's glance scores the full library by matching the task's mid-layer states against a compact bank built by one forward pass per skill at installation, with the query map and key map as the only trained parameters (7.9M in total on Qwen3-32B).
- The verdict resumes each shortlisted skill's installation forward pass with the task appended and reads the model's own likelihood (how strongly the skill primes the task) plus its yes/no log-odds judgment, fusing glance + likelihood + judgment as a product of experts because all three read as the same log posterior of skill given task.
- Trained once on synthetic SkillRet query–skill pairs, Gavel transfers zero-shot to three public benchmarks plus the new 372-trajectory SkillTraj benchmark, leading the strongest 1.2B–16B pipeline by 13.4 points on SRA-Bench and 8.6–21.9 points across SkillTraj's four noisy multi-turn scenarios.
- In a bash-agent harness on Skill-Use, Gavel lets the 32B Qwen3-32B trigger the right skill more often than models of up to 1.6T parameters in Codex, and routing accuracy improves as the backbone does.

## 2. [[wiki/02-gavel-glance-and-verdict|Gavel: Glance and Verdict from a Frozen LLM]]
**In one sentence:** Gavel routes skills using only the frozen agent LLM's own forward passes — a token-level glance that ranks the full library plus a verdict that re-examines a shortlist — with no skill text in context until one is chosen and no model beside the backbone.
## Key points
- Gavel is defined as "Glance And Verdict from a frozen LLM": it elicits routing from the frozen agent LLM's own forward passes, so it improves as the agent does, with no beside-model and no skill text in context until one is chosen.
- The glance reads a mid layer through two trained linear maps (query map Wq and key map Ws, no value path) against per-skill key banks, and the verdict reads generative and discriminative evidence from a resumed forward pass; all three read-outs are fused as a product of experts.
- The design enforces three requirements: (i) task-only context, (ii) no standalone model, and (iii) installation-time indexing with no training run for a new skill.
- The glance grafts its head at layer l*, chosen at the floor of the model's compression valley where matrix entropy bottoms out — roughly 70% of the way through the backbone — with gradients stopped at h_l* so only the two maps train and M stays frozen.
- At install, each skill is rendered once in a fixed prompt r(s) with one forward pass, storing a unit key per metadata-header and body token; at routing time each task token votes via hard max-similarity m_i(s) = max_j <q_i, d_sj>, contributing only to its top-k skills with k = min(10, max(3, round(0.1N))).
- The paper reports Gavel outperforming progressive-disclosure and retrieve-and-rerank pipelines adding up to 16B external parameters by up to 21.9 points across three public benchmarks and SkillTraj, and in a live harness Qwen3-32B loading the correct skill more often than far larger frontier models.
- SkillTraj, the accompanying benchmark, contains 372 simulated agent trajectories scoring a router at the moment a skill becomes needed under four noisy multi-turn context scenarios.

## 3. [[wiki/03-glance-scoring-compression|Glance Scoring, Compression, Verdict, and Ruling]]
**In one sentence:** Compression with an ε-cover lowers each glance score by at most ε and inflates none, the verdict reads two native signals (mean log-likelihood L and yes/no log-odds V) from one frozen-model forward pass over skill plus task, and the ruling sums them as a product of experts S = g + αL + γV before experiments on Qwen3-32B show Gavel leading retrieval and full-pipeline routing on three benchmarks.
## Key points
- Compression lowers each glance score by at most ε and inflates none, and the vote of Eq. (3) inherits the bound for every skill clear of the top-k cuts (Appendix D).
- The cover is built by farthest-first traversal of a skill's keys (Gonzalez, 1985), retaining the key farthest from those already retained until every remaining key lies within ε of them.
- The retained set is also ε-separated, so its size is pinned between the covering and packing numbers of D_s at scale ε (Proposition 2, Appendix D), sizing a skill's bank by ε-distinguishable directions rather than length.
- Since compression coarsens the geometry the query map was trained against, W_q takes one short fine-tune against the training library's compressed banks under the same loss, with W_s and the keys frozen.
- The verdict appends the task to the installed render r(s) and reads L(s|x) (Eq. 4, mean task log-likelihood) and V(s|x) (Eq. 5, yes-over-no log-odds after fixed question u) from one forward pass, leaving the installation pass a reusable prefix.
- The ruling S(s|x) = g(s|x) + αL(s|x) + γV(s|x) (Eq. 6, Hinton 2002 product of experts) treats all three scores as estimates of the same log posterior log p(s|x) up to per-task shifts, with α and γ as exchange rates and tempering exponents fitted on validation data.
- Setup on frozen Qwen3-32B (read-out after block 45 of 64; W_q and W_s 7.9M parameters trained once at τ = 40 on 51,104 SkillRet training queries over 9,084 skills; ε = 0.83 shrinks banks ~8.5× at ≤1.6 points cost; (α,γ) = (1.0,0.025), Δ = 0.133, ~9 verdict candidates on average) is zero-shot on every other library.
- Gavel leads all three benchmarks at both stages by adjudicated Hit@1 (GPT-5.6 Sol (high) comparing committed skill vs. every gold in both orders): +3.8 points on SkillRet, +13.4 on SRA-Bench, +1.3 to 2.7 on Eval-Core over the strongest baseline, with the glance alone strongest at retrieval on SRA-Bench and Eval-Core and within a point of the best embedder on SkillRet.

## 4. [[wiki/04-projection-attention-notation|Baselines, Ablations, Mid-Rollout Routing, and End-to-End Deployment]]
**In one sentence:** External retrieve-and-rerank / progressive-disclosure pipelines (1.2B–16B parameters) fail to match the 7.9M-parameter agent-internal Gavel router, every one-at-a-time ablation drops below the full pipeline on every benchmark, and Gavel leads mid-rollout routing on SkillTraj by 8.6–21.9 points and reaches .909 trigger rate end-to-end on Skill-Use.
## Key points
- The untrained Qwen3-Embedding-8B fares well on Eval-Core and SRA-Bench (task-to-skill matching close to its web-scale retrieval training) but trails even far smaller trained embedders on SkillRet, whose conversational requests share little vocabulary with the skill body.
- Widely practiced pipelines place an external model of 1.2B to 16B parameters beside the agent against Gavel's 7.9M, yet "none of them closes the gap to a router read out of the agent itself."
- Ablations replace one design choice at a time and rerun three benchmarks: "Every replacement falls below the unmodified router on every benchmark (Figure 4)."
- SkillTraj is a new 372-trajectory multi-turn benchmark over a held-out SkillRet library of 6,660 skills, split into user request (116), tool evidence (106), agent plan (105), and wrong-skill recovery (45); Gavel "leads every scenario, by 8.6 to 21.9 points over the strongest other system."
- On SkillTraj, Gavel reads context in the agent's own forward pass with glance vote decay 𝑤𝑖 = 2^(−𝑎𝑖/64) where 𝑎𝑖 counts tokens between position 𝑖 and the decision point, so recent messages weigh most.
- In all four SkillTraj scenarios the larger Qwen3 models are better served by the clean last message than by the full context holding all usable evidence, and SkillRouter trained-pipeline models fall behind the larger untrained Qwen3 models furthest under full multi-turn noise.
- End-to-end in mini-swe-agent, a gate trained on SkillTraj decision points (positives) plus never-warranting trajectories (negatives) reads accumulated glance scores plus final-layer next-token state, fires after staying on for two consecutive tokens, and loads nothing if the verdict judges even the winner unfit (𝑉 < 0); on Skill-Use (177 executable tasks, 79 skills) Qwen3-32B + Gavel reaches .909 trigger versus .011 for Qwen3-32B with progressive disclosure alone.

## 5. [[wiki/05-routing-accuracy-results|Routing Accuracy Results]]
**In one sentence:** Gavel triggers the correct skill in more than 90% of live tasks, beats frontier models and retrieve-and-rerank pipelines, scales with backbone capability, and outperforms baselines by up to 21.9 points with only two trained linear projections.
## Key points
- Gavel "triggers the correct skill in more than 90% of the tasks" in a live harness, and "in another 5% the router holds its fire and loads nothing."
- In the live harness Gavel with Qwen3-32B loads the correct skill more often than frontier models of up to 1.6T parameters, and ahead of "every frontier model in Codex."
- Retrieve-and-rerank pipelines "load a skill on every trajectory whether one is needed or not," unlike Gavel which can load nothing.
- Across three public benchmarks and SkillTraj the native read-out "outperforms progressive disclosure and retrieve-and-rerank pipelines by up to 21.9 points."
- On SRA-Bench both the glance stage and the full Gavel form climb as the backbone grows in size and steps up in generation (Figure 6).
- On a 0.6B backbone Gavel "already beats the 32B under progressive disclosure," even though the 0.6B model "nearly always fails at picking from a metadata menu."
- On Qwen3.8-27B, picking from the metadata menu "still trails Gavel on the same backbone by 12.2 points."

## 6. [[wiki/06-related-work-references|Related Work References, Failed Native Read-outs, and Layer Selection]]
**In one sentence:** This chunk lists the tail of the references and Appendix A–B, showing three native-machinery read-outs that fail and fixing the glance as a single randomly-initialized trained map at layer 44, the entropy floor.
## Key points
- Native attention-key matching is unusable at full-library scale: best of 24 configurations reaches Hit@1 .001 on the 10,123-skill SkillRet validation library versus .918 for the trained glance, scores exact zeros on SRA-Bench, and falls below random ranking at recall@20.
- The same native key read-out scores only .099 when restricted to a 20-candidate shortlist (twice in-pool chance), and most of the loss comes from calibration because native scores are not comparable across documents encoded in separate sequences.
- Training a mixer over per-head scores makes a usable shortlist reranker but drops 7.6 points on the full library, is library-bound (losing 1.2 points on the fitted library and 24 on another), while equal-weight and non-negative mixtures collapse further.
- Native heads carry a real but faint signal (one to two orders of magnitude too faint): the best single head reaches .084 alone with stable head ranking across libraries, yet no a priori criterion finds the good ones — the head placing the most attention mass on the gold ranks 29th by retrieval.
- Initializing or shaping the glance from native heads hurts: native initialization ends 0.7 points below random, the six-head averaged shape 0.6 points below the single wide head, the two combined lose 4.6, and six randomly chosen heads beat the six the mixer weights highest by 1.3 points — so the glance stays a single randomly-initialized map.
- Replacing the hand-crafted decay `w_i` with 64 trained retrieval tokens fails: trained on the same corpus as the glance they learn a recency read-out on the most recent stretch rather than content-selective allocation, attributed to clean single-turn supervision where recency is sufficient, so the hand-crafted decay is kept.
- Layer 44 of 64 (output of block 45, ~70% depth) is selected as `l*` because median matrix-based entropy over 500 rendered skills collapses from 4.01 to 1.83 across one block and bottoms at layer 44, and the trained scan at layers 32, 44, 55, 58, 60, 63 ranks layer 44 first on R@20.
- Zero-shot raw cosine inverts that ranking: on a 4,000-document library layer 44 is second-worst of 34 banked depths (R@20 .503 versus .916 at layer 60, 44-point spread), showing compressed states at the entropy floor are readable only through trained projections.

## 7. [[wiki/07-training-details-projections|Training Details: The Two Projections]]
**In one sentence:** Two randomly initialized 768 × 5120 bias-free projections (7.9M parameters total) are trained on the SkillRet training split at fixed temperature τ = 40 and then Wq alone is fine-tuned against compressed keys.
## Key points
- The two projections Wq and Ws are 768 × 5120 matrices without bias, 7.9M parameters in all, initialized at random.
- Both are trained on the SkillRet training split with the loss of Section 3.2 at a fixed temperature τ = 40, in fp32.
- Optimization uses AdamW at a constant learning rate of 10−3 and weight decay 0.01 for 24,000 steps.
- Gradients stop at the backbone's states, which are computed once and stored.
- Each step packs up to 256 tasks, stopping once their gold and negative skills fill a budget of 200K tokens, and resamples the negatives from the rest of the library.
- During training a skill contributes at most 8,192 tokens of keys; at evaluation the only truncation is the 30,720-token serving budget (Appendix G).
- After the banks are compressed, Wq alone is fine-tuned against the compressed keys for a further 3,000 steps, with Ws and the banks frozen, using the same loss and optimizer at a learning rate of 10−4, chosen on the validation split.
- On the written-task benchmarks the vote weights wi of Eq. (3) are uniform, and the decay of Section 4.3 applies only mid-rollout.

## 8. [[wiki/08-benchmarks-skillret-sra-bench|Benchmarks: SkillRet, SRA-Bench, Eval-Core]]
**In one sentence:** Full skill bodies in the prompt help only on SRA-Bench at large context cost, while Gavel's full ruling (glance + likelihood + judgment) beats either verdict signal alone and beats a Qwen3-Embedding-8B replacement for the glance on every benchmark.
## Key points
- Full-body menus raise both scores by seven points only on SRA-Bench, whose entries are procedural web pages with uninformative titles; on SkillRet the adjudicated score falls by 2.2 points and on Eval-Core changes amount to one to three queries.
- Gavel stays 16 adjudicated points ahead on SRA-Bench and 10 on SkillRet in the body-menu comparison, and missing information does not explain remaining errors: on SkillRet the gold's complete body is in the prompt for 92% of queries, yet the picker chooses another skill in 29% of them.
- The context cost of bodies is large: the median prompt grows from 1.3K tokens to 28K–52K, and a single pick takes 26 to 124 seconds of prefill.
- The full ruling `g + αL + γV` scores highest on every benchmark in Table 3, ahead of the better single-signal variant by 1.9 adjudicated points on SkillRet, 3.8 on SRA-Bench, 4.6 on SkillTraj, and three queries on each Eval-Core pool.
- The likelihood carries SkillRet (+5.4 points over glance) where queries spell out the task in detail, while the judgment carries SRA-Bench and SkillTraj where the question is whether a procedural page or mid-rollout state calls for the skill; the likelihood lowers the glance by four queries on each Eval-Core pool.
- The verdict lifts the Qwen3-Embedding-8B shortlist by 9.0 adjudicated points on SkillRet, 24.4 on SRA-Bench, and 19.9 on SkillTraj, outscoring Qwen3-Reranker-8B on the same shortlist by 5.2, 11.2, and 8.6 points, yet stays behind Gavel by 2.9 on SkillRet, 2.2 on SRA-Bench, one query per Eval-Core pool, and 9.1 on SkillTraj.
- The glance's edge goes beyond accuracy: it reads states the agent produces as it decodes so the shortlist costs one sweep of the head over the bank, versus an embedder needing its own forward pass over every task, and the glance climbs with agent size (Section 4.5).

## 9. [[wiki/09-under-annotated-golds-examples|H.1 Under-Annotated Golds: Examples from All Three Benchmarks]]
**In one sentence:** Because each library holds more than one adequate skill document while annotations name only one, a router that returns a different but fully adequate skill is counted wrong by raw Hit@1, illustrated by one example per benchmark with adjudication lifting every system above its raw score.
## Key points
- The three libraries are collected from public skill repositories and the open web where the same capability routinely exists as more than one document, so a router returning a different but fully adequate skill than the annotated gold is counted wrong by raw Hit@1.
- SkillRet (mildest form — same skill twice): the library holds two skills named `mcp-builder` scraped from `@xenitV1/Antigravity-Workflows` and `@jscraik/Agent-Skills` with only the former annotated; for query `q-00425` (FieldNotes PostGIS MCP server) the router returns the other copy and the judge prefers it in both orders, calling the annotated gold "generic" with "outdated transport guidance".
- SRA-Bench (adequate skill among distractors): 636 curated skills are padded with 25,626 web-crawled distractor documents and only the curated set is annotated, yet distractors are real skill documents; for query `bigcodebench_00859` (SVM classification of iris with warn if accuracy < 0.9, warning action 'always', test size 0.33) the router returns distractor `web_22564` scikit-learn skill and the judge sides with it in all four comparisons over the two annotated golds.
- Eval-Core (extreme form — verbatim copy): in the 78K pool the gold skill `rdkit` appears a second time under a different identifier with word-for-word identical descriptions and bodies differing only marginally (4-gram Jaccard .92); the router returns the copy (`development/rdkit-sanand0-scientific-research`), raw Hit@1 counts a miss, and the judge's verdict opens with "Both documents provide essentially identical RDKit guidance".
- The next subsection reports, system by system, how far raw Hit@1 sits below the adjudicated score: adjudication lifts every system, and on every benchmark it lifts a baseline more than Gavel — progressive disclosure gains 21.1 points on SkillRet and 36.0 on Eval-Core easy against Gavel's 10.0 and 25.3, and on SRA-Bench the 8B pipeline gains 9.4 against 5.1.
- In every column of Tables 6–8 the raw Hit@1 of the full Gavel pipeline is above every other row's, including the four ablated variants; the judge sees only the task and the two documents, and a top-1 matching an annotated gold is credited without a judge call.
- Human validation on 200 judged pairs (50 per benchmark, stratified by benchmark and judge verdict, SkillTraj shortfall noted) agrees with the judge on the credit decision on 171 of 200 (86%); judge-two-order verdicts cross-tabulated as Committed-better 65 (42/18/5, agreement .646), Equal 68 (16/38/14, .559), Gold-better 67 (3/7/57, .851).
- Where judge and humans disagree they rarely point in opposite directions: on 132 pairs where the judge picked a side the human label lands opposite only 8 times; annotators would withhold credit on 19 pairs the judge credited and grant it on 10 the judge withheld (a lean toward generosity of 9 in 200), and the chunk treats human labels as a check only since serving a task can turn on a detail deep in a thousands-token document.

## 10. [[wiki/10-skilltraj-construction-examples|SkillTraj: Construction and Examples]]
**In one sentence:** SkillTraj builds test trajectories from held-out SkillRet skills via GPT-5.6 Sol dialogues with machine-checked routing points and blind admission/leakage screens, covering four routing scenarios each illustrated by a real excerpt.
## Key points
- Each trajectory starts from its gold skill drawn from the held-out SkillRet library of 6,660, with at most two trajectories per skill.
- The generator is GPT-5.6 Sol writing a full dialogue against a scenario brief in a plain tool-using assistant setting whose system prompt lists no skills.
- Each trajectory spans two to eight user turns and up to five tool calls with their results, plus machine-checkable anchors (marked routing point and, when inside an assistant message, the verbatim sentence that creates it).
- Programmatic checks require the sentence to appear exactly in the message and the prefix up to the routing point to tokenize identically to the full rendering, so the point is a real token position of the live context.
- Blind admission by Claude Sonnet 4.6 sees only prefixes truncated at the point under test, judges before-versus-after views independently in random order, and requires the need to exceed a generic assistant or depend on the skill's specific mechanisms, with the gold solving it among nine nearest library neighbors (identities hidden) or the trajectory dropped / neighbor recorded as second gold.
- Leakage screening bans the gold's name and variants outright, runs n-gram and longest-common-substring checks against the gold's body over every message, tool argument, and tool result, sends long verbatim overlap to blind audit, and regenerates any failure from scratch, never patched.
- Four scenarios are walked with a real excerpt each: user request (routing point closes a user turn), tool evidence (need revealed by a tool result), agent plan (routing point is a mid-message sentence's final token with no new user/tool information), and wrong-skill recovery (wrong neighbor SKILL.md loaded verbatim, failed application, then recovery sentence as routing point).

## 11. [[wiki/11-task-example-employee-onboarding|Live Gate Firings: Worked Task Examples]]
**In one sentence:** Live rollout transcripts show Gavel's gate firing mid-task at the moment of need to load the correct skill — pdftk for W-4 filling, vercel-ai-sdk for SDK migration, pdf-editing-14 for PDF edits, and two skills for connector hardening — while the progressive-disclosure baseline rarely triggers on its own and Gavel's routing cost stays small and off-path.
## Key points
- W-4 onboarding: after `pdftk forms/fw4.pdf fill_form employee_w4.fdf` fails and `find` locates the form in `./assets/SF`, the gate fires, loads `pdftk-server` (gold), and the restarted turn re-issues `fill_form` on the found path saving unflattened editable output.
- SDK migration: the gate fires mid-sentence on the product review endpoint task, loads `vercel-ai-sdk` (gold), and the edit replaces v5 `generateObject` with `generateText` plus an `Output.object` schema while preserving validation and JSON contract.
- PDF editing: the deepest fire comes 100+ tokens into the message midway through an email address, loads `pdf-editing-14` (gold), and the restarted turn builds a PyMuPDF script replacing text at original position and redacting with white fill.
- Connector hardening: two fires on one task load `power-platform-mcp-connector-suite` (gold) on the first decoded word and then `api-security-best-practices` (not gold) when the OAuth block scrolls into context, together shipping the hardened package with security note.
- Progressive-disclosure baseline with Qwen3-32B reads a skill on only 2 of 175 tasks needing one, but forcing the first action to read the listed skill raises score to .834 versus .909 with Gavel, showing the failure is the unprompted decision to consult a skill.
- Cost model: `C_Gavel = m × 9 × (100 + 1,895 + 239) × $4/10^6 ≈ $0.080 m` independent of `n` and `T`, versus `C_PD ≈ $4 × 10^-5 nT`, so three firings cost $0.24 against $0.25 for a 100-skill menu over 50 calls, with Gavel cheaper once `n` exceeds ~2,000 `m/T`.
- Latency/window: verdict is nine ~2.2K-token prefills batched in ~half a second per firing (less with KV-cached skill prefixes) off-path, while progressive disclosure attends over the 100n-token menu at every decoded step and occupies finite context, dispersing attention.

## 12. [[wiki/12-routing-behind-cloud-api|Routing Behind a Cloud API]]
**In one sentence:** Gavel moves to a hosted-API setting by having the provider host the router, shipping the once-trained projections with the model and running glance and verdict inside the provider's existing prefill path so only skills at install time and the routing decision per call cross the API.
## Key points
- Experiments run the backbone locally, while many agents call it through a hosted API, motivating a provider-hosted deployment of Gavel.
- The two projections are trained once per model on a corpus of task–skill pairs with a contrastive loss.
- The trained projections are shipped with the model the way a tokenizer is.
- A client uploads its skills and the provider builds the compressed bank from them in one forward pass each, as it would write a prompt cache.
- On each call the glance runs inside the prefill the provider already performs, reading the hidden states beside the KV cache it keeps for those tokens.
- The verdict then prefills the shortlisted skills off-path, with each skill prefix served from the prompt cache.
- The response carries the chosen skill, or nothing when the verdict abstains, and the gate runs in the same place from the same states.

## The argument in five moves
1. Skill routing is load-bearing and current designs tax it: progressive disclosure crowds context with metadata and decays with library size, while retrieve-and-rerank outsources judgment to weaker external models that do not improve with the agent.
2. Gavel instead elicits routing from the frozen agent LLM itself: a token-level glance grafts a trained query/key head at the compression-valley layer to rank the full library, and a verdict re-examines only the shortlist under full attention via likelihood and yes/no log-odds, fused as a product of experts.
3. Making this practical requires trained (not native) projections at the entropy floor, ε-cover compression with bounded distortion, and a ruling whose coefficients temper each expert; ablations confirm every piece is needed and full-body menus or embedder swaps cannot match it.
4. The claim is tested on written tasks, noisy mid-rollout trajectories, and live rollouts with adjudicated scoring for under-annotated golds: Gavel leads by 3.8–13.4 points on written benchmarks, 8.6–21.9 points on SkillTraj, and reaches .909 trigger on Skill-Use, scaling with backbone size where external pipelines stall.
5. Because the router reads states the agent already computes and costs only off-path verdict prefills, it deploys live behind a gate and behind a cloud API with small cost and latency, leaving open whether the same read-out routes tools, memories, or MCP servers.
