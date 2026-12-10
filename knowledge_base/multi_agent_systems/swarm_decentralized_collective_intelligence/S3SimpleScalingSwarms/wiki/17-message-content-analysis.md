[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Message Content Analysis
**In one sentence:** This chunk contains only the captions and axis fragments of Figures 15–17 (information-aggregation communication, team structures, and message language over training) plus a page fragment, with no readable plotted values.
## Key points
- Figure 15 tracks information-aggregation communication over training for three learners: s3 (Ours), s3 with individual reward, and s3 with online SFT.
- Figure 15 top row covers: share of teammate numbers both sent and read; share of messages that are broadcasts; share of direct-message pairs answered by a DM in the other direction; and inequality of messages sent across agents (Gini over agents).
- Figure 15 bottom row covers: share of messages sent on the sender's first turn; share of agents that read their inbox before first send; median send-to-read latency in seconds; and turns per agent.
- All Figure 15–17 curves are reported as mean ± SE across GRPO groups, plotted against Update (ticks at 0, 50, 100, 150, 200).
- Figure 16 shows the share of information-aggregation teams in each communication structure over training per learner, with categories including An Agent Never Messages, Repeated Broadcasts, One Broadcast Each, and Conversation (Direct Messages).
- Figure 17 shows message language over training: characters per message (axis ticks 40–75), share matching the five most common templates of that learner and 10-update bin (numbers and names replaced by placeholders), and share that are their sender's first.
- No exact plotted percentages, latencies, or turn counts are readable in this chunk — only axis ticks (e.g. 0–80%/100%, latency 4–10, turns markers 20/40/60) and captions.
---
## Figure 15 — Information aggregation communication over training
**Covers:** Figure 15 caption and axis fragments

Top-row panels (axis ticks 0–80%, Gini panel 0–0.4):
- "share of teammate numbers that were both sent and read"
- "share of messages that are broadcasts" / "Are Broadcasts"
- "share of direct-message pairs answered by a direct message in the other direction" / "Send-to-read (DM Answered by DM)"
- "inequality of messages sent across agents" / "(Gini Over Agents)"

Bottom-row panels:
- "share of messages sent on the sender's first turn" / "Sender's First Turn Delivered and Read"
- "share of agents that read their inbox before their first send" / "Agents That Read Before First Send"
- "median time from send to read" / "Latency (s, Median)"
- "turns per agent" / "Turns per Agent"

Verbatim caption:
> "Figure 15. Information aggregation communication over training. Top: share of teammate numbers that were both sent and read; share of messages that are broadcasts; share of direct-message pairs answered by a direct message in the other direction; inequality of messages sent across agents. Bottom: share of messages sent on the sender's first turn; share of agents that read their inbox before their first send; median time from send to read; turns per agent. Mean ± SE across GRPO groups."

Learner columns shown: "s3 (Ours)", "s3: individual reward", "s3: online SFT". X-axis: "Update" (0, 50, 100, 150, 200).

## Figure 16 — Communication structures over training
**Covers:** Figure 16 caption and legend fragments

Verbatim caption:
> "Figure 16. Share of information aggregation teams in each communication structure over training, for each learner. Mean ± SE across GRPO groups."

Y-axis: "Share of Teams" (0–100%). Legend categories (fragments): "An Agent Never Messages", "Repeated Broadcasts", "One Broadcast Each", "Conversation (Direct Messages)". Same three learner columns and Update axis (0–200).

## Figure 17 — Message language over training
**Covers:** Figure 17 caption and axis fragments

Verbatim caption:
> "Figure 17. Information aggregation message language over training: characters per message; share of messages matching the five most common templates of that learner and 10-update bin (numbers and names replaced by placeholders); share of messages that are their sender's first. Mean ± SE across GRPO groups."

Panels (fragments): "Characters per Message" (axis ticks 40, 45, 50, 55, 60, 65, 70, 75), "Messages on the 5 Commonest Templates", "Messages That Are the Sender's First" (both 0–80%/100%). Same three learner columns and Update axis (0–200).

## Page fragment
**Covers:** p. 26 footer and adjacent panel fragment

- Footer: "26 | s3 : Simple Scaling of Swarms"
- Adjacent panel fragment: "Success vs. Same-group", "Average (Points)" with axis ticks −20, 0, 20, 40, 60 — context not present in this chunk.
