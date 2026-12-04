> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory — In Plain Language

## What is this about?

AI chat assistants forget. Each model can only "see" a limited amount of text at once, called its context window. Anything outside that window is gone.

This paper presents **Mem0**, a memory layer that sits next to the AI model. It reads a conversation as it happens, writes down the important facts, and keeps them in a store. When the user asks something later, Mem0 looks up only the few facts that matter and hands them to the model.

The paper also presents **Mem0g** (the "g" is for graph). It keeps the same facts but stores them as a web of connected things: people, places, and how they relate.

The authors test both on a benchmark called LOCOMO. It is a set of long conversations (about 600 dialogue turns, roughly 26,000 tokens each) with questions about what was said earlier.

## Why does it matter?

Think of a helpful assistant that forgets you are vegetarian and dairy-free, then suggests chicken. That is the problem the paper opens with.

- **Bigger windows do not fix it.** Windows now range from 128K tokens to millions. But history eventually outgrows any window. Conversations also jump between topics, so key facts get buried in irrelevant text. Models also use far-away information less well.
- **Reading everything is slow and costly.** The "paste the whole conversation in" approach is the most accurate in the paper (about 73% by the judge score). But it takes about 17 seconds at the slow end (95th percentile) for a single answer.
- **Trust matters.** In healthcare, education and enterprise support, an agent that contradicts earlier facts loses user trust.

The headline claim: Mem0 gets close to full-context accuracy, but answers about 91% faster and uses over 90% fewer tokens.

## How does it work?

### Step 1: Extract
For every new pair of messages, an LLM (GPT-4o-mini in the experiments) is shown:
- a short summary of the conversation so far,
- the last 10 messages,
- the new messages.

It returns a list of candidate facts worth remembering. A background job refreshes the summary, so this step is not slowed down.

### Step 2: Update
For each candidate fact, Mem0 finds the 10 most similar memories already stored. It does this by comparing "meaning fingerprints" (embeddings). The LLM then picks one of four actions:

| Action | When |
|---|---|
| ADD | The fact is new |
| UPDATE | It adds more detail to an existing memory |
| DELETE | It contradicts an old memory |
| NOOP | Nothing needs to change |

There is no separate classifier. The LLM makes this choice itself through a tool call.

### Step 3: Retrieve
At question time, Mem0 searches its store for the few memories closest to the question. It gives only those to the model, along with a prompt that asks for short answers and tells the model to prefer the newest memory.

### The graph version (Mem0g)
- An LLM turns facts into triplets such as *Alice — lives_in — Paris*. They are stored in a Neo4j graph database.
- Similar entities are merged, so "Alice" is not stored twice.
- When a fact becomes outdated, the old link is marked **invalid** rather than deleted. This keeps history, which helps with questions about time.
- Retrieval works two ways: start from the entities named in the question and explore their links, or match the whole question against every stored triplet.

### What they found
- **Accuracy (judge score):** Mem0 gets 66.88% and Mem0g 68.44%. The best retrieval-over-raw-text setup gets about 61%, and full context about 73%.
- **Question types:** Mem0 wins single-hop and multi-hop questions. Mem0g wins temporal (time) questions. Zep, a commercial memory system, narrowly wins open-domain questions. OpenAI's memory feature scores under 15% on time questions because its memories mostly lacked timestamps.
- **Speed:** Mem0's total 95th-percentile latency is 1.44 s (92% lower than full context). Mem0g's is 2.59 s (85% lower). Another memory system, LangMem, takes about 60 s to search.
- **Size:** Mem0 stores about 7k tokens per conversation and Mem0g about 14k. Zep's graph stores over 600k. The raw conversation is about 26k.
- **Readiness:** Zep's memories often could not be retrieved correctly until hours later, because of background processing. Mem0 builds its graph in under a minute.

## Where can this be used?

- **Personal assistants** that remember preferences, diets, schedules and past decisions across weeks of chats.
- **Customer support agents** that recall a customer's earlier issues without re-reading the whole ticket history.
- **Healthcare and education tools** where continuity across sessions is important.
- **Enterprise copilots** that must answer fast and cheaply at scale, where reading a full history on every query is too costly.
- **Any agent platform** that needs memory it can use right away. Mem0 is searchable within a minute, so it suits live, real-time use.

Choose Mem0 for simple fact lookups and the lowest latency. Choose Mem0g when questions depend on relationships or time, and you can accept a little extra delay.

## Conclusions & takeaways

1. Smart memory beats big windows for cost and speed. Selecting facts, not stuffing history, cuts latency by about 85–92%.
2. There is still a trade-off. Full context is a bit more accurate (about 73% vs 66.88–68.44%), so memory buys speed and savings at a small accuracy cost.
3. Graphs help only for some questions. They gain on time-related ones but add nothing for single-hop or multi-hop questions.
4. Memory stores should stay small. Mem0 is smaller than the raw conversation, while Zep's design bloats to about 20 times the conversation.
5. Memory must be usable immediately. Delays of hours before new facts can be retrieved make a system impractical for real-time apps.
6. Cautions: the OpenAI baseline was given all of its memories, not a selected few. The judge prompt is deliberately lenient. All results come from one benchmark and mostly one model (GPT-4o-mini).
7. Future work: faster graph operations, hierarchical memory, more human-like consolidation, and support for procedural and multimodal memory.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context window | How much text a model can read at once; anything outside is invisible to it |
| Token | A small chunk of text (roughly three-quarters of a word) that models count and bill by |
| Embedding | A list of numbers that captures the meaning of text, so similar meanings can be found by comparison |
| RAG | Retrieval-augmented generation: look up relevant text chunks and give them to the model before it answers |
| Full-context | Giving the model the entire conversation every time, with no memory layer |
| Knowledge graph | A web of things (nodes) joined by labeled links, such as *Alice — lives_in — Paris* |
| LOCOMO | The benchmark of long conversations with questions about earlier content |
| Single-hop / multi-hop | Answer sits in one place vs. must be pieced together from several |
| LLM-as-a-Judge (J) | Another LLM grades each answer as correct or wrong against the gold answer |
| p95 latency | The response time that 95% of requests beat; it shows slow-case performance |
| NOOP | "No operation": leave memory unchanged |
