---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: darkrishabh/agent-skills-eval

### Q1. What is the core with_skill versus without_skill evaluation loop in agent-skills-eval?
> [!tip]- Answer
> Every eval prompt runs twice against the target model, once with the SKILL.md body loaded into context and once as a skill-stripped baseline, and a judge model grades both outputs against the same assertions. The side-by-side pass/fail report shows the measurable lift from the skill rather than assuming it helps. Without the --baseline flag only the with_skill arm runs, so no comparison is produced. See [[wiki/01-overview|Overview]].

### Q2. What does the CI workflow check on every pull request and push to main?
> [!tip]- Answer
> CI runs a matrix across Node 18, 20, and 22 with fail-fast disabled and contents read permission. Each job runs npm ci, npm run typecheck, npm test, and npm pack --dry-run to verify install, types, tests, and packability. The PR template requires the same npm test and npm pack --dry-run evidence under Validation. See [[wiki/02-github|.github]].

### Q3. What does benchmark.json contain under the artifact contract, and what does it leave out?
> [!tip]- Answer
> It carries only a run_summary object where with_skill and optional without_skill each hold pass_rate, time_seconds, and tokens as mean and stddev, plus an optional delta of with-skill mean minus baseline mean. Stats use equally-weighted completed runs, population stddev, and six-decimal rounding. It holds no per-case results, cost, sample counts, or pass/fail flag. See [[wiki/03-docs|Docs]].

### Q4. What does the basic-skill example fixture contain and what answer does it expect?
> [!tip]- Answer
> The fixture pairs a SKILL.md for summarizing small CSVs with an evals.json case top-revenue-month and a three-row revenue.csv of January/12, February/18, and March/15. The eval prompts for the highest-revenue month, attaches the CSV, and asserts the output names February and includes the value 18. The runner YAML scopes root to ./examples, enables baseline with strict validation, and sets deterministic temperature 0. See [[wiki/04-examples|Examples]].

### Q5. How does runEval inject the skill and resolve assertions and parameters?
> [!tip]- Answer
> runEval sends the rendered skill body as a system message only in with_skill mode and omits it in without_skill mode, persisting each mode under its own eval-slug/mode directory. Inference params merge with precedence caller args, then skill defaults, then eval-level params, with eval tools and tool_choice winning when present. Assertion grading falls back from assertions to a synthesized check on expected_output, or an empty list when neither exists. See [[wiki/05-src|src]].

### Q6. How does OpenAICompatibleProvider send requests and handle responses and retries?
> [!tip]- Answer
> It POSTs model, messages, tools, and tool_choice plus passthrough params to baseUrl/chat/completions, remapping max_tokens to max_completion_tokens for o-series and gpt-5 models. It parses usage into input and output tokens and tool_calls into function name plus arguments, and it retries failed requests twice with linear backoff. Caller-supplied params always win over constructor defaults such as temperature. See [[wiki/05-src|src]].

### Q7. How does the test suite verify isolation in the experimental native runtime?
> [!tip]- Answer
> The agent-runtime tests drive executeAgentRun with a fake probe/run adapter and prove parallel with_skill and without_skill modes start from matching task bytes while skill evals directories are stripped. They show verifier-created files cannot leak into target evidence or a sibling verifier copy, and verifier crashes leave the frozen snapshot intact. Target failures, cancellation, and timeouts retain partial trace and snapshot evidence while skipping verification. See [[wiki/06-test|Test]].

### Q8. What security reporting policy and user caution does SECURITY.md state?
> [!tip]- Answer
> Security fixes target only the latest published version, and reports must stay private via maintainer email or GitHub private reporting with affected version, reproduction steps, and impact. The policy warns the tool reads local skill files and sends prompts, selected file contents, and optional tool definitions to the configured provider. Users are directed to review skills and eval files before running them against sensitive workspaces. See [[wiki/07-top-level-files|top-level-files]].

### Q9. Your skill shows equal pass rates with and without the skill across repeated runs — should you ship it as an improvement?
> [!tip]- Answer
> No, you should not ship it as a proven improvement because the baseline comparison shows zero measured lift despite the extra context cost. I recommend keeping it out of production, strengthening the skill instructions or eval difficulty, and re-running with baseline until with_skill reliably beats without_skill. Treat the current result as ungraded rather than proof of quality. See [[wiki/01-overview|Overview]].
