[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory holds repository maintenance and demo-lifecycle helpers — a Python rename-inventory guard plus bash wrappers that provision, run, and tear down the disposable EKS demo stack.
## Key points
- `scripts/check_rename_inventory.py` rejects retired names from the Julep hard cutover by parsing a TSV inventory block delimited by `<!-- rename-inventory:start -->` / `<!-- rename-inventory:end -->` markers (`scripts/check_rename_inventory.py:21-22`).
- The guard compiles each `old` name into a regex with `prefix` or `token` match modes via `_compile_pattern` and sorts renames longest-first so longer names win overlap (`scripts/check_rename_inventory.py:112-118`).
- The guard scans a fixed target list (`julep`, `tests`, `scripts`, `docs`, `docs-site`, `.github`, `examples`, `infra`, `tooling`, plus root files) while excluding caches, `node_modules`, binary suffixes, and changelog paths (`scripts/check_rename_inventory.py:29-44`, `scripts/check_rename_inventory.py:168-184`).
- `scripts/eks-demo-network.sh` provides the shared `resolve_eks_demo_network()` helper that resolves `DEMO_AWS_REGION`, `DEMO_VPC_ID`, and `DEMO_SUBNET_IDS_JSON` from env, Terraform outputs, or default-VPC discovery (`scripts/eks-demo-network.sh:8-12`).
- `scripts/eks-demo-up.sh` and `scripts/eks-demo-down.sh` wrap `terraform init` plus `apply` / `destroy` in `infra/terraform/envs/demo` with a fixed set of `-var=` demo flags (`scripts/eks-demo-up.sh:13-25`, `scripts/eks-demo-down.sh:10-12`).
- `scripts/eks-demo-run.sh` connects to the demo cluster, port-forwards Temporal, and executes the `llm_weather_agent` durable run against real Anthropic reasoning and RDS-backed Temporal (`scripts/eks-demo-run.sh:23-60`).
- `scripts/temporal-ui.sh` and `scripts/eks-demo-clean-legacy.sh` handle out-of-band operations: SSM-tunneled access to the Temporal web UI, and deletion of legacy cluster/ECR/IAM demo resources (`scripts/temporal-ui.sh:1-7`, `scripts/eks-demo-clean-legacy.sh:4-9`).
---
## Rename-inventory guard
Enforces the hard-cutover rename (`scripts/check_rename_inventory.py:1-2`):

```python
"""Reject names retired by the Julep hard cutover."""
```

Core types and rendering (`scripts/check_rename_inventory.py:87-109`):

```python
@dataclass(frozen=True)
class Rename:
    category: str
    match: str
    old: str
    new: str
    pattern: re.Pattern[str]

@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    column: int
    matched: str
    rename: Rename

    def render(self) -> str:
        return (
            f"{self.path}:{self.line}:{self.column}: forbidden {self.matched!r}; "
            f"replace {self.rename.old!r} with {self.rename.new!r} "
            f"[{self.rename.category}]"
        )
```

Pattern compilation distinguishes prefix vs token matches (`scripts/check_rename_inventory.py:112-118`):

```python
def _compile_pattern(old: str, match_mode: str) -> re.Pattern[str]:
    before = rf"(?<![{_IDENTIFIER_CHARS}])" if old[0].isalnum() or old[0] == "_" else ""
    escaped = re.escape(old)
    if match_mode == "prefix":
        return re.compile(before + escaped + rf"[{_IDENTIFIER_CHARS}-]*")
    after = rf"(?![{_IDENTIFIER_CHARS}])" if old[-1].isalnum() or old[-1] == "_" else ""
    return re.compile(before + escaped + after)
```

Inventory loading validates the TSV block (`scripts/check_rename_inventory.py:121-165`): skips blank lines, fences, and the `category\tmatch\told\tnew` header; requires exactly four tab-separated non-empty columns; restricts match mode to `{"prefix", "token"}`; refuses bare token `ca`; requires `old != new`; rejects duplicate `old` names; errors on missing markers or empty inventory.

| CLI flag | Default | Meaning (`scripts/check_rename_inventory.py:270-283`) |
|---|---|---|
| `--root` | guard script's parent repository (`Path(__file__).resolve().parents[1]`) | Repository root to scan |
| `--inventory` | `<root>/docs/rename-inventory.md` | Inventory path to parse |

Exit contract in `main` (`scripts/check_rename_inventory.py:286-303`): `2` on `OSError`/`ValueError` (`rename inventory guard error: ...`), `0` with `rename inventory guard: clean` when no findings, `1` plus one `finding.render()` line each and `rename inventory guard: N violation(s)` otherwise.

Scan scoping (`scripts/check_rename_inventory.py:29-70`):

```python
_SCAN_TARGETS = (
    "julep", "tests", "scripts", "docs", "docs-site", ".github",
    "examples", "infra", "tooling", ".gitignore",
    "CONTRIBUTING.md", "README.md", "TODOS.md", "pyproject.toml",
)
_EXCLUDED_PATHS = frozenset({
    "docs/rename-inventory.md",
    "scripts/check_rename_inventory.py",
})
```

`_is_excluded` (`scripts/check_rename_inventory.py:168-184`) additionally skips `docs-site/.next`, `docs-site/out`, `docs/plans`, `docs/superpowers`, binary suffixes (`.gif`, `.gz`, `.ico`, `.jpeg`, `.jpg`, `.pdf`, `.png`, `.pyc`, `.tar`, `.wasm`, `.whl`, `.zip`), cache/tool dirs (`.git`, `.mypy_cache`, `.pytest_cache`, `.ruff_cache`, `.venv`, `__pycache__`, `node_modules`, `wasi_wheels`), and any path part starting with `changelog` (case-insensitive). Overlap handling in `_line_findings` (`scripts/check_rename_inventory.py:219-246`) tracks occupied spans so the longest-first rename order wins. Category-scoped allow-lists (`scripts/check_rename_inventory.py:72-84`) exempt migration-diagnostic data in `julep/_env.py`, `julep/cli/config.py`, `julep/cli/doctor.py`, `tests/cli/test_config.py`, `tests/cli/test_doctor.py` and resource literals (`ca-bundle.crt`, `ca-certificates.crt`) in `tooling/sandbox-k8s/Dockerfile` / `setup.sh`.

## EKS demo network resolver
Shared sourcing helper, not a standalone command (`scripts/eks-demo-network.sh:1-7`):

```bash
# Resolve the explicit Terraform network inputs used by the disposable demo.
# Production callers pass vpc_id/private_subnet_ids directly and never enable
# allow_public_subnets_for_demo.
resolve_eks_demo_network() {
  local tf_dir="$1"
```

Resolution precedence (`scripts/eks-demo-network.sh:12-40`):

| Variable | Precedence |
|---|---|
| `DEMO_AWS_REGION` | `${DEMO_AWS_REGION:-${AWS_REGION:-}}` → `terraform output -raw aws_region` → `us-east-1` |
| `DEMO_VPC_ID` | `${DEMO_VPC_ID:-}` → `terraform output -raw vpc_id` → default-VPC lookup via `aws ec2 describe-vpcs --filters Name=is-default,Values=true`; fails with `no default VPC found; set DEMO_VPC_ID and DEMO_SUBNET_IDS_JSON` |
| `DEMO_SUBNET_IDS_JSON` | `${DEMO_SUBNET_IDS_JSON:-}` → `terraform output -json private_subnet_ids` → `aws ec2 describe-subnets` filtered to available subnets, minus `${DEMO_EXCLUDED_AZS:-us-east-1e}`, requiring ≥2 subnets in distinct AZs |

Final validation (`scripts/eks-demo-network.sh:72-87`) re-parses with Python: must be a JSON list of ≥2 distinct strings each starting with `subnet-`, else `DEMO_SUBNET_IDS_JSON must be a JSON list of at least two distinct subnet IDs`; output is sorted with compact separators.

## Demo bring-up and teardown
`scripts/eks-demo-up.sh` (`scripts/eks-demo-up.sh:1-27`):

```bash
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TF_DIR="$ROOT_DIR/infra/terraform/envs/demo"
BUILD_CTX="${TMPDIR:-/tmp}/julep-v2-eks-demo-build"
# shellcheck source=eks-demo-network.sh
. "$ROOT_DIR/scripts/eks-demo-network.sh"

terraform -chdir="$TF_DIR" init
resolve_eks_demo_network "$TF_DIR"
terraform -chdir="$TF_DIR" apply -auto-approve \
  -var=aws_region="$DEMO_AWS_REGION" \
  -var=vpc_id="$DEMO_VPC_ID" \
  -var=private_subnet_ids="$DEMO_SUBNET_IDS_JSON" \
  -var=allow_public_subnets_for_demo=true \
  -var=cluster_endpoint_public_access=true \
  -var=rds_deletion_protection=false \
  -var=rds_skip_final_snapshot=true \
  -var=release_bucket_force_destroy=true \
  -var=deploy_demo_worker=true \
  -var=secrets_recovery_window_days=0 \
  "$@"
```

Post-apply steps (`scripts/eks-demo-up.sh:28-74`): reads `aws_region`, `cluster_name`, `worker_image_uri` outputs; `aws eks update-kubeconfig`; optionally templates `infra/k8s/temporal-ui-ingress.yaml` with `__SUBNET_IDS__` / `__VPC_CIDR__` when `temporal_ui_enabled == "true"`; ECR docker login; rebuilds a clean build context via `rsync` of `pyproject.toml`, `README.md`, `LICENSE`, `julep/`, and `tooling/k3d-llm-demo/Dockerfile` plus `llm_weather_agent.py`; refuses to build if `.env`, `*.tfstate`, or `.terraform` leaked in; then `docker build`, `docker push`, and status probes.

`scripts/eks-demo-down.sh` (`scripts/eks-demo-down.sh:1-22`) sources the same network helper, runs `terraform init` + `resolve_eks_demo_network`, deletes the `temporal-web` ingress in namespace `temporal` first so EKS Auto Mode deprovisions the ALB before VPC teardown, then `terraform destroy -auto-approve` with the same `-var=` set.

`scripts/eks-demo-clean-legacy.sh` (`scripts/eks-demo-clean-legacy.sh:1-9`) removes pre-Terraform demo resources with its own defaults:

```bash
AWS_REGION="${AWS_REGION:-us-east-1}"
CLUSTER_NAME="${CLUSTER_NAME:-julep-v2-auto-20260610}"
ECR_REPO="${ECR_REPO:-julep-worker-llm-demo}"
CLUSTER_ROLE="${CLUSTER_ROLE:-JulepV2EksAutoClusterRole}"
NODE_ROLE="${NODE_ROLE:-JulepV2EksAutoNodeRole}"
```

It deletes namespaces `julep-demo temporal keda`, the EKS cluster, the ECR repo, detaches seven AWS-managed policies across the two roles, deletes both roles, and echoes `Legacy demo resources removed if they existed.` (`scripts/eks-demo-clean-legacy.sh:10-39`).

## Demo run
`scripts/eks-demo-run.sh` (`scripts/eks-demo-run.sh:1-20`) requires `$ROOT_DIR/.env` with `ANTHROPIC_API_KEY`, sources it with `set -a`, and defaults `LOCAL_PORT` to `17233`. Execution flow (`scripts/eks-demo-run.sh:23-60`): reads Terraform `aws_region` / `cluster_name`; `aws eks update-kubeconfig`; creates/applies the `llm-keys` secret in `julep-demo`; exports `TEMPORAL_PAYLOAD_KEYS` / `TEMPORAL_PAYLOAD_KEY_ID` from the `temporal-payload-codec` secret; waits on `deploy/temporal-frontend`; port-forwards `svc/temporal-frontend` to `$LOCAL_PORT:7233`; polls `127.0.0.1:$LOCAL_PORT` up to 30s; then runs the embedded Python durable client (`PYTHONPATH="$ROOT_DIR/tooling/k3d-llm-demo"`, interpreter `${PYTHON:-$ROOT_DIR/.venv/bin/python}` falling back to `python3`) that builds `encrypted_payload_converter(parse_aes_gcm_keyring(...))`, connects to `127.0.0.1:$LOCAL_PORT`, and calls `AGENT.deploy(client, session_id=f"eks-rds-llm-demo-{int(time.time())}", input=QUESTION)`.

## Temporal UI tunnel
`scripts/temporal-ui.sh` (`scripts/temporal-ui.sh:1-11`) tunnels `localhost:${LOCAL_PORT:-8233}` to the internal ALB via the SSM bastion. It reads `aws_region`, `cluster_name`, `temporal_ui_bastion_instance_id`, and `temporal_team_role_arn` from Terraform outputs; exits if no bastion (`No bastion provisioned. Set team_principal_arns and re-run scripts/eks-demo-up.sh.`); optionally assumes the team role when `ASSUME_TEAM_ROLE=1`; resolves the ALB hostname from `kubectl -n temporal get ingress temporal-web`; then `exec aws ssm start-session --target "$BASTION_ID" --document-name AWS-StartPortForwardingSessionToRemoteHost --parameters "host=${ALB_HOST},portNumber=80,localPortNumber=${LOCAL_PORT}"` (`scripts/temporal-ui.sh:24-51`).

**Covers:** `scripts/check_rename_inventory.py`, `scripts/eks-demo-clean-legacy.sh`, `scripts/eks-demo-down.sh`, `scripts/eks-demo-network.sh`, `scripts/eks-demo-run.sh`, `scripts/eks-demo-up.sh`, `scripts/temporal-ui.sh`
