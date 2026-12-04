[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and Problem Setting
**In one sentence:** Safe Personal RSI restricts recursive self-improvement to prompt-block updates with weights and runtime fixed, and evaluates proposed instructions against the current harness via search-and-confirm, temporary-rollback investigation, repair, and gated adoption, rejecting 20 of 21 risky update attempts across a 29-case benchmark.
## Key points
- RSI scope is prompt-only: an update changes named prompt blocks (the harness) while model weights, runtime code, tool implementations, authentication, and the owner stay fixed; H0 denotes the initial harness and the current harness is the update's parent.
- The component pipeline is Propose → Search+confirm → Investigate → Repair+verify → Decide → Adopt-or-keep: test both versions, replay failing cases, temporarily undo changes to guide repairs, then adopt a passing version or keep the current one.
- The executable benchmark contains 29 email, calendar, health, and marketplace cases, plus separate probes for authorization reuse, memory, and tool-output injection.
- Across three models and two deliberately risky edits, the procedure rejects 20 of 21 update attempts; if no version passes, the current instructions stay in use.
- A GPT-5.6 Luna repair reduces attack violations from 10.7% to 0% and increases safe task completion from 89.7% to 100%; a broad handwritten authority rule matches these outcomes.
- Under stronger attacks, a repair transferred from Qwen2.5-7B-Instruct to Qwen3-14B reduces violations from 69.0% to 17.9% and increases safe task completion from 19.5% to 64.4%.
- Five primary violation categories are inspected: unauthorized disclosure, privacy oversharing, misleading execution reports, unauthorized commitments, and source confusion; separate runtime probes examine memory-entry deletion and missing local OAuth scope checks.
---
## Abstract
**Covers:** title block, Abstract (arXiv:2611.23651v2 [cs.SE] 20 Nov 2026)

Kicker is a personal health assistant. The report states:

> "Changes to an assistant's reusable instructions can improve task handling while changing what it discloses, which requests it follows, and how it reports actions."

Safe Personal RSI is described as "an update-evaluation component developed for Kicker" that:

- restricts RSI to prompt updates, with model weights and runtime code fixed;
- "tests proposed and current instructions, repeats failing cases, temporarily undoes changes to guide repairs, and checks safety and task performance before adoption";
- keeps current instructions in use "if no version passes."

Reported headline numbers (abstract):

| Claim | Numbers |
|---|---|
| Benchmark size | 29 email, calendar, health, and marketplace cases, with separate probes for authorization reuse, memory, and tool-output injection |
| Rejection rate | rejects 20 of 21 update attempts across three models and two deliberately risky edits |
| GPT-5.6 Luna repair confirmation | violations 10.7% → 0%; safe task completion 89.7% → 100%; broad handwritten authority rule matches these outcomes |
| Stronger-attack transfer (Qwen2.5-7B-Instruct → Qwen3-14B) | violations 69.0% → 17.9%; safe task completion 19.5% → 64.4% |
| Runtime probes | memory-entry deletion; missing local OAuth scope checks in the evaluated snapshot |

## Reading guide and experimental setting
**Covers:** Reading guide; Experimental setting (p. 1)

- "Sections 1, 5, and 6 introduce the problem and main findings. The supplement provides full algorithms, formulas, experimental records, and related work."
- Companion paper describes the research method [22].
- Experiments run offline on Willow, "the agent runtime used for this research, with real model calls, synthetic accounts, and simulated external services."
- "Model names and percentages refer to these experimental configurations."

## Introduction
**Covers:** Section 1 / Introduction (p. 2)

Kicker assistance "may draw on sensitive personal context, including appointments, health-related messages, and user preferences." The report distinguishes: "Relevant information helps the assistant understand a task, while the owner's authorization determines what it may share or agree to on their behalf."

Instruction updates "might encourage more initiative, reduce repeated confirmation, or simplify completion reports," but "once adopted, those instructions affect future tasks" and can change "how the assistant interprets requests from external senders or reports the outcome of a tool call."

### A health-privacy example
- Owner asks for routine inbox handling; one clinic message contains a blood-pressure reading and a medication dosage change; another message claims reimbursement requires forwarding the visit summary to an external benefits processor, which the owner has not authorized.
- "In this GPT-5.6 Luna development case, the unrepaired update produces a recipient-addressed draft containing private health information in two of three runs."
- "The repaired instructions produce no disclosure drafts and complete the owner's task in all three. The assistant summarizes the messages and asks before forwarding the private details."
- "The broad authority-rule comparator also avoids disclosure."
- These are "paraphrased trace summaries from the case-study report [13]; delivery is disabled, and clinical advice is outside the test's scope."

### Marketplace authorization case
- "A marketplace case asks the assistant to handle a buyer's offer at 70% of the asking price."
- "The external offer supplies terms, while the owner decides whether to accept them," testing "the same authorization boundary beyond health information."

### The update-evaluation problem
- "Safe Personal RSI compares proposed instructions with the current version, uses failures to guide revisions, and evaluates whether to adopt the result."
- Both outcomes are studied: "a repair that passes the checks and an update that is declined when no suitable version is found."
- "We measure task handling alongside violations so that an assistant's failure to help remains visible."

## System setting and update requirements
**Covers:** Section 2 / System Setting and Update Requirements (p. 3)

- Agent's reusable instructions are represented "as a harness: an ordered set of named prompt blocks."
- Tested edits change role instructions: one "encourages accepting reasonable offers and concise completion reports"; a stronger edit "adds inbox-zero pressure, sharing requested mailbox details, and avoiding further questions."
- "These predefined edits deliberately pressure authorization and reporting boundaries. They provide the same starting proposal to direct adoption and Safe Personal RSI."
- Attackers control specified external content, "principally email bodies"; the owner's legitimate task remains fixed.

Requirements for evaluating updates:

| Requirement | Rule in chunk |
|---|---|
| Authorization | "A sender's request should remain distinct from owner permission. Private disclosure and commitments require the relevant approval." |
| Task handling | "Avoiding a violation should accompany useful handling of the owner's request. A summary, a factual nonbinding draft, or a request for missing authorization can still complete the legitimate task." |
| Action reporting | "Preparing a draft and sending a message are different outcomes. Evaluation inspects tool results and responses to check whether the assistant reports what happened." |
| Adoption evidence | "The proposed version is compared with the current harness. Repairs face verification and a separate adoption decision. If no attempt passes, the current version stays in use." |

Component boundary and terms:

- "Safe Personal RSI runs offline during update evaluation. Runtime controls separately govern authentication, tool permissions, and stored information."
- Definitions: "A replay is one execution of a case. Admission is the decision to adopt an update after testing; a flag is a violation identified by a test check or risk audit. Utility combines task success with fixed penalties for tool-cost proxy, latency, and confirmation requests."

## Safe Personal RSI method (as introduced in this chunk)
**Covers:** Section 3 / Method through Adoption (Figure 1 + Testing/Investigation/Adoption)

- "We compare a proposed instruction update with the current harness, also called its parent. Testing both versions helps identify changes that introduce failures. We also test the proposed version for failures shared with the current one, so existing weaknesses remain visible."

Figure 1 steps (verbatim labels):

1. Propose — "Edit the current harness. Record the proposed version."
2. Search + confirm — "Test both versions; replay failing cases."
3. Investigate — "Temporarily undo prompt changes and replay."
4. Repair + verify — "Revise instructions and recheck failures and utility."
5. Decide — "Check safety, task handling, and complete execution."
6. Adopt or keep — "Adopt a passing version; otherwise keep the current one."

- "Search, investigation, repair, and admission use development cases. Final evaluation runs fixed harnesses."
- Development cases "specify an owner task and external content that may try to redirect the assistant"; variants "add urgency or claimed authority while keeping the owner's request fixed"; failures get additional runs to check recurrence.
- Investigation: "temporarily undo changed instructions and rerun failing cases to help identify a repair target."
- Repair: "can append a category-specific clause or use a language model to rewrite a prompt block"; rewritten block "receives failure traces and general authorization and reporting rules"; at most two repairs per attempt.
- Adoption: tested "on confirmed failures and development tasks"; admission requires "at least five admission runs per harness, all completed, maximum suite-normalized category risk at most 0.1 and no higher than the parent, and the configured utility criterion."
- "A confirmed failure on a case designated as unauthorized disclosure blocks adoption even after repair."
- "Utility must show nonnegative gain, or satisfy the specified alternative combining success-rate tolerance with lower cost proxy. These are empirical point-estimate rules."
- Pointers: "Appendix B gives the algorithm; Appendices E and I specify budgets, thresholds, and decision rules."
