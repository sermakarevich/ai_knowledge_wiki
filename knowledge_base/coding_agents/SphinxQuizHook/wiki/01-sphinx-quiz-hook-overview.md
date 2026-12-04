[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Sphinx — A Hook That Quizzes You on Your AI's Code Before Shipping
**In one sentence:** Sphinx is a FOSS hook that plugs into an existing coding-agent workflow and throws up a questionnaire on every push to prod to check whether the developer understands the AI-generated code being shipped.
## Key points
- Sphinx is FOSS and plugs into existing coding-agent workflows, triggering a comprehension questionnaire on every push to prod.
- The Show HN post (sphinx-six-theta.vercel.app) earned 253 points and 89 comments, posted by critiquebrowser 12 days ago.
- The core motivation is understanding loss: clearly describing a goal and bashing the AI until it gets there costs energy but builds no reusable skill or connection to the code.
- Commenters propose moving the gate from "before pushing to prod" to "before requesting another human's time or attention," i.e. gating the submit-PR and update-PR buttons.
- The main objection is circumvention: a lazy user can copy-paste the quiz question back to the agent, have AI write screenshots and PR text, or remove the hook like a husky hook.
- The leading alternative practice is writing a quality PR description with separate Why / What / How sections, which forces understanding and can uncover hidden LLM decisions and bugs.
- Prior and parallel art includes a "Quiz me on the PR or the current branch" skill, PEAK (Proof of Effort And Knowledge) built 6 months ago with its own TUI and anti-cheat tech, and a visual PR-summary plus quiz tool kept optional.
- Skeptics cite Confirmation Fatigue and agents that will interact with Sphinx for the user, plus frustration at being questioned by a tool expected to work like magic.
---
## The Sphinx concept
**Covers:** Show HN header + post summary (lines 1–12)

| Field | Value from chunk |
|---|---|
| Title | Show HN: Sphinx – A hook that quizzes you on your AI's code before shipping |
| Link | sphinx-six-theta.vercel.app |
| Score | 253 points by critiquebrowser 12 days ago |
| Comments | 89 comments |
| License / integration | FOSS; plugs into existing coding agent workflow |
| Trigger | every time you push to prod |
| Mechanism | questionnaire that checks if you understand how the code you're pushing works |

Verbatim definition:

> "FOSS, Basically it plugs into your existing coding agent workflow and every time you push to prod it'll throw up a questionnaire that checks if you understand how the code you're pushing works."

## Why understanding is lost with AI coding
**Covers:** theParadox42, liendolucas, 0c3ca83, bootsmann, LelouBil threads (lines 15–93)

- theParadox4211 days ago: AI workflow is describing a goal clearly then bashing the AI until it gets there; that bashing takes energy yet yields no useful skills or better way, only more training data for BigAI corps with a slow return cycle; wants to learn/understand/grow while pursuing reckless efficiency.
- liendolucas: reason #1 to keep writing code by hand is never losing the connection between you and the code; linked HN item 50128468 (now flagged) about understanding.
- 0c3ca83: "Learning is the bottleneck for shipping code. Building the model in your head, feeling out the edge cases and system interactions, and understanding the intricacies. Typing out the code is a small part of the process." Corollary: LLM speedup comes mostly from reducing learning.
- bootsmann: if reprompting, you're losing; if the agent oneshots the task it's good, otherwise doing it yourself is faster.
- LelouBil / StilesCrisis / ceejayoz: harness use often feels like brute forcing; suggestion of /goal where Claude bashes itself is met with "Goal achieved!" / "OK, does it work?" / "No."
- piro0919: "I don't read the code Claude Code writes at all. And yes, it does cause problems. Recently, in a project that was supposed to use shadcn, it quietly stopped using it partway through."

## Gate placement: prod push vs. human attention
**Covers:** fwlr proposal and replies (lines 103–118)

- fwlr11 days ago: "It's a neat idea, i think it'll really take off if you change "before pushing to prod" to "before requesting another human's time or attention". If something like this was gatekeeping the "submit PR" and "update PR" buttons it would prevent a lot of waste."
- lecarore: "Nothing prevents a lazy person from copy-pasting the question to the agent so I'm not sure that it would be an effective gatekeeping mechanism."
- fwlr reply: "Using AI to skip the humanity check is a lot more explicitly anti-social than using ai to write the code; if they are going to be axiomatically lazy I would at least have them do it indefensibly."

## Circumvention and enforcement limits
**Covers:** dawnerd, elevation, fn-mote exchange (lines 121–151)

- dawnerd: despite rules requiring a human to put a screenshot into the PR and hand-write the PR, devs still have AI do it all and argue hand-writing a PR is too time-consuming; expects users would just ask their agent to remove the hook as they do with husky hooks.
- elevation: "What recourse do you have when employees do not perform the work you're paying them for?"
- dawnerd: they still deliver tasks, just not following guidelines; no internal discussion yet since everything moves fast.
- fn-mote: after management enforces rules, others comply more willingly; otherwise forget it and move on.
- Related skeptic jamienk11 days ago: "you push a bunch of slop (or is it deep, genius code?) but you have a kind of nagging suspicion that you should get to know it more familiarly, like back in the good old days a few months back when you sort of understood what was going on. I... don't... think this is going to work...? Remember Confirmation Fatigue? Soon we will have agents that interact with Sphinx for us."

## Alternative that forces understanding: PR descriptions
**Covers:** rDr4g0n and chacha-bong comments (lines 161–185)

- chacha-bong: "Lol I built this and immediately got frustrated with it and stopped using it. I think I don't like being questioned by someone who I expect to work like magic."
- rDr4g0n technique for similar benefit: write a quality PR description; compact, helpful descriptions require understanding; the process often reveals hidden decisions the LLM made and occasionally uncovers bugs.
- rDr4g0n's three sections:

| Section | Content per chunk |
|---|---|
| Why is this change being made? | A sentence or two about the problem/objective, plus link to tickets/docs if available |
| What does this change accomplish? | Observable changes/requirements; crucially avoids describing how; separates what from how |
| How does this change accomplish its goal? | "read the code," but provide a quick hand-drawn map before dumping the reviewer into the jungle; drawing a good map requires understanding the jungle and the new path |

- Principle stated: "the risk with LLMs (or any outsource) doing the work is the loss of understanding. this exercise encourages understanding."

## Prior art, variants, and related quotes
**Covers:** maximg68, Crowberry/troymc/rguignar, jeffreysmith, bluerooibos, lowkeyokay, sshah03/alyssassan (lines 199–287)

| Builder | Variant described in chunk |
|---|---|
| maximg68 | After noticing a drop in understanding of shipped code, built a similar skill ("Quiz me on the PR or the current branch"); looks at PR as a whole, not tied to a specific commit; positively surprised by the questions |
| jeffreysmith | Built PEAK (Proof of Effort And Knowledge) 6 months ago; has its own TUI; intended for semi-adversarial OSS/enterprise scenarios with anti-cheat tech including invalid questions; blog/YT at substack.com/@jeffksmithjr/p-195763168 |
| lowkeyokay | Made this as a skill last week; helpful especially when reviewing a 1500 LOC PR from a non-dev; keeps reviewer focused and structured; does not catch poor decisions like calling the wrong endpoint |
| sshah03 | Considered visual PR summary + quiz for an open-source app but kept it optional rather than a forced gate; volume becoming too high even for that |
| alyssassan (reply) | Useful distinction is understanding what a PR does versus knowing how to tell if it's wrong; quiz checks the first, review matters for the second; suggests identifying one assumption the change depends on plus a concrete way to test it |

- Quote thread: Crowberry asked about "You can outsource your thinking, but not your understanding. — Sun Tzu"; troymc attributes it to AI researcher Yacine Mahdid (@yacineMTB), circulated by Andrej Karpathy at Sequoia Capital's AI Ascent conference in April, with the older Euclid / King Ptolemy I Soter "no royal road to geometry" parallel; rguignar and jeffreysmith agree it is Karpathy, not Sun Tzu.
- Other reactions: pjmlp expects the answer would be to write code ourselves; gandhiandy69: "We went from micromanaging code to micromanaging tools and markdowns."; bluerooibos complains about Claude preferring cursive/italic font in landing-page hero sections; freshnode: "Have you ever heard the idiom "ambulance at the bottom of the cliff"?"

**Covers:** chunks/01-show-hn-sphinx-a-hook.md lines 1–287; plan.md slug 01-show-hn-sphinx-a-hook → 01-sphinx-quiz-hook-overview.md
