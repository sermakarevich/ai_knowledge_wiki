> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Applications
**In one sentence:** `applications/` is the example-app layer that turns the `masfactory` graph primitives into runnable multi-agent reproductions, benchmarks, and product pipelines.
## Key points
- DMAD_MAS runs a 3-strategy vision debate (IO / CCoT / DDCoT) inside a `Loop` with `max_iterations=3` and a `RootGraph` named `DMAD`, selecting `LoopD` vs `LoopD_MMVET` per dataset in `make_graph(dataset)` (applications/DMAD_MAS/graph.py:235, applications/DMAD_MAS/graph.py:260).
- DMAD_MAS entry `main.py` takes `--dataset` (default `ScienceQA`) and `--num_items` (default `-1`) and invokes the graph with `{"question": item, "image_path": image_path}`, then shards per-round answers into `*-io.json` / `*-ccot.json` / `*-ddcot.json` (applications/DMAD_MAS/main.py:15, applications/DMAD_MAS/main.py:92).
- DMAD_MAS scoring is split between regex answer extraction plus majority-vote accuracy (`extract_answer`, `calculate_consistency_acc`) for ScienceQA and a GPT judge (`_eval_select_best`, `align_mmvet`) plus `mm-vet_evaluator.py` for mm-vet (applications/DMAD_MAS/record.py:23, applications/DMAD_MAS/record.py:78, applications/DMAD_MAS/record.py:172).
- AgentVerse ports upstream AgentVerse as YAML-configured `tasksolving/` reproductions plus `simulation/` / `simulations/` dialogue worlds, with shared decision/executor components and per-task `run.py` CLIs (applications/agentverse/README.md:5, applications/agentverse/README.md:20).
- CAMEL builds an AI-User / AI-Assistant role-play loop via `create_camel_role_playing_workflow(model, max_conversation_turns=50, word_limit=50, tools, use_task_specify=True)`, driven by `TASK_SPECIFY_PROMPT`, `ROLE_GENERATION_PROMPT`, `ASSISTANT_PROMPT`, `USER_PROMPT` and terminated with `<CAMEL_TASK_DONE>` (applications/camel/workflow.py:51, applications/camel/prompts.py:4, applications/camel/prompts.py:95).
- ChatDev-family apps (`chatdev`, `chatdev_lite`, `chatdev_lite_vibegraph`) chain phased software-company roles (DemandAnalysis / LanguageChoose / Coding / Review / Test) over `PhaseConfig.json` / `RoleConfig.json` / `ChatChainConfig.json`, with `chatdev_lite_vibegraph` replacing hand-wired phases with build-instruction-driven generation (applications/chatdev/workflow/main.py:8, applications/chatdev_lite_vibegraph/workflow.py:1).
- LATS / MapCoder / MetaGPT / HuggingGPT2 are planner-executor reproductions with explicit search controls: LATS `--max_iters` / `--number_of_tests`, MapCoder `--k` / `--t`, HuggingGPT2 `user_input` + `--config` (applications/lats/main.py:54, applications/mapcoder/main.py:58, applications/hugggpt2/main.py:33).
- Doc/deck and ops pipelines (`nowwhat` daily-digest, `ohnoppt` outline→HTML→PPTX, `browser_game_agent`, `clawcanvas`, `ddo`, `llm_discussion`, `sparse_mad_reproduction`, `maas_reproduction`) pair agent graphs with tool files, staged review loops, and eval harnesses rather than single-turn prompting (applications/ohnoppt/README.md:15, applications/nowwhat/workflows/daily_digest/workflow.py:1).
---
## DMAD_MAS — diverse multi-agent debate on ScienceQA / mm-vet
Reproduces ICLR-2025 DMAD with three parallel reasoning strategies debated over 3 rounds (applications/DMAD_MAS/README.md:1, applications/DMAD_MAS/README.md:88).

Verbatim graph skeleton (applications/DMAD_MAS/graph.py:1):
```
from masfactory import RootGraph, Loop, Agent, CustomNode, NodeTemplate
from masfactory.core.multimodal import ImageAsset
```
Verbatim strategy index + loop shape (applications/DMAD_MAS/graph.py:65, applications/DMAD_MAS/graph.py:235):
```
STRATEGY_INDICES = {"io": 0, "ccot": 1, "ddcot": 2}
```
```
LoopD = NodeTemplate(
    Loop, max_iterations=3, attributes=_LOOP_ATTRS,
```
Dataset switch (applications/DMAD_MAS/graph.py:260):
```
def make_graph(dataset="ScienceQA"):
    """Create a RootGraph with the appropriate agent set for the dataset."""
    loop = LoopD_MMVET if dataset == "mm-vet" else LoopD
    return RootGraph(name="DMAD", nodes=[("debate_round", loop)], edges=_ROOT_EDGES)
```
Prompt plumbing uses `build_debate_prompts` (`PromptBuilder`) and `collect_debate_answers` (`AnswerCollector`) with keys `io_prompt`, `ccot_step1_prompt`, `ccot_step2_prompt`, `ddcot_step1_prompt`, `ddcot_step2_prompt`, `question_image`, `all_answers` (applications/DMAD_MAS/graph.py:107, applications/DMAD_MAS/graph.py:150).

| CLI flag | Default | Meaning |
|---|---|---|
| `--dataset` | `ScienceQA` | `ScienceQA` uses letter answers; `mm-vet` uses open-ended judge flow (applications/DMAD_MAS/main.py:15) |
| `--num_items` | `-1` | `-1` = all items; `>0` truncates dataset (applications/DMAD_MAS/main.py:16) |

Prompt keys enforced per agent (applications/DMAD_MAS/prompts.py:1, applications/DMAD_MAS/prompts.py:12, applications/DMAD_MAS/prompts.py:102):

| Constant | Output key | Job |
|---|---|---|
| `IO_INSTRUCTIONS` | `io_answer` | direct answer, `The answer is X` |
| `CCOT_STEP1_INSTRUCTIONS` | `scene_graph` | objects / attributes / relationships JSON only |
| `CCOT_STEP2_INSTRUCTIONS` | `ccot_answer` | answer from scene graph |
| `DDCOT_STEP1_INSTRUCTIONS` | `sub_questions` | decompose into sub-Q/A, no final answer |
| `DDCOT_STEP2_INSTRUCTIONS` | `ddcot_answer` | synthesize sub-answers |
| `OTHER_ANSWERS_PREFIX` / `OTHER_ANSWERS_SUFFIX` | — | wraps prior-round rival answers as debate context |
| `*_MMVET` variants | same keys | open-ended wording, no `The answer is X` |

Eval entry points (applications/DMAD_MAS/record.py:23, applications/DMAD_MAS/record.py:78, applications/DMAD_MAS/record.py:172):
```
def extract_answer(output=None, dataset="ScienceQA"):
def calculate_consistency_acc(dataset="ScienceQA", reasoning="DMAD",
                               split="test", num=3, agents=3, rounds=3):
def align_mmvet(dataset="mm-vet", reasoning="DMAD", agents=3, rounds=3):
```
Model config is env-driven with default `gpt-4o-mini` (applications/DMAD_MAS/model.py:1):
```
model = OpenAIModel(
    api_key=os.getenv("OPENAI_API_KEY", ""),
    base_url=os.getenv("OPENAI_BASE_URL") or None,
    model_name=os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini"),
)
```

## AgentVerse port — tasksolving + simulations
Standardized port of `https://github.com/OpenBMB/AgentVerse` under `applications/agentverse/...` (applications/agentverse/README.md:13).

Verbatim layout (applications/agentverse/README.md:20):
```
applications/agentverse/
├── assets/                      # configs/data/output (data/output should be gitignored)
│   ├── configs/                 # YAML configs (used by some workflows)
│   ├── data/                    # datasets (HumanEval / SRDD / BigCodeBench / GAIA attachments, etc.)
│   └── output/                  # run outputs (should not be committed)
├── components/                  # reusable components (decision graphs, pipelines, executors, etc.)
├── tasksolving/                 # task reproductions
├── simulation/                  # simulations with `run.py` entry points
├── simulations/                 # alternative simulation implementations (directly runnable)
├── formatters.py                # output parsing/formatting helpers
└── utils.py                     # debug hooks and small utilities
```
Reusable decision components (all under `applications/agentverse/components/`): `agentverse_brainstorming_decision.py`, `agentverse_central_decision.py`, `agentverse_concurrent_decision.py`, `agentverse_horizontal_decision.py`, `agentverse_vertical_decision.py`, `agentverse_vertical_solver_first.py`, plus `executors/coverage_test.py`, `executors/none_executor.py` and `tasksolving/tasksolving_pipeline_graph.py` (applications/agentverse/components/agentverse_brainstorming_decision.py:1, applications/agentverse/components/tasksolving/tasksolving_pipeline_graph.py:1).
Per-task runners take `--task`, `--model`, `--max-turn`, `--max-inner-turns`, `--num-critics`, `--output-dir`; workflow-only builders (`srdd_code_gen`, `big_code_bench_gen`, `gpqa_solve`, `mmlu_pro_reasoning`, `gaia_solve`) expose `build_*_graph(config)` instead of `run.py` (applications/agentverse/README.md:58, applications/agentverse/README.md:134).
Representative YAML knobs from `brainstorming.yaml` (applications/agentverse/assets/configs/brainstorming.yaml:1):

| Key | Value | Role |
|---|---|---|
| `cnt_agents` | `4` | experts recruited per round |
| `max_turn` | `3` | outer discuss→evaluate turns |
| `max_inner_turns` | `0` | critic inner discussion rounds |
| `decision_maker.type` | `brainstorming` | selects brainstorming decision component |
| `executor.type` | `none` | no code execution for idea tasks |
| `evaluator` dims | Comprehensiveness / Detailedness / Feasibility / Novelty | 0–9 scoring + one-line advice |

## CAMEL — AI-User / AI-Assistant role play + benchmark evals
Entry defaults to `Create an sample adder by using python` with `max_conversation_turns=40` and `graph.invoke({"task": user_task})` (applications/camel/main.py:31, applications/camel/main.py:50).
Workflow factory signature (applications/camel/workflow.py:51):
```
def create_camel_role_playing_workflow(
    model: Optional[OpenAIModel] = None,
    max_conversation_turns: int = 50,
    word_limit: int = 50,
    tools: Optional[list] = None,
    use_task_specify: bool = True,
) -> RootGraph:
```
Prompt constants (applications/camel/prompts.py:4): `TASK_SPECIFY_PROMPT` (`{task}`, `{word_limit}`), `ROLE_GENERATION_PROMPT` (`assistant_role` / `user_role` JSON), `ASSISTANT_PROMPT` (`Solution: <YOUR_SOLUTION>`, must re-emit full final code), `USER_PROMPT` (two instruction formats, ends with `Input: None` or `Input: <YOUR_INPUT>`, completion token `<CAMEL_TASK_DONE>`).
Results persist via `save_conversation_result(user_task, result, output_dir)` to `outputs/camel_conversation_<timestamp>.txt` (applications/camel/result_writer.py:14).
Per-benchmark harnesses under `applications/camel/bigcodebench/`, `commongen/`, `eval/` (HumanEval), `gaia/`, `gpqa/`, `livecodebench/`, `mbpp/`, `mmlu-pro/`, `srdd/` each pair `eval_*.py` + `code_extractor.py` / `answer_extractor.py` + `prompts.py` (applications/camel/bigcodebench/eval_bigcodebench.py:1, applications/camel/eval/eval_humaneval.py:1, applications/camel/gpqa/eval_gpqa.py:1).

## ChatDev family — phased software company
`chatdev` wires `DemandAnalysisPhase → LanguageChoosePhase → CodingPhase → CodeCompletePhase → CodeReviewCommentPhase → CodeReviewModificationPhase → TestErrorSummaryPhase → TestModificationPhase → EnvironmentDocPhase` over `PhaseConfig.json`, `RoleConfig.json`, `ChatChainConfig.json`, with `composed_phase.py` grouping code-complete / review / test blocks and `main.aml` (518 lines) plus `pure_aml/` as the declarative alternative (applications/chatdev/workflow/main.py:8, applications/chatdev/assets/config/PhaseConfig.json:1, applications/chatdev/workflow/main.aml:1).
CLI (applications/chatdev/workflow/main.py:13):

| Flag | Default |
|---|---|
| `--org` | `DefaultOrganization` |
| `--task` | `Develop a basic Gomoku game.` |
| `--name` | `Gomoku` |
| `--model` | `gpt-4o-mini` |
| `--api_key` / `--base_url` | env `OPENAI_API_KEY` / `BASE_URL` |

`chatdev_lite` keeps the same config trio with lighter `lite_phase.py` + `tools.py`; `chatdev_lite_vibegraph` adds `assets/build_instructions/*.txt` phase briefs, cached `assets/cache/graph_design/*.json` designs, and `tools.py` (`codes_check_and_processing_tool`, `run_tests_tool`) consumed by `workflow.py` (applications/chatdev_lite/components/lite_phase.py:1, applications/chatdev_lite_vibegraph/assets/build_instructions/coding_phase.txt:1, applications/chatdev_lite_vibegraph/tools.py:1).

## LATS / MapCoder / HuggingGPT2 / MetaGPT — planning and tree search
LATS CLI (applications/lats/main.py:54): `--dataset`, `--max_iters` (default `LATS_MAX_ITERS`), `--number_of_tests` (default `NUMBER_OF_TESTS`), `--limit` (`0` = all), `--print-code`, `--log`; loop is `build_graph()` + `run_one_problem(problem, g, internal_tests, max_iters, number_of_tests)` over `components/agents.py` + `components/tree.py` + `workflows/graph.py` + `workflows/controller.py` (applications/lats/workflows/graph.py:1).
MapCoder CLI (applications/mapcoder/main.py:58): `--dataset` (required), `--limit` (default `10`), `--k` (plans, default `3`), `--t` (debug attempts, default `3`), `--language` (default `Python3`), `--verbose`; graph is `build_graph(model, k, t)` over `components/planning.py`, `coding.py`, `debugging.py`, `retrieval.py`, `tester.py` (applications/mapcoder/workflows/graph.py:1, applications/mapcoder/components/planning.py:1).
HuggingGPT2 CLI (applications/hugggpt2/main.py:33): positional `user_input` (default `Generate a game with UI, including images and code`) + `--config` (default `config.yaml`); invoke keys are `{"user_input": ..., "context": ""}` and stages are task-parse (`PARSE_TASK_TPROMPT` / `PARSE_TASK_PROMPT`) → model-select (`CHOOSE_MODEL_TPROMPT` / `CHOOSE_MODEL_PROMPT`) → execute (`adapters/`) → respond (`RESPONSE_RESULTS_TPROMPT` / `RESPONSE_RESULTS_PROMPT`) (applications/hugggpt2/prompts.py:17, applications/hugggpt2/workflow.py:1).
MetaGPT `software_company/` runs `run.py` → `software_company.py` → `dev_loop.py` (842 lines) → `components.py` (1979 lines) with `tools.py` helpers (applications/metagpt/software_company/run.py:1, applications/metagpt/software_company/dev_loop.py:1).

## Debate / consultation / sparse topologies
`multiagentesc/` runs ESConv emotional-support dialogs (`dataset/ESConv.json`, first 3 samples) with `SentenceTransformerEmbedder(model_name="all-roberta-large-v1")`, `build_dataset` / `build_retriever`, `create_workflow(model)` and `process(message, attributes, model, graphs, utils)` over `components/debate.py`, `reflect.py`, `strategy_discussion.py` plus a `PlainTextFormatter` patch that strips MASFactory JSON wrapping (applications/multiagentesc/main.py:19, applications/multiagentesc/patch_masfactory.py:1, applications/multiagentesc/workflow.py:1).
`sparse_mad_reproduction/` compares debate topologies via `sparse_mad/topology.py`, `voting.py`, `metrics.py`, `datasets.py`, `hf_datasets.py`, `dry_runner.py` / `llm_runner.py`, `experiment.py`, `workflow.py`, `visual_workflow.py` and `examples/run_dry_demo.py`, `run_llm_demo.py`, `compare_topologies.py` (applications/sparse_mad_reproduction/sparse_mad/workflow.py:1, applications/sparse_mad_reproduction/sparse_mad/topology.py:1).
`ddo/` (diagnostic-decision flow) splits into `graphs/g_consultation.py`, `g_confidence_estimation.py`, `g_response_simulation.py`, `g_actions_generation_and_selection.py` with `runtime/bootstrap.py`, `config_types.py`, `openai_retry.py`, `services/policy*.py`, `state_model/state.py`, `configs/config.yaml` (applications/ddo/ddo/graphs/g_consultation.py:1, applications/ddo/configs/config.yaml:1).
`llm_discussion/` ships AUT / Scientific / Instances / Similarities JSON datasets plus `Evaluation/auto_grade_final.py` and `eval_functions/eval_criterion.py` / `eval_prompts.py` (applications/llm_discussion/Datasets/README.md:1, applications/llm_discussion/Evaluation/auto_grade_final.py:1).
`maas_reproduction/` reproduces MaaS operator search with `components/operators/*` (`sc_ensemble_graph`, `multi_generate_cot_graph`, `programmer_graph`, `humaneval_test_graph`), `architecture_exec_graph/`, `operator_dispatch_loop/`, `native_bootstrap_graph/`, `benchmark_completion_graph/` and runtime `bootstrap.py` / `dataset_runner.py` / `checkpoint_manager.py` over `benchmarks/gsm8k.py`, `humaneval.py`, `math.py` (applications/maas_reproduction/components/operators/registry.py:1, applications/maas_reproduction/maas_reproduction/runtime/bootstrap.py:1).

## Browser / canvas / doc products
`browser_game_agent/` is a phased browser-game builder: `components/phases.py`, `memory_store.py`, `retrieval.py`, `schemas.py`, `tools.py` (804 lines), `workflow/graphs.py` (770 lines) + `pipeline.py` (600 lines), `server/app.py` + `server/static/{app.js, index.html, style.css}`, `assets/config/{PhaseConfig,RoleConfig}.json` (applications/browser_game_agent/workflow/graphs.py:1, applications/browser_game_agent/components/tools.py:1, applications/browser_game_agent/README.md:1).
`clawcanvas/` is a canvas skill-authoring product: FastAPI `backend/clawcanvas_backend/{app, compiler, schema, validation, runtime_bindings, key_pool, ai_authoring, skill_packager}.py` plus a Vue/Vite `frontend/src/{App.vue, components/*, composables/useClawCanvas.js, composables/useI18n.js}` (applications/clawcanvas/backend/clawcanvas_backend/app.py:1, applications/clawcanvas/frontend/src/App.vue:1).
`nowwhat/workflows/daily_digest/` runs PDF→digest tools (`tools/pdf_tools.py`, `tools/llm_tools.py`, `workflows/daily_digest/tools.py` 841 lines) through `workflows/daily_digest/workflow.py` with `prompts.py` briefs (applications/nowwhat/workflows/daily_digest/tools.py:1, applications/nowwhat/workflows/daily_digest/workflow.py:1).
`ohnoppt/` is explicitly three stages — outline generation, HTML slide generation, PPTX reconstruction — each with agent drafting + programmatic validation + human review, under `workflows/{outline_stage, html_stage, pptx_stage}/` with `agents/*.md` system/task prompts and `main.py` + `workflow.py` roots (applications/ohnoppt/README.md:15, applications/ohnoppt/workflows/workflow.py:1).

## Minimal demos
`vibegraph_demo/main.py` builds one `VibeGraph` node fed by `assets/build.txt` instructions and `assets/cache/workflow.aml`, with `invoke_tools=[codes_check_and_processing_tool, check_code_completeness_tool, run_tests_tool]` and invoke attributes `task`, `description`, `project_name`/`name`, `org_name`/`org`, `start_time`, `gui` (applications/vibegraph_demo/main.py:80, applications/vibegraph_demo/main.py:119).
CLI (applications/vibegraph_demo/main.py:30): `--task` (default Pong-game brief), `--name` (`VibeGraphDemo`), `--org` (`DefaultOrganization`), `--model` (`gpt-4o-mini`), `--api_key` / `--base_url`, `--build_model` / `--build_api_key` / `--build_base_url`.
`number_off_demo.py` is the smallest graph: `RootGraph("rootWorkflow")` + `Loop(max_iterations=3)` with counting agents `agent_a`…`agent_h`, `JsonMessageFormatter`, `Edge.Hook.SEND_MESSAGE` logging, `graph.invoke(input={"number": 0})` (applications/number_off_demo.py:1).
Truncated in chunk (contents not fully visible; do not infer beyond headers): `applications/DMAD_MAS/mm-vet_evaluator.py`, `applications/agentverse/components/agentverse_vertical_solver_first.py`, `applications/agentverse/components/tasksolving/tasksolving_pipeline_graph.py`, `applications/agentverse/components/tasksolving/utils/bigcodebench_eval.py`, `applications/agentverse/simulations/classroom/classroom.py`, `applications/agentverse/simulations/prisoner_dilemma/prisoner_dilemma.py`, `applications/agentverse/tasksolving/gaia_solve/tools.py`, `applications/agentverse/tasksolving/gaia_solve/workflow.py`, `applications/agentverse/tasksolving/humaneval/test_humaneval.py`, `applications/browser_game_agent/components/{memory_store,phases,tools}.py`, `applications/browser_game_agent/server/app.py`, `applications/browser_game_agent/server/static/{app.js,style.css}`, `applications/browser_game_agent/workflow/{graphs,pipeline}.py`, `applications/camel/bigcodebench/{code_extractor,eval_bigcodebench,windows_eval}.py`, `applications/camel/commongen/{eval_commongen,evaluate}.py`, `applications/camel/conversation_loop.py`, `applications/camel/eval/{code_extractor,eval_humaneval}.py`, `applications/camel/gaia/eval_gaia.py`, `applications/camel/gpqa/eval_gpqa.py`, `applications/camel/livecodebench/eval_livecodebench.py`, `applications/camel/mbpp/eval_mbpp.py`, `applications/camel/mmlu-pro/eval_mmlu_pro.py`, `applications/camel/srdd/{eval_srdd,evaluate_quality}.py`, `applications/camel/workflow.py` (tail), `applications/chatdev/assets/config/PhaseConfig.json` (tail), `applications/chatdev/components/{composed_phase,phase/handlers,phase/phase}.py`, `applications/chatdev/workflow/{handlers,main.aml}.py`, `applications/chatdev/workflow/pure_aml/phases/simple_phases.aml`, `applications/chatdev_lite/assets/config/PhaseConfig.json` (tail), `applications/chatdev_lite/workflow/handlers.py`, `applications/chatdev_lite_vibegraph/tools.py`, `applications/clawcanvas/backend/clawcanvas_backend/{compiler,schema,skill_packager}.py`, `applications/clawcanvas/frontend/{package-lock.json,src/App.vue,src/components/CanvasBoard.vue,src/components/InspectorPanel.vue,src/components/LoopEditorModal.vue,src/components/LoopNodeInspector.vue,src/components/ToolListEditor.vue,src/composables/useClawCanvas.js,src/composables/useI18n.js,src/style.css}`, `applications/ddo/ddo/graphs/g_actions_generation_and_selection.py`, `applications/hugggpt2/adapters/huggingface_adapter.py`, `applications/hugggpt2/components/task_executor.py`, `applications/metagpt/software_company/{components,dev_loop,software_company,tools}.py`, `applications/multiagentesc/workflow.py` (tail), `applications/nowwhat/workflows/daily_digest/{tools,workflow}.py` (tails), `applications/ohnoppt/workflows/{common,html_stage,pptx_stage}/tools.py`, `applications/vibegraph_demo/assets/{build.txt,cache/graph_design.json}`, and others listed in the chunk's truncation markers.
**Covers:** `applications/DMAD_MAS/`, `applications/agentverse/`, `applications/browser_game_agent/`, `applications/camel/`, `applications/chatdev/`, `applications/chatdev_lite/`, `applications/chatdev_lite_vibegraph/`, `applications/clawcanvas/`, `applications/ddo/`, `applications/hugggpt2/`, `applications/lats/`, `applications/llm_discussion/`, `applications/maas_reproduction/`, `applications/mapcoder/`, `applications/metagpt/`, `applications/multiagentesc/`, `applications/nowwhat/`, `applications/number_off_demo.py`, `applications/ohnoppt/`, `applications/sparse_mad_reproduction/`, `applications/vibegraph_demo/`
