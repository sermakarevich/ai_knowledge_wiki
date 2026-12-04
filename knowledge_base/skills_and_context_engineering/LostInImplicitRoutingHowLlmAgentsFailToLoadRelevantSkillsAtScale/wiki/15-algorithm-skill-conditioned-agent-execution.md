> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Algorithm 1 Skill-Conditioned Agent Execution
**In one sentence:** Algorithm 1 defines skill-conditioned execution as preselecting skills P ← π(I, Ss), formatting metadata, building context, then looping execution-model tool calls with Execute/Append until no tool call remains before verifying with V(F), with Algorithms 2–3 and Appendix L specifying the hybrid/baseline preselectors and prompt templates that enforce explicit skill loading.
## Key points
- Algorithm 1 takes task τ = (I, F, V, G), skills Ss, preselector π, and execution model Me, and ensures verifier result r.
- Algorithm 1 steps are: P ← π(I, Ss); M ← FormatMetadata(P); x ← BuildContext(I, M); while HasToolCall(y ← Me(x)) do o ← Execute(y, F), x ← Append(x, y, o); then r ← V(F) and return r.
- Algorithm 2 (Hybrid preselection) takes instruction I, skills Ss, models Mp, Memb, queries n, candidate budget B, final budget k, and ensures selected skills P.
- Algorithm 2 steps are: Q ← Mp.GenerateQueries(I, n); E ← {(u, Memb(m(u))) : u ∈ Ss}; C ← ∅; for each q ∈ Q embed vq ← Memb(q), rank Rq ← RankBySim(vq, E), add C ← C ∪ TopUnseen(Rq, ⌈B/n⌉); then P ← Mp.SelectSkills(I, C, k) and return P.
- Algorithm 3 (Baseline preselectors) takes instruction I, skills Ss, budget k, selector model Mp, embedding model Memb, and ensures exposed skill set P, with Naive returning Ss, LLM preselect formatting metadata then SelectSkills then MatchSkills, and RAG preselect embedding I and metadata then RankBySim then TopK.
- The execution-agent initial prompt skeleton requires JSON with "analysis", "plan", "commands" (array of {"keystrokes", "duration"}) and optional "task_complete", with verbatim keystrokes executed and newline needed for bash commands.
- The SKILL SYSTEM block requires checking "available_skills" before executing commands, loading via `cat <location>`, signalling load with ONLY `{"load_skill": "skill-name"}`, and using loaded skill workflows instead of custom solutions; only skills in the exposed metadata block can be loaded, so preselection determines the visible action space.
---
## Algorithm 1 Skill-conditioned agent execution
**Covers:** Section 17, Algorithm 1 (Require/Ensure + steps 1–9)

| Item | Text in chunk |
|---|---|
| Require | task τ = (I, F, V, G), skills Ss, preselector π, execution model Me |
| Ensure | verifier result r |
| Step 1 | P ← π(I, Ss) |
| Step 2 | M ← FormatMetadata(P) |
| Step 3 | x ← BuildContext(I, M) |
| Step 4 | while HasToolCall(y ← Me(x)) do |
| Step 5 | o ← Execute(y, F) |
| Step 6 | x ← Append(x, y, o) |
| Step 7 | end while |
| Step 8 | r ← V(F) |
| Step 9 | return r |

The chunk also notes selected skills can be matched against the golden set via skill names.

## Algorithm 2 Hybrid preselection
**Covers:** Section 17, Algorithm 2 (Require/Ensure + steps 1–10)

| Item | Text in chunk |
|---|---|
| Require | instruction I, skills Ss, models Mp, Memb, queries n, candidate budget B, final budget k |
| Ensure | selected skills P |
| Step 1 | Q ← Mp.GenerateQueries(I, n) |
| Step 2 | E ← {(u, Memb(m(u))) : u ∈ Ss} |
| Step 3 | C ← ∅ |
| Step 4 | for q ∈ Q do |
| Step 5 | vq ← Memb(q) |
| Step 6 | Rq ← RankBySim(vq, E) |
| Step 7 | C ← C ∪ TopUnseen(Rq, ⌈B/n⌉) |
| Step 8 | end for |
| Step 9 | P ← Mp.SelectSkills(I, C, k) |
| Step 10 | return P |

## Algorithm 3 Baseline preselectors
**Covers:** Section 17, Algorithm 3 (Require/Ensure + steps 1–11)

| Item | Text in chunk |
|---|---|
| Require | instruction I, skills Ss, budget k, selector model Mp, embedding model Memb |
| Ensure | exposed skill set P |
| Steps 1–2 | Naive(I, Ss): return Ss |
| Steps 3–6 | LLMPreselect(I, Ss, k, Mp): M ← FormatMetadata(Ss); N ← Mp.SelectSkills(I, M, k); return MatchSkills(N, Ss) |
| Steps 7–11 | RAGPreselect(I, Ss, k, Memb): vI ← Memb(I); E ← {(u, Memb(m(u))) : u ∈ Ss}; R ← RankBySim(vI, E); return TopK(R, k) |

Verbatim description in chunk:

> "The Naive snippet returns the whole installed skill set. The LLM preselection snippet first formats the full metadata list, then asks a selector model to name skills, and finally matches the returned names back to installed skills. The RAG snippet embeds the instruction and skill metadata, ranks skills by embedding similarity, and returns the top-k skills."

## Appendix L Prompt templates and execution-agent skeleton
**Covers:** Section L–L.1, execution-agent initial prompt skeleton and SKILL SYSTEM block

Verbatim framing:

> "This appendix gives the prompt templates. The execution agent receives skill metadata and must explicitly load a skill before using its longer instructions; preselection prompts instead return only [skill names so that selected skills can be matched against the golden set]."

> "The execution prompt separates invocation from routing. It can only load skills that appear in the exposed metadata block, so the preselection stage directly determines the action space visible to the agent."

Execution-agent skeleton (verbatim fields/structure):

- Preamble: "You are an AI assistant tasked with solving command-line tasks in a Linux environment. You will be given a task description and the output from previously executed commands."
- Required response JSON: `{"analysis": ..., "plan": ..., "commands": [{"keystrokes": "ls −la\n", "duration": 0.1}, {"keystrokes": "cd project\n", "duration": 0.1}], "task_complete": true}`
- Required fields: "analysis", "plan", "commands"; optional: "task_complete" (defaults to false if not present).
- Command object: "keystrokes" (required string, used completely verbatim, most bash commands should end with `\n`); "duration" (seconds to wait, defaults to 1.0).
- Placeholders: `{skills_block}`, `{active_skills}`, `{instruction}`, `{terminal_state}`.

SKILL SYSTEM block (verbatim rules):

> "If skills are available (shown in "available_skills"), you MUST check if any skill matches the task BEFORE executing commands."

> "To load a skill, use: cat <location> (where location is from the skill's <location> tag above)"

> "To load a skill, respond with ONLY this JSON (no other fields): {"load_skill": "skill−name"}"

> "After a skill is loaded, proceed with the normal response format above."

> "Skills contain best−practice workflows − use them instead of writing custom solutions."

## L.2 LLM preselection prompt
**Covers:** Section L.2, LLM preselection prompt fragment

Verbatim content in chunk:

> "You are a skill−routing assistant. Given a task description and available skills, select the skills most likely to be useful."

> "## Your Selection (JSON array of skill names)"

> "This final-selection prompt is the same as the LLM preselection prompt."
