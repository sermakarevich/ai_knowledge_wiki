[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# How DCI Agents Behave: Tool-Usage Analysis
**In one sentence:** DCI agents treat Bash as a high-resolution lexical search interface, composing bounded ripgrep filters and iteratively narrowing exact matches rather than reading full documents.
## Key points
- Bash usage is dominated by bounded search-plus-limit operations (`rg | head`, 56.2%) and chained search (`rg | rg`, 20.6%).
- Smaller shares go to aggregation/counting (`wc`, 7.8%), single-keyword search (`rg keyword`, 6.3%), and directory listing (`ls`, 4.3%).
- Python scripting (`python -c`, 2.4%) and file localization (`find / ls | rg`, 2.1%) appear only occasionally.
- Full-document reads are almost never used (`cat`, 0.1%), with 0.2% miscellaneous commands.
- Tool-calling behavior groups into six chronological operation patterns: corpus exploration, broad keyword search, iterative narrowing, targeted document reading, in-document deep search, and cross-document comparison.
- The chunk also reproduces Appendix C instruction templates (QA, IR, LLM-as-Judge prompts) and the start of Appendix D case studies (NQ Don Quixote example and BrowseComp-Plus football-game question).
---
## Bash command distribution (Figure 6)
**Covers:** Figure 6 breakdown of Bash interactions into representative command patterns

| Command pattern | Share |
| --- | --- |
| `rg \| head` (search-plus-limit) | 56.2% |
| `rg \| rg` (chained search) | 20.6% |
| `wc` (aggregation or counting) | 7.8% |
| `rg keyword` (single-keyword search) | 6.3% |
| `ls` (directory listing) | 4.3% |
| `python -c` (Python scripting) | 2.4% |
| `find / ls \| rg` (file localization) | 2.1% |
| `cat` (full-document reads) | 0.1% |
| Miscellaneous commands | 0.2% |

Interpretation stated verbatim in the chunk:

> "Overall, this distribution suggests that the agent treats Bash as a high-resolution search interface: it composes lexical filters, inspects only bounded local snippets, and narrows the candidate space through iterative exact-match verification rather than broad document reading."

## Six operation patterns
**Covers:** Grouping of tool-calling behavior into six representative patterns in roughly chronological order

1. **Corpus exploration** — scans the directory structure to identify potentially relevant regions of the corpus (e.g., via `ls`).
2. **Broad keyword search** — performs corpus-level pattern matching to surface candidate files or snippets (e.g., `rg -n`).
3. **Iterative narrowing** — progressively refines search queries to prune the search space (e.g., chaining increasingly specific `rg` patterns such as `rg -n "keyword1" | rg "keyword2"`).
4. **Targeted document reading** — inspects specific files once they have been identified as promising (e.g., `read` or `cat`).
5. **In-document deep search** — probes within a single document using multiple keywords or localized searches (e.g., `rg -n "term" file.txt`).
6. **Cross-document comparison** — alternates across multiple documents for verification, disambiguation, or analysis (e.g., `rg -n "keyword" file1.txt file2.txt`).

## Appendix C: Instruction templates reproduced in chunk
**Covers:** Appendix C.1–C.3 prompts (QA, IR, LLM-as-Judge)

- **C.1 QA Instruction (DCI-Agent Prompt):** instructs the agent to answer using ONLY documents in `@corpus`, not use online search or any external tools beyond ripgrep and Bash; search directly with ripgrep/Bash, run multiple searches IN PARALLEL in a single response, use diverse targeted keywords; search thoroughly, rule out competing candidates, cite every finding inline as `[@corpus/relative_path]`; required output format is `Explanation:`, `Exact Answer:`, `Confidence:` (0–100%, below 50% if evidence is weak/ambiguous/missing).
- **C.2 IR Instruction (DCI-Agent Prompt):** Grep/Bash ONLY, parallel searches, diverse keywords, reflect on gaps and launch follow-ups, do not stop after a few documents; both recall and precision matter equally with NDCG evaluation, find EVERY genuinely relevant document (max 20, ranked most relevant first with full relative paths), read each candidate before including it, include only documents directly addressing the question or providing essential supporting evidence; then `Explanation:`, `Exact Answer:`, `Confidence:`.
- **C.3 LLM as Judge (Judge Prompt):** judges Response correctness against the precise Correct Answer given Question/Response/Correct Answer; outputs `Extracted_final_answer` (`None` if no exact final answer), `Correct Answer`, `Reasoning` (only whether answers match, no background or re-solving), `Correct` (`yes` if match or small numerical margin, else `no`), `Confidence` (extracted 0–100%, 100 if absent).

## Appendix D: Case study start reproduced in chunk
**Covers:** Appendix D intro plus D.1 demonstration example start and D.2 Case 2a question header

- Appendix D presents a case study showing how DCI-Agent-Lite and DCI-Agent-CC conduct deep research with greater elegance, efficiency, and robustness.
- **D.1 Case 1 (Natural Questions):** question `"what is don quixote's horse's name"`, answer `Rocinante`; Turn 1 Grep for `"Rocinante"` in `wiki_corpus/wiki_dump.jsonl` returns Document 135082 and 135112; Turn 2 verifies with `"Don Quixote.*horse"`; Turn 3 switches to Bash (`grep -m 3 "Rocinante" wiki_corpus/wiki_dump.jsonl | head -c 1500`) because the file is too large for grep to search efficiently, confirming ids 339679 and 135082; final answer cites `[wiki_corpus/wiki_dump.jsonl, id: 135082, qid: test_1135]` and `[wiki_corpus/wiki_dump.jsonl, id: 339679, qid: test_1135]`.
- **D.2 Case 2a (DCI-Agent-CC on Agentic Search):** introduces a BrowseComp-Plus multi-document reasoning problem with twelve interlocking clues about a football match (second half of twentieth century, 1-0, one yellow card, two substitutions each, under 35,000 attendance, stadium built 50+ years earlier, three officials of different nationalities, goalscorer details, losing-team lineup clue); answer `AJ Auxerre`; full trace spans 80 turns.
