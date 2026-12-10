> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill injection is not a universal performance booster
**In one sentence:** Skill injection is not a universal performance booster but a targeted intervention whose correctness gains are concentrated in 7 of 49 skills, whose token overhead is decoupled from correctness, and which can actively degrade performance through context interference.
## Key points
- Skill injection benefits are concentrated in a small subset: only 7 skills achieve ΔP > 0 (gains of +7.1% to +30.0%), while most skills show no correctness change.
- Token overhead is decoupled from correctness: among 24 skills with perfect pass rates in both conditions, the overhead ratio ρ ranges from −77.6% (python-resilience) to +450.8% (service-mesh-observability).
- Of those 24 perfect-score skills, 8 use fewer tokens with injection (ρ < −5%) — up to 77.6% savings for python-resilience and 56.4% for v3-performance-optimization — while the other 16 use more tokens (ρ > +5%).
- ρ and ΔP show no consistent correlation across all 49 skills: risk-metrics-calculation improves correctness (ΔP = +30.0%) while cutting tokens (ρ = −34.8%), while many ΔP = 0 skills sharply increase tokens.
- The ideal case is risk-metrics-calculation (ΔP = +30.0%, ρ = −34.8%), which improves correctness and reduces cost, versus tdd-workflow (+7.1% at +78.6% overhead, CE = 0.09), where checklist-style coverage improves correctness only at high token cost.
- Three skills exhibit negative ΔP — springboot-tdd (−10.0%), linkerd-patterns (−9.1%), and django-patterns (−9.1%) — showing that surplus holistic skill context can interfere with narrow tasks.
- In the linkerd-patterns case, Template 5 near-matches the task but anchors the agent on wrong values (v1beta1, proxyProtocol HTTP/1), triggering surface anchoring, hallucination of a nonexistent rules/metricsServers field, and concept bleed of an unrequested NetworkPolicy.
---
## Finding 2: Token overhead is decoupled from performance gains
**Covers:** finding that skill injection is not a universal win

> "Token overhead is decoupled from performance gains. Even when ∆P = 0, skills can still have a large impact on inference cost."

- Within the 24 skills that achieve perfect pass rates in both conditions, token overhead ratio ρ ranges from −77.6% (python-resilience) to +450.8% (service-mesh-observability).
- Injecting a skill changes the reasoning path without changing the final result: sometimes more efficient, sometimes lengthened with redundant exploration.
- 8 of the 24 use fewer tokens under injection (ρ < −5%), with savings reaching 77.6% for python-resilience and 56.4% for v3-performance-optimization, suggesting guidance toward a more direct solution path.
- The other 16 use more tokens (ρ > +5%), often by wide margins: service-mesh-observability at +450.8% and python-background-jobs at +236.8%.

| Skill | ρ (token overhead) | ΔP context |
|---|---|---|
| python-resilience | −77.6% | ΔP = 0 (perfect in both) |
| v3-performance-optimization | −56.4% | ΔP = 0 (perfect in both) |
| risk-metrics-calculation | −34.8% | ΔP = +30.0% |
| python-background-jobs | +236.8% | ΔP = 0 (perfect in both) |
| service-mesh-observability | +450.8% | ΔP = 0 (perfect in both) |

> "This decoupling implies that the mechanisms by which skills affect reasoning efficiency are largely independent of those that affect correctness."

## Finding 3: A small subset of skills delivers meaningful improvements
**Covers:** finding that skill injection is not a universal win

> "A small subset of skills delivers meaningful improvements. Seven skills achieve ∆P > 0, with gains ranging from +7.1% to +30.0%."

- Most effective: risk-metrics-calculation (ΔP = +30.0%, ρ = −34.8%), simultaneously improving correctness and reducing token cost.
- Least cost-efficient gain: tdd-workflow (+7.1% at +78.6% overhead, CE = 0.09).
- Mechanism for checklist-style skills like tdd-workflow: the skill "functions as a checklist. It forces the agent to attend to edge case deliverables that are often overlooked in the no-skill setting," improving coverage of required but easily missed steps at the cost of more verification and follow-through.

| Skill | ΔP | ρ | CE |
|---|---|---|---|
| risk-metrics-calculation | +30.0% | −34.8% | ideal (gain + savings) |
| tdd-workflow | +7.1% | +78.6% | 0.09 |

## Finding 4: Skills can actively degrade performance through context interference
**Covers:** finding that skill injection is not a universal win

> "Skills can actively degrade performance through context interference."

- Three skills with negative ΔP: springboot-tdd (−10.0%), linkerd-patterns (−9.1%), django-patterns (−9.1%).
- Structural risk: "the mismatch between the holistic scope of a skill and the focused requirements of individual tasks" — each skill is authored as a comprehensive domain reference (architecture, conventions, testing, error handling), so surplus context interferes when the task exercises only a narrow slice.
- Three interference mechanisms:
  1. Expanded decision space — rich patterns prompt deliberation over design choices the task does not warrant.
  2. Over-fitted solutions — production-grade templates steer the agent to rigidly follow examples rather than task requirements.
  3. Context-window competition — skill text displaces tokens for task description and codebase understanding.

### linkerd-patterns case (ΔP = −9.1%, Figure 5)
**Covers:** finding that skill injection is not a universal win

- Task: produce a Server CRD and a ServerAuthorization CRD enforcing mTLS identity verification for a gRPC service, restricted to the client's ServiceAccount identity.
- Skill packages seven templates covering the full Linkerd stack (installation, namespace injection, service profiles, traffic splitting, server authorization, HTTPRoute, multi-cluster setup); Template 5 shows exactly the two required CRDs but with different values: API version v1beta1 with proxyProtocol HTTP/1, plus multiple authorization modes (meshTLS and unauthenticated with CIDR ranges).
- Without skill: agent reasons from first principles — selects v1beta3 for Server, proxyProtocol gRPC, and standard client.meshTLS.serviceAccounts field.
- With skill: Template 5 anchors the agent and errors compound in three stages:
  1. Surface anchoring — copies v1beta1 and HTTP/1 verbatim; "The template's concrete values override the agent's own knowledge of the correct configuration."
  2. Hallucination — fabricates nonexistent `rules/metricsServers` field in ServerAuthorization while reconciling mixed authorization modes; "appears in no version of the Linkerd CRD."
  3. Concept bleed — appends unrequested NetworkPolicy resource, conflating Template 5's multiple modes (meshTLS identity, unauthenticated access, CIDR network rules) with the Kubernetes-native NetworkPolicy API.

> "This explains the seemingly paradoxical outcome: a skill containing objectively relevant content nonetheless degrades performance. The practical implication is that skill design should favor abstract guidance patterns over concrete, opinionated templates with hard-coded parameter values, as the latter risk anchoring the agent on specifics that may not transfer to the target task."

## Discussion snapshot
**Covers:** finding that skill injection is not a universal win

> "SWE-Skills-Bench is an ongoing effort toward systematically understanding how procedural skill injection affects LLM-based software engineering agents."

- The chunk closes by framing results as a snapshot of a larger evolving program, noting actionable insights that "skill utility is highly domain-specific and that context interference is a tangible risk," with the benchmark covering only a fraction of the design space.
