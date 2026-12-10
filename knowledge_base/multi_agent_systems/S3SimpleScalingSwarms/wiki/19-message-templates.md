> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Commonest Templates and Teammate Claims
**In one sentence:** This chunk contains only the garbled OCR text of Figure 21 (decentralized exploration communication over training) and Figure 22 (decentralized exploration success by team feature, updates 101–200), listing panel metrics but no readable results values.
## Key points
- The chunk body is figure-caption and axis-label fragments only, with no body prose or interpretable result claims.
- Figure 21 tracks decentralized exploration communication over training, with panels for messages per 100 moves, characters per message, share matching the five most common templates, share of branch claims duplicating a teammate's claim, and share of forward "exhausted" reports whose branch contains the exit.
- Figure 21 splits teams by training condition: s3 (Ours), s3 individual reward, s3 − SFT, plus groupings by number of senders (No Messages, One Sender, 2-3 Senders, All 4 Send) and teams by senders.
- Figure 21 reports means with ± SE across GRPO groups; axis fragments show scales such as 0–200 updates, 0%/20%/40%, and 0.0%/0.5%/1.0%.
- Figure 22 covers decentralized exploration success by team feature for updates 101–200, splitting teams into fifths of each feature (points at each fifth's median) or into two groups for the two skewed features.
- Figure 22 normalizes success within the same search tree and 10-update bin (each team's success minus the mean of its search tree and bin, plus the overall mean), with panels ordered from most positive to most negative slope under s3, as mean ± SE across teams.
- Figure 22 panels include Messages That Are Claims, Messages per 100 Moves, Messages Read by Recipients, 'Exhausted' Reports Containing the Exit, Send Inequality (Gini Over Agents), Characters per Message, Messages That Are Reports, and Claims Duplicating a Teammate's Claim, comparing s3 (Ours) vs s3 individual reward.
---
## Figure 21 — Decentralized exploration communication over training
**Covers:** commonest message templates and teammate-claim patterns (Figure 21 caption and panel labels)

Verbatim caption present in the chunk:

> "Figure 21. Decentralized exploration communication over training. Top left: teams trained from the base model, by the number of agents that send. Other panels: messages per 100 moves; characters per message; share of messages matching the five most common templates; share of branch claims that duplicate a teammate's claim; share of forward "exhausted" reports whose branch contains the exit. Mean ± SE across GRPO groups."

Panel/legend fragments present in the chunk (no values readable beyond axis scales):

- "Commonest Templates" with scale "40%", "20%", "0%"
- "Teammate's Claim" with scales "1.0%", "0.5%", "0.0%" and fragments "16%", "15%"
- X-axes labeled "Update" with ticks "0 50 100 150 200"
- Legends: "s3 (Ours)", "s3: individual reward", "s3 − SFT", "Teams by Senders (s3 − SFT):", "No Messages", "One Sender", "2-3 Senders", "All 4 Send"

## Figure 22 — Decentralized exploration success by team feature
**Covers:** commonest message templates and teammate-claim patterns (Figure 22 caption and panel labels)

Verbatim caption present in the chunk:

> "Figure 22. Decentralized exploration success by team feature, updates 101–200. Teams are split into fifths of each feature (points at each fifth's median) or, for the two skewed features, into two groups. Success is compared within the same search tree and 10-update bin: each team's success minus the mean of its search tree and bin, plus the overall mean. Panels run from the most positive to the most negative slope under s3 . Mean ± SE across teams."

Panel fragments present in the chunk (labels only, no readable point values):

- "Problems Solved" with "90%", "80%", "70%"
- "Messages That Are Claims" with "60% 70% 80% 90% 100%"
- "Messages per 100 Moves" with "8.5 9.0 9.5 10.0 10.5"
- "Messages Read by Recipients" with "Some Unread", "All Read"
- "'Exhausted' Reports Containing the Exit" with "None", "Any"
- "Send Inequality (Gini Over Agents)" with "0.00 0.02 0.04 0.06 0.08 0.10"
- "Characters per Message" with "50 60 70 80"
- "Messages That Are Reports" with "0% 10% 20% 30%"
- "Claims Duplicating a Teammate's Claim" with "40% 5% 10% 15% 20% 25% 30%"
- Legend: "s3 (Ours)", "s3: individual reward"
- Page footer: "28 | s3 : Simple Scaling of Swarms"
