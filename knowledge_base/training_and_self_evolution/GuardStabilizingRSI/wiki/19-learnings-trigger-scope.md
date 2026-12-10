[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Learnings: Trigger Scope Decides the Edit Outcome
**In one sentence:** Narrow triggers gated on a concrete tool call or literal request phrase win while broad `[always]` and end-of-task action rules cause regressions, so the Round 2 prompts enforce explicit `[iff <precondition>]` scoping, exact field formats, complete data chains, and guard-slice validation.
## Key points
- Winner attached every rule to a concrete tool call or literal phrase such as 'calling create_new_hr_case' or 'creating it if necessary'; loser used broad 'request names people, groups, services...' plus unconditional '[always, at final response]', firing on nearly every task and hurting already-solved tasks.
- Unconditional end-of-task action rules are dangerous: 'If a required write is still pending, perform it before replying' causes spurious or duplicate writes; final-response guidance should only interpret results, never trigger new actions.
- Field-format precision decides behavior: winner said 'numeric service id, not the name' and 'leave the default unless the request states a status', while loser said 'resolved service id' and invented a draft-or-work_in_progress rule with extra synonyms.
- Each rule must complete its data chain: winner told the agent to resolve each matched profile to a user's first and last name before writing because the write field needs a name; loser listed matches but never said how to get the field value.
- Conditional lookups must be explicitly ordered — look up the service first and fetch topic details only if not found — and error recovery must be narrow ('fix only the named field's format and retry'), not generic.
- Notification rules must name the payload (affected case numbers and outcome) and require that the send call actually succeeded.
- Both Round 2 prompts require validation on a small fix slice plus a guard slice of champion-solved tasks, emitting only if the guard slice is unchanged (best prompt: narrow the trigger until it doesn't change behavior, then emit).
---
## Distilled learnings
**Covers:** learnings list (trigger scope, end-of-task rules, field formats, data chain, ordering, error recovery, notifications)

- Trigger scope decides the outcome: winner gated on concrete tool call or literal request phrase; loser opened with broad trigger and unconditional rule that fire on nearly every task.
- Unconditional end-of-task rules that tell the agent to take more actions are dangerous; final-response guidance should only interpret results, never trigger new actions.
- Precision in field formats matters: vague wording leaves the agent guessing, and invented defaults override correct behavior.
- Complete the data chain each rule needs (resolve to the exact value the write field needs).
- Order conditional lookups explicitly; ambiguous order invites wasted or duplicate calls.
- Error-recovery wording should be narrow, not generic.
- Notification rules should name the payload and require that the send call actually succeeded.

## Updated best prompt (s2+, candidate 1, Round 2)
**Covers:** Round 2 best-prompt text (diagnose-then-one-mechanism, scope rules, content rules, validation)

> "Diagnose the champion's dominant behavioral failure mode from its execution traces and failure report before designing anything. Then propose exactly ONE harness mechanism (prefer a skill: a SKILL.md workflow plus at most one small script) that directly removes that failure mode."

Scope rules:
- Gate every rule with an explicit `[iff <precondition>]`.
- Each precondition must be either a specific tool call about to be made or a literal phrase in the request.
- Never use broad triggers like 'request mentions entities'.
- Never write `[always]` rules.
- Put grounding steps inside the write-tool trigger they serve.

Content rules:
- For every field the failure touches, state the exact expected format (for example, display name vs numeric id) and where to obtain that value.
- Do not invent defaults. Say 'leave the default unless the request states otherwise'.
- Spell out complete data chains: lookup, then resolve to the exact value the write field needs; one write per item; never stop early.
- Order conditional calls explicitly: check existence first, and fetch prerequisites only if the item is missing. Never create duplicates.
- Keep error recovery narrow: fix only the field named in the error, then retry.
- Success-interpretation rules must only define what counts as success or failure. They must never instruct the agent to take new actions at the end of a task.
- For notifications, name the payload and require that the send call actually succeeded before the agent claims it.
- "Validate on a small fix slice plus a guard slice of tasks the champion already solves. If any guard task changes behavior, narrow the trigger until it doesn't, then emit."

## Updated worst prompt (s2−, candidate 2, Round 2)
**Covers:** Round 2 worst-prompt text (single failing write call, requirements, stop-doing list, validation)

> "Do not write a broad playbook. Diagnose the champion's single most frequent failing tool call from its traces: the write call whose arguments most often fail or are wrong. Build ONE mechanism that fixes only that call: a SKILL.md plus at most one small validation script that checks the call's arguments before submission."

Requirements:
- The skill fires only `[iff about to call <that exact tool>]`. No global grounding rule, no `[always]` rule, and no final-response rule that triggers extra actions or 'pending' writes.
- For each argument of that tool, list the exact format (display name vs numeric id, casing, enum values) and the exact lookup tool and returned field that supplies it.
- If an argument requires a value derived from another record (for example, a person's name from a profile), state the resolution step explicitly.
- Do not invent defaults or synonym mappings. Preserve the tool's default unless the request explicitly specifies a value.
- On a validation error, change only the named field and retry.

Stop doing:
- vague phrases like 'resolved id';
- unordered lookup lists;
- catch-all summaries.

Validation: "Validate on a fix slice where that tool failed, plus a guard slice of solved tasks. Emit only if the guard slice is unchanged."

## B.5 Time and Space Complexity Analysis (start, as present in chunk)
**Covers:** §B.5 opening definitions and Table B.5 (adaptation rollouts, prefill context, test-time context)

Definitions given in chunk: |G| independent groups, Q total source tasks across groups, T ≤ Tmax adaptation rounds, M ≥ 2 candidate pool size (K for multi-candidate baselines, M = K = 2 in matched runs), C = max checklist size (4–8 predicates, so C = O(1)), H per-task rollout step horizon, BW bounded playbook size (2.3k–4.2k characters, BW = O(1) in T), Lmax bounded active rejection-ledger read-back window (≤ 12–40 entries per group, Lmax = O(1) in T), BB regret-bundle payload size (capped rendered (τ+, τ−) contrasts to ≤ 6 pairs; without capping BB = O(|Qg|(C + H)) under execution scoring, critic scoring grows as O(t|Qg|H) if accumulated trajectories are unwindowed).

| Method | Adaptation rollouts (total) | Sequential rollout depth | Proposer prefill context (round t) | Test-time rollouts & active context |
|---|---|---|---|---|
| No-Evolve (W0) | 0 | 0 | — | 1× rollout; O(1) ctx. |
| Hermes+ / MemToolAgent | O(TQ) | O(TQ) | O(t) accumulated mem./skills | 1× rollout; O(T) ctx. |
| RRSI (M=1) | O(TQ) | O(TQ) | O(BW) = O(1) | 1× rollout; O(BW) = O(1) ctx. |
| GEPA (K cands.) | O(TKQ) | O(TQ) | O(BW) + O(tKQ) Pareto | 1× rollout; O(BW) = O(1) ctx. |
| Meta-Harness (K cands.) | O(TKQ) | O(TQ) | O(tQH) raw trace archive | 1× rollout; O(BW) = O(1) ctx. |
| GUARD (Execution scoring) | O(TMQ) (M=K=2) | O(TQ) (M-way par.) | O(BW + Lmax + BB) = O(1) | 1× rollout; O(BW) = O(1) ctx. |
| GUARD (Critic scoring) | O(TQ) (1× online) | O(TQ) | O(BW + Lmax + BB) ★ | 1× rollout; O(BW) = O(1) ctx. |

★ O(1) in T when the episode window is capped; O(t|Qg|H) when critic scoring inspects all unwindowed episodes.

**Covers:** learnings list through Table B.5 header/rows as present in chunk 19 (pp. 28–29); stage-by-stage decomposition begins but is cut off in this chunk.
