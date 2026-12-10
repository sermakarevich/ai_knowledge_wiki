[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Sdks
**In one sentence:** The `sdks/` component ships the in-repo Node.js (`dify-client`) and PHP (`dify-client.php`) client libraries that wrap Dify app, chat, completion, workflow, knowledge-base, and workspace REST endpoints with typed clients, validation, retry, and SSE streaming.
## Key points
- `sdks/` contains exactly two in-repo SDKs — Node.js and PHP — while Java, Go, and Ruby live in separate repositories (`sdks/README.md:8-21`).
- The Node.js package is named `dify-client` at version `3.1.0`, ESM-only (`"type": "module"`, `"main": "./dist/index.js"`), requiring Node `>=18.0.0` (`sdks/nodejs-client/package.json:208-283`).
- `DifyClient` is the base class all typed clients extend; its constructor accepts `string | DifyClientConfig | HttpClient` plus an optional `baseUrl` (`sdks/nodejs-client/src/client/base.ts:789-798`).
- App endpoints use an app API token while knowledge-base and workspace endpoints use a dataset API token, and chat/completion payloads require a stable `user` identifier (`sdks/nodejs-client/README.md:193-197`).
- Streaming (`response_mode: 'streaming'`) goes through `HttpClient.requestStream` / `requestBinaryStream` and returns an `AsyncIterable` with a `stream.toText()` collector (`sdks/nodejs-client/README.md:146-154`, `sdks/nodejs-client/src/http/sse.ts:4404-4426`).
- The HTTP layer defaults to `https://api.dify.ai/v1` with `timeout 60`, `maxRetries 3`, `retryDelay 1`, sends `Authorization: Bearer <key>` plus `User-Agent: dify-client-node`, and maps 401/429/422/400-upload to typed errors (`sdks/nodejs-client/src/types/common.ts:4852-4857`, `sdks/nodejs-client/src/http/client.test.ts:3242-3265`, `sdks/nodejs-client/src/http/client.ts:3937-3981`).
- The PHP SDK is a single `dify-client.php` file on Guzzle (`guzzlehttp/guzzle ^7.15.2`, PHP `>=7.2`) exposing `DifyClient`, `CompletionClient`, `ChatClient`, `WorkflowClient` (`sdks/php-client/composer.json:5529-5541`, `sdks/php-client/dify-client.php:5548-5565`).
- Truncated in the source chunk and therefore not fully covered here: `src/client/knowledge-base.ts` (cut at `sdks/nodejs-client/src/client/knowledge-base.ts:2496-2497`, 8562 chars omitted), `src/http/client.ts` (cut at `sdks/nodejs-client/src/http/client.ts:4037-4038`, 3591 chars omitted), and `src/http/client.test.ts` (cut at `sdks/nodejs-client/src/http/client.test.ts:3564-3566`, 5554 chars omitted).
---
## Package layout and entrypoint
Verbatim package inventory (`sdks/README.md:8-21`):
```
- [Node.js](nodejs-client/README.md)
- [PHP](php-client/README.md)
- [Java](https://github.com/langgenius/java-client/)
- [Go](https://github.com/langgenius/dify-sdk-go)
- [Ruby](https://github.com/langgenius/ruby-sdk)
```

Node.js package identity (`sdks/nodejs-client/package.json:208-283`):
```json
{
  "name": "dify-client",
  "version": "3.1.0",
  "type": "module",
  "main": "./dist/index.js",
  "types": "./dist/index.d.ts"
}
```
| Field | Value (`sdks/nodejs-client/package.json:208-283`) |
|---|---|
| `name` / `version` | `dify-client` / `3.1.0` |
| `type` / `main` / `types` | `module` / `./dist/index.js` / `./dist/index.d.ts` |
| `engines.node` | `>=18.0.0` |
| `scripts.build` / `test` | `vp pack` / `vp test` |
| `publish:check` / `publish:npm` | `./scripts/publish.sh --dry-run` / `./scripts/publish.sh` |

Public exports (`sdks/nodejs-client/src/index.ts:4684-4786`):
```ts
export const BASE_URL = DEFAULT_BASE_URL
export { DifyClient } from './client/base'
export { ChatClient } from './client/chat'
export { CompletionClient } from './client/completion'
export { WorkflowClient } from './client/workflow'
export { KnowledgeBaseClient } from './client/knowledge-base'
export { WorkspaceClient } from './client/workspace'
```
The `routes` table maps names to method + URL builder, e.g. (`sdks/nodejs-client/src/index.ts:4688-4769`):
```ts
feedback: { method: 'POST', url: (messageId: string) => `/messages/${messageId}/feedbacks` },
application: { method: 'GET', url: () => '/parameters' },
createChatMessage: { method: 'POST', url: () => '/chat-messages' },
runWorkflow: { method: 'POST', url: () => '/workflows/run' },
stopWorkflow: { method: 'POST', url: (taskId: string) => `/workflows/tasks/${taskId}/stop` },
```

Usage shape (`sdks/nodejs-client/README.md:112-132`):
```js
import { DifyClient, ChatClient, CompletionClient, WorkflowClient, KnowledgeBaseClient, WorkspaceClient } from 'dify-client'
const chatClient = new ChatClient(API_KEY)
const completionClient = new CompletionClient(API_KEY)
const workflowClient = new WorkflowClient(API_KEY)
const kbClient = new KnowledgeBaseClient(DATASET_API_KEY)
const workspaceClient = new WorkspaceClient(DATASET_API_KEY)
```

## Base client (`src/client/base.ts`)
Constructor + key rotation (`sdks/nodejs-client/src/client/base.ts:789-808`):
```ts
export class DifyClient {
  protected http: HttpClient
  constructor(config: string | DifyClientConfig | HttpClient, baseUrl?: string) {
    if (config instanceof HttpClient) { this.http = config }
    else { this.http = new HttpClient(toConfig(config, baseUrl)) }
  }
  updateApiKey(apiKey: string): void { ... }
  getHttpClient(): HttpClient { return this.http }
```
Generic passthrough (`sdks/nodejs-client/src/client/base.ts:809-825`):
```ts
sendRequest(method: RequestMethod, endpoint: string, data: HttpRequestBody = null,
  params: QueryParams | null = null, stream = false, headerParams: Record<string,string> = {})
```

| Method | Endpoint (`sdks/nodejs-client/src/client/base.ts:827-1027`) |
|---|---|
| `getRoot()` | `GET /` |
| `getApplicationParameters(user?)` / alias `getParameters(user?)` | `GET /parameters` (+ `?user=`) |
| `getMeta(user?)` | `GET /meta` |
| `getInfo(user?)` / `getSite(user?)` | `GET /info`, `GET /site` |
| `messageFeedback(request \| messageId, rating, user, content?)` | `POST /messages/{messageId}/feedbacks` with `{user, rating, content}` |
| `fileUpload(form, user)` | `POST /files/upload` (appends `user` to FormData, throws `FileUploadError` when not FormData) |
| `filePreview(fileId, user, asAttachment?)` | `GET /files/{fileId}/preview` with `responseType: 'bytes'` |
| `audioToText(form, user)` | `POST /audio-to-text` |
| `textToAudio(request \| text, user, streaming?, voice?)` | `POST /text-to-audio`; streaming path uses `requestBinaryStream`, otherwise `responseType: 'bytes'`; throws `ValidationError('text or message_id is required')` when neither is set |

## Chat client (`src/client/chat.ts`)
Dual overload dispatch on `response_mode` (`sdks/nodejs-client/src/client/chat.ts:1296-1352`):
```ts
createChatMessage(request: ChatMessageRequest): Promise<... | DifyStream<...>>
createChatMessage(inputs: JsonObject, query: string, user: string, stream?: boolean,
  conversationId?: string | null, files?: ChatMessageRequest['files']): Promise<...>
```
Exact request type (`sdks/nodejs-client/src/types/chat.ts:4828-4846`):
```ts
export type ChatMessageRequest = {
  inputs?: JsonObject; query: string; user: string;
  response_mode?: ResponseMode; files?: DifyRequestFile[] | null;
  conversation_id?: string; auto_generate_name?: boolean;
  workflow_id?: string; retriever_from?: 'app' | 'dataset';
}
```

| Method | Endpoint (`sdks/nodejs-client/src/client/chat.ts:1354-1628`) |
|---|---|
| `createChatMessage(...)` | `POST /chat-messages` (`requestStream` when streaming) |
| `stopChatMessage(taskId, user)` / alias `stopMessage` | `POST /chat-messages/{taskId}/stop` |
| `getSuggested(messageId, user)` | `GET /messages/{messageId}/suggested?user=` |
| `getAppFeedbacks(page?, limit?)` | `GET /app/feedbacks` |
| `getConversations(user, lastId?, limit?, sortBy?)` | `GET /conversations` with `{user, last_id, limit, sort_by}`; `ConversationSortBy = 'created_at' \| '-created_at' \| 'updated_at' \| '-updated_at'` |
| `getConversationMessages(user, conversationId, firstId?, limit?)` | `GET /messages` with `{user, conversation_id, first_id, limit}` |
| `renameConversation(conversationId, name, user, autoGenerate?)` (or options `{name?, autoGenerate?}`) | `POST /conversations/{id}/name` with `{user, auto_generate, name?}`; requires `name` unless `autoGenerate` |
| `deleteConversation(conversationId, user)` | `DELETE /conversations/{id}` with `{user}` |
| `getConversationVariables(...)` / `updateConversationVariable(...)` | `GET /conversations/{id}/variables`, `PUT /conversations/{id}/variables/{varId}` |
| `annotationReplyAction('enable'\|'disable', {score_threshold, embedding_provider_name, embedding_model_name})` | `POST /apps/annotation-reply/{action}` |
| `getAnnotationReplyStatus(action, jobId)` | `GET /apps/annotation-reply/{action}/status/{jobId}` |
| `listAnnotations({page?, limit?, keyword?})` / `createAnnotation({question, answer})` / `updateAnnotation(id, ...)` / `deleteAnnotation(id)` | `GET/POST /apps/annotations`, `PUT/DELETE /apps/annotations/{id}` |

## Completion client (`src/client/completion.ts`)
Dispatch mirrors chat (`sdks/nodejs-client/src/client/completion.ts:1737-1784`):
```ts
createCompletionMessage(request: CompletionRequest): Promise<...>
createCompletionMessage(inputs: JsonObject, user: string, stream?: boolean,
  files?: CompletionRequest['files']): Promise<...>
```
Exact type (`sdks/nodejs-client/src/types/completion.ts:4943-4957`):
```ts
export type CompletionRequest = {
  inputs?: JsonObject; response_mode?: ResponseMode; user: string;
  files?: DifyRequestFile[] | null; retriever_from?: 'app' | 'dataset';
}
```
| Method | Endpoint (`sdks/nodejs-client/src/client/completion.ts:1786-1824`) |
|---|---|
| `createCompletionMessage(...)` | `POST /completion-messages` |
| `stopCompletionMessage(taskId, user)` / alias `stop` | `POST /completion-messages/{taskId}/stop` |
| `runWorkflow(inputs, user, stream?)` (deprecated, warns once `CompletionClient.runWorkflow is deprecated. Use WorkflowClient.run instead.`) | `POST /workflows/run` |

## Workflow client (`src/client/workflow.ts`)
```ts
run(request: WorkflowRunRequest): Promise<...>
run(inputs: JsonObject, user: string, stream?: boolean): Promise<...>
runById(workflowId: string, request: WorkflowRunRequest): Promise<...>
```
Exact type (`sdks/nodejs-client/src/types/workflow.ts:5151-5163`):
```ts
export type WorkflowRunRequest = {
  inputs?: JsonObject; user: string;
  response_mode?: ResponseMode; files?: DifyRequestFile[] | null;
}
```
| Method | Endpoint (`sdks/nodejs-client/src/client/workflow.ts:2890-3007`) |
|---|---|
| `run(...)` | `POST /workflows/run` |
| `runById(workflowId, request)` | `POST /workflows/{workflowId}/run` |
| `getRun(workflowRunId)` | `GET /workflows/run/{workflowRunId}` |
| `stop(taskId, user)` | `POST /workflows/tasks/{taskId}/stop` with `{user}` |
| `getLogs({keyword?, status?, createdAtBefore?/startTime?, createdAtAfter?/endTime?, createdByEndUserSessionId?, createdByAccount?, page?, limit?})` | `GET /workflows/logs` with `{keyword, status, created_at__before, created_at__after, created_by_end_user_session_id, created_by_account, page, limit}` |

## Knowledge-base client (`src/client/knowledge-base.ts`)
Covered portion — datasets, tags, documents (`sdks/nodejs-client/src/client/knowledge-base.ts:2153-2426`):
```ts
listDatasets(options?: DatasetListOptions)          // GET /datasets?{page,limit,keyword,include_all,tag_ids}
createDataset(request: DatasetCreateRequest)        // POST /datasets
getDataset(datasetId)                               // GET /datasets/{id}
updateDataset(datasetId, request)                   // PATCH /datasets/{id}
deleteDataset(datasetId)                            // DELETE /datasets/{id}
updateDocumentStatus(datasetId, action, documentIds)// PATCH /datasets/{id}/documents/status/{action} {document_ids}
listTags() / createTag({name}) / updateTag({tag_id,name}) / deleteTag({tag_id})
bindTags({tag_ids, target_id})                      // POST /datasets/tags/binding
unbindTags({tag_id, target_id})                     // POST /datasets/tags/unbinding
createDocumentByText(datasetId, {name, text, ...})  // POST /datasets/{id}/document/create_by_text
updateDocumentByText(datasetId, documentId, ...)    // POST /datasets/{id}/documents/{doc}/update_by_text
createDocumentByFile(datasetId, form)               // POST /datasets/{id}/document/create_by_file
updateDocumentByFile(datasetId, documentId, form)   // POST /datasets/{id}/documents/{doc}/update_by_file
listDocuments(datasetId, {page?,limit?,keyword?,status?}) // GET /datasets/{id}/documents
getDocument(datasetId, documentId, {metadata?: 'all'|'only'|'without'})
```
Test-evidenced remainder (endpoints only, implementation cut off in chunk): segments under `/datasets/{id}/documents/{doc}/segments`, child chunks under `.../segments/{seg}/child_chunks/{child}`, metadata under `/datasets/{id}/metadata`, `hit-testing`, `retrieve`, pipeline under `/datasets/{id}/pipeline/...` and `/datasets/pipeline/file-upload` (`sdks/nodejs-client/src/client/knowledge-base.test.ts:1935-2075`). The implementation file is truncated at chunk line 2496-2497 so parameter validation and exact signatures below `updateSegment` are not covered here.

## Workspace client (`src/client/workspace.ts`)
```ts
export class WorkspaceClient extends DifyClient {
  async getModelsByType(modelType: WorkspaceModelType): Promise<DifyResponse<WorkspaceModelsResponse>> {
    // GET /workspaces/current/models/model-types/${modelType}
```
(`sdks/nodejs-client/src/client/workspace.ts:3045-3055`); `WorkspaceModelType = string` (`sdks/nodejs-client/src/types/workspace.ts:5168-5173`).

## HTTP transport, errors, retry, SSE, validation
Config defaults (`sdks/nodejs-client/src/types/common.ts:4852-4857`):
| Key (`DifyClientConfig`) | Default |
|---|---|
| `baseUrl` | `'https://api.dify.ai/v1'` |
| `timeout` | `60` |
| `maxRetries` | `3` |
| `retryDelay` | `1` |
| `enableLogging` | `false` |

Request shape (`sdks/nodejs-client/src/http/client.ts:3635-3646`):
```ts
export type RequestOptions<TResponseType extends HttpResponseType = 'json'> = {
  method: RequestMethod; path: string; query?: QueryParams;
  data?: HttpRequestBody; headers?: Headers; responseType?: TResponseType;
}
```
Auth/header behavior verified by tests (`sdks/nodejs-client/src/http/client.test.ts:3242-3280`): `authorization: Bearer test`, `content-type: application/json`, `user-agent: dify-client-node`; array query serializes as `tag_ids=a&tag_ids=b&limit=2`. Form-Data paths preserve multipart headers and use `duplex: 'half'`; legacy non-readable form objects are rejected with `FileUploadError` (`sdks/nodejs-client/src/http/client.test.ts:3324-3391`).

Error mapping (`sdks/nodejs-client/src/http/client.ts:3937-4000`): 401 → `AuthenticationError`, 429 → `RateLimitError` (with `retry-after` seconds parsed), 422 → `ValidationError`, 400 on upload-like paths (`upload`, `/files/`, `audio-to-text`, `create_by_file`, `update_by_file`) → `FileUploadError`, else `APIError`; `AbortError`/`TimeoutError` → `TimeoutError`, other throws → `NetworkError`. Error classes (`sdks/nodejs-client/src/errors/dify-error.ts:3103-3128`):
```ts
export type DifyErrorOptions = { statusCode?: number; responseBody?: unknown; requestId?: string; retryAfter?: number; cause?: unknown }
export class DifyError extends Error { statusCode?; responseBody?; requestId?; retryAfter?; }
```
Subclasses: `APIError`, `AuthenticationError`, `RateLimitError`, `ValidationError`, `NetworkError`, `TimeoutError`, `FileUploadError` (`sdks/nodejs-client/src/errors/dify-error.ts:3130-3777`).

Retry (`sdks/nodejs-client/src/http/retry.ts:4163-4198`): `getRetryDelayMs` honors `retryAfterSeconds` else exponential `base * 2^(attempt-1) + jitter`; `shouldRetry` retries only `TimeoutError`/`NetworkError`/`RateLimitError` while `attempt < maxRetries`.

SSE (`sdks/nodejs-client/src/http/sse.ts:4345-4426`): `parseSseStream` joins multi-`data:` lines, skips `:` comments, flushes on blank line; `createSseStream(...).toText()` concatenates `answer`/`text`/`delta` string fields.

Validation caps (`sdks/nodejs-client/src/client/validation.ts:2598-2600`): `MAX_STRING_LENGTH = 10000`, `MAX_LIST_LENGTH = 1000`, `MAX_DICT_LENGTH = 100`; helpers `ensureNonEmptyString`, `ensureOptionalString/Int/Boolean`, `ensureStringArray`, `ensureOptionalStringArray`, `ensureRating('like'|'dislike')`, `validateParams`.

## PHP client (`php-client/dify-client.php`)
Base (`sdks/php-client/dify-client.php:5550-5565`):
```php
public function __construct($api_key, $base_url = null) {
    $this->api_key = $api_key;
    $this->base_url = $base_url ?? 'https://api.dify.ai/v1/';
```
Transport (`sdks/php-client/dify-client.php:5567-5576`): `send_request($method, $endpoint, $data, $params, $stream)` forwards `json`/`query`/`stream` to Guzzle. Method table:
| Class | Method | Endpoint (`sdks/php-client/dify-client.php:5578-5751`) |
|---|---|---|
| `DifyClient` | `message_feedback($message_id, $rating, $user)` | `POST messages/{id}/feedbacks` |
| `DifyClient` | `get_application_parameters($user)` | `GET parameters?user=` |
| `DifyClient` | `file_upload($user, $files)` | `POST files/upload` (multipart via `prepareMultipart`) |
| `DifyClient` | `text_to_audio($text, $user, $streaming)` | `POST text-to-audio` |
| `DifyClient` | `get_meta($user)` | `GET meta?user=` |
| `CompletionClient` | `create_completion_message($inputs, $response_mode, $user, $files)` | `POST completion-messages` |
| `ChatClient` | `create_chat_message($inputs, $query, $user, $response_mode, $conversation_id, $files)` | `POST chat-messages` |
| `ChatClient` | `get_suggestions($message_id, $user)` | `GET messages/{id}/suggested` |
| `ChatClient` | `stop_message($task_id, $user)` | `POST chat-messages/{task}/stop` |
| `ChatClient` | `get_conversations($user, $first_id, $limit, $pinned)` | `GET conversations` |
| `ChatClient` | `get_conversation_messages($user, $conversation_id, $first_id, $limit)` | `GET messages` |
| `ChatClient` | `rename_conversation($conversation_id, $name, $auto_generate, $user)` | `POST conversations/{id}/name` |
| `ChatClient` | `delete_conversation($conversation_id, $user)` | `DELETE conversations/{id}` |
| `ChatClient` | `audio_to_text($audio_file, $user)` | `POST audio-to-text` (multipart) |
| `WorkflowClient` | `run($inputs, $response_mode, $user)` | `POST workflows/run` |
| `WorkflowClient` | `stop($task_id, $user)` | `POST workflows/tasks/{task}/stop` |

Install (`sdks/php-client/README.md:5431-5455`): PHP `7.2+`, `guzzlehttp/guzzle ^7.15.2`, `composer install`, autoload `files: ["dify-client.php"]`.

## Publish script and build
`scripts/publish.sh` is a 6-step flow (`sdks/nodejs-client/scripts/publish.sh:285-568`): 1/6 env check (node, npm, pnpm, `npm whoami`), 2/6 read `package.json` name/version and reject already-published versions, 3/6 `pnpm install`, 4/6 `pnpm test` (skippable via `--skip-tests`), 5/6 `rm -rf dist; pnpm run build` verifying `dist/index.js` + `dist/index.d.ts`, 6/6 `pnpm pack`, reject tarballs still containing `catalog:`, then `pnpm publish` (or dry-run listing tarball contents). Flags: `--dry-run`, `--skip-tests`, `--help`.

**Covers:** `sdks/README.md`, `sdks/nodejs-client/README.md`, `sdks/nodejs-client/package.json`, `sdks/nodejs-client/scripts/publish.sh`, `sdks/nodejs-client/src/index.ts`, `sdks/nodejs-client/src/client/base.ts`, `sdks/nodejs-client/src/client/chat.ts`, `sdks/nodejs-client/src/client/completion.ts`, `sdks/nodejs-client/src/client/workflow.ts`, `sdks/nodejs-client/src/client/workspace.ts`, `sdks/nodejs-client/src/client/validation.ts`, `sdks/nodejs-client/src/http/client.ts` (partially — chunk truncated), `sdks/nodejs-client/src/http/form-data.ts`, `sdks/nodejs-client/src/http/retry.ts`, `sdks/nodejs-client/src/http/sse.ts`, `sdks/nodejs-client/src/errors/dify-error.ts`, `sdks/nodejs-client/src/types/common.ts`, `sdks/nodejs-client/src/types/chat.ts`, `sdks/nodejs-client/src/types/completion.ts`, `sdks/nodejs-client/src/types/workflow.ts`, `sdks/nodejs-client/src/types/workspace.ts`, `sdks/nodejs-client/src/types/annotation.ts`, `sdks/nodejs-client/src/types/knowledge-base.ts`, `sdks/php-client/README.md`, `sdks/php-client/composer.json`, `sdks/php-client/dify-client.php`
