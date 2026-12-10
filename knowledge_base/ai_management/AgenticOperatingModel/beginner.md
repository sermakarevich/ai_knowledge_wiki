> [[index|Wiki]] | [[summary|Summary]]
# ![](../images/source-p1-1.png) — Beginner
## What is this about?
- An agent is a computer program that answers questions and does office work step by step.
- A model is the part inside the agent that writes words and picks actions.
- A tool is another program the agent can use, such as search, email, or a database.
- A prompt is the written instruction that tells the agent what to do.
- A trace is the full record of what the agent did and why.
- An evaluation is a test that checks if the agent did the work correctly.
- This paper gives one way to build agents, test agents, and keep them working well.
- It has three parts: people, process, and technology.
- People means who builds the agent and who helps improve it.
- Process means the steps for building, testing, releasing, and watching the agent.
- Technology means the computer tools that support each step.
- Governance means the rules and checks that keep the work safe and legal.
## Why does it matter?
- Many firms now use agents for customer questions and office work.
- Agents can fail in quiet ways.
- They can call the wrong tool.
- They can use the wrong facts.
- They can skip a required approval.
- They can give a wrong answer that sounds right.
- Old tests do not catch these faults.
- Old tests check if a program runs.
- They do not check if an agent made a good choice.
- Models, prompts, and tools change often.
- An agent that worked last month can break this month.
- A good team without a clear process will miss faults.
- A clear process without good tools takes too much manual work.
- Good tools without a clear team plan lead to unsafe and scattered work.
- Training all staff helps fix this.
- Daily work feedback helps fix this.
## How does it work (in plain steps)?
- Step 1: Decide who builds and who helps.
- The center team builds shared tools and rules.
- The work teams build agents for their own tasks.
- The daily workers share what good work looks like.
- Daily workers include clerks, analysts, and topic experts.
- Their facts help write better prompts.
- Their facts help write better tests.
- Step 2: Build the agent.
- Pick what the agent should do.
- Write the prompts.
- Connect the tools it may use.
- Set the risk level, which means how much harm a wrong action can cause.
- Step 3: Test the agent before release.
- Make a set of sample questions with right answers.
- A dataset is this set of samples.
- Score the agent on this set.
- An evaluator is the check that gives the score.
- Try small changes side by side.
- Small changes include new prompts, new models, or new tools.
- Test long talks with practice talks.
- Release only if scores pass the set limit.
- Step 4: Release the agent in small stages.
- Start with 5 to 10 percent of users.
- Then move to 25, 50, and 75 percent.
- Watch each stage before moving on.
- Use a safe pause for risky actions, which means the agent stops and a person approves before it goes on.
- Use a closed test area for code and files.
- Save prompts and rules with version numbers.
- Step 5: Watch the live work.
- Save a trace for each run.
- Read the trace when a fault occurs.
- Group repeated faults by type.
- Find the first fault that started the problem for each group.
- Fix the prompt, facts, or code.
- Add a new test so the fault does not return.
- Do these fixes in days, not months.
- Step 6: Control cost and risk all the time.
- A cost check tracks money spent on computer use.
- Pick the cheapest model that still passes the tests.
- Keep one record of checks for review.
## Where can this be used?
- Customer service can use it.
- An agent can answer common questions.
- An agent can pass hard cases to a person.
- A factory can use it.
- One factory agent found the cause of line stops fast.
- That work saved millions of dollars.
- An office can use it.
- One intake agent replaced a long 60 question form.
- An internal help tool can use it.
- One internal tool served 20,000 users per day.
- A phone firm can use it.
- One phone firm served over 100 business clients.
- It kept data separate for each country.
- It filtered private facts from the start.
## Conclusions & takeaways
- Building the agent is only the start.
- Most of the work is testing, watching, and fixing.
- Testing should run all the time.
- It should not run only before release.
- Traces should guide each fix.
- Live facts should guide the next update.
- Every worker should take part.
- Engineers should not work alone.
- Daily workers know what good looks like.
- Small teams should start simple.
- They should keep daily workers involved from the start.
- They should add shared tools as use grows.
## Jargon decoder
| Term | Plain definition |
| --- | --- |
| Agent | A computer program that does work tasks step by step |
| Model | The part inside the agent that writes words and picks actions |
| Prompt | The written instruction given to the agent |
| Tool | Another program the agent can use to get facts or act |
| Trace | The full step by step record of one agent run |
| Evaluation | A test that checks if the agent work is correct |
| Dataset | A set of sample questions with known right answers |
| Evaluator | A check that scores agent work on a dataset |
| Risk level | How much harm a wrong agent action can cause |
| Governance | Rules and checks that keep agent work safe and legal |
| Cost check | Tracking of money spent on computer use per right answer |
| Safe pause | A stop where a person must approve before the agent goes on |
