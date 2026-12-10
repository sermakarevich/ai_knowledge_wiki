PDF: https://github.com/conductor-oss/conductor (no local source.pdf; remote only)
# conductor-oss/conductor
Source: https://github.com/conductor-oss/conductor
Kind: repo
Fetched: 2026-10-08T09:23:25.453537+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# conductor-oss/conductor

Commit: 755e7536ab501e86fe59407fc5b5907426435324

## README

<picture>
  <!-- Dark mode logo -->
  <source srcset="https://github.com/user-attachments/assets/104b3a67-6013-4622-8075-a45da3a9e726" media="(prefers-color-scheme: dark)">
  <!-- Light mode logo -->
  <img src="https://assets.conductor-oss.org/logo.png" alt="Logo">
</picture>


<h1 align="center" style="border-bottom: none">
    Conductor - Durable Execution for Workflows and Agents
</h1>


[![GitHub stars](https://img.shields.io/github/stars/conductor-oss/conductor?style=social)](https://github.com/conductor-oss/conductor/stargazers)
[![Github release](https://img.shields.io/github/v/release/conductor-oss/conductor.svg)](https://github.com/conductor-oss/conductor/releases)
[![License](https://img.shields.io/github/license/conductor-oss/conductor.svg)](http://www.apache.org/licenses/LICENSE-2.0)
[![Conductor Slack](https://img.shields.io/badge/Slack-Join%20the%20Community-blueviolet?logo=slack)](https://join.slack.com/t/orkes-conductor/shared_invite/zt-3dpcskdyd-W895bJDm8psAV7viYG3jFA)
[![Conductor OSS](https://img.shields.io/badge/Conductor%20OSS-Visit%20Site-blue)](https://conductor-oss.org)

#### Build agents that adapt. Run graphs that endure.

Conductor is an open-source durable execution platform for microservices, AI agents, and adaptive workflow graphs. It turns runtime choices—loops, branching, fan-out, tool calls, approvals, retries, and cancellation—into durable, inspectable execution. It originated at [Netflix](https://netflixtechblog.com/netflix-conductor-a-microservices-orchestrator-2e8d4771bf40) and is actively maintained by [Orkes](https://orkes.io) and the [community](https://join.slack.com/t/orkes-conductor/shared_invite/zt-3dpcskdyd-W895bJDm8psAV7viYG3jFA).

[![conductor_oss_getting_started](https://github.com/user-attachments/assets/6153aa58-8ad1-4ec5-93d1-38ba1b83e3f4)](https://youtu.be/4azDdDlx27M)

---



# Get Running in 60 Seconds

**Prerequisites:** [Node.js](https://nodejs.org/) v16+ and Java 21+ must be installed.

```shell
npm install -g @conductor-oss/conductor-cli
conductor server start
```

Open [http://localhost:8080](http://localhost:8080) — your server is running with the built-in ui-next UI.

> **Upgrading from a previous version?** The CLI caches the server JAR at `~/.conductor-cli/`. If you have an older version cached, force a fresh download:
> ```shell
> conductor server start latest
> # or delete the cache manually
> rm ~/.conductor-cli/conductor-server-latest.jar && conductor server start
> ```

**Run your first workflow:**

```shell


# Create a workflow that calls an API and parses the response — no workers needed
curl -s https://raw.githubusercontent.com/conductor-oss/conductor/main/docs/quickstart/workflow.json -o workflow.json
conductor workflow create workflow.json
```

> **Note:** Running this command twice will return an error on the second call — the workflow already exists. This is expected behavior. Use `conductor workflow update` to modify an existing workflow.

```shell
conductor workflow start -w hello_workflow --sync
```

See the [Quickstart guide](https://docs.conductor-oss.org/quickstart/) for the full walkthrough, including writing workers and replaying workflows.

**Docker Image for Conductor** (includes the ui-next UI):

```shell


# UI at http://localhost:5000  |  API at http://localhost:8080
docker run -p 5000:5000 -p 8080:8080 conductoross/conductor:next
```

All CLI commands have equivalent cURL/API calls. See the [Quickstart](https://docs.conductor-oss.org/quickstart/) for details.


---



# Why Conductor is the workflow engine of choice for developers

| | |
|---|---|
| **Durable execution** | Every step is persisted. Survives crashes, restarts, and network failures with configurable retries and timeouts. |
| **Explicit orchestration** | Keep orchestration as a versioned, inspectable graph while workers and built-in tasks perform business logic and side effects. |
| **AI agent orchestration** | Native LLM tasks, MCP tool calling, human approval, and vector workflows for RAG. |
| **Durable adaptive graphs** | Govern runtime-selected paths, bounded fan-out, tool calls, approvals, retries, cancellation, and recovery. |
| **Dynamic at runtime** | Dynamic forks, tasks, and sub-workflows can be resolved at runtime. Validate generated workflow definitions before starting them. |
| **Execution recovery** | Inspect an execution, then restart, rerun, retry, pause, resume, or terminate it according to the workflow's policy. |
| **Operate at your scale** | Scale servers and workers independently, then use task domains, rate limits, concurrency limits, and metrics for control. |
| **Polyglot workers** | Workers in Java, Python, Go, JavaScript, C#, Ruby, or Rust. Workers poll, execute, and report — run them anywhere. |
| **Self-hosted, no lock-in** | Apache 2.0. 5 persistence backends, 6 message brokers. Runs anywhere Docker or a JVM runs. |



# Ship Durable Adaptive Graphs, Not Framework Code

Conductor workers are plain code — any language, any library, any I/O. The orchestration layer is declarative and machine-readable, so developers can keep their preferred SDK or framework while operators retain durable state, policy boundaries, replay, versioning, and auditability.

Start with the [governed adaptive graph](https://docs.conductor-oss.org/devguide/ai/dynamic-workflows.html): plan → validate approved capabilities → bounded fan-out or human approval → evaluate → continue or finish.

**An autonomous think-act agent in Conductor:** discover tools via MCP, reason with an LLM, call the chosen tool, repeat until done.

```json
{
  "name": "autonomous_agent",
  "description": "Agent that loops until the task is complete",
  "version": 1,
  "tasks": [
    {
      "name": "discover_tools",
      "taskReferenceName": "discover",
      "type": "LIST_MCP_TOOLS",
      "inputParameters": {
        "mcpServer": "${workflow.input.mcpServerUrl}"
      }
    },
    {
      "name": "agent_loop",
      "taskReferenceName": "loop",
      "type": "DO_WHILE",
      "loopCondition": "$.think['done'] != true && $.loop['iteration'] < 10",
      "loopOver": [
        {
          "name": "think",
          "taskReferenceName": "think",
          "type": "LLM_CHAT_COMPLETE",
          "inputParameters": {
            "llmProvider": "openai",
            "model": "gpt-4o-mini",
            "messages": [
              {
                "role": "system",
                "message": "You are an autonomous agent. Available tools: ${discover.output.tools}. Previous results: ${loop.output.results}. Respond with JSON: {\"action\": \"tool_name\", \"arguments\": {}, \"done\": false} or {\"answer\": \"final answer\", \"done\": true}."
              },
              { "role": "user", "message": "${workflow.input.task}" }
            ],
            "jsonOutput": true
          }
        },
        {
          "name": "act",
          "taskReferenceName": "act",
          "type": "SWITCH",
          "evaluatorType": "value-param",
          "expression": "route",
          "inputParameters": {
            "route": "${think.output.result.done}"
          },
          "decisionCases": {
            "false": [
              {
                "name": "execute_tool",
                "taskReferenceName": "tool_call",
                "type": "CALL_MCP_TOOL",
                "inputParameters": {
                  "mcpServer": "${workflow.input.mcpServerUrl}",
                  "method": "${think.output.result.action}",
                  "arguments": "${think.output.result.arguments}"
                }
              }
            ],
            "true": []
          }
        }
      ]
    }
  ]
}
```

Every step is durably persisted — no framework, no SDK lock-in. Code-first engines force your code to be deterministic so the framework can replay it. Conductor makes the engine deterministic — so your code doesn't have to be.

See [Build Your First AI Agent](https://docs.conductor-oss.org/devguide/ai/first-ai-agent.html) for the framework-first walkthrough, or [Durable Adaptive Graphs](https://docs.conductor-oss.org/devguide/ai/dynamic-workflows.html) for the governed production pattern.

---



## Conductor Skills for AI Coding Assistants

**[Conductor Skills](https://github.com/conductor-oss/conductor-skills)** let AI coding assistants (Claude Code, Gemini CLI, and others) create, manage, and deploy Conductor workflows directly from your terminal.



### Claude
```shell


# Install Skills for Claude Code
/plugin marketplace add conductor-oss/conductor-skills
/plugin install conductor@conductor-skills
```



### Install for all detected agents

One command to auto-detect every supported agent on your system and install globally where possible. Re-run anytime — it only installs for newly detected agents.

**macOS / Linux**
```bash
curl -sSL https://conductor-oss.github.io/conductor-skills/install.sh | bash -s -- --all
```

**Windows (PowerShell) / (cmd)**
```powershell


# powershell
irm https://conductor-oss.github.io/conductor-skills/install.ps1 -OutFile install.ps1; .\install.ps1 -All



# cmd
powershell -c "irm https://conductor-oss.github.io/conductor-skills/install.ps1 -OutFile install.ps1; .\install.ps1 -All"
```

---



# SDKs

| Language | Repository | Install |
|----------|------------|---------|
| ☕ Java | [conductor-oss/java-sdk](https://github.com/conductor-oss/java-sdk) | [Maven Central](https://mvnrepository.com/artifact/org.conductoross/conductor-client) |
| 🐍 Python | [conductor-oss/python-sdk](https://github.com/conductor-oss/python-sdk) | `pip install conductor-python` |
| 🟨 JavaScript | [conductor-oss/javascript-sdk](https://github.com/conductor-oss/javascript-sdk) | `npm install @io-orkes/conductor-javascript` |
| 🐹 Go | [conductor-oss/go-sdk](https://github.com/conductor-oss/go-sdk) | `go get github.com/conductor-sdk/conductor-go` |
| 🟣 C# | [conductor-oss/csharp-sdk](https://github.com/conductor-oss/csharp-sdk) | `dotnet add package conductor-csharp` |
| 💎 Ruby | [conductor-oss/ruby-sdk](https://github.com/conductor-oss/ruby-sdk) | *(incubating)* |
| 🦀 Rust | [conductor-oss/rust-sdk](https://github.com/conductor-oss/rust-sdk) | *(incubating)* |

---



# Documentation & Community

- **[Documentation](https://conductor-oss.org)** — Architecture, guides, API reference, and cookbook recipes.
- **[Slack](https://join.slack.com/t/orkes-conductor/shared_invite/zt-3dpcskdyd-W895bJDm8psAV7viYG3jFA)** — Community discussions and support.
- **[Community Forum](https://community.orkes.io/)** — Ask questions and share patterns.

---

<details>
<summary><strong>Backend Configuration</strong></summary>

| Backend | Configuration |
|---------|---------------|
| Redis + ES7 (default) | [config-redis.properties](docker/server/config/config-redis.properties) |
| Redis + ES8 | [config-redis-es8.properties](docker/server/config/config-redis-es8.properties) |
| Redis + OpenSearch | [config-redis-os.properties](docker/server/config/config-redis-os.properties) |
| Postgres | [config-postgres.properties](docker/server/config/config-postgres.properties) |
| Postgres + ES7 | [config-postgres-es7.properties](docker/server/config/config-postgres-es7.properties) |
| MySQL + ES7 | [config-mysql.properties](docker/server/config/config-mysql.properties) |

</details>

---



# Build From Source

<details>
<summary><strong>Requirements and instructions</strong></summary>

**Requirements:** Docker Desktop, Java (JDK) 21+, Node.js 18+ and pnpm (for UI)

```shell
git clone https://github.com/conductor-oss/conductor
cd conductor
./gradlew build



# Start local server
cd server
../gradlew bootRun
```

**Run the UI in dev mode (hot-reload at http://localhost:1234):**

Requires a running Conductor server on `http://localhost:8080`. Enable `corepack` once if you haven't already:

```shell
corepack enable
```

Then start the dev server:

```shell
cd ui-next
pnpm install
pnpm dev
```

Open [http://localhost:1234](http://localhost:

... (truncated, 7444 more characters)

## build.gradle

```
import org.springframework.boot.gradle.plugin.SpringBootPlugin

buildscript {
    repositories {
        mavenCentral()
        maven {
            url "https://plugins.gradle.org/m2/"
        }
    }
    dependencies {
        classpath 'org.springframework.boot:spring-boot-gradle-plugin:3.5.14'
        classpath 'com.diffplug.spotless:spotless-plugin-gradle:6.+'
    }
}

plugins {
    id 'io.spring.dependency-management' version '1.1.7'
    id 'java'
    id 'application'
    id 'maven-publish'
    id 'signing'
    id 'java-library'
    id "com.diffplug.spotless" version "6.25.0"
    id 'org.springframework.boot' version '3.5.14'
}

// Establish version and status
ext.githubProjectName = rootProject.name // Change if github project name is not the same as the root project's name

ext["tomcat.version"] = "10.1.54"

subprojects {
    tasks.withType(Javadoc).all { enabled = false }
}

apply from: "$rootDir/dependencies.gradle"
apply from: "$rootDir/springboot-bom-overrides.gradle"
apply from: "$rootDir/deploy.gradle"

allprojects {
    apply plugin: 'io.spring.dependency-management'
    apply plugin: 'java-library'
    apply plugin: 'project-report'
    apply plugin: 'jacoco'

    java {
        toolchain {
            languageVersion = JavaLanguageVersion.of(21)
        }
    }

    sourceCompatibility = JavaVersion.VERSION_21
    targetCompatibility = JavaVersion.VERSION_21

    group = 'org.conductoross'

    configurations {
        all {
            exclude group: 'ch.qos.logback', module: 'logback-classic'
            exclude group: 'ch.qos.logback', module: 'logback-core'
            exclude group: 'org.apache.logging.log4j', module: 'log4j-to-slf4j'
            exclude group: 'org.slf4j', module: 'slf4j-log4j12'

            resolutionStrategy.eachDependency { details ->
                // Compat: align all com.fasterxml.jackson.* to the same version — mixed versions cause ClassNotFoundException
                if (details.requested.group.startsWith('com.fasterxml.jackson.')) {
                    details.useVersion "2.18.8"
                }
                // Compat: Spring Boot 3.5 requires HttpClient 5.4+ for TlsSocketStrategy.
                if (details.requested.group == 'org.apache.httpcomponents.client5'
                        && details.requested.name == 'httpclient5') {
                    details.useVersion "5.5.2"
                }
                // Compat: Flyway database modules must match Flyway core's internal API.
                if (details.requested.group == 'org.flywaydb') {
                    details.useVersion "11.7.2"
                }
                // Compat: commons-lang3 3.18.0+ required by Testcontainers/commons-compress
                if (details.requested.group == 'org.apache.commons' && details.requested.name == 'commons-lang3') {
                    details.useVersion "3.18.0"
                }
                // Security: CVE-2025-12183 — lz4-java minimum patched version
                if (details.requested.group == 'org.lz4' && details.requested.name == 'lz4-java') {
                    details.useVersion '1.8.1'
                }
                // #1534/#964: micrometer-registry-otlp 1.15.x requests opentelemetry-proto
                // 1.5.0-alpha (protobuf 4.x). Force it back to the 1.3.2-alpha line (protobuf 3.x,
                // GeneratedMessageV3) so the protobuf 3.x pin (#964, GraalVM polyglot) holds.
                // micrometer's OTLP serializer only uses metrics/common/resource messages, all
                // present in 1.3.2-alpha. See dependencies.gradle (revOpenTelemetryProto).
                if (details.requested.group == 'io.opentelemetry.proto'
                        && details.requested.name == 'opentelemetry-proto') {
                    details.useVersion revOpenTelemetryProto
                }
            }
            // Security: at.yawk.lz4:lz4-java declares Gradle capability org.lz4:lz4-java in its
            // module metadata. When lz4-java is upgraded to 1.8.1 (CVE-2025-12183), both modules
            // claim the same capability and Gradle can't resolve the conflict automatically.
            // Tell Gradle to always prefer the canonical org.lz4 artifact.
            resolutionStrategy.capabilitiesResolution.withCapability('org.lz4:lz4-java') { resolution ->
                def preferred = resolution.candidates.find { it.id.group == 'org.lz4' }
                if (preferred) {
                    resolution.select(preferred)
                }
            }
        }
    }

    repositories {
        mavenLocal()
        mavenCentral()
    }

    dependencyManagement {
        imports {
            // dependency versions for the BOM can be found at https://docs.spring.io/spring-boot/docs/3.5.14/reference/htmlsingle/#appendix.dependency-versions
            mavenBom(SpringBootPlugin.BOM_COORDINATES)
        }
    }

    dependencies {
        implementation('org.apache.logging.log4j:log4j-core')
        implementation('org.apache.logging.log4j:log4j-api')
        implementation('org.apache.logging.log4j:log4j-slf4j-impl')
        implementation('org.apache.logging.log4j:log4j-jul')
        implementation('org.apache.logging.log4j:log4j-web')
        implementation "com.fasterxml.jackson.datatype:jackson-datatype-jsr310"
        implementation "com.networknt:json-schema-validator:${revJSonSchemaValidator}"
        compileOnly 'org.projectlombok:lombok:1.18.42'

        annotationProcessor 'org.projectlombok:lombok:1.18.42'
        annotationProcessor 'org.springframework.boot:spring-boot-configuration-processor'

        testImplementation('org.springframework.boot:spring-boot-starter-test')
        testImplementation('org.springframework.boot:spring-boot-starter-log4j2')
        testRuntimeOnly 'org.junit.platform:junit-platform-launcher'
        testImplementation 'junit:junit'
        testImplementation "org.junit.vintage:junit-vintage-engine"
        testAnnotationProcessor 'org.projectlombok:lombok:1.18.42'

        // PINNED (#964): jettison must stay at exactly 1.5.4 — `strictly` prevents both
        // downgrade and upgrade. No known compatible higher version has been validated.
        implementation('org.codehaus.jettison:jettison') {
            version {
                strictly '1.5.4'
            }
        }
        implementation('org.apache.tomcat.embed:tomcat-embed-core')

        // Security: minimum version floors for CVE-patched transitive dependencies.
        constraints {
            implementation('org.apache.tika:tika-core:3.2.2') {
                because 'CVE-2025-66516: tika-parser-pdf-module vulnerability'
            }
            implementation('commons-beanutils:commons-beanutils:1.11.0') {
                because 'CVE-2025-48734: PropertyUtilsBean enum suppression'
            }
            implementation('com.microsoft.sqlserver:mssql-jdbc:12.8.2.jre11') {
                because 'CVE-2025-59250: improper input validation'
            }
        }
    }
    // processes additional configuration metadata json file as described here
    // https://docs.spring.io/spring-boot/docs/2.3.1.RELEASE/reference/html/appendix-configuration-metadata.html#configuration-metadata-additional-metadata
    compileJava.inputs.files(processResources)

    test {
        useJUnitPlatform()
        // Prefer provider auto-detection and ignore user-level forced client strategy pins.
        systemProperty 'dockerconfig.source', 'autoIgnoringUserProperties'
        testLogging {
            events = ["SKIPPED", "FAILED"]
            exceptionFormat = "full"
            displayGranularity = 1
            showStandardStreams = false
        }
    }
    jacocoTestReport {
        reports {
            xml.required = true
            html.required = true
        }
    }
    test.finalizedBy jacocoTestReport

    bootJar {
        enabled = false
    }
}

// all client and their related modules are published with Java 17 compatibility
["annotations", "common", "gr

... (truncated, 2228 more characters)
```

## Top-level layout

- .claude/ (dir, 1 files, ~68 lines)
- .dockerignore (~47 lines)
- .gitattributes (~11 lines)
- .github/ (dir, 33 files, ~2393 lines)
- .gitignore (~62 lines)
- AGENTS.md (~178 lines)
- agentspan/ (dir, 123 files, ~46206 lines)
- ai/ (dir, 348 files, ~51705 lines)
- amqp/ (dir, 15 files, ~3542 lines)
- annotations/ (dir, 5 files, ~126 lines)
- annotations-processor/ (dir, 22 files, ~1709 lines)
- awss3-storage/ (dir, 9 files, ~610 lines)
- awssqs-event-queue/ (dir, 9 files, ~1161 lines)
- azureblob-storage/ (dir, 10 files, ~807 lines)
- build.gradle (~252 lines)
- build_ui.sh (~11 lines)
- build_ui_next.sh (~16 lines)
- cassandra-persistence/ (dir, 24 files, ~4814 lines)
- CHANGELOG.md (~51 lines)
- CLAUDE.md (~58 lines)
- CODE_OF_CONDUCT.md (~62 lines)
- common/ (dir, 140 files, ~16016 lines)
- common-persistence/ (dir, 4 files, ~743 lines)
- conductor-clients/ (dir, 1 files, ~14 lines)
- conductor_server.bat (~86 lines)
- conductor_server.ps1 (~99 lines)
- conductor_server.sh (~80 lines)
- CONTRIBUTING.md (~70 lines)
- core/ (dir, 311 files, ~68165 lines)
- dependencies.gradle (~119 lines)
- deploy.gradle (~131 lines)
- docker/ (dir, 37 files, ~1854 lines)
- docs/ (dir, 298 files, ~44123 lines)
- e2e/ (dir, 91 files, ~30424 lines)
- es6-persistence/ (dir, 5 files, ~342 lines)
- es7-persistence/ (dir, 44 files, ~4835 lines)
- es8-persistence/ (dir, 48 files, ~6798 lines)
- family.properties (~1 lines)
- file-storage/ (dir, 5 files, ~615 lines)
- gcs-storage/ (dir, 5 files, ~238 lines)
- gradle/ (dir, 2 files, ~5 lines)
- gradle.properties (~4 lines)
- gradlew (~249 lines)
- gradlew.bat (~92 lines)
- grpc/ (dir, 34 files, ~3428 lines)
- grpc-client/ (dir, 11 files, ~1381 lines)
- grpc-server/ (dir, 14 files, ~2009 lines)
- hooks/ (dir, 1 files, ~14 lines)
- http-task/ (dir, 8 files, ~1231 lines)
- json-jq-task/ (dir, 3 files, ~374 lines)
- kafka/ (dir, 13 files, ~1891 lines)
- kafka-event-queue/ (dir, 8 files, ~1684 lines)
- LICENSE (~201 lines)
- licenseheader.txt (~12 lines)
- llm-recordings/ (dir, 94 files, ~11401 lines)
- main.py (~291 lines)
- mkdocs.yml (~289 lines)
- mysql-persistence/ (dir, 34 files, ~5489 lines)
- nats/ (dir, 13 files, ~1796 lines)
- nats-streaming/ (dir, 10 files, ~949 lines)
- os-persistence/ (dir, 4 files, ~322 lines)
- os-persistence-v2/ (dir, 45 files, ~5477 lines)
- os-persistence-v3/ (dir, 48 files, ~7088 lines)
- OSSMETADATA (~1 lines)
- polyglot-clients/ (dir, 1 files, ~16 lines)
- postgres-external-storage/ (dir, 10 files, ~972 lines)
- postgres-persistence/ (dir, 61 files, ~10748 lines)
- README.md (~405 lines)
- RECORD_MOCKS.md (~65 lines)
- redis-api/ (dir, 3 files, ~484 lines)
- redis-concurrency-limit/ (dir, 5 files, ~531 lines)
- redis-configuration/ (dir, 34 files, ~6018 lines)
- redis-lock/ (dir, 8 files, ~836 lines)
- redis-persistence/ (dir, 25 files, ~4581 lines)
- RELATED.md (~1 lines)
- requirements.txt (~3 lines)
- rest/ (dir, 45 files, ~6999 lines)
- ROADMAP.md (~61 lines)
- scheduler/ (dir, 106 files, ~14384 lines)
- schemas/ (dir, 5 files, ~1846 lines)
- scripts/ (dir, 8 files, ~881 lines)
- SECURITY.md (~15 lines)
- serve-docs.sh (~10 lines)
- server/ (dir, 15 files, ~1499 lines)
- settings.gradle (~89 lines)
- springboot-bom-overrides.gradle (~59 lines)
- sqlite-persistence/ (dir, 42 files, ~8447 lines)
- task-status-listener/ (dir, 9 files, ~1088 lines)
- test-harness/ (dir, 169 files, ~40953 lines)
- test-util/ (dir, 9 files, ~1223 lines)
- ui/ (dir, 199 files, ~72757 lines)
- ui-next/ (dir, 1617 files, ~255294 lines)
- USERS.md (~18 lines)
- workflow-event-listener/ (dir, 26 files, ~3295 lines)

