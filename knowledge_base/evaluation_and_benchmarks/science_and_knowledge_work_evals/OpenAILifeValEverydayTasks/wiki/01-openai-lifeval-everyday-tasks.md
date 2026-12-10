> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# OpenAI LifeVal: agents for everyday life tasks
**In one sentence:** OpenAI's LifeVal benchmark ranks 148 everyday life tasks worth over $1.7T/year by what 3,837 US consumers would pay an assistant to handle, then turns the most valuable into 169 rubric-graded agent tasks where scores rise from GPT-5.2 to GPT-6 Astra but the dominant failure is wrong answers from missing facts in past chats.
## Key points
- 3,837 US consumers ranked 148 life tasks by willingness to pay; together the tasks are worth over $1.7 trillion per year.
- LifeVal converts the most valuable tasks into 169 agent tasks covering managing finances, moving apartments, searching for a job, and finding childcare.
- Each task is written by someone who has done it many times in real life, using their own ChatGPT conversations, memories, and files.
- Every task ships with a rubric, a working environment plus an offline copy of the web, and passes three rounds of human review.
- Scores rise steadily from GPT-5.2 to GPT-6 Astra.
- The most common failure for every model is a wrong answer or recommendation, often because the model missed a fact sitting in the user's past chats.
- On criteria tied only to past conversations the win rate was 33%, compared with 48% for saved memories.
- Builder takeaway quoted from the chunk: "If you build assistants with memory, test whether the agent actually finds what the user told it weeks ago."
---
## Task selection and value
**Covers:** chunk section "@dair_ai — 2026-11-05T13:41:04+00:00" (survey and ranking)

| Item | Value (verbatim from chunk) |
|---|---|
| Consumers surveyed | 3,837 US consumers |
| Life tasks ranked | 148 life tasks, ranked by what people would pay an assistant to handle |
| Aggregate value | over $1.7 trillion a year |

## LifeVal task construction
**Covers:** chunk section "@dair_ai — 2026-11-05T13:41:04+00:00" (169 agent tasks)

- 169 agent tasks built from the most valuable ranked tasks.
- Authorship: "Each one is written by someone who has done the task many times in real life, using their own ChatGPT conversations, memories, and files."
- Example domains: managing finances, moving apartments, searching for a job, and finding childcare.
- Quality controls: "Every task comes with a rubric, a working environment and an offline copy of the web, and passes three rounds of human review."

## Results and failure mode
**Covers:** chunk section "@dair_ai — 2026-11-05T13:41:04+00:00" (scores and memory retrieval)

- Trend: "Scores rise steadily from GPT-5.2 to GPT-6 Astra."
- Dominant failure: "The most common failure for every model is a wrong answer or recommendation, often because the model missed a fact sitting in the user's past chats."
- Past-conversation-only criteria win rate: 33%, versus 48% for saved memories.
- Implication (verbatim): "If you build assistants with memory, test whether the agent actually finds what the user told it weeks ago."
