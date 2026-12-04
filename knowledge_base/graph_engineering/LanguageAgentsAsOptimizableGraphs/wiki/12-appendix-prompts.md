[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 9. Prompts for the Task-Solving
**In one sentence:** The chunk lists the verbatim GAIA task-solving prompts (Tables 9–10) and the cost, token, and time table (Table 11) for TOT, GPTSwarm, LLM-Debate, and DyLAN experiments.
## Key points
- The System prompt requires reporting thoughts and finishing with the template `FINAL ANSWER: [YOUR FINAL ANSWER]`, where the answer must be a number OR as few words as possible OR a comma-separated list, with no commas in numbers, no units like $ or percent unless specified, no articles or abbreviations in strings, and plain-text digits.
- The DirectAnswer prompt is `{question}`, while GenerateQuery asks whether additional information is needed and requires identifying critical clues and concepts under `## Clues for Investigation:` for the target question.
- The WebSearch prompt takes `{question}` and `{query}` and instructs generating three specific comma-separated search queries focused on key terms, with the example `query1, query2, query3` for `Who will be the next US president?`.
- The DistillWebSearch prompt takes `{query}` and `{results}` with 5 summarization instructions, including that if web-search information is useless the model must answer `No useful information from WebSearch.`
- The FileAnalyse prompt takes `{query}` and `{file}` with 3 instructions to identify key sections and extract/summarize necessary information, and the CombinedAnswer prompt takes `{file analysis}` and `{web search}` and forbids vague `unable to...` responses, requiring a specific factual answer or a best-guess possibility.
- The two FinalDecision prompts both take `{question}`, `{formatted answers}`, and `{constraint}` with 6 selection instructions to copy the chosen answer exactly without modification, differing only as Self-Consistency Evaluation (logical coherence) versus Choose "Best" (relevance and accuracy), both ignoring non-answers like `unable to ...` or `as an AI ...`.
- Table 11 reports cost, prompt tokens, completion tokens, and time in hours using gpt-3.5-turbo-1106 when marked GPT-3.5T or gpt-4-1106-preview otherwise, ranging from $1.61 / 59,646 prompt tokens / 0.68h for GPTSwarm-HumanEval w/o Opt to $377.54 / 13,137,160 prompt tokens / 5.56h for GPTSwarm-Mini Crosswords Edge-Opt-Eval.
---
## Table 9. Prompts for the Task-Solving experiments on GAIA (1)
**Covers:** Appendix task-solving prompts — Tables 9–10 prompts and Table 11 costs

| Prompt purpose | Prompt |
|---|---|
| System prompt | `You are a general AI assistant. I will ask you a question. Report your thoughts, and finish your answer with the following template: FINAL ANSWER: [YOUR FINAL ANSWER]. YOUR FINAL ANSWER should be a number OR as few words as possible OR a comma separated list of numbers and/or strings. If you are asked for a number, don't use comma to write your number neither use units such as $ or percent sign unless specified otherwise. If you are asked for a string, don't use articles, neither abbreviations (e.g. for cities), and write the digits in plain text unless specified otherwise. If you are asked for a comma separated list, apply the above rules depending of whether the element to be put in the list is a number or a string.` |
| DirectAnswer | `{question}` |
| GenerateQuery | `# Information Gathering for Question Resolution / Evaluate if additional information is needed to answer the question. / If a web search or file analysis is necessary, outline specific clues or details to be searched for. / ## Target Question: / question / ## Clues for Investigation: / Identify critical clues and concepts within the question that are essential for finding the answer.` |
| WebSearch | `# Web Search Task / ## Original Question: / — / {question} / — / ## Targeted Search Objective: / — / query / — / ## Simplified Search Instructions: / Generate three specific search queries directly related to the original question. Each query should focus on key terms from the question. Format the output as a comma-separated list. For example, if the question is 'Who will be the next US president?', your queries could be: 'US presidential candidates, current US president, next US president'. Remember to format the queries as 'query1, query2, query3'.` |
| DistillWebSearch | `## Required Information for Summary: / — / {query} / — / ## Analyzed Search Results: / — / {results} / — / ## Instructions for Summarization: / 1. Review the provided search results and identify the most relevant information related to the question and query. / 2. Extract and highlight the key findings, facts, or data points from these results. / 3. Organize the summarized information in a coherent and logical manner. / 4. Ensure the summary is concise and directly addresses the query, avoiding extraneous details. / 5. If the information from web search is useless, directly answer: "No useful information from WebSearch."` |
| FileAnalyse | `# File Analysis Task / ## Information Extraction Objective: / — / {query} / — / ## File Under Analysis / — / {file} / — / ## Instructions: / 1. Identify the key sections in the file relevant to the query. / 2. Extract and summarize the necessary information from these sections. / 3. Ensure the response is focused and directly addresses the query. / Example: 'Identify the main theme in the text.'` |

## Table 10. Prompts for the Task-Solving experiments on GAIA (2)
| Prompt purpose | Prompt |
|---|---|
| CombinedAnswer | `Reference information for FileAnalysis: / — / {file analysis} / — / Reference information for Websearch: / — {web search} — / Provide a specific answer. For questions with known answers, ensure to provide accurate and factual responses. Avoid vague responses or statements like 'unable to...' that don't contribute to a definitive answer. For example: if a question asks 'who will be the president of America', and the answer is currently unknown, you could suggest possibilities like 'Donald Trump', or 'Biden'. However, if the answer is known, provide the correct information.` |
| FinalDecision (Self-Consistency) | `# Self-Consistency Evaluation Task / ## Question for Review: / — / {question} / — / ## Reviewable Answers: / — / {formatted answers} / — / ## Instructions for Selection: / 1. Read each answer and assess how it addresses the question. / 2. Compare the answers for their adherence to the given question's criteria and logical coherence. / 3. Identify the answer that best aligns with the question's requirements and is the most logically consistent. / 4. Ignore the candidate answers if they do not give a direct answer, for example, using 'unable to ...', 'as an AI ...'. / 5. Copy the most suitable answer as it is, without modification, to maintain its original form. / 6. Adhere to the constraints: {constraint}. / Note: If no answer fully meets the criteria, choose and copy the one that is closest to the requirements.` |
| FinalDecision (Choose "Best") | `## Question: / — / {question} / — / ## Candidate Answers for Evaluation: / — / {formatted answers} / — / ## Evaluation Instructions: / 1. Examine the question closely to understand its requirements. / 2. Read each candidate answer thoroughly and assess its relevance and accuracy about the question. / 3. Choose the answer that most accurately and completely addresses the question. / 4. Ignore the candidate answers if they do not give a direct answer, for example, using 'unable to ...', 'as an AI ...'. / 5. Copy the chosen answer exactly as it is presented, maintaining its original format. / 6. Adhere to the constraints: {constraint}. / Note: If none of the answers fully meet the question's criteria, select the one closest to fulfilling them.` |

## Table 11. Cost, token consumption, and time requirements
Experiments use gpt-3.5-turbo-1106 if marked with GPT-3.5T, or gpt-4-1106-preview otherwise.

| Experiment | Cost (USD) | # Prompt Tokens | # Completion Tokens | Time (h) |
|---|---|---|---|---|
| TOT - Mini Crosswords | 65.61 | 1,515,826 | 2,013,511 | 8.5 |
| GPTSwarm - Mini Crosswords Edge-Opt (GPT-3.5T) | 77.42 | 50,394,028 | 13,511,265 | 2.82 |
| GPTSwarm - Mini Crosswords Edge-Opt-Eval (GPT-3.5T) | 9.89 | 6,448,660 | 1,718,613 | 0.73 |
| GPTSwarm - Mini Crosswords Edge-Opt-Eval | 377.54 | 13,137,160 | 8,205,522 | 5.56 |
| GPTSwarm - Mini Crosswords Node-Opt (GPT-3.5T) | 11.22 | 7,468,797 | 1,876,246 | 0.83 |
| GPTSwarm - Mini Crosswords Node-Opt-Eval (GPT-3.5T) | 28.18 | 22,791,158 | 2,693,575 | 0.91 |
| GPTSwarm - HumanEval w/o Opt | 1.61 | 59,646 | 33,951 | 0.68 |
| GPTSwarm - HumanEval w/ Opt | 28.46 | 2,298,140 | 182,594 | 1.49 |
| GPTSwarm - GAIA (Level 1) - Agent(TOT) | 2.21 | 123,801 | 32,599 | 1.05 |
| LLM-Debate - MMLU (3A3T) | 32.8 | 1,689,960 | 530,005 | 8.36 |
| DyLAN - MMLU optimization (3A3T) | 105.93 | 5,671,276 | 1,640,566 | 25.4 |
| DyLAN - MMLU inference (3A3T) | 14.99 | 628,009 | 290,472 | 4.75 |
| GPTSwarm - MMLU optimization (3A3T) | 5.32 | 361,812 | 56,770 | 0.9 |
| GPTSwarm - MMLU inference (3A3T) | 1.82 | 113,233 | 22,923 | 0.31 |

**Covers:** Appendix task-solving prompts — Tables 9–10 prompts and Table 11 costs
