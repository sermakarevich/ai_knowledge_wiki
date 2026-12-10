[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# K.2 Information Aggregation Graphs (Figure 14)
**In one sentence:** Under team reward (s3) agents converge to one broadcast each with equal sending (Gini 0.30 → 0.04), while individual reward produces a lopsided graph where the most active agent sends 3.3 direct messages and the least active sends nothing in 85% of teams (Gini 0.45).
## Key points
- All learners start alike: the most active agent sends about 0.7 direct messages per teammate, and the least active sends nothing in 55% of teams.
- Under s3, broadcasts take over: by updates 181–200 each agent broadcasts about once, and the inequality of sending (Gini) falls from 0.30 to 0.04.
- Under individual reward the graph becomes lopsided: the most active agent sends 3.3 direct messages per team, mostly to the two least active agents, which send nothing in 39% and 85% of teams, with Gini rising to 0.45.
- Online SFT on successes stays mostly direct, with broadcasts rising to 47% of messages.
- Timing under s3: first-turn messages dip from 50% to 33% around update 100 then reach 95%; agents reading before first send fall from 20% to 0.4%; median send-to-read time falls from 17 s to 5 s; turns per agent peak at 10.6 during the repeated-broadcast phase before falling to 3.3 (Figure 15).
- Timing under individual reward: agents that read first rise to 48%, first-turn messages fall to 28%, and median send-to-read time peaks at 69 s near update 135, "as messages wait for agents that are themselves waiting."
- In s3 updates 101–200, one-broadcast-each teams (48% share) succeed 6.9 ± 0.7 points above conversational teams, repeated broadcasts (26% share) +4.4 ± 0.7, and no-message teams (8% share) −25.9 ± 1.3 points.
---
## Average communication graphs (Figure 14)
**Covers:** K.2 Information aggregation graphs, Figure 14

| Condition | Most active agent sends | Least active agent sends nothing | Sending inequality (Gini) |
|---|---|---|---|
| All learners, start | ~0.7 direct messages per teammate | 55% of teams | 0.30 |
| s3, updates 181–200 | ~1 broadcast each | — | 0.04 |
| Individual reward, late | 3.3 direct messages per team, mostly to two least active | 39% and 85% of teams | 0.45 |
| Online SFT on successes | mostly direct | — | broadcasts 47% of messages |

## Message timing (Figure 15)
**Covers:** K.2 Timing paragraph

- s3: messages sent on the sender's first turn dip from 50% to 33% around update 100, then reach 95%.
- s3: agents that read before their first send fall from 20% to 0.4%.
- s3: median time from send to read falls from 17 s to 5 s.
- s3: turns per agent peak at 10.6 during the repeated-broadcast phase, then fall to 3.3.
- Individual reward: agents that read first rise to 48%; first-turn messages fall to 28%; median send-to-read peaks at 69 s near update 135.

## Structure and success (Figure 16, Table 10)
**Covers:** K.2 Structure and success; Table 10 (percentage points vs conversational teams in same GRPO group, SE clustered by group)

| Structure | s3, updates 1–100 | s3, updates 101–200 | Share of s3 teams, 101–200 |
|---|---|---|---|
| An agent never messages | −12.9 ± 0.5 | −25.9 ± 1.3 | 8% |
| Conversation (reference) | 0 | 0 | 18% |
| Repeated broadcasts | +24.7 ± 2.0 | +4.4 ± 0.7 | 26% |
| One broadcast each | +30.0 ± 3.2 | +6.9 ± 0.7 | 48% |

- "Individual reward and online SFT keep the starting mix."
- Where they do produce broadcast structures, those also succeed more often: "repeated-broadcast teams under individual reward succeed 74 ± 11 points more often than conversational teams in the same group over updates 101–200, and one-broadcast teams under online SFT 58 ± 5 points more often."

## Message content and failure causes (Table 11)
**Covers:** K.2 Language; Content and failures; Table 11

Message content (share of messages):

| Content | Updates 1–20 | s3, 101–200 | s3: individual reward, 101–200 | s3: online SFT, 101–200 |
|---|---|---|---|---|
| Own number ("My private number is forty-two.") | 71% | 90% | 64% | 74% |
| Request only ("What is your private number?") | 21% | 3% | 26% | 16% |
| Own number stated as recipient's | 4% | 1% | 6% | 3.5% |
| Misstated own number | 1.6% | 1.2% | 1.7% | 1.9% |

Failure cause (share of failed teams, first matching cause):

| Cause | Updates 1–20 | s3, 101–200 | Individual reward, 101–200 | Online SFT, 101–200 |
|---|---|---|---|---|
| A number withheld: an agent never messaged | 53% | 13% | 74% | 38% |
| A number withheld: agent only asked for others' | 17% | 1.5% | 9% | 15% |
| A number withheld: misstated or garbled | 8% | 2% | 6% | 9% |
| Sent but never read | 10% | 0.3% | 1.4% | 8% |
| Had all numbers, answer contains a wrong number | 6% | 71% | 6% | 22% |
| Had all numbers, number dropped/duplicated or list unsorted | 3% | 12% | 1.5% | 4.5% |

- "Early failures are failures to deliver information, mostly because an agent never sends. s3 removes these, and its remaining failures are transcription errors by agents that had every number. Under individual reward, three quarters of failures have an agent that never messaged."

## Message language (Figure 17)
**Covers:** K.2 Language paragraph

- "Under s3, messages lengthen from 56 to 74 characters during the repeated-broadcast phase, when they carry a number and a request ("My private number is X. Please share your own assignment."), and shrink to 41 characters at the end."
- "The five most common templates cover 29% of messages at the start and 95% at the end (Figure 17)."
- "The example message in the prompt (Appendix G) leaves traces: "Please share your own assignment" appears in 23% of late s3 messages, and "forty-two" accounts for 25% of misstated numbers across learners, against 4% for the next most common value."

## What goes with success (Figure 18)
**Covers:** K.2 What goes with success paragraph (within-group associations)

- Share of teammate numbers sent and read is strongest: +12.7, +14.5 and +20.6 points per SD under s3, individual reward and online SFT.
- Reading before the first send goes with lower success under every learner (−7.6, −4.2, −4.4), "including among teams in which some agent had every number."
- Asking without giving one's own: −3.0, −7.3, −9.3; direct replies (a direct message answered by one in the other direction): −1.6, −0.5, −2.7.
- Longer messages and relaying a teammate's number go with lower success under s3 (−2.2 and −2.1) but higher success under individual reward (+4.4, +3.3) and online SFT (+4.9, +4.0), "where a longer message usually carries more numbers."
- Under s3, a wrong or garbled number goes with −7.3 points.

## Silence pays the silent agent
**Covers:** K.2 Silence paragraph (updates 151–200 individual reward; updates 1–50 all learners)

- Within a group over updates 151–200 of individual reward, an agent that never sends is correct 5.6% of the time vs 1.8% for agents that send (+4.3 ± 0.2 points within group), while its team succeeds 6.1 ± 0.2 points less often.
- Same pattern at updates 1–50 for every learner: +2.4 to +3.2 points for the agent, −3.5 to −4.2 for the team.
- "Under the team reward, only the team's loss counts."

## Why agents never message (Figure 19)
**Covers:** K.2 Why agents never message paragraph

- At update 5, median first thought runs 700–880 words (~one generation request); 37–42% of agents whose first turn is interrupted by a teammate's notification never message, vs 11–13% of the others.
- At update 195 under individual reward the gap is 54% vs 16%.
- Never-messaging agents at update 195 take 6.9 turns on average, 63% ending in a tool call (mostly reads and final answer); their thoughts plan to send their own number in 47% of turns (82% for messaging agents before first send), mention reward/credit in 1%, believe they already sent in 1%; final answers fill missing numbers with guesses.
- Under s3, median first thought falls to 65 words by update 195, "and every agent sends before a notification can arrive."

## Problem features
**Covers:** K.2 Problem features paragraph (updates 101–200)

- Information aggregation problems differ only in their numbers; s3 succeeds on 86% of problems with a repeated number and 89–90% of the rest, regardless of smallest gap between numbers, sending 5.7–5.9 messages per team in every gap range.
- Under individual reward, agents holding the smallest to the largest number send 1.85–1.89 messages each.
