> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component automates publishing the `lmnr` Python package to PyPI whenever a `v*` tag is pushed.
## Key points
- Defines a single workflow named `Publish Python Package` in `.github/workflows/publish.yml:1`.
- Triggers only on `push` of tags matching `v*` (`.github/workflows/publish.yml:3-6`).
- Sets top-level job permission `contents: read` (`.github/workflows/publish.yml:8-9`).
- Runs a single `publish` job on `ubuntu-latest` targeting the `pypi` environment at `https://pypi.org/p/lmnr/` (`.github/workflows/publish.yml:12-16`).
- Grants the `publish` job `id-token: write` for trusted PyPI publishing (`.github/workflows/publish.yml:17-18`).
- Builds with `uv` on Python `3.10`: `uv sync --all-extras --dev` then `uv build` (`.github/workflows/publish.yml:21-28`, `.github/workflows/publish.yml:42-43`).
- Fails the release when the git tag version does not equal the `version = "..."` in `pyproject.toml` (`.github/workflows/publish.yml:29-41`).
- Publishes via `pypa/gh-action-pypi-publish@release/v1` (`.github/workflows/publish.yml:44-45`).
---
## Publish workflow (.github/workflows/publish.yml)
Trigger and top-level permissions, verbatim:

```yaml
name: Publish Python Package (.github/workflows/publish.yml:1)

on: (.github/workflows/publish.yml:3)
  push: (.github/workflows/publish.yml:4)
    tags: (.github/workflows/publish.yml:5)
      - 'v*' (.github/workflows/publish.yml:6)

permissions: (.github/workflows/publish.yml:8)
  contents: read (.github/workflows/publish.yml:9)
```

Job, environment, and per-job permissions, verbatim:

```yaml
jobs: (.github/workflows/publish.yml:11)
  publish: (.github/workflows/publish.yml:12)
    runs-on: ubuntu-latest (.github/workflows/publish.yml:13)
    environment: (.github/workflows/publish.yml:14)
      name: pypi (.github/workflows/publish.yml:15)
      url: https://pypi.org/p/lmnr/ (.github/workflows/publish.yml:16)
    permissions: (.github/workflows/publish.yml:17)
      id-token: write (.github/workflows/publish.yml:18)
```

| Step `name` / `uses` | `with` / `run` | Purpose |
|---|---|---|
| `actions/checkout@v4` (`.github/workflows/publish.yml:20`) | — | Check out tagged source |
| `Install uv` / `astral-sh/setup-uv@v4` (`.github/workflows/publish.yml:21-22`) | — | Provide `uv` toolchain |
| `Set up Python` / `actions/setup-python@v5` (`.github/workflows/publish.yml:23-24`) | `python-version: '3.10'` (`.github/workflows/publish.yml:25-26`) | Pin interpreter to `3.10` |
| `Install the project` (`.github/workflows/publish.yml:27`) | `run: uv sync --all-extras --dev` (`.github/workflows/publish.yml:28`) | Install project plus all extras |
| `Verify tag matches package version` (`.github/workflows/publish.yml:29`) | `run: \|` multi-line shell (`.github/workflows/publish.yml:30`) | Gate release on tag/version match |
| `Build package` (`.github/workflows/publish.yml:42`) | `run: uv build` (`.github/workflows/publish.yml:43`) | Build sdist/wheel |
| `Publish package` (`.github/workflows/publish.yml:44`) | `uses: pypa/gh-action-pypi-publish@release/v1` (`.github/workflows/publish.yml:45`) | Upload to PyPI via OIDC |

Tag/version gate, verbatim (`.github/workflows/publish.yml:30-41`):

```sh
# Extract version from tag (remove 'v' prefix)
TAG_VERSION=${GITHUB_REF#refs/tags/v}
# Extract version from pyproject.toml
PACKAGE_VERSION=$(grep -oP '(?<=version = ")[^"]+' pyproject.toml)
echo "Tag version: $TAG_VERSION"
echo "Package version: $PACKAGE_VERSION"
# Check if versions match
if [ "$TAG_VERSION" != "$PACKAGE_VERSION" ]; then
  echo "Error: Tag version ($TAG_VERSION) does not match package version ($PACKAGE_VERSION)"
  exit 1
fi
```

**Covers:** `.github/workflows/publish.yml`
