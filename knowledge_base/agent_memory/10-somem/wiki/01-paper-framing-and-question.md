> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Can LLM Agents Organize Their Own Memory?
**In one sentence:** The paper asks whether LLM agents can organize their own persistent memory using ordinary linked documents, and introduces self-organized memory (SOMEM), where the agent decides what to summarize, how to group related information, and when to revise topics, with every summary linked to original interactions as evidence.
## Key points
- In most LLM agents weights are fixed after deployment, so new information (preferences, task progress, environment changes) must be retained in external memory.
- Existing approaches often rely on predefined records and fixed organizational rules, which cannot readily accommodate evolving tasks and interactions.
- SOMEM stores memory in linked documents: the agent decides what to summarize, how to group related information, and when to revise existing topics.
- Every summary the agent produces stays linked to the original interactions as evidence, and the runtime validates updates and automatically derives temporal, relational, and recent-memory views.
- At query time the agent chooses what to search and read, following document links and inspecting original evidence as needed.
- On LoCoMo, BEAM-100K, and LongMemEval-S, SOMEM outperforms the strongest baseline by 2.66, 3.10, and 2.00 percentage points, respectively.
- The constructed memory can be reused across models, and additional reasoning effort can further improve answer quality.
- Code is available at: https://github.com/Qi202/SoMem.
---
## Abstract and framing
**Covers:** chunk 01-can-llm-agents-organize-their-own (title, authors, abstract, introduction opening)

The chunk contains the paper title "Can LLM Agents Organize Their Own Memory?", authors Zichuan Fu, Junjia Qi (equal contribution), Wenlin Zhang, Yimin Deng, Shirong Wang, Jinyang Li, Xian Wu, Xiangyu Zhao (corresponding), affiliations City University of Hong Kong and Tencent Jarvis Lab, and arXiv identifier arXiv:2611.11929v1 [cs.AI] 9 Nov 2026.

Verbatim central question from the abstract:

> "This raises the question: can LLM agents organize their own memory using ordinary documents?"

Verbatim SOMEM description from the abstract:

> "We introduce self-organized memory (SOMEM), a framework that stores memory in linked documents. The agent decides what to summarize, how to group related information, and when to revise existing topics, and every summary it produces stays linked to the original interactions as evidence."

Verbatim runtime and query-time claims from the abstract:

> "The runtime validates updates and automatically derives temporal, relational, and recent-memory views from the organized content."

> "At query time, the agent chooses what to search and read, following document links and inspecting original evidence as needed."

Exact reported gains:

| Benchmark | Gain over strongest baseline |
|---|---|
| LoCoMo | 2.66 percentage points |
| BEAM-100K | 3.10 percentage points |
| LongMemEval-S | 2.00 percentage points |

## Why persistent memory is needed
**Covers:** chunk 01-can-llm-agents-organize-their-own (Introduction opening)

Key claims present in the chunk:

- During deployment, LLM agents encounter new information, including user preferences, task progress, and changes in the environment, which is not incorporated into their fixed model parameters.
- External memory preserves information across interactions and supplies relevant records as context for later requests.
- Such persistent context lets an agent personalize responses, continue earlier activities, and use background knowledge acquired through experience.
- As conversations extend across sessions, context can include facts and events absent from the current request but necessary for interpreting it.
- Designing agent memory requires deciding what to save, how to organize and update it, and how to access it for a task; the information retained during construction determines the evidence available during retrieval and reading.
- Complete histories preserve detail but require the agent to locate relevant exchanges; compact records reduce text to inspect but may omit qualifications or context needed later.
- New interactions can revise an earlier fact, connect separate events, or change the period during which a statement holds, so memory must support both concise access and recovery of evidence needed to interpret changes.

## Existing methods mentioned
**Covers:** chunk 01-can-llm-agents-organize-their-own (Introduction prior-work paragraph, partial)

Only the methods named in the visible chunk text:

- MemoryBank and Mem0 extract and update compact records, while Mem0 also offers an entity–relation graph.
- A-Mem generates attributed notes and revises their associations as new memories arrive.
- LightMem and TiMem consolidate information through processing stages or temporal hierarchies.
- Model-controlled memory operations are established in MemGPT and the vector-backed semantic file interface of LSFS.

## Figure fragment (write/read loop)
**Covers:** chunk 01-can-llm-agents-organize-their-own (figure text at end of chunk)

The chunk ends with a partially garbled figure showing a write/read loop with persistent memory state after session t, formalized as Mt = (St, Tt, Ct, Gt, Lt, Rt), including:

- New session xt example: "Let's hold the Mar 18 meeting at the Community Center instead — the library is under repair."
- Source St described as "immutable evidence, archived by program", with entries [ρ1] Mar 5 and [ρ2] Mar 12.
- LLM Writer that "decides what to change" and proposes Topic/Core edits: create, update, merge, move, promote to Core; staged edits isolated until accepted.
- Topic Tt example file topics/community/reading-group.md with edit from "Mar 18 at Riverside Library [ρ1]" to "Mar 18 at Community Center [ρ1, ρ2]".
- Read side: question q "When and where is the meeting, and why did it move?", with Core Ct, Recent Rt, inventory, and LLM Reader that "decides what to read next" via y = Agent(q; Mt, F).
