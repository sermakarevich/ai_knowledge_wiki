> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Keeping AI-assisted Java code consistent, safe, and shippable
**In one sentence:** Define standards once in AGENTS.md, let Checkstyle / SpotBugs / ArchUnit plus Makefile, Git hooks, CI and Kubernetes runtime guardrails enforce them automatically, and loop agents through generate → verify → fix → re-verify so AI-assisted Java stays consistent, safe, and shippable.
## Key points
- AI agents are powerful but unpredictable: different agents/versions write differently, each tool has its own idea of good code, small prompt changes alter output, with no accountability for style, bugs, or architecture.
- Guardrails work in two complementary layers — Context tells the agent the rules up front via AGENTS.md, Enforcement catches what slips through via static analysis, hooks, CI, and runtime.
- AGENTS.md is the agent-agnostic plain-Markdown single source of truth at the workspace root, merged top-down with nearest-wins overrides for module- and directory-specific rules.
- The Java enforcement trio runs in one command (`mvn verify` or `make coverage`): Checkstyle for style/naming/formatting, SpotBugs for bytecode bug patterns, ArchUnit for layering/cycles/forbidden APIs — if any gate fails the build stops, no green build → no merge.
- ArchUnit is pure static analysis on compiled `.class` files with no Spring context or running app, using a `what().that(predicate).should(condition)` DSL and reporting failures with FQN + line + reason.
- The agent feedback loop is generate → `mvn verify` (Checkstyle · SpotBugs · ArchUnit · tests) → violations fed back with report + AGENTS.md for fixes → re-run until green, then human functional review.
- Defense in depth shifts left and extends to runtime: Makefile + version-controlled `.githooks/` + pre-push `verify`, blocking CI, then Kubernetes probes, resource limits, manifest validation and admission policies, debugged via events/logs/exec/debug and tightened with Telepresence/mirrord.
---
## Agenda
Verbatim tagline:

> Define standards once. Let machines enforce them. Debug with confidence.

Agenda items from source:
- 🚨 The problem — AI agents are powerful but unpredictable
- 🧠 What "guardrails" actually means (two layers)
- 📄 Layer 1 — Context: AGENTS.md as the source of truth
- 🔍 Layer 2 — Enforcement: Checkstyle · SpotBugs · ArchUnit
- ⚙️ How ArchUnit works under the hood
- 🔁 The agent feedback loop — generate → verify → fix → re-verify
- 🪝 Local guardrails — Makefile + Git hooks
- ☸️ Runtime guardrails & debugging on Kubernetes
- 🔁 Defense in depth — putting it together
- ✅ Takeaways

**Covers:** Agenda
## 🚨 The problem — inconsistency
- AI coding agents are powerful, but unpredictable.
- 🔄 Different agents (and versions) write code differently
- 📝 Each tool has its own idea of "good code"
- ⚠️ A small prompt change → a different output
- 🧹 No accountability for style, bugs, or architecture
- Result verbatim: "production code that is hard to review, maintain, and trust — whether it was written by a human or an agent."

**Covers:** The Problem: Inconsistency
## 🧠 What is a guardrail?
Verbatim definition:

> A guardrail makes the right thing easy and the wrong thing fail loudly — automatically, every time.

Two complementary layers:

| Layer | Goal | Mechanism |
|---|---|---|
| Context | Tell the agent the rules up front | AGENTS.md, conventions, examples |
| Enforcement | Catch what slips through | Static analysis, hooks, CI, runtime |

Verbatim: "Context reduces mistakes. Enforcement guarantees they never merge."

**Covers:** What is a "guardrail"?
## 📄 Layer 1 — Context engineering
Verbatim principle:

> "Curate what the AI sees so it has to guess less."

- Brief the agent like a new teammate on day one
- Give it rules + constraints + concrete examples
- Better context → fewer surprises, less rework
- Key insight verbatim: "AGENTS.md is the agent-agnostic place to write this down once — readable by humans and by any AI tool."
- Link given: https://agents.md/

**Covers:** Layer 1 — Context Engineering
## What the AI actually sees
The context window, top to bottom, verbatim order:
1. System instructions → vendor/tool base behavior
2. Custom instructions → your AGENTS.md, team conventions
3. Conversation history → prompts, replies, corrections
4. Implicit context → open files, selection, git diff
5. Explicit references → #file, pasted snippets
6. Tool outputs → build / test / lint feedback

Verbatim control rule: "You control the middle layers and the tool outputs." / "You don't control model reasoning or perfectly repeatable output — so make the controllable parts strong."

**Covers:** What the AI actually sees
## AGENTS.md — structure and discovery
- A plain Markdown contract that lives in the repo.
- Section noted: `## Plugins  # Checkstyle / SpotBugs / ArchUnit configs`
- Keep it at the workspace root — the single source of truth that CLAUDE.md and other assistant docs inherit from.
- Discovery, nearest wins:
  - `project-root/AGENTS.md ← 1. read first (global rules)`
  - `src/main/AGENTS.md ← 2. read next (module rules)`
  - `java/com/app/service/AGENTS.md ← 3. read last (most specific — overrides parent)` for `UserService.java`
- Rules merge top-down; the nearest AGENTS.md wins on conflict.
- Put broad rules at the root, exceptions close to the code.

**Covers:** AGENTS.md — structure; AGENTS.md — discovery: nearest wins
## 🔍 Layer 2 — Why static analysis?
- Verbatim: "AGENTS.md defines the standards. Static tools enforce them."
- Gap if you stop at documentation:
  - 📋 Standards live only in prose — easy to ignore
  - 🤖 Agents (and humans) miss subtle requirements
  - 🐌 Manual review is slow and subjective
  - 🚨 Violations quietly slip into commits
- Fix verbatim: "automated, measurable, blocking checks — so review can focus on functional logic, not brace placement."

**Covers:** Layer 2 — Why static analysis?
## The Java guardrail trio
| Tool | Catches | Config |
|---|---|---|
| Checkstyle | style, naming, formatting, line length | checkstyle.xml |
| SpotBugs | NPEs, resource leaks, bad casts, overflow, concurrency | spotbugs-exclude.xml |
| ArchUnit | layering, cycles, forbidden APIs, conventions | *ArchitectureTest.java |

- All three run inside one command: `mvn verify  # or: make coverage`
- Verbatim gate: "If any gate fails, the build stops. No green build → no merge."

**Covers:** The Java guardrail trio
## 🎨 Checkstyle — style is not a debate
- Without it: inconsistent naming, random indentation, unreadable diffs.
- With it:
  - ✅ Naming conventions validated mechanically
  - ✅ Indentation, whitespace, line length enforced
  - ✅ Pairs with a formatter (Spotless / google-java-format)
  - ✅ `make format` auto-fixes most violations
- Verbatim: "Style stops being a code-review opinion and becomes a build result."

**Covers:** Checkstyle
## 🐛 SpotBugs — bug patterns before runtime
- Bytecode-level analysis that catches what compiles but breaks:
  - ✅ Potential null pointer dereferences
  - ✅ Resource leaks — unclosed streams / connections
  - ✅ Type-cast & equals/hashCode mistakes
  - ✅ Integer overflow / underflow
  - ✅ Common concurrency hazards
- Verbatim: ""It compiles" ≠ "it's correct." SpotBugs closes part of that gap for free."

**Covers:** SpotBugs
## 🏛️ ArchUnit — architecture as a test
- Without it: circular deps, layering violations, business logic in the wrong layer, the same anti-pattern copy-pasted everywhere.
- With it — architecture rules become JUnit tests:
  - ✅ Layer separation (controller → service → repository)
  - ✅ No circular dependencies between packages
  - ✅ Controlled access between modules
  - ✅ Ban specific anti-patterns and APIs
  - ✅ The architecture is documented in executable code

**Covers:** ArchUnit — architecture as a test
## ⚙️ How ArchUnit works
1. Pipeline verbatim: bytecode analysis engine + fluent assertion DSL; pure static analysis on compiled `.class` files — no Spring context, no running app.
2. Steps:
  - `.class files ↓ 1. Import — ClassFileImporter builds a graph of JavaClass / JavaMethod / JavaField ↓ 2. Evaluate — fluent DSL walks that object graph ↓ 3. Condition — each match checked by an ArchCondition ↓ 4. Report — failures listed with FQN + line + reason`
3. Verbatim capability: "Because it reads bytecode directly, it can see annotations, inheritance, field types, and even method-call relationships without executing code."
4. Three-part DSL — `what().that(predicate).should(condition)`:
```java
@AnalyzeClasses(packages ="com.example",
                importOptions = ImportOption.DoNotIncludeTests.class)
class ArchitectureTest {
@ArchTest static final ArchRule noFieldInjection = noFields().should().beAnnotatedWith(Autowired.class)
                .because("use constructor injection");
}
```

| ✅ Can check | ❌ Cannot check |
|---|---|
| annotations, inheritance, interfaces | runtime behavior / return values |
| method-call & package dependencies | dynamic-proxy behavior |
| field types, method signatures | application.yml config |
| custom bytecode patterns | reflection targets |

**Covers:** How ArchUnit works (1/2); How ArchUnit works (2/2)
## ArchUnit — conventions as rules
Common "ArchUnit red flags" — CI fails if present (verbatim snippets):
```java
noFields().should().beAnnotatedWith(Autowired.class);    // no field injection
noClasses().should().callConstructor(ObjectMapper.class); // reuse shared bean
noClasses().should().callConstructor(RestTemplate.class); // use RestClient
noClasses().should().accessClassesThat()
           .haveFullyQualifiedName("java.lang.System");   // no System.out
classes().that().areAnnotatedWith(RestController.class)
         .should().haveSimpleNameEndingWith("Controller");
```
- Verbatim: "The team agreement and the build check are the same artifact."
- Custom `ArchCondition<T>` / `DescribedPredicate<T>` handle anything bespoke.

**Covers:** ArchUnit — conventions as rules
## 🔁 The agent feedback loop
Flow verbatim:
- Coding Agent (any tool) reads AGENTS.md, writes → generates code → `mvn verify` / Checkstyle · SpotBugs · ArchUnit · tests → violations vs all pass → feedback to agent (report + AGENTS.md) vs ready for human functional review → agent fixes -> re-runs verify -> loops until green.
- Verbatim: "The tool output is the prompt for the next iteration."

**Covers:** The agent feedback loop
## 🪝 Shift left — local guardrails + Makefile
- Verbatim: "CI is the last line of defense, not the first. Catch violations before they leave the laptop, using Git hooks wired through a Makefile."
- Self-installing — the first make sets it up (verbatim Makefile snippet): `_HOOKS_PATH :=$(shell git config --get core.hooksPath 2>/dev/null)` / `ifneq($(_HOOKS_PATH),.githooks)` / `_ :=$(shell test -d .git && git config core.hooksPath .githooks && chmod +x .githooks/* 2>/dev/null)` / `endif`
- Hooks live in `.githooks/` (version-controlled), not the un-tracked `.git/hooks/`. Everyone gets the same gates with zero setup.
- Pre-push noted as the heavier gate before sharing: `mvn -q spotbugs:check` / `mvn -q verify # integration tests + coverage + ArchUnit`
- Escape hatch for emergencies: `git push --no-verify`.
- Makefile as developer interface — one vocabulary for humans and agents — AGENTS.md points here (verbatim): `make build # mvn clean package -DskipTests` / `make test # unit tests` / `make coverage # mvn verify + jacoco report` / `make format # spotless:apply (auto-fix style)` / `make spotbugs # spotbugs:check` / `make liquibase/check # fresh container → update → validate → teardown`
- Verbatim: "Discoverable, repeatable commands beat tribal knowledge — and an agent can read the Makefile to learn how to build and test the repo itself."

**Covers:** Shift left — local guardrails; The Makefile as the developer interface
## ☸️ Guardrails at runtime — Kubernetes
- Static analysis stops bad code. The cluster stops bad behavior:
  - Liveness / readiness / startup probes — don't route traffic to a pod that isn't ready; restart one that's stuck
  - Resource requests & limits — cap blast radius; avoid noisy-neighbor & OOM cascades
  - Manifest validation — kubeconform / schema checks in CI
  - Admission policies — OPA/Gatekeeper or Kyverno reject non-compliant workloads at the door
- Verbatim: "Same philosophy as ArchUnit: encode the rule once, fail loudly when it's broken."

Toolbox verbatim (investigate fast when a guardrail trips):
```sh
kubectl get pods -o wide                 # status, restarts, node
kubectl describe pod <pod>               # events: OOMKilled, ImagePullBackOff…
kubectl logs <pod> -c <container> -f     # stream logs
kubectl logs <pod> --previous            # logs from the crashed container
kubectl exec -it <pod> -- sh             # shell inside a running pod
kubectl port-forward <pod> 8080:8080     # hit the service locally
kubectl debug <pod> --image=busybox --target=<container>  # ephemeral container for distroless images
```
- Verbatim: "Read the events first — CrashLoopBackOff, OOMKilled, and ImagePullBackOff each point at a different fix."
- Tightening the inner loop: don't rebuild-push-redeploy by hand on every change; Telepresence / mirrord — run the service locally while it's wired into the live cluster: real dependencies, instant reload, your debugger attached — no image build per change.
- Verbatim: "Faster feedback at every layer — IDE, build, hook, CI, cluster — is the whole point of guardrails."

**Covers:** Guardrails at runtime — Kubernetes; Debugging on Kubernetes — the toolbox; Tightening the inner loop
## 🔁 Defense in depth + ✅ Takeaways
Defense-in-depth chain verbatim:
- IDE / Agent AGENTS.md curate context (Layer 1) → git commit pre-commit + commit-msg format, compile, unit test, message → git push pre-push: spotbugs + verify (IT) + spec-check → CI Checkstyle · SpotBugs · ArchUnit · test · JaCoCo (blocking) → Kubernetes probes · limits · admission policies runtime → Incident kubectl events / logs / debug observe
- Verbatim: "Each layer is cheap, fails fast, and catches what the previous one missed."

Takeaways verbatim:
- Write the rules down once — AGENTS.md is agent-agnostic and human-readable
- Make machines enforce them — Checkstyle + SpotBugs + ArchUnit turn standards into a build result
- ArchUnit = architecture as a test — bytecode analysis, no runtime needed
- Shift left — Makefile + Git hooks catch violations before CI
- Guardrails extend to runtime — k8s probes, limits, and policies; know your debug toolbox
- The agent gets faster, the standard stays — prompts are fragile, standards are forever

**Covers:** Defense in depth; Takeaways
