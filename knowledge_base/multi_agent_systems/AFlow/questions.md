---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: FoundationAgents/AFlow

### Q1. What problem does AFlow solve, and what are its five framework components?

> [!tip]- Answer
> AFlow replaces manual agentic-workflow development with machine search, running Monte Carlo tree search over a code-represented workflow space. A Node is the basic LLM-invocation unit, an Operator is a predefined combination of Nodes such as Generate, Review, or Ensemble, and a Workflow is a sequence of nodes connected by edges. The Optimizer iteratively selects, expands, evaluates, and updates workflows while the Evaluator scores them to guide the search. See [[wiki/01-overview|Overview]].

### Q2. What must a custom benchmark implement, and how does the BaseBenchmark lifecycle run?

> [!tip]- Answer
> Every benchmark subclasses BaseBenchmark and implements evaluate_problem, calculate_score, and get_result_columns, then registers its name in evaluator.py and optimizer.py. BaseBenchmark loads JSONL data with optional index filtering, fans out per-problem evaluation through a graph callable with asyncio semaphore concurrency, and writes scored CSVs plus mismatch logs. The run_evaluation path scores only va_list indices while run_baseline scores all data and logs average cost. See [[wiki/02-benchmarks|Benchmarks]].

### Q3. How do math, text/QA, and code benchmarks score predictions differently?

> [!tip]- Answer
> Math benchmarks extract the last boxed answer and compare with numeric isclose, normalized-string, and SymPy symbolic equality, while GSM8K extracts the last number and requires absolute error within 1e-6. Text/QA benchmarks use either normalized exact-match or Counter-overlap token-F1, with DROP taking the max over pipe-separated references. Code benchmarks sanitize the solution, execute tests with timeouts, and score 1.0 only on PASS or all-tests-passed. See [[wiki/02-benchmarks|Benchmarks]].

### Q4. What does config/config2.example.yaml define?

> [!tip]- Answer
> The file is the whole LLM-endpoint template under a single top-level models mapping with two placeholder entries keyed as "<model_name>". Each entry sets api_type openai with azure, ollama, and groq noted as alternatives, plus base_url and api_key placeholders. Each entry pins temperature to 0 for deterministic output, with the first entry commenting gpt-4-turbo or gpt-3.5-turbo as examples. See [[wiki/03-config|Config]].

### Q5. How does the data provisioning pipeline download and extract datasets?

> [!tip]- Answer
> download_file streams the archive with requests in 1024-byte blocks under a tqdm bar, and extract_tar_gz opens it with tarfile and extracts to the target path. process_dataset skips work when the extract path exists unless force is true, reuses a cached archive when present, then extracts and deletes the archive. The datasets_to_download registry holds exactly two Google Drive entries, datasets to data/datasets and results to data/results, processed by download with per-dataset skip-or-force logic. See [[wiki/04-data|Data]].

### Q6. How do AsyncLLM, formatters, and operators fit together in the scripts runtime?

> [!tip]- Answer
> AsyncLLM centralizes LLM access via LLMConfig and LLMsConfig with per-call token and cost tracking in TokenUsageTracker, resolvable from a config object, model-name string, or dict. Output shape is enforced by formatters: XmlFormatter for tagged fields, CodeFormatter for fenced Python with sanitization, and TextFormatter as pass-through. Operators such as Custom, AnswerGenerate, CustomCodeGenerate, ScEnsemble, Programmer, and Test build on Operator._fill_node with xml_fill, code_fill, or single_fill modes. See [[wiki/05-scripts|Scripts]].

### Q7. How does the MCTS-style Optimizer search the workflow space?

> [!tip]- Answer
> The Optimizer loops up to max_rounds, sampling a parent round via top-round scores, reading its graph.py and prompt.py, and asking the optimizer LLM for a single-modification graph via a structured prompt. Each proposal is validated repeatedly by EvaluationUtils, recorded with success and failure experience, and duplicate modifications are rejected. Search stops on ConvergenceUtils comparing successive top-k mean scores over consecutive rounds when check_convergence is enabled. See [[wiki/05-scripts|Scripts]].

### Q8. What does the workspace tree store, and how do round_1 workflows differ by task type?

> [!tip]- Answer
> Workspace holds 36 files in six per-dataset groups for DROP, GSM8K, HotpotQA, HumanEval, MATH, and MBPP, each with round_1 graph and prompt plus a template of operators, prompts, schemas, and an operator.json manifest. QA and math round_1 workflows are single-Custom pass-throughs calling custom with empty instruction, while HumanEval and MBPP wire Custom plus CustomCodeGenerate with an entry_point argument. All round_1 prompt.py files are identical commented-out stubs, and templates add Programmer loops for math or Test reflection loops for code. See [[wiki/06-workspace|Workspace]].

### Q9. How do you launch, reproduce, and keep AFlow runs clean from the repository root?

> [!tip]- Answer
> run.py is the optimization entrypoint with ExperimentConfig per dataset and CLI flags including required dataset, sample default 4, max_rounds default 20, and separate optimizer and executor model names. Its main block resolves both model configs, downloads datasets, constructs the Optimizer, and calls optimize Graph mode. run_baseline.py replays frozen workspace workflows for comparison under pinned requirements.txt dependencies, while gitignore excludes local config, logs, datasets, workspace outputs, caches, and JSON results. See [[wiki/07-top-level-files|Top-level-files]].

### Q10. Evaluation: Should a team adopt AFlow to auto-optimize task workflows, and what should they verify first?

> [!tip]- Answer
> Adopt it as an experiment harness, not a drop-in optimizer, because search quality depends on endpoint config, dataset provisioning, benchmark scoring, and repeated validation cost. First reproduce a supported dataset via run.py with pinned dependencies, confirm the config template and download pipeline work, and compare optimized workspace rounds against the run_baseline.py baselines. Only extend to custom tasks after implementing and registering a correct BaseBenchmark subclass with matching scoring. See [[wiki/01-overview|Overview]] and [[wiki/07-top-level-files|Top-level-files]].
