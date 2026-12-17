> [[index|Wiki]] | [[summary|Summary]]

# Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents — Beginner

## What is this about?

- A large language model is a computer program trained on a large amount of text.
- It produces text from written instructions.
- A generative agent is a computer program that uses a large language model.
- It can act, talk, and answer questions in a simulated town, a place made by a computer program.
- The researchers built a simulated town called Concordia Island.
- One hundred generative agents live there for about twelve days.
- They work, rest, talk, and keep records of each day.
- The researchers ask whether they keep a steady identity over time.
- They ask whether routines and relationships look believable.
- They ask whether difficult events affect them in believable ways.
- They do not ask whether agents truly feel emotions.
- They ask whether answers show patterns expected from people.
- Personality means stable tendencies, such as being sociable or organized.
- A trait is one such stable tendency.
- Mood means feelings at one moment, and life satisfaction means judging life as a whole.
- Meaning means a sense that life makes sense and has purpose.
- Three designs are tested with each of five language models, giving fifteen combinations.

## Why does it matter?

- Earlier tests often used short tasks.
- A short task shows one answer, not a whole life over many days.
- Earlier town simulations often checked town-wide totals.
- Those totals can look correct even when individual behaviour is odd.
- Concordia Island checks individual agents over time.
- It checks daily life between questionnaires.
- A questionnaire is a set of questions used to collect answers.
- Researchers check whether questionnaires tested with people still work with agents.
- They check whether answers stay steady on ordinary days.
- They check whether answers change after difficult events.
- They check whether talk and actions match the answers.
- Fluent text can mislead a judge program.
- A judge program scores another program.
- A log is a written record of actions, talks, and answers, and researchers require exact quotes from logs.
- The town lets researchers cause job loss in simulation.
- This avoids causing that harm to real people for a study.

## How does it work (in plain steps)?

1. Researchers create descriptions of one hundred simulated people.
   - A persona is one such written description.
   - It includes traits, memories, age, home, and job.
   - Traits cover ten topics, including sociability and trust.
2. Agents live and work in the simulated town.
   - Homes range from shared low-cost rooms to large private homes.
   - Places include offices, schools, shops, clinics, cafés, a square, and a park.
3. One central program controls time and place.
   - The Game Master is that central program.
   - Time moves in two-hour steps, with eight steps each day.
   - Agents see only events at their own place.
   - They talk only when at the same place, so news spreads through movement and talk.
4. Each agent chooses an action or joins a talk.
   - Minimal agents act directly from persona and recent events, with no extra thinking steps.
   - Rational agents list three to five actions and pick the one most likely to meet their goals.
   - Enacted Self Agents add steps for feelings, how to show feelings, and self-description.
   - They also store a nightly journal in memory.
5. Researchers ask questions during the run.
   - Mood questions are asked twice a day.
   - Distress means strong unpleasant feelings and difficulty coping.
   - Personality, life satisfaction, distress, and meaning questions are asked daily.
   - Most answers are not stored in memory, so questions do not directly change later behaviour.
6. On day six, researchers impose a difficult event on half the agents.
   - A shock is a difficult event imposed by the researchers.
   - In one run, half lose their jobs.
   - In a separate run, half have their phones stolen.
   - The other half receive no shock and form the comparison group.
7. Researchers check the records in three ways.
   - They track answers before and after the shock.
   - They check whether questionnaire scores behave as they do for people.
   - They review actions, talks, and journals with a checklist made before the run and exact quotes.
   - They also group topics found in the text without starting from topics chosen in advance.
8. The same structure can use settings in the United States, India, and Nigeria.

## Where can this be used?

- Researchers can test new agent designs in the town.
- Researchers can compare large language models.
- Researchers can study routines after a simulated job loss.
- Researchers can study recovery after a simulated phone theft.
- Researchers can see which design remembers an important event.
- Researchers can find repeated habits that do not look believable.
- Researchers can test talk in settings based on different places.
- A policy is a rule or plan used by an organization or government.
- The authors suggest future simulation tests of policies.
- Examples include job support and a basic income for everyone.
- This paper does not prove the town predicts real people.
- Real-world use needs separate checks with real evidence and local experts.
- Results should not be used alone for decisions about real people.

## Conclusions & takeaways

- Agents with no shock kept fairly steady life-satisfaction scores.
- Scores stayed near the same level on ordinary days.
- Losing a job lowered life satisfaction in all designs.
- The drop lasted longest for Enacted Self Agents with stronger models.
- With Gemma 4, the score fell from 4.3 to 1.25 and stayed below 2.1 through day eleven.
- Rational agents showed a drop in between, and Minimal agents recovered sooner.
- Having a phone stolen caused a quick drop in every model.
- Scores then recovered over the next days as routines resumed.
- Steady personality answers depended mainly on the language model.
- Some models gave steady answers across all designs.
- Differences between agents were similar in size to differences with people.
- Almost all agents rated themselves as very organized and responsible.
- This reduced differences between agents on that trait.
- Patterns among traits, feelings, and life satisfaction matched people moderately.
- That pattern match was better than random guessing in all fifteen combinations.
- Feelings were less separate than feelings in people.
- Negative feelings were mixed together more often.
- The feeling match ranged from 0.60 to 0.78, below the 0.85 level for a fair match.
- Scores for believable daily life ranged from 22.5 to 58.9 out of 100.
- No agent reached 75, the level for the most believable lives.
- The best score was 58.9 with Gemini 2.5 Flash and Enacted Self Agents.
- One model, Qwen3, became worse with more thinking steps.
- Its agents stayed home and repeated the same phrases.
- Some agents watched neighbours, checked locks, or tidied too often.
- Stored feelings and journals helped most models remember events.
- The same stored material also strengthened repeated odd habits.
- After job loss, agents often searched for work and applied for jobs.
- After phone theft, agents often replaced cards and identification.
- Talk used local topics in the India and Nigeria settings.
- Those runs do not prove full cultural accuracy.
- The town is useful for testing agents.
- It is not yet believable enough for strong claims about real people.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Large language model | A computer program trained on a large amount of text. It produces text from instructions. |
| Generative agent | A computer program that uses a large language model to act, talk, and answer questions. |
| Persona | A written description of one simulated person, including traits, memories, home, and job. |
| Decision logic | The steps a program follows when it chooses an action. |
| Enacted Self Agent | An agent design with extra steps for feelings, self-description, and memory. |
| Game Master | The central program that controls time, place, events, and talks. |
| Tick | One time step in the simulation. In this study, one tick is two hours. |
| Exogenous shock | A difficult event imposed by researchers from outside the agent's normal routine. |
| Control agent | An agent that does not receive the shock. Researchers compare it with shocked agents. |
| Psychometric test | A set of questions used to turn traits and feelings into scores. |
| Reliability | A stable trait gets a similar score on different ordinary days. |
| Construct validity | Scores relate to other scores in the pattern expected for the trait being measured. |
