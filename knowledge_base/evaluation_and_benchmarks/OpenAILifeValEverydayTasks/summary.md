# @dair_ai — 2026-11-05T13:41:04+00:00
**Article:** [..](https://x.com/dair_ai/status/2118337806120718495) — dair_ai, 2026-11-05

## Human Readable TL;DR
OpenAI asked 3,837 people in the United States what everyday jobs they would pay an assistant to take care of. Those jobs together are worth more than 1.7 trillion dollars a year. The team turned the most wanted jobs into 169 test jobs for AI helpers, covering things like money, moving, job hunting, and childcare. Newer models do better on these tests, but they still often give wrong answers because they miss details the person shared in earlier chats.

## TL;DR
OpenAI introduces LifeVal, a value-grounded evaluation for everyday-life assistance built from willingness-to-pay rankings by 3,837 US consumers across 148 life tasks worth over $1.7T per year. The most valuable tasks are converted into 169 agent tasks authored by people with repeated real-life experience, using their own ChatGPT conversations, memories, and files, each with a rubric, a working environment with an offline copy of the web, and three rounds of human review. Scores rise steadily from GPT-5.2 to GPT-6 Astra, while the dominant failure across all models is wrong answers or recommendations caused by missing facts in past chats, with past-conversation-only criteria at 33% win rate versus 48% for saved memories.

---

## Problem & Motivation
General agent evaluations often do not show which everyday tasks actually matter to people or what they would pay to have handled. LifeVal addresses this by first ranking 148 life tasks by what consumers would pay an assistant to handle, establishing an aggregate value of over $1.7 trillion per year, and then building agent tasks from the most valuable ones. The goal is to focus agent development on high-value, real-life work such as managing finances, moving apartments, searching for a job, and finding childcare, using realistic personal context rather than artificial setups.

## Main Original Ideas
1. **Value-ranked life-task survey:** ranking of 148 everyday tasks by willingness to pay from 3,837 US consumers, producing an aggregate estimate of over $1.7 trillion per year to prioritize what agents should be tested on.
2. **Real-author, real-context task construction:** 169 agent tasks built from the highest-value ranked tasks, each written by someone who has done the task many times in real life using their own ChatGPT conversations, memories, and files.
3. **Reviewed rubric and grounded environment:** every task ships with a rubric, a working environment plus an offline copy of the web, and passes three rounds of human review to support consistent and realistic grading.

## Key Findings
Scores on LifeVal rise steadily from GPT-5.2 to GPT-6 Astra, showing continued progress on everyday-life tasks. The most common failure for every model is a wrong answer or recommendation, often because the model missed a fact sitting in the user's past chats. This retrieval gap is quantified by the split between past-conversation-only criteria, at 33% win rate, and saved memories at 48%, indicating that finding information the user shared weeks ago remains weaker than using stored memories.

## Suggestions & Future Directions
The practical implication highlighted for builders is to directly test whether an assistant with memory actually finds what the user told it weeks ago. This points future work toward stronger retrieval over long-term chat history, better use of past conversations alongside saved memories, and continued expansion of realistic, high-value everyday tasks as a measure of progress.

## Authors & Institutions
The wiki source attributes the work to OpenAI as the creator of the LifeVal benchmark, shared via @dair_ai. No individual authors are listed in the available wiki material.
