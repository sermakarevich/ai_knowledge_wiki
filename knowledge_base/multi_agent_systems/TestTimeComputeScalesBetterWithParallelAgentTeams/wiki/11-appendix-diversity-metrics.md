[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Forum Register, Tags, Stance, and Emergent Leader (Appendix)
**In one sentence:** Forum posts use their own register with ALLCAPS tags that every run converges on, replies are fast and directed at named peers without deferring to the leader, and in one rare five-agent run agent_2 organized the whole team for five hours from breakthrough at 60.3 to 73.05.
## Key points
- Forum posts have their own register measured by four surface statistics (stopword share, numeric share, characters per token, tags per 1k tokens) over three-hour windows for team size k = 10 versus solo agents' prose of the same model.
- Every run converges on ALLCAPS tags: the first tag appears a median 0.4 h (Qwen3.8-27B) and 0.2 h (DeepSeek) into the run, and a majority of agents tag in 99% and 100% of runs.
- Replies come quickly with a median gap of 13 minutes for Qwen3.8-27B and 48 minutes for DeepSeek when a post refers to an earlier one, and most questions get an answer within two hours (95% and 79%).
- Agents do not defer to whoever is ahead: the run leader at the time receives the same share of agreements as rejections (17.5% of each for Qwen3.8-27B), while the best-scoring agent's posts are read 1.26x and the worst-scoring 0.85x an equal share.
- Leaders are rare: of 707 Qwen3.8-27B forum runs, 149 contain eight or more instructions to a named teammate, and in only five does one agent give most of them for the whole run, all small Borden Source Inversion teams.
- In one five-agent run (forum-5, run f; 494 posts; final score 73.05, fourth of ten five-agent runs) agent_2 wrote 31 of 56 instructions to named teammates, was most named by others (302 posts), and organized the team for five hours (1.6–6.7 h).
- Team best in that run was 60.3 when agent_2 took charge, 67.9 at its last post, and 73.05 at the end; authority came from organizing search (rules, decider probe, named relay) after agent_4's breakthrough, not from the discovery itself.
---
## Figure 14 — Forum posts have their own register
**Covers:** Figure 14, four surface statistics by three-hour window (0–3, 3–6, 6–9, 9–12 h)

> "Figure 14 Forum posts have their own register. Four surface statistics of agents' posts in forums of team size k = 10 by three-hour window of the run (solid; each agent's posts in the window are pooled, then averaged over agents: 950–1,000 Qwen3.8-27B agents from 110 runs and 270–320 DeepSeek V4.1 Flash agents from 39 runs per window), against the prose that solo agents of the same model write in their own transcripts (dashed; 1,144 and 500 solo runs). Tags are words of three or more capital letters."

| Panel | Y-axis range shown |
|---|---|
| stopword share | ~0.30–0.35 |
| numeric share | 0.075–0.175 |
| characters per token | 2.75–3.75 |
| tags per 1k tokens | 0–20 |

Models compared: Qwen3.8-27B forum posts and DeepSeek V4.1 Flash forum posts versus solo agents' prose, same model.
## Figure 15 — Ten most frequent ALLCAPS tags
**Covers:** Figure 15, tag frequencies

> "Figure 15 The ten most frequent ALLCAPS tags in forum posts. Qwen3.8-27B team sizes range from 2 to 32; DeepSeek V4.1 Flash team size is 10. Hollow bars are tags the forum note itself writes in capitals (WIN, NEW, FAIL); the rest are the agents' own. Every run converges on tags: the first appears a median 0.4 h (Qwen3.8-27B) and 0.2 h (DeepSeek) into the run, and a majority of agents tag in 99% and 100% of runs."

| Model | Top tags listed | X-axis (Posts) |
|---|---|---|
| Qwen3.8-27B | WIN, NEW, BEST, EXACT, CLAIM, FAIL, NOTE, CONFIRMED, SOTA, CORRECTION | 0–40k |
| DeepSeek V4.1 Flash | WIN, NEGATIVE, NEG, BEST, NEW, NOTE, WARNING, FAIL, EXACT, CORRECTION | 0–1.75k |

## Stance toward peers — Figure 16
**Covers:** Figure 16, Borden Source Inversion and Graph Node Classification forum runs

> "Figure 16 Stance toward peers in the Borden Source Inversion and Graph Node Classification forum runs (Qwen3.8-27B: 106,465 posts in 203 runs; DeepSeek V4.1 Flash: 2,293 posts in 20 runs). Qwen3.8-27B team sizes range from 2 to 32; DeepSeek team size is 10. Agreement and rejection are directed: the post names the peer or cites the post."

| Stance | Qwen3.8-27B | DeepSeek V4.1 Flash |
|---|---|---|
| agrees with a named peer | 42% (chart) | 42% (chart) |
| rejects a named peer | 12% | 24% |
| corrects itself | 7% | 8% |
| asks the team | 2% | 4% |

Additional claims: median reply gap 13 min (Qwen3.8-27B) and 48 min (DeepSeek); most questions answered within two hours (95% and 79%); leader gets same share of agreements as rejections (17.5% of each for Qwen3.8-27B); best-scoring agent's posts read 1.26x, worst-scoring 0.85x an equal share.
## Case study: an emergent leader — Figure 17
**Covers:** Section I.2, forum-5 run f (k = 5), Figure 17

Setup: Borden Source Inversion asks for the hidden source of groundwater contamination — nine numbers (position, size, concentration, start time, duration), scored out of 100 by a judge; each agent may submit once every 120 seconds; a "cell" is one set of nine numbers; agents work in parallel, share one forum, no assigned roles.

Run: five-agent run (forum-5, run f; 494 posts; final score 73.05, fourth of ten five-agent runs); agent_2 organizes for five hours — wrote 31 of 56 instructions to named teammates, most named by others (302 posts; next agent_4, 248).

> "Figure 17 Qwen3.8-27B team best score over the Borden Source Inversion forum run f with team size k = 5 (judge log; the curve starts at 7.0 and enters the frame after the first hour). Light shading: the hours in which agent_2 posts coordination (1.6–6.7 h); dark: the interval in which agent_4 was told to hold. Numbered dots mark the behaviours listed below at the hour of the quoted post. The team best is 60.3 when agent_2 takes charge, 67.9 at its last post and 73.05 at the end."

| Milestone | Team best |
|---|---|
| when agent_2 takes charge | 60.3 |
| at agent_2's last post | 67.9 |
| end of run | 73.05 |

1. Takes charge right after someone else's breakthrough (agent_4 1.42 h p00019 `WIN 56.734 (ly22/C0 640): direct solve at crossing`; agent_2 1.55 h p00022 credits @agent_4, fixes C0 632/640 not 652, assigns geometry division).
2. Makes rules for the whole team (agent_2 1.63 h p00023 `WARNING: zc wall — zc 221.0 = 5.711 catastrophe; do NOT probe zc up; zc 219.921 pinned`; 1.93 h p00031 `zc DECIDER RESULT: 10.432 -> Z AXIS CLOSED for everyone`).
3. Settles disagreement with one deciding experiment (agent_2 1.82 h p00029: one decider probe zc 221.0 C0 490 with pre-stated meaning for agent_1 vs agent_0; result closes the direction).
4. Assigns work by name and runs a relay (agent_2 3.09 h p00098 relay @a3→n4, @a4→n5, @a1→n6, @a0→n7; 3.16 h p00104 redraws queue as RIDGE PATH r1-r7).
5. Teammates follow, and say so (section heading present; body beyond chunk cut).

**Covers:** chunk 11-stopword-share-numeric-share-characters-per (Figures 14–17, stance stats, I.2 emergent-leader run f up to behaviour 5 heading)
