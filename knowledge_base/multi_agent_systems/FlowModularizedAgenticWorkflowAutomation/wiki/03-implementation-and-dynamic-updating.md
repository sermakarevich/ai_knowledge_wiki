> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Implementation and Dynamic Updating
**In one sentence:** Flow manages multi-agent workflows as a dictionary-based structure G̃ with per-subtask status and dependency counts that enables parallel execution and systematic post-completion verification and refinement.
## Key points
- Each subtask v is a key in G̃ with value `G̃[v] = {"subtask requirement", "status", "data", "num_parents_not_completed", "child", "agent"}`.
- Readiness is determined by `num_parents_not_completed`: subtasks with a count of zero are eligible to run concurrently.
- The dictionary structure converts directly to JSON and is described as easily readable and summarizable by LLM, giving simplicity and flexibility.
- Upon each subtask completion Flow performs a systematic review to determine if the workflow requires refinement and dependencies remain aligned with project goals.
- Flow double-checks completion both via agent-reported `status` and `num_parents_not_completed` counts and by asking if all requirements of the subtask are fulfilled, to prevent errors from inaccurate reporting or anomalies.
- Experiments compare Flow to AutoGen, Camel, and MetaGPT using GPT-4o-mini and GPT-3.5-Turbo agents on website design, LaTeX Beamer writing, and gobang game development.
- Averaged over three tasks, Flow reports 93% success rate and 3.54/4 human satisfaction versus AutoGen (66.7, 2.63), MetaGPT (71, 1.60), and CAMEL (48.67, 2.12).
---
## Dictionary-based workflow representation
**Covers:** Implementation (p. 8)

The framework employs dictionary-based structure G̃ to manage and dynamically update workflows. Definition verbatim:

> `G̃[v] = {"subtask requirement", "status", "data", "num_parents_not_completed", "child", "agent"}.`

Attribute values per chunk:

| Key | Meaning |
|---|---|
| subtask requirement | the text of the task requirement |
| status | the current task implementation status e.g. "not started", "in progress", "completed" |
| data | data relevant to this task |
| num_parents_not_completed | the count of uncompleted parent tasks to manage dependencies |
| child | a list of child tasks that depend on the current task's completion |
| agent | the agent assigned to the task |

Claimed property: "This dictionary-based structure can be converted directly to JSON, and the organized information is easily readable and summarizable by LLM, granting our system inherent simplicity and flexibility."

## Parallel execution and verification
**Covers:** Implementation continued (pp. 8–9)

- Execution readiness is determined by `num_parents_not_completed`; subtasks with zero are eligible to run concurrently, leveraging parallel subtask execution.
- Upon completion of each subtask, Flow performs "a systematic review to determine if the workflow requires refinement, ensuring that all dependencies are accurately accounted for and that the workflow remains aligned with project goals."
- Monitoring uses both `status` and `num_parents_not_completed` counts reported by agents.
- Additional double-check: "Flow also double-checks the completion of each subtask by asking if all the requirements of this subtask are fulfilled."
- Stated purpose: "This will largely prevent errors from inaccurate reporting by agents or unforeseen system anomalies" and "enhances the reliability and integrity of our workflow management system."

## Experiment setup: baselines and tasks
**Covers:** Section 4 EXPERIMENTS (p. 9)

- Baselines: "(1) AutoGen [26], (2) Camel [10], and (3) MetaGPT [8]"; agents empowered by "GPT-4o-mini and GPT-3.5-Turbo [14]".
- Three tasks: "1) website design, 2) LaTeX Beamer writing, and 3) gobang game development."
- Rationale for coding-based experiments is two-fold: "(1) most multi-agent frameworks, such as MetaGPT [8], are optimized for coding and writing tasks" so non-coding tasks could introduce bias; "(2) coding tasks effectively showcase the ability of a framework to assign agents and manage task allocation."
- Gobang Game Development: "creating a gobang game with a user interface and a simple AI opponent"; players choose black or white stones, UI indicates turns and announces winner or draw; tests modular design and task parallelism across game logic, AI, and UI.
- LaTeX Beamer Writing: generating LaTeX slides on reinforcement learning algorithms including "motivations, problem statements, intuitive solutions, and detailed mathematical equations"; specific page requirement tests precise instruction-following and parallel generation of content, formatting, and structure.
- Website Design: building a professional website for the International Conference on Learning Representations, "hypothetically scheduled for San Francisco from April 27 to May 1, 2025", featuring conference schedule and venue information with interactive map; tests parallel workflows and modular components.

## Evaluations and summary results
**Covers:** Section 4.1 Evaluations over Three Designed Tasks (pp. 9–10)

- Metrics: "Success Rate and Human Rating"; success rate ranges 0 to 1 and assesses whether the framework "successfully generates executable outputs that fully meet the task requirements"; metric details in Appendix B.1, B.2, B.3.
- Human ratings: "50 participants with programming and machine learning backgrounds to rank the outcomes"; scoring details in Appendix A.
- Summary scores for Flow: "(100, 4) on game development, (100, 3.33) on LaTeX writing, and (80, 3.28) on website design"; average "93% success rate and 3.54 out of 4 in human satisfaction."
- Averages for others as stated: "AutoGen as (66.7, 2.63), MetaGPT as (71, 1.60), and CAMEL as (48.67, 2.12)"; conclusion quoted: "our method Flow has completed tasks with the most satisfaction and the highest success rate."

## Gobang and LaTeX results with comparison tables
**Covers:** Sections 4.2–4.3, Tables 1–3 (pp. 10–11)

Table 1: Comparison on Gobang Game Development — Success Rate (%) / Human Rating (1–4):

| Model | Compilable | Intractable | Game Rule | Overall Score | (1-4) |
|---|---|---|---|---|---|
| AutoGen [26] | 80 | 60 | 40 | 60 | 2.26 |
| MetaGPT [8] | 100 | 100 | 20 | 73 | 1.24 |
| CAMEL [10] | 40 | 40 | 0 | 27 | 2.50 |
| Flow (Ours) | 100 | 100 | 100 | 100 | 4.00 |

Table 2: Comparison on LaTeX Beamer Writing — Success Rate (%) / Human Rating (1–4):

| Model | Compilable | Completeness | Page Limit | Overall Score | (1-4) |
|---|---|---|---|---|---|
| AutoGen [26] | 80 | 80 | 40 | 67 | 3.00 |
| MetaGPT [8] | 80 | 80 | 20 | 60 | 1.83 |
| CAMEL [10] | 100 | 100 | 0 | 66 | 1.83 |
| Flow (Ours) | 100 | 100 | 100 | 100 | 3.33 |

Table 3: Comparison on Website Design — Success Rate (%) / Human Rating (1–4):

| Model | Compilable | Basic Information | Sections | Overall Score | (1-4) |
|---|---|---|---|---|---|
| AutoGen [26] | 80 | 80 | 60 | 73 | 2.62 |
| MetaGPT [8] | 100 | 100 | 40 | 80 | 1.72 |
| CAMEL [10] | 80 | 80 | 0 | 53 | 2.02 |
| Flow (Ours) | 80 | 80 | 80 | 80 | 3.28 |

Per-method notes in chunk:

- Gobang — AutoGen: of five trials one failed to generate valid result; of four successful, one had code error hindering execution, another had game-interface bug, remaining two completed but "chess pieces were displayed as the text 'black' and 'white' instead of graphical representations."
- Gobang — MetaGPT: after five trials all attempts "successful and intractable" [sic]; in four trials "a Tic-Tac-Toe game was generated instead of Gobang"; of these the left one was functional.
- Gobang — CAMEL: successful twice in five trials; other trials' Python code not executable; two successes had correct termination conditions but "did not have an AI component and no termination message."
- Gobang — Flow: five runs "consistently generated successful outputs without errors"; player and naive AI take turns seamlessly; game ends correctly on full board or victory; interface displayed "actual black and white chess pieces rather than text labels."
- LaTeX — AutoGen: five outputs generated; one failed LaTeX compilation due to syntax errors; two did not meet required length.
- LaTeX — MetaGPT: four of five generated valid LaTeX, only error "related to writing Python code within the '.tex' file"; all four met content specs but only one met "either 30 or 20 pages."
- LaTeX — CAMEL: five valid '.tex' files renderable into Beamer, all with required information including motivation, but "none met the required page count of either 30 or 20 pages."
- LaTeX — Flow: five tests all generated compilable output; one had "some repetitive content"; remaining valid outputs met length and content requirements.

## Website design result (fragment)
**Covers:** Section 4.4 Result For Website Design (p. 11, truncated in chunk)

- Setup details in Appendix B.3; results illustrated in Table 3 (see above).
- AutoGen fragment only: "In five trials, four of the AutoGen results successfully rendered into an HTML web-" (chunk truncates mid-sentence).
- Chunk ends with figure-caption-like lines "[Create homepage]" and "[Create about page]" repeated; no further website-design claims present in this chunk.

**Covers:** Implementation dictionary structure G̃ (p. 8) through §4.4 Website Design fragment (p. 11); Tables 1–3 values as in chunk.
