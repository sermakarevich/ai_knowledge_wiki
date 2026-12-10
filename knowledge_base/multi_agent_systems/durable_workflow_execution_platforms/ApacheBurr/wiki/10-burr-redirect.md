[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# burr-redirect
**In one sentence:** The `burr-redirect` component is a code-less PyPI shim named `burr` that depends on version-pinned `apache-burr` so legacy installs keep working after the move to Apache.
## Key points
- The package contains no source code and exists only to keep `pip install burr` working for muscle memory or pinned dependencies (burr-redirect/README.md:59-61).
- Migration replaces `burr` with `apache-burr` in dependencies while the Python import path `from burr.core import ...` is unchanged because `apache-burr` installs the same `burr` module (burr-redirect/README.md:44-53).
- Extras carry over identically such as `apache-burr[start]` and `apache-burr[tracking-server]` (burr-redirect/README.md:50-51).
- `build.sh` builds the redirect for one explicit version argument `./build.sh <version>` and fails unless exactly one argument is given (burr-redirect/build.sh:87-97).
- `build.sh` requires an active Python virtualenv with release tooling and aborts when `${VIRTUAL_ENV:-}` is empty (burr-redirect/build.sh:102-107).
- `generate_pyproject.py` generates `pyproject.toml` from the template plus the root `pyproject.toml` so `[project.optional-dependencies]` never drifts, because hand-mirroring extras drifted in the past (burr-redirect/generate_pyproject.py:161-169).
- Every generated extra has the form `apache-burr[<name>]==<version>` and a missing `apache-burr[langfuse]`-style entry would otherwise warn about an unknown extra and silently install nothing (burr-redirect/generate_pyproject.py:164-167).
- The template ships no code at all and sets `[tool.setuptools] py-modules = []` so setuptools flat-layout auto-discovery does not install adjacent `generate_pyproject.py` as a top-level module (burr-redirect/pyproject.toml.template:313-318).
---
## README — move notice and migration
Verbatim excerpt (burr-redirect/README.md:37-61):
```markdown
# burr has moved to apache-burr

This package is a redirect. Burr is now developed under the Apache
Software Foundation as **Apache Burr (incubating)**.

## Migration

Replace `burr` with `apache-burr` in your dependencies:

```bash
pip install apache-burr
```

Extras carry over identically (`apache-burr[start]`, `apache-burr[tracking-server]`,
etc.). The Python import path is unchanged — `from burr.core import ...`
keeps working — because installing `apache-burr` installs the same `burr`
Python module.
```

| Migration fact | Value |
|---|---|
| Old PyPI name | `burr` (burr-redirect/README.md:59) |
| New PyPI name | `apache-burr` (burr-redirect/README.md:40) |
| Import path after migration | `from burr.core import ...` unchanged (burr-redirect/README.md:51-53) |
| Docs site | `https://burr.apache.org/` (burr-redirect/README.md:56) |
| Repo | `https://github.com/apache/burr` (burr-redirect/README.md:57) |
| Redirect contents | no source code; pins `apache-burr` of matching version (burr-redirect/README.md:60-61) |

## .gitignore — build outputs
Verbatim excerpt (burr-redirect/.gitignore:8-12):
```
pyproject.toml
dist/
build/
*.egg-info/
```
Generated `pyproject.toml` is ignored because it is stamped per version by `generate_pyproject.py` (burr-redirect/generate_pyproject.py:190), alongside ignored `dist/`, `build/`, `*.egg-info/` (burr-redirect/.gitignore:8-12).

## build.sh — versioned build and upload flow
Usage (burr-redirect/build.sh:87-89):
```bash
./build.sh <version>
./build.sh 0.42.0
```
Guard (burr-redirect/build.sh:93-97):
```bash
if [ $# -ne 1 ]; then
    echo "Usage: $0 <version>"
    echo "Example: $0 0.42.0"
    exit 1
fi
```
Virtualenv requirement (burr-redirect/build.sh:102-107):
```bash
if [ -z "${VIRTUAL_ENV:-}" ]; then
    echo "ERROR: no active Python virtualenv detected. Activate the release venv first." >&2
    exit 1
fi
```
Release tooling is `pip install -e ".[developer]"` which provides `build` and `twine` (burr-redirect/build.sh:102-103).

| Step | Command |
|---|---|
| Stamp version + extras | `python "${SCRIPT_DIR}/generate_pyproject.py" "${VERSION}"` (burr-redirect/build.sh:113) |
| Clean previous build | `rm -rf "${SCRIPT_DIR}/dist" "${SCRIPT_DIR}/build" "${SCRIPT_DIR}"/*.egg-info` (burr-redirect/build.sh:116) |
| Build | `python -m build` in `${SCRIPT_DIR}` (burr-redirect/build.sh:119-120) |
| Validate | `twine check dist/*` (burr-redirect/build.sh:123) |
| Upload TestPyPI | `twine upload --repository testpypi dist/burr-${VERSION}*` (burr-redirect/build.sh:130) |
| Verify TestPyPI | `pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ burr==${VERSION}` (burr-redirect/build.sh:133-134) |
| Upload PyPI | `twine upload dist/burr-${VERSION}*` (burr-redirect/build.sh:137) |

The TestPyPI verify step needs `--extra-index-url https://pypi.org/simple/` so `apache-burr` resolves from real PyPI (burr-redirect/build.sh:132-134).

## generate_pyproject.py — extras mirroring generator
Usage (burr-redirect/generate_pyproject.py:171-173):
```
python generate_pyproject.py <version>
python generate_pyproject.py 0.42.0
```
Fixed paths (burr-redirect/generate_pyproject.py:186-190):
```python
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
ROOT_PYPROJECT = REPO_ROOT / "pyproject.toml"
TEMPLATE = SCRIPT_DIR / "pyproject.toml.template"
OUTPUT = SCRIPT_DIR / "pyproject.toml"
```
Placeholder (burr-redirect/generate_pyproject.py:184):
```python
PLACEHOLDER = "#OPTIONAL_DEPENDENCIES#"
```
Core functions with exact names:
- `fail(message: str) -> None` prints `ERROR: {message}` to stderr and exits nonzero (burr-redirect/generate_pyproject.py:193-196).
- `load_toml(path: Path) -> dict` parses TOML, failing on `FileNotFoundError` (`{path} not found`) or `TOMLDecodeError` (`{path} is not valid TOML: {e}`) (burr-redirect/generate_pyproject.py:199-207).
- `read_root_extras() -> list` returns alphabetically sorted extra names from root `[project.optional-dependencies]`, failing with `no [project.optional-dependencies] found in {ROOT_PYPROJECT}` when absent (burr-redirect/generate_pyproject.py:210-215).
- `render_extras(extras: list, version: str) -> str` renders the section header plus one line per extra (burr-redirect/generate_pyproject.py:218-222):
```python
lines = ["[project.optional-dependencies]"]
lines += [f'{name} = ["apache-burr[{name}]=={version}"]' for name in extras]
```
- `render_template(extras: list, version: str) -> str` substitutes the extras section at the placeholder line and replaces `VERSION` with the version, failing with `placeholder {PLACEHOLDER} not found in {TEMPLATE}...` when missing (burr-redirect/generate_pyproject.py:225-241).
- `verify(extras: list, version: str) -> None` re-parses the written file and asserts extras match (`missing={missing} unexpected={unexpected}`), each extra equals `[f"apache-burr[{name}]=={version}"]`, `dependencies == [f"apache-burr=={version}"]`, and `version == version` (burr-redirect/generate_pyproject.py:244-269).
- `main(argv: list) -> None` requires `len(argv) == 2`, reads extras, writes rendered output, verifies, and prints `Wrote {OUTPUT} for version {version} with {len(extras)} extras.` (burr-redirect/generate_pyproject.py:272-282).
TOML import fallback (burr-redirect/generate_pyproject.py:179-182):
```python
try:
    import tomllib
except ImportError:  # Python < 3.11
    import tomli as tomllib
```

## pyproject.toml.template — redirect package metadata
Build backend (burr-redirect/pyproject.toml.template:309-311):
```toml
[build-system]
requires = ["setuptools>=64"]
build-backend = "setuptools.build_meta"
```
No-code guard (burr-redirect/pyproject.toml.template:317-318):
```toml
[tool.setuptools]
py-modules = []
```
Project metadata (burr-redirect/pyproject.toml.template:320-327):
```toml
[project]
name = "burr"
version = "VERSION"
description = "This package has moved to apache-burr. Install apache-burr instead."
readme = "README.md"
requires-python = ">=3.9"
license = "Apache-2.0"
dependencies = ["apache-burr==VERSION"]
```

| Field | Value |
|---|---|
| `name` | `burr` (burr-redirect/pyproject.toml.template:321) |
| `version` | `VERSION` placeholder stamped by generator (burr-redirect/pyproject.toml.template:322) |
| `dependencies` | `apache-burr==VERSION` (burr-redirect/pyproject.toml.template:327) |
| `requires-python` | `>=3.9` (burr-redirect/pyproject.toml.template:325) |
| `license` | `Apache-2.0` (burr-redirect/pyproject.toml.template:326) |

Extras slot (burr-redirect/pyproject.toml.template:329-332):
```toml
# The optional-dependencies section is generated by generate_pyproject.py from
# the extras declared in the repository root pyproject.toml, so the redirect
# package never drifts out of sync with apache-burr. Do not list extras here.
#OPTIONAL_DEPENDENCIES#
```
Project URLs (burr-redirect/pyproject.toml.template:334-338):
```toml
[project.urls]
Homepage = "https://burr.apache.org/"
Documentation = "https://burr.apache.org/docs"
Repository = "https://github.com/apache/burr"
"Bug Tracker" = "https://github.com/apache/burr/issues"
```

**Covers:** burr-redirect/.gitignore, burr-redirect/README.md, burr-redirect/build.sh, burr-redirect/generate_pyproject.py, burr-redirect/pyproject.toml.template
