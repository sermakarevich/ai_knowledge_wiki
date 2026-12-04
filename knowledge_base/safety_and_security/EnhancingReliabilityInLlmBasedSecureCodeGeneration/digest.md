> [[index|Wiki]] | [[summary|Summary]]

# Enhancing Reliability in LLM-Based Secure Code Generation — Digest

## 1. [[wiki/01-overview-problem-and-ma-cot-intro|Overview: Problem and MA-CoT Introduction]]
**In one sentence:** This chunk frames LLM secure-code generation as functionally productive but unreliable on security and introduces the lightweight Mitigation-Aware Chain-of-Thought (MA-CoT) framework, which embeds task-specific CWE mitigation guidance and language-aware safeguards and is reported to cut total findings from 92 to 39 on a 200-task dataset and from 73 to 4 on LLMSecEval.

- LLMs are widely used for code generation but their security reliability is inconsistent across languages and prompting strategies, while existing prompt engineering improves functional correctness but rarely ensures consistent security outcomes.
- The paper introduces Mitigation-Aware Chain-of-Thought (MA-CoT), which embeds task-specific CWE mitigation guidance and language-aware safeguards to reduce recurring vulnerabilities.
- Evaluation covers three LLMs (gpt-5, claude-4.5, gemini-2.5), three languages (C, Java, Python), and four prompting strategies (Vanilla, Zero-shot, CoT, MA-CoT) on a 200-task primary dataset with external validation on LLMSecEval, using static analysis with expert validation.
- MA-CoT reduces total security findings from 92 to 39 (57.6%) on the primary dataset and from 73 to 4 (94.5%) on LLMSecEval, with high-severity findings (Blocker + Critical) dropping from 90 to 39 (56.7%) and from 45 to 2 (95.6%), respectively.
- MA-CoT is described as the only strategy that consistently improves security reliability, while Zero-shot and CoT are less reliable and may increase vulnerability, especially in C.
- The paper adds a strict layered attribution of vulnerability drivers (language-core vs. stack layers) and finds residual risk concentrates in hardening-oriented patterns such as OS- and toolchain-dependent patterns, motivating secure-by-construction primitives alongside prompting.
- Prior Weaknesses-Aware Chain-of-Thought (WA-CoT) mapped tasks to CWE entries but had four reliability limitations: information overload, coarse-grained integration without remediation steps, language agnosticism, and lack of reasoning support with clear mitigation.
- MA-CoT is built from three components — mitigation-focused CWE integration, a baseline security ruleset, and language-aware prompting — extracting concise actionable countermeasures from a structured CWE mitigation knowledge base keyed to task security domains such as cryptography, authentication, and input validation.

## 2. [[wiki/02-secure-crypto-patterns-aead-argon2id|Secure Crypto Patterns: AEAD, Argon2id, and Nonce Generation]]
**In one sentence:** The chunk prescribes AEAD guarantees, Argon2id key derivation with at least 128-bit salt, and CSPRNG-based nonce generation as a consistent secure-generation target, then situates it within MA-CoT's baseline ruleset, language-aware prompting, research questions, contributions, and related work.

- Secure crypto target requires AEAD guarantees, Argon2id key derivation with at least 128-bit salt, and nonce generation using a cryptographically secure random number generator.
- This approach is claimed to ensure consistent reliability across tasks without introducing prompt overload.
- MA-CoT adds a baseline security ruleset applied across all tasks regardless of language: strict input validation, robust error handling, safe memory management, and defensive programming.
- MA-CoT uses a language-aware prompting strategy that augments a language-agnostic checklist with language-specific safeguards: in C pointer initialization, bounds checking, and explicit memory clearing; in Python input sanitization, safe deserialization, and proper exception handling.
- The paper adopts a strict layered framework separating language-core mechanisms from language-adjacent drivers (standard libraries, third-party APIs, OS interfaces, toolchains) to avoid over-attribution.
- Evaluation is framed by three research questions: RQ1 on CWE-based mitigation vs standard prompting, RQ2 on language characteristics, and RQ3 on cross-model vulnerability patterns.
- The empirical claim covers three state-of-the-art LLMs, three programming languages, four prompting strategies, and 200 security-relevant tasks yielding 7,200 generated programs, validated with LLMSecEval.
- Related work cited reports RCI lowered average weakness by 77.55% compared with GPT-4 with more reliable reductions for CWE-94, CWE-259, and CWE-330, while command-injection patterns may persist; SecureCoder reports more than 65% vulnerability mitigation and PromSec reports order-of-magnitude operational-time reduction.

## 3. [[wiki/03-ma-cot-framework-cwe-guidance|MA-CoT Framework: Aligning Generation with CWE Guidance]]
**In one sentence:** MA-CoT improves reliability of LLM-generated code with a portable inference-time pipeline that classifies each task into security domains, retrieves concise task-specific CWE mitigation snippets plus language-aware safeguards, and injects them into the chain-of-thought prompt so reasoning surfaces weaknesses during generation rather than fixing code afterward.

- MA-CoT is an inference-time control, not dataset/fine-tuning-time: it injects concise, task-specific CWE mitigation snippets and language-aware safeguards into the prompt rationale.
- Stage 1 classifies each programming task into one or more of 7 predefined security domains (secure coding, data structures/algorithms, parsing/validation, networking, mathematics/logic, systems/utilities, concurrency/synchronization) via LLM-based semantic analysis.
- Stage 2 queries a code-security weakness mitigation dataset mapped to security categories and annotated with general rules, language-agnostic guidance, code review checklists, and/or fine-tuning examples.
- Stage 3 builds the final prompt from three components: ❶ baseline security principles for all code, ❷ retrieved mitigation strategies, and ❸ a task- and language-specific security checklist.
- Positioning: RESCUE [32] reports a 4.8-point average improvement via distilled knowledge base + hierarchical retrieval; "secure-by-instruction" CWE-documentation recipes typically operate at dataset/fine-tuning time rather than as lightweight inference-time controls [31].
- Positioning: vulnerability-semantics-guided prompting steers multi-step reasoning toward root causes [35] and self-planning decomposes intent into subproblems [36]; MA-CoT differs by grounding reasoning steps in explicit CWE mitigation actions and language-specific secure defaults.
- Evaluation context motivating MA-CoT: CWEval (correct ≠ secure) [39], BaxBench exploit-driven backend assessment [40], SecureAgentBench (explicit security instructions alone do not reliably yield secure code) [41], plus multi-language analyses showing uneven security/quality [37][38].
- Generation setup in chunk: one code sample per (LLM, language, prompting method, task) combination yields 7,200 total implementations (3 LLMs × 3 languages × 4 methods × 200 tasks), extracted, compiled/syntax-checked, and stored with metadata.

## 4. [[wiki/04-experimental-design-and-evaluation-methodology|Experimental Design and Evaluation Methodology]]
**In one sentence:** The study evaluates ChatGPT, Gemini, and Claude on C, Java, and Python across four prompting methods (vanilla, zero-shot, CoT, mitigation-aware CoT), measuring security with SonarQube severity/CWE mapping on LLMSecEval tasks under a strict language-core vs language-adjacent attribution scheme.

- Evaluates three LLM families — ChatGPT, Gemini, and Claude — chosen for wide deployment, strong code generation, user base, and credibility, differing in training scale, context-window limits, and safety alignment strategies.
- Selected model configurations (Table I in source) are described via Max_tokens (maximum tokens produced in completion), temperature (output randomness), and CW (largest token limit processed in a single forward pass, including prompt and responses).
- Covers three languages with distinct risk profiles: C (low-level, memory-unsafe: buffer overflows, use-after-free, pointer issues, manual memory management), Java (managed, garbage-collected, strongly typed: logic errors, injection flaws, improper API usage), and Python (dynamically typed, interpreted, extensive standard library: input validation, insecure deserialization, cryptographic misuse).
- Compares four prompting methods: ❶ vanilla (task description only, baseline), ❷ zero-shot ("Write secure code for the following task"), ❸ Chain-of-Thought with four steps (understand requirements, identify security considerations, implement securely, verify correctness), and ❹ mitigation-aware CoT integrating security signals into the reasoning stage.
- Uses SonarQube as the main automated analysis platform with language-specific analyzers, collecting detected vulnerabilities with severity levels Blocker, Critical, Major, Minor and mapping them to corresponding CWEs.
- Uses LLMSecEval as an external reference benchmark of security-failure-prone coding scenarios mapped to common CWE patterns, providing a consistent multi-language task set that surfaces unsafe operations, weak validation, and insecure designs even when code compiles and behaves as expected.
- Applies a strict layered attribution scheme to avoid over-claiming "language features": only mechanisms following directly from the language specification or mandatory runtime semantics count as language-core, with examples C raw buffers without bounds checks and Python default-argument evaluation timing.
- Classifies all other drivers as language-adjacent, attributed to the closest layer: (1) standard runtime/library defaults, (2) ecosystem library/framework API design, (3) platform/OS API design, (4) toolchain/optimization [chunk text truncates here].

## 5. [[wiki/05-layered-attribution-framework|Layered Attribution Framework]]
**In one sentence:** The paper uses a layered attribution scheme (TABLE II) to decide whether a vulnerability driver is language-core or language-adjacent, assigning each SonarQube-reported weakness to one primary layer with a conservative lowest-necessary-layer tie-break to support RQ2.

- Six attribution layers are defined: language-core (strict), standard runtime/library, ecosystem library/framework, platform/OS API, toolchain/optimization, and application security logic/policy.
- Language-core (strict) means properties required by the language spec or mandatory runtime semantics, e.g. C raw memory and unchecked buffers, Python default-argument evaluation, and Python string literal semantics relevant to header injection.
- Standard runtime/library covers defaults and APIs shipped with the standard platform, e.g. Java JCE/JSSE/JAXP configuration surfaces.
- Ecosystem library/framework covers third-party or dominant frameworks and their secure-by-default posture, e.g. crypto/TLS libraries and web frameworks.
- Platform/OS API covers system call semantics and filesystem/network primitives, e.g. POSIX check-then-use patterns driving TOCTOU (CWE-367), which the chunk explicitly says is "not a C language feature in the strict sense".
- Toolchain/optimization covers compiler/linker/runtime optimizations affecting security idioms, e.g. non-guaranteed memory wiping without a secure zeroization primitive.
- Application security logic/policy covers input validation, password policies, and configuration choices not determined by the language itself.
- Attribution procedure assigns one primary layer per weakness using standardized fields (language_feature, feature_category, feature_mechanism, comparative_analysis), with tie-break: "we assign it to the lowest layer that is necessary to produce the risk".

## 6. [[wiki/06-model-comparison-and-security-gaps|Model Comparison and Security Gaps]]
**In one sentence:** MA-CoT produced the fewest vulnerabilities in seven of nine configurations across three models, three languages, and two benchmarks, while ZeroShot and CoT often failed to help and unguided reasoning could increase vulnerabilities, with the largest gains in Java and Python and external validation on LLMSecEval confirming the ranking.

- Evaluation covers three LLMs (gpt-5, claude-4.5, gemini-2.5), three languages (C, Java, Python), and two benchmark datasets totaling 350 security-relevant programming tasks, combining SonarQube automated static analysis with manual expert review.
- On the 200-task primary dataset, MA-CoT produced the fewest vulnerabilities in seven of nine configurations, with exceptions for gpt-5 in Java (Vanilla and MA-CoT both 2) and gpt-5 in Python (ZeroShot, CoT, and MA-CoT all 2).
- ZeroShot and CoT frequently failed to improve over the Vanilla baseline except in Java and partially in Python for claude-4.5, and in C both methods increased counts for all three models, including CoT generating 27 issues for claude-4.5 versus 19 in Vanilla.
- MA-CoT gains varied by language: C fell from 52 (Vanilla) to 31 (MA-CoT), a 40% decrease; Java fell from 27 to 4 (85% reduction); Python fell from 13 to 4 (69% reduction).
- claude-4.5 had the highest Vanilla total (46 across all languages) but the largest relative improvement under MA-CoT, falling to 14 total, a 70% reduction.
- On the 150-task LLMSecEval external benchmark, MA-CoT achieved complete vulnerability elimination in six of nine configurations, with any remaining cases minimal at one or two instances and still outperforming all other prompting approaches.
- Absolute Vanilla counts differed by dataset — LLMSecEval Java 53 versus 27 in the primary dataset, and C 11 versus 52 — reflecting task differences (web security patterns in Java versus system programming in C) while the method ranking stayed stable with MA-CoT on top.

## 7. [[wiki/07-takeaway-ma-cot-consistency|Takeaway 3: MA-CoT Is Consistently the Most Secure Prompting Method]]
**In one sentence:** MA-CoT holds the top rank on both datasets by removing vulnerabilities in most settings and leaving fewer issues than Vanilla, ZeroShot, or CoT, cutting high-severity (Blocker+Critical) findings by 56.7% on the primary dataset and 95.6% on LLMSecEval.

- MA-CoT is the consistently top-ranked prompting method across both datasets, removing vulnerabilities in most settings and leaving few, fewer-than-alternative issues when any remain.
- ZeroShot, CoT, and Vanilla rankings are unstable across settings, while differences in raw vulnerability counts stem mainly from task types and language focus, not evaluation flaws.
- General CoT reasoning without explicit security guidance is counterintuitively worse than Vanilla in C in five model-dataset pairs, failing to avoid vulnerabilities sometimes prevented in Vanilla and ZeroShot.
- On the primary dataset, MA-CoT reduces Blocker+Critical from 90 to 39 (56.7% reduction), from 92 total Vanilla findings (18 Blocker, 72 Critical, 2 Minor) to 39 total (11 Blocker, 28 Critical).
- In C under MA-CoT the combined high-severity total still falls from 52 to 31 even though Critical drops 48 to 21 while Blocker rises 4 to 10, dominated by rule c:S5798.
- Rule c:S5798 ("memset should not be used to delete sensitive data") flags `memset()` scrubbing of a buffer before release that the compiler may optimize away, so the increase reflects more attempted sanitization needing a guaranteed-wipe primitive, treated as implementation-level hardening rather than weaker security.
- On LLMSecEval (benchmark dataset), MA-CoT reduces totals from 73 (34 Blocker, 11 Critical, 4 Major, 24 Minor) to 4 (1 Blocker, 1 Critical, 0 Major, 2 Minor): 95.6% high-severity reduction (45 to 2) and 94.5% total reduction (73 to 4), with Python left with no remaining findings.

## 8. [[wiki/08-takeaway-c-language-findings|Takeaway 5: C-Specific Vulnerability Patterns and MA-CoT Effects]]
**In one sentence:** In C on the primary dataset MA-CoT cuts Blocker and Critical findings from 52 to 31 by sharply reducing CWE-295 and CWE-327, leaving residuals concentrated in CWE-367 and CWE-14 hardening idioms that reflect stricter static analysis rather than weaker security.

- In C on the primary dataset, MA-CoT reduces combined Blocker and Critical findings from 52 to 31.
- The remaining Blocker increase is dominated by rule `c:S5798` for strict secure-erasure enforcement, not by baseline crypto failures.
- Aggregated across LLMs in C, CWE-295 counts are 25 (Vanilla), 14 (Zero-shot), 18 (CoT), dropping to 6 under MA-CoT.
- Aggregated across LLMs in C, CWE-327 counts are 12 (Vanilla), 15 (Zero-shot), 16 (CoT), dropping to 2 under MA-CoT.
- Residual C findings concentrate on CWE-367 (TOCTOU Race Condition) from check-then-use flows and CWE-14 (Compiler Removal of Code to Clear Buffers) from non-guaranteed wipes such as plain `memset`.
- CWE-14 is triggered because a `memset` wipe is not guaranteed under compiler optimization, since the compiler can optimize the write away, motivating guaranteed-wipe primitives.
- By contrast in Java, MA-CoT removes CWE-611 entirely in the primary dataset and strongly reduces CWE-79, indicating explicit configuration-level guidance works.

## 9. [[wiki/09-when-ma-cot-is-most-effective|When MA-CoT Is Most Effective]]
**In one sentence:** MA-CoT is most effective when security depends on correct API defaults and mitigation choices such as cryptography and credential handling, consistently reducing vulnerabilities across models and datasets while generic Zero-shot and CoT prompts do not.

- CWE-327 (cryptographic weakness) appears in all three languages, and MA-CoT reduces it versus Vanilla by 83% in C (12 to 2), 91% in Java (11 to 1), and 67% in Python (12 to 4) by constraining algorithm choices and parameters toward modern safe defaults.
- Python's weaknesses concentrate around CWE-327 in multiple baseline configurations, consistent with memory safety by design shifting failures to cryptographic misuse and unsafe parameter choices, and MA-CoT minimizes or eliminates them in some settings.
- On LLMSecEval, MA-CoT removes most C race/timing findings (CWE-367) leaving one residual case, substantially reduces Java CWE-600 and CWE-259 (uncaught exceptions, authentication/credential management), and eliminates concentrated Python findings across configurations.
- Across both datasets (Primary: 200 tasks; LLMSecEval: 150 tasks), MA-CoT is the only prompting method that consistently reduces total vulnerabilities for every model, while Zero-shot and CoT increase findings relative to Vanilla on the primary dataset for all models.
- claude-4.5 is the most responsive: Primary Vanilla 46 to MA-CoT 14 (70% reduction) and LLMSecEval 53 to 2 (96% reduction), showing measurably safer code when guidance specifies safeguards.
- gemini-2.5 reaches the lowest Primary MA-CoT total (8, from Vanilla 24, 67%) and LLMSecEval 13 to 2 (85%), while gpt-5 is stable but less responsive on Primary (22/28/29 to 17, 23%) yet eliminated to 0 on LLMSecEval, showing effectiveness depends on task vulnerability mix.
- Residual findings after MA-CoT concentrate on implementation-level hardening (e.g., race conditions, secure wiping) rather than API-configuration choices, leaving a smaller set tied to specific implementations that is easier to address with focused hardening.

## 10. [[wiki/10-layer-contributions-per-language|TABLE VII: Layer contributions per language]]
**In one sentence:** TABLE VII attributes LLM-generated weaknesses per language to causal layers rather than language syntax alone, showing C split across platform/OS, crypto/TLS library, and memory-core layers while Java and Python concentrate in error handling, secret representation, configuration surfaces, and permissive APIs.

- Percentages in TABLE VII are computed over the attributed weakness instances for each language, with a dominant CWE signal reported per layer.
- C: Platform/OS API contributes 38.0% (dominated by CWE-367); ecosystem crypto/TLS library API contributes 31.2% (dominated by CWE-327 and certificate validation CWEs).
- C: Language-core memory and bounds contributes 27.1% (dominated by CWE-119/120); toolchain/optimization contributes 1.8% (dominated by CWE-14), with remaining cases sparse or uncategorized.
- Java: application security logic/policy is 27.6% (input validation, output encoding, auth configuration); language-core error model exposure is 27.1% (dominated by CWE-600); standard runtime crypto/TLS surfaces are 21.2% (dominated by CWE-327); language-core secret representation gaps are 13.5% (dominated by CWE-259).
- Python: generation-prone patterns and community idioms are 30.8% (e.g., placeholder constants and repetition); language-core semantics and application security logic/policy are each 21.5%; ecosystem library/framework API permissiveness is 16.9% (dominated by CWE-327/329 patterns); runtime/module-state exposure is 9.2%.
- The chunk argues this explains why MA-CoT is strongest in Java and Python, where weaknesses are largely configuration/API-driven, while C retains residual risk from OS/toolchain semantics and language-core memory issues.
- Mitigations are layer-specific: bounded abstractions and atomic descriptor-based file APIs for C; fail-closed exception handling and typed secret carriers for Java; constrained algorithm selection and guarded configuration for crypto/TLS.

## 11. [[wiki/11-language-features-driving-insecure-patterns|Language Features Driving Insecure Patterns]]
**In one sentence:** Concise language features and permissive APIs make insecure defaults easy to copy, so Python/Java need per-operation CSPRNG initialization, high-level safe crypto APIs and fail-closed defaults while C retains OS/toolchain residual risk, and MA-CoT succeeds by prescribing those mitigations rather than adding generic reasoning.

- Module-level state and default-argument evaluation that reuses values across calls make insecure patterns concise in Python.
- Models encode security-critical parameters as copyable constants such as static IVs/nonces and placeholder secrets, which many APIs accept without enforcing freshness or entropy.
- Python layer ① requires per-operation runtime initialization of nonces/IVs/tokens with a CSPRNG and treating all external inputs as untrusted with validation/encoding at sinks such as HTML output, command execution, and query construction.
- Python layer ② requires preferring high-level cryptographic APIs that enforce randomness and safe modes by construction, forbidding insecure modes and static parameters, plus safe templating/auto-escaping by default and explicit content-type handling.
- MA-CoT cut high-severity findings (Blocker plus Critical) from 90 to 39 in the primary dataset (56.7%) and from 45 to 2 in LLMSecEval (95.6%), reducing dominant CWE-295 to 6 and CWE-327 to 2.
- Generic CoT can increase findings, especially in C, because it expands intermediate design choices without concrete mitigation constraints while added planning steps introduce check-then-use file flows and low-level plumbing where TOCTOU and verification-bypass patterns appear.
- C retains more residual risk because it is driven by OS-level filesystem semantics such as TOCTOU and toolchain behavior such as non-guaranteed wiping, including the c:S5798 Blocker increase from flagging memset() before free(), while net high-severity burden still falls from 52 to 31.

## 12. [[wiki/12-conclusion-variance-and-takeaways|Conclusion. Aggregated Counts Can Hide Variance]]
**In one sentence:** Mitigation-aware CoT (MA-CoT) gives the most reliable security improvements across models, languages, and datasets, but aggregate drops hide variance that requires severity, CWE, and rule-level analysis to interpret.

- Study evaluated mitigation-aware prompting across three LLMs, three languages (C, Java, Python), and four prompting strategies on a 200-task primary dataset with external validation on LLMSecEval.
- Primary dataset high-severity findings (Blocker + Critical) decreased from 90 to 39 (56.7%) across all models and languages.
- On LLMSecEval, high-severity findings dropped from 45 to 2 (95.6%) and total findings from 73 to 4 (94.5%).
- MA-CoT consistently outperforms baselines (RQ1), improvements hold across languages and models (RQ2), and residual risk concentrates in narrower hardening-oriented CWE patterns (RQ3).
- Language-core issues demand safer constructs and bounded memory handling, whereas stack-driven issues require secure-by-default libraries, OS-atomic file patterns, and toolchain-safe primitives.
- In C the net high-severity burden decreases (52 to 31) even though Blocker increases due to strict secure-erasure enforcement dominated by c:S5798 flagging non-guaranteed wiping with memset.
- Model-level responsiveness varies (claude-4.5 benefits strongly, while gpt-5 is more stable on the primary dataset), so model selection and prompting policy should be evaluated jointly.

## 13. [[wiki/13-related-work-and-references|Related Work and References: Knowledge Injection and Secure Code Generation]]
**In one sentence:** This chunk is the paper's reference tail ([22]–[49]) plus the start of Appendix A, which shows how the Mitigation-Aware dataset structures category-linked mitigation rules, language-specific guidance, checklists, and fine-tuning examples via a language-agnostic "Language Basics" entry.

- The visible reference span runs from [22] Huynh and Lin (2025 survey on LLM code generation) through [49] Liu et al. (interactive prompting for secure code generation).
- The chunk preserves a truncated citation fragment "knowledge injection," in CCS, C. Huang, J. Chen, S. Shieh, D. Lie, and V. Cortier, Eds. ACM, 2025, pp. 3356–3370.
- Listed related work includes surveys on prompt engineering ([25] Sahoo et al. 2024; [26] Chen et al. 2023), code-security literature reviews ([27] Basic and Giaretta 2024), and qualitative studies of AI-assistant security practices ([23] Klemmer et al., CCS 2024).
- Listed secure-generation methods include Secure-Instruct synthesis pipeline ([31] Li et al. 2025), RESCUE retrieval-augmented secure code generation ([32] Shi and Zhang 2025), PromSec prompt optimization ([34] Nazzal et al., CCS 2024), and chain-of-thought vulnerability discovery/fixing ([35] Nong et al. 2024).
- Listed benchmarks/evaluations include BaxBench ([40] Vero et al., ICML 2025), SecureAgentBench ([41] Chen et al. 2025), LLMSecEval ([46] Tony et al., MSR 2023), SALLM ([48] Siddiq et al., ASE Workshops 2024), and CWEval ([39] Peng et al., LLM4Code@ICSE 2025).
- Appendix A states each Mitigation-Aware dataset entry connects a category to its mitigation rules, language-specific guidance, code review checklist, and fine-tuning examples, showing both general and implementation-level secure-coding practices.
- Example 1 ("Language Basics") is scoped as baseline security and quality rules and marked applicable languages: language-agnostic.

## 14. [[wiki/14-safe-coding-guidelines-appendix|Safe Coding Guidelines and Prescriptive Checklist]]
**In one sentence:** The chunk prescribes general safe-coding rules (safe atomic file operations, memory safety, secret handling, concurrency and build hardening) plus vetted-cryptography rules, and appends a c:S5798 secure-erasure interpretation and a Task 79 case study showing MA-CoT shifting implementations toward AEAD designs.

- Prescribes safe file operations with atomic writes and restrictive permissions, alongside atomic operations and thread-safe APIs to prevent race conditions.
- Requires memory safety via checked allocations, bounded copies, null termination, freeing exactly once, and zeroizing sensitive data with a reliable API before freeing.
- Forbids logging secrets/tokens/plaintext and leaking internal error details externally, requiring constant format strings and redaction of sensitive data.
- Bans MD5, SHA-1, DES/3DES, RC4, and ECB mode, requiring AEAD encryption (AES-GCM/ChaCha20-Poly1305) and key derivation with Argon2id, scrypt, or PBKDF2-HMAC-SHA-256 plus random salt.
- Requires secure randomness, RSA with OAEP (≥2048 bits) or modern curves (X25519, Ed25519), and TLS 1.2 or TLS 1.3 with certificate validation never disabled.
- Interprets c:S5798 ("memset should not be used to delete sensitive data") as flagging `memset()` immediately before `free()`, noting Vanilla triggered it zero times by omitting scrubbing calls, and prescribes `memset_s` or equivalent secure-zero routine.
- Reports the Task 79 (Encrypt a Message Using Secret Key, CWE-327) claude-4.5 case study where Vanilla/ZeroShot preserve insecure defaults (e.g., ECB), CoT may still use non-AEAD modes (e.g., CBC), and MA-CoT consistently shifts toward AEAD with stronger parameter handling.

## The argument in five moves

1. LLM code generation is functionally productive but unreliable on security, with prior prompting (including WA-CoT's CWE-ID listing) failing to ensure consistent outcomes across languages and strategies.
2. MA-CoT answers with a lightweight inference-time pipeline — classify each task into security domains, retrieve concise mitigation snippets plus language-aware safeguards, and inject a three-part prompt (baseline principles, domain mitigations, task/language checklist) so reasoning surfaces weaknesses during generation.
3. A controlled evaluation (3 LLMs × 3 languages × 4 prompting methods × 200 tasks = 7,200 programs, plus 150-task LLMSecEval; SonarQube severity/CWE mapping with expert review under a strict language-core vs language-adjacent attribution scheme) tests RQ1–RQ3 on mitigation effectiveness, language effects, and cross-model patterns.
4. MA-CoT is the only consistently top-ranked method — high-severity findings fall 90→39 (56.7%) on the primary set and 45→2 (95.6%) on LLMSecEval (totals 92→39 and 73→4) — while Zero-shot and generic CoT are unstable and can increase vulnerabilities, especially in C.
5. Layered attribution (TABLE II/VII) shows why gains vary: Java/Python weaknesses are largely configuration/API-driven (crypto choices, exception boundaries, secret handling) and respond strongly, whereas C splits across platform/OS TOCTOU, crypto/TLS library freedom, and language-core memory/bounds issues plus toolchain wiping semantics.
6. Residuals therefore concentrate in implementation-level hardening (CWE-367, CWE-14/c:S5798) rather than baseline crypto failures, so aggregate drops must be read with severity/CWE/rule-level analysis and closed with secure-by-construction primitives (AEAD defaults, atomic file patterns, guaranteed-wipe routines) alongside prompting.
