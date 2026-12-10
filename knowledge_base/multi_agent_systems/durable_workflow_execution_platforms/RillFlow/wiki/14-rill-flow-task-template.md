> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-task-template
**In one sentence:** Reusable task-template persistence and view-model module that stores versioned task YAML/schema/output rows in `task_template` and exposes typed query, enable/disable, and prototype-listing contracts.
## Key points
- Builds as a `jar` with `artifactId` `rill-flow-task-template` under parent `com.weibo:rill-flow:0.1.21-SNAPSHOT`, with publishing skipped via `maven.deploy.skip` and `central-publishing-maven-plugin.skipPublishing` (14-rill-flow-task-template.md:26-37, 14-rill-flow-task-template.md:66-75).
- Persists `TaskTemplateDO` rows (`id`, `name`, `type`, `category`, `icon`, `taskYaml`/`task_yaml`, `schema`, `output`, `enable`, `createTime`/`updateTime`) where `type` means `0.函数模板, 1.插件模板, 2.逻辑模板` (14-rill-flow-task-template.md:157-169).
- Exposes five MyBatis provider-backed DAO operations — `insert`, `getTaskTemplateList`, `update`, `disable`, `enable` — wired via `@InsertProvider`/`@SelectProvider`/`@UpdateProvider` to `TaskTemplateProvider` methods of the same names (14-rill-flow-task-template.md:114-127).
- Generates SQL against table `task_template` over the fixed column list `id, name, type, category, icon, task_yaml, schema, output, enable, create_time, update_time`, with `insert` omitting `id` and forcing `create_time`/`update_time` to `now()` (14-rill-flow-task-template.md:203-219).
- Filters template listing by optional `id`, `type`, `name` (LIKE), `category`, `enable`, always paged by `offset`/`limit` and ordered by `` `id` asc `` (14-rill-flow-task-template.md:256-277).
- Updates only non-null fields via reflection (skipping `id`, throwing when `id == null`) and toggles availability with `SET enable = 0/1 WHERE id = #{id}` (14-rill-flow-task-template.md:225-248, 14-rill-flow-task-template.md:286-299).
- Presents `TaskTemplate`/`TemplatePrototype`/`MetaData` view models plus `TaskTemplateParams(id, name, category, type, nodeType, enable, offset, limit)` and enums `TaskTemplateTypeEnum{FUNCTION(0), PLUGIN(1), LOGIC(2)}` and `NodeCategoryEnum{META_DATA(0), TASK_TEMPLATE(1)}` with `getEnumByType` null-safe lookup (14-rill-flow-task-template.md:405-420, 14-rill-flow-task-template.md:456-464, 14-rill-flow-task-template.md:493-499, 14-rill-flow-task-template.md:529-534, 14-rill-flow-task-template.md:565-588).
---
## Build packaging
Maven module `rill-flow-task-template/pom.xml` (14-rill-flow-task-template.md:6-78):

```xml
<artifactId>rill-flow-task-template</artifactId>
<packaging>jar</packaging>
<finalName>rill-flow-task-template</finalName>
```

| Flag | Value | Citation |
|---|---|---|
| `parent` | `com.weibo:rill-flow:0.1.21-SNAPSHOT` | 14-rill-flow-task-template.md:28-32 |
| `maven.deploy.skip` | `true` | 14-rill-flow-task-template.md:35-37 |
| `central-publishing-maven-plugin.skipPublishing` | `true` | 14-rill-flow-task-template.md:69-75 |

Dependencies (compile unless noted) (14-rill-flow-task-template.md:38-65):

| Group | Artifact | Scope |
|---|---|---|
| `junit` | `junit` | `test` |
| `mysql` | `mysql-connector-java` | compile |
| `org.mybatis` | `mybatis-spring` | compile |
| `org.mybatis` | `mybatis` | `compile` |
| `com.alibaba` | `fastjson` | compile |
| `org.springframework` | `spring-context` | compile |

## DAO mapper
`dao/mapper/TaskTemplateDAO.java` is a `@Service` interface with five provider methods (14-rill-flow-task-template.md:81-128):

```java
@InsertProvider(type = TaskTemplateProvider.class, method = "insert")
long insert(TaskTemplateDO taskTemplateDO);

@SelectProvider(type = TaskTemplateProvider.class, method = "getTaskTemplateList")
List<TaskTemplateDO> getTaskTemplateList(TaskTemplateParams params);

@UpdateProvider(type = TaskTemplateProvider.class, method = "update")
int update(TaskTemplateDO taskTemplateDO);

@UpdateProvider(type = TaskTemplateProvider.class, method = "disable")
int disable(Long id);

@UpdateProvider(type = TaskTemplateProvider.class, method = "enable")
int enable(Long id);
```

## Persistence model
`dao/model/TaskTemplateDO.java` is a Lombok `@Data` row object (14-rill-flow-task-template.md:131-169):

```java
private Long id;
private String name;
private Integer type; // 模板类型，0. 函数模板，1. 插件模板，2. 逻辑模板
private String category;
private String icon;
private String taskYaml;
private String schema;
private Integer enable;
private String output;
private Date createTime;
private Date updateTime;
```

## SQL provider
`dao/provider/TaskTemplateProvider.java` builds all SQL with `org.apache.ibatis.jdbc.SQL` against `TABLE_NAME = "task_template"` (14-rill-flow-task-template.md:172-338):

```java
private static final String TABLE_NAME = "task_template";
private static final List<String> COLUMNS = Arrays.asList("id", "name", "type", "category", "icon", "task_yaml",
        "schema", "output", "enable", "create_time", "update_time");
```

- `insert(TaskTemplateDO)`: `INSERT_INTO(TABLE_NAME)` over every column except `id` using `#{camelCase}` placeholders, plus `SET create_time = now()` / `update_time = now()` (14-rill-flow-task-template.md:208-219).
- `update(TaskTemplateDO)`: throws `RuntimeException("id cannot be null when update task template")` if `getId() == null`; otherwise reflects over declared fields, skips `id`, emits `` `under_score` = #{fieldName} `` only for non-null values, then `WHERE("id = #{id}")` (14-rill-flow-task-template.md:225-248).
- `getTaskTemplateList(TaskTemplateParams params)`: `SELECT` all `COLUMNS`, optional `WHERE` on `id`, `type`, `name like '%' #{name} '%'`, `category`, `enable`, then `OFFSET(params.getOffset())`, `LIMIT(params.getLimit())`, `ORDER_BY("`id` asc")` (14-rill-flow-task-template.md:256-277).
- `disable(Long id)`: `UPDATE task_template SET enable = 0 WHERE id = #{id}` (14-rill-flow-task-template.md:286-289).
- `enable(Long id)`: `UPDATE task_template SET enable = 1 WHERE id = #{id}` (14-rill-flow-task-template.md:297-299).
- Private helpers `castUnderlineToCamel` / `castCamelToUnderline` convert between `task_yaml` and `taskYaml` styles (14-rill-flow-task-template.md:302-337).

## View and query models
`model/MetaData.java` (14-rill-flow-task-template.md:341-376):

```java
private String category;
private String icon;
private JSONObject fields;
```

`model/TaskTemplate.java` (14-rill-flow-task-template.md:379-420):

```java
private Long id;
private String name;
private Integer type;
private String typeStr;
private String nodeType;
private String category;
private String icon;
private String taskYaml;
private MetaData metaData;
private String schema;
private String output;
private Integer enable;
private Date createTime;
private Date updateTime;
```

`model/TaskTemplateParams.java`, documented as `作为查询 TaskTemplateDO 时的参数` (14-rill-flow-task-template.md:423-465):

```java
private Long id;
private String name;
private String category;
private Integer type;
private String nodeType;
private Integer enable;
private int offset;
private int limit;
```

`model/TemplatePrototype.java` (14-rill-flow-task-template.md:468-499):

```java
private String id;
private Integer nodeCategory; // 节点类型：0. 元数据节点，1. 模板节点
private String icon;
private MetaData metaData;
private TaskTemplate template;
```

## Enums
`model/enums/NodeCategoryEnum.java` (14-rill-flow-task-template.md:502-535):

| Constant | `name` | `value` |
|---|---|---|
| `META_DATA` | `元数据节点` | `0` |
| `TASK_TEMPLATE` | `插件节点` | `1` |

```java
META_DATA("元数据节点", 0),
TASK_TEMPLATE("插件节点", 1);
```

`model/enums/TaskTemplateTypeEnum.java`, documented as `模板类型，0. 函数模板，1. 插件模板，2. 逻辑模板` (14-rill-flow-task-template.md:538-589):

| Constant | `type` | `desc` |
|---|---|---|
| `FUNCTION` | `0` | `函数模板` |
| `PLUGIN` | `1` | `插件模板` |
| `LOGIC` | `2` | `逻辑模板` |

```java
public static TaskTemplateTypeEnum getEnumByType(Integer type) {
    if (type == null) {
        return null;
    }
    return switch (type) {
        case 0 -> FUNCTION;
        case 1 -> PLUGIN;
        case 2 -> LOGIC;
        default -> null;
    };
}
```

## Service interface
`service/TaskTemplateService.java` declares the management contract; no implementation is in this chunk (14-rill-flow-task-template.md:592-665):

| Method | Exact signature |
|---|---|
| `getTaskMetaDataList` | `JSONArray getTaskMetaDataList()` |
| `getTaskTemplates` | `List<TaskTemplate> getTaskTemplates(TaskTemplateParams params, int page, int pageSize)` |
| `createTaskTemplate` | `long createTaskTemplate(JSONObject taskTemplate)` |
| `updateTaskTemplate` | `int updateTaskTemplate(JSONObject taskTemplate)` |
| `disableTaskTemplate` | `int disableTaskTemplate(Long id)` |
| `enableTaskTemplate` | `int enableTaskTemplate(Long id)` |
| `getTemplatePrototypes` | `List<TemplatePrototype> getTemplatePrototypes(TaskTemplateParams params, int page, int pageSize)` |

## Tests
- `TaskTemplateProviderTest.groovy` asserts exact generated SQL strings for `insert`, `update` (including null-`id` throws `RuntimeException`), `getTaskTemplateList` (full-filter and default `LIMIT 0 OFFSET 0`), `disable`, and `enable` (14-rill-flow-task-template.md:668-789).
- `TaskTemplateTypeEnumTest.groovy` asserts `getEnumByType(null|0|1|2|3)` maps to `null|FUNCTION|PLUGIN|LOGIC|null` and that `getType()` returns `0/1/2` (14-rill-flow-task-template.md:792-837).
- No files in this chunk were noted as truncated; all 13 source files above are fully present (14-rill-flow-task-template.md:5).

**Covers:** `rill-flow-task-template/pom.xml`, `rill-flow-task-template/src/main/java/com/weibo/rill/flow/task/template/dao/mapper/TaskTemplateDAO.java`, `dao/model/TaskTemplateDO.java`, `dao/provider/TaskTemplateProvider.java`, `model/MetaData.java`, `model/TaskTemplate.java`, `model/TaskTemplateParams.java`, `model/TemplatePrototype.java`, `model/enums/NodeCategoryEnum.java`, `model/enums/TaskTemplateTypeEnum.java`, `service/TaskTemplateService.java`, `src/test/groovy/.../TaskTemplateProviderTest.groovy`, `src/test/groovy/.../TaskTemplateTypeEnumTest.groovy`
