> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# JSON Answer Prompt Template
**In one sentence:** The chunk specifies strict JSON-only skill-selection and query-generation prompt templates, plus field-level and fully masked intervention variants that preserve golden-skill metadata while masking distractor fields.
## Key points
- The skill-selection prompt requires returning at most `{max_skills}` skill names as a JSON array, or `[]` if none is relevant.
- The prompt mandates `IMPORTANT: Return ONLY the JSON array` with no explanation and no markdown code fences so selections match unambiguously.
- The prompt structure is `## Available Skills {skills_list}`, `## Task Description {task_instruction}`, then `## Your Selection (JSON array of skill names)`.
- The hybrid preselection query-generation prompt asks for `{num_queries}` short, skill-oriented search queries covering distinct capabilities likely needed for the task.
- Query guidelines require concise, concrete, skill-oriented queries preferring capability/library/workflow phrases without restating the whole task, returned as JSON array of strings only.
- The RAG-to-LLM / hybrid final-selection prompt repeats the same strict JSON-array instruction for selecting the most likely useful skills.
- Field-level intervention variants replace only the designated distractor fields (`name`, `description`, `location`, or `name plus location`) with length-proportional `<mask>`-style placeholders while golden-skill metadata stays readable.
- The masked intervention keeps golden-skill metadata readable and replaces every irrelevant skill's name, description, and location with `<mask>` placeholders of approximately the original length.
---
## Skill-selection prompt (strict JSON-only)
**Covers:** chunk lines 3–24

Verbatim template:

> Return your answer as a JSON array of skill names. Return at most {max_skills} skills. If no skill is relevant, return an empty array: []
>
> IMPORTANT: Return ONLY the JSON array. No explanation. No markdown code fences.
> ## Available Skills
> {skills_list}
> ## Task Description
> {task_instruction}
>
> ## Your Selection (JSON array of skill names)

Stated rationale in chunk:

> This prompt uses a strict JSON-only output format, so selected skills can be matched unambiguously and explanations are never mistaken for skill names.

## Hybrid preselection query-generation prompt (L.3)
**Covers:** chunk lines 26–62

Verbatim template:

> Hybrid preselection query-generation prompt
>
> You are a retrieval query planner for a skill−selection system. Given a task description, write {num_queries} short search queries covering distinct capabilities likely needed for the task.
>
> Guidelines:
> − Each query should be concise, concrete, and skill−oriented.
> − Prefer capability/library/workflow phrases.
> − Do not restate the whole task.
> − Return ONLY a JSON array of strings.
> − No explanation. No markdown.
>
> ## Task Description
> {task_instruction}
>
> ## Search Queries (JSON array)

Stated use noted in chunk:

> The query-generation step is useful for multi-skill tasks because the original task instruction may emphasize the final artifact rather than every intermediate capability.

## Hybrid preselection LLM final selection / RAG-to-LLM final selection prompt (L.4)
**Covers:** chunk lines 64–86

Verbatim template:

> RAG-to-LLM final selection prompt
>
> You are a skill−routing assistant. Given a task description and available skills, select the skills most likely to be useful.
>
> Return your answer as a JSON array of skill names. Return at most {max_skills} skills. If no skill is relevant, return an empty array: []
>
> IMPORTANT: Return ONLY the JSON array. No explanation. No markdown code fences.
>
> ## Available Skills
> {skills_list}
>
> ## Task Description
> {task_instruction}

## Intervention prompts (L.5): field-level and masked variants
**Covers:** chunk lines 4–13 right column and 21–87 right column plus 105–108

Field-level variants:

> The field-level variants use the same prompt and replace only the designated distractor fields: name, description, location, or name plus location. Unmasked fields and all golden-skill metadata remain readable. The number of placeholders is proportional to the original field's character length, approximating rather than exactly matching its token length. The field-level comparison is a targeted diagnostic rather than a test of statistical equivalence.

Masked intervention:

> The masked intervention uses the same execution prompt as above, but the skill block keeps golden-skill metadata readable and replaces every irrelevant skill's name, description, and location with <mask> placeholders of approximately the original length.

Representative masked execution-prompt fragment given in chunk includes:

> Skill context: available_skills: [ { "name": "pid−controller", "description": "Implement PID control loops for control systems.", "location": "/root/.terminus/skills/pid−controller/SKILL.md" }, { "name": "<mask> <mask>", "description": "<mask> <mask> <mask> <mask> <mask> <mask>", "location": "<mask> <mask> <mask> <mask> <mask>" }, ... ]
>
> To load a skill, use: cat <location> (where location is from the skill's <location> tag above)

The chunk also contains a truncated plan-first note:

> The plan-first intervention keeps the original skill metadata and inserts one additional instruc-

**Covers:** prompt-template chunk: JSON answer formatting instruction (plan.md: `16-return-your-answer-as-a-json → 16-json-answer-prompt-template.md`)
