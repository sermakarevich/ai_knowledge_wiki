[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Quantitative Figure Breakdowns (Aggregation and Exploration Success Panels)
**In one sentence:** This chunk gives the captions and axis labels for Figures 18–20, linking team information-aggregation features and first-turn reasoning patterns to success, and decentralized exploration success and message gain to problem difficulty.
## Key points
- Figure 18 measures team success as a team's success minus the mean success of its GRPO group (same problem and policy version), in percentage points, over updates 101–200.
- Figure 18 bins teams by each feature with points at each bin's median, omits bins with fewer than 100 teams, and reports mean ± SE across teams.
- Under every learner, delivering and reading every teammate's number goes with success, while reading before sending, asking for numbers without giving one's own, and wrong or garbled numbers go with failure.
- Figure 19 is fixed at update 195 and compares first-turn outcomes for agents that message (Messages: N=1039 for s3, N=748 for individual reward, N=716 for online SFT) versus agents that never message (N=356, N=112), including only groups with at least 20 agents.
- First-turn outcomes in Figure 19 are: Tool Call or Answer, Cut Off by a Teammate's Message, and Ended Without a Tool Call.
- Thought themes in Figure 19 (right panel, individual reward) are: Plans to Send its Number, Believes It Already Sent, Waits for Teammates, Guesses Others' Numbers, Decides to Read First, Asks Itself How ('But How?'), and Mentions Reward; shares are mean ± SE across agents.
- Figure 20 covers updates 101–200 and splits decentralized exploration success by exit-door position at first fork, by moves a lone depth-first agent needs (quintiles), and gain from messages defined as success of s3: individual reward and of s3 minus that of s3 − communication; it uses every episode whose GRPO group maps to a search tree (78% of episodes) with mean ± SE across search trees.
---
## Figure 18 — Information aggregation success by team feature
**Covers:** Figure 18 caption and axis labels (updates 101–200)

> "Figure 18. Information aggregation success by team feature, updates 101–200. The y-axis is a team's success minus the mean success of its GRPO group (same problem and policy version), in percentage points. Teams are binned by each feature, with points at each bin's median; bins with fewer than 100 teams are omitted. Mean ± SE across teams. Delivering and reading every teammate's number goes with success under every learner; reading before sending, asking for numbers without giving one's own, and wrong or garbled numbers go with failure. The text gives per-SD slopes for further features."

Panels / features named in the chunk:

| Panel | Label in chunk |
|---|---|
| Teammate numbers | Teammate Numbers Delivered and Read (axis marks 40% 60% 80% 100%) |
| Read timing | Agents That Read Before First Send (axis marks 0% 20% 40% 60%) |
| Requests | Requests Without Own Number (axis marks 0% 20% 40% 60%) |
| Errors | Messages with a Wrong or Garbled Number (axis marks 0% 10% 20% 30%) |

Learner series named: `s3 (Ours)`, `s3: individual reward`, `s3: online SFT`.

## Figure 19 — Information aggregation reasoning at update 195
**Covers:** Figure 19 caption, group sizes, first-turn outcomes, thought themes

> "Figure 19. Information aggregation reasoning at update 195. Left: how each agent's first turn ended, for agents that message and agents that never message (groups with at least 20 agents). Right: share of turns whose thought matches each theme under individual reward, for agents that message (turns before their first send) and agents that never message (all turns), mean ± SE across agents."

| Group | N in chunk |
|---|---|
| s3 (Ours), Messages | N=1039 |
| s3: individual reward, Messages | N=748 |
| s3: individual reward, Never Msgs | N=356 |
| s3: online SFT, Messages | N=716 |
| s3: online SFT, Never Msgs | N=112 |

Left-panel first-turn outcomes: Tool Call or Answer; Cut Off by a Teammate's Message; Ended Without a Tool Call. Axes shown as 0%–100% (left) and turns whose thought mentions each theme 0%–80% (right).

Right-panel thought themes (individual reward): Plans to Send its Number; Believes It Already Sent; Waits for Teammates; Guesses Others' Numbers; Decides to Read First; Asks Itself How ('But How?'); Mentions Reward.

## Figure 20 — Decentralized exploration success by problem
**Covers:** Figure 20 caption and legend (updates 101–200)

> "Figure 20. Decentralized exploration success by problem, updates 101–200. Left: by the listed position of the exit's door at the first fork. Middle: by the number of moves a lone depth-first agent, taking doors in listed order, needs to reach the exit (quintiles). Right: gain from messages, the success of s3 : individual reward and of s3 minus that of s3 − communication. Mean ± SE across search trees; every episode whose GRPO group maps to a search tree (78% of episodes)."

Panels: Exit Found (Updates 101–200) by 1st / 2nd / 3rd exit-door position at first fork; by moves for a lone depth-first agent taking doors in order (200 / 400 / 600); Success Gain from Messages in percentage points (+0 / +10 / +20 / +30) over moves 200 / 400 / 600.

Legend series named: `s3 (Ours)`, `s3 − communication`, `Solo (SFT+RL), one agent`, `s3: individual reward`, `Solo (SFT+RL), best of 4`, `s3 − SFT`.

## Remaining fragments (garbled figure text, no claims extracted)
**Covers:** trailing axis/fragment lines after Figure 20

The chunk ends with fragmentary labels only (page marker `s3 : Simple Scaling of Swarms | 27` plus partial axes such as Messages per 100 Moves, Teams by Senders, Messages on the 5, Characters per Message, values like 19%/18%/17%, 2.5%/2.0%/1.5%, 80–140). No complete claim is present in these fragments, so nothing further is stated.
