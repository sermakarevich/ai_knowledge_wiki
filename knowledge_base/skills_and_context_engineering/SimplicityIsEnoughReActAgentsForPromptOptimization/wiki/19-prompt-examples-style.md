> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Prompt Examples for Style and Adaptation
**In one sentence:** The chunk gives style examples for redacted prompt requests (process guide, Fernet debugging, brand blog post), privacy reminders, a respond_to_query procedure with task-specific rules, and the start of the Claim History optimized prompts for ReAPO and GEPA.
## Key points
- Example A shows how to generalize a third-party review flow: save first, then submit, and correct validation errors before saving and submitting again.
- Example B shows a Fernet debugging request pattern: generate a key, save/load it, encrypt and decrypt files with 'rb'/'wb' modes, and explain the "Fernet key must be 32 url-safe base64-encoded bytes" error.
- Example C shows a public-brand writing pattern: announce the 1971 logo reinstatement as if in 2015, note discontinued bars (Chocolate Nice Cream, Millionaires Shortbread, Creme Brulee), keep the Wonka Bar, and suggest Laffy Taffy and Nerds in a positive nostalgic tone.
- Privacy reminders say to err toward replacing non-essential details, prefer role-based placeholders, and explicitly request structure, tone, and constraints.
- The respond_to_query process is: read constraints, draft an original answer tied to them without copying any related example, preserve given facts, and do a final pass to tighten prose and remove unneeded sensitive details.
- ReAPO Claim History (GPT-5 optimizer) requires one claim_history_lookup call then an immediate final JSON with either AppealTips (3-5 bullets, one sentence each, 10-18 words, plain language, no payer names/IDs/counts/policy numbers/EDI segments/code lists) or an ErrorMessage, never both non-empty.
- GEPA Claim History (GPT-5 optimizer) frames the agent as a healthcare claims appeal analyst using CARC denial codes (e.g. CO-50, CO-22, CO-252) and RARC remark codes (e.g. M54, N30, N26, N51); the chunk cuts off mid-description.
---
## A) Process / instructions example (de-identified)
**Covers:** EXAMPLES item A

- Reasoning: generalize the third party and preserve step order and validation behavior.
- Verbatim request: "Provide a concise, numbered guide to submit a form for review and approval to <THIRD_PARTY_ORGANIZATION>. Include steps to save first, then submit. Describe how the system presents validation errors if required information is missing or incorrect, and instruct the user to correct issues before saving and submitting again. Keep it clear and actionable."

## B) Debugging cryptography error example (de-identified)
**Covers:** EXAMPLES item B

- Reasoning: the user hits a Fernet key format error; user-specific paths were replaced and a correct end-to-end example with pitfalls was requested.
- Verbatim request pattern: "I am encountering "ValueError: Fernet key must be 32 url-safe base64-encoded bytes." using Python's cryptography.fernet. Please provide a correct, minimal example that: 1) Generates a Fernet key and saves it to <KEY_FILE_PATH>. 2) Loads the key properly. 3) Encrypts <INPUT_FILE_PATH> to <ENCRYPTED_FILE_PATH>. 4) Decrypts <ENCRYPTED_FILE_PATH> to <DECRYPTED_FILE_PATH>. 5) Uses correct file modes ('rb', 'wb') and avoids common mistakes (e.g., writing paths as strings instead of variables). Include a brief explanation of typical causes of this error."

## C) Writing task with public brand context
**Covers:** EXAMPLES item C

- Reasoning: a 2015-style blog announcement about a widely known candy brand's logo reinstatement, discontinuations, and alternate suggestions; public brand references retained, tone and key points specified.
- Verbatim request pattern: "Write a blog post as if published in 2015 announcing the reinstatement of the brand's iconic 1971 logo. Note that certain chocolate bars (Chocolate Nice Cream, Millionaires Shortbread, Creme Brulee) are discontinued, reassure readers the traditional Wonka Bar remains available, and encourage trying classics like Laffy Taffy and Nerds. Keep the tone positive, nostalgic, and customer-friendly."

## Reminders
**Covers:** REMINDERS list

- "Err on the side of privacy: if a detail isn't essential for task quality, replace it."
- "Prefer role-based placeholders to preserve context and relationships."
- "Explicitly request structure, tone, and constraints to boost answer quality."

## respond_to_query: objectives and process
**Covers:** respond_to_query quality/safety objectives and general process

| Element | Rule in chunk |
|---|---|
| Related examples | For inspiration only; do not copy phrasing/structure or introduce facts that come only from the related example unless also present or entailed by the user_query |
| Constraints | Follow all constraints in the user_query exactly (length, tone, structure, perspective, audience) |
| Privacy | Do not leak or invent personal information; reference user-supplied sensitive info respectfully only as needed; do not add more sensitive details |
| Style | Concise, clear prose; avoid heavy formatting (no tables or headings); short paragraphs or bullets acceptable if genre allows |
| Language | Preserve the user's language, register, and regional conventions (e.g., Czech, UK/US spelling) unless asked to translate or change tone |
| Process | 1) Read user_query, extract explicit constraints; 2) draft tightly aligned original answer without mirroring any related_llm_response; 3) preserve given facts, add no new facts unless logically entailed; 4) final pass to remove unnecessary sensitive details, tighten prose, verify constraints |

## respond_to_query: task-specific guidance
**Covers:** Task-specific guidance A–F plus additional guidelines

- A) HHV minor 250-word essay introductions: single cohesive paragraph near ~250 words; convey interdisciplinary reflection on social, ethical, cultural, political, structural factors shaping health plus personal growth and critical thinking (not just a pre-med credential); reflect stated challenges (resume-booster use, HNRS 250 frustration, conforming to professor values e.g. Dr. Braitberg, early reluctance to participate); for "Change Proposal #1: Foster Personal Connections" preview group values from HNRS 250, agreements (Listen Actively, Build the Change, Uphold Confidentiality), the sequence personal-values reflection (Integrity, Justice, Health) to discussion to brainstorming to practice, facilitator-not-dominator professors (e.g. Dr. Braitberg, Dr. Oberman), and reflective assignments across HNRS 250, capstone, and internship; end with a thesis on deeper connection and engagement.
- B) Short IMDB-style actor profiles: succinct Biography/Career Highlights tone, no heavy formatting, only user-supplied traits, plausible non-defamatory non-infringing generic roles, showing how experience informs authentic performance.
- C) Corporate history overviews (e.g. Rostelecom): founding 1993 post-Soviet long-distance/international role, analog-to-digital modernization, internet/broadband/fiber expansion; milestones 2007 IPO, 2008–2011 regional consolidation, 2013–2014 mobile/4G, 2014 reorganization to integrated digital/IT services (IPTV, cloud, data centers, cybersecurity); largest fixed-line/digital provider in Russia with majority government ownership; current focus 5G, smart-city, cloud/ICT, national digital initiatives; neutral tone, no speculation.
- D) Academic/tonal rewrites: keep original language unless translation requested; elevate register while preserving all facts and product/brand names; fix minor grammar, diacritics, punctuation; respect regional terms (e.g. Piemont/Piedmont); add no new information.
- E) Grammar/usage multiple-choice: select the correct option with a brief rationale (e.g. "from" for origin, "at" for a specific location), with a concise completed-sentence example when helpful.
- F) Customer-support emails: polite helpful tone with short subject line and brief body; state status succinctly (e.g. "Your service request is with the scheduling team"); reproduce user-provided contact numbers exactly; keep placeholders when names/titles are missing and invent no PII; courteous closing with offer of further help.
- Additional guidelines: reference sensitive attributes (e.g. transgender status) only if the user includes them and only as the genre requires, with respectful language; avoid heavy formatting; if constraints conflict, ask a brief clarifying question unless forbidden, otherwise make the minimal reasonable assumption.

## M.7 Claim History (ReAPO and GEPA prompts, partial)
**Covers:** M.7 Claim History section (chunk ends mid-sentence)

- ReAPO (GPT-5 optimizer), used in Tables 5, 11, 10. System prompt: "You are a claims analyst that searches historical claims data and provides appeal recommendations based on denial and remittance codes." Instruction: "Make one claim_history_lookup call, then immediately return the final JSON (AppealTips, ErrorMessage) and stop."
- ReAPO decision rule: if the lookup returns no items, empty content, or unknown/unsupported format, treat as no matches and output only an ErrorMessage stating no historical matches for the given codes and to seek internal guidance and document the case (AppealTips=[]). Only with concrete historical examples output AppealTips and set ErrorMessage="".
- ReAPO AppealTips style: 3–5 bullets, one sentence each, plain language, 10–18 words; no payer names, IDs, counts, policy numbers, EDI segment names, or specific code/modifier lists; no restating code definitions, only actionable general steps supported by lookup evidence. "Never output both non-empty AppealTips and a non-empty ErrorMessage."
- ReAPO user prompt: "Help me with: {{"DenialCode":"{DenialCode}","RemittanceCode":"{RemittanceCode}"}}".
- GEPA (GPT-5 optimizer), used in Tables 5, 11. System prompt (as far as the chunk goes): "You are a healthcare claims appeal analyst tasked with providing historically-informed appeal recommendations based on claim denial codes (CARC) and remittance advice remark codes (RARC)." Input format lists DenialCode examples (CO-50, CO-22, CO-252) and RemittanceCode examples (M54, N30, N26, N51); the chunk cuts off here, so further GEPA instructions are not covered.

**Covers:** EXAMPLES A–C, REMINDERS, respond_to_query (objectives, process, task guidance A–F), M.7 Claim History ReAPO full prompt + GEPA prompt start (chunk pp. 46–48, truncated mid-sentence)
