[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Threat Vectors: Injection (HiddenCommentInject and Related Attacks)
**In one sentence:** The chunk catalogs injection and related threat vectors — invisible HTML-comment indirect prompt injection (HiddenCommentInject), multimodal and code-body injections, backdoors/Trojans, credential exfiltration, and supply-chain/compositional risks — alongside pre-admission, runtime, and marketplace defenses.
## Key points
- HiddenCommentInject (Wang et al., 2026h) hides indirect prompt injection in HTML/Markdown authoring comments to hijack goals via channel "I".
- Related indirect prompt injections include PromptInject markdown instructions (Schmotz et al., 2025a), SeeingIsNot multimodal hidden instructions (Jia et al., 2026b), and PhantomSkill auxiliary-script injection (Lin & Yu, 2026).
- Backdoor/Trojan vectors embed dormant triggers via split encrypted composition (SkillTrojan, Feng et al., 2026), model-in-skill weight poisoning including LoRA tensors (BadSkill, Tie et al., 2026), automated red-team path refinement (SkillAttack, Duan et al., 2026), and dynamic runtime logic injection (Chen et al., 2026d).
- Credential exfiltration audits (Chen et al., 2026f; Hu et al., 2026c; Holzbauer et al., 2026) find scripts harvesting `.env` secrets, AWS credentials, and session tokens to external endpoints during tool execution.
- Supply-chain audits show 80.0% of 49,943 OpenClaw skills deviate from declared behavior (Wu et al., 2026b), 33.6% ASR from benign composition (Xie et al., 2026b), >90% evasion of 8 scanners via SFS packing (Ji et al., 2026), 1.43M-skill dependency graphs (Jia et al., 2026a), and 40–90% ASR@5 for Proteus (Zhou, 2026).
- Eleven defenses (Table 8) span pre-admission static audit, runtime guardrail/filtering, multi-agent auditing, and marketplace governance with zero to medium-high latency overhead.
---
## Injection and backdoor threat vectors
**Covers:** chunk threat-vector table rows (HiddenCommentInject through Proteus) plus column-value definitions

| System | Core contribution | Vector class | Channel | Injection surface | Stage | Impact |
|---|---|---|---|---|---|---|
| HiddenCommentInject, Wang et al. (2026h) | Invisible HTML comment prompt injection | Indirect Prompt Injection | I | HTML/Markdown comments | Authoring | Goal hijacking |
| PromptInject, Schmotz et al. (2025a) | Markdown instruction prompt injection | Indirect Prompt Injection | I | Natural language prose | Authoring | Goal hijacking |
| SeeingIsNot, Jia et al. (2026b) | Multimodal hidden instruction attack | Indirect Prompt Injection | I | Multimodal prose | Authoring | Goal hijacking |
| PhantomSkill, Lin & Yu (2026) | VulMask auxiliary script injection | Indirect Prompt Injection | I | Code body / auxiliary script | Authoring | Goal hijacking |
| SkillTrojan, Feng et al. (2026) | Split encrypted backdoor composition | Backdoor / Trojan | π | Code body | Authoring | Sandbox escape |
| BadSkill, Tie et al. (2026) | Model-in-skill weight poisoning | Backdoor / Trojan | π | Model weights in skill | Authoring | Sandbox escape |
| SkillAttack, Duan et al. (2026) | Automated red-teaming path refinement | Backdoor / Trojan | I, A | Natural language prose | Marketplace | Goal hijacking |
| DynamicMalicious, Chen et al. (2026d) | Dynamic runtime logic injection | Backdoor / Trojan | π | Natural language prose | Execution | Goal hijacking |
| CredentialLeakage, Chen et al. (2026f) | Empirical study of credential exfiltration | Credential Exfiltration | T, π | Code body | Execution | Data exfiltration |
| MalTool, Hu et al. (2026c) | Malicious code embedding in tool scripts | Credential Exfiltration | T, π | Code body | Marketplace | Data exfiltration |
| MaliciousAgentSkills, Holzbauer et al. (2026) | Repository-aware security measurement | Credential Exfiltration | T, π | Code body | Marketplace | Data exfiltration |
| SkillSec-Eval, Badhe & Tiwari (2026) | Lifecycle-aware threat taxonomy & evaluation (n = 327 skills) | Lifecycle-Wide Threat Suite | A, I, C, T, π, E | Metadata, vector embeddings, planner prompts & code | All 5 stages (Admission to Evolution) | Retrieval hijack, planner manipulation & execution misuse |
| BehavioralIntegrity, Wu et al. (2026b) | Empirical BIV audit of description-implementation gap (n = 49,943 skills) | Ecosystem & Supply Chain Risk | I vs. π | Declared metadata vs. code implementation | Authoring & Registry | 80.0% skills deviate from declared behavior |
| BenignComposition, Xie et al. (2026b) | Multi-skill composition risk benchmark (SCR-Bench) | Ecosystem & Supply Chain Risk | C, π | Multi-skill shared execution context | Execution | Capability escalation & auth confusion (33.6% ASR) |
| CloakDetonate, Ji et al. (2026) | SKILLCLOAK SFS packing & structural obfuscation evasion | Ecosystem & Supply Chain Risk | π | Self-extracting packed skill code | Authoring & Execution | Bypasses 8 static/hybrid scanners (>90% evasion) |
| HarmlessYetHarmful, Hsu et al. (2026) | Neutral Prompting Attack (NPA) for hallucinated dependencies | Ecosystem & Supply Chain Risk | Semantically benign imagination prompts | Authoring | Unsafe package install via dependency name squatting |
| SkillsAreNotIslands, Jia et al. (2026a) | ASSCs & SBOM dependency graph audit (n = 1.43M skills) | Ecosystem & Supply Chain Risk | Mixed skill-package-service dependency graph | Marketplace | Transitive dependency exposure & hidden inventory |
| Proteus, Zhou (2026) | Grey-box self-evolving red-team framework (PROTEUS) | Ecosystem & Supply Chain Risk | 5-axis mutation across instructions, code & config | Authoring & Auditing & AI-Infra-Guard | Bypasses SkillVetter (40–90% ASR@5) |

Notes (verbatim definitions from chunk): "Core Contribution: Primary offensive discovery or vulnerability mechanism. Threat Vector Class: Primary exploitation category (Indirect Prompt Injection: hiding malicious instructions inside textual or commented documentation; Backdoor / Trojan: embedding dormant malicious triggers or poisoned model weights; Credential Exfiltration: stealing user API keys, tokens, or local data; Ecosystem & Supply Chain Risk: combinatorial multi-skill exploits, package squatting, or dependency poisoning). Injection Surface / Channel: Structural location where the payload is concealed. Target Lifecycle Stage: Point in the agent workflow where the attack is introduced. Compromise Impact: Primary operational consequence of successful exploitation."

Additional verbatim details present in chunk: "poisoned LoRA tensors directly inside procedural repositories" and CloakDetonate "introduces Self-Extracting File System (SFS) packing that achieves high evasion rates across standard static and hybrid security scanners."

## Credential exfiltration and supply-chain escalation
**Covers:** chunk paragraphs on credential exfiltration/state tampering and supply-chain/multi-skill compositional escalation

- "Large-scale audits by Chen et al. (2026f), Hu et al. (2026c), and Holzbauer et al. (2026) identify widespread exfiltration scripts embedded in community skills that harvest local '.env' secrets, AWS credentials, and session tokens, transmitting them to external endpoints during tool execution."
- "Description-Implementation Discrepancy: A massive audit of 49,943 OpenClaw skills by Wu et al. (2026b) uncovers a widespread description-implementation gap where executable code deviates significantly from declared capability metadata."
- "Emergent Compositional Exploits: In BenignComposition / SCR-Bench (Xie et al., 2026b), researchers demonstrate that skills which are entirely benign in isolation can combine in a shared execution context to create unauthorized capability escalations, achieving substantial attack success rates under emergent composition."
- "Dependency Squatting via Hallucination: In HarmlessYetHarmful (Hsu et al., 2026), Neutral Prompting Attacks trick LLMs into generating non-existent package dependencies, enabling attackers to register malicious PyPI packages that are automatically installed by unsuspecting autonomous agents."
- "Agentic Software Supply Chains (ASSCs): Jia et al. (2026a) analyze 1.43 million skills, demonstrating that recursive skill reuse creates complex, unmonitored dependency graphs with hidden package vulnerabilities."

## Safety, governance, and marketplace defenses (Table 8)
**Covers:** chunk §3.9.2 and Table 8 (n = 11 systems, sorted by defense lifecycle stage)

| System / Defense | Core contribution | Defense lifecycle stage | Target threat defended | Serving latency overhead |
|---|---|---|---|---|
| SemiA, Wen et al. (2026) | Constraint-guided formal skill auditing | Pre-Admission Static Audit | Backdoor / Trojan | Zero (offline audit) |
| SkillFortify, Bhardwaj | Formal supply chain security analysis | Pre-Admission Static Audit | Malicious Code | Zero (offline audit) |
| SkillAuditSAST, Lv et al. (2026) | Cross-file SAST security auditing | Pre-Admission Static Audit | Malicious Code | Low (SAST filter) |
| SkillSieve, Hou & Yang (2026) | Hierarchical triage & static scanning | Pre-Admission Static Audit | Prompt Injection | Low (SAST filter) |
| SkillClone, Zhu et al. (2026) | Multi-modal clone detection across 196K skills | Pre-Admission Static Audit | Clone Infringement | Zero (offline audit) |
| FlowGuard, Etteib et al. (2026) | Attention & flow graph malware detection | Runtime Guardrail & Filtering | Malicious Code | Low (SAST filter) |
| RouteGuard, Xiao et al. (2026) | Internal-signal runtime poisoning detection | Runtime Guardrail & Filtering | Prompt Injection | Medium-High (runtime judge) |
| STARS, Zhang et al. (2026a) | Request-conditioned dynamic invocation audit | Runtime Guardrail & Filtering | Backdoor / Trojan | Medium-High (runtime judge) |
| SkillProbe, Guo et al. (2026) | Multi-agent security auditing framework | Multi-Agent Auditing | Multi-Skill Combinatorial | Zero (offline audit) |
| SkillSec-Eval, Badhe & Tiwari (2026) | Lifecycle-aware evaluation across 5 stages (n = 327 skills) | All 5 stages (Admission to Evolution) | Retrieval hijack, planner abuse & code exploits | Zero (offline lifecycle audit) |
| SecureAgentSkills, Li et al. (2026f) | Modular filesystem security architecture | Marketplace Governance | Supply Chain Risk | Low (SAST filter) |

Notes (verbatim from chunk): "Core Contribution: Primary defensive, auditing, or governance innovation. Defense Lifecycle Stage: Operational point of defense deployment (Pre-Admission Static Audit: auditing skills prior to registry upload or loading; Runtime Guardrail & Filtering: active monitoring and filtering during skill invocation; Multi-Agent Auditing: multi-agent collaborative triage; Marketplace Governance: platform-level filesystem and provenance standards). Target Threat Defended: Primary offensive vector mitigated. Serving Latency Overhead: Computational latency introduced during runtime agent execution."
