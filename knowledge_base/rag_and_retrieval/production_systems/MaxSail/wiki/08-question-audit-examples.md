[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix A Question Audit Examples
**In one sentence:** Appendix A reproduces three production records of the pre-obfuscation QA audit from Section 2.2.3 — two passes (A.1 Shared Place, A.2 Unnamed Authors) and one recorded rejection (A.3 Director Reference) — with the auditor's field definitions and verdict-reading rules.
## Key points
- Three production records illustrate the pre-obfuscation QA audit in Section 2.2.3, each showing the audit-relevant KG relations while other clues remain in the complete question below.
- The auditor receives the evidence specification as text, not as an image; orange marks the hidden answer, while teal links emphasize shared entities.
- The auditor returns lists of `missing` facts or attributes, `hub_named` entities whose names should remain hidden, and `direction_errors` that reverse a relation's subject and object, plus boolean `answer_leaked`.
- The overall verdict `ok` is `true` only when all issue lists are empty and `answer_leaked` is `false`; it is not a confidence score, and it describes the QA audit before obfuscation, not the later rewrite audit.
- A.1 (Shared Place, Pass) checks whether the two cast members' birthplaces and the university headquarters still refer to the same place *Z*.
- A.2 (Unnamed Authors, Pass) checks whether the unnamed advisor remains an author and the question retains the shared institution *W*, where names may be omitted if roles and clues are still represented.
- A.3 (Director Reference, Recorded Rejection) records the auditor flagging the film's relation to Esteban Crespo as missing, where red identifies that flagged edge in the specification and does not mean the edge is absent from the KG.
- Questions and JSON verdicts are reproduced without content changes; a pass applies only to this QA gate, the records have not been re-audited or independently fact-checked, and they do not measure audit accuracy or prove answer uniqueness.
---
## Appendix A overview
**Covers:** Appendix A, Question Audit Examples (Section 2.2.3 pre-obfuscation QA audit)

> "These three production records illustrate the pre-obfuscation QA audit in Section 2.2.3. Each diagram shows the audit-relevant KG relations; other clues remain in the complete question below. The auditor receives the evidence specification as text, not as an image. Orange marks the hidden answer, while teal links emphasize shared entities."

> "Questions and JSON verdicts are reproduced without content changes. A pass applies only to this QA gate. These records have not been re-audited or independently fact-checked; they do not measure audit accuracy or prove answer uniqueness."

![Audit example record, page 29](images/source-p29-1.png)

## Audit fields
**Covers:** Appendix A, auditor field definitions

> "The auditor compares the generated question with the evidence specification and returns lists of `missing` facts or attributes, `hub_named` entities whose names should remain hidden, and `direction_errors` that reverse a relation's subject and object."

Rules stated in the chunk:

- A lost shared-entity reference counts as missing, but omitting an intentionally hidden name does not.
- Names explicitly permitted by the specification are not errors.
- The boolean `answer_leaked` flags direct or name-equivalent answer disclosure.
- The overall verdict, `ok`, is not a confidence score: it is `true` only when all issue lists are empty and `answer_leaked` is `false`.
- These fields describe the QA audit before obfuscation, not the later rewrite audit.

## Reading a verdict
**Covers:** Appendix A, verdict-reading rules

> "An empty list, `[]`, means that the auditor reported no issue of that type; a non-empty list records the flagged names or constraints. Any reported issue calls for `ok:` `false`."

Further stated rules:

- A missing or `null` verdict is unverified, not a pass.
- These are the auditor's judgments rather than independently established facts, as the disputed rejection in Section A.3 illustrates.
- For shared entities, `missing` concerns a lost relationship or co-reference, whereas `hub_named` concerns an exposed name.

## A.1. Shared Place: Pass
**Covers:** Appendix A.1

> "**What is checked?** Do the two cast members' birthplaces and the university headquarters still refer to the same place, *Z*?"

![A.1 shared-place audit diagram](images/source-p29-2.png)

![A.1 shared-place question and verdict record](images/source-p29-3.png)

## A.2. Unnamed Authors: Pass
**Covers:** Appendix A.2

> "**What is checked?** Does the unnamed advisor remain an author, and does the question retain the shared institution *W*? Names may be omitted if these roles and clues are still represented."

![A.2 unnamed-authors audit diagram](images/source-p30-1.png)

![A.2 unnamed-authors question record](images/source-p30-2.png)

![A.2 unnamed-authors verdict record](images/source-p30-3.png)

## A.3. Director Reference: Recorded Rejection
**Covers:** Appendix A.3

> "**What is checked?** The auditor flagged the film's relation to Esteban Crespo as missing. Red identifies that flagged edge in the specification; it does not mean the edge is absent from the KG."

![A.3 director-reference audit diagram](images/source-p31-1.png)

![A.3 director-reference question record](images/source-p31-2.png)

![A.3 director-reference verdict record](images/source-p31-3.png)
