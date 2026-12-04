> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-hazelcast-saver
**In one sentence:** A `BaseCheckpointSaver` implementation that persists workflow checkpoints in a Hazelcast distributed map so state survives restarts and is shared across cluster members.
## Key points
- Extends `AbstractCheckpointSaver` as `HazelcastSaver` to persist checkpoints in a Hazelcast distributed map for restart survival and cross-member sharing (HazelcastSaver.java:414, chunk:414).
- Stores all checkpoints of one thread as a single map entry keyed by `threadId` with value a serialized time-ordered list, most recent first (README.md:17-18, chunk:17-18).
- Selects serializer via `CheckpointListSerializer.of(stateSerializer)`: `JacksonStateSerializer` → `JacksonCheckpointListSerializer` JSON stored directly, any other `StateSerializer` → binary stored Base64-encoded, and reads require the same configuration as writes (README.md:20-24, chunk:20-24; HazelcastSaver.java:447, chunk:447).
- Supports two backings selected by `mapType(MapType)`: default `MapType.I_MAP` (AP, Community) and `MapType.CP_MAP` (linearizable Raft-backed CP Subsystem, Enterprise) (README.md:38-43, chunk:38-43; HazelcastSaver.java:422-434, chunk:422-434).
- Is topology-agnostic, accepting any `HazelcastInstance` (embedded member or thin client) with caller-owned lifecycle (README.md:72-73, chunk:72-73; HazelcastSaver.java:385-388, chunk:385-388).
- Requires `hazelcastInstance` and `stateSerializer`, defaults `mapName` to `langgraph4j-checkpoints` via `DEFAULT_MAP_NAME` and `mapType` to `I_MAP` (README.md:138-143, chunk:138-143; HazelcastSaver.java:417,584-586, chunk:417,584-586).
- Treats Hazelcast as `provided` dependency (version `5.7.0`) so the same saver works on Community (`com.hazelcast:hazelcast`) or Enterprise (`com.hazelcast:hazelcast-enterprise`) jars, with Jackson `provided` for the JSON path only (README.md:51-53, chunk:51-53; pom.xml:195,211-219,271-276,300-304, chunk:195,211-219,271-276,300-304).
- Warns of `O(n)` write amplification per append (whole per-thread list re-serialized/rewritten) and advises pruning released threads and minding `CPMap` size limits (README.md:30-34, chunk:30-34; HazelcastSaver.java:367-371, chunk:367-371).
---
## Storage model: one entry per threadId
> All checkpoints of a single thread are stored as **one map entry**: the key is the `threadId` and
> the value is the serialized, time-ordered list of that thread's checkpoints (most recent first). (chunk:17-18)

Verbatim class Javadoc:

```java
* <p><b>Storage model.</b> All checkpoints of a single thread are stored as one map entry:
* the key is the {@code threadId} and the value is the serialized, time-ordered list of that
* thread's checkpoints (most recent first). (chunk:360-362)
```

Encode/decode of the whole list to a `String` map value (chunk:508-524):

```java
private String encode(LinkedList<Checkpoint> checkpoints) throws IOException {
    return checkpointsSerializer.writeDataAsString(checkpoints);
}

private LinkedList<Checkpoint> decode(String value) {
    if (value == null || value.isBlank()) {
        return new LinkedList<>();
    }
    try {
        return checkpointsSerializer.readDataFromString(value);
    } catch (IOException | ClassNotFoundException | IllegalArgumentException e) {
        throw new IllegalStateException(
                "Failed to decode stored checkpoints. A Hazelcast map entry must be read with the same "
                        + "StateSerializer kind it was written with (JSON vs. binary); verify the saver "
                        + "uses a matching serializer.", e);
    }
}
```

Serializer selection (chunk:445-447):

```java
// Reuse the framework's checkpoint-list serializers:
// JSON when the state serializer is Jackson-based, binary otherwise.
this.checkpointsSerializer = CheckpointListSerializer.of(stateSerializer);
```

Checkpoint operations act per `threadId(config)` (chunk:466-485):

```java
protected LinkedList<Checkpoint> loadCheckpoints(RunnableConfig config) throws Exception {
    return decode(store.get(threadId(config)));
}
protected void insertedCheckpoint(RunnableConfig config, LinkedList<Checkpoint> checkpoints, Checkpoint checkpoint) throws Exception {
    store.put(threadId(config), encode(checkpoints));
}
protected void updatedCheckpoint(RunnableConfig config, LinkedList<Checkpoint> checkpoints, Checkpoint checkpoint) throws Exception {
    store.put(threadId(config), encode(checkpoints));
}
protected Tag releaseCheckpoints(RunnableConfig config, LinkedList<Checkpoint> checkpoints, String message) throws Exception {
    final String threadId = threadId(config);
    store.remove(threadId);
    return new Tag(threadId, checkpoints);
}
```

No-op / empty extensions (chunk:494-501):

```java
public <State extends AgentState> CompletableFuture<InterruptionMetadata<State>> registerInterruption(RunnableConfig config, InterruptionMetadata<State> interruptionMetadata) {
    return completedFuture(interruptionMetadata);
}
public Optional<Tag> tag(RunnableConfig config, Integer version) throws Exception {
    return Optional.empty();
}
```

## Backing structure: IMap (CE) vs CPMap (Enterprise)
Selected with `mapType(MapType)` (chunk:38):

| Map type | value | Consistency | Edition | Jar (chunk:40-43) |
| --- | --- | --- | --- | --- |
| `IMap` (default) | `MapType.I_MAP` | AP, partitioned with synchronous backups; tolerates up to `backup-count` simultaneous member losses (default 1), not linearizable | Community | `com.hazelcast:hazelcast` |
| `CPMap` | `MapType.CP_MAP` | Linearizable, Raft-backed (CP Subsystem); an acknowledged checkpoint is never lost while a CP majority is available | Enterprise | `com.hazelcast:hazelcast-enterprise` |

Enum definition (chunk:422-434):

```java
public enum MapType {
    I_MAP,
    CP_MAP
}
```

Store construction switch (chunk:451-454):

```java
this.store = switch (builder.mapType) {
    case CP_MAP -> new CPMapStore(builder.hazelcastInstance.getCPSubsystem().getMap(mapName));
    case I_MAP -> new IMapStore(builder.hazelcastInstance.getMap(mapName));
};
```

Adapter because `IMap` and `CPMap` share no common super-interface (chunk:530-570):

```java
private interface CheckpointStore {
    String get(String key);
    void put(String key, String value);
    void remove(String key);
}
private record IMapStore(IMap<String, String> map) implements CheckpointStore {
    public String get(String key) { return map.get(key); }
    public void put(String key, String value) { map.set(key, value); }
    public void remove(String key) { map.delete(key); }
}
private record CPMapStore(CPMap<String, String> map) implements CheckpointStore {
    public String get(String key) { return map.get(key); }
    public void put(String key, String value) { map.set(key, value); }
    public void remove(String key) { map.delete(key); }
}
```

## Builder and usage
Defaults (chunk:417,584-586):

```java
public static final String DEFAULT_MAP_NAME = "langgraph4j-checkpoints";
private String mapName = DEFAULT_MAP_NAME;
private MapType mapType = MapType.I_MAP;
```

Required null checks (chunk:440-443):

```java
Objects.requireNonNull(builder.hazelcastInstance, "hazelcastInstance cannot be null");
final var stateSerializer = Objects.requireNonNull(builder.stateSerializer, "stateSerializer cannot be null");
final String mapName = (builder.mapName == null || builder.mapName.isBlank())
        ? DEFAULT_MAP_NAME : builder.mapName;
```

Builder options (chunk:138-143):

| Option | Default | Description |
| --- | --- | --- |
| `hazelcastInstance(HazelcastInstance)` | — (required) | Embedded member or client instance |
| `mapName(String)` | `langgraph4j-checkpoints` | Name of the backing Hazelcast map |
| `mapType(MapType)` | `MapType.I_MAP` | `MapType.CP_MAP` selects the Enterprise CPMap backing |
| `stateSerializer(StateSerializer)` | — (required) | JSON if a `JacksonStateSerializer`, otherwise Base64 binary |

Embedded member, IMap/CE (chunk:78-83,391-398):

```java
HazelcastInstance hz = Hazelcast.newHazelcastInstance(new Config());
var saver = HazelcastSaver.builder()
        .hazelcastInstance(hz)
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .build();
```

Client to remote cluster, CPMap/Enterprise (chunk:90-99,403-411):

```java
ClientConfig cfg = new ClientConfig();
cfg.getNetworkConfig().addAddress("hazelcast-host:5701");
HazelcastInstance hz = HazelcastClient.newHazelcastClient(cfg);
var saver = HazelcastSaver.builder()
        .hazelcastInstance(hz)
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .mapType(HazelcastSaver.MapType.CP_MAP)
        .mapName("agentCheckpoints")
        .build();
```

State serialization notes (chunk:106-117): `StateSerializer` is required; `JacksonStateSerializer` is `abstract` so it cannot be instantiated directly — use `LC4jJacksonStateSerializer` (langchain4j), `SpringAIJacksonStateSerializer` (spring-ai), or subclass `JacksonStateSerializer` for the state type.

## Build: pom.xml profiles and dependencies
Coordinates (chunk:180-184,194-196):

- `artifactId`: `langgraph4j-hazelcast-saver`, parent `langgraph4j-parent:1.9.3`
- `hazelcast.version`: `5.7.0`, `jackson.version`: `2.21.1`

| Dependency | Scope | Note (chunk:199-236) |
| --- | --- | --- |
| `langgraph4j-core` | compile | core engine |
| `org.jspecify:jspecify` | compile | annotations |
| `com.fasterxml.jackson.core:jackson-databind` | `provided` | runtime only for JSON path, so binary-only consumers avoid transitive Jackson |
| `langgraph4j-core` `test-jar` | test | shared `AbstractCheckpointSaverTest` base |
| `junit-jupiter`, `junit-platform-launcher` | test | tests |

Surefire (chunk:244-252,312-320): keeps discovery on loopback via `java.net.preferIPv4Stack=true`; default build excludes `**/*ITest.java`; `enterprise-it` profile overrides excludes to `none` and includes `**/*ITest.java`.

| Maven profile | Activation | Effect (chunk:265-323) |
| --- | --- | --- |
| `community` | `activeByDefault` | adds `com.hazelcast:hazelcast:5.7.0` (`provided`); keeps CI on CE |
| `enterprise-it` | opt-in `-Penterprise-it` | replaces CE jar with `com.hazelcast:hazelcast-enterprise:5.7.0` (`provided`, drop-in superset, must never coexist), adds `https://repository.hazelcast.com/release/`, runs `*ITest` |

Run Enterprise IT (chunk:160-161,287-288):

```bash
HZ_LICENSEKEY='<your enterprise license>' \
  ./mvnw -pl langgraph4j-hazelcast-saver -Penterprise-it test
```

## Tests: HazelcastSaverTest and HazelcastCPMapSaverITest
- `HazelcastSaverTest` runs against an embedded Community-Edition member (no Docker, no license) and is executed in CI (chunk:147-148).
- `HazelcastCPMapSaverITest` exercises Enterprise CPMap backing, is excluded from CI (`*ITest`), and skips unless a license comes via `HZ_LICENSEKEY` env var or `hazelcast.enterprise.license.key` system property (chunk:149-151,659-662).

`HazelcastSaverTest` setup (chunk:819-827): single embedded member with join disabled (`multicast` false, `tcpIp` false), random `clusterName` `langgraph4j-test-<UUID>`; per-test isolated map `checkpoints-<UUID>` (chunk:837-847,853-858); parameterized over `StateSerializerEnum` (JSON vs binary) verifying invoke → `getStateHistory` non-empty → reload with fresh saver on same map yields equal history size and `agent_1:prop1 == agent_1:test` → `release` (chunk:861-902).

`HazelcastCPMapSaverITest` cluster (chunk:669-710): `CP_MEMBER_COUNT=3`, members `127.0.0.1:5701-5703`, `CPMemberCount=3`, TCP/IP join with multicast disabled, random `clusterName`, `awaitUntilDiscoveryCompleted(120, SECONDS)`; skips via `assumeTrue` when `licenseKey()` blank (chunk:675-687); test persists via one saver, reloads with fresh saver over same `cp-checkpoints-<UUID>` map asserting history size `2` equality, then `release` empties history (chunk:719-771).

Truncated source noted: `HazelcastSaver.java` chunk breaks off at `Selects the Haze` (chunk:613-615, 1599 more characters noted as truncated); builder `mapType`/`stateSerializer` Javadoc tail and `build()` were not in the chunk and are not claimed here.

**Covers:** `langgraph4j-hazelcast-saver/README.md`; `langgraph4j-hazelcast-saver/pom.xml`; `langgraph4j-hazelcast-saver/src/main/java/org/bsc/langgraph4j/checkpoint/HazelcastSaver.java`; `langgraph4j-hazelcast-saver/src/test/java/org/bsc/langgraph4j/checkpoint/HazelcastSaverTest.java`; `langgraph4j-hazelcast-saver/src/test/java/org/bsc/langgraph4j/checkpoint/HazelcastCPMapSaverITest.java`
