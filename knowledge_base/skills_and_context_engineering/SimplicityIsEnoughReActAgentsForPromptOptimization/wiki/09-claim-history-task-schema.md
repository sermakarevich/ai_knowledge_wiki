[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Claim History Task Schema
**In one sentence:** The Claim History agent takes DenialCode and RemittanceCode strings, calls claim_history_lookup, and emits mutually exclusive outputs — populated AppealTips with empty ErrorMessage when history matches, or empty AppealTips with an escalation ErrorMessage when no match is found.
## Key points
- Input is exactly two strings: DenialCode (str) and RemittanceCode (str).
- Output has two fields: AppealTips (list of strings) and ErrorMessage (str), which are mutually exclusive.
- When matching history is found, AppealTips is populated with a small set of plain-string recommendations and ErrorMessage is empty.
- When no match is found, AppealTips must be empty and ErrorMessage explains the absence and recommends escalation.
- Tips must be plain strings, not dictionaries or nested objects, and formatting discipline is a recurring failure mode under the unoptimized baseline.
- The agent has a single domain tool, claim_history_lookup, which takes the two codes and returns a list of historical claim records (potentially empty).
- Matching recommendations must be payer-agnostic plain-string appeal tips summarizing strategies, documentation patterns, key arguments, and procedural steps.
---
## Schema
**Covers:** chunk 09-schema-input-denialcode-str-remittancecode-str, Claim History schema section (p. 19 in source)

Input: DenialCode (str), RemittanceCode (str). Output: AppealTips (list of strings) and ErrorMessage (str).

| Field | Type | Rule |
|---|---|---|
| DenialCode | str | Input code passed to lookup |
| RemittanceCode | str | Input code passed to lookup |
| AppealTips | list of strings | Populated with a small set of plain-string recommendations when matching history is found; must be empty when no match is found |
| ErrorMessage | str | Empty when matches found; explains the absence and recommends escalation when no match is found |

> "The two output fields are mutually exclusive: when matching history is found, AppealTips is populated with a small set of plain-string recommendations and ErrorMessage is empty. When no match is found, AppealTips must be empty and ErrorMessage explains the absence and recommends escalation."

> "The schema is strict on shape: tips must be plain strings, not dictionaries or nested objects, which makes formatting discipline a recurring failure mode under the unoptimized baseline."

## Tools
Single domain tool: claim_history_lookup, which takes the two codes and returns a list of historical claim records (potentially empty).

## Protocol
1. Call claim_history_lookup with the denial and remittance codes.
2. Branch on whether the lookup returns at least one match.
3. (a) If matches exist, distill them into a small set of payer-agnostic, plain-string appeal recommendations that summarize strategies, documentation patterns, key arguments, and procedural steps.
4. (b) If no matches exist, populate ErrorMessage indicating no historical evidence is available and that the case should be escalated to the claims department and documented for future reference.
5. Emit a JSON object containing both fields.
