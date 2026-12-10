[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Recall Setting, All-Gold Coverage, and Figure 5: Plan-First vs Preselection
**In one sentence:** Explicitly prompting agents to plan skill use first still recalls far fewer golden skills than isolated LLM preselection (39.9% vs 70.6% recall), and two Figure 5 traces show planned skills going unloaded, supporting instruction interference.
## Key points
- On the same 10-task subset, Plan-first planned recall is 39.9% versus 70.6% for isolated LLM preselection, measured against each task's golden skills.
- All-gold coverage (runs covering all golden skills) is 20.5% for Plan-first versus 54.4% for LLM preselection.
- Planned recall is lower than final loaded recall because agents sometimes load skills absent from the initial plan; "actually loaded" counts both load_skill calls and direct reads of skill files.
- Both settings see nearly the same context (task instruction plus full metadata) and differ mainly in the system prompt: preselection asks only for skill selection, while Plan-first asks the agent to solve the task and choose skills first.
- Descriptions have two functional roles: during execution they act as conditional sub-instructions ("load this skill when its situation arises"), while in routing-only selection they are semantic-matching inputs rather than instructions to monitor.
- Figure 5 Case 1: GLM-5 explicitly plans to load pid-controller, vehicle-dynamics, and simulation-metrics, but opens only the first, and the run fails.
- Figure 5 Case 2: MiniMax M2.5 writes a step-by-step plan for a D3 visualization that mentions no skill and never loads d3-visualization, and the run fails.
- Masking names or locations alone helps less (43.7% and 47.5%), and masking both together reaches only 51.7%, showing remaining descriptions still suppress golden-skill loading beyond competition among explicit loading targets.
---
## Table 9: planned golden-skill selection quality
**Covers:** Table 9 and surrounding text (Plan-first response vs isolated LLM preselection, same 10-task subset)

| Setting | Recall | All-gold |
|---|---|---|
| Plan-first prompt | 39.9 | 20.5 |
| LLM preselection | 70.6 | 54.4 |

Table caption in chunk: "Table 9: Golden-skill selection quality (%) in the Plan-first response versus isolated LLM preselection on the same 10-task subset. Recall is computed against the task's golden skills."

Additional notes from chunk:
- "Actually loaded counts both load_skill calls and direct reads of skill files."
- "this planned recall is lower than final loaded recall because agents sometimes load skills absent from the initial plan."
- "Both settings see nearly the same context, the task instruction plus the full metadata, and differ mainly in the system prompt: LLM preselection asks only for skill selection, whereas Plan-first asks the agent to solve the task and to choose skills first."
- "Despite this explicit reminder, Plan-first recalls far fewer golden skills (39.9% vs. 70.6%) and covers all golden skills in far fewer runs (20.5% vs. 54.4%)."
- "Routing and beginning the task thus compete within the same response."

## Descriptions have two functional roles
**Covers:** instruction-interference discussion adjacent to Table 9

- "Implicit routing suffers from instruction interference. The Plan-first prompt improves over the original condition but remains weaker than explicit preselection."
- "During execution, descriptions act as conditional sub-instructions (load this skill when its situation arises), creating a multi-instruction-following problem alongside the task."
- "In routing-only selection, they are instead semantic-matching inputs rather than instructions to monitor."
- "This role shift helps explain why agents select skills more reliably when selection is their sole objective, even with the full library visible."
- Masking context in chunk: "Masking names or locations alone helps less (43.7% and 47.5%), and masking both together reaches only 51.7%."
- "The latter removes the explicit targets for load_skill and direct file reads, although agents could still find the files by exploring."
- "That the remaining descriptions still suppress golden-skill loading shows that their effect extends beyond competition among explicit loading targets."

## Figure 5 case study: two plan-first failures
**Covers:** Section 4.3 case study, Figure 5 two trace cases under the plan-first prompt

- "Traces further support instruction interference. Figure 5 shows two plan-first failures."
- "In Case 1, GLM-5 explicitly plans to load pid-controller, vehicle-dynamics, and simulation-metrics, but opens only the first."
- "In Case 2, MiniMax M2.5 writes a step-by-step plan for a D3 visualization that mentions no skill, and never loads d3-visualization."
- "Both runs fail."
- "A prompt nudge thus does not reliably separate routing from execution; reducing the visible skill set addresses both forms of interference more directly."

## Practical recommendations (Section 5, as present in chunk)
**Covers:** Section 5 Practical Recommendations

- "Because irrelevant descriptions interfere with both routing and task execution, narrowing the visible skill set before execution is more reliable than strengthening prompt instructions, and the right method depends on scale."
- "For small curated libraries, implicit routing remains usable, but systems should track which skills are selected and loaded rather than rely on task success alone."
- "Around the hundred-skill scale, explicit preselection should become the default; direct LLM preselection is simple and strong while the full metadata list fits in context."
- "For thousands of skills, full-list LLM preselection becomes expensive or infeasible, and hybrid preselection (retrieval for a compact candidate set, then an LLM selector) is the strongest option in our experiments, improving relevant-skill coverage while keeping the execution context small."
- "Since fixed preselection can omit skills needed later and adds latency, deployments should also monitor coverage and response time."
- "Prompt reminders to consider skills are a lightweight safeguard that should complement, not replace, preselection."
- "For evaluation, benchmarks of skill-using agents should report loaded-skill recall and zero-load rate alongside task success, since Pass@3 alone can hide routing failure."

## Related work and conclusion fragments (Sections 6-7, as present in chunk)
**Covers:** Sections 6 Related Work and 7 Conclusion as captured in this chunk

- Skill-routing contrast: "replacing irrelevant metadata with placeholders largely restores golden-skill loading, so the collapse stems mainly from semantic and instruction interference rather than length alone (Section 4)."
- "We documented skill routing collapse: as libraries grow, agents increasingly load fewer or no skills even though the relevant skills remain available, and loading other skills instead is too rare to explain this decline."
- "Masking only irrelevant descriptions largely restores skill loading, whereas explicitly planning skill use with the metadata intact remains less effective than preselection."
- "These findings point to semantic interference from descriptions and instruction interference when skill choice competes with task completion."
- "Preselection can stabilize skill use but introduces coverage and latency trade-offs."
- "Growing skill libraries therefore call for explicit routing and for evaluating skill use, not task success alone."
- "A natural next step is routing that revisits the selected subset during execution, recovering skills that fixed preselection omits without exposing the full library."
