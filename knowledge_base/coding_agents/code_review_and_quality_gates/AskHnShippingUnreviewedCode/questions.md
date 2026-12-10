---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Ask HN: How do you get comfortable with shipping code you haven't reviewed? | Hacker News

### Q1. What fully agent-driven workflow does the original HN question ask about, and which velocity claims does it question?

> [!tip]- Answer
> > The question asks how to get confidence when one team of agents writes code, another team reviews and tests it, and it ships without any human verifying the implementation, even in languages the operator does not know. It questions startup claims of deploying 10–30k+ lines per day and of a single developer building engineer-years of product in under a month. The follow-up asks for public examples of good instructions and iteration because medium-sized Claude Code features have not worked reliably. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].

### Q2. Why do the skeptical commenters answer "You don't" to shipping unreviewed AI code?

> [!tip]- Answer
> > The skeptics treat high-velocity shipping stories as exaggerated, acceptable at most for young startups or highly stressed teams shipping low-risk products. They argue that code written without understanding of buggy-release consequences and long-term maintenance either ships buggy or demands heavy management and hand-holding, as outsourcing history showed. The historical note adds that much software shipped without much review long before AI, with no evidence anyone was comfortable with it. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].

### Q3. What learning-by-doing path do commenters propose for building confidence in agent coding?

> [!tip]- Answer
> > The proposed path is that confidence comes only from practice: vibe-code a few small projects and experiment with different ways of structuring instructions to agents. A concrete example is a Claude-built piano webapp with a write-up of prompts and per-step output, plus Anthropic's short Coursera course on Claude Code in action. The caveat is that best practices are still thin because the technology improved significantly during 2025, and the course is paid. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].

### Q4. What test-coverage and monitoring guardrails do commenters cite as the far-end safety mechanism?

> [!tip]- Answer
> > The cited mechanism is substantial test coverage combined with Facebook-style monitoring where everything is covered by A/B tests. When a change alters something serious, an alarm triggers so the team can react quickly. This reframes move-fast-break-things as an old practice that needs a proven monitoring framework rather than blind trust in agents. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].

### Q5. How does the tool-versus-peer trust framing explain reluctance to trust fully unverified pipelines?

> [!tip]- Answer
> > One commenter treats AI as a tool rather than a peer, trusting a human peer only after alignment on project requirements and direction. That same alignment-based trust does not transfer to a pipeline where agents write, review, test, and ship without human verification. The result is a personal conclusion that full comfort with unverified agent pipelines is not reachable. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].

### Q6. What is the 4-person startup's MVP-then-harden workflow before code reaches master?

> [!tip]- Answer
> > The team keeps master clean, uses AI to rapidly build an MVP for client demos, and only after client approval refines it through manual review and refactoring or even a rewrite. Before rebasing to master they check that data is shaped correctly, hot paths are tested, and code is separated by domain so that bad code is contained to one domain. Engineers also talk to clients firsthand and then dictate smaller AI tasks, acting more like product managers than traditional engineers. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].

### Q7. (Evaluation) A team wants to ship agent-written code in an unfamiliar language with no human review — should they ship directly or use the MVP-then-harden compromise?

> [!tip]- Answer
> > They should use the MVP-then-harden compromise rather than shipping directly without review. Direct shipping repeats the skeptics' failure mode of buggy releases without accountability, while the compromise keeps AI speed for demos and adds manual review, data-shape checks, hot-path tests, and domain separation before master. For unfamiliar languages this is the safer recommendation because monitoring alone cannot replace verification of correctness and maintainability. See [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]].
