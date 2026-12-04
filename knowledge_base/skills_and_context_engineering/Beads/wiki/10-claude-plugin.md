> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .claude and .claude-plugin

**In one sentence:** The `.claude` directory configures Claude Code for working inside the beads repo (two safety hooks, a docs-writing skill, a test-running guide), and `.claude-plugin` declares a local marketplace that publishes the `beads` plugin.

## Key points

- Two `PreToolUse` hooks run on every `Bash` call: `block-gh-watch.sh` then `block-interactive-cmds.sh` (`.claude/settings.json:3-14`).
- `block-gh-watch.sh` denies `gh run watch` and `gh run list ... --watch`, because `gh run watch` polls every 3 seconds (1200 requests/hour) against a 5000/hour GitHub API limit (`.claude/hooks/block-gh-watch.sh:2-5`, `:9`).
- `block-interactive-cmds.sh` denies `cp`, `mv`, `rm` without `-f`, because macOS shells often alias them to `-i` and agents hang on the y/n prompt (`.claude/hooks/block-interactive-cmds.sh:2-9`, `:13-19`).
- Both hooks read the tool command from stdin with `jq -r '.tool_input.command'` and answer with `permissionDecision: "deny"` plus a reason telling the agent what to run instead (`block-gh-watch.sh:7`, `:10-17`; `block-interactive-cmds.sh:11`, `:20-26`).
- The `beads-docs` skill sets house rules for the Mintlify user docs under `docs/`: one canonical concept model, required terminology, prose and diagram conventions, and generated files edited only at their source (`.claude/skills/beads-docs/SKILL.md:2-16`, `:31`, `:69`, `:174`).
- Three reference files extend the skill: how to run a simplification pass, how to rename a concept, and the verification gates to run before docs work is done (`references/simplification.md:1-10`, `references/terminology.md:1-5`, `references/verification.md:1-4`).
- `.claude/test-strategy.md` tells Claude to always use `./scripts/test.sh` instead of `go test`, because compilation (180s) dominates execution (3.8s) (`.claude/test-strategy.md:6-8`, `:11-14`).
- `.claude-plugin/marketplace.json` defines `beads-marketplace` owned by Steve Yegge, with one plugin `beads` at source `./plugins/beads`, version `1.3.0` (`.claude-plugin/marketplace.json:2-14`).

---

## Hook registration: `.claude/settings.json`

Both hooks are attached to the `Bash` tool matcher on `PreToolUse` (`settings.json:3-7`):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-gh-watch.sh"
          },
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-interactive-cmds.sh"
          }
        ]
      }
    ]
  }
}
```

## Hook: `block-gh-watch.sh` (21 lines)

Purpose, from the header comment (`block-gh-watch.sh:2-5`): the GitHub API allows 5000 requests/hour; `gh run watch` polls every 3 seconds (1200 req/hr) and "has repeatedly exhausted the quota during releases, blocking all crew members for up to an hour."

```bash
COMMAND=$(jq -r '.tool_input.command' < /dev/stdin)

if echo "$COMMAND" | grep -qE 'gh run watch|gh run list.*--watch'; then
  jq -n '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: "BLOCKED: gh run watch polls every 3s and burns through the 5000/hr GitHub API rate limit. Use `gh run view <run-id>` for a single status check, or `sleep 600 && gh run view <id>` to wait and check once."
    }
  }'
  exit 0
fi

exit 0
```

(`block-gh-watch.sh:7-21`). Either way the script exits 0; blocking is expressed only through the JSON `deny` decision.

## Hook: `block-interactive-cmds.sh` (32 lines)

Problem and solution from the header (`block-interactive-cmds.sh:2-9`): macOS profiles often alias `cp`/`mv`/`rm` with `-i`, so agents "hang indefinitely waiting for y/n input they can't provide," observed "in multiple polecats during swarm operations." The hook blocks those commands unless `-f` or an alias bypass is present, and the agent can retry with `-f`.

```bash
for cmd in cp mv rm; do
  if echo "$COMMAND" | grep -qE "(^|[;&|] *)${cmd} " && \
     ! echo "$COMMAND" | grep -qE "(^|[;&|] *)${cmd} +-[a-eg-zA-Z]*f" && \
     ! echo "$COMMAND" | grep -qE "(command +${cmd}|/bin/${cmd}|/usr/bin/${cmd})" && \
     ! echo "$COMMAND" | grep -qE "(^|[;&|] *)\\\\${cmd} "; then
    jq -n --arg cmd "$cmd" '{ ... permissionDecision: "deny" ... }'
    exit 0
  fi
done
```

(`block-interactive-cmds.sh:13-29`; the `jq` body is abbreviated here, full text at `:20-26`.)

| Regex test (line) | Meaning |
|---|---|
| `(^|[;&|] *)${cmd} ` (16) | the command appears at the start or after `;`, `&`, `|` |
| `${cmd} +-[a-eg-zA-Z]*f` (17, negated) | a flag group containing `f` is present, so allow |
| `command ${cmd}`, `/bin/${cmd}`, `/usr/bin/${cmd}` (18, negated) | alias-bypass forms, so allow |
| `\\${cmd} ` (19, negated) | backslash-escaped form, so allow |

The deny reason tells the agent to use `<cmd> -f ...` or prefix with `command <cmd>` (`:24`).

## Skill: `beads-docs` (`SKILL.md`, 223 lines)

Frontmatter: `name: beads-docs`, with a description that triggers on any edit to `docs/` (the Mintlify site) or prose about beads (`SKILL.md:2-16`). Its audience is a **user** of beads; contributor material lives in `engdocs/` and `AGENTS.md` (`:26-29`).

| Section | Lines | Content |
|---|---|---|
| 1. The canonical model | 31 | concept table (bead, dependency, ready work, formula, proto, molecule, wisp, gate, sync, federation), with storage facts and the beads vs Gas City vocabulary warning |
| 2. Required terminology | 69 | use/not-this table |
| 3. Content stance | 88 | motivate before you mechanize; docs are not project history |
| 4. Information architecture | 103 | nav in `docs/docs.json`; every section has an index page |
| 5. Prose doctrine | 119 | convert to diagram/table/snippet/accordion; delete throat-clearing |
| 6. Emphasis and formatting | 145 | bold/italic rules, no body H1, root-relative links, MDX rules |
| 7. Diagrams | 159 | mermaid or Excalidraw pipeline |
| 8. Generated content | 174 | edit at the source |
| 9. Verify | 202 | run gates in `references/verification.md` |

Section 9 is cut off in the chunk (the file is 223 lines; the chunk notes "truncated, 983 more characters" after `go test ./test/docsync` at about line 205), so the remainder of section 9 is not covered here.

### Canonical model table (`SKILL.md:37-48`)

| Concept | Role | Key idea |
|---|---|---|
| bead (issue) | the unit of work | one tracked item with a hash ID (`bd-a1b2`), type, status, priority |
| dependency | ordering | `blocks` edges hide a bead until its blockers close; `parent-child`, `related`, `discovered-from` do not block |
| ready work | what `bd ready` computes | open beads with no open blockers, excluding in_progress, blocked, deferred, hooked |
| formula | workflow source | TOML/JSON DAG of steps; `bd cook` compiles it into a proto |
| proto | workflow template | template epic (label `template`) with `{{variables}}` |
| molecule | instantiated workflow | real beads poured via `bd mol pour` |
| wisp | ephemeral molecule | `bd mol wisp`; purged by `bd purge` |
| gate | async wait | closed by a human, timer, GitHub run/PR, or cross-rig bead |
| sync | cross-machine movement | Dolt push/pull over `refs/dolt/data`; `.beads/issues.jsonl` is a passive export |
| federation | cross-repo sync | peer-to-peer sharing across repos/organizations |

The pipeline: "**formula → (cook) → proto → (pour) → molecule** or **→ (wisp) → wisp**" (`SKILL.md:51-53`). Embedded mode (default `bd init`) stores data at `.beads/embeddeddolt/`; server mode (`bd init --server`) uses `.beads/dolt/` (`:54-57`).

### Generated content (`SKILL.md:174-200`)

Generated surfaces never hand-edited: `docs/cli-reference/*.md`, the CLI Reference pages array in `docs/docs.json`, and `docs/CLI_REFERENCE.md`. Change the Go `Short:`/`Long:`/`Example:` strings and run `./scripts/generate-cli-docs.sh`. `tools/docsmint` turns the vendor-neutral output of `bd help --docs-root` into Mintlify form. `docs/cli-docs.pin` names the release tag the docs describe, not main (`:183-197`).

### Terminology table excerpt (`SKILL.md:75-86`)

| Use this | Not this |
|---|---|
| bead / issue | "task", "ticket", "TODO item" as the unit's name |
| proto | "template" as a noun for the concept |
| molecule | "mol" in prose (`mol` is only the command literal) |
| gate | "barrier", "checkpoint", "lock" |
| sync = Dolt push/pull | export/import as a sync workflow |
| embedded mode / server mode | "local mode", "daemon mode" |
| hash ID | "random ID", "UUID" |

## Skill references

### `references/simplification.md` (85 lines)

A process for trimming docs "without dropping facts or drifting from the code" (`:1-10`). Goal: remove redundancy; "Word count is the output, not the target" (`:12-16`). Per-page loop (`:35-48`): measure with `wc -w`, find opportunities by carrier, apply, loss-check, fact-check, run gates (`go test ./test/docsync`, `make docs-dev`), preview then commit on approval. The loss-check separates intentional cuts from genuine losses (`:50-69`). The fact-check verifies CLI flags, config keys, paths and numeric defaults adversarially against `file:line` (`:71-85`).

### `references/terminology.md` (54 lines)

Rule: "rename the concept in prose; preserve every literal that reflects the actual program" (`:1-5`). Six-step discipline from survey to verification (`:11-40`). Settled literals (`:42-54`): `mol` is the command only, `template` is the proto label, `issue`/`bead` are both sanctioned, `.beads/issues.jsonl` is "always described as a passive export", and no pointer stubs at old paths (redirects live in `docs/docs.json`).

### `references/verification.md` (72 lines)

Gates ordered cheapest first (`:8-36`):

```bash
go test ./test/docsync
./scripts/generate-cli-docs.sh --check
./scripts/check-cli-docs-drift.sh
./scripts/check-doc-flags.sh ./bd
./scripts/check-doc-freshness.sh
make docs-dev              # or: ./mint.sh dev   -> http://localhost:3000
./mint.sh broken-links
```

Further principles: every code fence must be real, MDX validity, no body H1, and intact `Last reviewed:` / `Freshness source:` markers (`:38-51`). Moving or removing a page needs a redirect, repo-wide link rewrites, a fix to any path `bd` prints, and updated anchor text (`:53-69`). Images must be rasterized, looked at, and maintainer-approved before committing (`:71-72`).

## Test guide: `.claude/test-strategy.md` (104 lines)

Critical rules (`:6-25`): always use `./scripts/test.sh` rather than `go test` (it skips tests in `.test-skip`, uses a 3m default timeout); use `-run` to target tests; the bottleneck is compilation, not execution.

| Task | Command (`:90-98`) |
|---|---|
| Run all tests | `make test` or `./scripts/test.sh` |
| Test one package | `./scripts/test.sh ./cmd/bd/...` |
| Test one function | `./scripts/test.sh -run TestName` |
| Verbose output | `./scripts/test.sh -v` |
| Custom timeout | `./scripts/test.sh -timeout 10m` |
| Skip additional test | `./scripts/test.sh -skip TestFoo` |

Environment variables (`:75-88`): `TEST_TIMEOUT=5m`, `TEST_VERBOSE=1`, `TEST_RUN=TestSomething`.

When a test fails (`:45-60`): check `.test-skip`; if new, read the failure and run with `-v`; if unfixable, file a GitHub issue, add to `.test-skip` with the issue reference, and note it in the commit message.

Package size context (`:62-73`): `cmd/bd` has 41,696 lines, 205 files (82 test files), 313 tests, and about 180 seconds of compilation. Full docs are at `engdocs/TESTING.md`; known broken tests are GH issues #355 and #356 (final "Remember" section, `:99-104`).

## Plugin marketplace: `.claude-plugin/marketplace.json` (16 lines)

```json
{
  "name": "beads-marketplace",
  "description": "Local marketplace for beads plugin development",
  "owner": {
    "name": "Steve Yegge"
  },
  "plugins": [
    {
      "name": "beads",
      "source": "./plugins/beads",
      "description": "AI-supervised issue tracker for coding workflows",
      "version": "1.3.0"
    }
  ]
}
```

The marketplace lists exactly one plugin whose source is the repo's `./plugins/beads` directory (`marketplace.json:8-14`). The plugin's own contents are not part of this chunk.

**Covers:** `.claude/hooks/block-gh-watch.sh`, `.claude/hooks/block-interactive-cmds.sh`, `.claude/settings.json`, `.claude/skills/beads-docs/SKILL.md` (truncated near section 9, about 983 characters cut), `.claude/skills/beads-docs/references/{simplification,terminology,verification}.md`, `.claude/test-strategy.md`, `.claude-plugin/marketplace.json`.
