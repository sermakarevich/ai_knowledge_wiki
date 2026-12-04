---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction

### Q1. Why does the paper claim a fixed top-k similarity interface bottlenecks agentic search?
> [!tip]- Answer
> > The fixed interface compresses corpus access into a single top-k retrieval step before reasoning, so exact lexical constraints, sparse-clue conjunctions, local context checks, and multi-step hypothesis revision are hard to express. Evidence filtered out early cannot be recovered by stronger downstream reasoning. This motivates direct corpus interaction with terminal tools and no retriever, index, or retrieval API. See [[wiki/01-introduction-rethinking-retrieval|Introduction]].

### Q2. What is direct corpus interaction and how does it reframe retrieval as interface design?
> [!tip]- Answer
> > DCI bypasses any embedding model, vector index, or retrieval API and searches the raw corpus directly with grep/rg, find/glob, file reads, and lightweight scripts. Retriever-mediated observations are snippets plus document IDs constrained by scoring, while DCI observations are tool outputs such as matched spans with context, file paths, counts, and metadata. The paper therefore reframes retrieval for capable agents as interface design where granularity determines what can be observed, verified, and acted upon. See [[wiki/02-operating-on-units|Operating on units]].

### Q3. How do context policies L0–L4 work, and what do Coverage and Localization measure?
> [!tip]- Answer
> > L0–L4 change only how much tool-mediated evidence survives in working context, not the retrieval interface: L1 caps each tool result at 50,000 characters, L2–L4 use 20,000, L3 adds compaction above 240,000 characters keeping the most recent 12 turns, and L4 adds summarization retaining the most recent 20,000 tokens. Coverage measures whether a trajectory surfaces gold documents at all via coverage-any, coverage-mean, and coverage-all aggregates. Localization averages each surfaced gold document's best seg-score to test whether the agent narrows to a small usable span once the document is reached. See [[wiki/03-controlled-analysis-setup|Controlled analysis setup]].

### Q4. What are the matched-backbone main results of DCI versus Qwen3-Embedding-8B retrieval?
> [!tip]- Answer
> > On all 830 BrowseComp-Plus questions with the same Claude Sonnet 4.6 backbone, replacing Qwen3-Embedding-8B with DCI raises accuracy from 69.0% to 80.0% (+11.0 points) while reducing cost from $1,440 to $1,016 (−29.4%). DCI-Agent-CC also beats the strongest retrieval baseline overall, GPT-5 plus Qwen3-Embedding-8B at 71.7%, by 8.3 points. DCI-Agent-Lite on GPT-5.4 nano reaches 62.9% at only $93, remaining competitive with o3 plus retrieval at lower cost. See [[wiki/04-retrieval-agents-browsecomp-plus|Retrieval agents for BrowseComp-Plus]].

### Q5. How much of DCI-Agent-Lite's gain comes from DCI itself versus an expressive bash shell?
> [!tip]- Answer
> > With only constrained read plus grep for file inspection and exact or pattern search, the agent reaches 61% on BrowseComp-Plus, already 16 points above the 45% Qwen3-Embedding-8B retrieval baseline at nearly identical tool-call intensity. Enabling the full bash command set adds a further 12-point gain. That extra gain costs substantially higher tool usage, latency, and compute, so a small set of bash commands unlocks most improvement with diminishing returns thereafter. See [[wiki/05-toolset-expressivity-rq6|Tool-set expressivity]].

### Q6. How was BrowseComp-Plus set up as a closed-corpus control, and what does the appendix map cover?
> [!tip]- Answer
> > BrowseComp-Plus is a closed-corpus benchmark with a fixed curated corpus, human-verified supporting documents, and mined hard negatives derived from a BrowseComp subset requiring multi-document synthesis. Embedding baselines use the officially released corpus with a BM25/Qwen3-Embedding-8B FAISS index and no live web access, while DCI accesses the same corpus via terminal tools without any index. The Table of Contents places Experimental Details, Further Discussion, Instruction Templates, and Case Study D.1–D.9 on pages 18–49, with full test sets for BRIGHT subsets and Bamboogle and 50-example samples elsewhere. See [[wiki/06-references-models|References and setup]].

### Q7. Which QA, ranking, corpus, baseline, and metric choices define the evaluation?
> [!tip]- Answer
> > Single-hop QA uses NQ and TriviaQA, multi-hop QA spans Bamboogle, HotpotQA, 2WikiMultiHopQA, and MuSiQue, and IR ranking covers four BRIGHT datasets plus sampled BEIR ArguAna and SciFact. Corpora range from 5,183 SciFact docs averaging 214 words to 21-million-document Wikipedia-18 averaging 100 words, with BrowseComp-Plus at 100,195 docs averaging 5,179 words. Accuracy uses GPT-4.1 as judge against short reference answers and NDCG@10 for ranking, with resolution metrics reconstructing grep matched lines, read spans, or full-document fallback for path-only surfacing. See [[wiki/07-datasets-nq-benchmarks|Datasets and benchmarks]].

### Q8. How do DCI agents actually use Bash, and what six operation patterns result?
> [!tip]- Answer
> > Bash use is dominated by bounded search-plus-limit `rg | head` at 56.2% and chained `rg | rg` at 20.6%, with smaller shares for `wc`, single-keyword `rg`, `ls`, `python -c`, and `find / ls | rg`, while full-document `cat` is only 0.1%. The agent thus treats Bash as a high-resolution lexical search interface that composes filters and inspects bounded snippets rather than reading broadly. Chronologically this groups into corpus exploration, broad keyword search, iterative narrowing, targeted document reading, in-document deep search, and cross-document comparison. See [[wiki/08-dci-agent-behavior-analysis|Tool-usage analysis]].

### Q9. How does the success trace solve the 12-clue football question ending in AJ Auxerre?
> [!tip]- Answer
> > Turn 1 parses 12 constraints on score, cards, substitutions, attendance, stadium age, officials, goalscorer timeline, technique quote, and birthdates, then Turn 2 narrows to World Cup/European Championship and lists ESPN files to surface England 1-0 Belgium on 26 June 1990. Turn 3 reads the Final Score file for 34,520 attendance, David Platt at 119 minutes, 2+2 subs, and Denmark/Italy/Yugoslavia officials, while Turn 4 reads the Guardian file for Platt's verbatim technique quote and Parker/Waddle mentions of Scifo. Turns 5–6 verify Platt, Scifo, and Demol birthdates in 1966 with a 20-day Scifo–Demol gap to conclude AJ Auxerre. See [[wiki/09-success-case-trace-start|Success case trace]].

### Q10. How do DCI traces navigate corpus files to verify the Made You Up book and NQ factoids?
> [!tip]- Answer
> > A mid-trace Read targets the thesoundofyabooks interview to verify Francesca Zappia started writing and drawing young, and a Turn 6 Read of the Amazon Made You Up file returns dialogue before the final answer names the book by Zappia. Case 3a greps Conan the Destroyer in wiki_dump.jsonl to find Document 1460759, then bashes for Jehnna and Olivia d'Abo to find Documents 2205279 and 4851059. Case 3b lists wiki_corpus, rgs for St. Louis Cardinals football context, and Python-reads lines 200568–200569 to extract the four-NFL-teams sentence. See [[wiki/10-trace-corpus-file-navigation|Corpus file navigation]].

### Q11. How does DCI-Agent-Lite verify the SciFact radioiodine claim, and what proximate–ultimate distinction precedes it?
> [!tip]- Answer
> > The prior insect-light trace reads Proximate_and_ultimate_causation files via cat to separate proximate immediate mechanism from ultimate evolutionary explanation, holding that low-heat attraction tests proximate causation without ruling out evolutionary programming. Case 4b then maximizes recall with `rg` for radioiodine/I-131 variants to retrieve 9745001.txt, 6751418.txt, and 43122426.txt. A second exact-phrase search isolates only 9745001.txt combining non-toxic multinodular goitre with median volume falling from 73 ml to 29 ml at 24 months, confirmed by Read before ranking first. See [[wiki/11-trace-turn-4-reasoning|Proximate versus ultimate and SciFact]].

### Q12. Why does the agent judge Denis Suarez a better fit than Andre Gomes?
> [!tip]- Answer
> > Andre Gomes was on season-long loan at Everton from Barcelona in 2018-19 before a permanent summer 2019 move, so the agent doubts he could have benched for Barcelona in the Champions League. The Barcelona 2018-19 season file shows Supercopa winners, UCL semi-finals, Messi topscorer totals, and Suarez's 31 January 2019 end-of-season loan to Arsenal, meaning Suarez remained at Barcelona through the fall 2018 group stage. With Group B opponents PSV, Tottenham, and Inter Milan and Suarez scoring two Copa del Rey goals but zero UCL goals, the working hypothesis becomes Barcelona UCL bench appearance then January loan to Arsenal. See [[wiki/12-trace-fit-assessment|Fit assessment]].

### Q13. Why does the late trace conclude Inter Milan despite lacking squad-sheet proof?
> [!tip]- Answer
> > The agent admits it has no corpus evidence for the water-bottle incident or Suarez's specific UCL bench game and that Suarez's Copa del Rey playing time does not prove UCL registration. It runs direct-corpus Bash searches for Suarez–Arsenal links, Swansea loan files, scuffle terms, and 6-shots/4-cards/4-corners statistics, plus a Read of the Barcelona season page around the UCL section, without finding the incident. From circumstantial timing, Group B membership, and goalscorer records for Rafinha, Jordi Alba, and Malcom, it guesses the San Siro away draw and answers Inter Milan. See [[wiki/13-trace-game-identification|Game identification]].

### Q14. How does DCI-Agent-Lite fail the movie-identification task for Dosti: Friends Forever?
> [!tip]- Answer
> > The BrowseComp-Plus question requires 2000s release, luxury-versus-poor backgrounds, two actors born in the 1960s, and a November 2023 director versus actor's-brother dispute. The agent issues overly broad line-based `rg` patterns for November 2023, director plus brother, actor's brother, and dispute combinations that return Spotify, GALA choruses, Netflix, and survey files. A five-way file-list intersection still yields 57 irrelevant files, and a Marc Coppola query returns WPLJ radio text before it hallucinates The Family Man. See [[wiki/14-failure-mode-trace|Failure-mode trace]].

### Q15. (Evaluation) Should you prefer DCI over a conventional dense retriever for a local evolving corpus with exact-constraint research questions?
> [!tip]- Answer
> > Prefer DCI when questions need exact matching, conjunctions of weak clues, and iterative verification on a local evolving corpus, since read plus grep alone beat Qwen3-Embedding-8B by 16 points with no index and full DCI adds further gains at lower BrowseComp-Plus cost. Prefer a conventional retriever when corpus breadth dominates and tool-call budget or latency is tight, because DCI costs rise sharply from 100K to 400K documents with falling accuracy. Adopt bounded rg composition and selective forgetting first, adding unrestricted bash only if the accuracy gain justifies the overhead. See [[wiki/05-toolset-expressivity-rq6|Tool-set expressivity]].
