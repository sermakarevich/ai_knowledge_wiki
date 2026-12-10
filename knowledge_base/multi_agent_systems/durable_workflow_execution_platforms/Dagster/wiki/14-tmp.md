> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .tmp
**In one sentence:** The `.tmp/` component is a scratch area whose only captured contents are three identical Buildkite API authentication-error logs.
## Key points
- The captured `.tmp/` component consists of exactly three files: `broken_api_tests_log.txt`, `broken_pyright_log.txt`, and `failed_job_log.txt` (`.tmp/broken_api_tests_log.txt:1-4`, `.tmp/broken_pyright_log.txt:1-4`, `.tmp/failed_job_log.txt:1-4`).
- `.tmp/broken_api_tests_log.txt` is a 4-line JSON document whose `message` reports an authentication failure (`.tmp/broken_api_tests_log.txt:1-4`).
- `.tmp/broken_pyright_log.txt` is a 4-line JSON document whose `message` reports an authentication failure (`.tmp/broken_pyright_log.txt:1-4`).
- `.tmp/failed_job_log.txt` is a 4-line JSON document whose `message` reports an authentication failure (`.tmp/failed_job_log.txt:1-4`).
- All three captured files carry the identical payload `{"message": "Authentication required. Please supply a valid API Access Token: https://buildkite.com/docs/apis/rest-api#authentication"}` (`.tmp/broken_api_tests_log.txt:1-4`, `.tmp/broken_pyright_log.txt:1-4`, `.tmp/failed_job_log.txt:1-4`).
- The payload identifies the failure as a Buildkite REST API authentication error and points to the Buildkite REST API authentication docs URL (`.tmp/broken_api_tests_log.txt:1-4`).
- No executable code, definitions, parameters, or configuration schemas appear in the captured `.tmp/` files; they are ephemeral working files for reference only (`.tmp/broken_api_tests_log.txt:1-4`, `.tmp/broken_pyright_log.txt:1-4`, `.tmp/failed_job_log.txt:1-4`).
---
## File inventory
| File | Lines | Content |
|---|---|---|
| `.tmp/broken_api_tests_log.txt` | 4 | Buildkite auth-error JSON (`.tmp/broken_api_tests_log.txt:1-4`) |
| `.tmp/broken_pyright_log.txt` | 4 | Buildkite auth-error JSON (`.tmp/broken_pyright_log.txt:1-4`) |
| `.tmp/failed_job_log.txt` | 4 | Buildkite auth-error JSON (`.tmp/failed_job_log.txt:1-4`) |

## .tmp/broken_api_tests_log.txt
4-line JSON log reporting a Buildkite API authentication failure (`.tmp/broken_api_tests_log.txt:1-4`):
```
{
  "message": "Authentication required. Please supply a valid API Access Token: https://buildkite.com/docs/apis/rest-api#authentication"
}
```

## .tmp/broken_pyright_log.txt
4-line JSON log reporting a Buildkite API authentication failure (`.tmp/broken_pyright_log.txt:1-4`):
```
{
  "message": "Authentication required. Please supply a valid API Access Token: https://buildkite.com/docs/apis/rest-api#authentication"
}
```

## .tmp/failed_job_log.txt
4-line JSON log reporting a Buildkite API authentication failure (`.tmp/failed_job_log.txt:1-4`):
```
{
  "message": "Authentication required. Please supply a valid API Access Token: https://buildkite.com/docs/apis/rest-api#authentication"
}
```
No truncated files are noted in the chunk; the three files above are the complete evidence for this page.
**Covers:** `.tmp/broken_api_tests_log.txt`, `.tmp/broken_pyright_log.txt`, `.tmp/failed_job_log.txt`
