> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Package Layout, Verification, and Review Process
**In one sentence:** The chunk specifies the SkillsBench task package layout, task.md configuration, deterministic test-script verification with binary rewards, and the multi-stage PR review and CI pipeline that admitted 87 of 400 candidate tasks.
## Key points
- Each task package contains a `Dockerfile`, `skills/<skill-name>/SKILL.md` with optional `scripts/` and `references/`, `oracle/solve.sh` that must pass 100%, and `verifier/test.sh` plus `test_outputs.py`.
- Task configuration lives in the YAML frontmatter of `task.md` with `schema_version: "1.3"`, controlled `difficulty` (easy | medium | hard), resource limits of 1–4 CPUs, 2048–10240 MB memory, and 10240 MB standard storage.
- Verification uses pytest with CTRF output in 85 of 87 tasks (the remaining two drive a Python checker script directly), and a task passes if and only if all assertions in `test_outputs.py` succeed, writing reward 1 or 0 to `/logs/verifier/reward.txt`.
- Of 400 candidate submissions from 142 contributors, 87 tasks passed all review stages and are included in the benchmark inventory, a 22% acceptance rate.
- Review is three-stage — automated CI (structural validation, oracle execution requiring 100% pass, GPTZero AI-detection screening), maintainer review with with- and without-Skills benchmark experiments, and a structured benchmark report ending in approve, major changes needed, or reject.
- Contributor and maintainer rules require human-written task.md (GPTZero plus human review), error-free generalizable Skills, deterministic programmatic assertions with no LLM-as-judge, fewer than 10 tests unless justified, and composable tasks exercising 3–6 Skills without naming which Skills to use.
---
## Package layout
**Covers:** Appendix B package listing (p. 15)

| Path | Role stated in chunk |
|---|---|
| `Dockerfile` | Container setup |
| `skills/<skill-name>/SKILL.md` | Required per skill (absent in no-Skills condition) |
| `skills/<skill-name>/scripts/` | Optional executable code |
| `skills/<skill-name>/references/` | Optional reference documentation |
| `oracle/solve.sh` | Oracle solution (must pass 100%) |
| `verifier/test.sh` | Runs pytest inside the container |
| `verifier/test_outputs.py` | Programmatic assertions |

## Task configuration (B.2)
**Covers:** B.2 Task Configuration frontmatter

> "Each task specifies metadata and resource limits in the YAML frontmatter of task.md; the task instruction is the document body (Appendix C)"

```yaml
schema_version: "1.3"
metadata:
  author_name: Contributor Name
  author_email: email@example.com
  difficulty: medium          # easy | medium | hard
  category: finance-economics
  tags: [pandas, data-analysis, spreadsheet]
verifier:
  type: test-script
agent: {}
environment:
  network_mode: no-network
  cpus: 1                     # 1-4 cores
  memory_mb: 4096             # 2048-10240 MB
  storage_mb: 10240           # 10 GB standard
```

## Verification infrastructure (B.3)
**Covers:** B.3 Verification Infrastructure

> "Verification typically uses pytest with the CTRF (Common Test Report Format) output (85 of 87 tasks; the remaining two drive a Python checker script directly); every task's test.sh writes its reward to /logs/verifier/reward.txt."

Canonical `test.sh` quoted verbatim from chunk:

```bash
#!/bin/bash
pip3 install --break-system-packages pytest pytest-json-ctrf
mkdir -p /logs/verifier
pytest --ctrf /logs/verifier/ctrf.json \
           /verifier/test_outputs.py -rA -v
if [ $? -eq 0 ]; then
   echo 1 > /logs/verifier/reward.txt
else
   echo 0 > /logs/verifier/reward.txt
fi
exit 0
```

> "A task passes if and only if all assertions in test_outputs.py succeed (reward = 1); otherwise the verifier records a fail (reward = 0)."

## PR review process (B.4)
**Covers:** B.4 PR Review Process

1. Automated CI: structural validation (`bench tasks check`), oracle execution (`bench eval create –agent oracle`, must pass 100%), and AI-detection screening (GPTZero) on the task.md instruction body.
2. Maintainer review: evaluates data validity, task realism, oracle quality, Skill quality, and anti-cheating robustness; reviewers run benchmark experiments with and without Skills across multiple agents.
3. Benchmark report: documents oracle results, agent pass rates with and without Skills, failure analysis, and a final verdict (approve, major changes needed, or reject).
4. Outcome: "Of 400 candidate submissions from 142 contributors, 87 tasks passed all review stages and are included in the current benchmark inventory (22% acceptance rate)."

## Contributor checklist (B.5)
**Covers:** B.5 Contributor Checklist

- Task.md instruction is human-written (not model-generated); verified via GPTZero and human review.
- Skills are error-free, factually correct, and generalizable to similar tasks.
- Task is realistic and grounded in professional workflows.
- Task requires domain knowledge and is significantly easier with Skills.
- Outputs are deterministic and verifiable with programmatic assertions.
- Test count is below 10 unless justified; tests cover distinct criteria.
- Oracle solution passes 100% (`bench eval create –agent oracle`).
- Task tested with agent both with and without Skills.

## Maintainer review policy (B.6)
**Covers:** B.6 Maintainer Review Policy — seven criteria

1. AI detection: GPTZero plus human review; PRs with intentional grammar errors designed to circumvent AI detectors are closed.
2. Data quality: real-world and appropriately complex; AI-generated or toy data is rejected.
3. Task validity: grounded in realistic professional scenarios; artificially inflated complexity is rejected.
4. Oracle quality: simple solutions (e.g., an Excel formula or short script) are preferred over over-engineered implementations.
5. Author history: authors flagged multiple times across PRs are closed automatically.
6. Test parsimony: fewer than 10 test cases unless justified; tests cover distinct criteria.
7. Multimodal verification: for audio, PPTX, video, and PDF tasks, maintainers personally inspect agent output beyond programmatic assertions.

## Automated CI pipeline (B.7)
**Covers:** B.7 Automated CI Pipeline

- Structural validation (`bench tasks check`): required files exist, task.md frontmatter schema valid, Dockerfile builds, test structure correct.
- Oracle execution (`bench eval create –agent oracle`): runs oracle end-to-end and requires 100% test pass rate.
- AI-detection screening: GPTZero on the task.md instruction body.
- LLM-backed quality checks: behavior consistency between instructions and tests, anti-cheating measures, pinned dependency checks, typo detection, and hardcoded solution detection.

## Benchmark report template (B.8)
**Covers:** B.8 Benchmark Report Template

1. Task metadata: name, category, difficulty, tags, description, Skills provided, key requirements.
2. Oracle results: pass/fail status, reward, tests passed, timing.
3. Agent results: pass rates per agent-model combination, with and without Skills, including execution time.
4. Skills impact: quantified with-Skills vs. without-Skills comparison per agent.
5. Failure analysis: per-test breakdown including actual vs. expected output, root cause, and trajectory evidence.
6. Recommendation: one of `APPROVE`, `APPROVE WITH CAVEATS`, `MAJOR CHANGES NEEDED`, or `REJECT`.

## Review lifecycle (B.9)
**Covers:** B.9 Review Lifecycle

1. `WIP` → `Need review`: author signals readiness.
2. `Need review` → `Reviewing`: maintainer begins active review and benchmark experiments.
3. `Reviewing` → `Change requested` / `Major change needed` / `Critical change needed`: issues identified.
4. `Change requested` → `Take another look`: author responds after changes.
5. `Ready to merge` → `Good task`: all reviews passed; task included in benchmark.
6. Critical changes include unrealistic scenarios, AI-generated instructions, or synthetic data; major changes include incorrect tests, unreliable verifiers, or poor Skill quality requiring re-evaluation.

## Task quality criteria (B.10)
**Covers:** B.10 Task Quality Criteria

- Realistic: grounded in professional workflows people in that domain actually perform.
- Skill-dependent: significantly easier with Skills than without — tasks solvable without procedural guidance are rejected.
- Verifiable: deterministic outputs testable with programmatic assertions; LLM-as-judge is not used.
- Composable: tasks should exercise 3–6 Skills together; instructions never reference which Skills to use.
- Test parsimony: fewer than 10 test cases unless justified; tests cover distinct criteria.

## The task.md standard and document structure (C, C.1)
**Covers:** Appendix C through C.1 Document Structure (p. 18)

> "The task.md standard therefore packages a task as a single schema-validated document—YAML frontmatter for configuration, Markdown body for the task instruction—together with runtime directories named for their roles (verifier/, oracle/), so that all 87 evaluated tasks load through one parser."

- Every pass rate in the paper comes from the deterministic test-script verifier; the standard is strictly more expressive than SkillsBench requires and defines verifier strategies the benchmark deliberately does not use (Table 4).
- Enforcement properties hold in the open-sourced SkillsBench reference harness [BenchFlow team, 2026] and are covered by its test suite; the standard is also supported by the AgentBeats platform (`https://agentbeats.dev/Yiminnn/skillsbench-agentbeats`).
- task.md extends Harbor's containerized framework by merging configuration and instruction files into one schema-validated document, adding controlled metadata and explicit verifier strategies, and renaming `solution/` and `tests/` to `oracle/` and `verifier/`, to support the self-generated Skills condition with two isolated agent sessions (creator and clean solver).
- `task.md` is a Markdown file whose YAML frontmatter is the configuration and whose body after the closing delimiter is the instruction; the schema is strict at the top level (unknown keys rejected at parse time) while the free-form metadata block is open by design.
- Example frontmatter in chunk: `schema_version: "1.3"`, `metadata` with `difficulty: medium`, `category: finance-economics`, `task_type: [analysis]`, `tags: [pandas, spreadsheet]`, `environment` with `network_mode: no-network`, `cpus: 1`, `memory_mb: 4096`, `storage_mb: 10240`, `agent: {}`, `verifier: {type: test-script}`, `oracle: {}`; body pattern quoted as "You are given ... produce ... in /app/out.json."

**Covers:** B.2–C.1; plan slug 08-bin-bash (Skill script content example / bash script artifact); chunk pages 15–18.
