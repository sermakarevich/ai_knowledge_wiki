> [[index|Wiki]] | [[summary|Summary]]
# Ask HN: How do you get comfortable with shipping code you haven't reviewed? | Hacker News — Digest
## 1. [[wiki/01-shipping-unreviewed-code|Shipping code you haven't reviewed]]
**In one sentence:** HN respondents mostly reject shipping AI-generated code without human review, arguing confidence comes only from hands-on practice, test coverage plus monitoring, and an MVP-then-harden workflow rather than blind trust in agent pipelines.
- The original question asks how to trust a workflow where one team of agents writes code, another reviews/tests it, and it ships without human verification, including in languages the operator does not know.
- Skeptics answer flatly "You don't," calling claims of 10–30k+ lines shipped per day and engineer-years built in under a month exaggerated, especially for anything beyond low-risk products.
- One path to confidence proposed is practice: vibe-code small projects and experiment with instruction structures to learn agent behavior firsthand.
- Test and monitoring guardrails are cited as the far-end mechanism, exemplified by Facebook-style A/B tests and alarms that trigger when a change alters something serious.
- A 4-person startup describes differentiating by priority: AI rapidly builds demo MVPs off master, then the team manually reviews, refactors or rewrites, checks data shape, tests hot paths, and enforces domain separation before rebasing to master.
- Trust framing matters: one commenter treats AI as a tool not a peer, trusting peers only after alignment on requirements and direction, and does not see reaching confidence in fully unverified agent pipelines.
- Historical context is invoked that much software already shipped without much review long before AI, and outsourcing history shows unreviewed code either ships buggy or requires heavy management and hand-holding.
## The argument in five moves
1. The thread opens with a direct question about trusting a fully agent-driven pipeline that ships without human verification, even in unknown languages.
2. The dominant answer is flat skepticism — "You don't" — dismissing high-velocity shipping claims as exaggerated outside low-risk products.
3. The first constructive path offered is learning by doing: vibe-code small projects and experiment with instruction structures to build firsthand confidence.
4. The second path is guardrails and trust framing: test coverage plus Facebook-style monitoring and alarms, while treating AI as a tool rather than an aligned peer.
5. The thread closes on a concrete MVP-then-harden compromise: generate demos fast off master, then manually review, refactor or rewrite, and enforce domain separation before merging.
