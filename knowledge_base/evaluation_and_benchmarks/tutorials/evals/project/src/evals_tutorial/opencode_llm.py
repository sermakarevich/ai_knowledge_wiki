"""Chapter-agnostic LLM backend that uses the opencode subscription.

Why this exists: the tutorial's default backend is Ollama on the `rtx` GPU box
(`evals_tutorial.llm`, reachable only through an SSH tunnel). That backend is
unavailable outside the local network, and the Zen HTTP API
(`https://opencode.ai/zen/v1` with `OPENCODE_API_KEY`) rejects direct calls:
free-tier models answer "only usable from within OpenCode" and paid models
need topped-up API funds.

The `opencode run` CLI authenticates as an OpenCode client (same key, stored by
`opencode auth login` in `~/.local/share/opencode/auth.json`), so the **free**
models (e.g. `opencode/muse-spark-1.3-contributor-free`) work through the CLI
with zero extra spend. This module shells out to that CLI and adds the same
disk-cache contract as `llm.py` so notebook / script re-runs are free.

Usage:
    from evals_tutorial.opencode_llm import OpencodeRunner
    llm = OpencodeRunner()  # model from OPENCODE_MODEL or the default free model
    print(llm.chat([{"role": "system", ...}, {"role": "user", ...}]))

Set `OPENCODE_MODEL` in `.env` to override the default model.
`LIVE=0` (or missing `opencode` binary) makes `chat()` raise `OpencodeError`
so callers can fall back to committed traces.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

from evals_tutorial.config import settings

DEFAULT_MODEL = os.environ.get(
    "OPENCODE_MODEL", "opencode/muse-spark-1.3-contributor-free"
)

usage_log: dict[str, int] = {"hits": 0, "misses": 0}


class OpencodeError(RuntimeError):
    pass


def _canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _cache_key(model: str, options: dict, payload_input) -> str:
    blob = _canonical_json({"endpoint": "opencode-run", "model": model, "options": options, "input": payload_input})
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _prompt_from_messages(messages: list[dict]) -> str:
    """Flatten OpenAI-style messages into one prompt (opencode run is single-prompt)."""
    parts = []
    for m in messages:
        role = (m.get("role") or "user").upper()
        parts.append(f"{role}:\n{m.get('content', '')}")
    return "\n\n".join(parts)


def _extract_text(stdout: str) -> str:
    """Collect `text` parts from `opencode run --format json` line stream."""
    out: list[str] = []
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            evt = json.loads(line)
        except json.JSONDecodeError:
            continue
        if evt.get("type") == "error":
            raise OpencodeError(str(evt.get("error",evt))[:500])
        part = (evt.get("part") or {})
        if evt.get("type") == "text" and isinstance(part.get("text"), str):
            out.append(part["text"])
    text = "".join(out).strip()
    if not text:  # fall back: last non-JSON line (plain-text format)
        tails = [l for l in stdout.splitlines() if l.strip() and not l.strip().startswith("{")]
        text = "\n".join(tails).strip()
    if not text:
        raise OpencodeError(f"opencode run produced no text: {stdout[:300]}")
    return text


class OpencodeRunner:
    """Cached chat client backed by `opencode run` (subscription, no Ollama)."""

    def __init__(
        self,
        model: str | None = None,
        cache_dir: str | Path | None = None,
        timeout_s: int = 180,
    ):
        self.model = model or DEFAULT_MODEL
        self.cache_dir = settings.path(cache_dir or "data/cache_opencode")
        self.timeout_s = timeout_s

    def _cache_path(self, key: str) -> Path:
        return self.cache_dir / "chat" / key[:2] / f"{key}.json"

    def chat(
        self,
        messages: list[dict],
        *,
        temperature: float = 0.0,
        seed: int = 42,
        max_tokens: int = 1024,
    ) -> str:
        options = {"temperature": temperature, "seed": seed, "max_tokens": max_tokens}
        key = _cache_key(self.model, options, messages)
        path = self._cache_path(key)
        if path.exists():
            try:
                usage_log["hits"] += 1
                return json.loads(path.read_text())["response"]
            except (json.JSONDecodeError, OSError, KeyError):
                pass
        binary = shutil.which("opencode")
        if binary is None:
            raise OpencodeError("`opencode` CLI not found on PATH; cannot make live calls.")
        if os.environ.get("LIVE", "1") == "0":
            raise OpencodeError("LIVE=0: live calls disabled, cache miss.")
        prompt = _prompt_from_messages(messages)
        if temperature != 0.0:
            prompt += f"\n\n[decoding: temperature={temperature}, seed={seed}]"
        start = time.monotonic()
        try:
            proc = subprocess.run(
                [binary, "run", "--format", "json", "--model", self.model, prompt],
                capture_output=True,
                text=True,
                timeout=self.timeout_s,
            )
        except subprocess.TimeoutExpired as exc:
            raise OpencodeError(f"opencode run timed out after {self.timeout_s}s") from exc
        if proc.returncode != 0:
            raise OpencodeError(f"opencode run exit {proc.returncode}: {(proc.stderr or proc.stdout)[:500]}")
        reply = _extract_text(proc.stdout)
        usage_log["misses"] += 1
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            "request": {"model": self.model, "options": options, "input": messages},
            "response": reply,
            "elapsed_s": round(time.monotonic() - start, 3),
        }, indent=2, ensure_ascii=False))
        return reply

    def chat_json(self, messages: list[dict], schema_hint: str = "", **kwargs) -> dict:
        """Chat, then parse the reply as JSON (single retry with error feedback)."""
        hint = (
            "\n\nReply with a SINGLE JSON object and nothing else"
            + (f" with exactly these fields: {schema_hint}" if schema_hint else ".")
        )
        reply = self.chat([*messages[:-1], {"role": messages[-1]["role"], "content": messages[-1]["content"] + hint}], **kwargs)
        try:
            return json.loads(reply[reply.index("{"): reply.rindex("}") + 1])
        except (ValueError, json.JSONDecodeError):
            retry = self.chat(
                [*messages, {"role": "assistant", "content": reply},
                 {"role": "user", "content": "That was not valid JSON. Reply again with ONLY the JSON object."}],
                **kwargs,
            )
            return json.loads(retry[retry.index("{"): retry.rindex("}") + 1])
