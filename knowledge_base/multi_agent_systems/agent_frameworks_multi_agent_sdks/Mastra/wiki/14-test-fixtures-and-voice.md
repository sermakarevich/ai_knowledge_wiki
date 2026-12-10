[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Test Fixtures and Voice
**In one sentence:** This component pairs a canonical workflow-builder fixture (`definitions.json`) with the `voice/*` provider monorepo — one `MastraVoice` subclass per TTS/STT or realtime vendor plus shared build/lint/test scaffolding.
## Key points
- `test-fixtures/workflow-builder-canonical/definitions.json:17` defines 10 canonical `{name,input,expected}` cases (`agent`, `tool`, `mapping`, `workflow`, `parallel`, `foreach`, `sleep`, `sleep-until`, `conditional`, `loop`) pinning workflow-builder normalization, e.g. `mapConfig` object → JSON string.
- `voice/aws-nova-sonic/src/index.ts:1040` implements `NovaSonicVoice extends MastraVoice` over `InvokeModelWithBidirectionalStreamCommand` with `connect()` / `send()` / `listen()` / `speak()` and `speaking` / `writing` (`SPECULATIVE`|`FINAL`) / `toolCall` / `vad` / `interrupt` events.
- `voice/aws-nova-sonic/src/types.ts:1356` restricts `NovaSonicRegion` to `'us-east-1' | 'us-west-2' | 'ap-northeast-1'` and `voice/aws-nova-sonic/src/index.ts:1174` throws `NovaSonicError(REGION_INVALID)` otherwise; `getSpeakers()` returns 18 entries with `voiceId/name/language/locale/gender/polyglot`.
- `voice/azure/src/index.ts:2744` implements `AzureVoice extends MastraVoice` with split `speechModel` / `listeningModel` configs over `microsoft-cognitiveservices-speech-sdk`, `speak()` via `speakTextAsync` with 5s timeout and `listen()` via `recognizeOnceAsync` in 4096-byte chunks.
- `voice/cloudflare/src/index.ts:32` implements listen-only `CloudflareVoice extends MastraVoice` on Whisper (`@cf/openai/whisper-large-v3-turbo` default) via Workers AI `binding.run()` or `client.ai.run()`, while `speak()` / `getSpeakers()` throw `not yet implemented`.
- `voice/openai-realtime-api/src/index.ts:29` and `voice/xai-realtime-api/src/index.ts:1` and `voice/inworld/src/realtime/index.ts:1` and `voice/google-gemini-live-api/src/index.ts:8359` implement WebSocket realtime voices (`wss://api.openai.com/v1/realtime`, `wss://api.x.ai/v1/realtime`, `wss://api.inworld.ai/api/v1/realtime/session`) with `DEFAULT_VOICE`/`DEFAULT_MODEL`/`DEFAULT_TURN_DETECTION` constants and per-response `PassThrough` speaker streams.
- Every provider repeats the same scaffold — `package.json:521` (`build: tsdown`, `test: vitest run`), `tsdown.config.ts:1808` (`entry: ['src/index.ts']`, `format: ['esm','cjs']`, `alwaysBundle: ['@internal/voice']`), `vitest.config.ts:1831` (excludes `*.e2e.test.ts`), `eslint.config.js:2464` (forbids `@mastra/core` imports, forces `@internal/voice`) — cited at `voice/aws-nova-sonic/*` and mirrored in `voice/azure`, `voice/cloudflare`, `voice/deepgram`, `voice/elevenlabs`, `voice/google`, `voice/openai`, and others.
---
## Test fixtures: workflow-builder-canonical
Canonical input→expected pairs for workflow-builder step normalization (`test-fixtures/workflow-builder-canonical/definitions.json:10`):

```json
{ "type": "agent", "id": "answer", "agentId": "support-agent", "outputSchema": {}, "options": { "retries": 1 } }
{ "type": "tool", "id": "lookup", "toolId": "lookup-customer" }
{ "type": "mapping", "id": "shape", "mapConfig": { "result": { "value": 4 } } }
{ "type": "workflow", "id": "greeting-workflow", "workflowId": "greeting-workflow" }
```

| `name` | `input.graph` shape | `expected` normalization |
|---|---|---|
| `agent` (`definitions.json:17`) | agent step with `options.retries: 1` | identity |
| `tool` (`definitions.json:35`) | tool step `lookup-customer` | identity |
| `mapping` (`definitions.json:50`) | `mapConfig: {"result":{"value":4}}` object | stringified to `'{"result":{"value":4}}'` |
| `workflow` (`definitions.json:65`) | nested `workflowId: greeting-workflow` | identity |
| `parallel` (`definitions.json:83`) | `steps: [tool, workflow]` | identity |
| `foreach` (`definitions.json:114`) | `step: workflow` + `opts.concurrency: 2` | identity |
| `sleep` (`definitions.json:138`) | `{type:sleep, duration:100}` | identity |
| `sleepUntil` (`definitions.json:153`) | `{type:sleepUntil, date:"2030-01-01T00:00:00.000Z"}` | identity |
| `conditional` (`definitions.json:171`) | `steps` + `predicates:[{op:truthy, value:{path:"inputData.enabled"}}]` | identity |
| `loop` (`definitions.json:200`) | `loopType:dountil` + `predicate:{op:truthy, value:{path:"inputData.done"}}` | identity |

Only `mapping` transforms; all others assert pass-through (`definitions.json:24`, `:41`, `:71`, `:98`, `:126`, `:144`, `:159`, `:183`, `:213`).

## Voice monorepo scaffold (all providers)
Each `voice/<provider>/` repeats (`voice/aws-nova-sonic/package.json:498`, `voice/azure/package.json:2492`, `voice/cloudflare/package.json:3458`, `voice/deepgram/package.json:3934`):

| File | Purpose / verbatim |
|---|---|
| `package.json` | `name: @mastra/voice-<provider>`, `main: dist/index.js`, `scripts.build: "tsdown --silent --config tsdown.config.ts"`, `scripts.test: "vitest run"`, `engines.node: ">=22.13.0"` |
| `tsdown.config.ts` | `entry: ['src/index.ts']`, `format: ['esm','cjs']`, `deps.alwaysBundle: ['@internal/voice']`, `onSuccess: generateTypes(cwd, new Set(['@internal/voice']))` (`voice/aws-nova-sonic/tsdown.config.ts:1808`) |
| `vitest.config.ts` | `include: ['src/**/*.test.ts']`, `exclude: ['**/node_modules/**','**/dist/**']` (`voice/aws-nova-sonic/vitest.config.ts:1831`); nova-sonic additionally excludes `src/**/*.e2e.test.ts` and adds `vitest.e2e.config.ts:1850` (`include: ['src/**/*.e2e.test.ts']`, `testTimeout: 30_000`) gated by `RUN_AWS_NOVA_SONIC_E2E=1` (`voice/aws-nova-sonic/src/index.e2e.test.ts:585`) |
| `eslint.config.js` | bans `group: ['@mastra/core','@mastra/core/*']` with message `'Voice packages must import shared voice/core primitives from @internal/voice or @internal/core, not @mastra/core.'` (`voice/aws-nova-sonic/eslint.config.js:464`, `voice/azure/eslint.config.js:2446`) |
| `lint-staged.config.js` | `'*.{ts,tsx}': ['oxlint --fix --deny-warnings','eslint --fix --max-warnings=0','oxfmt --no-error-on-unmatched-pattern']` (`voice/aws-nova-sonic/lint-staged.config.js:481`) |
| `README.md` | `npm install @mastra/voice-<provider>` + `new <X>Voice({...})` → `speak()` / `listen()` / `getSpeakers()` (`voice/aws-nova-sonic/README.md:390`, `voice/azure/README.md:1955`, `voice/cloudflare/README.md:3371`) |
| `CHANGELOG.md` | per-provider version history; all truncated in chunk (see Truncation note) |

All `src/index.ts` import `MastraVoice` from `@internal/voice`, never `@mastra/core` (`voice/aws-nova-sonic/src/index.ts:1016`, `voice/azure/src/index.ts:2732`, `voice/cloudflare/src/index.ts:3564`, `voice/deepgram/src/index.ts:4142`, `voice/elevenlabs/src/index.ts:4988`, `voice/openai/src/index.ts:16477`).

## AWS Nova Sonic (bidirectional realtime reference)
`NovaSonicVoice extends MastraVoice<ConfigType, NovaSonicVoiceOptions, NovaSonicVoiceOptions, ToolsInput, NovaSonicEventMap>` (`voice/aws-nova-sonic/src/index.ts:1087`):

```typescript
const DEFAULT_MODEL = 'amazon.nova-2-sonic-v1:0';            // voice/aws-nova-sonic/src/index.ts:1040
const DEFAULT_REGION: NovaSonicRegion = 'us-east-1';         // voice/aws-nova-sonic/src/index.ts:1041
constructor(config: VoiceConfig<ConfigType> | ConfigType = {}) // voice/aws-nova-sonic/src/index.ts:1144
async connect({ requestContext }: { requestContext?: RequestContext } = {}): Promise<void> // :1289
async getSpeakers(): Promise<Array<{voiceId; name; language; locale; gender; polyglot}>>   // :1192
```

Config (`voice/aws-nova-sonic/src/types.ts:1443`):

| Parameter | Type / default |
|---|---|
| `region` | `NovaSonicRegion` (`us-east-1`\|`us-west-2`\|`ap-northeast-1`), default `us-east-1`; invalid throws `REGION_INVALID` (`src/index.ts:1174`) |
| `model` | `string`, default `amazon.nova-2-sonic-v1:0` |
| `credentials` | `AwsCredentialIdentity`, else `defaultProvider()` chain (`src/utils/auth.ts:1703`: env → shared file → IAM → ECS) |
| `speaker` | `string \| NovaSonicVoiceConfigDetails`, default `'matthew'` (`src/index.ts:1157`) |
| `languageCode` | `NovaSonicLanguageCode` (`en-US,en-GB,en-IN,en-AU,fr-FR,it-IT,de-DE,es-ES,pt-BR,hi-IN`) |
| `sessionConfig.inferenceConfiguration` | `{maxTokens,topP,temperature,topK,stopSequences}`; default `{maxTokens:4096,topP:0.9,temperature:0.7}` (`src/index.test.ts:873`) |
| `sessionConfig.turnDetectionConfiguration` | `{endpointingSensitivity: 'HIGH'\|'MEDIUM'\|'LOW'}` (`src/types.ts:1432`); `turnTaking` must stay `undefined` (`src/index.test.ts:957`) |
| `debug` | `boolean` |

Events (`src/types.ts:1478`): `speaker: NodeJS.ReadableStream`, `speaking: {audio?; audioData?: Int16Array; sampleRate?}`, `writing: {text; role:'assistant'\|'user'; generationStage?:'SPECULATIVE'\|'FINAL'}`, `toolCall: {name; args; id}`, `vad: {type:'start'\|'end'}`, `interrupt: {type:'user'\|'model'}`, `usage: {inputTokens; outputTokens; totalTokens}`, `turnComplete`. Errors via `NovaSonicError extends Error {code; details?; timestamp}` with `toEventData()` (`src/utils/errors.ts:1746`) and 18-code enum `connection_failed…unknown_error` (`src/types.ts:1669`). Usage quirk: `agent.voice.on('speaker', audioStream => { audioStream.pipe(yourAudioOutput); })` and `await agent.voice.send(microphoneStream)` (`README.md:423`, `:435`).

## Azure (split TTS/STT)
`AzureVoice extends MastraVoice` with `speechConfig?/listeningConfig?/speechSynthesizer?/speechRecognizer?: Azure.*` (`voice/azure/src/index.ts:2745`):

```typescript
constructor({ speechModel, listeningModel, speaker }: { speechModel?: AzureVoiceConfig; listeningModel?: AzureVoiceConfig; speaker?: VoiceId } = {})
// AzureVoiceConfig: { apiKey?; region?; voiceName?; language? }  (voice/azure/src/index.ts:2737)
this.speechConfig.speechSynthesisVoiceName = speechModel.voiceName || speaker || 'en-US-AriaNeural'; // :2791
async speak(input: string | NodeJS.ReadableStream, options?: { speaker?: string; [key:string]: any }): Promise<NodeJS.ReadableStream> // :2833
async listen(audioStream: NodeJS.ReadableStream): Promise<string>  // :2913
async getListener() { return { enabled: true }; }                   // :2903
```

Behavior: `apiKey`/`region` fall back to `AZURE_API_KEY`/`AZURE_REGION`, else `throw new Error('No Azure API key provided…')` / `('No region provided…')` (`:2787`); `speak` rejects empty input (`'Input text is empty'` `:2858`), races `speakTextAsync` against a 5000ms timeout (`:2869`), returns `Readable.from([Buffer.from(result.audioData)])` (`:2891`); `listen` accumulates WAV, writes 4096-byte chunks to `AudioInputStream.createPushStream()`, resolves `recognizeOnceAsync` only on `ResultReason.RecognizedSpeech` (`:2924`); `getSpeakers()` maps static `AZURE_VOICES` (200+ `…Neural` IDs in `src/voices.ts:2968`) to `{voiceId, language: voice.split('-')[0], region: voice.split('-')[1]}` (`:2816`); `architecture-llm.md:2055` documents the same four private fields and constructor flow.

## Listen-oriented and simple TTS/STT providers
- **Cloudflare** (`voice/cloudflare/src/index.ts:3564`): `CloudflareVoice extends MastraVoice`, ctor `{listeningModel?: CloudflareListenOptions; binding?: Ai}`, `CloudflareListenOptions {apiKey?; model?: '@cf/openai/whisper-tiny-en'|'@cf/openai/whisper'|'@cf/openai/whisper-large-v3-turbo'; account_id?}`, default `{model:'@cf/openai/whisper-large-v3-turbo', apiKey: process.env.CLOUDFLARE_AI_API_KEY, account_id: process.env.CLOUDFLARE_ACCOUNT_ID!}`; `listen()` base64-encodes the stream then `binding.run(model,{audio})` or `client.ai.run(model,{audio,account_id})` returning `response.text`; `speak()`/`getSpeakers()` throw `not yet implemented`; missing `CLOUDFLARE_AI_API_KEY` without binding throws.
- **Deepgram** (`voice/deepgram/src/index.ts:4142`): `DeepgramVoice extends MastraVoice`, defaults `speechModel.name:'aura'` / `listeningModel.name:'nova'` / `apiKey: process.env.DEEPGRAM_API_KEY`, `storedSpeaker:'asteria-en'`; `speak()` builds `modelName` as `speakerId.startsWith(baseModel+'-') ? speakerId : baseModel+'-'+speakerId`, calls `speechClient.speak.request({text},{model:modelName,…rest})`, bridges Web `getStream()` reader into `PassThrough`; `getSpeakers()` maps `DEEPGRAM_VOICES` (`src/voices.ts:4402`) to `{voiceId}`.
- **ElevenLabs** (`voice/elevenlabs/src/index.ts:4988`): `ElevenLabsVoice extends MastraVoice`, models `ElevenLabsModel = 'eleven_multilingual_v2'|'eleven_flash_v2_5'|'eleven_flash_v2'|'eleven_multilingual_sts_v2'|'eleven_english_sts_v2'|'scribe_v1'`, defaults `speech:'eleven_multilingual_v2'` / `listening:'scribe_v1'` / `speaker:'9BWtsMINqrJLrRacOk9x'` (Aria); requires `ELEVENLABS_API_KEY` else throws; `getSpeakers()` calls `client.voices.getAll()` → `{voiceId:voice_id, name, language: labels?.language||'en', gender: labels?.gender||'neutral'}`; `speak(input, {speaker?, outputFormat?})`.
- **Google Cloud** (`voice/google/src/index.ts:6398`): `GoogleModelConfig {apiKey?; keyFilename?; credentials?: {client_email?; private_key?}}`, `GoogleVoiceConfig {speechModel?; listeningModel?; speaker?; vertexAI?; project?; location?}` with `resolveAuthConfig`/`buildAuthOptions` preferring `GOOGLE_CLOUD_PROJECT`/`GOOGLE_CLOUD_LOCATION` in Vertex mode; uses `SpeechClient` + `TextToSpeechClient`.
- **OpenAI** (`voice/openai/src/index.ts:16477`): `OpenAIVoiceId = 'alloy'|'echo'|'fable'|'onyx'|'nova'|'shimmer'|'ash'|'coral'|'sage'`, `OpenAIModel = 'tts-1'|'tts-1-hd'|'whisper-1'`; defaults `speech:'tts-1'` / `listening:'whisper-1'` / `speaker:'alloy'`, `apiKey: process.env.OPENAI_API_KEY`; `getSpeakers()` returns the 9 static `{voiceId}` entries; `speak(input, {speaker?, speed?})`.
- **Others present with identical `speak`/`listen`/`getSpeakers` shape** (headers only, bodies truncated in chunk): `voice/gladia/src/index.ts:5546` (124 lines), `voice/mistral/src/index.ts:14213` (204 lines), `voice/modelslab/src/index.ts:14861` (240 lines), `voice/murf/src/index.ts:15550` (201 lines, + `src/voices.ts:15755` 147 lines), `voice/playai/src/index.ts:19233` (263 lines), `voice/sarvam/src/index.ts:20110` (224 lines, + `src/voices.ts:20338` 96 lines), `voice/speechify/src/index.ts:20952` (131 lines, + `src/voices.ts:21209` 729 lines).

## Realtime WebSocket providers (OpenAI / xAI / Inworld / Gemini Live)
Shared pattern: `extends MastraVoice`, `EventEmitter` + `PassThrough` speaker streams keyed by response id, `DEFAULT_URL`/`DEFAULT_VOICE`/`DEFAULT_MODEL`/`DEFAULT_TURN_DETECTION`, `transformTools`/`isReadableStream` utils:

| Provider | Defaults (verbatim) | Notes |
|---|---|---|
| `voice/openai-realtime-api/src/index.ts:17862` | `DEFAULT_VOICE='alloy'`; `DEFAULT_TRANSCRIBER='whisper-1'`; `DEFAULT_URL='wss://api.openai.com/v1/realtime'`; `DEFAULT_MODEL='gpt-4o-mini-realtime-preview-2024-12-17'`; `VOICES=['alloy','ash','ballad','coral','echo','sage','shimmer','verse']` | `EventMap {transcribing, writing, speaking, speaker:StreamWithId, error}`; `utils.ts:18652` (`isReadableStream`, `transformTools`) |
| `voice/xai-realtime-api/src/index.ts:22892` | `DEFAULT_URL='wss://api.x.ai/v1/realtime'`; `DEFAULT_MODEL='grok-voice-think-fast-1.0'`; `DEFAULT_VOICE='eve'`; `DEFAULT_TURN_DETECTION={type:'server_vad'}`; `DEFAULT_AUDIO={input:{format:{type:'audio/pcm',rate:24000}},output:{…}}`; `XAI_SPEAKERS=[eve,ara,rex,sal,leo…]` with `{voiceId,name,gender,description}` | `XAIRealtimeEventMap`/`XAISessionConfig`/`XAIClientEvent`/`XAIServerEvent` in `src/types.ts:23301`; utils `int16ArrayToBase64, readableToBase64, transformTools` (`src/utils.ts:23587`) |
| `voice/inworld/src/realtime/index.ts:12795` | `DEFAULT_VOICE='Sarah'`; `DEFAULT_URL='wss://api.inworld.ai/api/v1/realtime/session'`; `DEFAULT_MODEL='inworld/models/gemma-4-26b-a4b-it'`; `DEFAULT_TURN_DETECTION={type:'semantic_vad',eagerness:'medium',create_response:true,interrupt_response:true}`; `DEFAULT_TRANSCRIPTION={model:'inworld/inworld-stt-1'}`; `DEFAULT_CONNECT_TIMEOUT_MS=15_000`; `VOICES=[Dennis,Hades,Wendy,Edward,Olivia,Sarah,Timothy,Priya,Ronald,Deborah]` | Non-realtime `InworldVoice` in `src/index.ts:11931` (365 lines) + `realtime/types.ts:13125` (`InworldSessionConfig`, `InworldVoiceEventMap`); `apiKey` falls back to `INWORLD_API_KEY` |
| `voice/google-gemini-live-api/src/index.ts:8359` | Manager split: `managers/AudioStreamManager.ts:8692` (836 lines), `AuthManager.ts:9085`, `ConnectionManager.ts:9267`, `ContextManager.ts:9445`, `EventManager.ts:9631`, `SessionManager.ts:9844` re-exported by `managers/index.ts:10070` | `src/types.ts:10733` (425 lines); `architecture-llm.md:7167` documents managers/message-flow/tool-integration |

## Truncation note (do not infer beyond chunk)
The chunk truncates these files after the shown prefix, so contents beyond the excerpt are not grounded here: `voice/aws-nova-sonic/CHANGELOG.md`, `voice/aws-nova-sonic/src/index.test.ts` (857 lines), `voice/aws-nova-sonic/src/index.ts` (2026 lines), `voice/azure/CHANGELOG.md`, `voice/azure/architecture-llm.md`, `voice/cloudflare/CHANGELOG.md`, `voice/deepgram/CHANGELOG.md`, `voice/elevenlabs/CHANGELOG.md`, `voice/gladia/CHANGELOG.md`, `voice/google/CHANGELOG.md`, `voice/google/src/index.test.ts`, `voice/google/src/index.ts` (484 lines), `voice/google-gemini-live-api/CHANGELOG.md`, `voice/google-gemini-live-api/architecture-llm.md`, `voice/google-gemini-live-api/src/index.test.ts` (2092 lines), `voice/google-gemini-live-api/src/index.ts` (2366 lines), `voice/google-gemini-live-api/src/managers/AudioStreamManager.ts`, `voice/google-gemini-live-api/src/types.ts`, `voice/inworld/CHANGELOG.md`, `voice/inworld/src/index.test.ts`, `voice/inworld/src/realtime/index.test.ts`, `voice/inworld/src/realtime/index.ts` (1105 lines), `voice/inworld/src/realtime/types.ts`, `voice/murf/CHANGELOG.md`, `voice/openai/CHANGELOG.md`, `voice/openai-realtime-api/CHANGELOG.md`, `voice/openai-realtime-api/src/index.test.ts`, `voice/openai-realtime-api/src/index.ts` (874 lines), `voice/playai/CHANGELOG.md`, `voice/sarvam/CHANGELOG.md`, `voice/speechify/CHANGELOG.md`, `voice/xai-realtime-api/CHANGELOG.md`, `voice/xai-realtime-api/src/index.test.ts` (966 lines), `voice/xai-realtime-api/src/index.ts` (1011 lines), `voice/xai-realtime-api/src/types.ts` (170 lines).

**Covers:** `test-fixtures/workflow-builder-canonical/definitions.json`, `voice/aws-nova-sonic/`, `voice/azure/`, `voice/cloudflare/`, `voice/deepgram/`, `voice/elevenlabs/`, `voice/gladia/`, `voice/google/`, `voice/google-gemini-live-api/`, `voice/inworld/`, `voice/mistral/`, `voice/modelslab/`, `voice/murf/`, `voice/openai/`, `voice/openai-realtime-api/`, `voice/playai/`, `voice/sarvam/`, `voice/speechify/`, `voice/xai-realtime-api/`, `voice/oxlint.config.ts`
