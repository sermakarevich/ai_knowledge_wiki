[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# flow-let
**In one sentence:** flow-let is a FastAPI reverse-proxy sidecar that sits in front of a custom executor, forwarding Rill Flow HTTP dispatch calls to it in sync mode or via background thread plus callback in async mode.
## Key points
- flow-let is described as a reverse proxy for HTTP microservices and a proxy component on the Rill Flow actuator providing synchronous task agency (`flow-let/fastapi/README.md:2`, `flow-let/fastapi/README.md:6`).
- The proxy listens on port `8002` by default (customizable) and is invoked through the Rill Flow HTTP dispatcher (`flow-let/fastapi/README.md:4`, `flow-let/fastapi/README.md:32`).
- The only configuration is the `upstream_url` environment variable, which is required at startup and names where to forward requests, e.g. `http://127.0.0.1:8080` (`flow-let/fastapi/README.md:40`, `flow-let/fastapi/main.py:11-13`).
- The catch-all route `@app.api_route("/{path:path}", methods=["get", "post"])` reads an optional POST JSON body, the `X-Mode` header (default `"sync"`), and the `X-Callback-Url` header (`flow-let/fastapi/main.py:23-30`).
- In `async` mode with a callback URL present, the request is submitted to a 40-worker `ThreadPoolExecutor` via `async_dispatcher` and an immediate `{"result_type": "SUCCESS"}` is returned; otherwise the request is run synchronously through `dispatcher` on the event loop (`flow-let/fastapi/main.py:16`, `flow-let/fastapi/main.py:33-39`).
- `dispatcher` rebuilds the target as `f"{upstream_url}{uri}"`, forwards method, JSON body, query params, and copied headers with `requests.request`, and returns `resp.json()` (`flow-let/fastapi/main.py:57-68`); `copy_headers` strips `x-mode` and `x-callback-url` via `header_black_list` (`flow-let/fastapi/main.py:17`, `flow-let/fastapi/main.py:82-88`).
- `async_dispatcher` stamps `result_type` (`SUCCESS`/`FAILED`) onto the executor response and POSTs it as JSON to the callback URL with `Content-Type: application/json` (`flow-let/fastapi/main.py:42-55`, `flow-let/fastapi/main.py:70-80`).
- The bundled sample executor is a minimal FastAPI app exposing `POST /execut.json` that echoes the request body plus `"executor_tag": "executor"` and returns `{"result_type": "FAILED", ...}` on error; both images pin `fastapi==0.100.0`, `Requests==2.31.0`, `uvicorn==0.22.0` (`flow-let/executors/fastapi/main.py:14-24`, `flow-let/fastapi/requirements.txt:1-3`).
---
## Sample executor (`flow-let/executors/fastapi/`)
Minimal reference custom executor that the proxy forwards to, listening on port `8000`.

```python
@app.post('/execut.json')
async def executor_api(request: Request):
    body_raw = {}
    try:
        body_raw = await request.json()
        logging.info("header:%s, request body:%s", request.headers.items(), body_raw)
        body_raw["executor_tag"] = "executor"
        return body_raw
    except Exception as e:
        logging.error("executor processing failed. request body:%s", body_raw, e)
        return {"result_type": "FAILED", "error_msg": "Executor processing failed"}
```
(`flow-let/executors/fastapi/main.py:14-24`)

Packaging and runtime:

```dockerfile
WORKDIR /data1/executor/src
COPY main.py /data1/executor/src/
COPY requirements.txt /data1/executor/src/
RUN mkdir -p /data1/executor/logs && pip install -i https://mirrors.aliyun.com/pypi/simple/ -r  /data1/executor/src/requirements.txt
ENV PYTHONPATH='/data1/executor/src/:$PYTHONPATH'
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```
(`flow-let/executors/fastapi/Dockerfile:6-16`)

| Item | Value |
|---|---|
| Build command | `docker buildx build -t weibocom/rill-flow-sample:flow-let-fastapi-executor .` (`flow-let/executors/fastapi/build_image.sh:1`) |
| Listen port | `8000` (`flow-let/executors/fastapi/Dockerfile:16`) |
| Endpoint | `POST /execut.json` (`flow-let/executors/fastapi/main.py:14`) |
| Success shape | echoed body plus `executor_tag: "executor"` (`flow-let/executors/fastapi/main.py:19-20`) |
| Failure shape | `{"result_type": "FAILED", "error_msg": "Executor processing failed"}` (`flow-let/executors/fastapi/main.py:23`) |
| Dependencies | `fastapi==0.100.0`, `Requests==2.31.0`, `uvicorn==0.22.0` (`flow-let/executors/fastapi/requirements.txt:1-3`) |

## Proxy (`flow-let/fastapi/`)
Reverse proxy that exposes the executor to Rill Flow on port `8002` and forwards to `upstream_url`.

Startup guard and shared state:

```python
upstream_url = os.getenv("upstream_url")
if upstream_url is None:
    sys.exit("env: upstream_url is required")

app = FastAPI()
executor = ThreadPoolExecutor(max_workers=40)
header_black_list = ["x-mode", "x-callback-url"]
```
(`flow-let/fastapi/main.py:11-17`)

Sync/async entry point:

```python
@app.api_route("/{path:path}", methods=["get", "post"])
async def executor_proxy(request: Request, path: str = "/"):
    body = None
    if request.method == "POST":
        body = await request.json()

    mode = request.headers.get("X-Mode", default="sync")
    callbackUrl = request.headers.get("X-Callback-Url", default=None)
    logging.info("mode:{}, path:{},callbackUrl:{}, params:{}".format(mode, path, callbackUrl, request.query_params))

    if mode == "async" and callbackUrl is not None:
        executor.submit(async_dispatcher, request, body)
        return {"result_type": "SUCCESS"}
    else:
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(executor, dispatcher, request, body)
        return result
```
(`flow-let/fastapi/main.py:23-39`)

Forwarding, background completion, and callback:

```python
def dispatcher(request: Request, request_body: dict = None):
    uri = request.url.path
    url = f"{upstream_url}{uri}"
    logging.info("url: %s", url)
    try:
        resp = requests.request(request.method, url, json=request_body, headers=copy_headers(request),
                                params=request.query_params)
        return resp.json()
    except Exception as e:
        logging.exception("dispatcher request url is failed. url:{}", url)
        raise e
```
(`flow-let/fastapi/main.py:57-68`)

```python
def async_dispatcher(request: Request, request_body: dict = None):
    result_type = "SUCCESS"
    executor_response = None
    try:
        executor_response = dispatcher(request, request_body)
    except Exception as e:
        executor_response = "executor processor is failed"
        result_type = "FAILED"
        logging.error("executor processor is failed. request body:%s", request_body, e)
        logging.exception("async_dispatcher is failed.", e)
    finally:
        executor_response["result_type"] = result_type
        callback(executor_response, request.headers.get("X-Callback-Url"))
```
(`flow-let/fastapi/main.py:42-55`)

```python
def callback(executor_response, callback_url):
    headers = {"Content-Type": "application/json"}
    try:
        payload = json.dumps(executor_response)
        response = requests.post(callback_url, headers=headers, data=payload)
```
(`flow-let/fastapi/main.py:70-77`)

```python
def copy_headers(request: Request):
    headers = {}
    for key in request.headers.keys():
        if key in header_black_list:
            continue
        headers[key] = request.headers[key]
    return headers
```
(`flow-let/fastapi/main.py:82-88`)

Configuration and deployment:

| Option / Flag | Usage |
|---|---|
| `upstream_url` | where to forward requests i.e. `http://127.0.0.1:8080` (`flow-let/fastapi/README.md:40`) |
| `X-Mode` header | `"sync"` (default) or `"async"`; async requires `X-Callback-Url` (`flow-let/fastapi/main.py:29-33`) |
| `X-Callback-Url` header | callback target for async completion (`flow-let/fastapi/main.py:30`, `flow-let/fastapi/main.py:55`) |
| Proxy listen port | `8002` via `uvicorn.run('main:app', host='0.0.0.0', port=8002, log_level='info')` (`flow-let/fastapi/main.py:92`) |
| Proxy image | `weibocom/rill-flow-let:fastapi` built by `docker buildx build -t weibocom/rill-flow-let:fastapi .` (`flow-let/fastapi/build_image.sh:1`, `flow-let/fastapi/flow-let-sidecar.yaml:29`) |
| Sidecar `upstream_url` value | `'http://localhost:8000'` with `flow-let` on `containerPort: 8002` and `custom-executor` on `containerPort: 8000` (`flow-let/fastapi/flow-let-sidecar.yaml:28-42`) |
| Dependencies | `fastapi==0.100.0`, `Requests==2.31.0`, `uvicorn==0.22.0` (`flow-let/fastapi/requirements.txt:1-3`) |

No truncated files were noted in the chunk; all 10 source files were present in full.

**Covers:** `flow-let/executors/fastapi/`, `flow-let/fastapi/`
