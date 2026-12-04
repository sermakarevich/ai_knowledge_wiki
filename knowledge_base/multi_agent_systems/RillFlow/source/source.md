PDF: https://github.com/weibocom/rill-flow
# weibocom/rill-flow
Source: https://github.com/weibocom/rill-flow
Kind: repo
Fetched: 2026-10-08T11:32:07.057408+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# weibocom/rill-flow

Commit: 5cded0b399305436a8d0c70da887b583db70a2f4

## README

## Overview

Rill Flow is a high-performance, scalable distributed workflow orchestration service with the following core features:

- High performance: Supports the execution of tens of millions of tasks per day, with task execution latency less than 100ms
- Distributed: Supports the orchestration and scheduling of heterogeneous distributed systems
- Ease to use: supports visual process orchestration and plug-in access
- Cloud native: Supports cloud native container deployment and cloud native function orchestration
- AIGC: supports rapid integration of LLM model services



## Demo
[Live Demo](https://rill-flow.cloud) (sandbox/sandbox)



### Environment Preparation

Before you begin, ensure that the following tools are installed:

- Environment suitable for OSX/Linux
- [Docker](https://docs.docker.com/engine/install/)
- [Docker-Compose](https://docs.docker.com/compose/install/)



### Service Deployment
Install Rill Flow services on your local environment using Docker-Compose:

#### Download the Rill-Flow source code.
```shell
git clone https://github.com/weibocom/rill-flow.git
```

#### Start the service.
Enter the Docker directory of the Rill-Flow source code and execute the one-click start command:

```shell
cd rill-flow/docker
docker-compose up -d
```
> If your system has Docker Compose V2 installed instead of V1, please use docker compose instead of docker-compose. Check if this is the case by running docker compose version. Read more information [here](https://docs.docker.com/compose/#compose-v2-and-the-new-docker-compose-command).



### Verify the installation.

To check the status of Rill Flow, please execute the following command:

```shell
docker-compose ps
```

Here is the expected output:

```txt
           Name                         Command               State                                           Ports
------------------------------------------------------------------------------------------------------------------------------------------------------------
rill-flow-mysql              docker-entrypoint.sh --bin ...   Up      0.0.0.0:3306->3306/tcp, 33060/tcp
rillflow_cache_1             docker-entrypoint.sh redis ...   Up      6379/tcp
rillflow_jaeger_1            /go/bin/all-in-one-linux         Up      14250/tcp, 14268/tcp, 0.0.0.0:16686->16686/tcp, 5775/udp, 5778/tcp, 6831/udp, 6832/udp
rillflow_rill-flow_1         catalina.sh run                  Up      0.0.0.0:8080->8080/tcp
rillflow_sample-executor_1   uvicorn main:app --host 0. ...   Up
rillflow_ui_1                /docker-entrypoint.sh /bin ...   Up      0.0.0.0:80->80/tcp
```

If your actual output matches the expected output, it means that Rill Flow has been successfully installed.



### Access the Rill Flow administration background

After the command is successfully executed, you can access the Rill Flow management background at http://localhost (admin/admin). If the server is deployed, use the server IP address for access (port 80 by default).



### Execution Example

- Step 1: Open the Rill Flow management background, click the 'Flow Definition' menu, enter the 'Flow Definition List' page, click the 'Create' button
- Step 2: After entering the 'Flow Graph Edit' page, open the 'one-click import' switch, copy the following yaml file content into the text box, click the 'Submit' button, you can submit a simple flowchart.
```yaml
version: 1.0.0
workspace: rillFlowSimple
dagName: greet
alias: release
type: flow
inputSchema: >-
  [{"required":true,"name":"Bob","type":"String"},{"required":true,"name":"Alice","type":"String"}]
tasks:
  - category: function
    name: Bob
    resourceName: http://sample-executor:8000/greet.json?user=Bob
    pattern: task_sync
    tolerance: false
    next: Alice
    inputMappings:
      - source: "$.context.Bob"
        target: "$.input.Bob"
  - category: function
    name: Alice
    resourceName: http://sample-executor:8000/greet.json?user=Alice
    pattern: task_sync
    tolerance: false
    inputMappings:
      - source: "$.context.Alice"
        target: "$.input.Alice"
```


- Step 3: Submit the flow graph to execute the task

Click the 'Test' button, fill in the required parameters, and click the 'Submit' button.

- Step 4: Viewing the execution Result
  Click the 'Submit' button in the previous step and you will automatically jump to the execution details page. You can view the execution status and details by clicking the 'Execution Records' button.

> More instructions on viewing results can be found in [Execution Status](../user-guide/04-execution/03-status.md)

![preview](https://rill-flow.github.io/img/flow_sample.jpg)



## Contributors

The following are contributors to the project along with their GitHub links:

- axb       ([@qdaxb](https://github.com/qdaxb)) *Maintainer*
- techlog   ([@techloghub](https://github.com/techloghub)) *Maintainer*
- ch15084   ([@ch15084](https://github.com/ch15084)) *Maintainer*
- Ocean     ([@hhh041](https://github.com/hhh041))
- xilong-t  ([@xilong-t](https://github.com/xilong-t))
- qfl       ([@qiaofenlin](https://github.com/qiaofenlin))
- Kylen     ([@Kylen](https://github.com/Kylen0714))
- zzfzzf    ([@zzfzzf](https://github.com/zzfzzf))
- feifei    ([@feifei325](https://github.com/feifei325))
- moqimoqidea    ([@moqimoqidea](https://github.com/moqimoqidea))
- Guo, Jiansheng ([@guojiansheng0925](https://github.com/guojiansheng0925))

## pom.xml

```
<?xml version="1.0" encoding="UTF-8"?>
<!--
  ~  Copyright 2021-2023 Weibo, Inc.
  ~
  ~    Licensed under the Apache License, Version 2.0 (the "License");
  ~    you may not use this file except in compliance with the License.
  ~    You may obtain a copy of the License at
  ~
  ~        http://www.apache.org/licenses/LICENSE-2.0
  ~
  ~    Unless required by applicable law or agreed to in writing, software
  ~    distributed under the License is distributed on an "AS IS" BASIS,
  ~    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  ~    See the License for the specific language governing permissions and
  ~    limitations under the License.
  -->

<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/maven-v4_0_0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <packaging>pom</packaging>

    <groupId>com.weibo</groupId>
    <artifactId>rill-flow</artifactId>
    <version>0.1.21-SNAPSHOT</version>

    <name>rill-flow</name>
    <description>a high-performance and scalable distributed workflow orchestration service, originally designed to tackle the complexities and high concurrency demands of video processing workflows in the Weibo video business context.</description>
    <url>https://github.com/weibocom/rill-flow</url>

    <licenses>
        <license>
            <name>The Apache Software License, Version 2.0</name>
            <url>https://www.apache.org/licenses/LICENSE-2.0.txt</url>
        </license>
    </licenses>

    <developers>
        <developer>
            <name>Axb</name>
            <email>uaxb@hotmail.com</email>
            <organization>Weibo</organization>
        </developer>
        <developer>
            <name>techlog</name>
            <email>zeyu203@gmail.com</email>
            <organization>Weibo</organization>
        </developer>
    </developers>

    <scm>
        <connection>scm:git:git://github.com/weibocom/rill-flow.git</connection>
        <developerConnection>scm:git:https://github.com/weibocom/rill-flow.git</developerConnection>
        <url>https://github.com/weibocom/rill-flow</url>
      <tag>HEAD</tag>
  </scm>

    <modules>
        <module>rill-flow-common</module>
        <module>rill-flow-service</module>
        <module>rill-flow-dag</module>
        <module>rill-flow-impl</module>
        <module>rill-flow-web</module>
        <module>rill-flow-interfaces</module>
        <module>rill-flow-plugins</module>
        <module>rill-flow-trigger</module>
        <module>rill-flow-task-template</module>
        <module>rill-flow-test</module>
    </modules>

    <properties>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
        <project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
        <java.version>17</java.version>
        <maven.compiler.source>${java.version}</maven.compiler.source>
        <maven.compiler.target>${java.version}</maven.compiler.target>
        <lombok.version>1.18.30</lombok.version>
        <org.mapstruct.version>1.3.0.Final</org.mapstruct.version>
        <springboot.version>2.7.18</springboot.version>
        <springframework.version>5.3.31</springframework.version>
        <springframework.jdbc.version>4.3.2.RELEASE</springframework.jdbc.version>
        <springcloud.version>3.0.4</springcloud.version>
        <swagger.version>3.0.0</swagger.version>
        <log4j2.version>2.17.2</log4j2.version>
        <slf4j.version>1.7.36</slf4j.version>
        <hystrix.version>1.5.12</hystrix.version>
        <aspectjweaver.version>1.7.4</aspectjweaver.version>
        <metrics.statsd.version>1.0.0</metrics.statsd.version>
        <guava.version>32.1.3-jre</guava.version>
        <jackson.version>2.15.0</jackson.version>
        <c3p0.version>0.9.1.2</c3p0.version>
        <json-path.version>2.8.0</json-path.version>
        <sonar.organization>weibocom</sonar.organization>
        <sonar.host.url>https://sonarcloud.io</sonar.host.url>
        <okhttp.version>4.12.0</okhttp.version>
        <jacoco.version>0.8.11</jacoco.version>
    </properties>

    <dependencyManagement>
        <dependencies>
            <!--project module start-->
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>rill-flow-common</artifactId>
                <version>${project.version}</version>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>rill-flow-service</artifactId>
                <version>${project.version}</version>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>rill-flow-task-template</artifactId>
                <version>${project.version}</version>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>rill-flow-impl</artifactId>
                <version>${project.version}</version>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>rill-flow-interfaces</artifactId>
                <version>${project.version}</version>
            </dependency>
            <!--project module end-->

            <!-- olympicene start -->
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>olympicene-traversal</artifactId>
                <version>${project.version}</version>
                <scope>compile</scope>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>olympicene-core</artifactId>
                <version>${project.version}</version>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>olympicene-storage</artifactId>
                <version>${project.version}</version>
            </dependency>
            <dependency>
                <groupId>com.weibo</groupId>
                <artifactId>olympicene-spring-boot-starter</artifactId>
                <version>${project.version}</version>
            </dependency>
            <!-- olympicene end -->

            <!--spring start -->
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-dependencies</artifactId>
                <version>${springboot.version}</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-commons</artifactId>
                <version>${springcloud.version}</version>
            </dependency>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-config-client</artifactId>
                <version>${springcloud.version}</version>
            </dependency>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-context</artifactId>
                <version>${springcloud.version}</version>
            </dependency>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-bootstrap</artifactId>
                <version>${springcloud.version}</version>
            </dependency>
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-autoconfigure</artifactId>
                <version>${springboot.version}</version>
            </dependency>
            <dependency>
                <groupId>org.springframework</groupId>
                <artifactId>spring-core</artifactId>
              

... (truncated, 29643 more characters)
```

## Top-level layout

- .github/ (dir, 4 files, ~239 lines)
- .gitignore (~11 lines)
- docker/ (dir, 6 files, ~132 lines)
- docs/ (dir, 34 files, ~1131 lines)
- executors/ (dir, 20 files, ~809 lines)
- flow-graph/ (dir, 90 files, ~9056 lines)
- flow-let/ (dir, 10 files, ~252 lines)
- LICENSE (~201 lines)
- lombok.config (~1 lines)
- pom.xml (~939 lines)
- README.md (~139 lines)
- README_zh_CN.md (~137 lines)
- rill-flow-common/ (dir, 25 files, ~1342 lines)
- rill-flow-dag/ (dir, 201 files, ~20861 lines)
- rill-flow-impl/ (dir, 32 files, ~3707 lines)
- rill-flow-interfaces/ (dir, 25 files, ~1474 lines)
- rill-flow-plugins/ (dir, 7 files, ~571 lines)
- rill-flow-service/ (dir, 106 files, ~12040 lines)
- rill-flow-task-template/ (dir, 13 files, ~769 lines)
- rill-flow-test/ (dir, 2 files, ~180 lines)
- rill-flow-trigger/ (dir, 6 files, ~576 lines)
- rill-flow-ui/ (dir, 717 files, ~69107 lines)
- rill-flow-web/ (dir, 21 files, ~2262 lines)

