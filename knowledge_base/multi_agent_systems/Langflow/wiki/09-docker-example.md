> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docker_example
**In one sentence:** Sample Docker / Docker Compose deployment that runs Langflow backed by PostgreSQL for local use.
## Key points
- Provides a minimal standalone `Dockerfile` that runs `python -m langflow run --host 0.0.0.0 --port 7860` from `langflowai/langflow:latest` (docker_example/Dockerfile:1-3 [09-docker-example.md:9-11]).
- Documents a 4-step local run: clone repo, `cd langflow/docker_example`, set `LANGFLOW_SUPERUSER_PASSWORD` in `.env`, then `docker compose up` serving `http://localhost:7860/` (docker_example/README.md:12-39 [09-docker-example.md:28-55]).
- Main compose file defines two services, `langflow` and `postgres`, where `langflow` depends on `postgres` and exposes `7860:7860` (docker_example/docker-compose.yml:1-8 [09-docker-example.md:117-124]).
- `langflow` service is configured via `LANGFLOW_DATABASE_URL`, `LANGFLOW_SUPERUSER_PASSWORD` (required from `.env`), and `LANGFLOW_CONFIG_DIR=/app/langflow` with a `langflow-data:/app/langflow` volume (docker_example/docker-compose.yml:9-15 [09-docker-example.md:125-131]).
- `postgres` service pins `postgres:16-trixie` (Debian 13) to avoid silent OS-roll glibc collation mismatch, with `POSTGRES_USER/PASSWORD/DB=langflow` and a `langflow-postgres:/var/lib/postgresql/data` volume (docker_example/docker-compose.yml:17-30 [09-docker-example.md:133-146]).
- Documents a one-time Bookworm-to-Trixie collation fix (`REINDEX DATABASE` + `ALTER DATABASE ... REFRESH COLLATION VERSION`) and a version-pinning switch (`langflowai/langflow:1.0-alpha`) preserved in `pre.Dockerfile` / `pre.docker-compose.yml` (docker_example/README.md:73-95 [09-docker-example.md:89-111]).
---
## Dockerfile
Standalone image wrapper (docker_example/Dockerfile:1-3 [09-docker-example.md:9-11]):
```dockerfile
FROM langflowai/langflow:latest

CMD ["python", "-m", "langflow", "run", "--host", "0.0.0.0", "--port", "7860"]
```
## Setup steps (README)
Prerequisites are `Docker` and `Docker Compose` (docker_example/README.md:5-8 [09-docker-example.md:21-24]). Steps (docker_example/README.md:12-39 [09-docker-example.md:28-55]):
```sh
git clone https://github.com/langflow-ai/langflow.git
cd langflow/docker_example
LANGFLOW_SUPERUSER_PASSWORD=SUPERUSER_PASSWORD
docker compose up
```
Default admin username is `langflow`; replace `SUPERUSER_PASSWORD` with a strong password (docker_example/README.md:25-31 [09-docker-example.md:41-47]). Result is available at `http://localhost:7860/` (docker_example/README.md:39 [09-docker-example.md:55]).
## docker-compose.yml — langflow service
Composes two services, `langflow` and `postgres` (docker_example/README.md:43 [09-docker-example.md:59]). `langflow` uses `langflowai/langflow:latest`, exposes port 7860, and depends on `postgres` (docker_example/README.md:45-47 [09-docker-example.md:61-63]):
```yaml
services:
  langflow:
    image: langflowai/langflow:latest # or another version tag on https://hub.docker.com/r/langflowai/langflow
    pull_policy: always               # set to 'always' when using 'latest' image
    ports:
      - "7860:7860"
    depends_on:
      - postgres
    environment:
      - LANGFLOW_DATABASE_URL=postgresql://langflow:langflow@postgres:5432/langflow
      - LANGFLOW_SUPERUSER_PASSWORD=${LANGFLOW_SUPERUSER_PASSWORD:?set LANGFLOW_SUPERUSER_PASSWORD in .env}
      # This variable defines where the logs, file storage, monitor data and secret keys are stored.
      - LANGFLOW_CONFIG_DIR=/app/langflow
    volumes:
      - langflow-data:/app/langflow
```
| Config | Value / meaning |
|---|---|
| `image` | `langflowai/langflow:latest` (or another tag) (docker_example/docker-compose.yml:3 [09-docker-example.md:119]) |
| `pull_policy` | `always` when using `latest` (docker_example/docker-compose.yml:4 [09-docker-example.md:120]) |
| `ports` | `7860:7860` (docker_example/docker-compose.yml:5-6 [09-docker-example.md:121-122]) |
| `LANGFLOW_DATABASE_URL` | `postgresql://langflow:langflow@postgres:5432/langflow` (docker_example/docker-compose.yml:10 [09-docker-example.md:126]) |
| `LANGFLOW_SUPERUSER_PASSWORD` | `${LANGFLOW_SUPERUSER_PASSWORD:?set LANGFLOW_SUPERUSER_PASSWORD in .env}` — required in `.env` (docker_example/docker-compose.yml:11 [09-docker-example.md:127]) |
| `LANGFLOW_CONFIG_DIR` | `/app/langflow` — logs, file storage, monitor data, secret keys (docker_example/docker-compose.yml:13 [09-docker-example.md:129]) |
| Volume | `langflow-data` mapped to `/app/langflow` (docker_example/docker-compose.yml:15 [09-docker-example.md:131]) |
## docker-compose.yml — postgres service
Uses `postgres:16-trixie` and exposes `5432`, pinned to Debian `trixie` (Debian 13) so the `postgres:16` tag cannot silently roll its OS and produce a glibc collation mismatch on existing volumes (docker_example/README.md:59-61 [09-docker-example.md:75-77]):
```yaml
  postgres:
    # Pinned to a specific Debian base (trixie) so the postgres:16 tag does not
    # silently roll its OS underneath us — that roll causes a glibc collation
    # version mismatch warning on existing volumes. Matches the langflow image
    # base. See https://github.com/langflow-ai/langflow/issues/9608
    image: postgres:16-trixie
    environment:
      POSTGRES_USER: langflow
      POSTGRES_PASSWORD: langflow
      POSTGRES_DB: langflow
    ports:
      - "5432:5432"
    volumes:
      - langflow-postgres:/var/lib/postgresql/data
volumes:
  langflow-postgres:
  langflow-data:
```
| Config | Value |
|---|---|
| `image` | `postgres:16-trixie` (docker_example/docker-compose.yml:22 [09-docker-example.md:138]) |
| `POSTGRES_USER` | `langflow` (docker_example/docker-compose.yml:24 [09-docker-example.md:140]) |
| `POSTGRES_PASSWORD` | `langflow` (docker_example/docker-compose.yml:25 [09-docker-example.md:141]) |
| `POSTGRES_DB` | `langflow` (docker_example/docker-compose.yml:26 [09-docker-example.md:142]) |
| Volume | `langflow-postgres` mapped to `/var/lib/postgresql/data` (docker_example/docker-compose.yml:30 [09-docker-example.md:146]) |
### Collation upgrade from bookworm-initialized volume
Earlier example used `postgres:16` on Bookworm (glibc 2.36); pinned image now uses Trixie (glibc 2.41), logging a one-time warning on first start against a Bookworm-initialized volume (docker_example/README.md:73-79 [09-docker-example.md:89-96]):
```
WARNING: database "langflow" has a collation version mismatch
DETAIL: The database was created using collation version 2.36, but the operating system provides version 2.41.
```
One-off fix, fresh installs unaffected (docker_example/README.md:82-91 [09-docker-example.md:98-107]):
```sh
docker compose exec postgres \
  psql -U langflow -d langflow \
  -c "REINDEX DATABASE langflow;" \
  -c "ALTER DATABASE langflow REFRESH COLLATION VERSION;"
```
## Version switch and pre-release files
To use a specific version, change the `image` field under `langflow`, e.g. `langflowai/langflow:latest` to `langflowai/langflow:1.0-alpha` (docker_example/README.md:93-95 [09-docker-example.md:109-111]). `pre.Dockerfile` pins that example (docker_example/pre.Dockerfile:1-3 [09-docker-example.md:156-158]):
```dockerfile
FROM langflowai/langflow:1.0-alpha

CMD ["python", "-m", "langflow", "run", "--host", "0.0.0.0", "--port", "7860"]
```
`pre.docker-compose.yml` mirrors the main compose but with `version: "3.8"`, `image: langflowai/langflow:1.0-alpha`, no `pull_policy`, no `LANGFLOW_SUPERUSER_PASSWORD`, and `LANGFLOW_CONFIG_DIR=app/langflow` (docker_example/pre.docker-compose.yml:1-13 [09-docker-example.md:164-176]):
```yaml
version: "3.8"

services:
  langflow:
    image: langflowai/langflow:1.0-alpha
    ports:
      - "7860:7860"
    depends_on:
      - postgres
    environment:
      - LANGFLOW_DATABASE_URL=postgresql://langflow:langflow@postgres:5432/langflow
      # This variable defines where the logs, file storage, monitor data and secret keys are stored.
      - LANGFLOW_CONFIG_DIR=app/langflow
```
No files were noted as truncated in the chunk; all 5 source files are fully shown.
**Covers:** docker_example/Dockerfile, docker_example/README.md, docker_example/docker-compose.yml, docker_example/pre.Dockerfile, docker_example/pre.docker-compose.yml
