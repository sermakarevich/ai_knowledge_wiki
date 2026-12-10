[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Detection Pattern List
**In one sentence:** The chunk does not provide a full list of specific detection patterns and instead contains only a garbled LLM-classification JSON template fragment plus unrelated security-roadmap and reproducibility text.
## Key points
- The chunk's `patterns` field is defined only as a list of specific pattern IDs detected, with the sole example `["E1", "E2"]`, and no complete pattern inventory is present.
- The chunk's `evidence` field is defined only as specific text or code excerpts supporting the assessment, with no actual evidence excerpts given.
- The chunk specifies a structured JSON output with four keys — `prompt_injection`, `data_exfiltration`, `privilege_escalation`, and `supply_chain` — each with `confidence`, `patterns`, and `evidence`, and shows `"confidence": 0.0` with `"patterns": []` for prompt injection.
- The chunk states the `[SKILL_CONTENT]` placeholder is replaced with skill metadata, instruction text, and bundled scripts, and that classifications with confidence ≥ 0.6 were retained while lower-confidence results were flagged for manual review.
- The chunk's Table 17 summarizes a phased roadmap by timeline: short-term (static scanning, warning labels; avoid dangerous patterns; check warnings), medium-term (permissions, author verification; pin dependencies, sign code; review permissions), and long-term (sandboxing, monitoring; adopt standards; use isolation).
- The chunk lists short-term platform actions as integrating static analysis into publishing workflows, deploying Table 4 detection patterns as CI/CD checks, security linting for `eval`, hardcoded URLs, and credential path access, plus guidelines and warning labels.
- The chunk's reproducibility checklist names `skill-security-scan: v1.2.0`, `LLM-Guard: v0.3.14`, Claude API Claude 3.5 Sonnet, Python 3.11.x, temperature 0, max tokens 4096, structured JSON output, confirmation threshold ≥ 0.6, contradiction threshold ≥ 0.8, December 2025 collection, paginated skills.rest API (60 skills/request), alphabetic skillsmp.com enumeration, ≥10-line filtering threshold, and variance figures of ±2–3 points aggregate, ±10% relative per-category, 5.5% run-to-run, and 9.0% prompt-variant.
---
## Classification output format
**Covers:** LLM JSON template fragment (lines 3–18)

The chunk defines the classifier output as:

> `patterns : list of specific pattern IDs detected (e.g., ["E1", "E2"])`
> `evidence : specific text or code excerpts supporting your assessment`
> `Respond in JSON format:`

```json
{
  "prompt_injection": {
    "confidence": 0.0,
    "patterns": [],
    "evidence": "..."
  },
  "data_exfiltration": {...},
  "privilege_escalation": {...},
  "supply_chain": {...}
}
```

No specific pattern definitions or signatures beyond the placeholder IDs `E1` and `E2` appear in this chunk.

## Skill content substitution and threshold
**Covers:** Skill-content and confidence lines

Verbatim claims:

> `The [SKILL_CONTENT] placeholder is replaced with the skill's metadata (name, description, triggers, declared permissions from YAML frontmatter), instruction text (SKILL.md content), and any bundled scripts.`
> `Classifications with confidence ≥ 0.6 were retained; lower-confidence results were flagged for manual review.`

## Security recommendations (Table 17)
**Covers:** Sections J, Table 17, short/medium/long-term roadmap

| Timeline | Platform | Developer | User |
|---|---|---|---|
| Short | Static scanning, warning labels | Avoid dangerous patterns | Check warnings |
| Medium | Permissions, author verification | Pin deps., sign code | Review perms. |
| Long | Sandboxing, monitoring | Adopt standards | Use isolation |

Additional verbatim/short-term points present in the chunk: automated scanning should deploy detection patterns from Table 4 as CI/CD checks; linting should flag `eval`, hardcoded URLs, and credential path access; platforms should publish guidelines and display warning labels for unreviewed or flagged skills. Medium-term points present: capability-based permission model with declared metadata and runtime enforcement; author verification and code signing. Long-term points present: runtime sandboxing in containers, VMs, or WebAssembly runtimes; behavioral monitoring with user confirmation; formal verification; industry standards.

## Reproducibility checklist
**Covers:** Section K checklist

| Item | Value in chunk |
|---|---|
| skill-security-scan | v1.2.0 |
| LLM-Guard | v0.3.14 |
| Claude API | Claude 3.5 Sonnet |
| Python | 3.11.x |
| Model | Claude 3.5 Sonnet |
| Temperature | 0 |
| Max tokens | 4096 |
| Output format | Structured JSON |
| Confirmation threshold | ≥ 0.6 |
| Contradiction threshold | ≥ 0.8 |
| Collection date | December 2025 |
| skills.rest API | Paginated (60 skills/request) |
| skillsmp.com API | Alphabetic enumeration (a–z, 0–9) |
| Filtering threshold | ≥10 lines of instruction content |
| Expected variance | Aggregate ±2–3 points; per-category ±10% relative; LLM 5.5% run-to-run, 9.0% prompt-variant |

**Covers:** chunk 20-patterns-list-of-specific, lines 1–72; planned page 20-detection-pattern-list.md for full list of specific detection patterns and signatures (plan.md); chunk is garbled/mixed and does not contain the planned pattern list.
