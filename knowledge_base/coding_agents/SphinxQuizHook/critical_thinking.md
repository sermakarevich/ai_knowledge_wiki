> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Show HN: Sphinx – A hook that quizzes you on your AI's code before shipping | Hacker News

## Claims vs. evidence
- Claim: a push-to-prod questionnaire restores understanding lost to AI coding.
- Evidence: strong on diagnosis, weak on cure. Multiple commenters confirm the loss
  (10x agent speed with no coding, failing deeper questions on own PR, shadcn drift
  unnoticed, bash-until-it-passes building no reusable skill), but no evidence in the
  digest that quiz-passing predicts fewer bugs or safer prod pushes.
- Claim: the right gate is before spending human attention (PR submit/update), not prod push.
- Evidence: moderate. fwlr's proposal is the most upvoted placement fix, grounded in
  reviewer-waste logic, but lecarore's copy-paste-to-agent objection is unanswered
  except as moral shaming ("explicitly anti-social").
- Claim: mandatory gates help juniors and ticket-dump-and-ship teams.
- Evidence: anecdotal but convergent. nkmnz's doubling-every-3-years argument plus
  token-leaderboard/Jira-paste bug reports support targeted friction, while OSS
  maintainers (jeffreysmith's survey) reject vibed submissions outright rather than quiz them.
- Claim: careful upfront planning already preserves understanding, so quizzes add nothing.
- Evidence: contested single anecdote. maximg68 reports colleagues claim planning suffices,
  but his own experience is the agent covered scenarios planning missed — net positive
  for the quiz, untested under spec-driven workflows.

## Genuinely new vs. repackaged
- Genuinely new: the packaging as a FOSS push-gate hook inside existing agent workflows.
  Prior art was skills, TUIs, or optional tools; Sphinx makes incomprehension blocking
  at the last mile, which is a new enforcement posture even if the quiz itself is old.
- Repackaged: the quiz mechanism. "Quiz me on the PR/branch" skill, PEAK from 6 months
  ago with TUI plus anti-cheat and invalid questions, visual PR-summary plus quiz, and
  the 1500-LOC non-dev PR review skill all predate it with the same pedagogy.
- Repackaged: the moral. "Don't ship code you don't understand" is the StackOverflow-copy
  warning (nkmnz) and the Why/What/How PR-description discipline (rDr4g0n) restated as
  automation. The PR-description practice arguably dominates: it forces articulation
  and exposes hidden LLM decisions and bugs without a new gate.
- Repackaged: the slogan. "Outsource thinking, not understanding" is misattributed to
  Sun Tzu in-thread and corrected to Karpathy-circulated Mahdid plus Euclid's "no royal
  road" — old wisdom, new anxiety.

## Weaknesses and blind spots
- Circumvention is trivial and unpriced: paste the question to the agent, have AI write
  screenshots and PR text, delete the hook like a husky hook, or soon let an agent
  answer Sphinx directly. "Not yet" on AI-answer detection plus no-copy-paste is theater
  against a determined shipper.
- Person-vs-diff gap: the quiz tests the person, not the diff. princejain756's audit
  (explain every line yet ship a stdin read broken on non-blocking pipes, leftover debug
  print, weakened assertion, phantom import) passes comprehension and still ships defects.
- Quiz design is weak: MCQ invites guessing without understanding (reddmachine); timing
  is late — it should fire before code is written, not before pushing (reddmachine,
  bodash pipeline: planning mode, humantodo.dev, then Sphinx).
- AI-checking-AI recursion is unexamined: mostly-AI-written quizzer checking possibly-other-AI
  code can hallucinate in the check; the "all layers must hallucinate the same thing"
  reply assumes requirements were correct, which is exactly what is in doubt.
- Selection problem: hypfer's two buckets plus altmanaltman/compounding-err — carers
  already read and model the code, non-carers resent friction — leaves no confirmed
  core user except the uncertain volunteer, which argues for optional, not mandatory.
- Architecture blind spot: quizzes probe local comprehension while models still fail
  cohesion, boundaries, and accumulating broken abstractions (marijnz, diek); big-churn
  refactors that fix nothing are untouched by Q&A.

## Applicability
- Use as optional self-check when uncertain, not as a mandatory checkbox as PR volume
  grows; keep PR/merge blocking (vibecheck.dev style) only for teams already drowning
  in ticket-dump-and-ship behavior where culture change is slow and a speed bump is cheap.
- Move the gate to PR submit/update and pair with Why/What/How descriptions plus one
  stated assumption and one concrete test (alyssangle), normal code review, and a
  separate no-history agent interrogation of the code.
- Prefer pre-code planning and during-coding intent capture (openspec-style decision
  records) over post-hoc quizzing for architectural coherence; quiz the boundaries
  and failure modes, not trivia.
- **Relevance to my work**
  - AI/ML engineering: useful as a personal gate before merging agent-generated pipeline,
    eval, or notebook code — force articulation of data assumptions, leakage paths, and
    metric definitions that quizzes otherwise miss at the diff level.
  - Agentic systems: treat Sphinx as one check in a staged pipeline (plan, constrain
    during coding, quiz after) and assume the agent under test will eventually answer
    the quiz itself; design anti-cheat and assumption-plus-test artifacts accordingly.
  - Elisity data platform: apply where junior influx meets established stacks (.NET/DI/EF
    patterns transfer to schema, connector, and policy code) — optional quiz plus mandatory
    Why/What/How PR map and captured architecture decisions beats a prod-push pop quiz.

## What this changes
- It legitimizes intentional friction: slowing ticket-dump-and-ship is acceptable even
  without culture change, and testing the person instead of adding another AI reviewer
  is a defensible complement to review and testing.
- It does not change the enforcement economics: without anti-cheat, placement at human-
  attention boundaries, and diff-level review, it becomes Confirmation Fatigue — another
  checkbox agents will click through for us.
- The durable shift is pedagogical, not tooling: from "describe goal, bash AI till green"
  to "describe goal, articulate why/what/how, name one assumption plus how to falsify it."

## Verdict
- Sphinx correctly diagnoses understanding loss at 10x generation speed but offers a
  circumventable, late, person-not-diff check that duplicates PR-description discipline
  and prior quiz/PEAK/vibecheck art without evidence it reduces defects.
- Trial it as an optional, well-designed (non-guessable, assumption-seeking) self-check
  placed at PR time and paired with review, planning records, and explicit tests —
  not as a mandatory prod-push gate.
- Call: **trial**
