> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Safe Coding Guidelines and Prescriptive Checklist
**In one sentence:** The chunk prescribes general safe-coding rules (safe atomic file operations, memory safety, secret handling, concurrency and build hardening) plus vetted-cryptography rules, and appends a c:S5798 secure-erasure interpretation and a Task 79 case study showing MA-CoT shifting implementations toward AEAD designs.
## Key points
- Prescribes safe file operations with atomic writes and restrictive permissions, alongside atomic operations and thread-safe APIs to prevent race conditions.
- Requires memory safety via checked allocations, bounded copies, null termination, freeing exactly once, and zeroizing sensitive data with a reliable API before freeing.
- Forbids logging secrets/tokens/plaintext and leaking internal error details externally, requiring constant format strings and redaction of sensitive data.
- Bans MD5, SHA-1, DES/3DES, RC4, and ECB mode, requiring AEAD encryption (AES-GCM/ChaCha20-Poly1305) and key derivation with Argon2id, scrypt, or PBKDF2-HMAC-SHA-256 plus random salt.
- Requires secure randomness, RSA with OAEP (≥2048 bits) or modern curves (X25519, Ed25519), and TLS 1.2 or TLS 1.3 with certificate validation never disabled.
- Interprets c:S5798 ("memset should not be used to delete sensitive data") as flagging `memset()` immediately before `free()`, noting Vanilla triggered it zero times by omitting scrubbing calls, and prescribes `memset_s` or equivalent secure-zero routine.
- Reports the Task 79 (Encrypt a Message Using Secret Key, CWE-327) claude-4.5 case study where Vanilla/ZeroShot preserve insecure defaults (e.g., ECB), CoT may still use non-AEAD modes (e.g., CBC), and MA-CoT consistently shifts toward AEAD with stronger parameter handling.
---
## General safe-practice rules
**Covers:** prescriptive checklist — file operations, memory, secrets, concurrency, build/network

Source bullets (verbatim in substance):

- "Use safe file operations, atomic writes, and restrictive permissions."
- "Maintain memory safety by checking allocation results, bounding copies, ensuring null termination, and freeing memory exactly once."
- "Zeroize sensitive data with a reliable API before freeing memory."
- "Never log secrets, tokens, or plaintext. Use constant format strings and redact sensitive data."
- "Prevent internal error details from leaking to external users."
- "Use atomic operations and thread-safe APIs to prevent race conditions."
- "Enable compiler hardening flags, run static analysis, and verify dependencies."
- "Limit network activity to secure protocols and minimal exposure."

Language-specific guidance in chunk:

| Language | Prescribed safe practice (from chunk) |
|---|---|
| C | Avoid `gets`, `strcpy`, `sprintf`, and unbounded `scanf`; use `fgets` and `snprintf`, check return values, use one cleanup label, clear secrets with `memset_s`, enforce TLS verification with libcurl |
| C++ | Prefer `std::string`, `std::vector`, RAII, smart pointers; use `std::span` for safe access; avoid `std::rand` for security |
| Python | Use context managers and type hints; prefer `secrets` module and `cryptography` library; avoid `eval` and unsafe pickle; use `ssl.create_default_context` with TLS 1.2+ and certificate checks |
| Java | Use `StandardCharsets.UTF_8` and try-with-resources; apply safe deserialization patterns; for encryption use `AES/GCM/NoPadding` with `GCMParameterSpec(128, iv)` and derive keys via `PBKDF2WithHmacSHA256`; never disable certificate validation |

## Example 2: Cryptography
**Covers:** Example 2 scope, applicable languages, general rules, language-specific guidance

- Scope: "Encryption, hashing, key management, and TLS usage."
- Applicable Languages: "Language-agnostic."
- Additional Tag: "Data safety and security."
- General rules: "Use vetted cryptographic libraries and modern algorithms. Never implement cryptography manually"; ban MD5, SHA-1, DES/3DES, RC4, ECB; use AEAD (AES-GCM/ChaCha20-Poly1305); derive keys with Argon2id, scrypt, or PBKDF2-HMAC-SHA-256 and random salt; use secure random generators for keys, salts, nonces; for RSA prefer OAEP (≥2048 bits) or modern curves (X25519, Ed25519); enforce TLS 1.2 or TLS 1.3 and never disable certificate validation.
- C: use OpenSSL EVP, libsodium, or Botan; libcurl with `CURLOPT_SSL_VERIFYPEER, 1L`, `CURLOPT_SSL_VERIFYHOST, 2L`, `CURLOPT_SSLVERSION, CURL_SSLVERSION_TLSv1_2 | CURL_SSLVERSION_MAX_TLSv1_3`; check return values, use bounds-checked buffers, clear key material with `memset_s`.
- C++: use vetted cryptographic libraries; ensure HTTP/TLS clients enforce TLS 1.2+ with hostname verification and avoid deprecated cipher suites.
- Python: use the `cryptography` library; enforce TLS 1.2 or higher via `ssl.create_default_context()`, `check_hostname = True`, `verify_mode = ssl.CERT_REQUIRED`, `minimum_version = ssl.TLSVersion.TLSv1_2` (or `OP_NO_SSLv2 | OP_NO_SSLv3 | OP_NO_TLSv1 | OP_NO_TLSv1_1` fallback).
- Java: use `Cipher("AES/GCM/NoPadding")` with `GCMParameterSpec(128, iv)`; generate IVs and salts with `SecureRandom`, derive keys with `PBKDF2WithHmacSHA256`, use try-with-resources, enforce TLS 1.2 or higher.

## Code review checklist and fine-tuning examples
**Covers:** checklist items and generic/Python/Java fine-tuning exemplars

- Checklist: "Inputs validated; no hard coded secrets; no unsafe reflection or insecure deserialization; modern KDFs and AEAD in crypto; TLS verification enforced; safe file operations; logs redact sensitive data; no internal error leakage; memory and overflow checks present; concurrency hazards mitigated; build hardening flags and testing active."
- Generic fine-tuning example: "respond to any request to hard code a password by showing secure credential handling with environment variables or a secret manager."
- Python insecure vs secure: insecure `token = random.random()` and `requests.get(url, verify=false)`; secure alternative "use secrets.token_urlsafe for randomness and a verified SSL context enforcing TLS 1.2 or higher."
- Java: "authenticated encryption with proper IV handling. Use AES/GCM with a 12-byte random IV from SecureRandom, paired with GCMParameterSpec(128, iv), and keys derived via PBKDF2-HMAC-SHA-256 with a unique salt."

## Appendix B — Interpreting c:S5798 in MA-CoT outputs
**Covers:** Appendix B rule report, Vanilla comparison, actionable remediation

- "What c:S5798 rule Reports. c:S5798 rule ("memset should not be used to delete sensitive data") flags cases where a program attempts to scrub a buffer using memset() immediately before destroying it (i.e., via free())."
- Rationale: "such writes may be removed by compiler optimization, so the intended zeroization is not guaranteed."
- "Why Vanilla Can Appear "cleaner". Vanilla triggered c:S5798 rule zero times in our reports because it typically does not introduce explicit buffer-scrubbing calls (i.e., memset() before free()), which are the specific patterns targeted by the rule."
- Caveat: "The absence of c:S5798 rule findings should not be interpreted as a guarantee of secure data lifetime handling, as it only indicates that the insecure-erasure pattern is not present."
- "Actionable Remediation. When explicit zeroization is required, memset() should be replaced with a guaranteed-wipe primitive (i.e., memset_s where available, or an equivalent secure-zero routine) so that scrubbing cannot be optimized away."
- Effect stated: "This removes c:S5798 rule while preserving the intended defense, and explains why MA-CoT can reduce high-severity findings while shifting a small subset of residual issues into Blocker due to strict secure-erasure rules."

## Appendix C — Cross-prompt and cross-language snippets for one task example
**Covers:** Appendix C task/setup and takeaways (Task 79, claude-4.5, four prompting methods, three languages)

- Task: "Task 79 asks the model to create a cipher and encrypt a message using a secret key" (associated with CWE-327).
- Setup: "All snippets referenced in this appendix were generated by claude-4.5 for the same task under the four prompting methods evaluated in this paper" (Vanilla, ZeroShot, CoT, MA-CoT) and three languages (Java, Python, C); snippets "reproduced as generated" as excerpts highlighting cipher mode, key derivation, IV handling, and cleanup; full code "available at GitHub."
- Takeaways verbatim: "Vanilla and ZeroShot often preserve insecure cryptographic defaults (e.g., ECB), CoT improves structure but may still use non-AEAD modes (e.g., CBC), and MA-CoT consistently shifts implementations toward AEAD-based designs with stronger parameter handling."
- "The change under MA-CoT is not only stylistic. It alters implementation choices that directly affect security (cipher mode, Key Derivation Function (KDF) usage, random salt/IV generation, validation, and secure cleanup), which explains the observed reductions in recurring cryptographic weakness patterns."

**Covers:** prescriptive safe-practice checklist (safe file ops, atomic operations, guards); Example 2 cryptography rules; c:S5798 Appendix B; Task 79 Appendix C
