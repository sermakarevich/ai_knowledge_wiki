> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** The `.devcontainer` component defines two preconfigured devcontainer environments — a Python 3 container and a C# (.NET) container — with base images, feature sets, workspace folders, and VS Code extensions.
## Key points
- Defines a Python container named `"Python 3"` on image `mcr.microsoft.com/devcontainers/python:3.14-bookworm` (`.devcontainer/devcontainer.json:2-3`).
- The Python container installs four features: `uv:1`, `docker-in-docker:3`, `azure-cli:1.2.9`, and `copilot-cli:1` (`.devcontainer/devcontainer.json:4-9`).
- The Python container runs `postCreateCommand` `"bash ./devsetup.sh"` and sets `workspaceFolder` to `"/workspaces/agent-framework/python/"` (`.devcontainer/devcontainer.json:10-11`).
- The Python container pre-installs five VS Code extensions: `GitHub.copilot`, `GitHub.vscode-github-actions`, `ms-python.python`, `ms-windows-ai-studio.windows-ai-studio`, and `littlefoxteam.vscode-python-test-adapter` (`.devcontainer/devcontainer.json:12-22`).
- Defines a .NET container named `"C# (.NET)"` on image `mcr.microsoft.com/devcontainers/dotnet` (`.devcontainer/dotnet/devcontainer.json:2-3`).
- The .NET container installs seven features including `azure-cli:1.2.9`, `docker-in-docker:2`, `github-cli:1`, `powershell:1`, `azd:0`, `dotnet:2`, and `copilot-cli:1`, with pinned options such as `dotnetRuntimeVersions`/`aspNetCoreRuntimeVersions` `"10.0"` (`.devcontainer/dotnet/devcontainer.json:4-22`).
- The .NET container sets `workspaceFolder` to `"/workspaces/agent-framework/dotnet/"` and pre-installs five VS Code extensions including `ms-dotnettools.csdevkit` and `vscode-icons-team.vscode-icons` (`.devcontainer/dotnet/devcontainer.json:23-32`).
---
## Python container (`.devcontainer/devcontainer.json`)
Full verbatim config (`.devcontainer/devcontainer.json:1-23`):
```json
{
  "name": "Python 3",
  "image": "mcr.microsoft.com/devcontainers/python:3.14-bookworm",
  "features": {
    "ghcr.io/va-h/devcontainers-features/uv:1": {},
    "ghcr.io/devcontainers/features/docker-in-docker:3": {},
    "ghcr.io/devcontainers/features/azure-cli:1.2.9": {},
    "ghcr.io/devcontainers/features/copilot-cli:1": {}
  },
  "postCreateCommand": "bash ./devsetup.sh",
  "workspaceFolder": "/workspaces/agent-framework/python/",
  "customizations": {
    "vscode": {
      "extensions": [
        "GitHub.copilot",
        "GitHub.vscode-github-actions",
        "ms-python.python",
        "ms-windows-ai-studio.windows-ai-studio",
        "littlefoxteam.vscode-python-test-adapter"
      ]
    }
  }
}
```
| Config key | Value (`.devcontainer/devcontainer.json:2-11`) |
|---|---|
| `name` | `"Python 3"` |
| `image` | `"mcr.microsoft.com/devcontainers/python:3.14-bookworm"` |
| `features` | `ghcr.io/va-h/devcontainers-features/uv:1`, `ghcr.io/devcontainers/features/docker-in-docker:3`, `ghcr.io/devcontainers/features/azure-cli:1.2.9`, `ghcr.io/devcontainers/features/copilot-cli:1` |
| `postCreateCommand` | `"bash ./devsetup.sh"` |
| `workspaceFolder` | `"/workspaces/agent-framework/python/"` |

## .NET container (`.devcontainer/dotnet/devcontainer.json`)
Full verbatim config (`.devcontainer/dotnet/devcontainer.json:1-35`):
```json
{
  "name": "C# (.NET)",
  "image": "mcr.microsoft.com/devcontainers/dotnet",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1.2.9": {},
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/github-cli:1": {
      "version": "2"
    },
    "ghcr.io/devcontainers/features/powershell:1": {
      "version": "latest"
    },
    "ghcr.io/azure/azure-dev/azd:0": {
      "version": "latest"
    },
    "ghcr.io/devcontainers/features/dotnet:2": {
      "version": "none",
      "dotnetRuntimeVersions": "10.0",
      "aspNetCoreRuntimeVersions": "10.0"
    },
    "ghcr.io/devcontainers/features/copilot-cli:1": {}
  },
  "workspaceFolder": "/workspaces/agent-framework/dotnet/",
  "customizations": {
    "vscode": {
      "extensions": [
        "GitHub.copilot",
        "GitHub.vscode-github-actions",
        "ms-dotnettools.csdevkit",
        "vscode-icons-team.vscode-icons",
        "ms-windows-ai-studio.windows-ai-studio"
      ]
    }
  }
}
```
| Config key | Value (`.devcontainer/dotnet/devcontainer.json:2-23`) |
|---|---|
| `name` | `"C# (.NET)"` |
| `image` | `"mcr.microsoft.com/devcontainers/dotnet"` |
| `features` | `azure-cli:1.2.9`, `docker-in-docker:2`, `github-cli:1` (`version: 2`), `powershell:1` (`version: latest`), `azd:0` (`version: latest`), `dotnet:2` (`version: none`, `dotnetRuntimeVersions: 10.0`, `aspNetCoreRuntimeVersions: 10.0`), `copilot-cli:1` |
| `workspaceFolder` | `"/workspaces/agent-framework/dotnet/"` |

**Covers:** `.devcontainer/devcontainer.json`, `.devcontainer/dotnet/devcontainer.json`
