PDF-Location: https://github.com/apache/airflow
# apache/airflow
Source: https://github.com/apache/airflow
Kind: repo
Fetched: 2026-10-10T05:47:05.479375+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# apache/airflow

Commit: 466e847d3dec6f46d7bf0b56f2efba133bb961d8

## README

<!--
 Licensed to the Apache Software Foundation (ASF) under one
 or more contributor license agreements.  See the NOTICE file
 distributed with this work for additional information
 regarding copyright ownership.  The ASF licenses this file
 to you under the Apache License, Version 2.0 (the
 "License"); you may not use this file except in compliance
 with the License.  You may obtain a copy of the License at

   http://www.apache.org/licenses/LICENSE-2.0

 Unless required by applicable law or agreed to in writing,
 software distributed under the License is distributed on an
 "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 KIND, either express or implied.  See the License for the
 specific language governing permissions and limitations
 under the License.
-->

<!-- START Apache Airflow, please keep comment here to allow auto update of PyPI readme.md -->


# Apache Airflow

| Category   | Badges                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| License    | [![License](https://img.shields.io/:license-Apache%202-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0.txt)                                                                                                                                                                                                                                                                                                                                                                                                                   |
| PyPI       | [![PyPI version](https://badge.fury.io/py/apache-airflow.svg)](https://badge.fury.io/py/apache-airflow) [![PyPI - Python Version](https://img.shields.io/pypi/pyversions/apache-airflow.svg)](https://pypi.org/project/apache-airflow/) [![PyPI - Downloads](https://img.shields.io/pypi/dm/apache-airflow)](https://pypi.org/project/apache-airflow/)                                                                                                                                                                               |
| Containers | [![Docker Pulls](https://img.shields.io/docker/pulls/apache/airflow.svg)](https://hub.docker.com/r/apache/airflow) [![Docker Stars](https://img.shields.io/docker/stars/apache/airflow.svg)](https://hub.docker.com/r/apache/airflow) [![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/apache-airflow)](https://artifacthub.io/packages/search?repo=apache-airflow)                                                                                                                      |
| Community  | [![Contributors](https://img.shields.io/github/contributors/apache/airflow)](https://github.com/apache/airflow/graphs/contributors) [![Slack Status](https://img.shields.io/badge/slack-join_chat-white.svg?logo=slack&style=social)](https://s.apache.org/airflow-slack) ![Commit Activity](https://img.shields.io/github/commit-activity/m/apache/airflow) [![LFX Health Score](https://insights.linuxfoundation.org/api/badge/health-score?project=apache-airflow)](https://insights.linuxfoundation.org/project/apache-airflow)  |
| Dev tools  | [![prek](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/j178/prek/master/docs/assets/badge-v0.json)](https://github.com/j178/prek)                                                                                                                                                                                                                                                                                                                                                                            |

| Version | Build Status                                                                                                                                                    |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Main    | [![Tests AMD main](https://github.com/apache/airflow/actions/workflows/ci-amd.yml/badge.svg)](https://github.com/apache/airflow/actions/workflows/ci-amd.yml) [![Tests ARM main](https://github.com/apache/airflow/actions/workflows/ci-arm.yml/badge.svg)](https://github.com/apache/airflow/actions/workflows/ci-arm.yml) |
| 3.x     | [![Tests AMD 3.2](https://github.com/apache/airflow/actions/workflows/ci-amd.yml/badge.svg?branch=v3-2-test)](https://github.com/apache/airflow/actions/workflows/ci-amd.yml) [![Tests ARM 3.2](https://github.com/apache/airflow/actions/workflows/ci-arm.yml/badge.svg?branch=v3-2-test)](https://github.com/apache/airflow/actions/workflows/ci-arm.yml) |



<picture width="500">
  <img
    src="https://github.com/apache/airflow/blob/19ebcac2395ef9a6b6ded3a2faa29dc960c1e635/docs/apache-airflow/img/logos/wordmark_1.png?raw=true"
    alt="Apache Airflow logo"
  />
</picture>

[Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/) (or simply Airflow) is a platform to programmatically author, schedule, and monitor workflows.

When workflows are defined as code, they become more maintainable, versionable, testable, and collaborative.

Use Airflow to author workflows (Dags) that orchestrate tasks. The Airflow scheduler executes your tasks on an array of workers while following the specified dependencies. Rich command line utilities make performing complex surgeries on Dags a snap. The rich user interface makes it easy to visualize pipelines running in production, monitor progress, and troubleshoot issues when needed.

<!-- END Apache Airflow, please keep comment here to allow auto update of PyPI readme.md -->
<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->
**Table of contents**

- [Project Focus](#project-focus)
- [Principles](#principles)
- [Requirements](#requirements)
- [Getting started](#getting-started)
- [Installing from PyPI](#installing-from-pypi)
- [Installation](#installation)
- [Official source code](#official-source-code)
- [Convenience packages](#convenience-packages)
- [User Interface](#user-interface)
- [Semantic versioning](#semantic-versioning)
- [Version Life Cycle](#version-life-cycle)
- [Support for Python and Kubernetes versions](#support-for-python-and-kubernetes-versions)
- [Base OS support for reference Airflow images](#base-os-support-for-reference-airflow-images)
- [Approach to dependencies of Airflow](#approach-to-dependencies-of-airflow)
- [Contributing](#contributing)
- [Community standards](#community-standards)
- [Agent-assisted contribution (apache-magpie)](#agent-assisted-contribution-apache-magpie)
- [Voting Policy](#voting-policy)
- [Who uses Apache Airflow?](#who-uses-apache-airflow)
- [Who maintains Apache Airflow?](#who-maintains-apache-airflow)
- [What goes into the next release?](#what-goes-into-the-next-release)
- [Can I use the Apache Airflow logo in my presentation?](#can-i-use-the-apache-airflow-logo-in-my-presentation)
- [Links](#links)
- [Sponsors](#sponsors)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->



## Project Focus

Airflow works best with workflows that are mostly static and slowly changing. When the Dag structure is similar from one run to the next, it clarifies the unit of work and continuity. Other similar projects include [Luigi](https://github.com/spotify/luigi), [Oozie](https://oozie.apache.org/) and [Azkaban](https://azkaban.github.io/).

Beyond traditional data pipelines, Airflow is widely used to orchestrate machine learning workflows — training, retraining, evaluation, and deployment — and increasingly to orchestrate agentic and LLM-based workloads, coordinating the steps of an AI pipeline (data prep, tool calls, model invocation, evaluation) rather than acting as the agent itself. This isn't a new direction: teams have run ML and AI workloads on Airflow for years, and the ecosystem of providers supporting these use cases (see the [AI & ML section of the Airflow registry](https://airflow.apache.org/registry/providers/?category=ai-ml)) continues to grow.

Airflow is commonly used to process data, but has the opinion that tasks should ideally be idempotent (i.e., results of the task will be the same, and will not create duplicated data in a destination system), and should not pass large quantities of data from one task to the next (though tasks can pass metadata using Airflow's [XCom feature](https://airflow.apache.org/docs/apache-airflow/stable/concepts/xcoms.html)). For high-volume, data-intensive tasks, a best practice is to delegate to external services specializing in that type of work.

Airflow is not a streaming solution, but it is often used to process real-time data, pulling data off streams in batches.



## Principles

- **Dynamic**: Pipelines are defined in code, enabling dynamic dag generation and parameterization.
- **Extensible**: The Airflow framework includes a wide range of built-in operators and can be extended to fit your needs.
- **Flexible**: Airflow leverages the [**Jinja**](https://jinja.palletsprojects.com) templating engine, allowing rich customizations.

<!-- START Requirements, please keep comment here to allow auto update of PyPI readme.md -->


## Requirements

Apache Airflow is tested with:

|            | Main version (dev)                       | Stable version (3.3.2)             | Deprecate version (2.11.2)   |
|------------|------------------------------------------|------------------------------------|------------------------------|
| Python     | 3.11, 3.12, 3.13, 3.14                   | 3.10, 3.11, 3.12, 3.13, 3.14       | 3.10, 3.11, 3.12             |
| Platform   | AMD64/ARM64                              | AMD64/ARM64                        | AMD64/ARM64(\*)              |
| Kubernetes | 1.31, 1.32, 1.33, 1.34, 1.35, 1.36, 1.37 | 1.30, 1.31, 1.32, 1.33, 1.34, 1.35 | 1.26, 1.27, 1.28, 1.29, 1.30 |
| PostgreSQL | 14, 15, 16, 17, 18                       | 14, 15, 16, 17, 18                 | 12, 13, 14, 15, 16           |
| MySQL      | 8.0, 8.4, Innovation                     | 8.0, 8.4, Innovation               | 8.0, Innovation              |
| SQLite     | 3.15.0+                                  | 3.15.0+                            | 3.15.0+                      |

\* Experimental

**Note**: MariaDB is not tested/recommended.

**Note**: SQLite is used in Airflow tests. Do not use it in production. We recommend
using the latest stable version of SQLite for local development.

**Note**: Airflow currently can be run on POSIX-compliant Operating Systems. For development, it is regularly
tested on fairly modern Linux Distros and recent versions of macOS.
On Windows you can run it via WSL2 (Windows Subsystem for Linux 2) or via Linux Containers.
The work to add Windows support is tracked via [#10388](https://github.com/apache/airflow/issues/10388), but
it is not a high priority. You should only use Linux-based distros a

... (truncated, 29613 more characters)

## pyproject.toml

```
# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

[build-system]
requires = [
    "hatchling==1.32.4",
    "packaging==26.3",
    "pathspec==1.1.1",
    "pluggy==1.6.0",
    "tomlkit==0.15.1",
    "trove-classifiers==2026.9.21.13",
]
build-backend = "hatchling.build"

[project]
name = "apache-airflow"
description = "Programmatically author, schedule and monitor data pipelines"
readme = { file = "generated/PYPI_README.md", content-type = "text/markdown" }
license = "Apache-2.0"
license-files = ["LICENSE", "NOTICE"]
requires-python = ">=3.11,!=3.15"
authors = [
    { name = "Apache Software Foundation", email = "dev@airflow.apache.org" },
]
maintainers = [
    { name = "Apache Software Foundation", email="dev@airflow.apache.org" },
]
keywords = [ "airflow", "orchestration", "workflow", "dag", "pipelines", "automation", "data" ]
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Environment :: Console",
    "Environment :: Web Environment",
    "Framework :: Apache Airflow",
    "Intended Audience :: Developers",
    "Intended Audience :: System Administrators",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Programming Language :: Python :: 3.14",
    "Topic :: System :: Monitoring",
]

# Version is defined in src/airflow/__init__.py and it is automatically synchronized by prek
version = "3.4.0"

dependencies = [
    "apache-airflow-task-sdk<1.5.0,>=1.4.0",
    "apache-airflow-core==3.4.0",
]

packages = []

[project.scripts]
# Definition allowing direct execution via `uvx apache-airflow ...`
apache-airflow = "airflow.__main__:main"

[project.optional-dependencies]
# Automatically generated airflow optional dependencies (update_airflow_pyproject_toml.py)
"all-core" = [
    "apache-airflow-core[all]"
]
"async" = [
    "apache-airflow-core[async]"
]
"graphviz" = [
    "apache-airflow-core[graphviz]"
]
"gunicorn" = [
    "apache-airflow-core[gunicorn]"
]
"kerberos" = [
    "apache-airflow-core[kerberos]"
]
"memray" = [
    "apache-airflow-core[memray]"
]
"otel" = [
    "apache-airflow-core[otel]"
]
"statsd" = [
    "apache-airflow-core[statsd]"
]
"all-task-sdk" = [
    "apache-airflow-task-sdk[all]"
]
"airbyte" = [
    "apache-airflow-providers-airbyte>=5.0.0"
]
"akeyless" = [
    "apache-airflow-providers-akeyless>=0.1.0"
]
"alibaba" = [
    "apache-airflow-providers-alibaba>=3.0.0"
]
"amazon" = [
    "apache-airflow-providers-amazon>=9.0.0"
]
"anthropic" = [
    "apache-airflow-providers-anthropic>=0.1.0"
]
"apache.arrow" = [
    "apache-airflow-providers-apache-arrow>=0.1.0"
]
"apache.beam" = [
    "apache-airflow-providers-apache-beam>=5.8.1"
]
"apache.cassandra" = [
    "apache-airflow-providers-apache-cassandra>=3.7.0; python_version !=\"3.14\""
]
"apache.drill" = [
    "apache-airflow-providers-apache-drill>=2.8.1"
]
"apache.druid" = [
    "apache-airflow-providers-apache-druid>=3.12.0"
]
"apache.flink" = [
    "apache-airflow-providers-apache-flink>=1.6.0"
]
"apache.hdfs" = [
    "apache-airflow-providers-apache-hdfs>=4.6.0"
]
"apache.hive" = [
    "apache-airflow-providers-apache-hive>=8.2.1"
]
"apache.iceberg" = [
    "apache-airflow-providers-apache-iceberg>=1.2.0"
]
"apache.impala" = [
    "apache-airflow-providers-apache-impala>=1.5.2"
]
"apache.kafka" = [
    "apache-airflow-providers-apache-kafka>=1.6.1"
]
"apache.kylin" = [
    "apache-airflow-providers-apache-kylin>=3.8.0"
]
"apache.livy" = [
    "apache-airflow-providers-apache-livy>=3.9.2"
]
"apache.pig" = [
    "apache-airflow-providers-apache-pig>=4.6.0"
]
"apache.pinot" = [
    "apache-airflow-providers-apache-pinot>=4.5.1"
]
"apache.spark" = [
    "apache-airflow-providers-apache-spark>=4.11.1"
]
"apache.tinkerpop" = [
    "apache-airflow-providers-apache-tinkerpop>=1.0.0"
]
"apprise" = [
    "apache-airflow-providers-apprise>=1.4.1"
]
"arangodb" = [
    "apache-airflow-providers-arangodb>=2.7.0"
]
"asana" = [
    "apache-airflow-providers-asana>=2.7.0"
]
"atlassian.jira" = [
    "apache-airflow-providers-atlassian-jira>=2.7.1"
]
"celery" = [
    "apache-airflow-providers-celery>=3.8.3"
]
"clickhousedb" = [
    "apache-airflow-providers-clickhousedb>=1.0.0"
]
"cloudant" = [
    "apache-airflow-providers-cloudant>=4.0.1"
]
"cncf.kubernetes" = [
    "apache-airflow-providers-cncf-kubernetes>=9.0.0"
]
"cohere" = [
    "apache-airflow-providers-cohere>=1.4.0"
]
"common.ai" = [
    "apache-airflow-providers-common-ai>=0.1.0"
]
"common.compat" = [
    "apache-airflow-providers-common-compat>=1.2.1"
]
"common.io" = [
    "apache-airflow-providers-common-io>=1.4.2"
]
"common.messaging" = [
    "apache-airflow-providers-common-messaging>=2.0.0" # Set from MIN_VERSION_OVERRIDE in update_airflow_pyproject_toml.py
]
"common.sql" = [
    "apache-airflow-providers-common-sql>=1.18.0"
]
"databricks" = [
    "apache-airflow-providers-databricks>=6.11.0"
]
"datadog" = [
    "apache-airflow-providers-datadog>=3.8.0"
]
"dbt.cloud" = [
    "apache-airflow-providers-dbt-cloud>=3.11.0"
]
"dingding" = [
    "apache-airflow-providers-dingding>=3.7.0"
]
"discord" = [
    "apache-airflow-providers-discord>=3.9.0"
]
"docker" = [
    "apache-airflow-providers-docker>=3.14.1"
]
"duckdb" = [
    "apache-airflow-providers-duckdb>=0.2.0"
]
"edge3" = [
    "apache-airflow-providers-edge3>=1.0.0"
]
"elasticsearch" = [
    "apache-airflow-providers-elasticsearch>=6.6.0" # Set from MIN_VERSION_OVERRIDE in update_airflow_pyproject_toml.py
]
"exasol" = [
    "apache-airflow-providers-exasol>=4.6.1"
]
"fab" = [
    "apache-airflow-providers-fab>=3.6.0" # Set from MIN_VERSION_OVERRIDE in update_airflow_pyproject_toml.py
]
"facebook" = [
    "apache-airflow-providers-facebook>=3.7.0"
]
"ftp" = [
    "apache-airflow-providers-ftp>=3.12.0"
]
"git" = [
    "apache-airflow-providers-git>=0.0.2" # Set from MIN_VERSION_OVERRIDE in update_airflow_pyproject_toml.py
]
"github" = [
    "apache-airflow-providers-github>=2.8.0"
]
"google" = [
    "apache-airflow-providers-google>=10.24.0"
]
"grpc" = [
    "apache-airflow-providers-grpc>=3.7.0"
]
"hashicorp" = [
    "apache-airflow-providers-hashicorp>=4.0.0"
]
"http" = [
    "apache-airflow-providers-http>=4.13.2"
]
"ibm.db2" = [
    "apache-airflow-providers-ibm-db2>=0.1.0; platform_machine !=\"aarch64\""
]
"ibm.mq" = [
    "apache-airflow-providers-ibm-mq>=0.1.0; platform_machine !=\"aarch64\" and platform_machine !=\"arm64\""
]
"imap" = [
    "apache-airflow-providers-imap>=3.8.0"
]
"influxdb" = [
    "apache-airflow-providers-influxdb>=2.8.0"
]
"informatica" = [
    "apache-airflow-providers-informatica>=0.1.1"
]
"jdbc" = [
    "apache-airflow-providers-jdbc>=4.5.2"
]
"jenkins" = [
    "apache-airflow-providers-jenkins>=3.7.2"
]
"keycloak" = [
    "apache-airflow-providers-keycloak>=0.0.1"
]
"microsoft.azure" = [
    "apache-airflow-providers-microsoft-azure>=10.5.1"
]
"microsoft.mssql" = [
    "apache-airflow-providers-microsoft-mssql>=3.9.2"
]
"microsoft.psrp" = [
    "apache-airflow-providers-microsoft-psrp>=3.0.0"
]
"microsoft.winrm" = [
    "apache-airflow-providers-microsoft-winrm>=3.6.1"
]
"modal" = [
    "apache-airflow-providers-modal>=0.1.0"
]
"mongo" = [
    "apache-airflow-providers-mongo>=4.2.2"
]
"mysql" = [
    "apache-airflow-

... (truncated, 80867 more characters)
```

## Top-level layout

- .agents/ (dir, 28 files, ~5934 lines)
- .apache-magpie-overrides/ (dir, 18 files, ~2334 lines)
- .apache-magpie.lock (~11 lines)
- .asf.yaml (~149 lines)
- .bash_completion (~22 lines)
- .cherry_picker.toml (~24 lines)
- .claude/ (dir, 0 files, ~0 lines)
- .codespellignorelines (~9 lines)
- .devcontainer/ (dir, 3 files, ~101 lines)
- .dockerignore (~170 lines)
- .editorconfig (~64 lines)
- .git-blame-ignore-revs (~14 lines)
- .gitattributes (~40 lines)
- .github/ (dir, 78 files, ~16117 lines)
- .gitignore (~342 lines)
- .gitpod.yml (~39 lines)
- .hadolint.yaml (~23 lines)
- .mailmap (~104 lines)
- .markdownlint.yml (~57 lines)
- .pre-commit-config.yaml (~1691 lines)
- .rat-excludes (~344 lines)
- .readthedocs.yml (~29 lines)
- AGENTS.md (~251 lines)
- airflow-core/ (dir, 3170 files, ~670203 lines)
- airflow-ctl/ (dir, 93 files, ~21494 lines)
- airflow-ctl-tests/ (dir, 14 files, ~1189 lines)
- airflow-e2e-tests/ (dir, 62 files, ~5990 lines)
- BREEZE.rst (~18 lines)
- chart/ (dir, 269 files, ~71182 lines)
- CLAUDE.md (~251 lines)
- clients/ (dir, 12 files, ~1909 lines)
- CODE_OF_CONDUCT.md (~30 lines)
- codecov.yml (~120 lines)
- COMMITTERS.rst (~289 lines)
- COMMUNITY_ESCALATION.md (~146 lines)
- constraints/ (dir, 1 files, ~55 lines)
- contributing-docs/ (dir, 121 files, ~14303 lines)
- CONTRIBUTING.rst (~24 lines)
- dev/ (dir, 648 files, ~143545 lines)
- devel-common/ (dir, 164 files, ~22127 lines)
- doap_airflow.rdf (~48 lines)
- docker-context-files/ (dir, 1 files, ~32 lines)
- docker-stack-docs/ (dir, 39 files, ~3891 lines)
- docker-tests/ (dir, 12 files, ~932 lines)
- Dockerfile (~2296 lines)
- Dockerfile.ci (~2038 lines)
- docs/ (dir, 16 files, ~5049 lines)
- empty/ (dir, 1 files, ~7 lines)
- generated/ (dir, 9 files, ~18887 lines)
- go-sdk/ (dir, 145 files, ~45696 lines)
- GOVERNANCE.md (~27 lines)
- INSTALL (~305 lines)
- INSTALLING.md (~107 lines)
- INTHEWILD.md (~609 lines)
- ISSUE_TRIAGE_PROCESS.rst (~350 lines)
- java-sdk/ (dir, 135 files, ~34500 lines)
- kubernetes-tests/ (dir, 30 files, ~3757 lines)
- LICENSE (~221 lines)
- manifests/ (dir, 1 files, ~1 lines)
- NOTICE (~5 lines)
- performance/ (dir, 16 files, ~1360 lines)
- prod_image_installed_providers.txt (~31 lines)
- providers/ (dir, 5001 files, ~955062 lines)
- providers-summary-docs/ (dir, 34 files, ~2107 lines)
- PROVIDERS.rst (~168 lines)
- pyproject.toml (~2129 lines)
- README.md (~605 lines)
- registry/ (dir, 65 files, ~12591 lines)
- RELEASE_NOTES.rst (~7882 lines)
- reproducible_build.yaml (~2 lines)
- scripts/ (dir, 488 files, ~68574 lines)
- shared/ (dir, 141 files, ~22456 lines)
- task-sdk/ (dir, 318 files, ~103277 lines)
- task-sdk-integration-tests/ (dir, 20 files, ~2605 lines)
- ts-sdk/ (dir, 115 files, ~34348 lines)
- uv.lock (~25549 lines)
- yamllint-config.yml (~23 lines)

