> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .memo
**In one sentence:** The `.memo` note records how static-node data flows from graph-data `value` into `node.value`/`node.result` at initialization and is refreshed from prior results via `update` during loops.
## Key points
- Graph-data `value` is set into `node.value`, and when an `update` exists the prior result is used to refresh it at loop time (`.memo/static_node.md:11-12`).
- At GraphAI initialization the constructor calls `createNode` to store `value` on the node instance as a static node (`.memo/static_node.md:16-17`).
- `initializeGraphAI` also calls `createNode`, and the note marks this as the loop-time refresh path (`.memo/static_node.md:18`).
- `initializeStaticNodes` calls `injectValue` only when `node.value` is not `undefined`, which in practice changes status, sets `node.result`, logs, and processes the queue (`.memo/static_node.md:25`).
- `run` errors when `result` or `update` is `undefined`, where `result` is what `injectValue` keeps updated (`.memo/static_node.md:29`).
- At loop time `processLoopIfNecessary` calls `updateStaticNodes` to refresh the prior result from result plus `update` for the loop decision, then on `ok` re-runs `initializeGraphAI` (`createNodes`, `initializeStaticNodes`) followed by `updateStaticNodes` injecting from `node.update` with the prior result (`.memo/static_node.md:34-40`).
- Only the constructor copies data from `graphData` into `node.value`, so an `injectValue`-written `node.value` becomes the initial value used at loop time (`.memo/static_node.md:47-48`).
---
## static_node.md — initialization flow
The note describes initialization as (`.memo/static_node.md:14-18`):

> ```
> GraphAI初期化
>
>   graphai.constructorで、createNodeでnode.valueがセットされる
>     - nodeインスタンスにstatic nodeとしてvalueを入れる
>     - (initializeGraphAIでもcreateNodeは呼ばれる.これはloopの更新処理)
> ```

The `option` path updates via `injectValue`, refreshing `node.value` and `node.result` (`.memo/static_node.md:21-22`):

> ```
>   option
>     - injectValueで更新
>     - node.value, node,resultを更新
> ```

`initializeStaticNodes` behavior and its open question are recorded verbatim (`.memo/static_node.md:24-27`):

> ```
>   initializeStaticNodes
>     - node.valueがundefinedでない場合に、injectValueする(これはvalueをvalueにいれるので、実態はstatusの変更、node.resultのセット、ログ、キューの処理)
>     - TODO: injectValueはキューの管理もしている。余計のinjectValueを呼ぶのは問題ない？(run以前に同じkeyでinjectValueを呼びなど）
>     - ここで結果として、this.resultがセットされる(これによってrun時のデータチェックでresultを確認することができる)
> ```

The `run`-time check is (`.memo/static_node.md:29`):

> ```
>   - run で result  or updateがundefinedならエラー（resultはinjectValueで更新される)
> ```

## static_node.md — loop flow
Loop handling is recorded as (`.memo/static_node.md:32-40`):

> ```
> Loop時
>
>   - processLoopIfNecessary
>     - updateStaticNodesで結果とupdateで、前の結果を更新(判定用)
>     - loop判定 okの場合
>       - initializeGraphAI(コンストラクタと同じ処理)
>         - createNodes
>         - initializeStaticNodes
>       - updateStaticNodes
>         - node.updateがある場合に、前の結果を使ってinjectする
> ```

## static_node.md — memo observations and API cautions
Validation and check placement (`.memo/static_node.md:44-45`):

> ```
>   graphdataでvalue undefineは許容される(validation errorにはならない)
>     run時にresult, updateでチェック(initializeStaticNodesでvalue -> resultにコピーされる)
> ```

Constructor-only copy consequence (`.memo/static_node.md:47-48`):

> ```
>   graphDataからnode.valueにデータをコピーするのはコンストラクタのみ
>   なので、injectValueした値(node.value)が、loop時に初期値に使われる
> ```

Loop-time check exemption (`.memo/static_node.md:50`):

> ```
>   run で result  or updateのデータチェックはloop時にはチェックされない
> ```

API-shape cautions, verbatim (`.memo/static_node.md:52-57`):

> ```
>   injectValueは,node.value, node.resultの更新、statusの更新、ログとキュー処理される。つまりapiとしてはstatic nodeの結果をセットする扱い。それを安易に外から使って良い？
>
>   node.valueの更新と、結果をセットするapiは分けたほうがわかりやすいかも。ただ、そうすると、result前提部分は変更が必要
>
>
>  初期状態をundefinedにして、loop時(update)でセットするケースもあるので、安易に変更できなそう。
> ```

| Name in note | Role stated in note | Citation |
|---|---|---|
| `value` / `node.value` | static-node payload copied from graph data; loop-time initial value | `.memo/static_node.md:11`, `.memo/static_node.md:47-48` |
| `result` / `node.result` / `this.result` | set by `injectValue`; checked by `run` | `.memo/static_node.md:25`, `.memo/static_node.md:27`, `.memo/static_node.md:29` |
| `update` / `node.update` | loop-time refresh source combined with prior result | `.memo/static_node.md:12`, `.memo/static_node.md:34`, `.memo/static_node.md:40` |
| `createNode` / `createNodes` | constructor-time (and `initializeGraphAI`) node creation | `.memo/static_node.md:16`, `.memo/static_node.md:37` |
| `initializeGraphAI` | same-as-constructor path reused on loop `ok` | `.memo/static_node.md:18`, `.memo/static_node.md:36` |
| `initializeStaticNodes` | `undefined`-guarded `injectValue`; copies `value` → `result` | `.memo/static_node.md:25`, `.memo/static_node.md:45` |
| `injectValue` | updates `node.value`/`node.result`, status, log, queue | `.memo/static_node.md:25`, `.memo/static_node.md:52` |
| `processLoopIfNecessary` / `updateStaticNodes` | prior-result refresh and loop decision / re-inject | `.memo/static_node.md:34-40` |

**Covers:** `.memo/static_node.md`
