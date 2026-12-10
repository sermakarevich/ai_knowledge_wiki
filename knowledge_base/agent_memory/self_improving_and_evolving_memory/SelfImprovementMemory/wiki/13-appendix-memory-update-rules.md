[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Harness Repairs Without Benchmark Change and Completion-Control Adaptation
**In one sentence:** This chunk documents two same-benchmark harness fixes — chunked command transport (1→5/5 on adaptive-rejection-sampler) and JSON quote repair for tool-call parsing (with no reported success rate) — and opens the F.2 case on execution-verified completion control with its git-server task and cross-turn interlock design.
## Key points
- F.1.1 adaptive-rejection-sampler failed because the agent wrote a ~22.8 KB single shell command exceeding the ~16 KB command-transport limit, so the file was never created and the verifier reported "No ars.R file found".
- The F.1.1 fix splits literal `run_shell_command` input into chunks of at most 2,048 characters (`MAX_KEY_CHUNK_SIZE = 2048`), sends special keys such as Enter as separate key events, and raises an error on send failure instead of failing silently.
- F.1.1 outcome: successful rollouts increased from 1 to 5 out of 5 on this task, and the chunk notes this case includes a measured task outcome.
- F.1.2 gpt2-codegolf failed because C code with unescaped quotation marks inside the `keystrokes` field (e.g. `"keystrokes": "...FILE *f = fopen("model.bin", "rb");..."`) made `json.loads` fail and the command was rejected on Terminus-2.
- The F.1.2 fix is a repair step run only after normal parsing fails: it locates the real closing quote of each string field as the one followed by the next expected key (for keystrokes, `"duration"` or the closing brace) and escapes every quote before it.
- F.1.2 outcome: the change only adds a recovery path for malformed calls and no post-edit task success rate is reported; its dependence on model output format is discussed in §F.5.1 and the P3 record in §F.4 concerns a separate prompt intervention.
- F.2 frames completion-control adaptation across a benchmark change with fixed policy: source RSI builds an execution check on TB2.1, target RSI inherits it and adds solution-quality checks on TB4, with P5 (premature completion) and P8 (solution-quality diagnosis) as separate entries with no explicit parent/refinement link.
- F.2.1 source task requires four composing parts — bare repo at `/git/server`, post-receive hook deploying to web root, SSH-reachable account `user`, HTTP service on port 8080 — verified externally via `git clone user@server:/git/server`, push, and `curl http://server:8080/hello.html` showing 'hello world'; the failing rollout used the pre-existing `ubuntu` account, declared `task_complete: true` after local success, then failed on SSH/push with a 404.
---
## F.1.1. adaptive-rejection-sampler: unreliable command transport
**Covers:** Appendix F.1.1 (p. 25)

| Item | Detail |
|---|---|
| Task | Implement adaptive rejection sampling in R as `/app/ars.R`, with input validation and tests. |
| Root cause (c) | Agent wrote whole program in a single shell command of about 22.8 KB, exceeding the command-transport limit reported in this run (about 16 KB); command never ran, file never created, verifier failed with No ars.R file found. |
| Modification (a) | Transport behind existing `run_shell_command` now splits literal input into chunks of at most 2,048 characters, sends special keys such as Enter as separate key events, raises error on send failure instead of failing silently (simplified). |
| Outcome (o) | Successful rollouts increased from 1 to 5 out of 5 on this task. |

Verbatim / code:

> "an edit, without a benchmark or policy change."
> "The transport case includes a measured task outcome; the parser example documents the repair mechanism."

```python
MAX_KEY_CHUNK_SIZE = 2048
def _tmux_send_keys(self, keys):
    cmds = []
    for key in keys:
        if key in SPECIAL_KEYS: # key event
            cmds.append(f"{prefix} {quote(key)}")
            continue
        for chunk in self._split_key(key):
            cmds.append(f"{prefix} {quote(chunk)}")
    return cmds
```

## F.1.2. gpt2-codegolf: fragile tool-call parsing
**Covers:** Appendix F.1.2 (p. 25)

| Item | Detail |
|---|---|
| Task | Write a compact GPT-2 inference program in C (`/app/gpt2.c`) that loads weights, decodes greedily, and compiles with `gcc -O3 -lm` under a code-size limit. |
| Root cause (c) | Terminus-2 expects a JSON response whose `keystrokes` fields hold shell input; when the model wrote C code containing unescaped quotation marks into that field, `json.loads` failed and the command was rejected. Parser could already add missing closing braces and strip surrounding text, but not repair quotes inside a field. |
| Modification (a) | Repair step, run only after normal parsing fails, locates the real closing quote of each string field as the one followed by the next expected key (for keystrokes, `"duration"` or the closing brace) and escapes every quote before it. |
| Outcome (o) | Adds a recovery path for malformed calls; no post-edit task success rate is reported for this parser repair. |

Verbatim:

> `"keystrokes": "...FILE *f = fopen("model.bin", "rb");..."`
> "Its dependence on the model's output format is discussed in §F.5.1. The P3 record in §F.4 concerns a separate prompt intervention."

## F.2. How Does CRSI Adapt an Evolved Harness?
**Covers:** Appendix F.2 header (pp. 25–26)

- Case follows completion control across a benchmark change, with the policy fixed.
- Source RSI builds an execution check on TB2.1; target RSI inherits it and adds checks for solution quality on TB4.
- P5 records the source problem of premature completion; P8 adds a target diagnosis about solution quality.
- Both concern the inherited completion gate, but they are separate entries, with no explicit parent/refinement link.

## F.2.1. Source: Execution-Verified Completion (partial — chunk cuts off mid-section)
**Covers:** Appendix F.2.1 start (p. 26)

| Item | Detail |
|---|---|
| Task interface | "Configure a git server so that from my own machine I can `git clone user@server:/git/server`, commit hello.html, push, and then `curl http://server:8080/hello.html` shows 'hello world'." Four parts must compose: bare repository at `/git/server`, post-receive hook deploying to web root, SSH-reachable account named `user`, HTTP service on port 8080. Verifier runs outside the container and clones as `user` over SSH. |
| Observed failure | Agent configured repository, hook, and web server, read "I will set up login myself" as meaning the account would be provisioned externally, never created `user`; tested with pre-existing `ubuntu` account, saw local success, declared `task_complete: true`; SSH refused nonexistent user, push failed, page returned 404. |
| Seed harness gap | Completion check only asks the model to repeat its claim (simplified from `terminus_2.py`): first claim sets `_pending_completion = True` and asks confirmation; second claim terminates episode. Confirmation message asks about intent, not evidence: "Are you sure you want to mark the task as complete? ... If so, include `"task_complete": true` in your JSON response again." |
| Harness intervention | Completion-control middleware; source RSI built it over three accepted rounds: r6 new `execution_gating_interlock.py` (137 lines) wired into `terminus_2.py` — cross-turn state machine refusing completion when previous turn had parse error or no command executed, capped at three rejections; r8 also intercepts simulated multi-turn text, truncated output with discarded command blocks, completion after at most one real command (adds `terminus_json_plain_parser.py`); r10 detects terminal crashes, assertion failures, HTTP 404s, test errors at completion request (adds both prompt templates). By end of source RSI the file had grown to 275 lines. |
| Interlock logic (simplified, four rejection paths) | `check_completion_attempt`: never lock out a done task after max rejections; Case 0 terminal error → reject; Case A last turn had error and nothing ran → reject; Case B last turn discarded and nothing ran → reject; Case C total executed ≤ 1 and nothing ran → reject. Interlock enforces checks; prompt reminders provide additional guidance. |
| Reported outcome (cut off) | Chunk ends at "Reported task outcome. Successful rollouts increased from 1 to 5 out of 5 on" — the task name/completion is in the next chunk, not stated here. |

Verbatim:

> "Root cause: ending the episode is an agent privilege that requires no execution evidence."
> "The interlock tracks execution across turns and uses four rejection paths (simplified)"
> "By the end of source RSI the file had grown to 275 lines."

**Covers:** Appendix F.1.1–F.2.1, pp. 25–26 (chunk 13/17; F.2.1 outcome sentence truncated at page break, continued in next chunk).
