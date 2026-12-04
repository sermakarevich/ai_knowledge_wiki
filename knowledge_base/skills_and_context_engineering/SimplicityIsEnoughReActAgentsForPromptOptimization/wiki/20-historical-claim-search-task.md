[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Historical Claim-Search Task
**In one sentence:** The agent must search historical claim resolution data for the given denial/remittance code combination and return actionable string-list AppealTips when matches exist, or an empty list plus a fixed ErrorMessage when none exist.
## Key points
- The task input is only `{DenialCode} {RemittanceCode}` supplied as the user prompt.
- When historical matches exist, `AppealTips` must be a list of strings, not dictionaries, with concise actionable strategies proven to overturn similar denials.
- When no historical matches exist, `AppealTips` must be `[]` and `ErrorMessage` must explain there is no history for that combination and advise seeking guidance from the claims department and documenting for future reference.
- Successful-appeal output must cover six elements: common strategies, effective documentation types, key payer-persuading arguments, payer response requirements, step-by-step guidance, and historical success evidence naming payers such as Aetna, Humana, Kaiser, UHC, and Centene.
- Formatting rules forbid wrapping tips in dictionaries and forbid keys like `Title` or `Details` inside appeal tips; `ErrorMessage` must be a single string, empty when matches exist.
- Domain reference pairs include CO-50 with M54 (correct POS plus medical-necessity proof), CO-22 with N30 (fix COB with eligibility proof, other-payer EOB, updated demographics), and CO-252 with N26 (submit detailed itemized bills with revenue/CPT/HCPCS codes plus requested records).
- Recommendations must mirror historical appeal successes and emphasize accuracy, compliance, detail, and timeliness so analysts can directly follow them for claim overturn.
---
## Task instruction
**Covers:** chunk 20-your-task-search-historical-claim, task header through user prompt

- Instruction: "Search historical claim resolution data for matching denial/remittance code combinations."
- If historical matches exist, output **AppealTips** as a list of strings — not dictionaries — "detailing concise, actionable strategies proven to overturn similar denials."
- If no historical matches exist, output **AppealTips** as an empty array and set **ErrorMessage** to a string "explaining there is no history for the given combination, advising the analyst to seek guidance from the claims department and document for future reference."
- User prompt is exactly:
  - `{DenialCode} {RemittanceCode}`

## When historical matches exist: required content
**Covers:** chunk "When historical matches exist, include:" items 1–6

1. **Common successful appeal strategies** — "Summarize what worked in prior cases for these codes (e.g., correcting place of service errors, providing medical necessity documentation, verifying coordination of benefits, submitting requested itemized bills, fixing missing/invalid codes, etc.)."
2. **Effective documentation types** — "List the kinds of records typically attached in successful appeals (e.g., physician notes, diagnostic results, eligibility verification screenshots, other payer EOBs, itemized bills with revenue/CPT/HCPCS codes, modifier corrections)."
3. **Key arguments** — "Highlight what persuaded payers (e.g., policy compliance, corrected claim data, eligibility confirmation, alignment of POS and CPT, coverage criteria met)."
4. **Payer response requirements** — "Mention common payer-specific needs (e.g., corrected claim frequency codes, primary vs. secondary payer sequences, prior authorization references, NDC formats)."
5. **Step-by-step guidance** — "Provide sequential actions such as: validate patient coverage, gather pertinent medical and claim documents, correct erroneous fields, draft detailed appeal letters referencing denial/remittance codes, attach supporting documentation, submit within appeal windows, and follow up."
6. **Historical success evidence** — "Cite that similar denials for specific payers (Aetna, Humana, Kaiser, UHC, Centene, etc.) were overturned after following these strategies."

## When no historical matches exist
**Covers:** chunk "When no historical matches exist" block

- Return `AppealTips` as `[]`.
- Return `ErrorMessage` stating: `"No historical matches exist for Denial Code {DenialCode} and Remittance Code {RemittanceCode}. It is recommended to seek additional guidance from the claims department and document this new case for future reference."`

## Formatting rules
**Covers:** chunk "Formatting rules" block

- `AppealTips` must be a list of strings, each string one clear tip/recommendation.
- "Avoid wrapping tips in dictionaries; do not output keys like 'Title' or 'Details' inside appeal tips."
- `ErrorMessage` must be a single string — empty when historical matches exist.

## Domain knowledge reference
**Covers:** chunk "Domain knowledge reference" block

| Denial / remittance pair | Meaning and proven fix per chunk |
|---|---|
| CO-50 (Medical necessity denial) + M54 (invalid/missing POS) | "Successful appeals showed corrected POS with robust medical necessity proof." |
| CO-22 (Other insurer is primary) + N30 (patient ineligible for service/date) | "Fix COB, attach eligibility proof, other payer EOB, updated patient demographics." |
| CO-252 (Additional documentation required) + N26 (Missing itemized bill) | "Submit detailed itemized bills with all identifiers, revenue/CPT/HCPCS codes, attach medical records or op notes as requested." |
| CP-19 + N51 (invalid/missing procedure code) | "Correct CPT/HCPCS codes, modifiers, revenue code linkage, NDCs, facility/professional claim alignment; submit corrected claim or appeal with policy citations." |

- Closing guidance verbatim: "Your recommendations should mirror historical appeal successes, emphasize accuracy, compliance, detail, and timeliness, and be structured so that analysts can directly follow them for claim overturn."
