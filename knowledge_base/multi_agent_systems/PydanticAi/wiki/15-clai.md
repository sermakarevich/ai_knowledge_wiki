> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# clai
**In one sentence:** `clai` (pronounced "clay") is a thin distributable CLI wrapper that exposes `pydantic_ai._cli` as interactive chat, one-shot prompt, and web-chat commands.
## Key points
- `clai` is described as "Command line interface to chat to LLMs, part of the Pydantic AI project" and pronounced "clay" (clai/README.md:43-45).
- Running `clai` with no prompt starts an interactive session supporting `/exit`, `/markdown`, `/multiline`, and `/cp` commands (clai/README.md:81-86).
- Running `clai` with a positional `prompt` argument runs one-shot mode instead of interactive mode (clai/README.md:99-100).
- Both package entry points delegate entirely to `pydantic_ai._cli`: `clai:cli` calls `_cli.cli_exit('clai')` and `python -m clai` calls the same function (clai/clai/__init__.py:1-12, clai/clai/__main__.py:1-7).
- The CLI is distributed as PyPI package `clai` with console script `clai = "clai:cli"`, `requires-python = ">=3.11"`, and a pinned `pydantic-ai=={{ version }}` dependency via `uv-dynamic-versioning` (clai/pyproject.toml:34-39, clai/pyproject.toml:44-48).
- `clai/update_readme.py:1-30` contains a pytest check that regenerates the `## Help` section of `clai/README.md` from live `cli(['--help'], prog_name='clai')` output and fails if the README is out of sync.
- `clai` supports a `web` subcommand that starts a web server (default `http://127.0.0.1:7932`) for browser chat, including serving an existing agent via `--agent my_agent:my_agent` (clai/README.md:95-97, clai/README.md:129-143).
---
## CLI usage and flags
`clai/README.md:51-86` requires a provider API key (e.g. `export OPENAI_API_KEY='your-api-key-here'`) and documents three install/run paths:

```bash
uvx clai
```

```bash
uv tool install clai
...
clai
```

```bash
pip install clai
...
clai
```

Verbatim help text (`clai/README.md:91-115`):

```
usage: clai [-h] [-l] [--version] [-m MODEL] [-a AGENT] [-t CODE_THEME] [--no-stream] [--mcp-config MCP_CONFIG] [prompt]

Pydantic AI CLI v...

subcommands:
  web           Start a web-based chat interface for an agent
                Run "clai web --help" for more information

positional arguments:
  prompt                AI prompt for one-shot mode. If omitted, starts interactive mode.

options:
  -h, --help            show this help message and exit
  -l, --list-models     List all available models and exit
  --version             Show version and exit
  -m MODEL, --model MODEL
                        Model to use, in format "<provider>:<model>" e.g. "openai:gpt-5" or "anthropic:claude-sonnet-4-6". Defaults to "openai:gpt-5".
  -a AGENT, --agent AGENT
                        Custom Agent to use: a module path like "module:variable" or a YAML/JSON spec file like "agent.yml"
  -t CODE_THEME, --code-theme CODE_THEME
                        Which colors to use for code, can be "dark", "light" or any theme from pygments.org/styles/. Defaults to "dark" which works well on dark terminals.
  --no-stream           Disable streaming from the model
  --mcp-config MCP_CONFIG
                        Path to MCP servers configuration file (JSON, using the same mcpServers shape as Claude Desktop, Claude Code, and Cursor).
```

| Flag / argument | Meaning |
|---|---|
| `prompt` | AI prompt for one-shot mode; omitted starts interactive mode (clai/README.md:99-100) |
| `-h, --help` | Show help message and exit (clai/README.md:102) |
| `-l, --list-models` | List all available models and exit (clai/README.md:103) |
| `--version` | Show version and exit (clai/README.md:104) |
| `-m MODEL, --model MODEL` | Model as `"<provider>:<model>"`, e.g. `"openai:gpt-5"`; defaults to `"openai:gpt-5"` (clai/README.md:105-107) |
| `-a AGENT, --agent AGENT` | Custom agent as `"module:variable"` or YAML/JSON spec file like `"agent.yml"` (clai/README.md:108-109) |
| `-t CODE_THEME, --code-theme CODE_THEME` | Code colors: `"dark"`, `"light"`, or any pygments theme; defaults to `"dark"` (clai/README.md:110-111) |
| `--no-stream` | Disable streaming from the model (clai/README.md:112) |
| `--mcp-config MCP_CONFIG` | Path to MCP servers JSON config using the same `mcpServers` shape as Claude Desktop, Claude Code, and Cursor (clai/README.md:113-114) |
| `web` | Subcommand starting a web-based chat interface; `clai web --help` gives details (clai/README.md:95-97) |

Interactive special commands (`clai/README.md:83-86`):

- `/exit`: Exit the session
- `/markdown`: Show the last response in markdown format
- `/multiline`: Toggle multiline input mode (use Ctrl+D to submit)
- `/cp`: Copy the last response to clipboard

## Web chat UI
`clai/README.md:123-125` launches the browser UI with:

```bash
clai web -m openai:gpt-5.2
```

This starts a web server at default `http://127.0.0.1:7932` with a chat interface (`clai/README.md:129`). An existing agent such as `my_agent.py` defining `my_agent = Agent('openai:gpt-5.2', instructions='You are a helpful assistant.')` (`clai/README.md:134-137`) is served with (`clai/README.md:140-143`):

```bash
clai web --agent my_agent:my_agent
```

## Package entry points
`clai/clai/__init__.py:1-12`:

```python
from importlib.metadata import version as _metadata_version

from pydantic_ai import _cli

__all__ = '__version__', 'cli'
__version__ = _metadata_version('clai')


def cli():
    """Run the clai CLI and exit."""
    _cli.cli_exit('clai')
```

`clai/clai/__main__.py:1-7`:

```python
"""This means `python -m clai` should run the CLI."""

from pydantic_ai import _cli

if __name__ == '__main__':
    _cli.cli_exit('clai')
```

Both entry points contain no chat logic themselves; they forward `prog_name='clai'` to `pydantic_ai._cli` (`clai/clai/__init__.py:11-12`, `clai/clai/__main__.py:6-7`).

## Packaging and distribution
`clai/pyproject.toml:17-29` sets hatchling with `uv-dynamic-versioning` (`vcs = "git"`, `style = "pep440"`, `bump = true`), project `name = "clai"`, `dynamic = ["version", "dependencies"]`, and `description = "Pydantic AI CLI: command line interface to chat to LLMs"`. Runtime dependency is pinned to the same release (`clai/pyproject.toml:26-29`):

```toml
[tool.hatch.metadata.hooks.uv-dynamic-versioning]
dependencies = [
    "pydantic-ai=={{ version }}",
]
```

Console script and wheel config (`clai/pyproject.toml:34-38`):

```toml
[project.scripts]
clai = "clai:cli"

[tool.hatch.build.targets.wheel]
packages = ["clai"]
```

Other metadata: `requires-python = ">=3.11"` (`clai/pyproject.toml:44`), `license = "MIT"` (`clai/pyproject.toml:40`), authors Samuel Colvin, Marcelo Trylesinski, David Montague, Alex Hall, and Douwe Maan (`clai/pyproject.toml:20-26`), and workspace source `pydantic-ai = { workspace = true }` (`clai/pyproject.toml:40-41`).

## README sync check
`clai/update_readme.py:1-30` keeps the `## Help` block in sync with real `--help` output:

```python
import os
import re
import sys
from pathlib import Path

import pytest

from pydantic_ai._cli import cli


@pytest.mark.skipif(sys.version_info >= (3, 13), reason='slightly different output with 3.13')
def test_cli_help(capfd: pytest.CaptureFixture[str]):
    """Check README.md help output matches `clai --help`."""
    os.environ['COLUMNS'] = '150'
    with pytest.raises(SystemExit):
        cli(['--help'], prog_name='clai')

    help_output = capfd.readouterr().out.strip()
    help_output = re.sub(r'(Pydantic AI CLI v).+', r'\1...', help_output)

    this_dir = Path(__file__).parent
    readme = this_dir / 'README.md'
    content = readme.read_text(encoding='utf-8')

    new_content, count = re.subn('^(## Help\n+```).+?```', rf'\1\n{help_output}\n```', content, flags=re.M | re.S)
    assert count, 'help section not found'
    if new_content != content:
        readme.write_text(new_content, encoding='utf-8')
        pytest.fail('`clai --help` output changed.')
```

The test sets `COLUMNS = '150'`, invokes `cli(['--help'], prog_name='clai')`, normalizes the version line to `Pydantic AI CLI v...`, rewrites the README `## Help` fence, and fails with `` '`clai --help` output changed.' `` when an update was written (`clai/update_readme.py:9-30`).

## License
`clai/LICENSE:1-22` is the MIT License (MIT), copyright `Pydantic Services Inc. 2024 to present`, granted "AS IS" without warranty.

**Covers:** clai/README.md, clai/clai/__init__.py, clai/clai/__main__.py, clai/pyproject.toml, clai/update_readme.py, clai/LICENSE
