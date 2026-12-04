[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# pydantic_graph
**In one sentence:** pydantic_graph is a standalone, type-hint-driven graph and finite-state-machine library where edges are declared via node return-type hints and executed by a builder-produced `Graph`/`GraphRun`.
## Key points
- pydantic_graph is a pure graph-based state machine library with no dependency on `pydantic-ai` and prioritizes type safety and standard Python syntax, with edges defined using the return type hint of nodes (pydantic_graph/README.md:9-16).
- Graphs are constructed with `GraphBuilder` from typed step functions and optionally `BaseNode` subclasses, then executed via `Graph`/`GraphRun` (pydantic_graph/pydantic_graph/__init__.py:1-8).
- `BaseNode.run(ctx)` is abstract and must return the next node or `End[data]`, and its return-type hints are read at runtime to define and enforce allowed successors (pydantic_graph/pydantic_graph/basenode.py:33-52).
- The builder API adds `Step`/`StepContext`/`StepNode`, `Decision`/`DecisionBranch`, `Join`/`JoinNode` with reducers, plus `StartNode`/`EndNode`/`Fork` topology nodes (pydantic_graph/pydantic_graph/__init__.py:22-55).
- Parallel control flow uses `Fork` fan-out plus `Join` fan-in with pluggable `ReducerFunction`s and `ParentFork` dominator analysis for deadlock avoidance (pydantic_graph/pydantic_graph/join.py:1-12, pydantic_graph/pydantic_graph/parent_forks.py:1-15).
- Data flow between nodes is expressed as `Path`/`EdgePath` sequences of `TransformMarker`, `MapMarker`, `BroadcastMarker`, `LabelMarker`, and `DestinationMarker` built via `PathBuilder`/`EdgePathBuilder` (pydantic_graph/pydantic_graph/paths.py:1-40).
- Execution entry points are `Graph.run(state, deps, inputs, span, infer_name)`, `Graph.run_sync(...)`, and `Graph.iter(...)` yielding a `GraphRun` stepped with `next()`/`override_next()` until `EndMarker` or re-raised `ErrorMarker` (pydantic_graph/pydantic_graph/graph_builder.py:61-160).
---
## Package surface and positioning
Quoted from `pydantic_graph/README.md:9-18`:

```text
Graph and finite state machine library.
This library ... has no dependency on `pydantic-ai` or related packages and can be considered as a pure graph-based state machine library.
prioritizes type safety and use of common Python syntax over esoteric, domain-specific use of Python syntax.
`pydantic-graph` allows you to define graphs using standard Python syntax. In particular, edges are defined using the return type hint of nodes.
```

Minimal builder example from `pydantic_graph/README.md:22-73`:

```python
from pydantic_graph import BaseNode, End, GraphBuilder, GraphRunContext, StepContext

@dataclass
class DivisibleBy5(BaseNode[None, object, int]):
    foo: int
    async def run(self, ctx: GraphRunContext[None]) -> Increment | End[int]:
        if self.foo % 5 == 0:
            return End(self.foo)
        else:
            return Increment(self.foo)

g = GraphBuilder(input_type=int, output_type=int)

@g.step
async def start(ctx: StepContext[None, None, int]) -> DivisibleBy5:
    return DivisibleBy5(ctx.inputs)

g.add(g.node(DivisibleBy5), g.node(Increment), g.edge_from(g.start_node).to(start))
fives_graph = g.build()
result = await fives_graph.run(inputs=4)  #> 5
```

Public re-exports in `pydantic_graph/pydantic_graph/__init__.py:12-67`:

| Name | Home module |
|---|---|
| `BaseNode`, `End`, `GraphRunContext`, `Edge` | `basenode` |
| `GraphBuilder`, `Graph`, `GraphRun`, `GraphTask`, `GraphTaskRequest`, `EndMarker`, `ErrorMarker`, `JoinItem` | `graph_builder` |
| `Step`, `StepContext`, `StepNode` | `step` |
| `StartNode`, `EndNode`, `Fork` | `node` |
| `Decision` | `decision` |
| `Join`, `JoinNode`, `ReducerContext`, `ReducerFunction`, `ReduceFirstValue`, `reduce_dict_update`, `reduce_list_append`, `reduce_list_extend`, `reduce_null`, `reduce_sum` | `join` |
| `TypeExpression` | `util` |
| `GraphSetupError`, `GraphRuntimeError` | `exceptions` |

Module docstring (verbatim, `pydantic_graph/pydantic_graph/__init__.py:1-6`):

```text
Type-hint based graph library powering the Pydantic AI agent loop.
Graphs are constructed with `GraphBuilder` from typed step functions and (optionally) `BaseNode` subclasses, then executed via `Graph`/`GraphRun`.
```

## Declarative nodes: `basenode`
**Covers:** `pydantic_graph/pydantic_graph/basenode.py`

Type variables (verbatim, `pydantic_graph/pydantic_graph/basenode.py:13-20`):

```python
StateT = TypeVar('StateT', default=object)
RunEndT = TypeVar('RunEndT', covariant=True, default=object)
NodeRunEndT = TypeVar('NodeRunEndT', covariant=True, default=Never)
DepsT = TypeVar('DepsT', default=object, contravariant=True)
```

Key types:

| Type | Shape |
|---|---|
| `GraphRunContext[StateT, DepsT]` | `@dataclass(kw_only=True)` with `state: StateT`, `deps: DepsT` (pydantic_graph/pydantic_graph/basenode.py:23-29) |
| `BaseNode[StateT, DepsT, NodeRunEndT]` | `ABC`; abstract `async def run(self, ctx: GraphRunContext[StateT, DepsT]) -> BaseNode[...] \| End[NodeRunEndT]`; classmethod `get_node_id()` returns `cls.__name__` and is `@cache`d (pydantic_graph/pydantic_graph/basenode.py:33-58) |
| `End[RunEndT]` | `@dataclass` with `data: RunEndT` (pydantic_graph/pydantic_graph/basenode.py:61-65) |
| `Edge` | `@dataclass(frozen=True)` with `label: str \| None` (pydantic_graph/pydantic_graph/basenode.py:68-73) |

Note quoted from `run` docstring (`pydantic_graph/pydantic_graph/basenode.py:41-43`):

```text
The return type of this method are read by `pydantic_graph` at runtime and used to define which nodes can be called next in the graph, and enforced when running the graph.
```

## Steps: `step`
**Covers:** `pydantic_graph/pydantic_graph/step.py`

| Type | Exact signature / fields |
|---|---|
| `StepContext[StateT, DepsT, InputT]` | `__init__(self, *, state: StateT, deps: DepsT, inputs: InputT)`; read-only `state`, `deps`, `inputs` properties (pydantic_graph/pydantic_graph/step.py:18-38) |
| `StepFunction` | `Protocol` with `def __call__(self, ctx: StepContext[StateT, DepsT, InputT]) -> Awaitable[OutputT]` (pydantic_graph/pydantic_graph/step.py:41-51) |
| `StreamFunction` | `Protocol` with `def __call__(self, ctx: StepContext[StateT, DepsT, InputT]) -> AsyncIterator[OutputT]` (pydantic_graph/pydantic_graph/step.py:54-66) |
| `Step[StateT, DepsT, InputT, OutputT]` | `__init__(self, *, id: NodeID, call: StepFunction[...], label: str \| None = None)`; `call` exposed as property for variance inference; `as_node(inputs=None)` returns `StepNode` (pydantic_graph/pydantic_graph/step.py:95-140) |
| `StepNode(BaseNode[...])` | fields `step: Step[...]`, `inputs: Any`; `run()` always raises `NotImplementedError` — it is only returned from `BaseNode.run` to signal a transition to a builder step (pydantic_graph/pydantic_graph/step.py:143-172) |
| `NodeStep(Step[..., BaseNode \| End])` | field `node_type: type[BaseNode[...]]`; `__init__(self, node_type, *, id: NodeID \| None = None, label: str \| None = None)` defaults `id` to `node_type.get_node_id()`; `_call_node` validates `isinstance(node, self.node_type)` then `await node.run(GraphRunContext(state=ctx.state, deps=ctx.deps))` (pydantic_graph/pydantic_graph/step.py:177-227) |

## Decisions: `decision`
**Covers:** `pydantic_graph/pydantic_graph/decision.py`

`Decision[StateT, DepsT, HandledT]` fields (`pydantic_graph/pydantic_graph/decision.py:20-34`):

| Field | Type |
|---|---|
| `id` | `NodeID` |
| `branches` | `list[DecisionBranch[Any]]` |
| `note` | `str \| None` |

`Decision.branch(branch)` returns a new `Decision(id=self.id, branches=self.branches + [branch], note=self.note)` (`pydantic_graph/pydantic_graph/decision.py:36-45`).

`DecisionBranch[SourceT]` fields (`pydantic_graph/pydantic_graph/decision.py:67-103`):

| Field | Type / semantics |
|---|---|
| `source` | `TypeOrTypeExpression[SourceT]`; needed for exhaustiveness checking |
| `matches` | `Callable[[Any], bool] \| None`; `None` means type-compatibility check: `Any`/`object` always matches, `Literal` matches on literal values, else `isinstance` |
| `path` | `Path`, may include transforms/maps/broadcasts and position-aware labels for mermaid diagrams |
| `destinations` | `list[AnyDestinationNode]` referenced by `DestinationMarker` |

Inputs are tested against each branch in order; the first matching branch's path handles the value (`pydantic_graph/pydantic_graph/decision.py:83-92`).

`DecisionBranchBuilder` (created via `GraphBuilder.match`, not directly) methods with exact signatures (`pydantic_graph/pydantic_graph/decision.py:114-256`):

```python
def to(self, destination, /, *extra_destinations, fork_id: str | None = None) -> DecisionBranch[SourceT]
def broadcast(self, get_forks: Callable[[Self], Sequence[DecisionBranch[SourceT]]], /, *, fork_id: str | None = None) -> DecisionBranch[SourceT]
def transform(self, func: TransformFunction[StateT, DepsT, OutputT, NewOutputT], /) -> DecisionBranchBuilder[StateT, DepsT, NewOutputT, SourceT, HandledT]
def map(self, *, fork_id: str | None = None, downstream_join_id: str | None = None) -> DecisionBranchBuilder[StateT, DepsT, T, SourceT, HandledT]
def label(self, label: str) -> DecisionBranchBuilder[StateT, DepsT, OutputT, SourceT, HandledT]
```

`broadcast` raises `GraphBuildingError` when `get_forks` returns no branches (`pydantic_graph/pydantic_graph/decision.py:176-194`).

## Joins and reducers: `join`
**Covers:** `pydantic_graph/pydantic_graph/join.py`

- `JoinState` fields: `current: Any`, `downstream_fork_stack: ForkStack`, `cancelled_sibling_tasks: bool = False` (`pydantic_graph/pydantic_graph/join.py:32-38`).
- `ReducerContext` exact initializer: `__init__(self, *, state: StateT, deps: DepsT, join_state: JoinState)` with `state`/`deps` properties and `cancel_sibling_tasks()` which sets `join_state.cancelled_sibling_tasks = True` for early stopping (`pydantic_graph/pydantic_graph/join.py:41-79`).
- Reducer aliases: `PlainReducerFunction = Callable[[OutputT, InputT], OutputT]`; `ContextReducerFunction = Callable[[ReducerContext, OutputT, InputT], OutputT]`; `ReducerFunction = ContextReducerFunction | PlainReducerFunction` (`pydantic_graph/pydantic_graph/join.py:82-96`).

Built-in reducers (`pydantic_graph/pydantic_graph/join.py:102-146`):

| Reducer | Behavior |
|---|---|
| `reduce_null(current: None, inputs: Any) -> None` | discards all inputs, returns `None` |
| `reduce_list_append(current: list[T], inputs: T) -> list[T]` | `current.append(inputs)` |
| `reduce_list_extend(current: list[T], inputs: Iterable[T])` | `current.extend(inputs)` |
| `reduce_dict_update(current: dict[K,V], inputs: Mapping[K,V])` | `current.update(inputs)` |
| `reduce_sum(current: NumericT, inputs: NumericT)` | `current + inputs` where `NumericT` is bound to `SupportsSum` (`__add__`) |
| `ReduceFirstValue` | `__call__` invokes `ctx.cancel_sibling_tasks()` and returns `inputs` |

`Join` exact initializer (`pydantic_graph/pydantic_graph/join.py:172-185`):

```python
def __init__(self, *, id: JoinID, reducer: ReducerFunction[...], initial_factory: Callable[[], OutputT], parent_fork_id: ForkID | None = None, preferred_parent_fork: Literal['farthest', 'closest'] = 'farthest')
```

`Join.reduce` dispatches on arity: 2 parameters calls the plain reducer `(current, inputs)`, otherwise the context reducer `(ctx, current, inputs)` (`pydantic_graph/pydantic_graph/join.py:195-200`). `Join.as_node(inputs=None)` returns `JoinNode(self, inputs)` (`pydantic_graph/pydantic_graph/join.py:202-217`).

`JoinNode(BaseNode)` mirrors `StepNode`: fields `join: Join[...]`, `inputs: Any`; `run()` always raises `NotImplementedError` since it is only a transition marker (`pydantic_graph/pydantic_graph/join.py:220-250`).

## Topology, IDs, and node categories
**Covers:** `pydantic_graph/pydantic_graph/node.py`, `pydantic_graph/pydantic_graph/node_types.py`, `pydantic_graph/pydantic_graph/id_types.py`

Topology nodes (`pydantic_graph/pydantic_graph/node.py:25-79`):

| Node | Fields |
|---|---|
| `StartNode[OutputT]` | `id = NodeID('__start__')` |
| `EndNode[InputT]` | `id = NodeID('__end__')` |
| `Fork[InputT, OutputT]` | `id: ForkID`; `is_map: bool` (`True`: `InputT` must be `Sequence[OutputT]`, one element per branch; `False`: same data to all branches); `downstream_join_id: JoinID \| None` for empty-iterable jumps |

Category aliases (`pydantic_graph/pydantic_graph/node_types.py:23-59`):

```python
MiddleNode = Step[...] | Join[...] | Fork[...]
SourceNode = MiddleNode[..., Any, OutputT] | StartNode[OutputT]
DestinationNode = MiddleNode[..., InputT, Any] | Decision[..., InputT] | EndNode[InputT]
AnyNode = AnySourceNode | AnyDestinationNode
```

Guards: `is_source(node)` is `isinstance(node, StartNode | Step | Join)`; `is_destination(node)` is `isinstance(node, EndNode | Step | Join | Decision)` (`pydantic_graph/pydantic_graph/node_types.py:62-89`).

ID types (`pydantic_graph/pydantic_graph/id_types.py:14-39`):

| Alias | Definition |
|---|---|
| `NodeID` | `NewType('NodeID', str)` |
| `NodeRunID` | `NewType('NodeRunID', str)` |
| `JoinID` | `= NodeID` |
| `ForkID` | `= NodeID` |
| `TaskID` | `NewType('TaskID', str)` |
| `ForkStack` | `tuple[ForkStackItem, ...]` where `ForkStackItem` has `fork_id: ForkID`, `node_run_id: NodeRunID`, `thread_index: int` |

Unspecified IDs use placeholders `__placeholder__:<label>:<uuid>` via `generate_placeholder_node_id(label)`, later normalized by `replace_placeholder_id` for stable, readable IDs and mermaid output (`pydantic_graph/pydantic_graph/id_types.py:78-96`).

## Paths and edges: `paths`
**Covers:** `pydantic_graph/pydantic_graph/paths.py` (tail truncated in source chunk after `EdgePathBuilder.to`; see truncation note)

Marker inventory (`pydantic_graph/pydantic_graph/paths.py:47-113`):

| Marker | Fields |
|---|---|
| `TransformMarker` | `transform: TransformFunction[Any,Any,Any,Any]` (must be sync, unlike async `StepFunction`) |
| `MapMarker` | `fork_id: ForkID`; `downstream_join_id: JoinID \| None` |
| `BroadcastMarker` | `paths: Sequence[Path]`; `fork_id: ForkID` |
| `LabelMarker` | `label: str` (mermaid/debug only) |
| `DestinationMarker` | `destination_id: NodeID` |

`Path` has `items: list[PathItem]` plus `last_fork` (most recent `BroadcastMarker|MapMarker` or `None`) and `next_path` (path with first item removed) (`pydantic_graph/pydantic_graph/paths.py:61-90`).

`PathBuilder` chaining methods with exact signatures (`pydantic_graph/pydantic_graph/paths.py:94-196`):

```python
def to(self, destination, /, *extra_destinations, fork_id: str | None = None) -> Path
def broadcast(self, forks: Sequence[Path], /, *, fork_id: str | None = None) -> Path
def transform(self, func: TransformFunction[...], /) -> PathBuilder[StateT, DepsT, T]
def map(self, *, fork_id: str | None = None, downstream_join_id: str | None = None) -> PathBuilder[StateT, DepsT, T]
def label(self, label: str, /) -> PathBuilder[StateT, DepsT, OutputT]
```

`to` with multiple destinations builds a `BroadcastMarker` fan-out; otherwise a single `DestinationMarker` (`pydantic_graph/pydantic_graph/paths.py:109-133`). `EdgePath` binds `_sources: Sequence[SourceNode]`, `path: Path`, `destinations: list[AnyDestinationNode]`; `EdgePathBuilder(sources, path_builder)` adds the same `to(...)/broadcast/transform/map/label` chaining (`pydantic_graph/pydantic_graph/paths.py:199-267`).

## Parent forks and deadlock avoidance: `parent_forks`
**Covers:** `pydantic_graph/pydantic_graph/parent_forks.py`

A parent fork is a dominating fork controlling a join: every path to the join passes through it and it does not participate in bypass cycles; knowing it tells the runner when it is safe to proceed past a join (`pydantic_graph/pydantic_graph/parent_forks.py:1-15`).

| Type | Fields |
|---|---|
| `ParentFork[T]` | `fork_id: T`; `intermediate_nodes: set[T]` (nodes upstream of join, downstream of parent fork) |
| `ParentForkFinder[T]` | `nodes: set[T]`; `start_ids: set[T]`; `fork_ids: set[T]`; `edges: dict[T, list[T]]` |

`find_parent_fork(join_id, *, parent_fork_id=None, prefer_closest=False)` searches the immediate-dominator chain from the join for the most ancestral (or closest, when `prefer_closest`) fork passing the cycle test; an explicit `parent_fork_id` is verified and raises `GraphBuildingError` on a bypass cycle; returns `None` when no valid parent exists, indicating deadlock risk (`pydantic_graph/pydantic_graph/parent_forks.py:66-128`). Internals compute `_predecessors`, fixed-point `_dominators`, `_immediate_dominator`, and `_get_upstream_nodes_if_parent` (`pydantic_graph/pydantic_graph/parent_forks.py:130-226`).

## Builder and runner: `graph_builder` (partially visible)
**Covers:** `pydantic_graph/pydantic_graph/graph_builder.py` — chunk truncated after `Graph.iter` preamble; only the leading ~490 of 2327 lines were available

Visible runner markers (`pydantic_graph/pydantic_graph/graph_builder.py:24-77`):

| Marker | Fields / semantics |
|---|---|
| `EndMarker[OutputT]` | `__init__(self, value: OutputT)`; `.value` property; signals completed execution |
| `ErrorMarker` | `error: BaseException`; yielded instead of raising so caller can recover via `GraphRun.next()` / `GraphRun.override_next()`, else re-raised on next iteration |
| `JoinItem` | `join_id: JoinID`; `inputs: Any`; `fork_stack: ForkStack` |

Visible `Graph[StateT, DepsT, InputT, OutputT]` fields (`pydantic_graph/pydantic_graph/graph_builder.py:78-124`):

| Field | Type |
|---|---|
| `name` | `str \| None` (inferred from calling frame on first use when `infer_name=True`) |
| `state_type` / `deps_type` / `input_type` / `output_type` | `type[StateT]` / `type[DepsT]` / `type[InputT]` / `type[OutputT]` |
| `auto_instrument` | `bool` |
| `nodes` | `dict[NodeID, AnyNode]` |
| `edges_by_source` | `dict[NodeID, list[Path]]` |
| `parent_forks` | `dict[JoinID, ParentFork[NodeID]]` |
| `intermediate_join_nodes` | `dict[JoinID, set[JoinID]]` |

Visible execution methods, all sharing `( *, state=None, deps=None, inputs=None, span=None, infer_name=True)` (`pydantic_graph/pydantic_graph/graph_builder.py:60-156`):

| Method | Behavior |
|---|---|
| `async Graph.run(...) -> OutputT` | iterates `GraphRun.next(event)` until `StopAsyncIteration`, asserts trailing `EndMarker`, returns `.value` |
| `Graph.run_sync(...) -> OutputT` | wraps `run` via `_utils.run_until_complete`; cannot be called from running async code |
| `Graph.iter(...)` | `@asynccontextmanager` yielding `GraphRun` for step-by-step execution |
| `get_parent_fork(join_id)` / `is_final_join(join_id)` | parent-fork lookup (raises `RuntimeError` on bug) and final-join test via `intermediate_join_nodes` |

The remainder of `graph_builder.py` (builder declaration, validation, mermaid rendering, task machinery) was cut in the chunk and is not covered here.

## Errors, utilities, and packaging
**Covers:** `pydantic_graph/pydantic_graph/exceptions.py`, `pydantic_graph/pydantic_graph/_utils.py`, `pydantic_graph/pydantic_graph/util.py`, `pydantic_graph/pyproject.toml`

Exception hierarchy, each storing `message: str` (`pydantic_graph/pydantic_graph/exceptions.py:1-60`):

| Error | Base | Use |
|---|---|---|
| `GraphSetupError` | `TypeError` | incorrectly configured graph |
| `GraphBuildingError` | `ValueError` | raised during graph building |
| `GraphValidationError` | `ValueError` | raised during graph validation |
| `GraphRuntimeError` | `RuntimeError` | issue during execution |
| `UnsupportedEventLoopError` | `RuntimeError` | sync method needs `loop.run_until_complete()` but loop (e.g. Temporal workflow loop) cannot be driven by caller |

Runtime utilities (`pydantic_graph/pydantic_graph/_utils.py`):

| Helper | Signature / behavior |
|---|---|
| `get_event_loop()` | returns running/open loop or creates one; passes through non-`run_until_complete` loops (e.g. Temporal) untouched |
| `run_until_complete(coro)` | `ensure_future` + `run_until_complete` with interrupt-safe cancel-and-drain; raises `UnsupportedEventLoopError` on undrivable loops |
| `chain_cleanup_exception(exc, cleanup_exc)` | attaches cleanup exception as hidden `__context__` with `__suppress_context__` |
| `get_union_args(tp)` | union args or `(tp,)` |
| `unpack_annotated(tp)` | `(stripped, annotations)` |
| `get_parent_namespace(frame)` | defining-frame locals, skipping synthetic `typing` frame |
| `infer_obj_name(obj, *, depth: int)` | variable name from calling scope locals/globals |
| `logfire_span` | `Logfire(otel_scope='pydantic-graph')` span suppressing `LogfireNotConfiguredWarning` |

Type utilities (`pydantic_graph/pydantic_graph/util.py:1-91`):

```python
class TypeExpression(Generic[T]): ...  # wrapper for Any/Union/Literal in type positions
TypeOrTypeExpression = type[TypeExpression[T]] | type[T]
def unpack_type_expression(type_) -> type[T]  # unwraps TypeExpression else returns type_
@dataclass
class Some(Generic[T]): value: T
Maybe = Some[T] | None  # distinguishes Some(None) from absent None
def get_callable_name(callable_) -> str
```

Packaging (`pydantic_graph/pyproject.toml:1-65`): `name = "pydantic-graph"`, `requires-python = ">=3.11"`, dependencies `anyio>=4.7.0`, `logfire-api>=3.14.1`, `pydantic>=2.12`, `typing-inspection>=0.4.0`; license MIT (`pydantic_graph/LICENSE:1-22`).

**Covers:** `pydantic_graph/README.md`, `pydantic_graph/LICENSE`, `pydantic_graph/pydantic_graph/__init__.py`, `pydantic_graph/pydantic_graph/basenode.py`, `pydantic_graph/pydantic_graph/step.py`, `pydantic_graph/pydantic_graph/decision.py`, `pydantic_graph/pydantic_graph/join.py`, `pydantic_graph/pydantic_graph/node.py`, `pydantic_graph/pydantic_graph/node_types.py`, `pydantic_graph/pydantic_graph/id_types.py`, `pydantic_graph/pydantic_graph/paths.py`, `pydantic_graph/pydantic_graph/parent_forks.py`, `pydantic_graph/pydantic_graph/graph_builder.py` (truncated), `pydantic_graph/pydantic_graph/exceptions.py`, `pydantic_graph/pydantic_graph/_utils.py`, `pydantic_graph/pydantic_graph/util.py`, `pydantic_graph/pyproject.toml`

> Truncation note: in chunk `13-pydantic-graph.md`, `pydantic_graph/pydantic_graph/graph_builder.py` (2327 lines) was cut after the `Graph.iter` preamble (`... (truncated, 85706 more characters)`), and `pydantic_graph/pydantic_graph/paths.py` (422 lines) was cut mid-`EdgePathBuilder.to` (`... (truncated, 4023 more characters)`); claims above cover only the visible portions.
