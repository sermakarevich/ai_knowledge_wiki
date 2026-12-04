> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Enhancing Reliability in LLM-Based Secure Code Generation — In Plain Language

## What is this about?

AI coding assistants are fast and useful, but the code they write
is not always safe. Programs that run correctly can still hide
security holes such as weak encryption or unsafe handling of
user input.

This paper asks a simple question: can we make AI-written code
reliably safer just by asking better questions — without retraining
the model?

Its answer is a method called Mitigation-Aware Chain-of-Thought,
or MA-CoT for short. Instead of saying "write secure code" and
hoping for the best, MA-CoT gives the model short, specific safety
instructions matched to the task and the programming language,
right inside the step-by-step reasoning prompt.

The study tested three AI models, three languages (C, Java,
Python), and four ways of asking on 200 tasks plus 150 extra
validation tasks — 7,200 programs, checked with the SonarQube
analyzer and reviewed by security experts.

The headline result: MA-CoT cut total security findings from
92 to 39 on the main set (about 58%) and from 73 to 4 on the
validation set (about 95%). It was the only method that helped
consistently; plain step-by-step reasoning sometimes made
things worse, especially in C.

## Why does it matter?

Earlier studies found that AI assistants produce insecure code in
roughly 40% of security-critical cases, and busy developers often
accept those suggestions without a careful review. Code that
passes its tests can still be attacked.

Generic safety prompts do not fix this. Telling a model to "be
secure" is too vague, and listing weakness codes without fixes
rarely changes the code. An earlier method (WA-CoT) tried naming
relevant weaknesses but suffered from information overload,
vague advice, one-size-fits-all treatment of languages, and no
concrete repair steps.

What matters for teams using AI-generated code is reliability:
safer output every time, in every language, on every model.
This paper shows prompt design is a first-order safety control —
as important as picking which model to use.

Its layered analysis also stops a common mistake: blaming the
programming language for problems that really come from libraries,
operating-system interfaces, or compiler behavior. That tells
teams where to fix things: safer libraries, safer defaults, and
safer building blocks — not just better prompts.

## How does it work?

MA-CoT is a lightweight add-on at question time. Nothing is
retrained. Each task goes through three stages before the model
writes code.

First, the task is sorted into security topics such as
cryptography, authentication, input validation, networking, or
concurrency, by reading the task description.

Second, the pipeline looks up short, practical fixes for those
topics in a mitigation knowledge base — not long weakness
descriptions, but actions like "use AES-GCM encryption",
"derive keys with Argon2id and a random salt", or "enforce
strong password rules with hashed and salted storage".

Third, it builds the final prompt from three parts: general
safety principles for all code (validate input, handle errors,
manage memory, program defensively), the task-specific fixes
from step two, and a checklist tuned to the language — for
example, pointer and bounds checks in C, or safe deserialization
and exception handling in Python.

The model then reasons through the task with those guardrails
visible, so weaknesses surface during thinking rather than being
patched afterward. A worked example shows the shift: plain prompts
produced weak encryption modes, while MA-CoT consistently produced
modern AEAD designs with proper key handling.

Evaluation compared all four prompting styles with SonarQube
severity ratings mapped to weakness types, plus expert review
and a strict scheme attributing each flaw to the language
itself versus surrounding layers (libraries, OS, toolchain).

## Where can this be used?

Anywhere teams let AI write or complete code, especially:

- Code assistants and code-review bots: attach short,
  task-matched safety checklists to generation prompts instead
  of a generic "be secure" banner.
- Crypto and login code: MA-CoT's biggest wins were here —
  weak algorithms fell sharply in all three languages
  (C: 12 to 2, Java: 11 to 1, Python: 12 to 4), so teams
  generating authentication, password, TLS, or encryption code
  benefit most.
- Java and Python services: most flaws there came from settings
  and API choices, which respond well to secure defaults
  and fail-closed rules.
- C and systems code: MA-CoT still cut high-severity findings
  (52 to 31), but leftovers need engineering fixes — atomic
  file operations instead of check-then-use flows, bounded
  buffers, and guaranteed memory-wipe functions instead of
  plain `memset`.
- Benchmarking AI tools: judge prompts by severity and weakness
  patterns per language and model, not by a single total, since
  totals hide shifts such as the strict memory-wiping rule
  flagging MA-CoT's extra (but fixable) cleanup attempts.

## Conclusions & takeaways

- Specific beats vague: concrete, task-matched fixes reliably
  reduce flaws; "write secure code" and unguided step-by-step
  reasoning do not, and can add flaws in C.
- The effect is large but uneven: high-severity findings fell
  90 to 39 on the main set and 45 to 2 on validation, with the
  strongest gains in Java (85%) and Python (69%), and smaller
  but real gains in C (40%).
- Leftovers point to hardening, not failure: remaining issues
  cluster around race conditions and secure memory wiping —
  problems that need safe building blocks (guaranteed-wipe
  routines, atomic file APIs), not just smarter prompts.
- Evaluate model and prompt together: Claude 4.5 started worst
  but improved most (70–96%), Gemini reached the lowest totals,
  and GPT-5 was stable but less responsive on the main set.
- Totals mislead: always read severity, weakness-type, and rule
  -level detail, because a rising count can mean stricter
  checking of new defensive code rather than weaker security.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| LLM | An AI model trained on text and code that writes programs from plain-language requests. |
| MA-CoT | The paper's method: step-by-step prompting enriched with short, task-specific safety fixes. |
| CWE | A public catalog of common software weakness types, each with its own ID number. |
| AEAD encryption | Modern encryption (e.g. AES-GCM) that keeps data secret and detects tampering. |
| Argon2id | A recommended method for turning passwords into safe cryptographic keys. |
| CSPRNG | A randomness source strong enough for keys, salts, and nonces — not plain `random()`. |
| SonarQube severity | Automatic flaw ratings: Blocker and Critical are the most dangerous, then Major, then Minor. |
| TOCTOU (CWE-367) | A race where a file is checked and then changed by an attacker before use. |
| `memset` wiping issue | Clearing secrets with plain `memset` can be erased by the compiler; a guaranteed-wipe function is needed. |
| Fail-closed | If something unexpected happens, deny access rather than letting it through. |
