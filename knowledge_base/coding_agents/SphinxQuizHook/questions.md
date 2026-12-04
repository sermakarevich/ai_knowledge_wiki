---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Show HN: Sphinx – A hook that quizzes you on your AI's code before shipping | Hacker News

### Q1. What is Sphinx and when does it quiz the developer?

> [!tip]- Answer
> > Sphinx is a FOSS hook that plugs into an existing coding-agent workflow and throws up a comprehension questionnaire on every push to prod. The Show HN post at sphinx-six-theta.vercel.app earned 253 points and 89 comments for this push-to-prod understanding check. Its core motivation is understanding loss: describing a goal and bashing the agent until it passes costs energy but builds no reusable skill or connection to the code. See [[wiki/01-sphinx-quiz-hook-overview|Sphinx — A Hook That Quizzes You on Your AI's Code Before Shipping]].

### Q2. Why does AI-assisted coding lose understanding, and which rival writing practice restores it?

> [!tip]- Answer
> > The thread argues learning is the bottleneck for shipping: building the mental model, edge cases, and system interactions matters while typing is the small part, so LLM speedup comes mostly from reducing learning. Reprompt-bashing and brute-force harness use therefore ship code the author never connected to, as in the shadcn project that quietly dropped the library. The rival practice is a quality PR description with Why, What, and How sections, where drawing a hand-drawn map of the change forces understanding and often reveals hidden LLM decisions and bugs. See [[wiki/01-sphinx-quiz-hook-overview|Sphinx — A Hook That Quizzes You on Your AI's Code Before Shipping]].

### Q3. How can Sphinx be circumvented, and where do commenters propose moving the gate?

> [!tip]- Answer
> > The main objection is circumvention: a lazy user can copy-paste the quiz question back to the agent, have AI write screenshots and PR text despite hand-write rules, remove the hook like a husky hook, or soon have agents interact with Sphinx directly amid Confirmation Fatigue. fwlr therefore proposes moving the gate from before pushing to prod to before requesting another human's time or attention, gatekeeping the submit-PR and update-PR buttons to prevent waste. fwlr concedes the copy-paste hole but argues using AI to skip the humanity check is explicitly anti-social and indefensible compared with using AI to write code. See [[wiki/01-sphinx-quiz-hook-overview|Sphinx — A Hook That Quizzes You on Your AI's Code Before Shipping]].

### Q4. What is the optional-versus-mandatory debate and the who-is-it-for objection?

> [!tip]- Answer
> > The opening thesis says keeping Sphinx optional lets uncertain developers reach for it as a self-check instead of turning it into another mandatory checkbox as PR volume grows. Skeptics ask who it serves: hypfer splits LLM use into code-you-care-about that is already read into a mental model versus code-you-don't-care-about that sorta fits and is never read, so the hook asks things known or things uncared about. altmanaltman and compounding-err conclude carers will not use it to understand and non-carers will treat it as unwanted friction, while mikepurvis says it is meant to impose on colleagues who treat all code like the second bucket. See [[wiki/02-optional-vs-mandatory-quiz-gates|Optional vs mandatory quiz gates]].

### Q5. Why do supporters defend intentional friction for juniors and high-volume teams, and how do OSS maintainers respond?

> [!tip]- Answer
> > Supporters cite nkmnz's doubling math that half of developers have less than 3 years of experience and most did not study CS, casting the quiz as the new warning voice that once told people never to copy StackOverflow code they did not understand. Team anecdotes add AI token leaderboards plus mandates to use AI for every step, copy-pasting Jira into prompts, and ticket-dump-and-ship behavior that sailorganymede's vibecheck.dev slows by blocking merges at PR level. OSS maintainers push back: jeffreysmith reports asking a bunch who all hated anything they feared was vibed because of the avalanche of code, preferring to refuse engagement given bigger problems. See [[wiki/02-optional-vs-mandatory-quiz-gates|Optional vs mandatory quiz gates]].

### Q6. What are the person-versus-diff, AI-checking-AI, and quiz-design limits of Sphinx-style quizzes?

> [!tip]- Answer
> > princejain756 distinguishes axes: the quiz tests the person, not the diff, so leftover debug prints, assertions weakened to match the bug, nonexistent-package imports, and a stdin read breaking on non-blocking pipes pass comprehension while living in the diff, requiring both checks. jan_m_savage and hatch_q add AI-checking-AI recursion: a mostly-AI-written quiz checking possibly-other-AI code still takes work and can hallucinate, unless all layers hallucinate the same thing, in which case the requirements were wrong. Design limits sharpen this: reddmachine warns MCQ invites guessing without understanding and says the check should fire before code is written, zapkyeskrill notes no AI-generated-answer detection yet beyond no-copy-paste plus visualisation, and bodash positions pre-code planning plus humantodo.dev during coding plus Sphinx after code alongside normal review. See [[wiki/03-ai-code-quality-and-understanding|AI Code Quality and Understanding Loss]].

### Q7. (Evaluation) Should a team make Sphinx a mandatory push-to-prod gate and drop diff review?

> [!tip]- Answer
> > No, it should keep Sphinx optional and well-designed rather than a mandatory prod gate replacing review. The thread shows circumvention is trivial, MCQ guessing and hallucinated checks pass through, and quizzes test the person while diff-level defects and deadline-driven speed culture pass untouched. The defensible setup places friction where human attention is spent with PR submit and update gates, combines Why/What/How descriptions, planning, review, and testing, and reserves mandatory PR-level blocking like vibecheck.dev for ticket-dump cultures while juniors use it as a self-check. See [[wiki/03-ai-code-quality-and-understanding|AI Code Quality and Understanding Loss]].
