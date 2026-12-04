> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scene Assignment, Reconstructive Retrieval, User Context and Skill Forge Catalog

**In one sentence:** Raven's EverOS memory groups episodes into scenes by similarity plus time proximity, uses them to update user profiles, retrieves episodes and facts through a hybrid RRF-plus-calibrated-score pipeline, assembles host archive and fenced recall into one memory segment, stores everything as rebuildable Markdown, and then introduces Skill Forge's curated skill catalog (SkillCorpus/SkillHub).

## Key points
- Scene assignment picks, among scenes whose last timestamp is within ∆time of the episode, the one with the highest cosine similarity (Eq. 59, ϵnum = 10⁻⁹); the episode joins only if similarity ≥ θsim, otherwise a new singleton scene is created. Accepted joins update the centroid as a running mean (Eq. 60).
- The time window only limits scene assignment, not retention or search, so a recurring topic can occupy several scenes when its occurrences are separated in time.
- Profile updates take all scenes updated since the previous profile timestamp plus the current scene (Eq. 61) and run an LLM extraction (UpdateProfile) over their source segments; without embeddings, recent segments are chosen by timestamp. Optional episode reflection merges a cluster into one episode and marks superseded episodes and facts as deprecated.
- HYBRID retrieval orders episode expansion by RRF over BM25 and dense lists (Eq. 62), but final relevance uses a separate logistic-calibrated score (Eq. 63). "RRF determines expansion order, while calibrated scores determine final relevance."
- Facts are scored with their own dense similarity and the parent's BM25 score (Eq. 64); default αmix = 1, so a precise fact can outrank its parent. Candidates are capped at kmem; when a fact enters, its parent is removed from the competition, and the response regroups facts under the parent, so fewer than kmem distinct episodes may return.
- User context is MemContext(q) = Archive(q) ++ Fence(Recall(q)) (Eq. 65). The host picks the two profile sections with the greatest lexical overlap with the message plus all Notes sections; recalled content is fenced as untrusted data. The EverOS profile is placed in results with an adapter-assigned score of 1.0, "a placement convention, not a relevance estimate".
- Agent memory stores cases (intent, approach, insight, quality score) and skills, which go to Skill Forge and not into the user memory segment. All records are Markdown; SQLite holds operational state; LanceDB (default) or Milvus provides the derived index, which can be rebuilt from the Markdown.
- Skill Forge's catalog (SkillCorpus) holds 96,401 active skills in the reference release; deduplication merges embedding pairs above 0.995 cosine similarity and sends pairs in (0.90, 0.995] to LLM adjudication; admission requires safety ≥ 0.3 and no hard flags (Eq. 67).

---

## Scene assignment (end of Section 5.2)
Let Jvalid index existing scenes with nonempty centroids. For episode embedding zi at time ti:
- Eligible scenes: Ji = {j ∈ Jvalid : |ti − tj,last| ≤ ∆time} (Eq. 59).
- Similarity: sim(zi, µj) = ziᵀµj / ((‖zi‖₂ + ϵnum)(‖µj‖₂ + ϵnum)), with ϵnum = 10⁻⁹ preventing division by zero.
- Scenes with no centroid are excluded. The best eligible scene j* is the argmax; ties go to the first scene in the backend's candidate order.
- If sim ≥ θsim the episode joins; otherwise a new singleton scene is created with centroid zi, count one, timestamp ti.
- Accepted update (Eq. 60): µ⁺ = (nj* µj* + zi)/(nj* + 1), n⁺ = nj* + 1, t⁺last = max(tj*,last, ti); the member identifier is appended.

> "The time window constrains scene assignment without limiting episode retention or searchability. Consequently, a recurring topic can occupy several scenes when its occurrences are separated in time."

## Profile evolution and reflection
- Profile Profu has explicit attributes (stated preferences and goals) and inferred traits (patterns across interactions).
- With tProfu the previous profile timestamp and jcur the scene updated by the current insertion: Ju⁺ = {j : tj,last > tProfu} ∪ {jcur}, Profu⁺ = UpdateProfile(Profu, Segments(Ju⁺)) (Eq. 61). All scenes belong to user u in the selected application and project.
- Segments(J) collects linked source segments ordered by time; UpdateProfile is an LLM extraction conditioned on those segments and the previous profile; with no prior profile it initializes one.
- Including jcur keeps the current cluster eligible even when an older interaction is ingested after a newer profile update.
- Reflection (optional, longer timescale): select a cluster, synthesize a merged episode, extract facts from it, mark superseded episodes and facts deprecated. "Online assignment preserves individual events, whereas reflection can replace fragmented retrieval units with a consolidated account."

## 5.3 Reconstructive Retrieval
Raven's user-memory call uses HYBRID: search episodes first, then let their atomic facts compete for a bounded result set (Figure 10). Retrieval stays within the user partition.

| Stage | Mechanism | Role |
|---|---|---|
| Episode recall | BM25 over episode text + dense search over episode embeddings | Lexical matches plus paraphrases |
| Expansion order | RRFi(q) = Σℓ 1/(cmemRRF + rank), cmemRRF > 0 (Eq. 62) | Which episode to expand next; a channel contributes only if it returns the episode |
| Episode relevance | Reli(q) = sigmoid(wdense·densei + wlex·lexi + boff) (Eq. 63) | Final selection; fixed backend coefficients; zero for a channel that did not recall it |
| Fact relevance | Relf(q) = αmix·sigmoid(wdense·densef + wlex·lexi + boff) + (1 − αmix)·Reli (Eq. 64) | Facts use parent's lexical score and own dense similarity |

Figure 10 labels: "Two scores, two roles"; "A fact can displace its parent. The response restores episode context."

Expansion and response details:
- αmix ∈ [0, 1], default 1.
- Backend initializes at most kmem candidates and expands episodes in RRF order. Best facts enter if space remains or their calibrated score exceeds the lowest retained score; the parent is then removed to avoid two slots on the same evidence.
- Expansion stops when all candidates are considered or selected identifiers stay unchanged for a bounded number of steps.
- Selected facts are grouped under their parent episode; a removed parent is recovered from the recall pool with the highest score among its retained facts. The API returns episode objects with nested atomic_facts, possibly fewer than kmem distinct episodes. Raven renders episode summaries, falling back to the episode body.

## 5.4 User Context Assembly
- Host-maintained Markdown archive holds profile sections and episode notes. Its consolidator appends an episode note on archiving and revises the profile when enough new notes share a tag.
- Per ordinary turn: two profile sections with the greatest lexical overlap with the message, plus all Notes sections.
- krecall is the adapter's final result limit, distinct from backend cap kmem. EverOS recall requests episodes and the profile; the profile is fetched separately, rendered as key-value lines within a character budget, and placed in the result list with score 1.0. The adapter limit includes any retained profile; the server's episode limit excludes it.
- Assembly: MemContext(q) = Archive(q) ++ Fence(Recall(q)) (Eq. 65); Fence marks recalled content as untrusted contextual data. If a layer is unavailable it contributes an empty segment and the turn continues. Without a backend embedding model, the adapter requests keyword retrieval.

## 5.5 Agent Experience and Cross-Session Reuse
- A case extractor records task intent, attempted approach, reusable insight, and estimated quality score. Cases grouped by task intent create or revise skills with links to supporting cases. Agent recall feeds Skill Forge (admission, clustering, update rules in Section 6.3), not the user memory segment of Eq. (65).
- Storage: episodes, facts, profiles, cases, and skills are Markdown records; SQLite holds operational state, source-segment payloads, cluster membership; a derived index supports lexical and vector retrieval, updated asynchronously. LanceDB default, Milvus alternative, approximate nearest-neighbor indexes for sufficiently large collections. Markdown can rebuild the index. Raven serializes writes within a session and retries failed stores (limits in Appendix B.3).
- Multi-agent: session-filtered reads of user episodes and agent cases; a worker's own backend is read by the host; captured worker traces are submitted with identities and session identifier. Task completion releases execution dependencies while memory recording continues asynchronously.

## 6 Skill Forge
A skill describes a task class, instructions, and required resources. Three stages: build a curated catalog, select procedures for the current task, revise experience-derived skills. The catalog and reference retrieval build on SkillCorpus [64] (catalog in 6.1, reference stack of query rewriting, recall, reranking, LLM selection in 6.2, published experiments in 7.7). Raven adds an online router fusing the SkillHub catalog with local and EverOS skills.

Figure 11 defaults (Appendix B.3): source scores Local 1.0, EverOS 0.9, SkillHub 0.85; over-fetch 2kpool, name groups + RRF, keep kpool; normal gate selects 0..2; gate error falls back to top 5; case quality qualc ≥ .2 for skill update; existing skills ≤ 10; support pool ≤ 9.

### 6.1 Curated Skill Catalog
- Skill record: s = (ids, names, descs, bodys, Rress, metas) (Eq. 66). SKILL.md has name and description in frontmatter, Markdown procedure, optional scripts/references/assets directories. "A name is not a globally unique identifier."
- Pipeline: six curation stages (parse, filter malformed/length-ineligible, deduplicate, assess quality and flag issues, release admission, attach source priors/embeddings/index). Reference release: 96,401 active skills (fixed snapshot, may differ from live SkillHub).
- Deduplication: content/name fingerprints first; then 1,024-dimensional embeddings with cosine similarity; > 0.995 auto-merge; (0.90, 0.995] LLM adjudication. This differs from the online router's exact-name collapse.
- Quality facets: integer utility, robustness, safety in {0..10}, divided by ten. Utility judges description scope/triggers, robustness judges body and consistency, safety judges risk. Nineteen issue flags each cap a facet; soft flags apply through caps only.
- Release admission (Eq. 67): grel(s) = glic(s)·I[mals = 0]·I[Fflags ∩ Fhard = ∅]·I[safes ≥ 0.3]. Hard flags: prompt_injection, cmd_injection, unsafe_exec, auth_bypass, csam_risk.
- Safety attenuation (Eq. 68): 0.5 + 0.5(x − 0.3)/0.4 for 0.3 ≤ x ≤ 0.7, else 1 for 0.7 < x ≤ 1; atten(0.3) = 0.5, atten(0.7) = 1.
- Content quality (Eq. 69): qualcontent = atten(safes)[0.50·utils + 0.35·robs + 0.15·safes].
- Composite (Eq. 70): qualcur = clip[0,1](0.85·qualcontent + 0.15·psrc + bonus), bonus = 0.05·I[scripts/ present] + 0.02·I[references/ present]. Priors and bonuses cannot override rejection; priors use source-level content-quality statistics to avoid circularity; scores are not calibrated probabilities of downstream success. Each released skill gets one of sixteen task-domain labels.
- Retrieval artifacts: fine-tuned Qwen3-Embedding-0.6B (retrieval) and Qwen3-Reranker-0.6B (reranking), using a retrieval field distilled to 3,000 characters per body. The reference stack recalls, reranks, then an LLM selector sees full bodies and returns zero to two skills. Raven's integration combines several sources and gives bounded body excerpts to its gate, so the corpus, packaged models, and online selector are distinct components of an evaluation.

**Covers:** Section 5.2 (scene assignment, profile evolution, reflection), 5.3 Reconstructive Retrieval, 5.4 User Context Assembly, 5.5 Agent Experience and Cross-Session Reuse, and the start of Section 6 Skill Forge through 6.1 Curated Skill Catalog (paper pp. 31–36; Eqs. 59–70, Figures 10–11).
