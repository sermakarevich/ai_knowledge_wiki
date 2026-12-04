# Plan — apache/airflow (Codebase)

Source: https://github.com/apache/airflow
Entry: ~/ai/knowledge/research_topics/multi_agent_systems/ApacheAirflow
Type: Codebase

Overview first, then ordered by structural importance (core → execution → extensibility → interfaces/deploy → tooling/CI → meta).

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo overview: Airflow purpose, DAG orchestration model, and layout map |
| 04-airflow-core-and-airflow-ctl | 02-airflow-core-and-airflow-ctl.md | Core scheduler, DAG/model/executor code and airflow-ctl CLI |
| 17-task-sdk-and-task-sdk-integration-tests | 03-task-sdk.md | Task execution SDK and its integration tests |
| 14-performance-and-providers | 04-providers.md | Provider ecosystem and performance harnesses (largest component) |
| 15-providers-summary-docs-and-registry | 05-providers-registry-docs.md | Provider registry, summary docs, and discovery metadata |
| 06-chart-and-clients | 06-chart-and-clients.md | Helm chart for deployment plus generated API clients |
| 12-go-sdk-and-java-sdk | 07-go-sdk-and-java-sdk.md | Go and Java SDKs for external task/client integration |
| 18-ts-sdk-and-top-level-files | 08-ts-sdk-and-top-level.md | TypeScript SDK plus repo top-level config and entry files |
| 13-kubernetes-tests-and-manifests | 09-kubernetes-manifests.md | Kubernetes manifests and k8s deployment tests |
| 09-docker-context-files-and-docker-stack-docs | 10-docker-stack.md | Docker build contexts and local stack docs |
| 10-docker-tests-and-docs | 11-docker-tests-and-docs.md | Docker image tests and container docs |
| 08-dev-and-devel-common | 12-dev-tooling.md | Local dev tooling, breeze/development commons |
| 16-scripts-and-shared | 13-scripts-and-shared.md | CI/utility scripts and shared libraries |
| 03-devcontainer-and-github | 14-devcontainer-and-github-ci.md | Devcontainer setup and GitHub Actions CI workflows |
| 05-airflow-ctl-tests-and-airflow-e2e-tests | 15-ctl-e2e-tests.md | airflow-ctl unit tests and end-to-end test suites |
| 07-constraints-and-contributing-docs | 16-constraints-and-contributing.md | Dependency constraints and contributor guidelines |
| 02-agents-and-apache-magpie-overrides | 17-agent-config.md | Agent configs and apache-magpie override files |
| 11-empty-and-generated | 18-generated-placeholders.md | Empty stubs and generated placeholder files |
