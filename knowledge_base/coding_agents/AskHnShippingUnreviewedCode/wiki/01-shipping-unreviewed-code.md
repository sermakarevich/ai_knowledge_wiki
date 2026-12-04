[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shipping code you haven't reviewed
**In one sentence:** HN respondents mostly reject shipping AI-generated code without human review, arguing confidence comes only from hands-on practice, test coverage plus monitoring, and an MVP-then-harden workflow rather than blind trust in agent pipelines.
## Key points
- The original question asks how to trust a workflow where one team of agents writes code, another reviews/tests it, and it ships without human verification, including in languages the operator does not know.
- Skeptics answer flatly "You don't," calling claims of 10–30k+ lines shipped per day and engineer-years built in under a month exaggerated, especially for anything beyond low-risk products.
- One path to confidence proposed is practice: vibe-code small projects and experiment with instruction structures to learn agent behavior firsthand.
- Test and monitoring guardrails are cited as the far-end mechanism, exemplified by Facebook-style A/B tests and alarms that trigger when a change alters something serious.
- A 4-person startup describes differentiating by priority: AI rapidly builds demo MVPs off master, then the team manually reviews, refactors or rewrites, checks data shape, tests hot paths, and enforces domain separation before rebasing to master.
- Trust framing matters: one commenter treats AI as a tool not a peer, trusting peers only after alignment on requirements and direction, and does not see reaching confidence in fully unverified agent pipelines.
- Historical context is invoked that much software already shipped without much review long before AI, and outsourcing history shows unreviewed code either ships buggy or requires heavy management and hand-holding.
---
## The question
**Covers:** Post by fnimick (7 points, 12 comments)

| Item | Detail |
|---|---|
| Question | "How do you get confidence in a workflow where e.g. a team of agents does development, another team of agents does code review and testing, and then it is shipped without a human ever verifying the implementation?" |
| Claims questioned | Startup devs deploying "10-30k+ lines of code per day"; single dev building complete products that would "ordinarily take engineer-years in under a month" |
| Follow-up | "Are there public examples of 'good instruction' and an iteration process? I have tried and have not been very successful at getting Claude Code to generate correct code for medium sized projects or features." |

## Skepticism: "You don't"
**Covers:** mattmanser, 2rsf, LarryMade2, didgetmaster comments

- Verbatim (mattmanser): "You don't. Whoever's telling you those stories has a very long nose."
- Verbatim (2rsf): "100% agree with the 'you don't', but I wouldn't be surprised if young startups or highly stressed teams delivering low-risk products will do just that and deliver unreviewed code"
- Outsourcing analogy (LarryMade2): new coders "don't understand the repercussions of releasing buggy code or know much of long-term maintenance"; outsourced code "is either shipped buggy or takes a lot of management and hand-holding of the outsourced development teams to get everything right."
- Historical note (didgetmaster): "Sometimes it feels like there is an awful lot of software out there that shipped without much review. This was happening long before AI arrived on the scene." / "Hard to tell if anyone was 'comfortable' with that."

## Learning by doing
**Covers:** Sevii, Jeremy1026, mkranjec comments

- Verbatim (Sevii): "You get confidence in things by doing them. If you don't have experience doing something, you aren't going to be confident at it. Try vibe coding a few small projects. See how it works out. Try different ways of structuring your instructions to the 'agents'."
- Example given (Jeremy1026): Claude wrote a piano webapp at `https://webpiano.jcurcioconsulting.com`, with a write-up of prompts and per-step output at `https://jcurcioconsulting.com/posts/how-i-used-claude-code-t...`
- Training pointer (Sevii): "Anthropic has a short training course https://www.coursera.org/learn/claude-code-in-action. There isn't really a lot of best practices at this point because the technology has improved significantly in 2025."
- Caveat (mkranjec): "Heads up, this is a paid course."

## Trust and guardrails
**Covers:** binsquare, muzani comments

- Verbatim (binsquare): "The same way you learn to trust other dev's to do work." / "I see ai as a tool, not a peer. I trust a peer when we aligned on the requirements of the project and where we want to go." / "I personally don't see me getting there."
- Verbatim (muzani): "Likely a good deal of test coverage. At the far end of this is something like Facebook, which has everything monitored by A/B tests. If it breaks something that changes something serious, the alarm triggers. Move fast break things isn't a new way of doing things, so might as well pick up a framework that works."

## MVP-then-harden workflow
**Covers:** chaidhat (4-person startup, Bangkok) comment

- Practice: "ship only clean code on master"; use AI to "rapidly create an MVP" for client demos; if client is happy, "refine this MVP until we are happy with the code through manual review and refactoring, or we even rewrite it."
- Checks before merge: "make sure our data is shaped correctly, hot paths are tested and things are well separated by domain (Domain driven design)"; "DDD ensures us that if the code is shitty, only that part of the project is shitty"; "Only when the code is acceptable, we rebase to master."
- Team habit: "let engineers talk to clients so that they learn the most from them first hand and then let them dictate smaller tasks for AI to do —- they are more product managery than what a typical engr would be ten years ago."
- Verbatim tldr: "we aren't confident of the code we write quickly but we then take time to make sure we're confident before we merge to master"
