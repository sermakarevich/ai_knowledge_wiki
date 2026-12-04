> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-bom
**In one sentence:** Central Bill of Materials (BOM) POM that pins a single aligned version for all LangGraph4j modules via `dependencyManagement` so consumers import versions in one place.
## Key points
- Is a POM-packaged BOM module named `LangGraph4j::bom` described as `Bill of Materials POM (BOM) for the LangGraph4j modules` (langgraph4j-bom/pom.xml:35-39).
- Inherits from parent `org.bsc.langgraph4j:langgraph4j-parent:1.9.3` (langgraph4j-bom/pom.xml:29-32).
- Declares all managed dependencies under a single `<dependencyManagement><dependencies>` block with no direct `<dependencies>` (langgraph4j-bom/pom.xml:50-188).
- Pins every managed LangGraph4j artifact to `${project.version}` so all modules release in lockstep (langgraph4j-bom/pom.xml:55).
- Covers core engine, DSL, AG-UI, OpenTelemetry, LangChain4j, Spring AI, eight checkpoint savers, four Studio variants, and Javelit in one version catalog (langgraph4j-bom/pom.xml:54-183).
- Ships with `flatten-maven-plugin` bound to `process-resources:flatten` and `clean:clean` using `<flattenMode>ossrh</flattenMode>` and `<updatePomFile>true</updatePomFile>` (langgraph4j-bom/pom.xml:191-221).
---
## Identity and parent
Verbatim coordinates and inheritance (langgraph4j-bom/pom.xml:29-41):
```
<parent>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-parent</artifactId>
    <version>1.9.3</version>
</parent>

<artifactId>langgraph4j-bom</artifactId>
<packaging>pom</packaging>

<name>LangGraph4j::bom</name>
<description>Bill of Materials POM (BOM) for the LangGraph4j modules</description>

<url>https://github.com/langgraph4j/langgraph4j</url>
```
SCM pointers repeat the GitHub URL with `<tag>HEAD</tag>` (langgraph4j-bom/pom.xml:43-48):
```
<scm>
    <connection>scm:git: https://github.com/langgraph4j/langgraph4j.git</connection>
    <developerConnection>scm:git: https://github.com/langgraph4j/langgraph4j.git</developerConnection>
    <url>https://github.com/langgraph4j/langgraph4j</url>
    <tag>HEAD</tag>
</scm>
```
## Core and DSL
Manages the two foundational artifacts, each versioned `${project.version}` (langgraph4j-bom/pom.xml:52-60):
```
<dependency>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-core</artifactId>
    <version>${project.version}</version>
</dependency>
<dependency>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-dsl</artifactId>
    <version>${project.version}</version>
</dependency>
```
| Managed artifact | File:line |
|---|---|
| `langgraph4j-core` | langgraph4j-bom/pom.xml:54 |
| `langgraph4j-dsl` | langgraph4j-bom/pom.xml:60 |
## AG-UI integration
Groups three entries under `<!-- AG UI Integration -->` (langgraph4j-bom/pom.xml:64-79):
| Managed artifact | File:line |
|---|---|
| `langgraph4j-ag-ui-json` | langgraph4j-bom/pom.xml:67 |
| `langgraph4j-ag-ui-sdk` | langgraph4j-bom/pom.xml:73 |
| `langgraph4j-ag-ui-springboot` | langgraph4j-bom/pom.xml:79 |
Verbatim pattern for each (langgraph4j-bom/pom.xml:65-70):
```
<dependency>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-ag-ui-json</artifactId>
    <version>${project.version}</version>
</dependency>
```
## Observability
Single OpenTelemetry entry under `<!--Open Telemetry -->` (langgraph4j-bom/pom.xml:83-88):
| Managed artifact | File:line |
|---|---|
| `langgraph4j-opentelemetry` | langgraph4j-bom/pom.xml:86 |
## LangChain4j and agent executor
Groups two entries under `<!-- LangGraph4j Integrate with LangChain4j -->` (langgraph4j-bom/pom.xml:90-100):
| Managed artifact | File:line |
|---|---|
| `langgraph4j-langchain4j` | langgraph4j-bom/pom.xml:93 |
| `langgraph4j-agent-executor` | langgraph4j-bom/pom.xml:98 |
## Spring AI
Groups two entries under `<!-- LangGraph4j Integrate with Spring AI -->` (langgraph4j-bom/pom.xml:102-112):
| Managed artifact | File:line |
|---|---|
| `langgraph4j-spring-ai` | langgraph4j-bom/pom.xml:105 |
| `langgraph4j-springai-agentexecutor` | langgraph4j-bom/pom.xml:110 |
## Checkpoint savers
Groups eight saver artifacts under `<!-- checkpoint saver -->` (langgraph4j-bom/pom.xml:114-157):
| Managed artifact | File:line |
|---|---|
| `langgraph4j-postgres-saver` | langgraph4j-bom/pom.xml:117 |
| `langgraph4j-mysql-saver` | langgraph4j-bom/pom.xml:123 |
| `langgraph4j-oracle-saver` | langgraph4j-bom/pom.xml:127 |
| `langgraph4j-redis-saver` | langgraph4j-bom/pom.xml:133 |
| `langgraph4j-dynamodb-saver` | langgraph4j-bom/pom.xml:137 |
| `langgraph4j-cockroachdb-saver` | langgraph4j-bom/pom.xml:143 |
| `langgraph4j-hazelcast-saver` | langgraph4j-bom/pom.xml:149 |
| `langgraph4j-sqlite-saver` | langgraph4j-bom/pom.xml:155 |
## Studio
Groups four server variants under `<!-- studio -->` (langgraph4j-bom/pom.xml:158-178):
| Managed artifact | File:line |
|---|---|
| `langgraph4j-studio` | langgraph4j-bom/pom.xml:161 |
| `langgraph4j-studio-jetty` | langgraph4j-bom/pom.xml:166 |
| `langgraph4j-studio-quarkus` | langgraph4j-bom/pom.xml:171 |
| `langgraph4j-studio-springboot` | langgraph4j-bom/pom.xml:176 |
## Javelit
Single entry annotated `<!-- javelit - only work with jdk 21 and above -->` (langgraph4j-bom/pom.xml:180-185):
```
<dependency>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-javelit</artifactId>
    <version>${project.version}</version>
</dependency>
```
| Managed artifact | File:line |
|---|---|
| `langgraph4j-javelit` | langgraph4j-bom/pom.xml:183 |
## Build — flatten-maven-plugin
Only `<build><plugins>` entry is `org.codehaus.mojo:flatten-maven-plugin:${flatten-maven-plugin.version}` (langgraph4j-bom/pom.xml:190-195). It defines two executions (langgraph4j-bom/pom.xml:196-221):
| Execution `id` | `phase` | `goal` | File:line |
|---|---|---|---|
| `flatten` | `process-resources` | `flatten` | langgraph4j-bom/pom.xml:197-201 |
| `clean` | `clean` | `clean` | langgraph4j-bom/pom.xml:217-221 |
Flatten configuration is verbatim (langgraph4j-bom/pom.xml:203-213):
```
<configuration>
    <updatePomFile>true</updatePomFile>
    <flattenMode>ossrh</flattenMode>
    <pomElements>
        <distributionManagement>remove</distributionManagement>
        <dependencyManagement>keep</dependencyManagement>
        <repositories>remove</repositories>
        <scm>keep</scm>
        <url>keep</url>
        <organization>resolve</organization>
    </pomElements>
</configuration>
```
**Covers:** `langgraph4j-bom/pom.xml`
