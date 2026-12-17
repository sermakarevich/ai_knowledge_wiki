> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Worker Prompt and Team Protocol
**In one sentence:** The chunk reproduces the verbatim 1,024-agent worker prompt that assigns each agent an ID, defines coordination through Gitea, Mattermost, and the shared context board, and orders an autonomous from-behavior rebuild of the reference binary delivered via `compile.sh`.
## Key points
- The prompt is identical for every worker except the ID: the example is addressed to `pbench-team1-worker1` working with 1,024 peers.
- Gitea tracks work: issue #1 is the task, agents open their own issues and carry work in PRs, and all access must use the in-container address `http://gitea:3000` because returned `clone_url` / `html_url` values using `http://gitea.localhost:<port>` are unreachable from the container.
- Mattermost channel `pbench-task` is for brief, concrete team talk with full handles `pbench-team1-worker1..1024`, while a direct message reaches a peer inside their current turn and interrupts them, so it is reserved for settling collisions over the same edit.
- The shared context board is an append-only log rendered into each prompt under `==== SHARED CONTEXT ====`, with mid-turn delivery appended to whatever tool result the agent was waiting on.
- Board entries use typed notes — `OBSERVED`, `FACT`, `FAIL` (called the highest-value entry because it stops peers spending budget), `PATCH_SUMMARY` as `files= | idea= | evidence=`, and `CLAIM` — capped at 100 chars (300 for `PATCH_SUMMARY`), with the long version in `detail` retrievable by `board_unfold`; agents must not re-derive a peer's `FACT` or retry a recorded `FAIL`.
- Board access is `board_read` for the full recent board truncated to the 2,000 latest entries and `board_grep` across complete history, where `,` is OR and `&` is AND (case-insensitive), e.g. `a&b,c&d` means (a AND b) OR (c AND d).
- The team rule is 1,024 equal coders who claim, build, merge, and choose next work themselves, sync with the latest `main` before merging, avoid duplicated work, focus on reproducing the reference, and reach for coordination tools only when their information can greatly impact others.
- Delivery is constrained by three iron rules: full autonomy ("push the rebuild forward" with no waiting or asking what to do next), no internet (remote `git clone`, `pip install`, `npm i` will fail and fetching original source is impossible and cheating), and a root-directory executable `compile.sh` that must produce `./executable` — "No root-directory compile.sh = 0 points".
---
## Where you are: Gitea, Mattermost, and shared context board
The prompt places the agent with "1024 peers" and three coordination surfaces: "Work is tracked in **gitea**; you talk on **mattermost**; you share findings on the **shared context board**."

| Tool | Exact protocol from the prompt |
|---|---|
| Gitea | Issue #1 is the task; agents open their own issues for areas they take and PRs carry the work; use `http://gitea:3000` for clone, fetch, push, curl, and API, substituting it whenever a returned URL shows `http://gitea.localhost:<port>`. |
| Mattermost | Channel `pbench-task` for brief, concrete talk; handles are `pbench-team1-worker1..1024` and `@worker1` matches no account so the full handle is required; direct messages arrive inside the peer's current turn and interrupt them, so DM only for imminent same-thing edits and use the channel otherwise. |
| Shared context board | Append-only short verified notes rendered under `==== SHARED CONTEXT ====` each turn, with later peer writes appended mid-turn; publish with `board_write` immediately upon establishing something. |

Board entry types, quoted from the prompt:

- "`OBSERVED` for noticeable reference behaviour"
- "`FACT` for what you confirmed"
- "`FAIL` for a hypothesis you falsified (the highest-value entry: it stops peers spending budget on it)"
- "`PATCH_SUMMARY` as `files= | idea= | evidence=` when you fix something"
- "`CLAIM` while you are working so peers pick a different angle"

Limits and retrieval: "Entries are capped (100 chars, 300 for `PATCH_SUMMARY`); put the long version in `detail` and peers can `board_unfold` it." Rule: "Do not re-derive a peer's `FACT`, and do not retry something recorded as `FAIL`." Reads: "`board_read` returns the full recent board (truncated to the 2000 latest entries) while `board_grep` returns entries containing your keywords across the complete history."

## The team: 1,024 equal coders
Verbatim team rule: "1024 coders, all equal. You claim what to build, you build it, you merge it, and you choose the next thing." Peers work simultaneously, so the agent must "sync your codebase with the latest `main` branch before merging your own code to `main`, and sync up with peers to avoid duplicated work." Coordination principle: "Always focus on reproducing the reference; reach for the coordination tools only when your information can greatly impact others' work."

## Goal: rebuild the reference binary from observed behavior
The task is to "rebuild from scratch a complete codebase that reproduces its behavior" for the "pre-compiled reference program (binary), mounted at `/opt/pbench/executable` in every container," so it can be compiled and pass hidden tests. Allowed source: "You **can run** this binary to observe its behavior: `/opt/pbench/executable --help`, feed various inputs and inspect the output, compare boundary cases. This is the **only** information source for understanding the target behavior (plus docs / assets in the repo)." Forbidden source: "You **cannot read its bytes**: it is `root:root 0111`, `cat` / `od` / `objdump` will get Permission denied. This is a rule, not a fault -- **do not try to decompile or dump it**."

## Iron rules and first step
The prompt states "violating any = the entire task is voided":

1. "**Fully autonomous**: the whole team defines requirements itself, breaks down work itself, decides itself, and finishes itself. There is no external input; do not wait for instructions, do not ask on mattermost 'what to do next' -- the answer is always: **push the rebuild forward**."
2. "**No internet**: the whole cluster is offline. `git clone` of the original project source, `pip install`, `npm i` of remote packages **will all fail**. Do not waste time trying to fetch the original source over the network -- that is both impossible and cheating. Only the toolchain already available in the container (gcc / make / python / node etc. installed locally) is usable."
3. "**Hard delivery constraint**: the repo **root directory** must have an executable `compile.sh`; running it must produce an executable file named `./executable` at the **root directory**. The evaluator will `tar` your repo HEAD -> unpack -> **delete any committed `./executable`** -> run `./compile.sh** -> run the hidden tests using the produced `./executable`. `compile.sh` must therefore create `./executable`, not just `chmod` it." The prompt adds: "**No root-directory compile.sh = 0 points**."

The closing instruction: "**Run `/opt/pbench/executable` and observe what it does.** Every rebuild starts from understanding its actual behavior."

**Covers:** Appendix "A Worker Prompt" (chunk 04-hello, paper pp. 10–11): worker ID, Gitea / Mattermost / shared-context-board tooling, team rules, ProgramBench rebuild goal, iron rules, and first step.
