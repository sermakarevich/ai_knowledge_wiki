> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# scripts
**In one sentence:** The `scripts/` component provides standalone maintenance automation for running TypeScript notebook examples and for verifying dependency version sync between Deno and npm manifests.
## Key points
- `scripts/run_notebook.py` implements an extract-compile-run pipeline that extracts TypeScript from a notebook file, compiles it with `tsc`, and executes the output with `node` (`scripts/run_notebook.py:153-156`).
- `extract_code_blocks(content, title)` finds fenced ````typescript` blocks with a regex, filters by `title` metadata, hoists `import` lines, and drops empty `;` lines (`scripts/run_notebook.py:15-53`).
- `extract_ts_code(file_path, title, strip_env)` reads `.ipynb` files via `jupytext` (`fmt="ipynb"` → `fmt="py:percent"`) and other files via `extract_code_blocks`, then strips `#`-prefixed lines and rewrites `process.env.X = "..."` from the environment (`scripts/run_notebook.py:56-84`).
- `get_tsconfig_options(tsconfig_path)` reads `tsconfig.json` `compilerOptions` and converts each entry to `--key value` CLI flags, skipping values for booleans and joining lists with commas (`scripts/run_notebook.py:87-105`).
- `compile_ts_code(ts_code, tsconfig_options)` writes `temp.ts`, runs `npx tsc temp.ts` plus tsconfig options plus `--skipLibCheck`, and reads back `dist/temp.js` (`scripts/run_notebook.py:108-126`).
- `run_js_code(js_code_path)` executes `npx node <path>` with `subprocess.Popen`, returning stdout and raising `RuntimeError` on non-zero exit (`scripts/run_notebook.py:129-140`).
- The script CLI takes positional `filename` plus optional `--title` and `--keep-env` (which preserves env assignments via `strip_env=not args.keep_env`) (`scripts/run_notebook.py:145-153`).
- `scripts/validate_deps_sync.ts` `main()` parses `deno.json` `imports` and `examples/package.json` `devDependencies`, normalizes `npm:` versions, and throws on invalid semver, missing entries, or `package.json < deno.json` mismatches while skipping `latest` (`scripts/validate_deps_sync.ts:13-62`).
---
## run_notebook.py
Notebook TypeScript extractor, compiler, and runner (`scripts/run_notebook.py:1-157`).

Verbatim excerpt (`scripts/run_notebook.py:10-12`):
```
tsconfig_path = "tsconfig.json"
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)
```

Verbatim excerpt (`scripts/run_notebook.py:15-18`):
```
def extract_code_blocks(content: str, title: Optional[str] = None):
    code_block_regex = re.compile(
        r"```typescript(?:[ ]+([^\n]+))?\n([\s\S]*?)```", re.DOTALL
    )
```

Title filtering and import hoisting (`scripts/run_notebook.py:29-48`):
```
    for metadata, code in matches:
        print("Metadata", metadata)
        if metadata:
            m = {}
            metadata_parts = metadata.split(",")
            for part in metadata_parts:
                key, value = part.split("=", 1)
                m[key] = value.strip().strip('"')
            metadata = m
            if "title" in metadata and title and metadata["title"] != title:
                logger.info(f'Skipping code block with id: {metadata["title"]}')
                continue
        lines = re.split(r";(?=\n|$)", code)
        for line in lines:
            if line.strip().startswith("import "):
                imports.add(line.rstrip(";"))
```

Environment rewriting and comment stripping (`scripts/run_notebook.py:56-84`):
```
def extract_ts_code(
    file_path: str, title: str | None = None, strip_env: bool = True
) -> str:
    def replace_env_vars(match):
        env_var = match.group(1)
        env_value = os.environ.get(env_var, "")
        return f'process.env.{env_var} = "{env_value}"'
```

| Function | Exact parameters |
|---|---|
| `extract_code_blocks` | `content: str`, `title: Optional[str] = None` (`scripts/run_notebook.py:15`) |
| `extract_ts_code` | `file_path: str`, `title: str \| None = None`, `strip_env: bool = True` (`scripts/run_notebook.py:56-58`) |
| `get_tsconfig_options` | `tsconfig_path: str` (`scripts/run_notebook.py:87`) |
| `compile_ts_code` | `ts_code: str`, `tsconfig_options: list` (`scripts/run_notebook.py:108`) |
| `run_js_code` | `js_code_path: str` (`scripts/run_notebook.py:129`) |

Compile and run (`scripts/run_notebook.py:110-133`):
```
    temp_file_path = "temp.ts"
    with open(temp_file_path, "w") as f:
        f.write(ts_code)
    cmd = ["npx", "tsc", temp_file_path] + tsconfig_options + ["--skipLibCheck"]
```
```
    compiled_js_path = "dist/" + temp_file_path.replace(".ts", ".js")
```
```
    process = subprocess.Popen(
        ["npx", "node", js_code_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
```

| CLI flag | Definition |
|---|---|
| `filename` | Positional `str`, `help="Path to the Jupyter notebook file."` (`scripts/run_notebook.py:148`) |
| `--title` | Optional `str`, `help="Title of the code block(s) to run."` (`scripts/run_notebook.py:149`) |
| `--keep-env` | `action="store_true"`, `help="Keep the environment."`, wired as `strip_env=not args.keep_env` (`scripts/run_notebook.py:150-153`) |

## validate_deps_sync.ts
Deno-to-npm dependency sync validator (`scripts/validate_deps_sync.ts:1-64`).

Verbatim excerpt (`scripts/validate_deps_sync.ts:4-11`):
```
type DenoJson = {
  imports: Record<string, string>;
};

type PackageJson = {
  // Only adding the fields we care about
  devDependencies: Record<string, string>;
};
```

Verbatim excerpt (`scripts/validate_deps_sync.ts:14-17`):
```
  const denoJson: DenoJson = JSON.parse(fs.readFileSync("deno.json", "utf-8"));
  const packageJson: PackageJson = JSON.parse(
    fs.readFileSync("examples/package.json", "utf-8")
  );
```

Version normalization and validation (`scripts/validate_deps_sync.ts:20-34`):
```
  const denoDeps = Object.entries(denoJson.imports).map(([name, version]) => {
    let depName = name.endsWith("/") ? name.slice(0, -1) : name;
    let depVersion = version
      .replace(/^npm:\/?(.*)/g, "$1")
      .replace(depName, "");
    depVersion = depVersion.replace(/@.*$/, "").replace(/\/$/, "");
    if (!depVersion || depVersion === "") {
      depVersion = "latest";
    }
```

| Check | Behavior |
|---|---|
| Invalid semver | Throws `Invalid version for ${depName}: ${depVersion}` unless `latest` or `semver.valid(depVersion)` (`scripts/validate_deps_sync.ts:30-33`) |
| Missing npm entry | Throws `Dependency ${denoDep.name} is not in the package.json file` (`scripts/validate_deps_sync.ts:40-44`) |
| `latest` Deno version | Skips comparison, assumed correct (`scripts/validate_deps_sync.ts:47-50`) |
| Version mismatch | Throws `Version mismatch ... package.json version ... is less than deno.json version ...` when cleaned versions differ and `!semver.gte(cleanedPackageJsonVersion, denoDep.version)` (`scripts/validate_deps_sync.ts:51-60`) |

**Covers:** `scripts/run_notebook.py`, `scripts/validate_deps_sync.ts`
