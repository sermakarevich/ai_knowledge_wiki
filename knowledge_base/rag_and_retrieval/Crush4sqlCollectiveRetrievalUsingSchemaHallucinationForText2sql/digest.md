> [[index|Wiki]] | [[summary|Summary]]

# CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL — Digest

## 1. [[wiki/01-crush4sql-overview|CRUSH4SQL: Collective Retrieval Using Schema Hallucination — Overview]]

**In one sentence:** The provided chunk 1/8 is truncated mid-sentence and contains only the paper title, author list, and the start of the Abstract, so the full argument cannot be recovered from this chunk alone.

- The chunk preserves only the paper title: "CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL".
- The chunk preserves the author list: Mayank Kothyari, Dhruva Dhingra, Sunita Sarawagi, and Soumen Chakrabarti.
- The chunk preserves the affiliation: Department of Computer Science and Engineering, Indian Institute of Technology Bombay, Mumbai, India.
- The only Abstract fragment present is the verbatim clause: "Existing Text-to-SQL generators require the entire schema to be encoded with the user".
- The chunk names three benchmarks — "SPIDER (Yu et al., 2018)", "WikiSQL (Zhong et al., 2017)", and "SEDE (Hazoom et al., 2021)" — including the "datasets in the wild" description for SEDE.
- The chunk states these benchmarks are "all associated with modest-sized schema", beginning an example with "E.g., the" before truncating.
- No methods, numbers, tables, or conclusions are present in this chunk, so none are reported here to avoid inventing content.

## 2. [[wiki/02-motivation-and-problem-setting|Motivation and Problem Setting]]

**In one sentence:** Standard single-element dense retrieval cannot subset thousand-table schemas for Text-to-SQL, so CRUSH proposes hallucinating a minimal query-adequate schema with an LLM and then collectively retrieving a small high-recall subset, formalized as finding R(x) ⊂ D with R(q(x)) ⊆ R(x) and |R(q(x))| ≪ |D|.

- Standard dense retrieval is inadequate for schema subsetting because correct semantics demands ranking sets of schema elements rather than individual elements.
- Real schemas dwarf benchmarks: SPIDER averages 5.3 tables and 28.1 columns and SEDE 29 tables and 212 columns, versus a real social-indicators warehouse with more than 17.8 thousand columns.
- Only a small high-recall subset can be attached per question because LLM-as-a-service charges per token, full schemas do not fit prompts, and extraneous schema elements reduce generated-SQL accuracy (Li et al., 2023a).
- The Cameroon example — "What is the change in female school enrollment and GDP in Cameroon between 2010 and 2020?" — requires mapping two question atoms to tables Development indicators and Education statistics plus generalization Cameroon → Country and 2010,2020 → year.
- Multi-hop QA techniques do not scale here: HotPotQA selects 2 of 10 passages with exhaustive pairing plus all-to-attention, whereas this setting has thousands of tables, hundreds of columns per table, and up to 30 schema elements per query.
- CRUSH is two-stage: few-shot prompt an LLM to hallucinate a minimal adequate schema, then compose multiple dense retrievals probed by hallucinated elements and solve a combinatorial subset-selection objective rewarding coverage and schema-graph connectivity.
- Three new benchmarks are introduced: two semi-synthetic unions from SPIDER and BIRD (chunk states 4502 and 798 schema elements in one passage and 4502 and 768 columns in another) plus real-life SocialDB with 17844 / 17.8 thousand schema elements.

## 3. [[wiki/03-schema-hallucination-prompting|Schema Hallucination Prompting]]

**In one sentence:** CRUSH prefixes the question with in-context examples of a minimal-schema decomposition prompt and asks an LLM to hallucinate the schema K(x) that could answer it, which is then used to retrieve candidate real schema elements.

- The hallucination prompt asks for "the minimal schema of a relational database that can be used to answer the natural language question."
- The prompt is prefixed with in-context examples before the target question x and submitted to an LLM.
- Example 1 maps "Show the season, the player, and the name of the team that the player belongs to" to 2 tables: `match_season(season, team, player)` and `team(name, team identifier)`.
- The illustrated hallucinated response K(x) contains 3 tables: `club(name, id, location, description)`, `member_of_club(club id, student id)`, and `student(id, age)`.
- The LLM output K(x) consists of 'query elements' k that are used as queries to get candidate real schema elements C(x).
- Real-schema 'documents' d may be connected via same-table-as and primary-foreign-key relations ed,d′.
- Similarities cos(k, d) lead to sk,d scores, and a budget B bounds the size of the returned relevant subset R(x) used by the downstream Text-to-SQL system.

## 4. [[wiki/04-collective-retrieval-objective|Collective Retrieval Objective]]

**In one sentence:** CRUSH4SQL retrieves schema subsets by probing an indexed schema with LLM-hallucinated tables/columns to form candidates C(x) and then selecting a budget-limited subset R(x) that collectively maximizes entropy-weighted coverage of all hallucinated probes plus schema-graph connectivity.

- Schema D is too large to fit in an LLM prompt, LLM-as-a-service charges scale with tokens exchanged, and extraneous schema elements degrade downstream Text-to-SQL performance, so the task is to efficiently retrieve R(x) from D while maximizing recall of gold elements.
- Each table t(c1, ...) in D is exploded into t.c documents (one per column, '.' as separator), each document is embedded with pretrained SGPT (Muennighoff, 2022) or the LLM service, and D is indexed in a pre-processing step.
- Each hallucinated probe k in K(x), written as "t.c1" prefixed with table names, is converted to a vector by forming concatenation "x t.c", applying SGPT, getting per-token contextual embeddings, and average-pooling into k; nearest-neighbor search per k by cosine similarity yields candidate set C(x), with experiments showing "x t.c" improves recall versus not prefixing x.
- Returning C(x) directly (cosine baseline) is biased toward generic uninformative names such as Name and Identifier appearing across many tables, which hurts coverage, so a collective optimization over C(x) is used.
- The selected subset satisfies |R(x)| ≤ B for budget B, because a large budget raises LLM-as-a-service expense and makes generation harder for the downstream Text-to-SQL module; the objective is R(x) = argmax_{R⊆C(x),|R|=B} O1(R) + ♣O2(R) with ♣ = 1 in all experiments, expressible as a mixed integer linear program but solved with a greedy heuristic.
- Coverage O1(R(x)) = Σ_{k∈K(x)} smx(s_{kd} : d∈R(x)) uses soft maximization smx = log Σ exp(s_{kd}) to cover every informative hallucinated element, where match score s_{k,d} = (1/2)(1 + cos(k,d)) σ(H̄ − H(k)) damps high-entropy probes via sigmoid of (average entropy H̄ minus H(k)).
- Connectivity O2(R(x)) = Σ_{d∈R(x)} smx(e(d,d′) : d′∈R(x)) uses scalar e(d,d′) = γ (non-zero constant) for column pairs in the same table or connected by a foreign key, and smx is used instead of summing all pairs to prevent quadratically growing rewards for large subgraphs.

## 5. [[wiki/05-experiments-and-benchmarks|Experiments and Benchmarks]]

**In one sentence:** CRUSH is evaluated on three large-schema benchmarks — SpiderUnion, BirdUnion, and SocialDB — using recall of the gold schema subset, where it substantially outperforms single-vector DPR and token-level ColBERT baselines especially at low-to-medium budgets.

- Evaluation metric is recall `|R(q(x)) ∩ R(x)| / |R(q(x))|`, measured only over column names since selecting a column name implicitly selects its table.
- SpiderUnion combines 166 SPIDER schemas (avg ~5.3 tables and 28 columns each) into one schema D of 4,502 columns across 876 tables, evaluated on 658 SPIDER dev questions excluding gold SQL containing `⋆`.
- BirdUnion combines 11 BIRD dev schemas (avg ~6.82 tables and ~10.64 columns each) into 798 columns across 75 tables, evaluated on 1,534 BIRD dev-set questions, built from BIRD's 95 large databases totaling 33.4 GB across 37+ professional domains.
- SocialDB is a real-life warehouse with ~1,046 tables and 18,685 columns, evaluated on 77 administrator-provided questions with gold tables only, using table recall `|Tables(q(x)) ∩ Tables(R(x))| / |Tables(q(x))|`.
- Baselines are Single DPR with SGPT embeddings, Single DPR with OpenAI `text-embedding-ada-002` embeddings, and token-level ColBERT retrieval, all retrieving from D by single-embedding cosine similarity except ColBERT's token-decomposed retrieval.
- CRUSH uses OpenAI DaVinci to hallucinate schema with prompts in Table 1 (SpiderUnion) and Table 11 (SocialDB), SGPT embeddings for tokens in x, default candidate set size 100, and edge scores `e(d, d′) = 0.01` on SpiderUnion and BirdUnion versus zero for SocialDB.
- At budget 10 on SpiderUnion CRUSH recalls 83% of gold columns versus at most 77% for the best baseline, and on BirdUnion 71% versus 56%, while on SocialDB it recalls 58% of gold tables versus 49%.

## 6. [[wiki/06-text2sql-generation-accuracy|SQL Using the Schema Subset Selected]]

**In one sentence:** Better schema-subset recall improves downstream Text-to-SQL Exact Match and Execution Match accuracy up to a budget of 30, after which extra irrelevant schema distracts the generator and accuracy drops.

- Downstream SQL is evaluated with standard Exact Match (EM) and Execution Match (EX) accuracy.
- Improved schema-subset recall translates to improved Text-to-SQL generation accuracy, as seen in Table 3.
- Beyond a budget of 30, generated-SQL accuracy drops, presumably because the Text-to-SQL method gets distracted by irrelevant schema in the input.
- For BirdUnion, the RESDSQL system could not handle the larger schema at budget 100, though a similar trend is expected.
- The CRUSH schema-hallucination prompt beats Variables and Relations decomposition prompts, e.g. at r@10: 0.83 vs 0.73 and 0.80.
- Even zero-shot or 2-shot CRUSH outperforms the Single DPR baseline on SpiderUnion, while on the more complex SocialDB few-shot context significantly boosts performance.
- Shuffling prompt order or changing the in-context example set leaves Recall and EM/EX stable, with low standard deviation.

## 7. [[wiki/07-robustness-and-ablations|Robustness and Ablations]]

**In one sentence:** CRUSH shows low standard deviation across Recall and EM/EX metrics, minimal sensitivity to LLM temperature, and each collective-retrieval design choice (joint contextual embedding, entropy discounting, edge scores, coverage) contributes measurably to recall.

- CRUSH reports low standard deviation across Recall and EM/EX metrics, indicating consistent performance under different conditions.
- A 'Shuffling' prompt variation on the SocialDB dataset provides additional evidence of consistent performance under different conditions.
- LLM schema generation across temperature settings (0, 0.5, 1) has minimal impact on recall on both SpiderUnion and SocialDB (Table 8).
- Jointly embedding each hallucinated element k ∈ K with the question x matters: independently embedding k drops recall significantly (Table 9, e.g. R@3 0.59 → 0.53).
- Removing entropy discounting in Eqn. (2) drops recall at low budgets (R@3 0.59 → 0.54; R@5 0.72 → 0.67).
- Removing edge scores causes a mild drop (R@3 0.59 → 0.57; R@5 0.72 → 0.71), while replacing the soft-max smx() coverage objective with a simple summation hurts recall (R@3 0.59 → 0.54).
- Coverage-encouraging objective is important so selected items d ∈ D are not over-represented by matches to only a few k ∈ K.

## 8. [[wiki/08-appendix-prompts-socialdb-birdunion|Appendix Prompts for SocialDB and BirdUnion]]

**In one sentence:** The appendix gives the six few-shot (x, K) examples used to prompt schema hallucination for SocialDB (Table 11) and BirdUnion (Table 12), plus a Table 10 retrieval comparison on a student-friends/likes question.

- The appendix states Tables 11 and 12 show the six few-shot examples used in schema-hallucination prompts for SocialDB and BirdUnion respectively.
- The common prompt template is verbatim: "Hallucinate a minimal schema of a relational database that can be used to answer the natural language question. Here are some examples:".
- Table 10 compares Single Embedding (OpenAI) vs CRUSH retrieval for x = "What are the ids of students who both have friends and are liked?" with R(q(x)) = `network.friend.student_id, network.likes.liked_id`.
- For that Table 10 example, Single Embedding returns 8 generic student-id columns while CRUSH returns 10 columns including `network_1.friend.student_id`, `network_1.friend.friend_id`, and `network_1.likes.liked_id`.
- Table 11's six SocialDB few-shots pair questions (e.g., child nourishment vs parental education in Madhya Pradesh) with hallucinated schemas like `Family_health_survey(child age, child nourishment), Population_census(state, age-group, male literate population, female literate population)`.
- Table 11's bottom half shows four LLM-hallucinated K outputs, e.g., for employment by Central Public Sector Enterprises: `employment_statistics(enterprise, year, employment), enterprise_details(enterprise, sector)`.
- Table 12's six BirdUnion few-shots pair questions (e.g., truck brand shipped by Zachery Hicks) with schemas like `truck(truck_id, make), shipment(truck_id, driver_id), driver(driver_id, first_name, last_name)`.
- Table 12's bottom half shows four LLM-hallucinated K outputs, e.g., for most-expensive product id No.2 gas station country: `Product(product_id, price), Gas_Station(gas_station_id, country), Sales(gas_station_id, product_id, quantity)`.

## The argument in five moves

1. Full-schema Text-to-SQL breaks on real warehouses with tens of thousands of columns because prompts cannot fit, per-token charges grow, and extraneous elements hurt accuracy, so the task becomes retrieving a small high-recall subset R(x) with R(q(x)) ⊆ R(x) and |R(q(x))| ≪ |D|.

2. Standard single-vector DPR ranks individual elements and misses collective coverage, so CRUSH instead few-shot prompts an LLM to hallucinate a minimal query-adequate schema K(x) that bridges lexical gaps (Cameroon → Country, older than 18 → Age) and supplies multiple probes.

3. Each hallucinated probe k (as "x t.c" with SGPT contextual averaging) retrieves nearest neighbours from a t.c-indexed schema D to form candidates C(x), which are then filtered by a budget-limited collective objective R(x) = argmax O1 + ♣O2 with entropy-damped similarities, soft-max coverage, and same-table/foreign-key connectivity solved greedily.

4. On SpiderUnion (4,502 columns), BirdUnion (798 columns), and real-life SocialDB (~1,046 tables / 18,685 columns), CRUSH substantially out-recalls Single DPR and ColBERT at low-to-medium budgets (e.g. 83% vs 77% at budget 10 on SpiderUnion), and that recall lifts downstream RESDSQL Exact Match / Execution Match until budget ~30, after which distraction drops accuracy.

5. Ablations confirm each piece matters — joint x-contextual embedding, entropy discounting, edge scores, and soft-max coverage — while temperature, prompt order, example set, and even zero-shot hallucination leave results stable, leaving future work to guide hallucination with compressed schema and to learn edge weights e(d,d′).
