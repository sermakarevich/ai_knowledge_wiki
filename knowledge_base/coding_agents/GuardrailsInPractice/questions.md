---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Guardrails in Practice

### Q1. Why is AI-assisted Java code hard to review, maintain, and trust without guardrails?

> [!tip]- Answer
> > Different agents and versions write code differently, each tool has its own idea of good code, and small prompt changes alter output, so style, bugs, and architecture vary unpredictably. Nothing holds the output accountable for consistency, correctness, or layering unless standards are defined once and enforced automatically. The result is production code that is hard to review, maintain, and trust regardless of whether a human or an agent wrote it. See [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]].

### Q2. What is a guardrail, and what are its two complementary layers?

> [!tip]- Answer
> > A guardrail makes the right thing easy and the wrong thing fail loudly, automatically on every run. The Context layer tells the agent the rules up front through AGENTS.md, conventions, and examples, while the Enforcement layer catches what slips through via static analysis, hooks, CI, and runtime checks. In short, context reduces mistakes and enforcement guarantees they never merge. See [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]].

### Q3. How does AGENTS.md discovery work, and where do broad rules versus exceptions belong?

> [!tip]- Answer
> > AGENTS.md is a plain-Markdown, agent-agnostic contract kept at the workspace root as the single source of truth that other assistant docs inherit from. Rules merge top-down with nearest-wins overrides, so the project root is read first, then module files like src/main/AGENTS.md, then the most specific directory file governing the target source. Broad rules therefore belong at the root and exceptions close to the code they govern. See [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]].

### Q4. What does each tool in the Java guardrail trio enforce, and how does ArchUnit check rules without running the app?

> [!tip]- Answer
> > Checkstyle enforces style, naming, formatting, and line length via checkstyle.xml; SpotBugs catches bytecode-level bug patterns like null dereferences, resource leaks, bad casts, overflow, and concurrency hazards; and ArchUnit enforces layering, cycles, forbidden APIs, and conventions via ArchitectureTest rules. All three run inside one blocking gate, so no green build means no merge. ArchUnit works by pure static analysis on compiled .class files with a what().that().should() DSL, reporting failures with fully qualified name, line, and reason without any Spring context or running app. See [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]].

### Q5. How does the agent feedback loop work, and how do the Makefile and Git hooks shift it left?

> [!tip]- Answer
> > The agent reads AGENTS.md, generates code, runs mvn verify covering Checkstyle, SpotBugs, ArchUnit, and tests, then receives violations plus the report and AGENTS.md as the prompt for the next fix iteration until green. Only passing code advances to human functional review, since tool output drives each correction cycle. The Makefile plus version-controlled .githooks/ shift this loop onto the laptop with a pre-push verify gate and one discoverable command vocabulary, so CI becomes the last line of defense rather than the first. See [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]].

### Q6. Which Kubernetes guardrails extend enforcement to runtime, and how do you debug fast when one trips?

> [!tip]- Answer
> > Static analysis stops bad code while the cluster stops bad behavior through liveness, readiness, and startup probes, resource requests and limits, manifest validation, and admission policies that reject non-compliant workloads. The shared philosophy matches ArchUnit: encode the rule once and fail loudly when it breaks. When a guardrail trips, read events first with describe, logs, exec, port-forward, and debug commands, since CrashLoopBackOff, OOMKilled, and ImagePullBackOff each point at a different fix. See [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]].

### Q7. (Evaluation) A team wants to roll these guardrails out to every repo at once instead of the proposed one-repo trial — what should you recommend?

> [!tip]- Answer
> > Recommend the one-repo, one-week trial first: drop an AGENTS.md at the root, add Checkstyle plus SpotBugs plus one ArchUnit rule to mvn verify, and wire .githooks/ through the Makefile. That small scope proves the generate-to-verify loop and hook wiring cheaply before wider rollout, since each layer catches what the previous one missed. Keep the closing posture of welcoming questions and discussion while the pilot hardens the standard. See [[wiki/02-thank-you|Thank you]].
