[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Patches
**In one sentence:** The `patches` component carries a single vendored patch that fixes transaction handling in the upstream Prisma better-sqlite3 adapter by making rollback actually issue `ROLLBACK` and by switching transaction start to `BEGIN IMMEDIATE` with correct mutex handling.
## Key points
- The component consists of exactly one source file, `patches/@prisma__adapter-better-sqlite3@7.10.0.patch` (77 lines) (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:6).
- The patch rewrites `BetterSQLite3Transaction.rollback()` from a synchronous no-op unlock into an `async rollback()` that conditionally executes `ROLLBACK` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:17-29).
- The new `rollback()` guards the raw `ROLLBACK` with `if (this.client.inTransaction)` and always releases the parent lock in a `finally { this.#unlockParent(); }` block (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:22-28).
- The patch changes transaction start from `this.client.prepare("BEGIN").run()` to `this.client.prepare("BEGIN IMMEDIATE").run()` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:36-41).
- The patch hoists `const release = await this.#mutex.acquire()` above the `try` block so the mutex is acquired before `BEGIN IMMEDIATE` and released via `release()` in the `catch` path before `this.onError(e)` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:36-45).
- The same two hunks are applied identically to both built outputs, `dist/index.js` and `dist/index.mjs`, of the patched package (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:9-46).
- No other files were present in the chunk and no files were noted as truncated; all claims above are grounded only in the single patch file (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:5-6).
---
## Patched package outputs (`dist/index.js`, `dist/index.mjs`)
Both hunks below appear twice in the patch, once per built file — `dist/index.js` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:9-46) and `dist/index.mjs` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:47-84).

### Hunk 1 — `BetterSQLite3Transaction.rollback()`
Old code removed by the patch (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:17-21):
```js
rollback() {
  debug2(`[js::rollback]`);
  this.#unlockParent();
  return Promise.resolve();
}
```
New code added by the patch (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:18-29):
```js
async rollback() {
  debug2(`[js::rollback]`);
  try {
    if (this.client.inTransaction) {
      await this.executeRaw({ sql: "ROLLBACK", args: [], argTypes: [] });
    }
  } finally {
    this.#unlockParent();
  }
}
```
Exact parameter names in the `executeRaw` call are `sql`, `args`, and `argTypes` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:24). The untouched neighbor method in context is `async createSavepoint(name2)` issuing `` `SAVEPOINT ${name2}` `` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:30-31).

### Hunk 2 — `PrismaBetterSqlite3Adapter.startTransaction`
Old code removed by the patch (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:37-44):
```js
try {
  const release = await this.#mutex.acquire();
  this.client.prepare("BEGIN").run();
  return new BetterSQLite3Transaction(this.client, options, this.adapterOptions, release);
} catch (e) {
  this.onError(e);
}
```
New code added by the patch (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:36-45):
```js
const release = await this.#mutex.acquire();
try {
  this.client.prepare("BEGIN IMMEDIATE").run();
  return new BetterSQLite3Transaction(this.client, options, this.adapterOptions, release);
} catch (e) {
  release();
  this.onError(e);
}
```
Exact identifiers are `release`, `options`, `adapterOptions`, `e`, plus debug tag `"[js::startTransaction]"` logged with `options` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:33-41).

| Item | Old value | New value |
|---|---|---|
| `rollback` signature | `rollback()` | `async rollback()` |
| Rollback SQL | none (unlock only) | `ROLLBACK` via `executeRaw({ sql, args, argTypes })`, guarded by `this.client.inTransaction` |
| Lock release in `rollback` | unconditional `this.#unlockParent()` | `this.#unlockParent()` in `finally` |
| Begin statement | `BEGIN` | `BEGIN IMMEDIATE` |
| Mutex `release` acquisition | inside `try` | before `try`; `catch` calls `release()` then `this.onError(e)` |

**Covers:** `patches/@prisma__adapter-better-sqlite3@7.10.0.patch`
