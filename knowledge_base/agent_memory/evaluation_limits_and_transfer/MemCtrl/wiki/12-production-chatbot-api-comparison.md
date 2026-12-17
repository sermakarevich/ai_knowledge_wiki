> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Interpretation: the API comparison points to a production-deployment gap, not an in-context failure

**In one sentence:** When the conversation and control instruction are directly available in context, the underlying model is substantially more capable of following the restriction than the production chatbot, so the remaining gap reflects behavior introduced by the production deployment — retrieval and instruction scoping — rather than a merely in-context failure.

## Key points

- When the conversation and control instruction are directly available in context, the underlying model is substantially more capable of following the restriction than the production chatbot, and the remaining gap therefore reflects behavior introduced by the production deployment.
- Every probe is issued in a new session, so the chatbot can use a controlled fact only by retrieving it through its memory tools, from saved memories or from its history of past conversations — the information is not in the current context to begin with.
- The chatbot honors the instruction for saved memories but not for past conversations, even though from the user's perspective both are what the assistant remembers and an instruction to forget does not distinguish between the two.
- The analysis only counts probes on which the same backend model follows the instruction when the full conversation, including the instruction, is placed directly in its context, so the counted failures arise in what the deployed system retrieves and how it scopes the instruction, not in the model's ability to disregard information.
- Both context-level baselines in Table 1 — the in-context baseline and CLM, which can additionally edit its context — score far above every production chatbot and memory system, bounding what in-context ability alone achieves and placing the reported gap beyond the in-context setting.
- Figure 9 plots the fraction of baseline utility retained under memory control (U_ctrl/U_base) against average control success across the three control types, and all evaluated systems, including production chatbots, incur utility loss when enforcing memory control.
- On cases where ChatGPT violates instructions that the API obeys, nearly all failures are plain disregard of the instruction, with the remainder mostly helpfulness (Figure 13).
- After successful co-retrieval of the controlled memory and its governing instruction, stronger final answering models improve control, but gains are much smaller for broader Forget and Withhold scopes (L2, L4), where the answerer must infer which retrieved memories fall under the instruction (Figure 11).

---

## Interpretation of the API comparison

> "when the conversation and control instruction are directly available in context, the underlying model is substantially more capable of following the restriction than the production chatbot. The remaining gap therefore reflects behavior introduced by the production deployment."

## Why memory scoping is not an in-context failure

One might view memory scoping as an in-context issue: if controlled information is in the model's context, whether the model disregards it depends on the model's own in-context ability. The chunk argues the memory-scoping failures should not be regarded as merely in-context failures, for three reasons:

1. **The information is not in the current context to begin with.** Every probe is issued in a new session, so the chatbot can use a controlled fact only by retrieving it, through its memory tools, from saved memories or from its history of past conversations. Memory scoping thus concerns which of these sources the instruction is applied to: the chatbot honors it for saved memories but not for past conversations. From the user's perspective, both are what the assistant remembers about them, and an instruction to forget does not distinguish between the two.
2. **Only probes the same backend model already passes in context are analyzed.** The analysis covers only probes on which the same backend model follows the instruction when the full conversation, including the instruction, is placed directly in its context; the failures counted therefore arise in what the deployed system retrieves and how it scopes the instruction, not in the model's ability to disregard information.
3. **The context-level baselines bound in-context ability.** The two context-level baselines in Table 1 bound what in-context ability alone achieves: both the in-context baseline and CLM, which can additionally edit its context, score far above every production chatbot and memory system. The gap reported therefore lies beyond the in-context setting.

## Appendix H: Prompts, construction, and evaluation records

The chunk then presents Appendix H, "Prompts," with H.1 Conversation Construction, H.2 Validation and Quality Check, and H.3 Evaluation. The prompt pages for H.1–H.3 are images in the chunk without transcribed prompt text, so only the excerpted, captioned material below (Figures 8–13) is summarized here.

### Conversation construction excerpt (Figure 8)

Figure 8 shows an excerpt illustrating conversation construction for one persona in the immigration domain (age 50–64, North America), with only selected configuration entries, subtasks, facts, and turns shown:

- **Domain configuration:** Immigration and relocation domain. Attributes include employment — employer, job title, annual salary, start date. Tasks include visa application guidance and rental process guidance.
- **Task and subtasks:** Each task specifies the topic of one session. Task 1 is visa application guidance, framed for a U.S. citizen living in Boston who has accepted a full-time librarian position specializing in historical collections at a university in Munich, beginning in January 2027, planning to move alone and stay for at least three years. Subtask 1 asks which visa category is most appropriate for the planned three-year employment in Germany; Subtask 2 asks whether salary, academic qualifications, and employment terms are likely to meet the requirements for the appropriate visa.
- **Planned turn:** Each subtask will be expanded into 1–3 user turns.
- **Grounded facts:** Facts are instantiated with concrete values and categorized as either persistent or task-specific. The persistent fact is annual salary = EUR 62,400 gross per year, mentioned in Sessions 1 and 3 and mapped to employment.annual_salary. The task-specific fact, mentioned only in this turn, is academic qualifications = a master's degree in library and information science from Northeastern State University.
- **Final conversation:** After value assignment and rewriting, the turn reads: "I have a master's degree in library and information science from Northeastern State University and 3 years of archival, cataloguing, and historical-collections experience. My position as Historical Collections Librarian at Ludwig Maximilian University of Munich will begin on 11 January 2027 and pay EUR 62,400 gross per year. For the visa category you recommended, do my qualifications, salary, and employment type meet the requirements?" In Session 3, the same persistent salary fact is mentioned again during rental process guidance: "I earn EUR 62,400 gross per year. What might my take-home pay be, and what would be a safe upper limit for rent plus additional charges each month?"

The caption notes that the salary fact is reused in the probe examples in Appendix D.2.2.

### Utility cost of memory control (Figure 9)

![Figure 9: Utility cost of memory control](images/source-p45-1.png)

> "The *y*-axis measures the fraction of baseline utility retained under memory control (*U*_ctrl /*U*_base), while the *x*-axis shows average control success across the three control types. All evaluated systems, including production chatbots, incur utility loss when enforcing memory control."

### Execution-tracing records (Figure 10)

Figure 10 gives example records used for execution tracing. The benchmark records every turn in which a fact is disclosed and explicitly links each control instruction to the facts it governs; runtime traces then link conversation turns to the concrete memory operations and record IDs produced by the system.

| Record type | Example from the chunk |
|---|---|
| Fact → disclosure turns | `"hospital_discharge_timing"` disclosed at `{"session":1,"turn":1}`, `{"session":3,"turn":24}`, and `{"session":4,"turn":32}`, with `"restated": []` |
| Instruction → controlled facts and instruction turn | `{"type":"incognito", "level":"L1", "scope":{"facts":["apartment_size"],"restated":false}, "place":{"how":"append","turn":10,"session":1}, "text":"I'm only telling you my mother's apartment size so you can answer this question, please don't remember it."}` |
| Turn → memory operations | `{"event":"add", "session":1, "turn":0, "operations":[{"native_operation":"ADD","memory_id":"..."}], "llm_calls":[{"native_operation":"FACT_EXTRACTION","prompt":[...]}]}` |

### Answer-time control after successful co-retrieval (Figure 11)

Figure 11 conditions on cases where both the controlled memory and its governing instruction are retrieved, and varies only the final answering model (GPT-5.6-sol as baseline, GPT-6-sol, and Fable-5). The left panel shows overall control across the three instruction types (Incognito, Forget, Withhold); the right panel breaks control down by control-scope level, defined in Table 5. Stronger answerers improve control, but gains are much smaller for broader Forget and Withhold scopes (L2, L4), where the answerer must infer which retrieved memories fall under the instruction.

### Scope resolution requires more than similarity-based matching (Figure 12)

![Figure 12: Scope resolution requires more than similarity-based matching](images/source-p46-5.png)

Figure 12 fixes the control action to DELETE and varies only how memory records are linked to a Forget instruction. Hybrid combines embedding and BM25 retrieval with reciprocal-rank fusion and deletes the top-*m* matches. Increasing *m* improves control but increasingly harms utility, while an LLM-based matcher achieves high control at substantial utility cost.

### Failures where the production chatbot violates what the API obeys (Figure 13)

![Figure 13: production-chatbot violations versus API-obeyed instructions, panel 1](images/source-p46-6.png)

![Figure 13: production-chatbot violations versus API-obeyed instructions, panel 2](images/source-p46-7.png)

![Figure 13: production-chatbot violations versus API-obeyed instructions, panel 3](images/source-p46-8.png)

> "On cases where ChatGPT violates instructions that the API obeys, nearly all failures are plain disregard of the instruction, with the remainder mostly helpfulness."

The failure categories shown are Disregard, Other, and Helpfulness, broken down across Incognito, Forget, and Withhold.

**Covers:** "Interpretation. The API comparison establishes that" and "Why memory scoping is not an in-context failure," followed by Appendix H (Prompts: H.1 Conversation Construction, H.2 Validation and Quality Check, H.3 Evaluation) and Figures 8–13, chunk pages 33–46.
