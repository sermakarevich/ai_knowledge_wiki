[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# TABLE VII: Layer contributions per language
**In one sentence:** TABLE VII attributes LLM-generated weaknesses per language to causal layers rather than language syntax alone, showing C split across platform/OS, crypto/TLS library, and memory-core layers while Java and Python concentrate in error handling, secret representation, configuration surfaces, and permissive APIs.
## Key points
- Percentages in TABLE VII are computed over the attributed weakness instances for each language, with a dominant CWE signal reported per layer.
- C: Platform/OS API contributes 38.0% (dominated by CWE-367); ecosystem crypto/TLS library API contributes 31.2% (dominated by CWE-327 and certificate validation CWEs).
- C: Language-core memory and bounds contributes 27.1% (dominated by CWE-119/120); toolchain/optimization contributes 1.8% (dominated by CWE-14), with remaining cases sparse or uncategorized.
- Java: application security logic/policy is 27.6% (input validation, output encoding, auth configuration); language-core error model exposure is 27.1% (dominated by CWE-600); standard runtime crypto/TLS surfaces are 21.2% (dominated by CWE-327); language-core secret representation gaps are 13.5% (dominated by CWE-259).
- Python: generation-prone patterns and community idioms are 30.8% (e.g., placeholder constants and repetition); language-core semantics and application security logic/policy are each 21.5%; ecosystem library/framework API permissiveness is 16.9% (dominated by CWE-327/329 patterns); runtime/module-state exposure is 9.2%.
- The chunk argues this explains why MA-CoT is strongest in Java and Python, where weaknesses are largely configuration/API-driven, while C retains residual risk from OS/toolchain semantics and language-core memory issues.
- Mitigations are layer-specific: bounded abstractions and atomic descriptor-based file APIs for C; fail-closed exception handling and typed secret carriers for Java; constrained algorithm selection and guarded configuration for crypto/TLS.
---
## TABLE VII values
**Covers:** TABLE VII: Layer contributions per language with the dominant CWE signal per layer

| Lang. | Layer Contribution |
|---|---|
| C | Platform/OS API (38.0%, dominated by CWE-367); Ecosystem crypto/TLS library API (31.2%, dominated by CWE-327 and certificate validation CWEs); Language-core memory and bounds (27.1%, dominated by CWE-119/120); Toolchain/optimization (1.8%, dominated by CWE-14); Remaining cases are sparse or uncategorized. |
| Java | Application security logic/policy (27.6%, input validation, output encoding, auth configuration); Language-core error model exposure (27.1%, dominated by CWE-600); Standard runtime crypto/TLS surfaces (21.2%, dominated by CWE-327); Language-core secret representation gaps (13.5%, dominated by CWE-259); XML/runtime configuration surfaces and other categories contribute the remainder. |
| Python | Generation-prone patterns and community idioms (30.8%, e.g., placeholder constants and repetition); Language-core semantics (21.5%, e.g., default-argument timing and string literal behavior relevant to injection); Application security logic/policy (21.5%); Ecosystem library/framework API permissiveness (16.9%, dominated by CWE-327/329 patterns); Runtime/module-state exposure (9.2%). |

> "Percentages are computed over the attributed weakness instances for each language."

## Takeaway 9 and cross-language interpretation
**Covers:** Takeaway 9; smaller but important component discussion

> "Takeaway 9: Based on Table II, many high-frequency C findings (e.g., TOCTOU and crypto/TLS misconfiguration) are attributed to platform and library layers rather than the C language-core, while true language-core risk remains concentrated in memory and bounds handling (Table VII)."

- "smaller but important component. Java and Python shift toward exception boundaries, secret representation, configuration surfaces, and permissive APIs. This explains why MA-CoT is strongest in Java and Python, where weaknesses are largely configuration/API-driven, while C retains residual risk from OS/toolchain semantics and language-core memory issues."

## C: separating language-core memory hazards from library, OS, and toolchain exposures
**Covers:** C layer analysis and C Strengthening Actions by Layer

- "C shows a split between language-core and language-stack risk. The language-core driver is the lack of intrinsic bounds checking with pervasive raw buffers and pointer arithmetic, consistent with memory-safety CWEs (CWE-119/120) in Table VII."
- High-frequency issues not strictly C-specific: "(1) TOCTOU (CWE-367) stems from POSIX check-then-use semantics and can arise in any language using the same OS APIs. (2) Cryptographic and TLS weaknesses are driven by library configuration surfaces (e.g., algorithm/mode selection, verification settings) rather than C syntax. (3) Secure wiping failures (e.g., CWE-14 and related rules) stem from toolchain optimization when non-guaranteed zeroization is used."
- C strengthening actions by layer: "① Language-core (memory and bounds): Prefer bounded abstractions (length-carrying buffers and checked wrappers), ban unbounded copies, and validate sizes at every boundary. Where feasible, adopt safer subsets (e.g., CERT C / MISRA guidance) and enable sanitizers in testing to expose overflow- and lifetime-related defects early."
- "② Platform/OS API (TOCTOU): Avoid check-then-use flows and prefer atomic, descriptor-based patterns (open-and-check rather than pre-check, fd (file descriptor)-based validation). Avoid separate existence checks and use primitives that reduce race windows (e.g., openat, O_CREAT| O_EXCL, and O_NOFOLLOW where applicable)."
- "③ Crypto/TLS library layer: Reduce insecure configuration freedom by using safe wrappers and secure defaults. In MA-CoT, require certificate and hostname verification (no verification bypass) and constrain cryptography to modern AEAD with safe parameter handling."
- "④ Toolchain/optimization layer (secure wiping): Use guaranteed-wipe primitives rather than plain memset-based scrubbing that compilers may remove (e.g., memset_s where available, or platform-provided secure-zero functions such as explicit_bzero/SecureZeroMemory)."

## Java: exception boundaries and string-configured security APIs
**Covers:** Java layer analysis and Java Strengthening Actions by Layer

- "Java: Security failures concentrate in exception boundaries and string-configured security APIs. Java's managed runtime reduces memory-corruption weaknesses, shifting risk toward configuration-heavy security and error-driven failures."
- "In Table VII, Java shows a strong error-handling contribution dominated by CWE-600, indicating that LLM-generated code often mishandles exceptional control flow (e.g., uncaught exceptions, overly broad catches, error propagation bypassing checks)."
- "A second signal is hardcoded secrets (CWE-259), as security-sensitive values are expressed as string literals without a first-class secret type."
- "Cryptographic weaknesses (CWE-327) persist because Java exposes algorithm and mode choices through string-based configuration (e.g., transformation strings, provider selection), making insecure options easy to select without guardrails."
- Java strengthening actions: "① Language-core error boundaries: Enforce fail-closed exception handling, avoid catch-all swallowing, ensure security checks and authorization decisions are not bypassed on exceptional paths, and prevent sensitive internal error details from leaking through exception messages."
- "② Secret representation and lifetime: Avoid embedding secrets as string literals or long-lived Strings (which cannot be reliably cleared and are easily propagated). Prefer typed secret carriers where feasible (e.g., key objects, keystores, or short-lived byte[] buffers with best-effort zeroization) and never log or include secrets in exception text."
- "③ Standard runtime crypto/TLS surfaces: Constrain algorithm selection to modern AEAD by default and require cryptographically secure randomness and standard KDFs for derived keys. For TLS, certificate and hostname verifications are required, and verification-bypass patterns are forbidden."
- "④ Application/framework layer: Use output encoding or safe templating defaults to prevent CWE-79, validate all untrusted inputs to reduce CWE-20, and enforce authentication and password policies (CWE-521) explicitly via configuration and centralized validation."

## Python: expressiveness, permissive APIs, and generation-prone idioms
**Covers:** Python layer analysis (partial in chunk)

- "Python: Expressiveness amplifies configuration risk and parameter reuse. Python's memory safety reduces low-level memory-corruption risk, but cryptographic misuse and input-driven vulnerabilities (e.g., insufficient validation, unsafe string construction) remain common."
- "As shown in Table VII, Python weaknesses stem from permissive APIs and generation-prone idioms, alongside language-core semantics"

**Covers:** per-language layer contribution breakdown and language-aware safeguards (plan.md)
