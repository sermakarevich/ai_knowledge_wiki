> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# langchain-ai/langgraph — X post
## Post
Interesting read on agents from LangChain, makers of LangChain, suggesting saved state, not chat memory.
Steps checkpoint per thread plus shared store. Pause, edit, resume.
I buy resume-by-default. Note v1.2 broke old readers.
Do you checkpoint agents?
https://github.com/langchain-ai/langgraph
## Long version
Interesting read on agents from LangChain, makers of LangChain, suggesting saved state, not chat memory.

LangGraph runs steps as graphs, checkpointed per thread (thread_id), plus a shared store across threads, so you can pause, edit state, and resume.

I buy resume-by-default.

Caveat: the hardest resume claims are asserted, not shown here, and v1.2 snapshots broke old readers, so I would test resume on Postgres with a human-approval gate first.

How do you handle human approval in long agent runs?
https://github.com/langchain-ai/langgraph
## Reply
LangChain team, langchain-ai/langgraph repo (2026)
## Media
none
## Why this angle
The source's core idea is that agent state should be persisted infrastructure with resume, branch, and audit by default, carried by the post's line "suggesting saved state, not chat memory".
The take (resume-by-default) and evidence (per-thread checkpoints plus shared store, with the v1.2 DeltaChannel break as warning label) were chosen over the prebuilt ReAct loop and deploy story because durable state plus dual-plane memory is what the critical thinking marks genuinely new and substantive.
