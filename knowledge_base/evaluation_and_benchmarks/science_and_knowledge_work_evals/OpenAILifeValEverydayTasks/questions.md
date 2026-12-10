---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: @dair_ai — 2026-11-05T13:41:04+00:00
### Q1. How did LifeVal rank everyday tasks, and what was the aggregate value?
> [!tip]- Answer
> LifeVal surveyed 3,837 US consumers who ranked 148 life tasks by what they would pay an assistant to handle. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
### Q2. How many agent tasks does LifeVal contain, and which everyday domains do they cover?
> [!tip]- Answer
> LifeVal turns the most valuable ranked tasks into 169 agent tasks covering managing finances, moving apartments, searching for a job, and finding childcare. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
### Q3. Who writes each LifeVal task, and what personal materials do they build it from?
> [!tip]- Answer
> Each task is written by someone who has done the task many times in real life, using their own ChatGPT conversations, memories, and files. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
### Q4. What makes each LifeVal task gradable and reproducible?
> [!tip]- Answer
> Every task ships with a rubric, a working environment plus an offline copy of the web, and passes three rounds of human review. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
### Q5. How do model scores trend across generations, and what is the dominant failure mode?
> [!tip]- Answer
> Scores rise steadily from GPT-5.2 to GPT-6 Astra, yet the most common failure for every model is a wrong answer or recommendation, often because the model missed a fact in the user's past chats. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
### Q6. How does performance on past-conversation criteria compare with saved memories, and what should builders test?
> [!tip]- Answer
> On criteria tied only to past conversations the win rate was 33%, compared with 48% for saved memories, so builders should test whether the agent actually finds what the user told it weeks ago. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
### Q7. Should a team building a memory-enabled assistant prioritize past-chat retrieval testing before shipping?
> [!tip]- Answer
> Yes, because past-conversation criteria lag saved memories (33% versus 48%) and missed chat facts drive the dominant wrong-answer failure, so verifying retrieval of weeks-old user facts is the highest-value check. See [[wiki/01-openai-lifeval-everyday-tasks|OpenAI LifeVal: agents for everyday life tasks]].
