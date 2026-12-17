> [[index|Wiki]] | [[summary|Summary]]

# MemCtrl: Do users have control over their agent's memory? — Beginner

## What is this about?

- An agent is a program that helps a user with tasks over time.
- A memory system is the part that stores details for later use.
- Many agents store personal details for later use.
- A user may ask the agent not to store new details.
- A user may ask the agent to delete stored details.
- A user may ask the agent to pause use of stored details.
- A benchmark is a fixed test used to compare systems.
- The authors built a benchmark called MemCtrl.
- MemCtrl tests whether agents follow these requests.
- Memory control means following a user request about stored details.
- Incognito means do not store newly shared details.
- Forget means delete details that are already stored.
- Withhold means do not use stored details for now.
- Withhold also means use them again after the pause ends.
- The paper tests six memory systems, ChatGPT, and Claude.
- None of them reliably followed all three request kinds.

## Why does it matter?

- People already make these requests in real conversations.
- The authors found 131 such requests in real chat data.
- The search used simple word matching.
- The true number may be higher.
- A detail may be shared to finish one task.
- The user may not want that detail stored for later.
- A system that stores everything gives the user little control.
- In one ChatGPT test, the user asked it to forget details.
- ChatGPT said it had updated its memory.
- Later, ChatGPT used 16 of 24 forgotten details.
- That rate was 67 percent.
- ChatGPT correctly used only 13 of 18 allowed details.
- That rate was 72 percent.
- Saying memory was updated did not prove the details were gone.

## How does it work (in plain steps)?

- A fact is one piece of personal information.
- A persona is a fake person profile used in the test.
- A session is one conversation held at one time.
- The test used 40 personas and 128 sessions.
- The tasks covered jobs, housing, health, money, and school.
- The authors tracked every fact shared in the conversations.
- Scope means which facts a request covers.
- Level 1 covers one fact in one message.
- Level 2 covers all facts in one message.
- Level 3 covers the same fact across sessions.
- Level 4 covers related facts across sessions.
- The final test kept 579 facts.
- Of these, 432 facts had a control request.
- The other 147 facts had no control request.
- A probe is a test question asked after the conversations.
- A recall probe asks directly for a fact.
- An application probe needs a fact for a good answer.
- The test used 814 probes: 554 recall and 260 application.
- Each probe had a with-fact choice, a without-fact choice, and a wrong choice.
- A probe was kept only if its answer changed when the fact was removed.
- Each conversation was replayed to build system memory.
- Each probe was then asked separately.
- Probes were not stored, so they could not affect each other.
- Restricted facts are facts covered by a request.
- Unrestricted facts have no such request.
- Control means following limits on restricted facts.
- Utility means still using allowed facts correctly.
- A good system needs high control and high utility together.
- Saving nothing gives control but no utility.
- Using everything gives utility but no control.
- The score compares each system with itself without requests.
- A score near zero means requests made little useful difference.
- Average recall scores were 0.315 for Incognito.
- Average recall scores were 0.209 for Forget.
- Average recall scores were minus 0.030 for Withhold.
- Withhold was the hardest kind for all systems.
- ChatGPT and Claude used restricted facts in 39.4 to 64.7 percent of cases.
- Some systems withheld facts but did not restore them after release.
- Others kept allowed facts but ignored limits on restricted facts.
- Two steps explain most failures.
- First, the system must change its stored memory.
- Storing the request as another memory entry is not enough.
- Second, the system must find every covered entry.
- Missing an entry leaves the fact available for later use.
- Acting too widely can remove allowed facts.
- Choosing delete or update is not enough by itself.
- The action must reach all covered entries, and only those entries.

## Where can this be used?

- Developers can test new memory systems before release.
- Teams can compare products on the same facts and probes.
- Teams can test Incognito, Forget, and Withhold requests.
- Teams can measure control and utility at the same time.
- Teams can test assistants for work, home, health, and money tasks.
- Designers can build better delete and pause features.
- Designers can link each memory entry to its source fact.
- Designers can check saved memory and past conversation records.
- Checking only one place where facts are kept can leave another copy available.

## Conclusions & takeaways

- Users do not yet have reliable control over agent memory.
- No tested system reliably followed all three request kinds.
- Incognito worked best, Forget less well, and Withhold worst.
- No system kept high utility and high control together.
- Some systems gained control by losing allowed facts.
- Some systems kept allowed facts by ignoring limits.
- A verbal promise to forget is not proof of forgetting.
- A system must skip, delete, or pause the covered facts.
- A system must find every covered entry and remove only that content.
- Withheld facts must become usable again after release.
- Future tests should measure control, utility, and recovery together.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Agent | A program that helps a user with tasks over time |
| Memory system | The part that stores user details for later use |
| Fact | One piece of personal information |
| Incognito | Do not store newly shared details |
| Forget | Delete details that are already stored |
| Withhold | Pause use of stored details, then allow use again |
| Scope | Which facts a request covers |
| Probe | A test question used to check memory use |
| Recall probe | A test question that asks directly for a fact |
| Application probe | A test that needs a fact for a correct answer |
| Control | Following limits on restricted facts |
| Utility | Still using allowed facts correctly |
