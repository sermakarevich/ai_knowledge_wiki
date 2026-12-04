> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .venv-mcp
**In one sentence:** `.venv-mcp` is a checked-in Python 3.10 virtual environment providing shell activation scripts, pinned console-script shims, and interpreter config for the MCP/server dependency set.
## Key points
- `pyvenv.cfg` pins the venv to Python 3.10.13 from pyenv with `include-system-site-packages = false` (`.venv-mcp/pyvenv.cfg:1`, `.venv-mcp/pyvenv.cfg:2`, `.venv-mcp/pyvenv.cfg:3`).
- `bin/Activate.ps1` activates the venv in PowerShell via `Param($VenvDir, $Prompt)`, `Get-PyVenvConfig`, and `global:deactivate` (`.venv-mcp/bin/Activate.ps1:51`, `.venv-mcp/bin/Activate.ps1:73`, `.venv-mcp/bin/Activate.ps1:131`).
- `bin/activate` hard-codes `VIRTUAL_ENV="/Users/idol/projects/Hephaestus/.venv-mcp"`, prepends `$VIRTUAL_ENV/bin` to `PATH`, and prefixes `PS1` with `(.venv-mcp)` (`.venv-mcp/bin/activate:41`, `.venv-mcp/bin/activate:43`, `.venv-mcp/bin/activate:56`).
- `bin/activate.csh` and `bin/activate.fish` provide the same activation for csh (`alias deactivate`, `setenv VIRTUAL_ENV`) and fish (`function deactivate`, `set -gx VIRTUAL_ENV`) (`.venv-mcp/bin/activate.csh:9`, `.venv-mcp/bin/activate.csh:14`, `.venv-mcp/bin/activate.fish:5`, `.venv-mcp/bin/activate.fish:38`).
- Most `bin/*` entries are 9-line console-script shims with `#!/Users/idol/projects/Hephaestus/.venv-mcp/bin/python3` that re-dispatch `sys.argv[0]` into a package entrypoint (`.venv-mcp/bin/mcp:1`, `.venv-mcp/bin/mcp:5`, `.venv-mcp/bin/fastmcp:5`, `.venv-mcp/bin/uvicorn:5`).
- `bin/jsondiff`, `bin/jsonpatch`, and `bin/jsonpointer` are largervendored CLIs (42/108/68 lines) for diffing, patching, and resolving JSON pointers via `argparse` (`.venv-mcp/bin/jsondiff:21`, `.venv-mcp/bin/jsonpatch:11`, `.venv-mcp/bin/jsonpointer:11`).
- All activation scripts honor `VIRTUAL_ENV_DISABLE_PROMPT` and clear/unset `PYTHONHOME` on entry (`.venv-mcp/bin/Activate.ps1:222`, `.venv-mcp/bin/activate:50`, `.venv-mcp/bin/activate.fish:43`).
---
## Shell activation scripts
`bin/Activate.ps1` (248 lines) resolves the venv location, reads `pyvenv.cfg`, and rewrites `PATH`/`VIRTUAL_ENV`/prompt (`.venv-mcp/bin/Activate.ps1:1`, `.venv-mcp/bin/Activate.ps1:169`):

```powershell
Param(
    [Parameter(Mandatory = $false)]
    [String]
    $VenvDir,
    [Parameter(Mandatory = $false)]
    [String]
    $Prompt
)
```

| Symbol | Behavior | Source |
|---|---|---|
| `$VenvDir` | Optional override; defaults to parent of script dir (`$VenvExecDir.Parent.FullName`) | `.venv-mcp/bin/Activate.ps1:51`, `.venv-mcp/bin/Activate.ps1:185` |
| `$Prompt` | Optional override; else `pyvenv.cfg['prompt']`, else leaf folder name | `.venv-mcp/bin/Activate.ps1:56`, `.venv-mcp/bin/Activate.ps1:195` |
| `Get-PyVenvConfig($ConfigDir)` | Parses `key = value` lines from `pyvenv.cfg`, stripping surrounding `'`/`"` | `.venv-mcp/bin/Activate.ps1:131` |
| `global:deactivate([switch]$NonDestructive)` | Restores `_OLD_VIRTUAL_PROMPT`, `_OLD_VIRTUAL_PYTHONHOME`, `_OLD_VIRTUAL_PATH`; clears `VIRTUAL_ENV`/`VIRTUAL_ENV_PROMPT` | `.venv-mcp/bin/Activate.ps1:73` |
| `$env:VIRTUAL_ENV = $VenvDir` | Marker used by tools to detect an active venv | `.venv-mcp/bin/Activate.ps1:220` |
| `$env:VIRTUAL_ENV_PROMPT = $Prompt` | Set only when `VIRTUAL_ENV_DISABLE_PROMPT` is unset | `.venv-mcp/bin/Activate.ps1:222` |

`bin/activate` (bash/zsh, 70 lines) must be sourced (`source bin/activate`) and hard-codes the original build path (`.venv-mcp/bin/activate:1`, `.venv-mcp/bin/activate:41`):

```sh
VIRTUAL_ENV="/Users/idol/projects/Hephaestus/.venv-mcp"
export VIRTUAL_ENV
_OLD_VIRTUAL_PATH="$PATH"
PATH="$VIRTUAL_ENV/bin:$PATH"
export PATH
```

| Behavior | Source |
|---|---|
| `deactivate ()` restores `PATH`/`PYTHONHOME`/`PS1`, unsets `VIRTUAL_ENV`/`VIRTUAL_ENV_PROMPT`, self-destructs unless `nondestructive` | `.venv-mcp/bin/activate:4`, `.venv-mcp/bin/activate:30` |
| `deactivate nondestructive` clears stale state on entry | `.venv-mcp/bin/activate:37` |
| Unsets `PYTHONHOME` (saving to `_OLD_VIRTUAL_PYTHONHOME`) | `.venv-mcp/bin/activate:50` |
| Prepends `(.venv-mcp)` to `PS1` unless `VIRTUAL_ENV_DISABLE_PROMPT` set | `.venv-mcp/bin/activate:54` |
| Calls `hash -r` for bash/zsh so `PATH` changes take effect | `.venv-mcp/bin/activate:63` |

`bin/activate.csh` (27 lines) and `bin/activate.fish` (70 lines) are the csh/fish equivalents (`.venv-mcp/bin/activate.csh:1`, `.venv-mcp/bin/activate.fish:1`):

```csh
alias deactivate 'test $?_OLD_VIRTUAL_PATH != 0 && setenv PATH "$_OLD_VIRTUAL_PATH" && unset _OLD_VIRTUAL_PATH; rehash; test $?_OLD_VIRTUAL_PROMPT != 0 && set prompt="$_OLD_VIRTUAL_PROMPT" && unset _OLD_VIRTUAL_PROMPT; unsetenv VIRTUAL_ENV; unsetenv VIRTUAL_ENV_PROMPT; test "\!:*" != "nondestructive" && unalias deactivate'
```

```fish
set -gx VIRTUAL_ENV "/Users/idol/projects/Hephaestus/.venv-mcp"
set -gx _OLD_VIRTUAL_PATH $PATH
set -gx PATH "$VIRTUAL_ENV/bin" $PATH
```

| File | Prompt handling | Source |
|---|---|---|
| `activate.csh` | `set prompt = "(.venv-mcp) $prompt"`, `setenv VIRTUAL_ENV_PROMPT "(.venv-mcp) "` unless `VIRTUAL_ENV_DISABLE_PROMPT` | `.venv-mcp/bin/activate.csh:20` |
| `activate.csh` | Defines `alias pydoc python -m pydoc` and calls `rehash` | `.venv-mcp/bin/activate.csh:27`, `.venv-mcp/bin/activate.csh:29` |
| `activate.fish` | Overrides `fish_prompt` with blue `(.venv-mcp)` prefix via `set_color 4B8BBE`, saves override in `_OLD_FISH_PROMPT_OVERRIDE` | `.venv-mcp/bin/activate.fish:56`, `.venv-mcp/bin/activate.fish:69` |

## Console-script shims
All single-entry shims share the same 9-line shape: venv shebang, `re`/`sys` import, package import, `sys.argv[0]` rewrite, `sys.exit` dispatch (`.venv-mcp/bin/pip:1`, `.venv-mcp/bin/pip:5`):

```python
#!/Users/idol/projects/Hephaestus/.venv-mcp/bin/python3
# -*- coding: utf-8 -*-
import re
import sys
from pip._internal.cli.main import main
if __name__ == '__main__':
    sys.argv[0] = re.sub(r'(-script\.pyw|\.exe)?$', '', sys.argv[0])
    sys.exit(main())
```

| Shim | Dispatched entrypoint | Source |
|---|---|---|
| `bin/alembic` | `from alembic.config import main` | `.venv-mcp/bin/alembic:4` |
| `bin/cyclopts` | `from cyclopts.cli import app` | `.venv-mcp/bin/cyclopts:4` |
| `bin/distro` | `from distro.distro import main` | `.venv-mcp/bin/distro:4` |
| `bin/docutils` | `from docutils.__main__ import main` | `.venv-mcp/bin/docutils:4` |
| `bin/dotenv` | `from dotenv.__main__ import cli` | `.venv-mcp/bin/dotenv:4` |
| `bin/email_validator` | `from email_validator.__main__ import main` | `.venv-mcp/bin/email_validator:4` |
| `bin/f2py` | `from numpy.f2py.f2py2e import main` | `.venv-mcp/bin/f2py:4` |
| `bin/fastapi` | `from fastapi.cli import main` | `.venv-mcp/bin/fastapi:4` |
| `bin/fastmcp` | `from fastmcp.cli import app` | `.venv-mcp/bin/fastmcp:4` |
| `bin/httpx` | `from httpx import main` | `.venv-mcp/bin/httpx:4` |
| `bin/jsonschema` | `from jsonschema.cli import main` | `.venv-mcp/bin/jsonschema:4` |
| `bin/keyring` | `from keyring.cli import main` | `.venv-mcp/bin/keyring:4` |
| `bin/mako-render` | `from mako.cmd import cmdline` | `.venv-mcp/bin/mako-render:4` |
| `bin/markdown-it` | `from markdown_it.cli.parse import main` | `.venv-mcp/bin/markdown-it:4` |
| `bin/mcp` | `from mcp.cli import app` | `.venv-mcp/bin/mcp:4` |
| `bin/normalizer` | `from charset_normalizer.cli import cli_detect` | `.venv-mcp/bin/normalizer:4` |
| `bin/numpy-config` | `from numpy._configtool import main` | `.venv-mcp/bin/numpy-config:4` |
| `bin/openai` | `from openai.cli import main` | `.venv-mcp/bin/openai:4` |
| `bin/openapi-spec-validator` | `from openapi_spec_validator.__main__ import main` | `.venv-mcp/bin/openapi-spec-validator:4` |
| `bin/pip`, `bin/pip3`, `bin/pip3.10` | `from pip._internal.cli.main import main` | `.venv-mcp/bin/pip:4`, `.venv-mcp/bin/pip3:4`, `.venv-mcp/bin/pip3.10:4` |
| `bin/pygmentize` | `from pygments.cmdline import main` | `.venv-mcp/bin/pygmentize:4` |
| `bin/tqdm` | `from tqdm.cli import main` | `.venv-mcp/bin/tqdm:4` |
| `bin/uvicorn` | `from uvicorn.main import main` | `.venv-mcp/bin/uvicorn:4` |
| `bin/watchfiles` | `from watchfiles.cli import cli` | `.venv-mcp/bin/watchfiles:4` |
| `bin/watchmedo` | `from watchdog.watchmedo import main` | `.venv-mcp/bin/watchmedo:4` |
| `bin/websockets` | `from websockets.cli import main` | `.venv-mcp/bin/websockets:4` |

The docutils converters each dispatch a distinct `docutils.core` function (`.venv-mcp/bin/rst2html:4`, `.venv-mcp/bin/rst2html4:4`, `.venv-mcp/bin/rst2html5:4`):

| Shim | Dispatched entrypoint | Source |
|---|---|---|
| `bin/rst2html` | `from docutils.core import rst2html` | `.venv-mcp/bin/rst2html:4` |
| `bin/rst2html4` | `from docutils.core import rst2html4` | `.venv-mcp/bin/rst2html4:4` |
| `bin/rst2html5` | `from docutils.core import rst2html5` | `.venv-mcp/bin/rst2html5:4` |
| `bin/rst2latex` | `from docutils.core import rst2latex` | `.venv-mcp/bin/rst2latex:4` |
| `bin/rst2man` | `from docutils.core import rst2man` | `.venv-mcp/bin/rst2man:4` |
| `bin/rst2odt` | `from docutils.core import rst2odt` | `.venv-mcp/bin/rst2odt:4` |
| `bin/rst2pseudoxml` | `from docutils.core import rst2pseudoxml` | `.venv-mcp/bin/rst2pseudoxml:4` |
| `bin/rst2s5` | `from docutils.core import rst2s5` | `.venv-mcp/bin/rst2s5:4` |
| `bin/rst2xetex` | `from docutils.core import rst2xetex` | `.venv-mcp/bin/rst2xetex:4` |
| `bin/rst2xml` | `from docutils.core import rst2xml` | `.venv-mcp/bin/rst2xml:4` |

## JSON utilities
`bin/jsondiff` (42 lines) diffs `FILE1` vs `FILE2` and prints a patch, exiting 1 when the patch is non-empty (`.venv-mcp/bin/jsondiff:21`, `.venv-mcp/bin/jsondiff:39`):

```python
parser = argparse.ArgumentParser(description='Diff two JSON files')
parser.add_argument('FILE1', type=argparse.FileType('r'))
parser.add_argument('FILE2', type=argparse.FileType('r'))
```

| Flag | Behavior | Source |
|---|---|---|
| `--indent` (int, default `None`) | Indent output by n spaces | `.venv-mcp/bin/jsondiff:24` |
| `-u` / `--preserve-unicode` | Output Unicode as-is (`ensure_ascii=False`) | `.venv-mcp/bin/jsondiff:26` |
| `-v` / `--version` | Prints `%(prog)s` + `jsonpatch.__version__` | `.venv-mcp/bin/jsondiff:28` |

`bin/jsonpatch` (108 lines) applies a patch file (or stdin) to `ORIGINAL`, either to stdout or atomically in place (`.venv-mcp/bin/jsonpatch:11`, `.venv-mcp/bin/jsonpatch:36`):

```python
parser.add_argument('ORIGINAL', type=argparse.FileType('r'),
                    help='Original file')
parser.add_argument('PATCH', type=argparse.FileType('r'),
                    nargs='?', default=sys.stdin,
                    help='Patch file (read from stdin if omitted)')
```

| Flag | Behavior | Source |
|---|---|---|
| `--indent` | Indent output by n spaces | `.venv-mcp/bin/jsonpatch:17` |
| `-b` / `--backup` | Keep `.orig` backup (via rename or hard link in atomic path) | `.venv-mcp/bin/jsonpatch:19`, `.venv-mcp/bin/jsonpatch:47` |
| `-i` / `--in-place` | Modify `ORIGINAL` in place via `tempfile.mkstemp` + `os.rename` instead of stdout | `.venv-mcp/bin/jsonpatch:21`, `.venv-mcp/bin/jsonpatch:38` |
| `-u` / `--preserve-unicode` | Output Unicode as-is | `.venv-mcp/bin/jsonpatch:25` |
| `-v` / `--version` | Prints `%(prog)s` + `jsonpatch.__version__` | `.venv-mcp/bin/jsonpatch:23` |

`bin/jsonpointer` (68 lines) resolves a JSON pointer against one or more files, accepting the pointer positionally or from a file (`.venv-mcp/bin/jsonpointer:11`, `.venv-mcp/bin/jsonpointer:35`):

```python
ptr_group.add_argument('-f', '--pointer-file', type=argparse.FileType('r'),
                       nargs='?',
                       help='File containing a JSON pointer expression')
ptr_group.add_argument('POINTER', type=str, nargs='?',
                       help='A JSON pointer expression')
```

| Argument / flag | Behavior | Source |
|---|---|---|
| `FILE` (`nargs='+'`) | Files for which the pointer is resolved via `jsonpointer.resolve_pointer` | `.venv-mcp/bin/jsonpointer:20`, `.venv-mcp/bin/jsonpointer:52` |
| `--indent` | Indent output by n spaces | `.venv-mcp/bin/jsonpointer:22` |
| `-v` / `--version` | Prints `%(prog)s` + `jsonpointer.__version__` | `.venv-mcp/bin/jsonpointer:24` |

Unresolvable pointers print `Could not resolve pointer: ...` to stderr per file (`.venv-mcp/bin/jsonpointer:55`).

## Interpreter config
`.venv-mcp/pyvenv.cfg` (4 lines) records the base interpreter and isolation mode (`.venv-mcp/pyvenv.cfg:1`):

```
home = /Users/idol/.pyenv/versions/3.10.13/bin
include-system-site-packages = false
version = 3.10.13
```

| Key | Value | Source |
|---|---|---|
| `home` | `/Users/idol/.pyenv/versions/3.10.13/bin` | `.venv-mcp/pyvenv.cfg:1` |
| `include-system-site-packages` | `false` | `.venv-mcp/pyvenv.cfg:2` |
| `version` | `3.10.13` | `.venv-mcp/pyvenv.cfg:3` |

No truncation was noted in the chunk: all 46 files (4 activation scripts, 41 console-script shims including the 3 JSON CLIs, plus `pyvenv.cfg`) were fully visible, so no contents are guessed above.
**Covers:** `.venv-mcp/bin/Activate.ps1`, `.venv-mcp/bin/activate`, `.venv-mcp/bin/activate.csh`, `.venv-mcp/bin/activate.fish`, `.venv-mcp/bin/alembic`, `.venv-mcp/bin/cyclopts`, `.venv-mcp/bin/distro`, `.venv-mcp/bin/docutils`, `.venv-mcp/bin/dotenv`, `.venv-mcp/bin/email_validator`, `.venv-mcp/bin/f2py`, `.venv-mcp/bin/fastapi`, `.venv-mcp/bin/fastmcp`, `.venv-mcp/bin/httpx`, `.venv-mcp/bin/jsondiff`, `.venv-mcp/bin/jsonpatch`, `.venv-mcp/bin/jsonpointer`, `.venv-mcp/bin/jsonschema`, `.venv-mcp/bin/keyring`, `.venv-mcp/bin/mako-render`, `.venv-mcp/bin/markdown-it`, `.venv-mcp/bin/mcp`, `.venv-mcp/bin/normalizer`, `.venv-mcp/bin/numpy-config`, `.venv-mcp/bin/openai`, `.venv-mcp/bin/openapi-spec-validator`, `.venv-mcp/bin/pip`, `.venv-mcp/bin/pip3`, `.venv-mcp/bin/pip3.10`, `.venv-mcp/bin/pygmentize`, `.venv-mcp/bin/rst2html`, `.venv-mcp/bin/rst2html4`, `.venv-mcp/bin/rst2html5`, `.venv-mcp/bin/rst2latex`, `.venv-mcp/bin/rst2man`, `.venv-mcp/bin/rst2odt`, `.venv-mcp/bin/rst2pseudoxml`, `.venv-mcp/bin/rst2s5`, `.venv-mcp/bin/rst2xetex`, `.venv-mcp/bin/rst2xml`, `.venv-mcp/bin/tqdm`, `.venv-mcp/bin/uvicorn`, `.venv-mcp/bin/watchfiles`, `.venv-mcp/bin/watchmedo`, `.venv-mcp/bin/websockets`, `.venv-mcp/pyvenv.cfg`
