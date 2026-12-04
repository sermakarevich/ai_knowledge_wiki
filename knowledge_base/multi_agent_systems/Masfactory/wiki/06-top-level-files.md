[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** Top-level files define the repo's Python 3.10 runtime pin, dependency pins, ignored/generated paths, and the Chinese README's install/verify and quickstart entry points.
## Key points
- `.gitignore` (177 lines) excludes Python build/packaging outputs (`__pycache__/`, `*.py[cod]`, `dist/`, `*.egg-info/`) and virtual environments (`venv/`, `env/`, `ENV/`, `.venv`) (`.gitignore:1-14`, `.gitignore:50-55`).
- `.gitignore` excludes secrets and model artifacts (`.env`, `api_keys.yaml`, `secrets.json`, `*.pt`, `*.pth`, `*.ckpt`, `weights/`, `checkpoints/`) plus generated outputs (`outputs/`, `results/`, `logs/`, `*.log`) (`.gitignore:89-108`).
- `.python-version` pins the runtime to `3.10` (`.python-version:1`), matching the README requirement of Python `>= 3.10` (`README.zh.md:148-149`).
- `package-lock.json` is a stub npm lockfile declaring only `{"name": "MASFactory", "lockfileVersion": 3, "requires": true, "packages": {}}` (`package-lock.json:1-6`).
- `README.zh.md` defines the install-and-verify flow: `pip install -U masfactory` then two `python -c` import/version checks for `RootGraph, Graph, Loop, Agent, CustomNode` (`README.zh.md:146-159`).
- `README.zh.md` documents the minimal two-stage workflow `ENTRY → analyze → answer → EXIT` built with `RootGraph(name="qa_two_stage", nodes=[...], edges=[...])` followed by `g.build()` and `g.invoke({"query": ...})` (`README.zh.md:179-208`).
- `requirements.txt` pins 101 dependencies including `openai==1.98.0`, `anthropic==0.60.0`, `pydantic==2.11.7`, `tiktoken==0.12.0`, and `websockets==15.0.1` (`requirements.txt:1-101`).
---
## `.gitignore` (177 lines)
Python, venv, IDE, and test/cache exclusions plus LLM/repo-specific output rules.

Verbatim header (`.gitignore:1-14`):

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
```

Verbatim environment and secret rules (`.gitignore:50-55`, `.gitignore:89-108`):

```
venv/
env/
ENV/
.env
.venv
```

```
# API keys and secrets
.env
.env.local
api_keys.yaml
secrets.json

# Model weights and checkpoints
*.pt
*.pth
*.h5
*.ckpt
*.pb
weights/
checkpoints/

# Generated outputs
outputs/
results/
logs/
*.log
```

Notable repo-specific ignores (`.gitignore:132-178`):

| Pattern | Meaning in file context |
|---|---|
| `config.local.yaml/json/toml` | Local configuration overrides |
| `local_fixtures/`, `tests/`, `**/tests/` | Local-only fixtures/tests not pushed |
| `masfactory/compatibility/out/*` (with `!.gitkeep`) | Generated graph_design previews, keep dir |
| `masfactory-visualizer/media/webview-ui/` | Visualizer webview-ui build output |
| `**/*.vsix` | Packaged VS Code extension |
| `suite_runs/`, `vibe_test/`, `**/experiments/` | Test runs and experiments |
| `/examples/` | Top-level examples directory |

## `.python-version` (2 lines)
Verbatim content (`.python-version:1`):

```
3.10
```

Second line is the trailing newline; the effective pin is `3.10`.

## `package-lock.json` (7 lines)
Verbatim content (`package-lock.json:1-6`):

```json
{
  "name": "MASFactory",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {}
}
```

No npm dependencies are locked; `packages` is empty.

## `README.zh.md` (389 lines; truncated)
Chinese-language repo entry point: project vision (Vibe Graphing intent → graph → compilable workflow), key features, four-layer framework, install steps, first-code example, skill format, and applications index.

Install and verify flow, verbatim commands (`README.zh.md:146-159`):

```bash
pip install -U masfactory
```

```bash
python -c "from importlib.metadata import version; print('masfactory version:', version('masfactory'))"
python -c "from masfactory import RootGraph, Graph, Loop, Agent, CustomNode; print('import ok')"
```

Environment requirement stated alongside (`README.zh.md:148`):

> 环境要求：Python `>= 3.10`

Minimal two-stage example, verbatim with exact parameter names (`README.zh.md:181-208`):

```python
import os
from masfactory import RootGraph, Agent, OpenAIModel, NodeTemplate

model = OpenAIModel(
    api_key=os.getenv("OPENAI_API_KEY", ""),
    base_url=os.getenv("OPENAI_BASE_URL") or os.getenv("BASE_URL") or None,
    model_name=os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini"),
)

BaseAgent = NodeTemplate(Agent, model=model)

g = RootGraph(
    name="qa_two_stage",
    nodes=[
        ("analyze", BaseAgent(instructions="你是问题分析专家。", prompt_template="用户问题：{query}")),
        ("answer", BaseAgent(instructions="你是解决方案专家，基于分析给出最终回答。", prompt_template="问题：{query}\n分析：{analysis}")),
    ],
    edges=[
        ("entry", "analyze", {"query": "用户问题"}),
        ("analyze", "answer", {"query": "原始问题", "analysis": "分析结果"}),
        ("answer", "exit", {"answer": "最终回答"}),
    ],
)
```

```python
g.build()
out, _attrs = g.invoke({"query": "我想学习 Python，但不知道从哪里开始"})
print(out["answer"])
```

Atlas Cloud optional provider, verbatim (`README.zh.md:211-215`):

```python
from masfactory import AtlasModel

model = AtlasModel(api_key=os.environ["ATLASCLOUD_API_KEY"])
```

Skill format, verbatim with exact parameter names (`README.zh.md:219-263`):

```python
paper_summary = load_skill("./skills/paper-summary")

agent = Agent(
    name="researcher",
    instructions="你是研究助手。",
    model=model,
    formatters=ParagraphMessageFormatter(),
    skills=[paper_summary],
)
```

| Skill path | Purpose in README |
|---|---|
| `skills/paper-summary/SKILL.md` | Skill metadata (`name: paper-summary`, `description: 清晰总结研究论文`) |
| `skills/paper-summary/template.md` | Summary template |
| `skills/paper-summary/examples/sample.md` | Example input |

Applications run commands listed in README (`README.zh.md:300-320`):

| Command | App |
|---|---|
| `python -m applications.chatdev.workflow.main --task "Develop a basic Gomoku game." --name "Gomoku"` | ChatDev |
| `python -m applications.chatdev_lite.workflow.main --task "Develop a basic Gomoku game." --name "Gomoku"` | ChatDev Lite |
| `python -m applications.chatdev_lite_vibegraph.main --task "Write a Ping-Pong (Pong) game." --name "PingPong"` | ChatDev Lite VibeGraph |
| `python -m applications.vibegraph_demo.main` | VibeGraph demo (intent → AML → compile → run) |
| `python applications/agentverse/tasksolving/pythoncalculator/run.py --task "write a simple calculator GUI using Python3."` | AgentVerse PythonCalculator |
| `python applications/camel/main.py "Create a sample adder by using python"` | CAMEL role-playing demo |

Project tree excerpt, verbatim (`README.zh.md:330-365`): repo root lists `masfactory/`, `masfactory-visualizer/`, `applications/`, `docs/`, `README.md`, `README.zh.md`, `pyproject.toml`, `requirements.txt`, `uv.lock`. Only `README.zh.md` and `requirements.txt` contents are in this chunk; `pyproject.toml` and `uv.lock` bodies are not included.

Truncation note: the `README.zh.md` citation block is cut in the chunk — after the `doi` line the chunk notes `... (truncated, 289 more characters)` (`README.zh.md:370-379`), so the tail of the BibTeX entry is not available.

## `requirements.txt` (101 lines)
Pinned `==` dependency set. Selected pins verbatim (`requirements.txt:6`, `requirements.txt:50-51`, `requirements.txt:61-62`):

```
anthropic==0.60.0
openai==1.98.0
pydantic==2.11.7
pydantic-core==2.33.2
tiktoken==0.12.0
websockets==15.0.1
```

| Package | Pinned version | Notes from chunk |
|---|---|---|
| `openai` | `1.98.0` | Model API client |
| `anthropic` | `0.60.0` | Model API client |
| `google-genai` | `1.28.0` | Model API client |
| `pydantic` / `pydantic-core` | `2.11.7` / `2.33.2` | Data validation |
| `tiktoken` | `0.12.0` | Tokenization |
| `websockets` | `15.0.1` | Visualizer runtime bridge transport |
| `aiohttp` | `3.13.3` | Async HTTP |
| `typer` / `fire` | `0.24.1` / `0.7.1` | CLIs |
| `spacy` | `3.8.11` | NLP pipeline |
| `numpy` | `2.2.6` (`python_full_version < '3.11'`), `2.3.2` (`>= '3.11'`) | Version-conditional pins |
| `pandas` | `2.3.3` / `3.0.1` | Version-conditional pins |

**Covers:** `.gitignore`, `.python-version`, `package-lock.json`, `README.zh.md`, `requirements.txt`
