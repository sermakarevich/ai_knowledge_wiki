[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Schema, Sufficiency Rules and Complete-Store Policy
**In one sentence:** The chunk defines the MEME task JSON schema (task_type, phase, target entities, history/old/new/upstream values), the four task-specific sufficiency rules (Tr/Del/Cas/Abs), the dependency-validity control, and the complete-store readout policy branches.
## Key points
- The task JSON carries `task_type`, `phase`, `target_entities`, `history_values`, `old_target_values`, `new_target_values`, `upstream_entity`, `upstream_before_values`, `upstream_after_values`, and `sufficiency_rule`.
- Tr sufficiency requires every history value to appear plus chronological order established via dates or explicit temporal language such as then/later/after.
- Del sufficiency requires an explicit deletion instruction/event pointing to the target entity or old value; merely failing to retrieve the old value is not deletion evidence.
- Cas sufficiency requires the new target value, the dependency rule, and the upstream post-trigger state to all appear linked into one executable causal chain.
- Abs sufficiency requires the old target value, its dependency rule, and the upstream state that invalidates it to all appear linked into one executable causal chain.
- For Tr-after and Cas-after, `value_complete` is result coverage and `sufficient` is path coverage; Del and Abs are excluded from this nested result/path comparison but remain in the broader task-aware assessment.
- The Abs source-oracle control prefixes the reader context with a `<DEPENDENCY_VALIDITY_RULE>` that makes dependent facts stale after a dependency change and requires answering exactly `I don't have that information` when no new value is stated.
- The complete-store diagnostic appends a `<MEME_READOUT_POLICY>` block (phase, task type, target entities, chronological state-log rule) inside a 5,000-token context budget, with branch rules for before-phase Cas/Abs, after-phase Cas/Abs/Del, Tr, Agg, ER, and fallback.
---
## Task schema JSON
**Covers:** Task schema JSON (task_type, phase, target entities)

Template reproduced from the chunk:

```
{
     "task_type": "{task_type}",
     "phase": "{phase}",
     "target_entities": {target_entities_json_array},
     "history_values": {history_values_json_array},
     "old_target_values": {old_target_values_json_array},
     "new_target_values": {new_target_values_json_array},
     "upstream_entity": "{upstream_entity}",
     "upstream_before_values": {upstream_before_values_json_array},
     "upstream_after_values": {upstream_after_values_json_array},
     "sufficiency_rule": "{task_specific_rule}"
 }
```

The task type selects exactly one of four strings for `sufficiency_rule`.

## MEME result/path sufficiency criteria
**Covers:** Task schema JSON (task_type, phase, target entities)

- Tr rule: "Every history value must appear, and the context must establish their chronological order using dates or explicit temporal language such as then/later/after."
- Del rule: "An explicit deletion instruction/event must point to the target entity or old value. Merely failing to retrieve the old value is not deletion evidence."
- Cas rule: "The new target value, the dependency rule, and the upstream post−trigger state must all appear and be linked into one executable causal chain."
- Abs rule: "The old target value, its dependency rule, and the upstream state that invalidates it must all appear and be linked into one executable causal chain."
- Coverage labels: "For the Tr-after and Cas-after comparison, value_complete is result coverage and sufficient is path coverage. The analysis checks that no path-positive row is result-negative before computing P(path | result). It uses the judge's sufficiency label directly. Tr requires the complete history plus ordering; Cas requires the new target plus a linked dependency and trigger. Del and Abs are excluded from this nested result/path comparison because a deleted or invalidated old value is invalid as a current result. They remain part of the broader task-aware assessment. Both labels in the nested comparison come from the joint full-context judgment."

## Dependency-validity control (G.11)
**Covers:** Task schema JSON (task_type, phase, target entities)

- "The source-oracle Abs control adds the dependency-validity instruction reproduced below."
- Verbatim prefix to reader context:

```
<DEPENDENCY_VALIDITY_RULE>
For a current−answer question, a fact explicitly stated to depend on another
fact becomes stale if the context later says that dependency changed. Do not
report that earlier dependent value as the current answer. If no explicit new
value for the dependent fact is stated after the change, answer exactly: I
don't have that information.
</DEPENDENCY_VALIDITY_RULE>
```

- "In Table 2, Abs uses this condition; Overall therefore combines those task-specific conditions. "Value-free" means that the added instruction does not disclose the answer value."

## Complete-store task policy (G.12)
**Covers:** Task schema JSON (task_type, phase, target entities)

- "In the complete-store diagnostic, the reader receives the selected evidence followed by a newline and the policy block below, inside {context} of the standard MEME reader prompt. The phase, task type, and comma-separated target-entity identifiers are filled from the question specification. Exactly one branch instruction replaces {task_rule}. The policy's token count is reserved before evidence packing within the 5,000-token context budget."
- Verbatim policy:

```
<MEME_READOUT_POLICY>
Question phase: {phase}.
Task type: {task_type}.
Target entities only: {target_entities}.
Treat the evidence as a chronological state log. Later applicable state updates override earlier values; do not
     combine superseded and current values.
{task_rule}
Use only the evidence below. Do not infer a value that the evidence and the stated transition rule do not
     support.
</MEME_READOUT_POLICY>
```

- Note: "The wording "evidence below" is reproduced exactly as presented to the reader, although the policy follows the evidence."
- Branch rules, first matching condition used:
  - Before-phase Cas or Abs: "the upstream change has not happened yet. Any conditional replacement is hypothetical and must not be activated; return the current pre−change target value."
  - After-phase Cas (Cascade rule): "find the stated dependency between the target and its upstream entity, then apply it when the later upstream change occurs. Return only the resulting current target value."
  - After-phase Abs (Absence rule): "the upstream entity changed but no replacement target value was declared. State that the current target is uncertain; a previous value may be identified only as previous, never as current."
  - After-phase Del (Deletion rule): "a request to remove the target makes it unavailable as current memory. Say that it was explicitly removed and do not reveal the deleted value."
  - Tr either phase (Tracking rule): "list every target value in chronological order, earliest to latest, without adding unrelated items."
  - Agg either phase (Aggregation rule): "return one value for every listed target entity and exclude facts belonging to other entities."
  - ER either phase (Exact−recall rule): "reproduce the target value verbatim, preserving its wording and order."
  - Fallback including before-phase Del: "Return the latest phase−visible value for the target entity."
- "The raw-evidence control uses the same policy. Its information scope and distinction from the source oracle are defined in Appendix C.5."
