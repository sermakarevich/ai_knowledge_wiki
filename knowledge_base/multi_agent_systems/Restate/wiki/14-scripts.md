[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** `scripts/` in this chunk is the `scripts/loadtest-environment/` CDK project that provisions a reproducible AWS EC2 testbed plus reference configs and `wrk` drivers for Restate performance testing.
## Key points
- The component is scoped to `scripts/loadtest-environment/`, described as a CDK project that “creates reproducible environments for testing Restate performance” requiring an AWS account bootstrapped for CDK and `npm` (`scripts/loadtest-environment/README.md:1`).
- The CDK entrypoint `bin/loadtest-env.ts` defines three instance presets and three EBS presets and instantiates `LoadTestEnvironmentStack` as `restate-ebs-testbed` with `INSTANCE_TYPE_X86_4_VCPU_8GB_RAM` and `EBS_VOLUME_MID` (`scripts/loadtest-environment/bin/loadtest-env.ts:19`).
- `lib/loadtest-environment-stack.ts` extends `cdk.Stack` with props `instanceType: ec2.InstanceType`, `vpcId: string | undefined`, `ebsVolume: ec2.EbsDeviceProps | undefined` and builds SSH `KeyPair`, EC2 `InstanceRole`/`InstanceProfile`, `InvokerRole`, and `AssumeInvokerRolePolicy` (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:7`).
- The same stack provisions exactly three Restate nodes (`for (let n = 1; n <= 3; n++)`) on Ubuntu 24.04 AMIs with a 200 GiB GP2 root volume, plus a separate `T4G LARGE` Grafana/Prometheus instance that scrapes node-exporter `:9100` and Restate `:5122`/`/metrics` (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:60`).
- The reference config `config/restate-1.1.0.toml` pins `roles = ["worker", "admin", "metadata-store"]`, `cluster-name = "perftest"`, `bootstrap-num-partitions = 24`, and section blocks `[worker]`, `[admin]`, `[ingress]`, `[bifrost]`, `[metadata-store]`, `[networking]`, `[log-server]` (`scripts/loadtest-environment/config/restate-1.1.0.toml:1`).
- The load drivers are `tests/get.lua` (per-thread `Counter/<key>/get` GET generator) and `run-test-200c-5m.sh` (`wrk -t 8 -c 200 --latency -d5m`) / `run-test-400c-5m.sh` (`wrk -t 16 -c 400 --latency -d5m`) against `http://127.0.0.1:8080` (`scripts/loadtest-environment/tests/get.lua:17`).
- Operations glue is `get-node-info.sh` (reads `cdk-outputs.json` via `jq`, fetches the SSH key with `aws ssm get-parameters`, writes `private-key.pem`/`nodes.txt`) and `package.json` script `deploy: npx cdk deploy --outputs-file cdk-outputs.json --require-approval never` (`scripts/loadtest-environment/get-node-info.sh:16`).
---
## CDK app entrypoint (`bin/loadtest-env.ts`)
Instantiates one stack; default is the x86 4vCPU/8GB node with the MID GP3 volume on the default VPC:

```ts
new LoadTestEnvironmentStack(app, `restate-ebs-testbed`, {
  env: {
    account: process.env.CDK_DEFAULT_ACCOUNT,
    region: process.env.CDK_DEFAULT_REGION,
  },
  instanceType: INSTANCE_TYPE_X86_4_VCPU_8GB_RAM,
  vpcId: undefined, // use default VPC unless specified
  ebsVolume: EBS_VOLUME_MID, // optional EBS volume
});
```

| Symbol | Exact definition | Meaning |
|---|---|---|
| `INSTANCE_TYPE_MID` | `ec2.InstanceType.of(ec2.InstanceClass.M6G, ec2.InstanceSize.XLARGE2)` | Graviton2 arm64, 8vCPU x 32GB RAM (`scripts/loadtest-environment/bin/loadtest-env.ts:19`) |
| `INSTANCE_TYPE_X86_4_VCPU_8GB_RAM` | `ec2.InstanceType.of(ec2.InstanceClass.C6I, ec2.InstanceSize.XLARGE)` | Xeon x86_64 4vCPU x 8GB RAM, the deployed default (`scripts/loadtest-environment/bin/loadtest-env.ts:22`) |
| `INSTANCE_TYPE_HIGH` | `ec2.InstanceType.of(ec2.InstanceClass.C6ID, ec2.InstanceSize.XLARGE8)` | Xeon x86_64 32vCPU x 64GB RAM, 1.9TB local NVMe SSD (`scripts/loadtest-environment/bin/loadtest-env.ts:25`) |
| `EBS_VOLUME_MID` | `GP3, volumeSize: 64, deleteOnTermination: true, iops: 3_000, throughput: 250` | Deployed default (`scripts/loadtest-environment/bin/loadtest-env.ts:27`) |
| `EBS_VOLUME_HIGH` | `GP3, volumeSize: 64, deleteOnTermination: true, iops: 16_000, throughput: 1_000` | Higher-throughput option (`scripts/loadtest-environment/bin/loadtest-env.ts:35`) |
| `EBS_VOLUME_ULTRA` | `IO2, volumeSize: 64, deleteOnTermination: true, iops: 64_000` | Max-IOPS option (`scripts/loadtest-environment/bin/loadtest-env.ts:43`) |

CDK invocation is fixed by `cdk.json:2` (`scripts/loadtest-environment/cdk.json:2`):

```json
"app": "npx ts-node --prefer-ts-exts bin/loadtest-env.ts"
```

## Environment stack (`lib/loadtest-environment-stack.ts`)
Interface and IAM/role wiring (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:7`):

```ts
export interface LoadTestEnvironmentStackProps extends cdk.StackProps {
  instanceType: ec2.InstanceType;
  vpcId: string | undefined;
  ebsVolume: ec2.EbsDeviceProps | undefined;
}
```

```ts
const keyPair = new ec2.KeyPair(this, "SshKeypair");
const instanceRole = new iam.Role(this, "InstanceRole", {
  assumedBy: new iam.ServicePrincipal("ec2.amazonaws.com"),
  managedPolicies: [iam.ManagedPolicy.fromAwsManagedPolicyName("AmazonSSMManagedInstanceCore")],
});
```

Node provisioning loop creates `N1`–`N3`, spreading across `vpc.publicSubnets` and emitting `InstanceId<n>`, `Node<n>` (public DNS), and `NodeInternalIpAddress<n>` outputs (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:60`):

```ts
for (let n = 1; n <= 3; n++) {
  const node = new ec2.Instance(this, `N${n}`, {
    instanceProfile,
    vpc,
    vpcSubnets: { subnets: [subnets[n % subnets.length]] },
    instanceType: props.instanceType,
```

Base user-data installs the build/load toolchain and creates `/restate-data` (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:39`):

```sh
apt-get install -y make cmake clang protobuf-compiler rustup npm wrk tmux htop podman podman-docker jq prometheus-node-exporter
mkdir /restate-data
```

The observability node is a separate `GrafanaInstance` of type `T4G LARGE` installing `grafana` + `prometheus` and appending two scrape jobs (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:130`):

```yaml
- job_name: 'restate-cluster-nodes'
  scrape_interval: 5s
  static_configs:
    - targets: ['${nodes[0].instancePrivateIp}:9100']
- job_name: 'restate-cluster-restate'
  metrics_path: '/metrics'
  scrape_interval: 5s
```

| Output | Value |
|---|---|
| `InstanceId<n>` / `Node<n>` / `NodeInternalIpAddress<n>` | Per-node ID, public DNS, private IP (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:87`) |
| `GrafanaNode` / `GrafanaInstanceId` / `GrafanaAddress` | Grafana DNS, ID, `http://<dns>:3000` (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:153`) |
| `KeyArn` | `keyPair.privateKey.parameterArn` for SSM key retrieval (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:161`) |

The stack opens all traffic internally and from anywhere (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:157`):

```ts
securityGroup.addIngressRule(securityGroup, ec2.Port.allTraffic());
securityGroup.addIngressRule(ec2.Peer.anyIpv4(), ec2.Port.allTraffic());
```

## Reference server config (`config/restate-1.1.0.toml`)
Top-level keys (`scripts/loadtest-environment/config/restate-1.1.0.toml:1`):

```toml
roles = ["worker", "admin", "metadata-store"]
cluster-name = "perftest"
allow-bootstrap = true
bind-address = "0.0.0.0:5122"
advertised-address = "http://127.0.0.1:5122/"
bootstrap-num-partitions = 24
shutdown-timeout = "1m"
```

Selected tuned values:

| Section | Exact parameters |
|---|---|
| `[worker.invoker]` | `inactivity-timeout = "1m"`, `abort-timeout = "1m"`, `message-size-warning = "10.0 MB"`, `in-memory-queue-length-limit = 1056784`, `concurrent-invocations-limit = 100` (`scripts/loadtest-environment/config/restate-1.1.0.toml:72`) |
| `[worker.storage]` | `rocksdb-disable-wal = true`, `rocksdb-memory-budget = "1.4 GB"`, `num-partitions-to-share-memory-budget = 24` (`scripts/loadtest-environment/config/restate-1.1.0.toml:55`) |
| `[admin]` / `[admin.query-engine]` | `bind-address = "0.0.0.0:9070"`, `memory-size = "4.0 GB"`, `pgsql-bind-address = "0.0.0.0:9071"` (`scripts/loadtest-environment/config/restate-1.1.0.toml:85`) |
| `[ingress]` | `bind-address = "0.0.0.0:8080"`, `kafka-clusters = []` (`scripts/loadtest-environment/config/restate-1.1.0.toml:97`) |
| `[bifrost.local]` | `writer-batch-commit-count = 5000`, `writer-batch-commit-duration = "0s"`, `rocksdb-memory-budget = "1.4 GB"` (`scripts/loadtest-environment/config/restate-1.1.0.toml:106`) |

## Load drivers (`tests/`)
`tests/get.lua` builds a unique key per request from thread `id` and counter `i` (`scripts/loadtest-environment/tests/get.lua:17`):

```lua
request = function()
    wrk.headers["Connection"] = "Keep-Alive"
    rand_key = "key-" .. id .. "-" .. i
    i = i + 1
    path = "/Counter/" .. rand_key .. "/get"
    return wrk.format("GET", path)
end
```

| Script | Exact `wrk` invocation | Intended capacity |
|---|---|---|
| `tests/run-test-200c-5m.sh` | `wrk -t 8 -c 200 --latency -d5m -s get.lua http://127.0.0.1:8080` (`scripts/loadtest-environment/tests/run-test-200c-5m.sh:23`) | Saturation test for moderate-capacity instances |
| `tests/run-test-400c-5m.sh` | `wrk -t 16 -c 400 --latency -d5m -s get.lua http://127.0.0.1:8080` (`scripts/loadtest-environment/tests/run-test-400c-5m.sh:25`) | Saturation test for larger-capacity instances |

Both scripts document the same three-step setup: start `restate-server --config-file .../restate-1.1.0-performance.toml`, start `mock-service-endpoint`, then `restate deployments register http://localhost:9080 --yes` (`scripts/loadtest-environment/tests/run-test-200c-5m.sh:17`).

Benchmark procedure in `docs/benchmarking.md:3` (`scripts/loadtest-environment/docs/benchmarking.md:3`):

```sh
cargo run --release --bin restate-server ...
cargo run --release -p mock-service-endpoint --bin mock-service-endpoint
restate deployments register http://localhost:9080 --yes
```

## Node discovery (`get-node-info.sh`)
Extracts the SSH key and sorted `Node*` outputs from `cdk-outputs.json` (`scripts/loadtest-environment/get-node-info.sh:16`):

```bash
STACK_NAME=$(jq -r 'keys | .[0]' cdk-outputs.json)
aws ssm get-parameters \
    --name "$(jq -r --arg stack_name "${STACK_NAME}" '.[$stack_name].KeyArn' cdk-outputs.json)" \
    --with-decryption --query "Parameters[0].Value" --output text > private-key.pem
chmod 600 private-key.pem
jq -r --arg stack_name "${STACK_NAME}" \
  '.[$stack_name] | to_entries | sort_by(.key) | .[] | select(.key | test("^Node")) | .value' \
  cdk-outputs.json > nodes.txt
```

Connection methods from `README.md:16` (`scripts/loadtest-environment/README.md:16`): `ssh -i private-key.pem -l ubuntu ${node-public-ip}` or `aws ssm start-session --target <instance-id>`; Grafana login is `admin` / `admin`; stop with `aws ec2 stop-instances`, destroy with `npx cdk destroy`.

## Project scaffolding
`package.json` deploy shortcut (`scripts/loadtest-environment/package.json:5`):

```json
"deploy": "npx cdk deploy --outputs-file cdk-outputs.json --require-approval never"
```

`tsconfig.json` targets `ES2020`/`commonjs` with `strict: true`, `inlineSourceMap: true`, `experimentalDecorators: true` (`scripts/loadtest-environment/tsconfig.json:2`). `.prettierrc` sets `trailingComma: all`, `tabWidth: 2`, `semi: true`, `printWidth: 120` (`scripts/loadtest-environment/.prettierrc:1`). `.gitignore` ignores `*.js`, `*.d.ts`, `cdk.out`, `node_modules`, `package-lock.json` except `!jest.config.js` (`scripts/loadtest-environment/.gitignore:1`). No files in this chunk were truncated.

**Covers:** `scripts/loadtest-environment/` — `.gitignore`, `.prettierrc`, `LICENSE`, `README.md`, `bin/loadtest-env.ts`, `cdk.json`, `config/restate-1.1.0.toml`, `docs/benchmarking.md`, `get-node-info.sh`, `lib/loadtest-environment-stack.ts`, `package.json`, `tests/get.lua`, `tests/run-test-200c-5m.sh`, `tests/run-test-400c-5m.sh`, `tsconfig.json`
