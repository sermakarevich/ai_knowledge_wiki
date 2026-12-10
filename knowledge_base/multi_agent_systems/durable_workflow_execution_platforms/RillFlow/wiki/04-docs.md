> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/samples` tree provides runnable example flow YAMLs plus mock FastAPI executor services that demonstrate how to define and execute RillFlow DAGs.
## Key points
- All flow samples declare `version`, `type: flow`, `workspace`, `dagName`, and a `tasks` list with `category`, `name`, plus `next` chaining (docs/samples/call-api-sample.yaml:9, docs/samples/choice-sample.yaml:53).
- `function`-category tasks call external HTTP executors via `resourceName` with `pattern: task_sync` or `task_async` and wire data with `inputMappings`/`outputMappings` using `target`/`source` pairs (docs/samples/executor/main.py:218, docs/samples/parallel-async-dag.yaml:533).
- Choice/switch branching is shown with `return`-category `conditions` using JsonPath filters and `switch`-category `switches` with `condition`/`break`/`default` (docs/samples/choice-sample.yaml:69, docs/samples/switch-sample.yaml:618).
- Fan-out/fan-in is shown with `category: foreach`, `iterationMapping` (`collection`, `item`), nested `tasks`, and sub-context aggregation via `$.output.sub_context.[*].callback_result` (docs/samples/parallel-async-dag.yaml:520).
- Flow-to-flow reuse is shown by `resourceName: rillflow://rillFlowSample:parallelAsyncTask` with `pattern: flow_sync` (docs/samples/ref-dag.yaml:579).
- The mock executor `docs/samples/executor/main.py` implements ten POST endpoints plus one GET endpoint on port 8000, with sync execution by default and `X-Mode: async` + `X-Callback-Url` dispatch to a `ThreadPoolExecutor` for async work (docs/samples/executor/main.py:197).
- Packaging is Docker-first: per-service `Dockerfile`, `build_image.sh` tags under `weibocom/rill-flow-sample:<service>`, a K8s `Service`+`Deployment` for `sample-executor`, and a compose file wiring the four txt2video services on ports 9000–9003 (docs/samples/executor/Dockerfile:108, docs/samples/txt2video/txt2video-docker-compose.yaml:1073).
---
## Flow sample YAMLs
Core task fields repeated across samples (`call-api-sample.yaml:13`, `http-get-sample.yaml:423`, `kafka-translate.yaml:474`, `txt2img.yaml:658`):

| Field | Example value |
|---|---|
| `version` | `0.0.1` (docs/samples/call-api-sample.yaml:9), `1.0.0` (docs/samples/kafka-translate.yaml:469) |
| `type` | `flow` (docs/samples/call-api-sample.yaml:10) |
| `workspace` | `rillFlowSample` (docs/samples/call-api-sample.yaml:11), `rillFlow` (docs/samples/txt2img.yaml:655) |
| `dagName` | `callApiSample`, `choiceSample`, `httpGetSample`, `httpPostSample`, `parallelAsyncTask`, `subdagTask`, `switchSample`, `kafkaTranslate`, `txt2img`, `digitalHuman` (docs/samples/call-api-sample.yaml:12, docs/samples/ref-dag.yaml:572, docs/samples/txt2video/txt2video.yaml:1119) |
| `category` | `pass`, `function`, `return`, `switch`, `foreach` (docs/samples/parallel-async-dag.yaml:513) |
| `pattern` | `task_sync`, `task_async`, `flow_sync` (docs/samples/ref-dag.yaml:580) |

Sync HTTP call with mappings (docs/samples/call-api-sample.yaml:17):

```yaml
- category: function
  name: callApiNode
  pattern: task_sync
  next: returnNode
  resourceName: http://sample-executor:8000/choice.json
  inputMappings:
    - target: $.input.input_num
      source: $.context.input_num
  outputMappings:
    - target: $.context.sum
      source: $.output.sum
```

GET vs form-POST variants use `requestType: get` with `$.input.query.user` (docs/samples/http-get-sample.yaml:430) and header/body targets `$.input.header.content-type`, `$.input.query.user`, `$.input.body.title` (docs/samples/http-post-sample.yaml:455).

Branching — return-condition style (docs/samples/choice-sample.yaml:68):

```yaml
- category: return
  conditions:
    - "$.input.[?(@.num < 5)]"
  name: choiceOne
```

Switch style with fallthrough control (docs/samples/switch-sample.yaml:618):

```yaml
- category: switch
  name: choice
  switches:
    - next: choiceOnePass
      condition: $.input.[?(@.num >= 5)]
      break: true
    - next: choiceTwoPass
      condition: default
```

Inline transforms use `transform` with `rand(source)` and `seq` helpers (docs/samples/choice-sample.yaml:64, docs/samples/parallel-async-dag.yaml:516):

```yaml
- transform: " return rand(source) + 1;  "
  target: $.context.random_num
  source: $.context.input_num
```

Foreach fan-out with async subtasks and aggregation (docs/samples/parallel-async-dag.yaml:520):

```yaml
- category: foreach
  name: foreachNode
  next: print
  iterationMapping:
    collection: $.input.segments
    item: segment_item
  outputMappings:
    - target: $.context.callback_result_list
      source: $.output.sub_context.[*].callback_result
```

Sub-DAG call plus ChatGPT/external chaining (docs/samples/ref-dag.yaml:577, docs/samples/kafka-translate.yaml:474, docs/samples/txt2img.yaml:685):

```yaml
- category: function
  name: subdag
  resourceName: rillflow://rillFlowSample:parallelAsyncTask
  pattern: flow_sync
```

```yaml
resourceName: chatgpt://
resourceProtocol: chatgpt
parameters: {"apikey":"<OPENAI_API_KEY>"}
```

## Sample executor service
`docs/samples/executor/main.py` (docs/samples/executor/main.py:182) is a FastAPI app (`app = FastAPI()`, `executor = ThreadPoolExecutor(max_workers=8)` at docs/samples/executor/main.py:197) serving `uvicorn main:app --host 0.0.0.0 --port 8000` (docs/samples/executor/main.py:403):

| Method + path | Behavior (chunk lines) |
|---|---|
| `POST /greet.json` | Reads `request.query_params.get("user")`, indexes JSON body by name (docs/samples/executor/main.py:201) |
| `POST /executor.json` | Sync `processor()` via `run_in_executor`, or `executor.submit(async_processor, ...)` when `X-Mode: async` and `X-Callback-Url` are set (docs/samples/executor/main.py:225) |
| `POST /callback.json` | Returns `body_raw["executor_result"] * 10` as `callback_result` (docs/samples/executor/main.py:247) |
| `POST /calculate.json` | Sums `body_raw["callback_result_list"]` into `sum` (docs/samples/executor/main.py:262) |
| `POST /sub_callback.json` | Returns `body_raw["sum"] * 10` as `callback_result` (docs/samples/executor/main.py:279) |
| `POST /choice.json` | Returns `sum(i*i for i in range(body_raw["input_num"]))` as `sum` (docs/samples/executor/main.py:294) |
| `POST /print.json` | Echoes `body_raw["sum"]` as `print_result` (docs/samples/executor/main.py:310) |
| `POST /gpt_output_processor.json` | Joins `choices[].message.content` from `body_raw["result"]` into `result` (docs/samples/executor/main.py:333) |
| `GET /hello.json` | Greets `?user=<name>` (docs/samples/executor/main.py:377) |
| `POST /posts.json` | Echoes `content-type` header, `?user`, and form data (docs/samples/executor/main.py:390) |

Async helper chain (docs/samples/executor/main.py:341):

```python
def processor(request_body: dict, request: Request):
    if len(request_body) == 0:
        raise Exception("request body is empty")
    return {"executor_result": request_body["segment_item"] * 10}
```

Dependencies are pinned in `requirements.txt`: `fastapi==0.100.0`, `Requests==2.31.0`, `uvicorn==0.22.0`, `python-multipart` (docs/samples/executor/requirements.txt:409).

## txt2video pipeline services
The `digitalHuman` flow (docs/samples/txt2video/txt2video.yaml:1116) chains `textGatherer → generateLoop (bark → wav2lip → subtitles) → processor (concatenate)` with `pattern: task_async` throughout and `X-Callback-Url` async callbacks (docs/samples/txt2video/txt2video.yaml:1121):

```yaml
- category: function
  name: textGatherer
  pattern: task_async
  resourceName: http://<textGatherer-executor-host>:9000/scrape
```

Each stage is a separate FastAPI + `ThreadPoolExecutor(max_workers=20)` service posting `callback(callback_url, callback_body)` via `requests.post` (docs/samples/txt2video/bark/main.py:801, docs/samples/txt2video/moviepy/main.py:935, docs/samples/txt2video/wav2lip/main.py:1267):

| Service | Endpoint (port) | Input model → callback field |
|---|---|---|
| textGatherer | `POST /scrape` (:9000), `Item.paragraph_limit = 2` (docs/samples/txt2video/textGatherer/main.py:1005) | Scrapes `https://rill-flow.github.io/en/docs/intro`, returns `text_array` (docs/samples/txt2video/textGatherer/rill_flow.py:1048) |
| bark | `POST /bark/generate` (:9001), `Item.text: str` (docs/samples/txt2video/bark/main.py:761) | `BarkModel` + `AutoProcessor`, `voice_preset = "v2/en_speaker_9"`, writes wav under `$WORK_DIR/<execution_id>/wav/<name>.wav`, returns `audio_path` (docs/samples/txt2video/bark/main.py:779) |
| wav2lip | `POST /wav2lip/generate` (:9002), `Item.audio_path: str` (docs/samples/txt2video/wav2lip/main.py:1239) | Runs `inference.py --checkpoint_path face_detection/detection/sfd/wav2lip_gan.pth --face MonaLisa.jpg`, returns `video_path` (docs/samples/txt2video/wav2lip/main.py:1255) |
| moviepy | `POST /moviepy/subtitles`, `POST /moviepy/concatenate` (:9003) (docs/samples/txt2video/moviepy/main.py:889) | `Subtitles(text, video_path)` → `segment`; `Concatenate(segments: List[str])` → `result_video_path` (docs/samples/txt2video/moviepy/main.py:880) |

## Packaging and deployment files
Base executor image (docs/samples/executor/Dockerfile:108):

```dockerfile
FROM python:3
WORKDIR /data1/executor/src
COPY main.py /data1/executor/src/
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Image tags from `build_image.sh` files: `weibocom/rill-flow-sample:sample-executor` (docs/samples/executor/build_image.sh:129), `:bark` (docs/samples/txt2video/bark/build_image.sh:739), `:processor` (docs/samples/txt2video/moviepy/build_image.sh:859), `:textgatherer` (docs/samples/txt2video/textGatherer/build_image.sh:987), `:wav2lip` (docs/samples/txt2video/wav2lip/build_image.sh:1219). The txt2video Dockerfiles use `continuumio/miniconda3` bases with per-service conda envs (`bark` py3.9, `moviepy` py3.10, `wav2lipEnv` py3.9, `scrapy` py3.10) (docs/samples/txt2video/bark/Dockerfile:721, docs/samples/txt2video/wav2lip/Dockerfile:1195). K8s manifest exposes `sample-executor` as a `NodePort` `Service` on port `8000` plus a `Deployment` with `imagePullPolicy: Always` (docs/samples/executor/deploy-sample-executor.yaml:135). Compose file mounts `/tmp:/tmp` into all four txt2video services and attaches them to external network `<rill-flow-network>` (docs/samples/txt2video/txt2video-docker-compose.yaml:1073). No files in this chunk were noted as truncated.

**Covers:** docs/samples/call-api-sample.yaml, docs/samples/choice-sample.yaml, docs/samples/http-get-sample.yaml, docs/samples/http-post-sample.yaml, docs/samples/kafka-translate.yaml, docs/samples/parallel-async-dag.yaml, docs/samples/ref-dag.yaml, docs/samples/switch-sample.yaml, docs/samples/txt2img.yaml, docs/samples/executor/main.py, docs/samples/executor/Dockerfile, docs/samples/executor/build_image.sh, docs/samples/executor/deploy-sample-executor.yaml, docs/samples/executor/requirements.txt, docs/samples/txt2video/txt2video.yaml, docs/samples/txt2video/txt2video-docker-compose.yaml, docs/samples/txt2video/bark/main.py, docs/samples/txt2video/moviepy/main.py, docs/samples/txt2video/wav2lip/main.py, docs/samples/txt2video/textGatherer/main.py, docs/samples/txt2video/textGatherer/rill_flow.py and their Dockerfiles/build_image.sh/requirements.txt
