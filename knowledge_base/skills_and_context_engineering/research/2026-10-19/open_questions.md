# Open Questions — skills_and_context_engineering (2026-10-19)

Focus: Do agent skills (reusable SKILL.md-style instruction files for coding and task agents) measurably improve agent outcomes, and under which loading mode: always injected, header-in-prompt with body loaded on demand, or zero-footprint discoverable instructions? Also: what is known about the quality, testing and security of shared/marketplace skills (ClawHub, SkillsMP, awesome-skills repos), and about agents' ability to decide when to load an instruction. For engineers who run coding agents and the leads who decide whether to adopt shared skills.

Each question lists its sub-topic and why it matters for the focus. No answers are given here; this file seeds the next run.

## 01-skill-effect-benchmarks

1. Which loading mode — always injected, header-in-prompt with body loaded on demand, or zero-footprint discoverable instructions — yields the best outcome-per-token on the same coding tasks, and how does the winner change with task type?
   - Sub-topic: 01-skill-effect-benchmarks
   - Why it matters: The focus asks engineers which loading mode to adopt; without a head-to-head comparison on identical tasks, leads cannot choose between always-on convenience and on-demand economy.

2. How can an engineering team detect in advance that a specific skill will hurt (not just fail to help) on their own repos, models, and harness before rolling it out?
   - Sub-topic: 01-skill-effect-benchmarks
   - Why it matters: Repeatable negative deltas mean adopting a shared skill can regress outcomes; leads need a pre-rollout tripwire, not a post-hoc average.

3. Does a skill's measured gain persist across model upgrades and harness changes, or must every skill be re-validated when the backend changes?
   - Sub-topic: 01-skill-effect-benchmarks
   - Why it matters: If value is model–harness-conditional rather than a property of the skill, an adoption decision made today may silently expire on the next model release.

4. How quickly do skills decay as target repos, APIs, and toolchains evolve, and what maintenance cadence keeps them net-positive?
   - Sub-topic: 01-skill-effect-benchmarks
   - Why it matters: Engineers deciding between in-house skills and marketplace skills need the lifetime cost, not just the day-one benchmark lift.

5. What is the marginal value of one more skill in a multi-skill stack — when does adding skills compose, and when does it interfere?
   - Sub-topic: 01-skill-effect-benchmarks
   - Why it matters: Real deployments load several skills at once; per-skill benchmarks alone cannot tell a lead whether a stack helps or cannibalises itself.

## 02-skill-loading-and-discovery

6. What decision rule should an agent or harness use to choose when to load a skill body — and how accurate is agent self-judgment about "I need this skill now" versus explicit retrieval or routing?
   - Sub-topic: 02-skill-loading-and-discovery
   - Why it matters: The focus asks about agents' ability to decide when to load an instruction; without measuring that judgment, on-demand loading modes rest on an untested assumption.

7. Once a skill is loaded, what makes agents actually comply with its procedures instead of partially following or ignoring them?
   - Sub-topic: 02-skill-loading-and-discovery
   - Why it matters: Triggering without compliance wastes context and can leave outcomes worse than no skill; engineers need to know whether to invest in loading or in follow-through.

8. At what library size does each loading mode break, and what is the cheapest routing setup that preserves recall at 100, 1,000, and 10,000+ skills?
   - Sub-topic: 02-skill-loading-and-discovery
   - Why it matters: Leads sizing a shared-skill rollout need scaling thresholds and cost curves, not single-scale snapshots, to pick always-injected vs. header-only vs. discoverable designs.

9. How can body-dependent routing work without paying the full body-in-context cost or leaking proprietary procedure text into every prompt?
   - Sub-topic: 02-skill-loading-and-discovery
   - Why it matters: If bodies carry the decisive signal but are expensive or sensitive to expose, engineers need a routing method that uses body signal while keeping the prompt lean and private.

10. What standard routing diagnostics (beyond task pass rate) should teams track to catch silent skill omission in production?
    - Sub-topic: 02-skill-loading-and-discovery
    - Why it matters: Because agents fail by omission yet succeed by workaround, pass rates alone hide routing failure; operators need agreed recall/trigger/exposure metrics to know skills are even being used.

## 03-skill-sharing-security-and-provenance

11. What testing and quality signals actually exist for shared/marketplace skills (ClawHub, SkillsMP, awesome-skills repos), and which signals predict that a skill will help rather than harm?
    - Sub-topic: 03-skill-sharing-security-and-provenance
    - Why it matters: Adoption decisions hinge on quality evidence; without knowing what share of listings is tested, benchmarked, or reviewed, leads cannot separate vetted skills from unvetted text.

12. Do the proposed marketplace defenses — tiered trust, signed provenance, gated admission, sandboxed staging, runtime least-privilege — work end-to-end at registry scale, and at what latency and accuracy cost?
    - Sub-topic: 03-skill-sharing-security-and-provenance
    - Why it matters: Proposals alone cannot justify trust; engineers and leads need validated cost and effectiveness numbers before relying on shared skills in production repos.

13. What least-privilege and isolation controls do real coding-agent harnesses actually enforce for third-party skills today (file, tool, network, approval scope)?
    - Sub-topic: 03-skill-sharing-security-and-provenance
    - Why it matters: The focus asks whether shared skills are safe to adopt; a concrete per-harness enforcement map is what lets a team set policy instead of assuming sandboxing exists.

14. What real-world harm have malicious or flawed shared skills already caused (beyond vulnerability counts), and which publisher or distribution practices concentrate that risk?
    - Sub-topic: 03-skill-sharing-security-and-provenance
    - Why it matters: Counts of vulnerable skills do not tell a lead the expected loss; incident, publisher-concentration, and exposure evidence is needed to price the risk of marketplace adoption.

15. How should teams handle provenance, versioning, and licensing of shared skills — pinning, SBOM, revocation — when a skill updates upstream?
    - Sub-topic: 03-skill-sharing-security-and-provenance
    - Why it matters: Reusable skills are a supply chain; without pinning and revocation practice, a trusted skill can silently change behavior or license terms under a deployed agent.
