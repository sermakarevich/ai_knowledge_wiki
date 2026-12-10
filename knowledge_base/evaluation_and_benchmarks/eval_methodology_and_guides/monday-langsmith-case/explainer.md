> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# monday Service + LangSmith: Building a Code-First Evaluation Strategy from Day 1 — In Plain Language

## What is this about?

This is a story about how the monday Service team tests its AI support agents before users run into problems.

monday Service is a platform that uses AI agents to answer employee questions — for example in IT, HR, or Legal. The agent reads the company's own help articles and uses tools to solve tickets, like fixing a login problem or a VPN issue.

The agent is built with LangGraph and works in a ReAct style: it thinks step by step, takes an action, looks at the result, then decides what to do next.

The team made one big decision early: testing (called "evaluation") would be a "Day 0 requirement", not something added at the end. In other words, they built the tests at the same time as they built the agent.

Their testing system has two layers:

1. Offline tests — "the safety net". These run before release, on a fixed set of example tickets.
2. Online tests — "the monitor". These run after release, on real live conversations.

And both layers are managed as code: the tests live in the same code repository as the product, with version control and automatic deployment.

## Why does it matter?

AI agents are powerful because they act on their own. But that freedom is also risky.

Each step of the agent depends on the step before it. So one small mistake — a slightly unclear instruction, or one wrong tool call — can snowball into a completely wrong answer. The team calls this cascade risk.

Without early testing, problems are found by users. That means wrong answers, made-up facts, leaked internal details, or refused help where help was needed.

Early, automatic testing fixes this in four ways:

- It catches breakages fast. A small wording change that breaks VPN answers is caught in minutes, not days.
- It keeps shipping speed high. The team cut test time from 162 seconds to about 18 seconds — 8.7 times faster — so developers actually run the tests.
- It watches real life, not just lab examples. Lab tests use old, cleaned-up tickets. Real users are messy and unpredictable, so live monitoring is needed too.
- It treats quality as engineering, not opinion. When a test is code, anyone can review it, improve it, and track how it changed over time.

## How does it work?

Think of it like a driving school plus a dashboard camera.

The driving school is the offline layer. The dashboard camera is the online layer.

**Step 1: Start small with real examples.**

The team collected about 30 real, cleaned-up IT tickets they had already solved: password and login problems, VPN and connection problems, and computer problems like updates or slow devices.

For each ticket they ran two kinds of checks:

- Simple yes/no checks: Did the agent run without crashing? Did the answer have the right shape? Was the conversation saved? Were the right tools called?
- One smart check: an off-the-shelf AI judge (OpenEvals Correctness) compared the agent's answer to the known correct answer.

The point was not perfection. It was to have a working starting point.

**Step 2: Add sharper checks over time.**

Once the basic tests worked, the team added tests for tricky behavior:

- Grounding: does every fact come from the help articles, with no invented details?
- Conflicts: if two articles disagree (for example by region or date), does the agent ask for clarification or pick the newest rule?
- Safety rules: does the agent refuse when it should, and never reveal internal tool names or instructions?
- Timing: does it look up help articles at a sensible moment, not too early and not after it already answered?
- Order: do safety checks run before the final answer, not after?

For these they used ready-made LangSmith checks plus OpenEvals and AgentEvals judges that can look at the whole path the agent took, not just the final text.

**Step 3: Make the tests fast.**

At first the tests ran one after another and were too slow. Developers skipped them or ran fewer of them.

The fix used the Vitest test tool plus LangSmith. Each test run is saved in LangSmith as a separate experiment, so the team can open it and see exactly where the agent went wrong.

Speed came from two tricks at once:

- Split the work across CPU cores: each test file handles one slice of the ticket set.
- Overlap the waiting time: since AI checks spend a lot of time waiting for answers, many checks are fired off at the same time.

Result for 20 tickets on a laptop: 162 seconds down to 18.6 seconds.

**Step 4: Watch real conversations.**

Lab tests are frozen snapshots. They cannot predict every real user. So the team added online evaluation on live conversation logs.

Here success means the whole conversation, not one message. Did the user actually get help? Was the tone good? Was the issue resolved?

LangSmith's multi-turn judge reads the full thread with a custom instruction and gives scores for things like satisfaction, tone, and goal resolution. A quiet-period timer decides when a chat is "finished" and ready to score, and only a sample of chats is scored to control cost.

**Step 5: Store the judges as code and deploy them automatically.**

The judges started as settings clicked in a web page. The team moved them into the code repository as TypeScript objects — for example a `conversation-analysis` judge that extracts signals like "was this resolved automatically?" or "was a human needed?".

Because judges are now code, the team can review them like normal code, improve the wording with AI coding tools, and even test the judges themselves before they touch live traffic.

A custom `yarn eval deploy` command runs when code is merged. It does three things: upload the latest instructions, update or create the live rules to match the code, and delete old rules that are no longer in the code. The code repository stays the single source of truth.

## Where can this be used?

This pattern fits any team that ships an AI helper for support or service work:

- IT help desks answering login, network, or device questions from company articles.
- HR assistants answering questions about leave, benefits, or policies that change by region or date.
- Legal or finance assistants where wrong or invented answers are costly.
- Any multi-step agent that calls tools, where one wrong step can spoil the whole task.
- Any team that wants fast developer feedback (seconds, not hours) and live quality tracking (resolution rates, user satisfaction, tone).

You do not need to start big. The monday lesson is: start with ~30 solved examples, one correctness judge, and a few pass/fail checks — then grow.

## Conclusions & takeaways

- Test from day zero, not at the end. Build the tests alongside the agent.
- Use two layers: a safety net before release and a monitor after release.
- Start small and real: a few dozen solved tickets beat a perfect plan on paper.
- Judge the journey, not just the last message — especially the order of lookups and safety checks.
- Make speed a feature: if tests take minutes instead of seconds, people will skip them.
- Keep tests as version-controlled code with automatic deploy and cleanup, so quality work looks like normal software work.
- The next step the team sees is "evaluations as infrastructure": shared, reusable test building blocks, like roads and pipes that every team can use.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Evaluation (eval) | An automatic test that grades what the AI did. |
| ReAct agent | An AI that loops: think, act, look at the result, repeat. |
| LangGraph / LangSmith | Tools for building AI agents (LangGraph) and for tracking and grading them (LangSmith). |
| Golden dataset | A small set of solved examples used as the answer key. |
| LLM-as-a-judge | Using one AI to grade another AI's answer against the answer key. |
| Grounding / citations | Every fact in the answer can be traced back to the given help articles. |
| Guardrails | Safety rules, e.g. when to refuse and what secrets to never reveal. |
| Trajectory | The full path the agent took: all thoughts, tool calls, and messages. |
| Multi-turn evaluation | Grading the whole conversation from start to finish, not one message alone. |
| Evaluations as Code | Storing test rules and judge instructions as files in the code repository. |
