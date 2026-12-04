> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# How to Evaluate Multi-Agent Systems with Promptfoo — In Plain Language

## What is this about?

Imagine a small company where one manager hands work to four specialists. The manager collects their reports and decides what to do. Now imagine all of them are AI agents.

How do you know the company does a good job? Reading the manager's final message is not enough.

The article shows a way to test such a team. Its example is a five-agent "Mars Mission Control" simulation:

- a Mission Director (the manager);
- Life Support;
- Power & Thermal;
- Weather & Navigation;
- Risk Review.

The tools are:

- **Promptfoo:** runs the tests, records the results and shows them in a web viewer.
- **Codex:** an AI helper that reads the code, writes the recording and replay code, and helps trace failures.

The people on the team still decide what "success" means.

## Why does it matter?

A good-looking final answer can hide real problems:

- The manager may follow a specialist's wrong advice.
- A specialist may reason well but from incomplete facts.
- Agents that are each fine alone may repeat work, drop a handoff, or say "done" too early.

A reader comment in the article describes this exactly. Every agent passed when tested alone, yet the final answer was wrong because of what was passed between them.

Scores can also lie:

- The same saved answers went from **43 to 99 passes out of 135** after the grading was fixed. The AI had not improved. The measurement had changed.
- An answer can be correct but break a rule, such as using too many tool calls. A single overall score hides that.

## How does it work?

**The basic unit is an "episode".** An episode is the whole story of one task: decisions, tool calls, evidence returned, and the final answer or result. You grade the whole episode, not just the last message.

**Step 1: Map the work and write a success contract.**
- Follow one typical task from request to outcome.
- Write what success means for each agent and for the whole system.
- List the limits: permissions, deadlines, tool budgets, required evidence.
- Include at least one plausible answer that should fail. It shows unclear rules quickly.
- The product owner reviews the contract.

**Step 2: Test at three scopes.**

| Scope | What you test | What it finds |
|---|---|---|
| Single agent | One role, controlled input | Reasoning and tool use mistakes |
| Handoff | One agent's output fed to the next | Lost or conflicting information |
| Whole workflow | The real team from the user request | Routing, recovery, final outcome |

**Step 3: Record real interactions and build reviewed cases.**
- Record at the application boundary, so you keep exactly what the agent received.
- Each case has an input, expected behavior and provenance (where it came from, and which versions).
- A recorded answer can be wrong, so a human or an authoritative source must review the expectations.
- Keep some cases out of development, so you still have a fair final check.

**Step 4: Connect the app to Promptfoo.**
- A small adapter loads each case, resets state, runs the agent with time and tool limits, and saves the output and trace.
- Start with one case. Check that an intentionally wrong answer fails.
- Save the answers separately from the grades. You can then re-grade without paying to regenerate.

**Step 5: Grade simply.**
- Use exact checks where possible: equality, schema checks, calculations.
- Use an AI judge only for meaning.
- The authors required both to pass.
- Test the judge on reviewed examples first.
- Remember a cache reused 27 earlier judgments, so those were not fresh results.

**Step 6: Diagnose by layer.**
- When a test fails, ask where the fault is: the model, the instructions, a tool, the orchestration or the grader.
- In one case a tool filter hid data that the judge could see. Changing the model would not have fixed it.

**Step 7: Harden, compare, and check the whole.**
- Fix the app weaknesses the tests expose.
- Then compare configurations under a fixed rule: most complete passes first, then faster, then lower reasoning effort.
- Mission Director scored 7/9 at low reasoning and 8/9 at medium and high.
- Nine cases per role gives provisional choices, not proof.
- Finally, test the assembled team and grade outcome and workflow compliance separately.

**Step 8: Give Codex a bounded task.** Ask it to map the app, build a small harness and propose a pilot with a cost estimate, before any paid run.

## Where can this be used?

Anywhere several AI agents or tools work together on a task:

- **Customer support:** a refund request where the policy window has expired. The agent must explain and escalate, not refund. The workflow test checks that the promised escalation actually exists.
- **Research assistants:** the system must resolve conflicting evidence, not just return citations.
- **Operations and job automation:** "job submitted" is not "job completed". Check the final state.
- **Elisity-style security or network agents (our inference):** a coordinator combining findings from specialist agents, where an unauthorized action is a critical failure.
- **Model selection:** compare cheaper and stronger models per role on the same cases.

## Conclusions & takeaways

1. Grade the whole episode, not only the final reply.
2. Write the success contract first, and include a case that should fail.
3. Test three scopes: agent, handoff, workflow. Passing parts do not prove the whole.
4. A recorded or model-written "golden" answer still needs review.
5. Use the simplest grader that works. Calibrate any AI judge.
6. Grade answer quality and workflow compliance separately.
7. Save generated outputs apart from grades. Keep the original grades when you regrade.
8. A score jump with unchanged answers means the measurement changed.
9. Treat small case counts as provisional.
10. Caveats from the authors: the reviews were Codex-assisted, not independent expert review. The replay used recorded specialist reports. The article does not say how many reviewed cases are enough to trust a judge.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Multi-agent system | Several AI agents, each with a role, working together on one task |
| Agentic episode | One full task run: decisions, tool calls, evidence and final result |
| Handoff | When one agent passes its output to another |
| Success contract | A written list of what must happen, what is forbidden and what counts as failure |
| Golden dataset | Test cases with trusted, reviewed correct answers |
| Provenance | The record of where a case came from and which versions were used |
| Adapter (custom provider) | Glue code that lets Promptfoo run your app on each test case |
| LLM judge (`llm-rubric`) | An AI model that grades answers against written criteria |
| Calibration | Checking the judge against cases where you already know the right grade |
| Held-out cases | Test cases kept out of development, for a fair final check |
| Trace | The step-by-step log of what the agent did |
| Regression test | A saved test that makes sure a fixed problem does not come back |
