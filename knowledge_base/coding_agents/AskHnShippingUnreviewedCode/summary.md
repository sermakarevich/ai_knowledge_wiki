# Ask HN: How do you get comfortable with shipping code you haven't reviewed? | Hacker News

**Article:** [Ask HN: How do you get comfortable with shipping code you haven't reviewed?](https://news.ycombinator.com/item?id=46275376) — Hacker News

## Human Readable TL;DR

Most people in the discussion say you should not ship code that no person has ever looked at. They say trust only comes from trying small projects yourself, adding careful tests and safety checks, and cleaning up rushed work before it becomes permanent. One small team says they use AI to build quick demos fast, but they always review and fix the code by hand before treating it as finished.

## TL;DR

The thread asks how to gain confidence in a fully agent-driven pipeline where one set of agents writes code and another reviews and tests it with no human verification, including in unfamiliar languages, against a backdrop of claims about 10–30k lines shipped per day and engineer-years of work done in under a month. The dominant response is skeptical rejection, holding that such confidence is unwarranted and that the productivity stories are exaggerated except possibly for low-risk products. Contributors instead point to hands-on experimentation, test coverage and production monitoring in the style of large-scale A/B testing, and a sharp separation between disposable AI-built MVPs and hardened code that is manually reviewed, refactored, and domain-isolated before merging to master.

---

## Problem & Motivation

The original post by fnimick asks how to get confidence in a workflow in which a team of agents does development while another team of agents does code review and testing, after which the result ships without a human ever verifying the implementation, even in languages the operator does not know. The motivation is the gap between ambitious claims circulating about startup developers deploying tens of thousands of lines per day and solo developers building products that would ordinarily take engineer-years in under a month, and the author's own experience of limited success getting Claude Code to generate correct code for medium-sized projects or features. The question therefore seeks both a basis for trust in unverified pipelines and public examples of good instructions and iteration processes that would make such workflows reliable.

## Main Original Ideas

1. **Flat rejection of blind trust:** Several commenters argue that comfort with fully unreviewed agent output is not achievable and should not be sought, dismissing the most extreme velocity claims as implausible and warning that outsourcing history and existing unreviewed software already show the outcome is either buggy releases or heavy management and hand-holding.

2. **Confidence through direct practice:** Another strand holds that confidence only comes from doing the work yourself at small scale, vibe-coding small projects and deliberately varying how instructions to agents are structured in order to learn firsthand how agents behave, where they fail, and what supervision they need.

3. **Trust as alignment plus guardrails:** Contributors reframe the issue as one of tool versus peer trust, arguing that human peers are trusted only after alignment on requirements and direction, which current agent pipelines lack, so any safety must come from external guardrails such as thorough test coverage and continuous production monitoring with alarms and controlled rollouts.

4. **MVP-then-harden separation:** A four-person startup describes keeping master clean by using AI to rapidly create throwaway MVPs for client demos off master, then only after client approval manually reviewing, refactoring or rewriting the code, checking data shapes, testing hot paths, and enforcing domain-driven separation so that poor-quality sections remain contained before rebasing to master.

## Key Findings

The discussion converges on skepticism rather than endorsement, with the most supported position being that no one is or should be comfortable shipping code that no human has reviewed, and that young or stressed teams shipping low-risk products are the only plausible exception. Hands-on experience is presented as the only credible teacher, supported by a concrete example of a Claude-built piano webapp with published prompts and per-step output and by a pointer to a short Anthropic training course, though with the caveat that best practices remain immature and some materials are paid. Monitoring-heavy organizations are cited as the far end of what makes rapid shipping tolerable, where broad instrumentation and A/B testing catch serious regressions quickly, but this is framed as an established move-fast model rather than a new solution to verification. The startup workflow reinforces the finding that speed gains are real for demos and early exploration, yet confidence before merge still requires manual review, domain isolation, and engineers staying close to clients and breaking work into small AI-sized tasks.

## Suggestions & Future Directions

Contributors implicitly suggest starting small and learning empirically rather than adopting full agent-to-agent pipelines immediately, experimenting with instruction design and observing failure modes across small projects. They suggest investing in test coverage, monitoring, alarms, and staged rollout frameworks as prerequisites for any increase in automation, borrowing from existing large-scale practices rather than treating agents as inherently trustworthy. For teams, the suggested direction is to preserve a clean main branch and a deliberate hardening phase with manual review, refactoring, data-shape checks, hot-path tests, and domain separation, while reshaping engineering roles toward product discovery and task decomposition for AI execution. The open request that remains unanswered is for more shared public examples of effective instructions and iteration loops that reliably produce correct code for medium-sized features.

## Authors & Institutions

The source is a Hacker News Ask HN discussion started by fnimick, with comments from mattmanser, 2rsf, LarryMade2, didgetmaster, Sevii, Jeremy1026, mkranjec, binsquare, muzani, and chaidhat, who describes a four-person startup in Bangkok. Referenced institutions and artifacts include Hacker News itself, Facebook as an example of monitoring-driven deployment, Anthropic and Coursera for a Claude Code training course, and Jeremy1026's piano webapp and accompanying write-up as a practical case study.
