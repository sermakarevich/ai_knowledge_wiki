> [[index|Wiki]] | [[summary|Summary]]

# Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction — Digest

## 1. [[wiki/01-introduction-rethinking-retrieval|Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction]]
**In one sentence:** Conventional lexical/semantic retrieval exposes the corpus through a fixed top-k similarity interface that bottlenecks agentic search, so the paper proposes direct corpus interaction (DCI) — letting the agent search the raw corpus with terminal tools and no retriever/index — which substantially outperforms strong baselines while lowering cost.
## Key points
- Modern lexical or semantic systems compress corpus access into a single top-k retrieval step before reasoning, so exact lexical constraints, sparse clue conjunctions, local context checks, and multi-step hypothesis refinement are hard and early-filtered evidence cannot be recovered.
- Direct corpus interaction (DCI) searches the raw corpus directly with general-purpose terminal tools (grep, file reads, shell commands, lightweight scripts) with no embedding model, vector index, or retrieval API and no offline indexing.
- On BrowseComp-Plus, replacing the Qwen3-Embedding-8B retrieval tool with DCI under the same Claude Sonnet 4.6 backbone improves accuracy from 69.0% to 80.0% (+11.0 points) while reducing cost from $1,440 to $1,016 (−29.4%).
- On multi-hop QA, DCI combined with Claude Code as the command-line interface agent achieves 83.0 average accuracy, surpassing the strongest retrieval-agent baseline (Gao et al., 2025) by 30.7 points.
- On IR ranking, the same DCI + Claude Code setup reaches 68.5 average NDCG@10, outperforming the best retrieval baseline (Liu et al., 2025) by 21.5 points.
- A minimal terminal-based coding harness built on Pi and GPT-5.4 nano (rather than Claude Code and Sonnet 4.6), using only bash and read with truncation and compaction, also consistently outperforms baselines and improves performance while reducing cost on BrowseComp-Plus.
- DCI's advantage does not come primarily from surfacing more gold documents: on BrowseComp-Plus it often prevails even when retrieval agents already surfaced some or all gold evidence, with the largest gains from converting surfaced evidence into higher-value fine-grained local search and verification steps, termed "retrieval interface resolution".

## 2. [[wiki/02-operating-on-units|Operating on Units Smaller and More Precise Than Documents]]
**In one sentence:** DCI lets agents operate on corpus units smaller and more precise than entire documents or passages via direct terminal access to the raw corpus, reframing retrieval as interface design where granularity determines what the agent can observe, verify, and act upon.
## Key points
- DCI is defined as bypassing any embedding model, vector index, or retrieval API and interacting with the raw corpus through a general-purpose CLI (grep/rg, find/glob, file reads, lightweight scripts).
- Retriever-mediated observations are constrained to what the retriever exposes (typically short snippets plus document identifiers) with all evidence passing through its scoring and ranking interface, while DCI observations are tool outputs such as matched spans with surrounding context, file paths, counts, and metadata.
- The paper reframes retrieval for capable agents as an interface-design problem (granularity determines observability/verifiability) rather than solely a retriever-design problem, arguing compressed similarity indexes become a bottleneck when models search like human researchers.
- DCI via a standard bash terminal requires no offline embedding or indexing, adapts to changing local, heterogeneous, continually evolving files, and operates directly within the environment the agent reasons over.
- Two scaffolds isolate vs. push the paradigm: DCI-Agent-Lite (minimal, adapted from Pi, no indexing/retriever/reranker) and DCI-Agent-CC (Claude Code harness with stronger prompting, orchestration, and context handling, still no embedding retriever or retrieval API).
- Long-horizon DCI needs runtime context management balancing (1) retaining evidence and constraints against (2) making room for new observations, implemented as truncation, compaction, and summarization with profiles L0–L4.
- The paper claims three contributions: formalizing and systematically evaluating DCI across agentic search settings; showing DCI is competitive on document ranking, multi-hop QA, and end-to-end agentic search without external retrievers on most benchmarks; and introducing retrieval interface resolution with coverage/localization trajectory evidence.

## 3. [[wiki/03-controlled-analysis-setup|Controlled Analysis Setup: Context Policies, Coverage/Localization, and Experiments]]
**In one sentence:** For controlled analysis the paper fixes the retrieval interface and varies only context-management policies (L0–L4), defines trajectory-level Coverage and Localization metrics to separate broad evidence access from within-document evidence isolation, and sets up DCI-Agent-Lite/CC experiments with multi-hop QA and IR ranking benchmarks and results.
## Key points
- Context policies L0–L4 change only how much tool-mediated evidence survives in working context, not the retrieval interface itself.
- L1 caps each tool result at 50,000 characters, while L2–L4 use a stricter 20,000-character cap.
- L3 adds compaction once accumulated tool-result content exceeds 240,000 characters, compacting all but the most recent 12 turns.
- L4 adds post-compaction summarization retaining the most recent 20,000 tokens, suppressed after three consecutive summarization failures.
- Coverage measures whether a trajectory surfaces gold documents at all (reach), with coverage-any, coverage-mean, and coverage-all aggregates.
- Localization averages each surfaced gold document's best seg-score, testing whether the trajectory narrows to a small usable span given the document was reached.
- DCI-Agent-Lite uses GPT-5.4 nano with high reasoning effort; DCI-Agent-CC uses Claude Sonnet 4.6 with medium effort, both with a 300-turn budget.
- Reported tables show DCI-Agent-CC averaging 83.0 multi-hop QA accuracy (+30.7 over ASearcher-Local-14B) and 68.5 NDCG@10 (+21.5 over ReasonRank-32B).

## 4. [[wiki/04-retrieval-agents-browsecomp-plus|Retrieval Agents for BrowseComp-Plus and Main Results]]
**In one sentence:** With matched backbones, replacing a conventional retriever with Direct Corpus Interaction (DCI) substantially raises accuracy while lowering cost across agentic search, knowledge-intensive QA, and IR ranking, because gains come from fine-grained discovery, composition, and use of evidence via compositional bash commands rather than higher gold-document recall.
## Key points
- On all 830 BrowseComp-Plus questions with Claude Sonnet 4.6, replacing Qwen3-Embedding-8B with DCI raises accuracy from 69.0% to 80.0% (+11.0 points) while reducing cost from $1,440 to $1,016 (−29.4%).
- DCI-Agent-CC (80.0%) surpasses the strongest retrieval baseline overall, GPT-5 + Qwen3-Embedding-8B (71.7%), by +8.3 points on BrowseComp-Plus.
- DCI-Agent-Lite (GPT-5.4 nano) achieves 62.9% accuracy at only $93 cost, remaining competitive with o3 + Qwen3-Embedding-8B (66.0%) while reducing cost by $647.
- On knowledge-intensive QA, DCI-Agent-CC attains 83.0% average accuracy, exceeding the strongest baseline ASearcher-Local-14B (52.3%) by 30.7 points; gains are +30 on HotpotQA, +26 on 2Wiki, and +50 on MuSiQue.
- On IR ranking, DCI-Agent-CC achieves 68.5% average NDCG@10, exceeding the strongest retrieval baseline ReasonRank-32B (47.0%) by 21.5 points; DCI-Agent-Lite ranks second at 56.7, still +9.7 above the strongest retrieval baseline.
- DCI-Agent-CC correctly answers 176 BrowseComp-Plus questions the matched retrieval agent misses versus only 76 in reverse; among the 176 wins only 34 have zero gold documents retrieved, with 83 partial-chain failures (0 < recall < 100) and 59 post-retrieval failures (recall = 100).
- DCI-Agent-Lite trades exhaustive recovery for high-resolution local progress: mean coverage 28.0 vs. 56.7 for Qwen3-Embedding-8B, but coverage-any 70.0 vs. 74.0 and localization 48.4 vs. 21.7, yielding +28-point accuracy gain despite lower mean coverage and ~2x tool calls.

## 5. [[wiki/05-toolset-expressivity-rq6|RQ6: How Much Does Tool-Set Expressivity Matter for DCI-Agent-Lite]]
**In one sentence:** DCI-Agent-Lite's gains come mostly from direct corpus interaction itself — a constrained "read + grep" interface already beats the retrieval-agent baseline by 16 points — while adding bash commands yields a further 12-point gain at substantially higher tool usage, latency, and compute cost.
## Key points
- RQ6 asks whether observed gains come from DCI itself or from access to highly expressive tools such as an unrestricted shell.
- With only "read + grep" (file inspection plus exact or pattern-based search), the agent achieves 61% accuracy on BrowseComp-Plus.
- The constrained "read + grep" result (61%) outperforms the retrieval-agent baseline using Qwen3-Embedding-8B (45%) by 16 points.
- Under the constrained interface, the agent maintains nearly identical tool-call intensity to the baseline comparison.
- Enabling the bash command set adds a further 12-point gain over the constrained setup.
- The bash gain comes at the cost of substantially higher tool usage, latency, and compute.
- Overall, a small set of bash commands is sufficient to unlock most of the improvement, with additional expressivity yielding incremental gains at reduced efficiency.

## 6. [[wiki/06-references-models|References, Model Citations and Experimental Setup Start]]
**In one sentence:** This chunk is a bibliography span from the GPT-5.2 entry through Qwen3-embedding/Rank-R1 entries plus the paper's Table of Contents and the start of Appendix A on benchmarks, including the BrowseComp-Plus closed-corpus setup.
## Key points
- The bibliography cites OpenAI model releases as dated web references: GPT-5.2 (2025c), o3 and o4-mini (2025d), GPT-5.4 (2026), and GPT-5.4 nano model docs (2026).
- The span lists retrieval/RAG-related references including RePLUG (NAACL-HLT'24, pp. 8371–8384), In-context retrieval-augmented LMs (TACL 11:1316–1331), and BRIGHT (ICLR'25).
- The span lists multi-hop/QA benchmarks as references: MuSiQue (TACL 10:539–554), HotpotQA (EMNLP'18, pp. 2369–2380), and BEIR (NeurIPS'21 Datasets and Benchmarks).
- The Table of Contents places appendices at pages 18–49: Experimental Details (18), Further Discussion (21), Instruction Templates (22–23), and Case Study D.1–D.9 (24–49).
- For benchmarks, the text states that BRIGHT subsets (Biology, Earth Science, Economics, Robotics) and Bamboogle use full test sets, while all other datasets use a random sample of 50 examples per dataset for efficiency.
- BrowseComp-Plus is described as a closed-corpus benchmark for controlled evaluation of deep research agents with a fixed curated corpus, human-verified supporting documents, and mined hard negatives, derived from a BrowseComp (Wei et al., 2025) subset requiring multi-document synthesis.
- For embedding baselines the paper uses the officially released corpus with a BM25/Qwen3-Embedding-8B FAISS index as an offline engine with no live web access, while DCI accesses the same corpus via terminal tools without any index.

## 7. [[wiki/07-datasets-nq-benchmarks|Datasets, Baselines, and Metrics: NQ and Evaluation Benchmarks]]
**In one sentence:** The chunk defines the single-hop and multi-hop QA benchmarks, IR ranking benchmarks, retrieval corpora statistics, compared proprietary/agent/retrieval baselines, and accuracy plus resolution metrics used for evaluation.
## Key points
- NQ (Kwiatkowski et al., 2019) is a large-scale open-domain QA benchmark from real Google search queries with Wikipedia passages, testing single-hop factual retrieval.
- Multi-hop QA spans Bamboogle (exactly 2 inferential steps, ≥2 documents required), HotpotQA (bridge and comparison over 2 documents), 2WikiMultiHopQA (Wikidata + Wikipedia with annotated reasoning chains), and MuSiQue (composed single-hop chains minimizing shortcuts).
- IR ranking covers 4 BRIGHT datasets — Biology (103 queries), Earth Science (116), Economics (103), Robotics (101) — plus 2 sampled BEIR datasets: ArguAna (1,406 queries, sample 50) and SciFact (300 queries, sample 50).
- Retrieval corpora range from 5,183 docs (BEIR-SciFact, avg 214 words) to 21,015,324 docs (Wikipedia-18 for 6 QA benchmarks, avg 100 words), with BrowseComp-Plus at 100,195 docs averaging 5,179 words.
- Baselines combine proprietary backbones (OpenAI o3/GPT-5.2/GPT-5.4 nano, Claude Sonnet 4.6/4.5/Haiku 4.5, GLM-4.7, Kimi K2), 5 open-weight retrieval agents (7B–32B), and sparse/dense retrievers plus 3 reasoning rerankers.
- Accuracy uses GPT-4.1 as LLM judge against short reference answers for QA, and NDCG@10 for IR ranking benchmarks.
- Resolution metrics reconstruct R(ot) from DCI tool outputs: grep/rg matched lines as snippets, read spans on sufficient overlap, and full-document length fallback (ℓt,i = |d∗|) for path-only surfacing yielding low seg-scores.

## 8. [[wiki/08-dci-agent-behavior-analysis|How DCI Agents Behave: Tool-Usage Analysis]]
**In one sentence:** DCI agents treat Bash as a high-resolution lexical search interface, composing bounded ripgrep filters and iteratively narrowing exact matches rather than reading full documents.
## Key points
- Bash usage is dominated by bounded search-plus-limit operations (`rg | head`, 56.2%) and chained search (`rg | rg`, 20.6%).
- Smaller shares go to aggregation/counting (`wc`, 7.8%), single-keyword search (`rg keyword`, 6.3%), and directory listing (`ls`, 4.3%).
- Python scripting (`python -c`, 2.4%) and file localization (`find / ls | rg`, 2.1%) appear only occasionally.
- Full-document reads are almost never used (`cat`, 0.1%), with 0.2% miscellaneous commands.
- Tool-calling behavior groups into six chronological operation patterns: corpus exploration, broad keyword search, iterative narrowing, targeted document reading, in-document deep search, and cross-document comparison.
- The chunk also reproduces Appendix C instruction templates (QA, IR, LLM-as-Judge prompts) and the start of Appendix D case studies (NQ Don Quixote example and BrowseComp-Plus football-game question).

## 9. [[wiki/09-success-case-trace-start|Success Case Trace Start: Turn 1 Reasoning Content]]
**In one sentence:** Starting from a 12-clue football question, the agent uses ToolSearch then Bash listing and file reads to identify England 1-0 Belgium on 26 June 1990 via exact match on score, cards, subs, attendance and officials, and the chunk also opens a second DCI-Agent-Lite trace for the book question answered Made You Up.
## Key points
- Turn 1 parses 12 clues: second half of 20th century game, one yellow card, two substitutions per team, 1-0 final, under 35,000 spectators, stadium built >50 years before, three officials of different nationalities, goalscorer started at 18 less than 10 years before, "technique" quote, scored again next game, and two losing-team players born in the goalscorer's year less than a month apart.
- Turn 1 issues ToolSearch with query `select:Grep,Bash`, and Turn 2 narrows to World Cup/European Championship and notes two substitutions per team was allowed from 1970 through 1993 before changing to 3 in 1994.
- Turn 2 lists `browsecomp-plus-corpus/espn.co.uk/` with `ls ... | head -30` and surfaces `England_1-0_Belgium__26_Jun__1990__Final_Score.txt` plus a 1990 retrospective file.
- Turn 3 reads the Final Score file and records Round of 16 1990 FIFA World Cup, Stadio Renato Dall'Ara (Bologna), attendance 34,520, goalscorer David Platt (119'), England 1 / Belgium 0 yellow cards, England subs 2 / Belgium subs 2, and referees Peter Mikkelsen (Denmark), Pierluigi Pairetto (Italy), Zoran Petrovic (Yugoslavia).
- Turn 4 checks the clues as YES (1990, one yellow, 2+2 subs, 1-0, 34,520) with Denmark/Italy/Yugoslavia officials, then reads the Guardian file `David_Platt__Italia_90_and_England_v_Belgium_in_the_players__own_words.txt` yielding Platt's verbatim technique quote and Parker/Waddle mentions of Enzo Scifo.
- Turn 5–6 verify birthdates: David Platt 10 June 1966, Enzo Scifo 19 February 1966, Stephane Demol 11 March 1966, a 20-day gap with Scifo older, plus Scifo clubs Anderlecht, Inter Milan, Bordeaux, Auxerre, Torino, Monaco, leading to Final Answer AJ Auxerre.
- Case 2b (D.3) introduces DCI-Agent-Lite with only Bash and Read tools solving a BrowseComp-Plus book query (published in May 2013–2016, tank with sea creature, boy with eye-color nickname, scoreboard-obsessed principal, author bio) answered Made You Up, with Turn 1 `find bc_plus_docs -maxdepth 2 -type f | head` and Turns 2–4 `rg` searches for "scoreboard", "principal", and "tank" (tank returns no output).

## 10. [[wiki/10-trace-corpus-file-navigation|Trace Corpus File Navigation]]
**In one sentence:** This chunk shows DCI agents navigating corpus files directly with Read/Grep/Bash to verify book authorship, answer Natural Questions factoids, and start a BRIGHT-Biology reasoning-intensive retrieval case.
## Key points
- A mid-trace Read targets `thesoundofyabooks.wordpress.com/Interview Francesca Zappia, author of Made You Up.txt` (offset 1, limit 250) to verify the author “started writing and drawing at a young age.”
- That Read returns the interview header: title “Interview: Francesca Zappia, author of Made You Up”, author “Smallstupiddeer”, date “2015-01-09”, plus the “The Sound of YA Books” page header.
- A Turn 6 Read of `www.amazon.com/Made You Up Hardcover May 19, 2015.txt` (offset 100, limit 120) returns dialogue (“Are you alive?”, “Yes.”, “Do I know you?”) and ends with Final Answer: “The book is Made You Up by Francesca Zappia.”
- Case 3a (D.4, DCI-Agent-CC on Natural Questions, “who played the virgin in conan the destroyer” → “Olivia d’Abo”) uses Grep for “Conan the Destroyer” in `wiki_corpus/wiki_dump.jsonl` (head_limit 50) to find Document 1460759, then Bash grep for Jehnna/Olivia d’Abo to find Documents 2205279 and 4851059.
- Case 3b (D.5, DCI-Agent-Lite on Natural Questions, “how many nfl teams has st louis had” → “four”) uses `ls`, `rg -n "St\. Louis Cardinals.*football"`, and a Python read of lines 200568–200569 to extract the sentence “St. Louis has been home to four different National Football League (NFL) teams.”
- Case 4a (D.6, DCI-Agent-CC on BRIGHT-Biology insect phototaxis) lists 5 gold documents and starts with `ls` of `bright_corpus/biology/insects_attracted_to_light/` followed by Grep matching 5 files and `cat` of Phototaxis definition files.
- The agent’s final answers cite exact corpus evidence with document IDs and verbatim sentences rather than relying on semantic similarity alone.

## 11. [[wiki/11-trace-turn-4-reasoning|Trace Turn 4 reasoning: proximate vs ultimate check and SciFact verification]]
**In one sentence:** The chunk closes a prior insect-light trace by separating proximate from ultimate causation, then shows DCI-Agent-Lite verifying the radioiodine goitre claim by narrowing recall searches to `9745001.txt` with a 73 ml to 29 ml volume drop, before opening a BrowseComp-Plus football failure-case trace.
## Key points
- Turn 4 reasoning in the prior trace reads `Proximate_and_ultimate_causation_0.txt` and `_1.txt` via `cat` because the question about insects being "evolutionarily programmed" to associate light with heat requires separating proximate immediate mechanism from ultimate evolutionary explanation.
- The quoted corpus definitions state a proximate cause is closest to or immediately responsible for the result versus a higher-level ultimate cause, with ultimate causation in terms of evolutionary forces and proximate causation in terms of immediate physiological or environmental factors.
- The prior trace final answer lists five gold documents (`Proximate_and_ultimate_causation_0.txt`, `_1.txt`, `Phototaxis_0.txt`, `_3.txt`, `_4.txt`) and holds that low-heat light attraction is a proximate-causation test while the evolutionary-programming hypothesis is a separate ultimate explanation not ruled out by itself.
- Case 4b (D.7) is DCI-Agent-Lite doing evidence-focused retrieval on BEIR-SciFact for the claim "Radioiodine treatment of non-toxic multinodular goitre reduces thyroid volume," with answer Yes and directly relevant document `9745001.txt`.
- Turn 1 uses `rg -n "radioiodine|radio-iodine|I-131|iodine-131"` to maximize recall, retrieving `9745001.txt`, `6751418.txt` on dosimetry for large multinodular goiters, and `43122426.txt` on 131-I therapy for hyperthyroidism.
- Turn 2 uses `rg -n "non[- ]toxic multinodular goitre|thyroid volume was reduced|60% reduction"` and finds only `9745001.txt` combining the disease phrase with the outcome of median volume reduced from 73 ml to 29 ml at 24 months, 60% reduction, p < 0.0001.
- Turn 3 lists all files with `rg -l "multinodular goitre|multinodular goiter"` yielding four candidates (`9745001.txt`, `6751418.txt`, `43122426.txt`, `26026009.txt`), and Turn 4 reads `9745001.txt` to confirm treatment, population, and ultrasonically determined volume outcome before ranking it first.
- Case 5a (D.8) opens a DCI-Agent-CC failure case on BrowseComp-Plus where the agent correctly identifies Denis Suarez and FC Barcelona via corpus documents but misattributes the UEFA Champions League bench appearance, with correct answer FC Krasnodar; early Turns 1-2 `ToolSearch` and `Grep` for "water bottle squirt/scuffle 2019" return no matches.

## 12. [[wiki/12-trace-fit-assessment|Trace Fit-Assessment: Gomes vs Denis Suarez]]
**In one sentence:** The agent compares Andre Gomes against Denis Suarez and concludes Denis Suarez fits much better because Gomes was on season-long loan at Everton while Suarez remained at Barcelona through the UCL group stage before a 31 January 2019 loan to Arsenal.
## Key points
- Andre Gomes was on loan at Everton from Barcelona in 2018-19, so the agent questions whether he could have been on Barcelona's bench in any Champions League game.
- The agent reconstructs the Gomes sequence as 2018-19 loan at Everton, permanent Everton signing in summer 2019, then a serious ankle injury against Tottenham in November 2019.
- If Gomes was only at Barcelona before the permanent Everton move, any parent-club European bench appearance would have to predate it, either during 2018-19 or an earlier season.
- The corpus lookup on `2018_19_FC_Barcelona_season_-_Wikipedia.txt` returns season results: Supercopa de Espana Winners, UEFA Champions League Semi-finals, league topscorer Lionel Messi (36), season topscorer Lionel Messi (51).
- The same file records Denis Suarez's transfer as "31 January 2019, End of season, MF, 6, Denis Suarez, Arsenal, None", meaning he was still at Barcelona during the fall 2018 UCL group stage.
- Barcelona's 2018-19 UCL group opponents identified in the trace are PSV Eindhoven, Tottenham Hotspur, and Inter Milan, with the first group game a 4-0 win over PSV on 18 September featuring Messi's record-breaking 8th Champions League hat-trick.
- The goalscorers table cited shows "Denis Suarez | 0 | 0 | 2 | 0 | 2", interpreted as 0 La Liga goals, 0 Champions League goals, and 2 Copa del Rey goals for Barcelona in 2018-19.
- The agent's working hypothesis becomes: Barcelona UCL bench appearance in fall 2018, then loan to Arsenal on 31 January 2019, then the water-bottle incident at an Arsenal away match in England in 2019.

## 13. [[wiki/13-trace-game-identification|Late-trace game identification: Denis Suarez bench appearance]]
**In one sentence:** The agent fails to find corpus evidence for the water-bottle incident or Suarez's specific UCL bench game, but concludes from circumstantial reasoning that the bench appearance was for FC Barcelona against Inter Milan in the 2018-19 UCL Group B.
## Key points
- The agent speculates Suarez was registered and available for Barcelona's 2018-19 Champions League squad because registration rules allow a substantial roster and his Copa del Rey appearances showed playing time, but admits it has no evidence of a specific UCL bench appearance.
- The agent runs direct-corpus Bash searches for `Denis Suarez|Suarez.*Arsenal|Arsenal.*Suarez` and for loan/European/water/bottle terms in the Swansea City players-of-past file, plus scuffle/altercation and shots-on-goal/corner/yellow-card statistic searches.
- The agent reads `browsecomp-plus-corpus/en.wikipedia.org/2018_19_FC_Barcelona_season_-_Wikipedia.txt` at offset 370, limit 120, retrieving lines on the Supercopa de Espana single match in Tangier and the UEFA Champions League section header.
- In its stock-take the agent lists: Suarez loaned Barcelona to Arsenal on January 31, 2019; Barcelona 2018-19 UCL Group B opponents PSV Eindhoven, Tottenham Hotspur, Inter Milan; Suarez scored 0 UCL goals in 2018-19 but could have been on the bench.
- The agent notes the question's identifying statistics — 6 shots on goal, 4 yellow cards, and 4 corner kicks for the away team — should uniquely identify the England 2019 match if found in the corpus, and considers alternative loan candidates (Odegaard, Loftus-Cheek, Shaqiri, Kagawa, Sanchez) before rejecting them.
- The agent resolves Barcelona's UCL goalscorers from the corpus as Rafinha and Jordi Alba in the home Inter game and Malcom in the away 1-1 draw on November 6th, with Suarez scoring none, while still guessing he was likely benched for the San Siro match without squad-sheet documentation.
- The trace's Final Answer states: the bench appearance was for FC Barcelona in a 2018-19 UEFA Champions League Group B match against Inter Milan (Internazionale).

## 14. [[wiki/14-failure-mode-trace|Failure-mode trace: DCI-Agent-Lite movie-identification miss]]
**In one sentence:** This trace shows DCI-Agent-Lite failing a BrowseComp-Plus movie-identification task by issuing overly broad `rg` queries that return irrelevant documents and ending with a hallucinated wrong answer, The Family Man, instead of Dosti: Friends Forever.
## Key points
- The task is a BrowseComp-Plus movie-identification question with interlocking clues: 2000s release, rags-to-riches plot with luxury-versus-poor backgrounds, both actors born in the 1960s, and a Nov 2023 director–actor-brother dispute.
- The ground-truth answer stated in the chunk is `Dosti: Friends Forever`, while the agent's final answer is the incorrect `The Family Man (2000)`, which only partially matches surface-level keywords.
- The agent's Turn 1 query `rg -n -i "nov(ember)?\s*2023" bc_plus_docs | head` returns irrelevant hits such as Spotify Wrapped 2023 and an Unholy Guacamole document.
- The Turn 2 pipeline `rg -n -i "director" bc_plus_docs | rg -n -i "brother" | head` returns an irrelevant GALA choruses History document, prompting the agent to admit the approach is too broad.
- Turn 3–4 refinements still use broad line-based `rg` patterns around `actor's brother`, `dispute`, `director`, `actor`, and `brother`, returning irrelevant results including a Netflix soccer-films file and a Nigeria graduates/SME survey passage.
- Turn 5 intersects five file lists for `nov 2023`, `dispute`, `director`, `brother`, and `actor`, yielding `count 57` files such as africacenter.org, blondie.net, brownbagteacher.com, and carnegieendowment.org, without converging on the correct corpus files.
- Turn 6 queries `Marc Coppola` and retrieves an irrelevant WPLJ Wikipedia passage about Mark Goodman and John Lennon's murder, after which the agent stops and hallucinates the final answer.

## The argument in five moves
1. Fixed top-k similarity retrieval bottlenecks agentic search because exact constraints, sparse-clue conjunctions, local checks, and hypothesis revision cannot survive early filtering.
2. Direct corpus interaction (DCI) replaces the retriever with direct terminal access to the raw corpus (grep/rg, find/glob, reads, scripts), reframing retrieval as higher-resolution interface design with no index.
3. Controlled ablations with context policies L0–L4 and Coverage/Localization metrics show DCI wins by localizing and verifying surfaced evidence rather than by recovering more gold documents, at favorable cost.
4. End-to-end results confirm the paradigm: +11.0 points on BrowseComp-Plus at −29.4% cost, +30.7 on multi-hop QA, and +21.5 NDCG@10 on IR ranking, with even read+grep beating the dense baseline and bash adding further gains.
5. Tool-use and trace evidence (compositional rg|head / rg|rg chains, bounded inspection, proximate/ultimate and SciFact verifications, football/book successes) establish the mechanism, while scaling limits and broad-query failures bound the operating envelope.
