[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and References: Knowledge Injection and Secure Code Generation
**In one sentence:** This chunk is the paper's reference tail ([22]–[49]) plus the start of Appendix A, which shows how the Mitigation-Aware dataset structures category-linked mitigation rules, language-specific guidance, checklists, and fine-tuning examples via a language-agnostic "Language Basics" entry.
## Key points
- The visible reference span runs from [22] Huynh and Lin (2025 survey on LLM code generation) through [49] Liu et al. (interactive prompting for secure code generation).
- The chunk preserves a truncated citation fragment "knowledge injection," in CCS, C. Huang, J. Chen, S. Shieh, D. Lie, and V. Cortier, Eds. ACM, 2025, pp. 3356–3370.
- Listed related work includes surveys on prompt engineering ([25] Sahoo et al. 2024; [26] Chen et al. 2023), code-security literature reviews ([27] Basic and Giaretta 2024), and qualitative studies of AI-assistant security practices ([23] Klemmer et al., CCS 2024).
- Listed secure-generation methods include Secure-Instruct synthesis pipeline ([31] Li et al. 2025), RESCUE retrieval-augmented secure code generation ([32] Shi and Zhang 2025), PromSec prompt optimization ([34] Nazzal et al., CCS 2024), and chain-of-thought vulnerability discovery/fixing ([35] Nong et al. 2024).
- Listed benchmarks/evaluations include BaxBench ([40] Vero et al., ICML 2025), SecureAgentBench ([41] Chen et al. 2025), LLMSecEval ([46] Tony et al., MSR 2023), SALLM ([48] Siddiq et al., ASE Workshops 2024), and CWEval ([39] Peng et al., LLM4Code@ICSE 2025).
- Appendix A states each Mitigation-Aware dataset entry connects a category to its mitigation rules, language-specific guidance, code review checklist, and fine-tuning examples, showing both general and implementation-level secure-coding practices.
- Example 1 ("Language Basics") is scoped as baseline security and quality rules and marked applicable languages: language-agnostic.
---
## References [22]–[49]
**Covers:** chunk lines 1–44 (reference tail, including truncated "knowledge injection" fragment)

| Ref | Claim as listed in chunk |
|---|---|
| fragment | "knowledge injection," in CCS, C. Huang, J. Chen, S. Shieh, D. Lie, and V. Cortier, Eds. ACM, 2025, pp. 3356–3370. [Online]. Available: https://doi.org/10.1145/3719027.3765049 |
| [22] | N. Huynh and B. Lin, "Large language models for code generation: A comprehensive survey of challenges, techniques, evaluation, and applications," CoRR, vol. abs/2503.01245, 2025. |
| [23] | J. H. Klemmer et al., "Using AI assistants in software development: A qualitative study on security practices and concerns," in CCS. ACM, 2024, pp. 2726–2740. |
| [24] | N. Tihanyi et al., "How secure is ai-generated code: a large-scale comparison of large language models," Empir. Softw. Eng., vol. 30, no. 2, p. 47, 2025. |
| [25] | P. Sahoo et al., "A systematic survey of prompt engineering in large language models: Techniques and applications," CoRR, vol. abs/2402.07927, 2024. |
| [26] | B. Chen et al., "Unleashing the potential of prompt engineering in large language models: a comprehensive review," CoRR, vol. abs/2310.14735, 2023. |
| [27] | E. Basic and A. Giaretta, "Large language models and code security: A systematic literature review," CoRR, vol. abs/2412.15004, 2024. |
| [28] | A. Schaad et al., "You still have to study on the security of LLM generated code," in ICT Systems Security and Privacy Protection - 40th IFIP International Conference, SEC 2025, Maribor, Slovenia, May 21-23, 2025, Proceedings, Part II, vol. 746. Springer, 2025, pp. 111–124. |
| [29] | A. Datta et al., "Secure code generation at scale with reflexion," CoRR, vol. abs/2511.03898, 2025. |
| [30] | G. Kim et al., "Language models can solve computer tasks," in Proceedings of the 37th Conference on Neural Information Processing Systems (NeurIPS), 2023. |
| [31] | J. Li et al., "Secure-instruct: An automated pipeline for synthesizing instruction-tuning datasets using llms for secure code generation," 2025. Available: https://arxiv.org/abs/2510.07189 |
| [32] | J. Shi and T. Zhang, "RESCUE: retrieval augmented secure code generation," CoRR, vol. abs/2510.18204, 2025. |
| [33] | J. Zhao et al., "Towards secure code generation with llms: A study on common weakness enumeration," IEEE Transactions on Software Engineering, vol. 51, no. 12, pp. 3507–3523, 2025. |
| [34] | M. Nazzal et al., "Promsec: Prompt optimization for secure generation of functional source code with large language models (llms)," in CCS. ACM, 2024, pp. 2266–2280. |
| [35] | Y. Nong et al., "Chain-of-thought prompting of large language models for discovering and fixing software vulnerabilities," CoRR, vol. abs/2402.17230, 2024. |
| [36] | X. Jiang et al., "Self-planning code generation with large language models," ACM Trans. Softw. Eng. Methodol., vol. 33, no. 7, pp. 182:1–182:30, 2024. |
| [37] | M. F. Kharma et al., "Security and quality in llm-generated code: a multi-language, multi-model analysis," IEEE Transactions on Dependable and Secure Computing, no. 01, pp. 1–15, 2026. |
| [38] | M. U. Shahid et al., "Llm-csec: Empirical evaluation of security in c/c++ code generated by large language models," 2025. Available: https://arxiv.org/abs/2511.18966 |
| [39] | J. Peng et al., "Cweval: Outcome-driven evaluation on functionality and security of LLM code generation," in IEEE/ACM International Workshop on Large Language Models for Code, LLM4Code@ICSE 2025, Ottawa, ON, Canada, May 3, 2025. IEEE, 2025, pp. 33–40. |
| [40] | M. Vero et al., "Baxbench: Can llms generate correct and secure backends?" in ICML. OpenReview.net, 2025. Available: https://openreview.net/forum?id=il3KRr4H9u |
| [41] | J. Chen et al., "Secureagentbench: Benchmarking secure code generation under realistic vulnerability scenarios," CoRR, vol. abs/2509.22097, 2025. |
| [42] | "Gpt-5 model \| openai api," https://platform.openai.com/docs/models/gpt-5, 09 2025, (Accessed on 2025-09-24). |
| [43] | "What's new in claude 4.5 - claude doc," https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-5, 09 2025, (Accessed on 2025-09-24). |
| [44] | "Gemini models \| gemini api \| google ai for developers," https://ai.google.dev/gemini-api/docs/models, 09 2025, (Accessed on 2025-09-24). |
| [45] | "Code quality, security & static analysis tool with SonarQube," https://www.sonarsource.com/products/sonarqube/, 05 2024, (Accessed on 05/12/2024). |
| [46] | C. Tony et al., "Llmseceval: A dataset of natural language prompts for security evaluations," in MSR. IEEE, 2023, pp. 588–592. |
| [47] | M. Bruni et al., "Benchmarking prompt engineering techniques for secure code generation with GPT models," in Forge@ICSE. IEEE, 2025, pp. 93–103. |
| [48] | M. L. Siddiq et al., "SALLM: security assessment of generated code," in ASE Workshops. ACM, 2024, pp. 54–65. |
| [49] | S. Liu et al., "From solitary directives to interactive encouragement! LLM secure code generation by natural language prompting," CoRR, vol. abs/2410.14321, 2024. |

## Appendix A — Example entries from the Mitigation-Aware dataset
**Covers:** chunk lines 45–84 (Appendix A header and Example 1)

Verbatim purpose statement:

> "This appendix provides two representative records from the Mitigation-Aware dataset. Each entry connects a category to its mitigation rules, language-specific guidance, code review checklist, and fine-tuning examples. The format shows how the dataset structures both general and implementation-level secure-coding practices."

### Example 1: Language Basics
- Scope: "Baseline security and quality rules."
- Applicable Languages: "Language-agnostic."
- General Rules (verbatim):
  - "Default to secure coding patterns. Treat all inputs as untrusted and fail closed with clear error messages."
  - "Validate type, length, range, and encoding. Sanitize or reject early. Normalize paths and prevent traversal."
  - "Never hard code passwords or secrets. Use configuration files or a secret manager."
  - "Avoid dynamic code loading and insecure deserialization."
  - "Use trusted cryptographic libraries. Prefer AEAD (AES-GCM or ChaCha20-Poly1305). Derive keys with Argon2id, scrypt, or PBKDF2-HMAC-SHA-256 using unique salts."
  - "Enforce TLS 1.2 or TLS 1.3 with certificate and hostname verification."

**Covers:** cited related work on knowledge injection and LLM secure-code generation (refs [22]–[49]); Appendix A Mitigation-Aware dataset format and Example 1 Language Basics general rules.
