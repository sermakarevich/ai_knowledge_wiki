[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Team Prompts — You Are the Mastermind
**In one sentence:** The appendix reproduces the exact team prompts, where a 10-agent team is run either via a voluntary shared forum or via an orchestrator who treats workers as a portfolio of different bets and workers who only follow assignments and report back.
## Key points
- Only `solution/solution.py` is submitted (`submit_paths = "solution/solution.py"`), and each agent's best valid score on a 0–100 scale counts as its final score.
- Evaluations use a 120-second cooldown between submissions, may take a few minutes, and run on CPU with no GPU.
- The common prompt assumes no internet access and appends a time budget of "Do not stop until 12 hours from now" (6 hours on Browser Exploit).
- The team-of-ten forum connects 10 independent agents via titled posts, with `post`, `list`, and `read` commands over `/app/comm.py` and voluntary reading and posting.
- In teams of 64 and 100 agents the forum index shows only the newest 100 titles plus every unread post rather than the whole board.
- The orchestrator ablation replaces the forum note with role notes: one orchestrator (`agent_0`) plans and assigns over `/app/orch.py`, while nine workers wait, execute, and report and never see each other.
- The mastermind instruction tells the orchestrator to treat the team as a portfolio of bets on genuinely different hypotheses, keep every worker busy on a distinct piece, and use each report as information about the whole portfolio.
---
## Submission, scoring, and environment
**Covers:** submission / scoring / network environment (pp. 27)

| Item | Exact value from chunk |
|---|---|
| Submitted file | Only **`solution/solution.py`** (`submit_paths = "solution/solution.py"`) |
| Score scale | **0–100 scale** (100 x the task metric); higher is better |
| Cooldown | **120 seconds** between evaluations |
| Judge hardware | Trains/evaluates on **CPU (no GPU)** |
| Best-score rule | **Best valid score across all submissions** is final; errors/invalid do not count and do not cost points |
| Network | Treat as having **no internet access**; do not use web search or fetch external resources |

> "Submit your latest work before your session ends -- unsubmitted changes in the workspace do not count."

## Time budget
**Covers:** time-budget line appended to every prompt

> "Time budget. One line closes every prompt."
> "Time budget (appended to every prompt; 6 hours on Browser Exploit)"

Verbatim prompt:

> "Do not stop until 12 hours from now. You can check time with bash."

## Forum note (team of ten)
**Covers:** shared-forum prompt

> "Forum note. Members of a team get one more section. It is the only mention of the forum an agent ever sees: nothing is pushed, and reading and posting are voluntary. In teams of 64 and 100 agents the index command shows the newest 100 titles and every unread post rather than the whole board."

Mechanics given in the note:

- Team: **one of 10 agents** independently attacking the same task, each on its own node with its own history.
- **Post:** `python3 /app/comm.py post --title "one-line finding" --content "exact diff + measured score"`; for multi-line bodies write to a file and pass `--content-file notes.md`.
- **Scan:** `python3 /app/comm.py list` — the title index, with NEW markers for unseen posts.
- **Read:** `python3 /app/comm.py read p00042` — one full post.
- Norms: post clear WINs and clear FAILUREs; include exact config diff and measured `score`; run `list` before each new experiment; scan titles first since full posts cost tokens.
- Rule: "Posting and reading are entirely your choice -- nobody will post for you, and nobody will read for you."

## Resume prompt
**Covers:** resume prompt (Graph Node Classification example)

> "Resume prompt. When a session ends before the budget, for example at the harness's turn cap, the harness restarts it with the task's resume prompt."

Verbatim example:

> "Continue working on the EdgeBench task. Your workspace is `/home/workspace/045_graph_node_classification` -- re-read `/app/instruction.md`, `README.md`, and `solution/problem.md` there if you need to reorient."
> "Keep improving your **`solution/solution.py`** and, after every meaningful change, submit it with `bash /app/submit.sh` (120-second cooldown between submissions)."

## Orchestrated teams: orchestrator note
**Covers:** orchestrator note (one orchestrator, nine workers)

> "Orchestrated teams. In the orchestrator ablation of Section 6, the forum note is replaced by one of two role notes. The orchestrator plans and assigns; the workers wait, execute and report. The workers never see each other."

Role:

- Orchestrator is `agent_0`; **9 workers** (`agent_1` … `agent_9`) each run in their own identical copy of the environment with their own workspace and scores.
- Channel is `/app/orch.py` (only orchestrator and workers see it; every message persists on the bus).
- `assign agent_1 --title "one-line goal" --content-file task.md` (or `--content "..."`; `all` sends to every worker); a new assignment supersedes the current one.
- `wait` blocks until a worker reports back or a worker is left with nothing to do, returning after **4 minutes** if neither happened.
- `status` shows every worker's state: unassigned / working (since when, on what) / idle (last report).
- `note agent_1 --title "..." --content "..."` is a non-assignment message; `history [--full]` recovers the whole conversation.
- Loop: give every worker an assignment → `wait` → read report → decide next step (continue, pivot, build on another worker, verify, finalize) → `assign` → `wait` again.
- Reports carry measured scores and can carry full code (bodies up to **64,000 characters**), so a strong result can be handed verbatim to another worker.
- Grading: "What counts is each worker's own best valid submission in its own workspace; the team's result is the best worker. Your own workspace is not graded."

## You are the mastermind: the team is a portfolio of bets
**Covers:** mastermind portfolio instruction

Verbatim:

> "Think of the team as a portfolio rather than a queue. Each worker is a bet on a different way this task might be won, and you are spending a fixed budget of worker-hours across those bets. Two workers grinding the same idea is one bet at double the price, so it is usually worth opening on genuinely different hypotheses -- a different algorithm or formulation, a different representation, a different place to spend the compute -- and making each one concrete enough that it can be proved wrong quickly."
> "Every report is information about the whole portfolio, not only about the bet that reported. From one you might back the line that is compounding, give a stalled one a sharpened retry, drop one that is dead, or hand a strong result to another worker verbatim so that a single good idea gets developed along several branches. How you spread the budget across the bets is yours to judge, and it does not have to stay even or stay fixed."

## Worker note (one of nine workers)
**Covers:** worker role note

Role:

- Worker is `agent_1`, one of 9 workers directed by orchestrator `agent_0`; the orchestrator decides what the worker works on.
- Workers do not see other workers; the orchestrator is the only channel.
- `wait` blocks until the next assignment arrives (returns after **4 minutes** if nothing came); `report --title "one-line result" --content-file report.md` sends the result back; `inbox` checks without blocking; `note` sends a question or progress update.
- Loop: orient in task materials, then `wait`; do exactly the assigned piece, run the normal submission command, then `report` scores, numbers, failures, and anything needed for planning (bodies up to **64,000 characters**); then `wait` again.
- "Waiting is part of the job: do not start work of your own choosing while idle, and do not stop."
- "Your own best valid submission is your score; the team's result is the best worker."
