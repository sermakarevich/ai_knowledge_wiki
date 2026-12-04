> [[index|Wiki]] | [[summary|Summary]]

# SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents — Digest

## 1. [[wiki/01-selective-skill-exposure-overview|Selective Skill Exposure Overview]]

**In one sentence:** SkillBrowser is proposed as a Meta-Skill-managed framework for Selective Skill Exposure (SSE) — exposing relevant procedural skill content on demand via capability-need identification and targeted queries — because progressive disclosure pollutes context with growing metadata and static retrieval misaligns with emergent needs while injecting unnecessary skills.

- Selective Skill Exposure (SSE) is defined as exposing the procedural support needed for a task while avoiding unnecessary skill information that may disrupt the agent's reasoning.
- Skills are distinguished from callable tools: loaded skills contribute instructions directly to the agent's working context and can therefore influence its subsequent reasoning, including auxiliary resources such as scripts or references.
- Progressive disclosure exposes lightweight metadata (typically skill names and descriptions) before loading details on demand, but its globally exposed metadata still grows with the repository, consuming context budget, introducing semantic noise, and potentially preventing access to the required skill.
- Static skill retrieval selects a small subset from an external repository, but it is misaligned when the initial user request is noisy or when the needed capability only emerges after reasoning begins, and its injected contents may interfere with tasks the agent could otherwise solve correctly.
- SkillBrowser enables the agent to identify current capability needs, formulate targeted queries, and selectively load skills on demand under Meta-Skill management.
- Across six SRA-Bench subsets and five LLMs, SkillBrowser improves aggregate accuracy over static retrieval and LLM-based selection, including multi-step tool use, and mitigates accuracy degradation on already-solvable instances.
- Benefits remain model- and task-dependent, with under-invocation of useful skills and additional latency as key limitations, demonstrating the viability of Meta-Skill-managed access for scalable skill repositories.

## 2. [[wiki/02-motivating-example|Motivating Example (Figure 1)]]

**In one sentence:** Figure 1 contrasts progressive disclosure (distracted by excessive Skill metadata) and static retrieval (misled by a noisy user query) with SKILLBROWSER, where the agent formulates a capability-oriented query and loads the required Skill on demand to reach a correct solution.

- Figure 1(a): progressive disclosure exposes excessive Skill metadata to the agent and distracts it from loading the required Skill.
- Figure 1(b): static retrieval is misled by a noisy user query and fails to surface the required Skill.
- Figure 1(c): SKILLBROWSER lets the agent formulate a capability-oriented query and retrieve the required Skill on demand, enabling a correct solution.
- SKILLBROWSER is a Meta-Skill-managed framework for selective Skill exposure over large Skill repositories, changing access from passive exposure to agent-controlled acquisition.
- The agent can decide whether external Skills are needed, formulate structured capability-oriented queries, and load retrieved Skill contents on demand during problem solving.
- Selective Skill Exposure is formulated as exposing only the information necessary for the agent's current solving need, avoiding both irrelevant metadata and unnecessary procedural contents.
- The chunk identifies two complementary failures of existing paradigms: metadata-level context pollution under progressive disclosure and capability misalignment or unnecessary Skill exposure under static retrieval.

## 3. [[wiki/03-retrieval-accuracy-skillgrep-baseline|Retrieval Accuracy and SkillGrep R@5 Baseline]]

**In one sentence:** Progressive disclosure degrades as more skill descriptions are exposed and static query-based retrieval recalls the gold skill poorly, so the paper argues for Selective Skill Exposure driven by the agent's current capability need.

- Increasing the number of exposed skill descriptions (K) consistently reduces the agent's ability to load the required skill, measured by downstream accuracy and gold-skill loading rate (Gold Load).
- On MEDICALBENCH, Qwen3-8B's Gold Load decreases from 76.1 at K = 4 to 48.7 at K = 32, with accuracy dropping from 68.6 to 58.6 when only K changes.
- On THEOREM QA, Qwen3.6-Plus's Gold Load drops from 71.2 at K = 4 to 7.1 at K = 512.
- The degradation under fixed task instances, backbone model, and target skill reveals metadata-level context pollution: progressive disclosure reduces full-content exposure but does not provide scalable selective access.
- Under a fixed library size of K = 16 / N = 16, agent-side identification from candidate descriptions achieves near-perfect reliability, while SkillGrep static retrieval reaches only 31.7 Recall@5 on LOGIC BENCH and 32.1 on CHAMP.
- The gap shows stronger matching alone is insufficient because the original query may describe task context or final objectives rather than the intermediate capability needed during solving.
- Selective Skill Exposure is therefore formulated as: skill contents should be introduced according to the agent's current capability need, rather than through global metadata exposure or one-shot query-based retrieval.

## 4. [[wiki/04-methods-when-skill-is-needed|Methods: When a Skill Is Needed]]

**In one sentence:** SkillBrowser separates offline SkillGrep repository maintenance from an online Meta-Skill loop in which the agent invokes capability-oriented retrieval only when its current solving state requires external procedural support, approximating the ideal state-dependent exposure that progressive disclosure and static retrieval cannot represent.

- SkillBrowser splits scalable repository maintenance (offline SkillGrep searchable library) from online skill acquisition (reusable Meta-Skill lets the solving agent request and load external skills only when needed).
- Ideal exposure is state-dependent: `zi* ∈ {0,1}` (Eq. 2) indicates whether external skill contents should be introduced, and `Ei* = ∅` when `zi* = 0` versus `F(Sneed)` when `zi* = 1` (Eq. 3), where `Sneed ⊆ S` provides the required capability.
- Progressive disclosure (`Emeta^PD = {mj}_{j=1}^N`, Eq. 4) conditions selection on exposed repository metadata, while static retrieval (`ESR = F(R(P,S,k))`, Eq. 5) exposes contents retrieved from the initial task query; neither represents the state-dependent ideal `Ei*`.
- The Meta-Skill `s*` imposes no separate retrieve-or-not decision stage: the agent proceeds with ordinary inference and interaction and invokes SkillGrep whenever a capability need arises, constructing a structured query `qi = QM(P, ci-1; s*)` (Eq. 6) for the current context rather than repeating the task request.
- Actual SkillBrowser exposure is `Ei^SB = F(R(qi,S,k))` on invocation and `∅` otherwise (Eq. 7), and SkillGrep approximates the needed set as `Sbi = R(qi,S,k) ≈ Sneed` (Eq. 8) via hybrid lexical plus semantic matching with ranking fusion returning top-k.
- SkillGrep builds offline searchable representations from each raw skill's metadata and instructional content — capability descriptions, usage conditions, representative queries, original instructions — preserving original contents while giving heterogeneous skills a shared retrieval interface.
- The chunk's experimental-setup fragment evaluates on six SRA-Bench subsets (THEOREM QA, LOGIC BENCH, CHAMP, MED CALC BENCH, BIG CODE BENCH, TOOL QA) with a fixed repository of 26,262 candidate skills and five LLMs (Qwen3-8B, Qwen3.6-Plus, GLM-5.1, GPT-5.4-mini, Gemini-3.1-Flash-Lite).

## 5. [[wiki/05-skillbrowser-meta-skill-method|SkillBrowser Meta-Skill Method]]

**In one sentence:** SkillBrowser combines Meta-Skill-managed access with SkillGrep retrieval, exposing retrieved Skill contents only when the agent decides procedural support is needed, and outperforms static retrieval baselines while remaining below Gold Exposure on aggregate paired comparisons.

- SkillBrowser combines Meta-Skill-managed access with SkillGrep retrieval, changing both query formulation and exposure timing relative to Static SkillGrep which shares the same backend.
- Static BM25 and Static SkillGrep retrieve from the initial task query and expose contents before solving; LLM Selection follows the SR-Agent baseline selecting from a precomputed BM25 top-50 candidate set.
- Gold Exposure directly provides the annotated gold Skill as a relevance-controlled reference, not a performance upper bound, and is surpassed by SkillBrowser in 13 of 30 settings.
- Dense retrieval uses bge-base-en-v1.5 with mean pooling and L2 normalization, retrieval evaluation uses k = 5, and multi-view/fusion weights plus abstention threshold were set by grid search on the development set.
- Selective Skill Exposure is diagnosed with Beneficial Exposure Rate (BER) on skill-beneficial instances and Unnecessary Exposure Rate (UER) on skill-unnecessary instances, each defined as the fraction receiving retrieved Skill contents.
- SkillBrowser beats Static BM25 in 26 of 30 settings and Static SkillGrep in 23 with one tie, with consistent gains on THEOREM QA, MEDCALC BENCH, and TOOL QA but losses remaining on CHAMP and LOGIC BENCH.
- On valid paired predictions pooled across six datasets, SkillBrowser improves over Static SkillGrep (78.59% vs. 74.64%; N = 11,736; p = 1.46 × 10−28) and LLM Selection (75.93% vs. 72.82%; p = 4.41 × 10−10), while remaining below Gold Exposure (78.59% vs. 80.52%; p = 1.49 × 10−8).
- Component analysis finds replacing BM25 with SkillGrep under static exposure improves average accuracy by 3.38 points (largest on LOGIC BENCH +5.12 and MEDCALC BENCH +4.30), while Meta-Skill-managed exposure with BM25 fixed gives a modest average gain with clearest benefit on MEDCALC BENCH (+3.00 points).

## 6. [[wiki/06-exposure-accuracy-tradeoff|Exposure vs Accuracy Tradeoff]]

**In one sentence:** Selective exposure via SkillBrowser lowers skill exposure relative to static SkillGrep (100%) while improving accuracy on skill-beneficial instances and mitigating degradation on already-solvable instances, with Meta-Skill + SkillGrep giving the strongest overall configuration despite task-dependent losses and added latency.

- Table 3 aggregates four diagnostic benchmarks (TheoremQA, LogicBench, CHAMP, MedCalcBench), comparing full SkillBrowser pipeline (SB.) against static SkillGrep retrieval (SG.), with blue-shaded bold values indicating better accuracy between the two methods.
- On Skill-Beneficial instances (exposure up, accuracy up), SB. exposure ranges 30.3–84.0% versus SG. 100.0%, e.g. Qwen3-8B 74.9% exposure / 67.1% accuracy, GLM-5.1 84.0% / 85.3%, GPT-5.4-mini 30.3% / 46.2%, Gemini-3.1-Flash-Lite 34.0% / 26.2%.
- On Skill-Unnecessary instances (exposure down, accuracy up), SB. exposure is 43.4–88.2% versus SG. 100.0% but accuracy is higher, e.g. Qwen3-8B 66.5% exposure / 95.2% accuracy vs 85.4%, and Qwen3.6-Plus 77.4% / 99.1% vs 95.8%.
- Combining Meta-Skill-managed exposure with SkillGrep (Meta + SG., the full SkillBrowser framework) improves over Static + SkillGrep by 1.76 points on average, concentrated on THEOREM QA (+3.88) and MED CALC BENCH (+4.46), with small drops remaining on LOGIC BENCH and CHAMP (−2.60 points on CHAMP).
- Retrieval ablations over the same 26,262-Skill corpus show SkillGrep leads SRA-Bench BGE, TF–IDF, BM25, and Contriever baselines on all six reported retrieval metrics (Appendix D), with GoldHit@5 dropping from 0.623 to 0.463 without dense retrieval and to 0.462 without capability/type signals.
- Across five models with 100 valid ToolQA trajectories each, SkillBrowser makes 383 retrieval calls on 500 trajectories (0.766 calls per trajectory), each searching trajectory invoking SkillGrep exactly once and loading five candidates (3.83 loaded Skills per trajectory), with 278/383 calls retrieving a gold Skill (72.6%).
- Selective access does not imply uniformly lower cost or latency: for GLM-5.1 combined input/output token use is lower on three of six benchmarks and higher on the other three, whereas measured latency is higher on all six, and LLM Selection latency excludes its precomputed BM25 retrieval stage.

## 7. [[wiki/07-references-author-fragment|References Fragment, Limitations, and SkillGrep Indexing Start]]

**In one sentence:** This chunk states SkillBrowser's limitations around imperfect need recognition, a fixed-repository six-subset evaluation, and asymmetric latency measurement, followed by a long references list and the opening of Appendix A defining SkillGrep's indexed skill representation.

- SkillBrowser depends on imperfect capability-need recognition, and models may under-invoke useful skills on problems resembling ordinary internal reasoning, especially LogicBench and CHAMP.
- The beneficial/unnecessary partitions are model- and outcome-dependent diagnostics, not intrinsic necessity labels, and they omit two reference-outcome groups plus variability across repeated runs.
- Future work named in the chunk is improving need recognition through targeted training, preference optimization, or uncertainty modeling.
- The six-subset evaluation includes multi-step ToolQA interactions but uses a fixed repository, so it does not test continual skill addition, removal, updating, persistent cross-session reuse, or long-horizon interaction with an evolving repository.
- A static corpus isolates exposure behavior from indexing, versioning, and invalidation, and while the separation between agent interface and offline index could support dynamic repositories, this extensibility has not been evaluated.
- Retrieval adds latency and token savings depend on the task, while the LLM Selection timing excludes precomputed BM25 retrieval so reported latency is not a fully symmetric online-system comparison, and pooled significance tests do not establish the truncated claim.
- SkillGrep is introduced as the retrieval tool used by SkillBrowser to map an agent-generated retrieval intent to task-relevant skills, with Appendix A covering repository construction, query representation, hybrid retrieval procedure, and compatibility-aware selection.
- SkillGrep operates over an indexed skill repository where each skill is represented as the pair `sj = (mj, fj)` in equation (9), with Section A.1 titled "Retrieval-Oriented Skill Indexing".

## 8. [[wiki/08-structured-metadata-detail|Structured Metadata, Retrieval Intent, and Hybrid Retrieval Views]]

**In one sentence:** Each skill is split into structured retrieval metadata `mj` with searchable views `Vj` and full instructional content `fj`, matched against a structured retrieval intent `qi` using lexical, sparse multi-view, and dense multi-view signals.

- Each skill is represented as `mj` (structured metadata used for retrieval) plus `fj` (full instructional content retained for downstream application).
- Metadata includes skill description, capability annotations, usage conditions, representative positive examples, tags, interaction information, and optional input/output information.
- Each skill has searchable views `Vj = {vjdesc, vjcap, vjuse, vjex, vjschema, {vj,l sec}l}` (Eq. 10), with failure-mode / contraindication / non-applicability sections excluded from positive views and retained as negative evidence for compatibility-aware scoring.
- The structured retrieval intent `qi = (qitext, qictx, Cireq, Cides, Ii, Oi, Pi+, Pi-, Γi)` (Eq. 11) is generated by the agent through the meta-skill; lexical retrieval concatenates all non-empty fields while dense retrieval decomposes it into aligned semantic groups (Eq. 12).
- Lexical retrieval scores `slex(j) = BM25(qi, Concat(Vj))` (Eq. 13) to capture exact matches such as method names, formula names, software libraries, tools, and domain-specific terminology.
- Sparse multi-view retrieval computes per-view `svsp(j) = Cos(TFIDF(qi), TFIDF(vj))` (Eq. 14) and aggregates as `ssp(j) = sum wv ssp^v(j) / sum wv` (Eq. 15) with weights 1.4 capability, 1.2 usage/examples, 1.1 schema, 0.7 content section, 1.0 otherwise (Eq. 16).
- Dense multi-view retrieval embeds query groups and views with a `bge-base-en-v1.5` encoder as `sgde(j) = Cos(Enc(qig), Enc(vjg))` (Eq. 17) and aggregates as `sde(j) = 0.25 sdesc_de + 0.35 scap_de + 0.20 suse_de + 0.10 sschema_de + 0.10 ssec_de` (Eq. 18) using L2-normalized mean-pooled representations.

## 9. [[wiki/09-ranking-fusion-candidate-selection|Ranking Fusion and Candidate Selection]]

**In one sentence:** Each retrieval path's ranked list is combined with reciprocal rank fusion into an initial candidate pool augmented by explicit capability/type overlaps, then re-scored with compatibility penalties and filtered by threshold/top-k with abstention when no valid skill remains.

- Each retrieval path produces a ranked list combining BM25 ranking, sparse-view rankings, and dense-view rankings via reciprocal rank fusion.
- Fusion score is `s_rrf(j) = sum_{l in L} 1 / (60 + rank_l(j))` (19), where `L` contains all available retrieval rankings.
- Highest-ranked skills under `s_rrf` form an initial candidate pool, plus skills that explicitly overlap with requested capabilities or specified input/output types are added so structured requirements are not discarded for low general-retrieval rank.
- Final ranking score is `S(j) = α_lex s̄_lex(j) + α_sp s_sp(j) + α_de s_de(j) + α_rrf s̄_rrf(j) + α_cap s_cap(j) + α_use s_use(j) + α_in s_in(j) + α_out s_out(j) − α_pen (p_contra(j) + p_neg(j) + p_hard(j))` (20).
- Default weights are `α_lex = 0.2, α_sp = 0.1, α_de = 10.0` and `α_rrf = 0.2, α_pen = 1.0` (21), while `α_cap = α_use = α_in = α_out = 0` (22); those structured signals are still used for candidate inclusion, compatibility diagnosis, and hard-mismatch detection.
- Penalties are `p_contra` for query-matched contraindications, `p_neg` for exclusions in retrieval intent, and `p_hard` for explicit conflicts including missing required capabilities, incompatible input types, and violated readability or execution constraints.
- Candidates not exceeding a configurable minimum threshold are removed, remaining candidates are sorted by `S(j)`, and SKILLGREP returns top-k skill cards with identifiers, descriptions, matched capability signals, available sections, and score breakdowns for the subsequent skill-use stage.
- The tool abstains when no valid skill can satisfy an explicit hard requirement: empty repository, all skills violating required input or interaction constraints, all candidates missing required capabilities, or no candidate above threshold.

## 10. [[wiki/10-benchmark-capability-table|Benchmark Capability Types and Instances]]

**In one sentence:** The five original SRA-Bench subsets total 3,970 instances and 622 skills across distinct capability types, with 26,262 total candidate skills including web-collected distractors, and representative query–gold-skill pairs illustrate each subset.

- TheoremQA covers theorem application with 747 instances and 320 skills, evaluated as single, rule-based.
- LogicBench covers logical reasoning patterns with 760 instances and 19 skills, evaluated as single, rule-based.
- CHAMP covers mathematical concepts with 223 instances and 89 skills, evaluated as multi, rule-based.
- MedCalcBench covers medical calculators with 1,100 instances and 55 skills, evaluated as single, rule-based.
- BigCodeBench covers software libraries with 1,140 instances and 139 skills, evaluated as multi, execution-based.
- The five subsets subtotal 3,970 instances and 622 skills, while the complete retrieval corpus contains 26,262 candidate skills including web-collected distractor skills.
- ToolQA evaluation counts are reported separately from the five SRA-Bench subsets in Table 5, and Table 6 retains complete queries without truncation.

## 11. [[wiki/11-full-results-selective-exposure|Full Results of Selective Skill Exposure (Appendix C)]]

**In one sentence:** Meta-Skill-managed access sharply reduces unnecessary Skill exposure (micro-averaged UER 100.0% → 70.9% with accuracy 93.2% → 97.9%) while its effect on skill-beneficial instances is model- and task-dependent, with strong gains on some MEDCALC BENCH / THEOREM QA settings but sharp drops where agents fail to invoke needed Skills.

- Each model–benchmark pair is partitioned separately because external procedural support utility depends on the backbone model's native capability.
- Skill-beneficial instances are answered incorrectly without Skills but correctly with the annotated gold Skill; skill-unnecessary instances are answered correctly under both conditions.
- Meta-Skill (Meta-Skill-managed access) is compared against SkillGrep (static retrieval through the same hybrid retrieval backend).
- On skill-beneficial instances the reported metrics are Beneficial Exposure Rate (BER), the percentage of instances on which retrieved Skill contents are exposed, plus downstream accuracy.
- On skill-unnecessary instances the reported metric is Unnecessary Exposure Rate (UER), where lower is better, plus downstream accuracy.
- On skill-unnecessary instances Meta-Skill lowers exposure versus static SkillGrep in 19 of 20 model–benchmark pairs (with one tie) and improves accuracy in 18 of 20 pairs; micro-aggregated UER falls from 100.0% to 70.9% while accuracy rises from 93.2% to 97.9%.
- On skill-beneficial instances gains include +15.2 points on GLM-5.1 / MEDCALC BENCH (97.6% vs 82.4%) and +11.9 points on GLM-5.1 / THEOREM QA (90.5% vs 78.6%), but there are substantial drops on GPT-5.4-mini and Gemini-3.1-Flash-Lite, e.g. near-zero exposure and accuracy on several beneficial subsets.

## 12. [[wiki/12-resource-use-latency|F Resource Use and Latency Retrieval]]

**In one sentence:** SkillBrowser's resource cost is characterized by frequent but selective SkillGrep retrieval, more LLM calls than LLM Selection except on GLM-5.1, mixed token savings, and uniformly higher latency due to its online query-generation–retrieval–loading path.

- ToolQA retrieval-call analysis covers 500 valid model–instance trajectories across five runs, with 383 SkillGrep calls (76.6% search rate, 0.766 calls per trajectory).
- Each searching trajectory makes one SkillGrep call and loads five candidate Skills, averaging 3.83 loaded Skills per trajectory overall.
- Of the 383 calls, 278 retrieve a gold Skill (72.6%), where the conditional aggregate is computed from counts rather than averaging five model-specific conditional rates.
- Average total LLM calls per ToolQA instance (Table 12): SkillBrowser requires more calls than LLM Selection for four backbones and fewer for GLM-5.1, and one SkillGrep call does not imply only one additional LLM call.
- Combined complete-trajectory token use for GLM-5.1 (Table 13) is lower than LLM Selection on TheoremQA, MedCalcBench, and BigCodeBench, and higher on LogicBench, CHAMP, and ToolQA.
- Latency is higher than comparators on all six benchmarks because SkillBrowser's online path includes query generation, retrieval, and Skill loading, while Gold Exposure directly loads the annotated Skill and LLM Selection starts from a precomputed BM25 top-50 set with BM25 retrieval excluded from reported latency.
- Input/output tokens are a pricing-independent resource proxy but not a universal monetary-cost estimate, and the measurements characterize the evaluated configurations rather than equal-stage online latency.

## 13. [[wiki/13-benchmark-gold-llm-selection|Benchmark SkillBrowser Gold Exposure LLM Selection]]

**In one sentence:** This chunk fragment reports GLM-5.1 per-instance latency by benchmark, macro-averaged Gold Exposure vs SkillBrowser correctness transitions, and pooled McNemar comparisons of SkillBrowser against Static SKILL GREP, LLM Selection, and Gold Exposure.

- The fragment contains Table 14 reporting average GLM-5.1 latency in seconds per instance across six benchmarks with three numeric columns per benchmark.
- Table 14's note states that LLM Selection latency excludes precomputed BM25 retrieval, while SkillBrowser latency includes online retrieval and skill loading.
- Table 15 reports correctness transitions macro-averaged across 30 model–dataset settings, with shares of 5.0%, 72.1%, 9.9%, and 12.9% across the four Gold/SkillBrowser outcome pairs.
- The largest Table 15 share is 72.1% for Correct–Correct, while 12.9% are Incorrect–Incorrect, 9.9% are Correct–Incorrect, and 5.0% are Incorrect–Correct.
- Table 16 reports pooled valid-pair accuracy and two-sided exact McNemar tests where b/c count exclusive SkillBrowser/comparator wins.
- Against Static SKILL GREP, SkillBrowser accuracy is 78.59% vs 74.64% (N=11,736, b=1,110, c=647, p=1.46 × 10⁻²⁸).
- Against LLM Selection, SkillBrowser accuracy is 75.93% vs 72.82% (b=646, c=440, p=4.41 × 10⁻¹⁰, N unavailable), and against Gold Exposure it is 78.59% vs 80.52% (b=692, c=920, p=1.49 × 10⁻⁸, N unavailable).
- Table 16 explicitly warns that dashes denote paired sample sizes unavailable in the aggregate statistics and they must not be assumed equal across comparators.

## The argument in five moves

1. Scalable skill use requires Selective Skill Exposure: procedural support should enter the agent context on current need, because progressive disclosure pollutes context with ever-growing metadata and static retrieval misaligns with emergent needs while injecting unnecessary contents.
2. The motivating failure contrast (Figure 1) shows excessive metadata distracting the agent and noisy initial queries misleading static retrieval, versus the agent formulating a capability-oriented query and loading the required skill on demand to solve correctly.
3. Measurements confirm both failures: more exposed descriptions lower Gold Load and accuracy, while static retrieval from the initial query recalls the gold skill poorly (e.g. Recall@5 ~31-32), so matching alone cannot fix a query that states task context instead of the intermediate capability need.
4. SkillBrowser therefore splits offline SkillGrep indexing (structured metadata, searchable views, hybrid lexical/sparse/dense retrieval with fusion and compatibility scoring) from an online Meta-Skill loop where the agent invokes capability-oriented retrieval only when needed, approximating state-dependent ideal exposure.
5. End-to-end results show the full Meta-Skill + SkillGrep configuration beats static and LLM-selection baselines in aggregate and sharply cuts unnecessary exposure (UER 100.0% to 70.9%) while improving accuracy on already-solvable instances, but gains are model- and task-dependent with under-invocation on logic-like tasks and added latency.
