[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** The `.devcontainer` component defines a ready-made Node.js & TypeScript dev-container image plus VS Code customizations for this repo.
## Key points
- The component consists of a single source file, `.devcontainer/devcontainer.json` (`.devcontainer/devcontainer.json:1`).
- It names the container `"Node.js & TypeScript"` via the `name` field (`.devcontainer/devcontainer.json:12`).
- It pins the container image to `mcr.microsoft.com/devcontainers/typescript-node:0-20` via the `image` field (`.devcontainer/devcontainer.json:14`).
- It installs the `ms-vscode.vscode-typescript-next` VS Code extension inside the container via `customizations.vscode.extensions` (`.devcontainer/devcontainer.json:15-21`).
- It leaves `features`, `forwardPorts`, `postCreateCommand`, and `remoteUser` as commented-out optional settings rather than active configuration (`.devcontainer/devcontainer.json:23-36`).
- It performs no build, install, or port-forwarding step of its own: the commented `postCreateCommand` example is `"yarn install"` and stays disabled (`.devcontainer/devcontainer.json:30`).
---
## devcontainer.json
Container name and base image:

```json
{
	"name": "Node.js & TypeScript",
	"image": "mcr.microsoft.com/devcontainers/typescript-node:0-20",
}
```

VS Code customizations (verbatim excerpt):

```json
"customizations": {
	"vscode": {
		"extensions": [
			"ms-vscode.vscode-typescript-next"
		]
	}
}
```

Optional settings present in the file but commented out:

| Field | Value in file | Status |
|---|---|---|
| `features` | `{}` | Commented out (`.devcontainer/devcontainer.json:24`) |
| `forwardPorts` | `[]` | Commented out (`.devcontainer/devcontainer.json:27`) |
| `postCreateCommand` | `"yarn install"` | Commented out (`.devcontainer/devcontainer.json:30`) |
| `remoteUser` | `"root"` | Commented out (`.devcontainer/devcontainer.json:36`) |

**Covers:** `.devcontainer/devcontainer.json`
