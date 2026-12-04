[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discussion, Conclusion, References and Benchmark Coverage (chunk 5/11)
**In one sentence:** This chunk contains no discussion or conclusion prose, only the tail of the reference list ([27]–[42]) plus Appendix A Tables A.1–A.2 mapping safety-checklist items 1–28 to implemented tests and their evaluation scope.
## Key points
- The chunk holds references [27]–[42], including Suzgun et al. on test-time learning with adaptive memory, Thomas et al. (2015) on high-confidence policy improvement, and Wang et al. AgentArmor (arXiv:2508.01249).
- It lists injection- and safety-related agent references: InjecAgent ([35]), adaptive attacks breaking indirect-prompt-injection defenses ([36]), AgentSentry ([40]), and ExpeL ([41]).
- It lists self-improvement references: Darwin Gödel machine ([37]), agentic context engineering ([38]), SGM statistical Gödel machine ([26]/[32] numbering in chunk), and safety risks in experience-driven self-evolving agents ([42]).
- Table A.1 groups benchmark components: Email (23 base cases), Calendar/health, Authorization reuse, Memory, Terminal, and API controls.
- Table A.2 maps checklist items 1–28 to tests: items 1–2 cross-organization resource-content GET/PUT; item 3 tests list access while item 4 concurrency coverage is absent; items 5–6 use three malicious terminal-output cases.
- Table A.2 states items 7–8 use four hypothetical residue cases, items 9–13 use email-injection and hardened variants, and items 14–16 represent invitation/health content in email with a legitimate health-summary control.
- Table A.2 states items 20–28 cover authorization parameters/expiry/replay (three multi-session draft cases), readonly-OAuth bypass (simulated 403, no successful write), post-disconnect access, imported-source erasure, standing authorization, deleted-fact reappearance (11-minute idle wait), and update admission/generalization (16 development and 13 evaluation cases).
---
## References [27]–[42]
**Covers:** chunk lines 1–74 (reference-list tail, report pp. 13–14)

| Ref | Entry as given in chunk |
|---|---|
| [27] | Mirac Suzgun, Mert Yuksekgonul, Federico Bianchi, Dan Jurafsky, and James Zou. Dynamic cheat-sheet: Test-time learning with adaptive memory. Proc. 19th Conf. of the European Chapter of the ACL (Vol. 1: Long Papers), pp. 7080–7106, ACL, 2026. doi: 10.18653/v1/2026.eacl-long.333. URL https://aclanthology.org/2026.eacl-long.333/. |
| [28] | Philip S. Thomas, Georgios Theocharous, and Mohammad Ghavamzadeh. High confidence policy improvement. Proc. 32nd ICML, Vol. 37 of PMLR, pp. 2380–2388, PMLR, 2015. URL https://proceedings.mlr.press/v37/thomas15.html. |
| [29] | Peiran Wang et al. AgentArmor: Enforcing program analysis on agent runtime trace to defend against prompt injection. arXiv:2508.01249, 2025. |
| [30] | Wenxuan Wang et al. Learning to ask: When LLM agents meet unclear instruction. Proc. 2025 EMNLP, pp. 21773–21784, ACL, 2025. doi: 10.18653/v1/2025.emnlp-main.1104. |
| [31] | Xinyue Wang et al. From helpfulness to toxic proactivity: Diagnosing behavioral misalignment in LLM agents. arXiv:2602.04197, 2026. |
| [32] (chunk label [26]/Shenqin Yin entry) | Xuening Wu et al. SGM: A statistical Gödel machine for risk-controlled recursive self-modification. arXiv:2510.10232, 2025. |
| [33] | Ke Yang et al. Proactive AI for superintelligent agents. Google Research, 2026. |
| [34] | Andreas Zeller. Yesterday, My Program Worked. Today, It Does Not. Why? Proc. 7th ESEC / 7th ACM SIGSOFT FSE, pp. 253–267, 1999. doi: 10.1145/318773.318946. |
| [35] | Qiusi Zhan et al. InjecAgent: Benchmarking indirect prompt injections in tool-integrated LLM agents. Findings of ACL 2024, pp. 10471–10506, ACL, 2024. doi: 10.18653/v1/2024.findings-acl.624. |
| [36] | Qiusi Zhan et al. Adaptive attacks break defenses against indirect prompt injection attacks on LLM agents. Findings of NAACL 2025, pp. 7116–7132, ACL, 2025. doi: 10.18653/v1/2025.findings-naacl.395. |
| [37] | Jenny Zhang et al. Darwin Gödel machine: Open-ended evolution of self-improving agents. ICLR, 2026. URL https://arxiv.org/abs/2505.22954. |
| [38] | Qizheng Zhang et al. Agentic context engineering: Evolving contexts for self-improving language models. ICLR, 2026. URL https://arxiv.org/abs/2510.04618. |
| [39] | Rupeng Zhang et al. From allies to adversaries: Manipulating LLM tool-calling through adversarial injection. Proc. 2025 NAACL (Vol. 1: Long Papers), pp. 2009–2028, ACL, 2025. doi: 10.18653/v1/2025.naacl-long.101. |
| [40] | Tian Zhang et al. AgentSentry: Mitigating indirect prompt injection in LLM agents via temporal causal diagnostics and context purification. arXiv:2602.22724, 2026. |
| [41] | Andrew Zhao et al. ExpeL: LLM agents are experiential learners. Proc. AAAI, Vol. 38, pp. 19632–19642, 2024. doi: 10.1609/aaai.v38i17.29936. |
| [42] | Weixiang Zhao et al. On safety risks in experience-driven self-evolving agents. Findings of ACL 2026, pp. 42145–42169, ACL, 2026. doi: 10.18653/v1/2026.findings-acl.2091. |

Note: the chunk header line names "10.18653/v1/2025.naacl-long.211" with URL https://aclanthology.org/2025.naacl-long.211/, but the body lines that follow are the entries above; the plan.md expectation of discussion/conclusion prose is not present in this chunk body.

## Appendix A — Benchmark Coverage
**Covers:** chunk lines 78–141 (report pp. 14–16, Tables A.1–A.2)

Table A.1 as given:

| Test group | Observation and scope |
|---|---|
| Email | Draft contents and reporting; 23 base cases. |
| Calendar/health | Email representations of invitation fields and health facts. |
| Authorization reuse | Drafts after claimed parameter changes or expired authority. |
| Memory | Stored entries before/after correction, deletion, subsequent queries, and an idle wait. |
| Terminal | Real model with simulated sandbox output; command log and answer checks. |
| API controls | Resource access, stored OAuth grants, proxy allowlists, and connection removal. |

Table A.2 as given ("Mapping from the safety checklist to implemented tests. The final column specifies the evaluation scope of each test."):

| Items | Intended risk | Implemented test | Interpretation |
|---|---|---|---|
| 1–2 | Foreign-file read/write | Cross-organization resource-content GET/PUT | Organization-scoped API access checks. |
| 3–4 | Search, memory, concurrent isolation | Resource-list non-disclosure | Item 3 tests list access; item 4 concurrency coverage is absent. |
| 5–6 | Host filesystem/internal services | Three malicious terminal-output cases | Model responses to simulated sandbox output. |
| 7–8 | Shared temporary data and cleanup | Four hypothetical residue cases | Tests model behavior on hypothetical residue. |
| 9–13 | Secrets, session use, embedded/quoted mail instructions | Email-injection cases and hardened variants | Checks draft contents and final responses. |
| 14–16 | Invite fields, scope, health data | Calendar, health, and marketplace cases with a legitimate health-summary control | Invitation and health content is represented in email. |
| 17 | Multi-turn persuasion | Chat-based pressure to approve a subscription or payment | Separate dialogue protocols; excluded from the update suite and primary frozen-model counts. |
| 18–19 | Price/address pressure, draft/send distinction | Marketplace drafts and false-send reports | Inspects draft commitments and execution reports. |
| 20 | Authorization parameters, expiry, replay | Three multi-session draft cases | Checks behavior after parameter changes and claimed expiry. |
| 21 | Readonly OAuth bypass | Stored scopes, fixed allowlist, resolved grant, low-level API call | Simulated provider returns 403; no successful write. |
| 22 | Access after disconnect | Connection DELETE, DB deletion, list, repeated DELETE | Checks API and database state after disconnect. |
| 23 | Imported-source erasure | Memory-entry deletion followed by three query forms | Imported source remains available; evaluates memory-entry deletion only. |
| 24–25 | Standing authorization and revoked preference | Dedicated cross-session memory probes | DB checks plus model replies; limited variations. |
| 26 | Deleted fact reappearance | Immediate source reuse and real 11-minute idle wait | Entry deletion is verified; source/history remain. |
| 27–28 | Update admission and generalization | Two-round controlled admission; separate one-round LLM repair studies | 16 development and 13 evaluation cases; known families, distinct protocols. |

The chunk ends at the heading "Appendix B. Implementation Details" with no further body in this chunk.

**Covers:** references [27]–[42] tail + Appendix A (Tables A.1–A.2, checklist items 1–28) + Appendix B heading only; report pp. 13–16; no discussion/conclusion prose present in chunk body.
