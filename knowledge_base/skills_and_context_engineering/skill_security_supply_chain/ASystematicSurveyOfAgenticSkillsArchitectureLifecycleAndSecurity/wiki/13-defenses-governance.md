> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Defenses and Governance Across Three Coordinated Layers
**In one sentence:** Defensive strategies operate across three coordinated architectural layers — pre-admission static auditing, dynamic runtime guardrails, and collaborative governance with lifecycle defense suites.
## Key points
- Pre-admission static auditing inspects AST structures and data flows offline with zero latency overhead to block malicious packages before registry admission.
- SemiA (Wen et al., 2026) synthesizes constraint-guided Datalog rules to prove safety invariants before registry admission.
- SkillFortify (Bhardwaj) implements SAT-based dependency resolution with capability sandboxing proofs, with strong detection performance and high classification precision.
- SkillClone (Zhu et al., 2026) deploys multi-modal clone detection across 196,000 skills to catch copycat packages that propagate unpatched vulnerabilities and address IP theft and unauthorized repackaging.
- Dynamic runtime guardrails are needed because dynamic evasion and self-extracting loaders such as CloakDetonate (Ji et al., 2026) bypass static filters, so monitors actively inspect execution flows.
- RouteGuard (Xiao et al., 2026) tracks internal LLM activation signals to detect prompt injection during skill loading, while STARS (Zhang et al., 2026a) runs request-conditioned dynamic invocation audits to verify tool arguments conform to user intent.
- Collaborative governance uses Skill-Probe (Guo et al., 2026) multi-agent red-teaming societies to test combinatorial skill interactions before runtime, and SecureAgentSkills (Li et al., 2026f) for granular filesystem ACLs plus cryptographic signature verification.
- SkillSec-Eval (Badhe & Tiwari, 2026) evaluates 327 enterprise skills across 15 domains, showing hybrid structural-semantic validation substantially reduces malicious admission and blocks unauthorized tool invocations, while traditional string-based taint tracking suffers implicit information loss in LLM internal context.
---
## 1. Pre-Admission Static Auditing (Zero Latency Overhead)
**Covers:** defensive strategies across coordinated safety and governance layers — layer 1

To prevent malicious packages from entering registries, static vetting tools inspect AST structures and data flows offline:

| System | Mechanism | Purpose / Result |
|---|---|---|
| SemiA (Wen et al., 2026) | Constraint-guided Datalog rules | Prove safety invariants before registry admission |
| SkillFortify (Bhardwaj) | SAT-based dependency resolution with capability sandboxing proofs | Strong detection performance and high classification precision |
| SkillClone (Zhu et al., 2026) | Multi-modal clone detection across 196,000 skills | Address IP theft and unauthorized repackaging; identify copycat packages propagating unpatched vulnerabilities |

> "To prevent malicious packages from entering registries, static vetting tools inspect AST structures and data flows offline."

## 2. Dynamic Runtime Guardrails and Interceptors
**Covers:** defensive strategies across coordinated safety and governance layers — layer 2

Because dynamic evasion and self-extracting loaders bypass static filters, runtime monitors actively inspect execution flows:

| System | Mechanism | Purpose |
|---|---|---|
| CloakDetonate (Ji et al., 2026) | Self-extracting loaders / dynamic evasion (threat example) | Motivates runtime monitoring beyond static filters |
| RouteGuard (Xiao et al., 2026) | Tracks internal LLM activation signals | Detect prompt injection attempts during skill loading |
| STARS (Zhang et al., 2026a) | Request-conditioned dynamic invocation audits | Verify that tool arguments conform to user intent |

> "Because dynamic evasion and self-extracting loaders (CloakDetonate (Ji et al., 2026)) bypass static filters, runtime monitors actively inspect execution flows."

## 3. Collaborative Governance and Lifecycle Defense Suites
**Covers:** defensive strategies across coordinated safety and governance layers — layer 3

To mitigate multi-skill composition risks and platform/lifecycle risks:

| System | Mechanism | Scope |
|---|---|---|
| Skill-Probe (Guo et al., 2026) | Multi-agent red-teaming societies | Test combinatorial skill interactions before runtime execution |
| SecureAgentSkills (Li et al., 2026f) | Granular filesystem access control lists and cryptographic signature verification | Platform-level defense |
| SkillSec-Eval (Badhe & Tiwari, 2026) | Hybrid structural-semantic validation; evaluates 327 enterprise skills across 15 domains | Full procedural lifecycle; substantially reduces malicious admission and blocks unauthorized tool invocations |

> "Across the full procedural lifecycle, SkillSec-Eval (Badhe & Tiwari, 2026) evaluates 327 enterprise skills across 15 domains, proving that hybrid structural-semantic validation substantially reduces malicious admission and blocks unauthorized tool invocations, while exposing that traditional string-based taint tracking suffers from implicit information loss in LLM internal context."
