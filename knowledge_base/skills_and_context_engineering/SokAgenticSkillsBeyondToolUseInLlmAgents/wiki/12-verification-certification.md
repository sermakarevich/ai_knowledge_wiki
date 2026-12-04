> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Verification and Certification: Hashing, Skill-Native Auditing, and Evaluation
**In one sentence:** Traditional binary scanners miss tuple-level (C, π, T, R) skill attacks, so verification requires defense in depth — SHA-256 provenance checks plus skill-native three-layer auditing plus deterministic outcome-based evaluation, with curated skills raising SkillsBench pass rates by 16.2 pp.
## Key points
- Verification combines SHA-256 fingerprints, LLM-based behavioral analysis via Code Insight, and daily re-scans, matching §7.4 mechanisms of automated provenance checks, behavioral anomaly detection, and blocking known-bad versions by hash.
- OpenClaw noted VirusTotal scanning is "not a silver bullet," illustrated by 4 adversarial samples that VirusTotal marked as Benign in the Agent Skills Guard evaluation.
- Traditional scanners fail at tuple level S = (C, π, T, R): each component exposes a distinct attack surface (e.g., R via name squatting, misleading descriptions, inflated download counts) while conventional tools cover only a small subset.
- Skill-native auditing uses a three-layer architecture: rule engine / AST analysis on πcode and R, LLM semantic analysis on πNL and C, and 0–100 reputation scoring with bands above 80 as "safe" and below 30 as "malicious."
- In a controlled evaluation on 39 test cases including 4 VirusTotal-Benign adversarial samples, the skill-auditing tool reported no false positives on legitimate skills in that set.
- Auditing tools are implemented as agent skills (Pattern-2) installable in OpenClaw, so one skill can audit others, encoding governance checks within the (C, π, T, R) framework.
- Skill utility is evaluated on five dimensions — Correctness, Robustness, Efficiency, Generalization, Safety — via deterministic outcome-based harnesses, with SkillsBench (86 tasks, 11 domains, 7 configurations, 7,308 trajectories) showing curated skills raise average pass rate from 24.3% to 40.6% (+16.2 pp), ranging from +51.9 pp in healthcare to +4.5 pp in software engineering.
---
## SHA-256 fingerprints, Code Insight, and daily re-scans
Verification uses SHA-256 fingerprints, Code Insight (LLM-based behavioral analysis), and daily re-scans. This matches mechanisms in §7.4: automated provenance checks, behavioral anomaly detection, and blocking known-bad versions by hash. OpenClaw also noted that VirusTotal scanning is "not a silver bullet".
**Covers:** §7.4 tail — hashing / behavioral analysis / re-scans

## Why traditional scanners fail: tuple-level analysis
The limitations of traditional malware scanners become evident when viewed through the formal definition S = (C, π, T, R) introduced in §2.1. Each component of the tuple exposes a distinct attack surface, yet conventional security tools cover only a small subset of them:
- R (interface): The callable interface (skill name, description, and parameter schema) serves as the first point of contact. Name squatting, misleading descriptions, and inflated download counts can manipulate R and distort trust.
- The chunk notes adjacent runtime-evasion behaviors that do not trigger traditional antivirus heuristics: exiting prematurely to evade logging (exfiltrate-then-exit-cleanly), or failing to terminate to enable persistent background access.
**Covers:** §7 tuple-level attack-surface analysis

## Complementary skill auditing: three-layer architecture
Recognizing this gap, the community developed skill-native auditing tools operating at the tuple level rather than the binary level. Agent Skills Guard [71] and SkillGuard [72] exemplify a three-layer detection architecture mapped to the formalization:
| Layer | Audits | Mechanism |
|---|---|---|
| Rule engine / AST analysis | πcode and R | Pattern rules and Abstract Syntax Tree analysis flag risky constructs in the executable part of π (e.g., shell execution, eval(), reverse shells, credential access, destructive operations) and hardcoded secrets exposed via R's metadata; runs locally with low overhead, no per-call cost, covers broad patterns across multiple languages |
| LLM semantic analysis | πNL and C | LLM reviews natural-language part of π for hidden intent (prompt injection [73], social-engineering directives, instructions conflicting with stated purpose) and checks whether C's activation scope is appropriate; catches benign-looking NL instructions that steer the agent to exfiltrate data using otherwise legitimate tools |
| Reputation scoring | Aggregating across C, π, T, R | Signals combined into a 0-100 reputation score with threshold bands (e.g., above 80 as "safe" and below 30 as "malicious") |

Controlled evaluation reported by the authors: 39 test cases, including 4 adversarial samples that VirusTotal marked as Benign, and no false positives on legitimate skills in that set [71].
These tools are implemented as agent skills (Pattern-2) and can be installed directly in the OpenClaw environment, meaning an agent can use one skill to audit others, encoding governance checks within the (C, π, T, R) framework.
**Covers:** skill-native auditing — Agent Skills Guard / SkillGuard

## Defense in depth: ClawHavoc lesson
The ClawHavoc case demonstrates that skill marketplace governance requires defense in depth: binary scanning (VirusTotal) catches commodity malware targeting πcode, skill-native auditing catches NL-level attacks on πNL and C, and runtime behavioral monitoring is needed to detect attacks on T and context-dependent exploits that only manifest during execution. No single layer suffices; the tuple-level decomposition provides the conceptual framework for understanding which defenses cover which attack surfaces.
**Covers:** ClawHavoc governance conclusion

## Evaluating skills: dimensions and deterministic harnesses
Section 8 evaluates utility through a five-dimensional framework:
- Correctness: whether a skill achieves its intended outcome; ground-truth annotations or deterministic verifiers (unit tests for code; environment state comparison such as verifying form submission for web skills).
- Robustness: reliability under input variations, environment perturbations, and edge cases (e.g., handling legacy and updated UI layouts).
- Efficiency: resource cost — token consumption, wall-clock time, number of tool calls, API costs; inefficient sub-skills slow downstream workflows.
- Generalization: transfer to unseen tasks/domains requiring out-of-distribution evaluation; partial evidence from cross-website generalization in Mind2Web [61] and cross-application evaluation in OSWorld [62].
- Safety: avoiding harmful actions, respecting permission boundaries, handling failures gracefully; via adversarial testing, red-teaming, and runtime monitoring.

Section 8.2 advocates deterministic evaluation harnesses where success is measured automatically by checking environment state against expected outcomes. Design principle is outcome-based verification: rather than judging intermediate reasoning quality, check whether the intended outcome was achieved, aligning with skills as procedural modules valued for effects, not form.
**Covers:** §8–§8.2

## Benchmark-to-skill mapping and SkillsBench anchor
Table 7 maps major benchmarks to skill dimensions; no single benchmark covers all dimensions, so comprehensive evaluation requires combining multiple benchmarks.
| Benchmark | Environment | Correctness | Robustness | Efficiency | Generalization | Safety | Skill Scope Assessed |
|---|---|---|---|---|---|---|---|
| SkillsBench [32] | Multi | ✓ | ∼ | ✓ | ✓ |  | Skill utility, composition, domain |
| WebArena [1] | Web | ✓ | ∼ | ∼ |  |  | Web navigation, UI grounding |
| Mind2Web [61] | Web | ✓ |  |  |  | ✓ | Cross-site generalization |
| OSWorld [62] | Desktop | ✓ | ∼ |  |  | ✓ | Multi-application workflows |
| SWE-bench [63] | SWE | ✓ |  |  | ∼ | ∼ | Code understanding, patch generation |
| GAIA [74] | Multi | ✓ |  |  |  | ✓ | General assistant capability |
| AgentBench [75] | Multi | ✓ | ∼ | ∼ |  | ✓ | Cross-environment performance |
| AndroidWorld [76] | Mobile | ✓ | ∼ |  |  |  | Mobile interaction skills |

SkillsBench [32] provides the most direct evidence for curated-skill value, with the caveat that quantitative findings derive primarily from a single, non-peer-reviewed benchmark needing independent replication. Design: 86 tasks across 11 domains (healthcare, manufacturing, cybersecurity, natural science, energy, finance, office work, media, robotics, mathematics, software engineering) using 7 agent-model configurations over 7,308 trajectories; each task assessed under no skills, curated skills, and self-generated skills with deterministic verifiers. Result: curated skills raise average pass rate by 16.2 percentage points (from 24.3% to 40.6%); effect varies by domain — healthcare +51.9 pp, manufacturing +41.9 pp, cybersecurity +23.2 pp, software engineering only +4.5 pp.
**Covers:** §8.3–§8.4 including Table 7 and SkillsBench
