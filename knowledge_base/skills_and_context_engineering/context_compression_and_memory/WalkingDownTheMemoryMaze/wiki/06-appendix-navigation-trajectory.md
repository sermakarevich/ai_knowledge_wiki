> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Example Navigation Trajectory

**In one sentence:** The appendix shows a three-node MemWalker trajectory in which the model picks a summary, finds the leaf text insufficient, retracts to the first node, picks a different summary, and then finds the answer ("Ryan") in the second leaf.

## Key points
- The example question is "Who invited Michael to his business school as a guest speaker?", asked over a story stored as a tree of summaries.
- Node 1 is a non-leaf prompt that shows five summaries (0–4) and asks the model to reason first, then reply with a passage number as its action.
- At Node 1 the model first chooses Summary 2 (Michael Scott presenting to business students), reasoning it is the most relevant, which is the wrong branch.
- Node 2 is a leaf prompt: the model reads the passage text and must reply with action -1 (answer cannot be inferred) or -2 (answer can be inferred, with reasoning and answer).
- At Node 2 the model replies "-1" because the text does not explicitly say who invited Michael, which triggers a retraction to the first node.
- Back at Node 1 (the prompt is elided as "[...]"), the model now chooses Summary 0 (Michael, Ryan and Kevin on their way to give a speech at a business school).
- At Node 3 the leaf text contains Ryan saying "You will be a guest speaker... in my Emerging Enterprises class", so the model replies action -2 with Answer: Ryan.
- Actions are numeric: non-negative numbers choose a child summary, -1 means go back, -2 means commit to an answer; the output format is "Reasoning: ... Action: ... Answer: (A) ...".

---

## Node 1: choosing among summaries
The prompt: "The following passage(s) are the summaries of the different parts of a story. To answer the question: Who invited Michael to his business school as a guest speaker? Which of the following summary is MOST LIKELY to contain information about the answer? First provide reasoning to compare the summaries before you make the decision."

| Summary | Content (truncated in source) |
|---|---|
| 0 | Michael and Ryan are on their way to give a speech at a business school. |
| 1 | Michael reminisces about college days and suggests playing Frisbee with a college student. |
| 2 | Michael Scott gives a presentation to a group of business students. |
| 3 | A bat is found in the office and employees react differently. |
| 4 | Pam, an artist, has an art show; Roy compliments her art. |

The prompt requires the model to pick exactly one summary ("You MUST choose one summary number") and to answer in the format:

```
###################################
Reasoning: ...
Action: 0 / 1 / 2, ...
###################################
```

**First response:** "Summary 2 provides more information about Michael giving a presentation to business students, making it more relevant to the question about who invited Michael to his business school as a guest speaker." Action: 2.

## Node 2: leaf passage, answer not found
The leaf prompt reads "Read the text in triple quotes and answer a question", gives story background ("Michael and Ryan are on their way to give a speech at a business school. Kevin joins them after experiencing a tire blowout on his way there..."), then a main text. The shown scenes are Michael's lecture on starting a business ("thingamajig", "whosi-whatsi", "Whatchamacallit", "PayDay", "100 Grand") and Toby declining because of his daughter's play.

Rules in the prompt:
- If the answer CANNOT be inferred from the text, reply with action -1.
- If the answer CAN be inferred, reply with action -2, plus reasoning and the final answer.
- The model is "ONLY allowed to reply with action -2 or -1".

**Response:** "The text does not explicitly mention who invited Michael to the business school as a guest speaker." Action: -1.

## Retraction to Node 1
The trajectory notes "// Retracted to the first node." The model, shown Node 1 again, responds: "Summary 0 contains information about Michael, Ryan, and Kevin going to give a speech at a business school. This summary is the most relevant to the question about who invited Michael to the business school as a guest speaker." Action: 0.

## Node 3: leaf passage, answer found
The key dialogue in the main text:

> Michael: Today's a special day, because I am being honored as a... visiting... professor, special lecturer, emeritus... how did you, how did you...
> Ryan: You will be a guest speaker... in my Emerging Enterprises class.
> Michael: In business school, Kevin. Business school.

**Response:** "Ryan mentioned that Michael would be a guest speaker in his Emerging Enterprises class." Action: -2. Answer: Ryan.

**Covers:** Appendix figure "Navigation Trajectory" (page 15): Nodes 1–3, prompts and model responses.
