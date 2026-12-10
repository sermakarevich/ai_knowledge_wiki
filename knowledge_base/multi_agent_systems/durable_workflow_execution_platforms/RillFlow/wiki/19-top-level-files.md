[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The top-level files define repo hygiene (ignored build/IDE artifacts), Lombok annotation behavior, and the Chinese-language onboarding guide for deploying and submitting a first flow.
## Key points
- `.gitignore` excludes Java/Maven build outputs (`target`, `dependency-reduced-pom.xml`) and IDE files (`*.iml`, `.idea`, `.vscode/`) from version control (`.gitignore:1-5`).
- `.gitignore` excludes OS/editor noise (`.java-version`, `.DS_Store`, `logs`) plus the built web frontend at `/rill-flow-web/src/main/resources/static/` (`.gitignore:6-9`).
- `lombok.config` enables `lombok.addLombokGeneratedAnnotation = true` so generated code is marked as Lombok-generated (`lombok.config:1`).
- `README_zh_CN.md` positions Rill Flow as a high-performance, scalable distributed flow orchestration service with five traits: high performance, distributed, ease of use, cloud-native, and AIGC (`README_zh_CN.md:35-43`).
- `README_zh_CN.md` documents one-command Docker deployment via `cd rill-flow/docker` plus `docker-compose up -d` (or `docker compose` on V2), after installing OSX/Linux, Docker, and Docker-Compose (`README_zh_CN.md:50-72`).
- `README_zh_CN.md` defines install verification via `docker-compose ps` with six expected containers (mysql, cache/redis, jaeger, rill-flow, sample-executor, ui) and their published ports (`README_zh_CN.md:76-93`).
- `README_zh_CN.md` gives the end-to-end first-task flow: open the admin console at `http://localhost` (admin/admin), one-click import a `greet` flow YAML, test-submit it, and inspect execution detail (`README_zh_CN.md:97-142`).
---
## .gitignore
Repo-level ignore rules for build outputs, IDE state, and generated static assets (`.gitignore:1-9`):

```gitignore
*.iml
target
.idea

dependency-reduced-pom.xml

.java-version
.DS_Store
/rill-flow-web/src/main/resources/static/
.vscode/
logs
```

| Entry | Purpose |
|---|---|
| `*.iml` (`.gitignore:1`) | Ignore IntelliJ module files |
| `target` (`.gitignore:2`) | Ignore Maven build output directory |
| `.idea` (`.gitignore:3`) | Ignore IntelliJ project settings |
| `dependency-reduced-pom.xml` (`.gitignore:5`) | Ignore Maven shade-plugin reduced POM |
| `.java-version` (`.gitignore:7`) | Ignore local Java version marker |
| `.DS_Store` (`.gitignore:8`) | Ignore macOS Finder metadata |
| `/rill-flow-web/src/main/resources/static/` (`.gitignore:9`) | Ignore built frontend bundle output |
| `.vscode/` (`.gitignore:10`) | Ignore VS Code settings |
| `logs` (`.gitignore:11`) | Ignore local log output |

## lombok.config
Single Lombok flag controlling generated-code marking (`lombok.config:1`):

```properties
lombok.addLombokGeneratedAnnotation = true
```

| Parameter | Value | Effect |
|---|---|---|
| `lombok.addLombokGeneratedAnnotation` (`lombok.config:1`) | `true` | Adds `@Generated`-style annotation to Lombok-generated methods |

## README_zh_CN.md
Chinese-language project front page: positioning, demo, quick start, verification, first flow submission, docs, contributors, and license (`README_zh_CN.md:31-167`).

Core traits claimed (`README_zh_CN.md:37-43`):

| Trait | Claim |
|---|---|
| 高性能 | 日支持千万级任务执行,执行延迟低于100ms |
| 分布式 | 支持异构分布式系统的编排调度 |
| 易用性 | 支持可视化流程编排、插件化接入 |
| 云原生 | 支持云原生容器化部署及云原生函数编排 |
| AIGC | 支持对LLM模型服务的快速集成 |

Deployment prerequisites and commands (verbatim, `README_zh_CN.md:52-71`):

- Tools: `适用于OSX/Linux的环境`, `Docker`, `Docker-Compose` (`README_zh_CN.md:52-56`).
- Clone: `git clone https://github.com/weibocom/rill-flow.git` (`README_zh_CN.md:61-63`).
- Start: `cd rill-flow/docker` then `docker-compose up -d` (`README_zh_CN.md:68-71`); on Compose V2 use `docker compose` instead of `docker-compose` (`README_zh_CN.md:72`).

Verification (`README_zh_CN.md:76-95`):

```shell
docker-compose ps
```

Expected containers/ports (`README_zh_CN.md:87-92`):

| Name | Command | Ports |
|---|---|---|
| `rill-flow-mysql` | `docker-entrypoint.sh --bin ...` | `0.0.0.0:3306->3306/tcp, 33060/tcp` |
| `rillflow_cache_1` | `docker-entrypoint.sh redis ...` | `6379/tcp` |
| `rillflow_jaeger_1` | `/go/bin/all-in-one-linux` | `14250/tcp, 14268/tcp, 0.0.0.0:16686->16686/tcp, 5775/udp, 5778/tcp, 6831/udp, 6832/udp` |
| `rillflow_rill-flow_1` | `catalina.sh run` | `0.0.0.0:8080->8080/tcp` |
| `rillflow_sample-executor_1` | `uvicorn main:app --host 0. ...` | (none listed) |
| `rillflow_ui_1` | `/docker-entrypoint.sh /bin ...` | `0.0.0.0:80->80/tcp` |

First flow submission (`README_zh_CN.md:97-142`):

- Console: `http://localhost` with `admin/admin`; server deploys use server IP, default port 80 (`README_zh_CN.md:99`).
- Demo endpoint: `https://rill-flow.cloud` with `sandbox/sandbox` (`README_zh_CN.md:46`).
- Simple flow YAML imports `version: 1.0.0`, `workspace: rillFlowSimple`, `dagName: greet`, `alias: release`, `type: flow` with two `category: function` tasks `Bob -> Alice` using `pattern: task_sync`, `tolerance: false`, and `resourceName: http://sample-executor:8000/greet.json?user=Bob|Alice` (`README_zh_CN.md:106-132`).
- Task input wiring uses `inputMappings` from `$.context.Bob|Alice` to `$.input.Bob|Alice` with `next: Alice` chaining Bob into Alice (`README_zh_CN.md:120-131`).
- Execution: click `测试` then `提交`, then view `执行详情` for status/detail; status docs linked at `../user-guide/04-execution/03-status.md` (`README_zh_CN.md:135-142`).
- Docs link: `https://rill-flow.github.io/docs/intro` (`README_zh_CN.md:147`); license: `Apache License 2.0` (`README_zh_CN.md:167`); contributors list 11 entries from `axb` to `Guo, Jiansheng` (`README_zh_CN.md:149-163`).

**Covers:** `.gitignore`, `lombok.config`, `README_zh_CN.md`
