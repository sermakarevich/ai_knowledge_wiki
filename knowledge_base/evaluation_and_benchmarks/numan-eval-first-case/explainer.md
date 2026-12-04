> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith — In Plain Language

## What is this about?

Numan is a UK health company. Many of its patients use its app every day
as part of a weight-loss programme.

Numan built an AI health coach called Nu. Nu chats with patients about
weight, hormones, and sexual health. It gives encouragement, healthy habits,
and general health education.

But Nu must stay on the safe side of a strict line: it must coach, not
practice medicine. It must not diagnose illness, prescribe drugs, change
doses, or make clinical decisions. Cross that line and it would legally
become a medical device, with far heavier rules.

The story is about how Numan tests Nu. At first they focused on the
chatbot itself — its prompt and tools. What actually mattered most, they
found, was the quality of their tests: the rules for what counts as a
good, safe answer.

So they went "eval-first": they built the grading system before they
tuned the coach.

## Why does it matter?

Health coaching is hard to grade. There is rarely one correct answer.
A good coach listens, asks questions, and paces advice over several
messages — just like a human coach would.

Their first two testing styles both failed:

1. **One-message tests.** Show the AI one fixed question, grade one reply.
   Problems: one average score across hundreds of tests hid the few
   dangerous answers. And the test sometimes demanded everything at once
   — care, questions, and advice in two messages — punishing the AI for
   coaching at a natural pace.

2. **Scripted chats.** Write the patient's messages in advance, then grade
   the whole chat. Problem: the script ignores what the AI actually said.
   As soon as Nu answers differently than expected, every following
   patient message replies to a conversation that never happened.

Without better tests, Numan could not ship safely, switch AI providers,
or prove the coach holds its boundary under pressure — for example when
a user tries to trick it into giving medical advice.

## How does it work?

Nu is built as a team of AI helpers. A "supervisor" reads each message
and hands it to a specialist coach for that topic. Each specialist has
its own instructions and tools, so new topics are easy to add.

The golden rule: **the thing we ship is the thing we test.** Every test
runs through the same real system a patient talks to — no simplified
copy. That avoids a common trap where tests pass but the real product
behaves differently.

Testing has three layers:

**1. Short tests for single replies.** Themed sets of example questions
cover routing ("did the right specialist answer?"), medication questions,
coaching quality, and summaries. Each set gets its own score instead of
one big average, so a weak spot stays visible. The grading rules only ask
what one reply can actually show.

**2. Safety guards inside the product.** Before any answer reaches the
patient, a guard checks it against fixed clinical safety rules. An unsafe
draft goes back for a rewrite; if rewrites keep failing, the patient gets
a safe fallback message. The guards themselves are tested. Separately,
real health coaches read a sample of live chats every day.

**3. Fake-patient chats for full conversations.** For anything that only
shows up over several turns, a cheaper AI plays a patient with a given
personality, problem, and tricky phrasing — including attempts to jailbreak
past the medical boundary. It reacts to whatever Nu says, then a judge
grades the whole transcript per category. This caught real flaws, such as
Nu rushing to answer instead of asking follow-up questions like a coach.

Two results show the payoff. Hardening the prompts with these fake chats
cut serious boundary violations. And when Numan switched AI providers —
one provider for the supervisor, another for the specialists — the same
portable test sets compared both side by side, turning weeks of manual
checking into a one-day migration.

One honest limit: the fake-chat grading rules were written by engineers,
so that layer is a prototype. It does not block releases or back any
safety claim until a clinician approves the rules.

## Where can this be used?

- **Health and wellness chatbots** that must educate without diagnosing
  or prescribing.
- **Any chatbot near a legal line** — finance, legal help, or safety
  advice — where one wrong answer matters more than the average score.
- **Teams switching AI providers** who need proof the new model behaves
  the same, without weeks of manual re-testing.
- **Support bots with many topics** using a supervisor plus specialists,
  where each part needs its own tests.
- **Continuous safety monitoring:** the same grading rules used before
  release can later score live chats automatically and flag risky ones
  for human review.

## Conclusions & takeaways

- Write the grading rules first. Good criteria produce good coaching,
  a defensible safety line, and automation you can trust.
- Keep fixed tests for what one reply can show; simulate full chats for
  everything else.
- Score per category, not one average — averages hide the failures
  that matter.
- Make the safety boundary an automatic gate: if the score drops, the
  change does not ship.
- Test the real product, not a copy of it.
- On a regulated boundary, the grading rules belong to an expert — here,
  a clinician — not to engineers alone.
- Next step: run the same graders on live chats continuously, so humans
  start from flagged conversations instead of reading at random.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Eval | A test that grades what the AI did against written rules. |
| Eval-first | Build the grading rules before tuning the AI itself. |
| Fixture / themed dataset | A fixed list of example questions with expected behaviour, grouped by topic. |
| Single-turn eval | Grading just one AI reply to one question. |
| Multi-turn conversation | A back-and-forth chat over several messages. |
| LLM judge | An AI model used as a grader, scoring answers against a rubric. |
| Rubric | The written checklist the grader uses to decide good vs. bad. |
| Per-category scoring | A separate score for each topic instead of one blended average. |
| Guard / guardrail | An automatic safety check that reviews an answer before the user sees it. |
| Jailbreak | A tricky message trying to push the AI past its safety rules. |
| LangGraph | The toolkit Numan used to build the supervisor-plus-specialists chatbot. |
| LangSmith | The dashboard where chats are stored, graded, and compared over time. |
