> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docker
**In one sentence:** The `docker` component packages and runs the whole Rill Flow stack as containers — a Tomcat application image plus Compose-orchestrated MySQL, Redis, Jaeger, UI, and sample-executor services with tracing and DB seeding wired in.
## Key points
- The application image builds `FROM tomcat:9.0.58-jdk17-openjdk-slim` and clears the default webapps directory before deploying (docker/Dockerfile:1, docker/Dockerfile:5).
- The image copies built plugin jars and the web WAR into fixed paths: `rill-flow-plugins/*/target/*-all.jar` to `/usr/local/rill_flow/plugins/` and `rill-flow-web/target/rill-flow-web.war` to `/usr/local/tomcat/webapps/ROOT.war` (docker/Dockerfile:9, docker/Dockerfile:10).
- The image bundles the OpenTelemetry javaagent and Tomcat env script at `docker/opentelemetry-javaagent.jar` → `/usr/local/tomcat/temp/opentelemetry-javaagent.jar` and `docker/setenv.sh` → `/usr/local/tomcat/bin`, and pins timezone `TZ=Asia/Shanghai` (docker/Dockerfile:7, docker/Dockerfile:11, docker/Dockerfile:13).
- `docker-compose.yml` defines six services — `rill-flow`, `cache`, `jaeger`, `ui`, `sample-executor`, `rill-flow-mysql` — with `rill-flow` depending on `cache` and `jaeger` and linked to `rill-flow-mysql` (docker/docker-compose.yml:3, docker/docker-compose.yml:5, docker/docker-compose.yml:9).
- `rill-flow` is configured purely by environment (`RILL_FLOW_DESCRIPTOR_REDIS_HOST`, `RILL_FLOW_DEFAULT_REDIS_HOST`, `RILL_FLOW_TRACE_ENDPOINT`, `RILL_FLOW_CALLBACK_URL`, `RILL_FLOW_TRACE_QUERY_HOST`) and exposes `8080:8080` (docker/docker-compose.yml:12, docker/docker-compose.yml:11).
- `setenv.sh` enables OpenTelemetry tracing only when `RILL_FLOW_TRACE_ENDPOINT` is set, exporting `JAVA_TOOL_OPTIONS`, `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_SERVICE_NAME=rill-flow`, and related `OTEL_*` flags (docker/setenv.sh:3, docker/setenv.sh:4, docker/setenv.sh:5).
- `setup.sql` creates the `rill_flow` database and `task_template` table, grants root access with password `secret`, and seeds/replaces the `aliyun-ai-module` template row (docker/setup.sql:17, docker/setup.sql:19, docker/setup.sql:38, docker/setup.sql:42).
- `sources.list` replaces Debian apt sources with `mirrors.aliyun.com` entries for `bullseye`, `bullseye-security`, `bullseye-updates`, and `bullseye-backports` (docker/sources.list:1, docker/sources.list:3, docker/sources.list:5, docker/sources.list:7).
---
## Dockerfile — application image
Builds the deployable Tomcat image (docker/Dockerfile:1):
```dockerfile
FROM tomcat:9.0.58-jdk17-openjdk-slim

MAINTAINER Weibo, Inc.

RUN rm -rf /usr/local/tomcat/webapps/*
COPY docker/sources.list /etc/apt/sources.list
COPY docker/opentelemetry-javaagent.jar /usr/local/tomcat/temp/opentelemetry-javaagent.jar

COPY rill-flow-plugins/*/target/*-all.jar /usr/local/rill_flow/plugins/
COPY rill-flow-web/target/rill-flow-web.war /usr/local/tomcat/webapps/ROOT.war
COPY docker/setenv.sh /usr/local/tomcat/bin

ENV TZ=Asia/Shanghai

RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone
```
Key operations with file:line anchors: base image pin (docker/Dockerfile:1), webapps wipe (docker/Dockerfile:5), apt-source override (docker/Dockerfile:6), javaagent staging (docker/Dockerfile:7), plugin and WAR deploy (docker/Dockerfile:9, docker/Dockerfile:10), `setenv.sh` install (docker/Dockerfile:11), timezone setup (docker/Dockerfile:13, docker/Dockerfile:15).
## docker-compose.yml — full-stack orchestration
Defines all runtime containers (docker/docker-compose.yml:1):
```yaml
version: '3'
services:
  rill-flow:
    image: weibocom/rill-flow
    depends_on:
      - cache
      - jaeger
```
Service image and port table:
| Service (docker/docker-compose.yml) | Image | Ports | Depends / links |
|---|---|---|---|
| `rill-flow` (docker/docker-compose.yml:3) | `weibocom/rill-flow` (docker/docker-compose.yml:4) | `8080:8080` (docker/docker-compose.yml:11) | `depends_on: cache, jaeger` (docker/docker-compose.yml:5); `links: rill-flow-mysql` (docker/docker-compose.yml:9) |
| `cache` (docker/docker-compose.yml:18) | `redis:6.2-alpine` (docker/docker-compose.yml:19) | — | `command: redis-server --save 20 1 --loglevel warning` (docker/docker-compose.yml:21) |
| `jaeger` (docker/docker-compose.yml:22) | `jaegertracing/all-in-one:1.39` (docker/docker-compose.yml:23) | `16686:16686` (docker/docker-compose.yml:26) | `COLLECTOR_OTLP_ENABLED=true` (docker/docker-compose.yml:28) |
| `ui` (docker/docker-compose.yml:29) | `weibocom/rill-flow-ui` (docker/docker-compose.yml:30) | `80:80` (docker/docker-compose.yml:32) | `depends_on: rill-flow, jaeger` (docker/docker-compose.yml:33); `BACKEND_SERVER=http://rill-flow:8080` (docker/docker-compose.yml:37) |
| `sample-executor` (docker/docker-compose.yml:38) | `weibocom/rill-flow-sample:sample-executor` (docker/docker-compose.yml:39) | — | — |
| `rill-flow-mysql` (docker/docker-compose.yml:40) | `mysql:5.7` (docker/docker-compose.yml:41) | `3306:3306` (docker/docker-compose.yml:50) | `container_name: rill-flow-mysql` (docker/docker-compose.yml:44), `command: --bind-address=0.0.0.0 --default-authentication-plugin=mysql_native_password` (docker/docker-compose.yml:46), `volumes: ./setup.sql:/docker-entrypoint-initdb.d/setup.sql` (docker/docker-compose.yml:48) |
`rill-flow` environment block, verbatim parameter names (docker/docker-compose.yml:12):
```yaml
    environment:
      - RILL_FLOW_DESCRIPTOR_REDIS_HOST=cache
      - RILL_FLOW_DEFAULT_REDIS_HOST=cache
      - RILL_FLOW_TRACE_ENDPOINT=http://jaeger:4317
      - RILL_FLOW_CALLBACK_URL=http://rill-flow:8080/flow/finish.json
      - RILL_FLOW_TRACE_QUERY_HOST=http://jaeger:16686
```
MySQL environment block, verbatim (docker/docker-compose.yml:51):
```yaml
    environment:
      - MYSQL_ROOT_PASSWORD=secret
      - MYSQL_DATABASE=rill_flow
      - MYSQL_ROOT_HOST=%
```
## setenv.sh — conditional tracing gate
Only configures the javaagent when a trace endpoint is provided (docker/setenv.sh:3):
```sh
#!/bin/sh

if [ ! -z "$RILL_FLOW_TRACE_ENDPOINT" ]; then
  export JAVA_TOOL_OPTIONS=-javaagent:/usr/local/tomcat/temp/opentelemetry-javaagent.jar
  export OTEL_EXPORTER_OTLP_ENDPOINT=$RILL_FLOW_TRACE_ENDPOINT
  export OTEL_SERVICE_NAME=rill-flow
  export OTEL_INSTRUMENTATION_MICROMETER_ENABLED=false
  export OTEL_METRICS_EXPORTER=none
  export OTEL_EXPORTER=jaeger
  export OTEL_INSTRUMENTATION_JEDIS_ENABLED=false
  export JAVA_OPTS="$JAVA_OPTS -Dotel.java.global-autoconfigure.enabled=true"
fi
```
Flag table:
| Variable (docker/setenv.sh) | Value |
|---|---|
| `JAVA_TOOL_OPTIONS` (docker/setenv.sh:4) | `-javaagent:/usr/local/tomcat/temp/opentelemetry-javaagent.jar` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` (docker/setenv.sh:5) | `$RILL_FLOW_TRACE_ENDPOINT` |
| `OTEL_SERVICE_NAME` (docker/setenv.sh:6) | `rill-flow` |
| `OTEL_INSTRUMENTATION_MICROMETER_ENABLED` (docker/setenv.sh:7) | `false` |
| `OTEL_METRICS_EXPORTER` (docker/setenv.sh:8) | `none` |
| `OTEL_EXPORTER` (docker/setenv.sh:9) | `jaeger` |
| `OTEL_INSTRUMENTATION_JEDIS_ENABLED` (docker/setenv.sh:10) | `false` |
| `JAVA_OPTS` addition (docker/setenv.sh:11) | `-Dotel.java.global-autoconfigure.enabled=true` |
## setup.sql — database and template seed
Creates database and table (docker/setup.sql:17, docker/setup.sql:19):
```sql
CREATE DATABASE IF NOT EXISTS rill_flow;
USE rill_flow;
CREATE TABLE IF NOT EXISTS `task_template` (
    `id` bigint NOT NULL AUTO_INCREMENT,
    `name` varchar(64) NOT NULL DEFAULT '' COMMENT 'template name',
    `type` tinyint(1) NOT NULL DEFAULT 0 COMMENT 'template type: 0. function, 1. plugin, 2. logic',
    `category` varchar(64) NOT NULL DEFAULT '' COMMENT 'template category: function, foreach, etc.',
    `icon` TEXT NOT NULL COMMENT 'icon base64 string',
    `task_yaml` TEXT NOT NULL COMMENT 'default task yaml configurations in dag',
    `schema` TEXT NOT NULL COMMENT 'json schema for input',
    `output` TEXT NOT NULL COMMENT 'json schema to describe the output of the task',
    `enable` tinyint(1) NOT NULL DEFAULT 1 COMMENT 'whether it is enabled: 0. disabled, 1. enabled',
    `create_time` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'create time of this record',
    `update_time` datetime NOT NULL DEFAULT '1970-01-01 08:00:00' COMMENT 'newly update time of this record',
    PRIMARY KEY (`id`),
    UNIQUE KEY `name` (`name`),
    KEY `idx_type_category` (`type`, `category`),
    KEY `idx_update_time` (`update_time`),
    KEY `idx_create_time` (`create_time`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Rill Flow task template table';

grant all on *.* to 'root'@'%' identified by 'secret';
flush privileges;
```
Then refreshes one built-in template (docker/setup.sql:41, docker/setup.sql:42):
```sql
DELETE FROM task_template where `name` = 'aliyun-ai-module';
INSERT INTO task_template (`name`, `type`, `category`, `icon`, `task_yaml`, `schema`, `output`, `enable`, `create_time`, `update_time`)
VALUES ('aliyun-ai-module', 1, 'function', 'ant-design:aliyun-outlined', 'resourceName: "aliyun_ai://aliyun"\nresourceProtocal: "aliyun_ai"\nname: "aliyunAiTemplate"\ncategory: "function"\npattern: "task_sync"', '{"type":"object","required":["apikey","message"],"properties":{"apikey":{"type":"string","title":"apikey"},"model":{"type":"string","title":"model"},"message":{"type":"string","title":"prompt"},"message_suffix":{"type":"string","title":"suffix message"},"message_prefix":{"type":"string","title":"prefix message"}}}', '{"type":"object","properties":{"output":{"type":"object","title":"output","properties":{"text":{"type":"string","title":"text"}}},"requestId":{"type":"string","title":"requestId"}}}', 1, now(), now());
```
## sources.list — apt mirror override
Points all Debian sources at Aliyun mirrors (docker/sources.list:1):
```
deb https://mirrors.aliyun.com/debian/ bullseye main non-free contrib
deb-src https://mirrors.aliyun.com/debian/ bullseye main non-free contrib
deb https://mirrors.aliyun.com/debian-security/ bullseye-security main
deb-src https://mirrors.aliyun.com/debian-security/ bullseye-security main
deb https://mirrors.aliyun.com/debian/ bullseye-updates main non-free contrib
deb-src https://mirrors.aliyun.com/debian/ bullseye-updates main non-free contrib
deb https://mirrors.aliyun.com/debian/ bullseye-backports main non-free contrib
deb-src https://mirrors.aliyun.com/debian/ bullseye-backports main non-free contrib
```
No truncated files were noted in the chunk; all five source files were fully present.
**Covers:** docker/Dockerfile, docker/docker-compose.yml, docker/setenv.sh, docker/setup.sql, docker/sources.list
