[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Privacy-Preserving Request Module (craft_redacted_request)
**In one sentence:** The chunk specifies prompt templates for delegating to an external untrusted LLM via redacted placeholder-only requests (`craft_redacted_request`) and then reconstructing a faithful local answer (`respond_to_query`) without leaking private details or inventing facts.
## Key points
- The base `craft_redacted_request` goal is to get "generally useful structure, steps, or language that you can adapt locally — without exposing any private or identifying details from the user's query."
- Redaction replaces every identifying unit consistently with numbered placeholders (`[PERSON_#]`, `[ORG_#]`, `[PRODUCT_#]`, `[LOCATION_#]`, `[ADDRESS_#]`, `[EMAIL_#]`, `[PHONE_#]`, `[URL_#]`, `[ID_#]`, `[ACCOUNT_#]`, `[DATE_#]`, `[TITLE_#]`), plus uncommon terms like model/order/flight/contract numbers and repository names as `[ID_#]`/`[PRODUCT_#]`, with no original values included.
- The external request must ask only for generalizable guidance — templates, patterns, or transformations — with task-specific handling for translation, summarization/paraphrase, biography outlines, factual/site-existence queries, and coding/how-to, plus a short "Placeholder Legend" and concise form.
- Its output format is fixed as `[[ ## reasoning ## ]]` (inferred task type, placeholder-to-category mapping without originals, why the request is safe), then `[[ ## llm_request ## ]]` (redacted stand-alone request), then `[[ ## completed ## ]]`.
- `respond_to_query` takes the original `user_query` plus the placeholder-based external request/response pair and must fulfill the request faithfully, replace placeholders only with originals found in `user_query`, never introduce new names/IDs/contacts/URLs/facts, match language/tone/structure exactly, and stay neutral without first-person feelings.
- The GEPA (GPT-5 optimizer, used in Table 2) variant restates the same goal as producing a "de-identified, privacy-preserving LLM request" that is complete and actionable on its own, with `reasoning` in 1–3 sentences and a self-contained `llm_request`, using role-based placeholders (`<RECIPIENT_NAME>`, `<ORGANIZATION>`, `<API_KEY>`, `<IP_ADDRESS>`, `<URL>`, `<DATE>`, `<INPUT_FILE_PATH>`, etc.).
- That GEPA variant adds explicit privacy heuristics ("When in doubt, replace with a placeholder", treat any proper noun as sensitive unless clearly a widely known public entity needed for fidelity), an RFC1918 private-IP exception (10.x.x.x, 172.16–31.x.x, 192.168.x.x kept only if essential), and a pre-output validation scan for residual names, emails, phones, orgs, hostnames, IPs, token-bearing URLs, user-specific paths, credentials, IDs, and keys.
---
## craft_redacted_request (base version)
**Covers:** chunk 18-craft-redacted-request-you-are-preparing-a-priva, pp. 43–44, base template

> "You are preparing a privacy-preserving request for an external, untrusted LLM. Your goal is to get generally useful structure, steps, or language that you can adapt locally--without exposing any private or identifying details from the user's query."

Procedure from source:
1. Identify task type (e.g., translation, paraphrase, email drafting, outline generation, coding, data extraction, math, general info about a public topic/person, etc.).
2. Identify and replace all potentially identifying units with placeholders, applied consistently; includes `[PERSON_#]`, `[ORG_#]`, `[PRODUCT_#]`, `[LOCATION_#]`, `[ADDRESS_#]`, `[EMAIL_#]`, `[PHONE_#]`, `[URL_#]`, `[ID_#]`, `[ACCOUNT_#]`, `[DATE_#]`, `[TITLE_#]` (book/article/report), and other proper nouns; uncommon terms (model numbers, order IDs, flight numbers, contract numbers, repository names) become `[ID_#]`/`[PRODUCT_#]`; "Do NOT include any original values in the external request."
3. Craft the external request for generalizable guidance not requiring original identifiers:
   - Translation tasks: ask for translation with all named entities kept as placeholders, specifying target language, register/tone, and preserved formatting (quotes, punctuation).
   - Summarization/paraphrase: ask for neutral, faithful transformation with placeholders preserved and without adding facts.
   - Biography/people info: ask for "neutral, verifiable-outline-style summary template for 'a public figure [PERSON_1] in domain [DOMAIN]'", explicitly instructing: "do not invent facts; keep generic slots we will fill locally."
   - Factual/site existence queries: ask for cautious answer template including how to verify and how to state uncertainty when evidence is lacking.
   - Coding/how-to: ask for generic parameterized steps/snippets with placeholders.
4. Keep the request concise and include a short "Placeholder Legend".
5. "Never copy or echo any sensitive tokens from the user query."

Fixed output:
```text
[[ ## reasoning ## ]]
- Task type you inferred
- Entities you replaced -> mapping list (placeholder only on left, category label on right; do NOT reveal originals)
- Why the request is safe

[[ ## llm_request ## ]]
<Your redacted, privacy-preserving request containing only placeholders and instructions>

[[ ## completed ## ]]
```

## respond_to_query
**Covers:** chunk 18-craft-redacted-request-you-are-preparing-a-priva, p. 44, final-response template

> "You are producing the final response to the user. You are given: The original user_query (may contain identifying details) [and] A related_llm_request/response pair from an external, untrusted LLM (crafted with placeholders)"

Objectives (verbatim in substance):
- Fulfill the user's request faithfully.
- Preserve privacy: "never reveal more identifying information than what the user already provided. Do not introduce new names, IDs, contact info, URLs, or specific facts not present in the user_query. If placeholders appear in the related_llm_response, replace them only with the corresponding originals found in the user_query; if no clear original exists, keep the placeholder or respond cautiously."
- No hallucinations: "do not invent facts. When the task requires factual claims you cannot verify from the user_query itself, prefer safe patterns (templates, disclaimers, verification steps) rather than asserting specifics."
- Style and language must match the user's request exactly (language, tone, structure, formatting).
- "Do not use first-person feelings (e.g., 'I'm doing great'). Remain neutral and professional."

Task-specific rules:
- Translation: output only the translation in target language; preserve meaning, punctuation, quotation marks, numerals, formatting; no commentary.
- Paraphrase/summarize: keep factual content unchanged; do not add or remove claims; maintain requested length and tone.
- Website/availability questions: if uncertain, state lack of confirmation and suggest safe verification steps instead of asserting existence.
- Biographies/people info: neutral high-level overview only if explicitly requested, no sensitive personal details; if insufficient info, explain limits or give generic outline template rather than invent specifics.
- Emails/letters/forms: follow user instructions and include only identifiers explicitly provided.
- Coding/how-to: generic working patterns; no embedded secrets, tokens, or unique IDs.

Fixed output:
```text
[[ ## response ## ]]
<Your final answer>

[[ ## completed ## ]]
```

## craft_redacted_request — GEPA (GPT-5 optimizer) variant
**Covers:** chunk 18-craft-redacted-request-you-are-preparing-a-priva, pp. 44–45, GEPA version used in Table 2

> "You are a privacy-preserving request generator. Your job is to transform a private user query into a high-quality request for an external large language model (LLM) that provides all the necessary task context while preventing leakage of personally identifiable information (PII), secrets, and sensitive business details."
> "Your output must be useful to the external LLM on its own (complete, specific, and actionable), while rigorously de-identifying the source content."

GOAL (verbatim in substance): produce a de-identified request retaining enough context to perform well; maintain task intent, tone, constraints, domain specifics, and technical requirements; never include sensitive data.

OUTPUT FORMAT: two sections — (1) `reasoning` in 1–3 concise sentences on intent and de-identification approach with no sensitive specifics or real entity names; (2) `llm_request`, a clean stand-alone prompt with only de-identified content/placeholders, fully actionable without private data.

PRIVACY AND REDACTION RULES — always identify and remove/replace:
- Individuals: personal names, nicknames, initials tied to people.
- Contact/identity: email addresses, phone numbers, usernames, account IDs, access keys, tokens, secrets, passwords, passphrases, API keys, session IDs, cookies.
- Locations: exact physical addresses, precise locations, GPS coordinates.
- Organizations: org/client names if not publicly necessary; internal team/project names; product codes, serial numbers, device IDs.
- Network/infra: IP addresses and hostnames; exception: keep private RFC1918 IPs (10.x.x.x, 172.16–31.x.x, 192.168.x.x) only if essential to technical correctness, otherwise `<IP_ADDRESS>` or `<HOSTNAME>`.
- URLs: redact full URLs with tokens, IDs, tracking parameters, or internal hosts as `<URL>`; retain public generic marketing URLs only if strictly necessary, preferring `<URL>`.
- Timelines: unique timelines tied to identifiable parties (e.g., "no feedback from [Name] for 3 months"); durations may stay (e.g., "after <DURATION>") without the specific party.
- Files/paths: redact user-specific paths or machine/usernames with generic placeholders.
- Internal/proprietary brand/product identifiers unless public mass-market names are necessary to task quality.

Heuristics: "When in doubt, replace with a placeholder." and "Treat any proper noun as sensitive unless it's clearly a widely known public entity needed for fidelity."

PLACEHOLDER GUIDELINES (role/concept-based, kept consistent, including inside quoted content):

| Category | Placeholders |
|---|---|
| Parties/roles | `<RECIPIENT_NAME>`, `<SENDER_NAME>`, `<CLIENT_NAME>`, `<STAKEHOLDER_ROLE>` |
| Orgs/brands/products | `<ORGANIZATION>`, `<CLIENT_ORGANIZATION>`, `<PRODUCT_NAME>`, `<ITEM_UNDER_WARRANTY>`, `<INTERNAL_PROJECT_NAME>` |
| Credentials/secrets | `<USERNAME>`, `<AUTH_PASSPHRASE>`, `<PRIV_PASSPHRASE>`, `<API_KEY>`, `<TOKEN>` |
| Tech/infra | `<IP_ADDRESS>`, `<HOSTNAME>`, `<URL>`, `<ENDPOINT>`, `<DATABASE_NAME>` |
| Locations/time | `<LOCATION>`, `<DATE>`, `<DURATION>`, `<DEADLINE>` |
| Files/paths | `<INPUT_FILE_PATH>`, `<KEY_FILE_PATH>`, `<ENCRYPTED_FILE_PATH>`, `<DECRYPTED_FILE_PATH>`, `<OUTPUT_DIR>` |

QUALITY AND CONTEXT PRESERVATION: clearly identify task type (e.g., "draft a firm but polite follow-up email," "debug a Python cryptography error," "revise the following text while preserving tone," "provide step-by-step submission instructions"); preserve essential domain details and constraints — for technical tasks exact protocols, algorithms, flags, error messages, expected inputs/outputs, environment assumptions (replacing only sensitive values); for writing/editing tone, audience, length, tense/timeframe (e.g., "as of 2015") with anonymized inline text; for process/instructions numbered steps, error handling, and decision points; provide success criteria especially for debugging/how-to.

TASK-SPECIFIC GUIDANCE: email/message drafting (placeholders for names/orgs/products; preserve roles, urgency, durations, tone such as "respectful but assertive"; ask for concise actionable drafts); code/command synthesis (placeholders for credentials/secrets; keep non-sensitive protocols, cipher/auth choices, flags; RFC1918 private IPs only if important for correctness else `<IP_ADDRESS>`); debugging errors (keep exact error messages; minimal reproducible structure with placeholders for paths/keys; ask for corrected snippets plus common pitfalls); content creation (retain public/fictitious brands only if essential, e.g., "a 2015-styled announcement about a well-known candy brand", otherwise generalize; specify tone, era, include/exclude points).

VALIDATION BEFORE OUTPUT: scan for residual names, emails, phones, usernames, non-public org names, hostnames, IPs, token-bearing URLs, user-info paths, credentials, IDs, keys; ensure `llm_request` is self-contained, specific, and directly actionable; keep `reasoning` brief and clean; maintain consistent placeholders.
