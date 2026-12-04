> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Run
**In one sentence:** The `run` component is a single environment-setup script that prepares a workspace checkout for building and testing agency-swarm.
## Key points
- The component consists of a single file, `run/setup.sh` (39 lines) (run/setup.sh:1).
- The script runs in strict mode with `set -euo pipefail` so any error, unset variable, or pipeline failure aborts setup (run/setup.sh:10).
- It pins the toolchain via `CODEX_ENV_PYTHON_VERSION=3.13` and `CODEX_ENV_NODE_VERSION=20` (run/setup.sh:13).
- It requires the checkout at `WORKSPACE_DIR="/workspace/agency-swarm"`, exits 1 when the directory is missing, and `cd`s into it (run/setup.sh:17).
- It installs `uv` via the astral install script only when `command -v uv` is not found, prepending `$HOME/.local/bin` to `PATH` (run/setup.sh:25).
- It installs dependencies with `UV_FROZEN=1` plus `make sync`, then installs the package editable with `pip install -e .` (run/setup.sh:31).
- It creates a `.env` file only when missing, with `OPENAI_API_KEY`, `DEBUG=false`, and `LOG_LEVEL=info` defaults (run/setup.sh:38).
---
## run/setup.sh
Environment bootstrap script; full content is 39 lines with no truncation (run/setup.sh:6).

Verbatim header and toolchain pinning:

```bash
#!/bin/bash
set -euo pipefail

# Environment setup
export CODEX_ENV_PYTHON_VERSION=3.13
export CODEX_ENV_NODE_VERSION=20
```
(run/setup.sh:9)

Workspace guard and entry:

```bash
WORKSPACE_DIR="/workspace/agency-swarm"
if [ ! -d "${WORKSPACE_DIR}" ]; then
    echo "Error: ${WORKSPACE_DIR} does not exist"
    exit 1
fi
cd "${WORKSPACE_DIR}"
```
(run/setup.sh:17)

Dependency install:

```bash
if ! command -v uv &> /dev/null; then
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
fi

export UV_FROZEN=1
make sync

pip install -e .
```
(run/setup.sh:24)

Default `.env` creation and completion message:

```bash
if [ ! -f ".env" ]; then
    cat > .env << EOF
OPENAI_API_KEY=${OPENAI_API_KEY:-}
DEBUG=false
LOG_LEVEL=info
EOF
fi

echo "Setup complete. Run 'make test' to verify."
```
(run/setup.sh:37)

| Config / flag | Exact value or behavior | Line |
|---|---|---|
| `CODEX_ENV_PYTHON_VERSION` | `3.13` | run/setup.sh:13 |
| `CODEX_ENV_NODE_VERSION` | `20` | run/setup.sh:14 |
| `WORKSPACE_DIR` | `/workspace/agency-swarm` | run/setup.sh:17 |
| `UV_FROZEN` | `1` | run/setup.sh:31 |
| `OPENAI_API_KEY` | `${OPENAI_API_KEY:-}` (empty when unset) | run/setup.sh:40 |
| `DEBUG` | `false` | run/setup.sh:41 |
| `LOG_LEVEL` | `info` | run/setup.sh:42 |

**Covers:** run/setup.sh
