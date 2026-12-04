---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL

### Q1. What does the overview chunk of CRUSH4SQL actually preserve, and what can it not support?
> [!tip]- Answer
> > The chunk preserves only the title, the four IIT Bombay authors, and the Abstract fragment that Text-to-SQL generators require the entire schema encoded with the user question. It names SPIDER, WikiSQL, and SEDE as modest-sized-schema benchmarks before truncating at "E.g., the". No methods, numbers, or conclusions can be recovered from this chunk alone, so none should be claimed from it. See [[wiki/01-crush4sql-overview|CRUSH4SQL Overview]].

### Q2. Why is standard dense retrieval inadequate for large-schema Text-to-SQL, and how is the retrieval goal formalized?
> [!tip]- Answer
> > Standard DPR ranks individual elements, while schema subsetting requires ranking sets that collectively cover the query, as shown by the Cameroon question needing GDP plus enrollment plus Country and year generalizations. Real warehouses with 17.8 thousand columns dwarf SPIDER averages of 5.3 tables and 28.1 columns, and full schemas neither fit prompts nor survive per-token charges and distraction effects. The goal is therefore to retrieve R(x) subset D with R(q(x)) subset R(x) and |R(q(x))| much smaller than |D|. See [[wiki/02-motivation-and-problem-setting|Motivation and Problem Setting]].

### Q3. What prompt does CRUSH use to hallucinate a schema, and what does the output K(x) look like?
> [!tip]- Answer
> > CRUSH prefixes the question with in-context examples and asks for "the minimal schema of a relational database that can be used to answer the natural language question". Example 1 maps a season-player-team question to match_season(season, team, player) and team(name, team identifier). The illustrated K(x) contains club(name, id, location, description), member_of_club(club id, student id), and student(id, age), whose elements k become probes for candidate real elements C(x). See [[wiki/03-schema-hallucination-prompting|Schema Hallucination Prompting]].

### Q4. How does CRUSH index the real schema and build the candidate set C(x), and why not return C(x) directly?
> [!tip]- Answer
> > Each table t(c1, ...) is exploded into t.c documents embedded with SGPT or the LLM service and indexed offline, while each hallucinated probe k written as "t.c" is embedded jointly as "x t.c" via SGPT contextual averaging before per-k nearest-neighbor search. Experiments show prefixing x improves recall over embedding k alone. Returning C(x) directly is biased toward generic names like Name and Identifier across many tables, so a collective optimization over C(x) is required. See [[wiki/04-collective-retrieval-objective|Collective Retrieval Objective]].

### Q5. What budget-limited objective selects R(x), including the entropy-weighted coverage and connectivity terms?
> [!tip]- Answer
> > CRUSH selects R(x) = argmax over R subset C(x) with |R| = B of O1(R) + O2(R) with coefficient 1, expressible as a MILP but solved greedily because large B raises cost and distracts generation. Coverage O1 sums soft-max smx = log sum exp(s_kd) over k, where s_kd = (1/2)(1+cos) times sigmoid of average-minus-probe entropy to damp low-IDF-like probes. Connectivity O2 sums smx of e(d,dprime) = gamma for same-table or foreign-key pairs, using smx to avoid quadratic rewards for large subgraphs. See [[wiki/04-collective-retrieval-objective|Collective Retrieval Objective]].

### Q6. On which benchmarks and baselines is CRUSH evaluated for recall, and what are the headline budget-10 results?
> [!tip]- Answer
> > CRUSH is evaluated on SpiderUnion with 4,502 columns over 876 tables on 658 questions, BirdUnion with 798 columns over 75 tables on 1,534 questions, and SocialDB with about 1,046 tables and 18,685 columns on 77 table-labeled questions. The metric is column recall |R(q(x)) intersect R(x)| / |R(q(x))|, table recall for SocialDB, against Single DPR with SGPT, Single DPR with OpenAI ada-002, and ColBERT. At budget 10 CRUSH recalls 83% versus 77% on SpiderUnion, 71% versus 56% on BirdUnion, and 58% versus 49% on SocialDB. See [[wiki/05-experiments-and-benchmarks|Experiments and Benchmarks]].

### Q7. How does better schema recall affect downstream SQL accuracy, and how do prompt type and shot count matter?
> [!tip]- Answer
> > Downstream RESDSQL Exact Match and Execution Match improve with recall up to budget 30, then drop as irrelevant schema distracts the generator, with BirdUnion missing budget-100 RESDSQL results. CRUSH schema prompts beat Variables and Relations prompts, for example 0.83 versus 0.73 and 0.80 at r@10. Even zero-shot or 2-shot CRUSH beats Single DPR on SpiderUnion, while complex SocialDB needs six few-shot examples to jump from competitive zero-shot to a clear lead. See [[wiki/06-text2sql-generation-accuracy|SQL Using the Schema Subset Selected]].

### Q8. How robust is CRUSH to temperature and prompt variation, and which ablation hurts recall most?
> [!tip]- Answer
> > Shuffling order or changing example sets leaves Recall and EM/EX stable with low standard deviation, and temperatures 0, 0.5, and 1 barely move recall on SpiderUnion and SocialDB. Jointly embedding k with x matters most alongside coverage: removing x-context drops R@3 from 0.59 to 0.53, removing entropy discounting to 0.54, and replacing smx coverage with summation to 0.54. Removing edge scores causes only a mild drop to 0.57, confirming coverage of every informative k is the key guard against over-representation. See [[wiki/07-robustness-and-ablations|Robustness and Ablations]].

### Q9. What do the appendix Tables 10-12 show about retrieval behavior and few-shot prompts?
> [!tip]- Answer
> > Table 10 on students with friends and likes shows Single DPR returning eight generic student-id columns while CRUSH covers both gold columns network.friend.student_id and network.likes.liked_id. Tables 11 and 12 share the template "Hallucinate a minimal schema..." with six few-shots each, such as child-nourishment versus parental-education and truck-brand via Zachery Hicks. Their bottom halves show generated K outputs like employment_statistics plus enterprise_details and Product plus Gas_Station plus Sales decompositions. See [[wiki/08-appendix-prompts-socialdb-birdunion|Appendix Prompts for SocialDB and BirdUnion]].

### Q10. (Evaluation) Would you recommend CRUSH for large-schema Text-to-SQL over single-vector DPR?
> [!tip]- Answer
> > Recommend CRUSH when schemas reach thousands of columns with lexical gaps and join structure, since hallucinated probes plus entropy-weighted coverage and connectivity lift recall at low budgets and downstream EM/EX up to budget 30. Prefer plain Single DPR only for small single-schema tasks where full schemas fit the prompt and hallucination plus greedy selection overhead is unjustified. Adopt a budget near 10-30 and few-shot examples for complex warehouses like SocialDB to balance cost, recall, and distraction. See [[wiki/07-robustness-and-ablations|Robustness and Ablations]].
