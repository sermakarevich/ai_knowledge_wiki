"""Chapter-agnostic tests for the opencode-subscription backend (CPU, no network).

Covers the pure parts of `evals_tutorial.opencode_llm`: message flattening,
`--format json` stream extraction, cache-key stability, and the offline
fallbacks. Live `opencode run` calls are never made here.
"""

import json

from evals_tutorial import opencode_llm as O


def test_prompt_flattens_roles_in_order():
    msgs = [
        {"role": "system", "content": "sys"},
        {"role": "user", "content": "hi"},
    ]
    prompt = O._prompt_from_messages(msgs)
    assert prompt.index("SYSTEM:") < prompt.index("USER:")
    assert "sys" in prompt and "hi" in prompt


def test_extract_text_joins_parts_and_rejects_errors():
    stdout = (
        '{"type":"step_start","timestamp":1}\n'
        '{"type":"text","part":{"text":"hel"}}\n'
        '{"type":"text","part":{"text":"lo"}}\n'
    )
    assert O._extract_text(stdout) == "hello"


def test_extract_text_raises_on_error_event():
    stdout = '{"type":"error","error":{"message":"boom"}}\n'
    try:
        O._extract_text(stdout)
    except O.OpencodeError:
        return
    raise AssertionError("expected OpencodeError")


def test_cache_key_stable_and_model_sensitive():
    msgs = [{"role": "user", "content": "hi"}]
    opts = {"max_tokens": 8}
    assert O._cache_key("m", opts, msgs) == O._cache_key("m", opts, msgs)
    assert O._cache_key("m", opts, msgs) != O._cache_key("other", opts, msgs)


def test_chat_cache_hit_needs_no_binary(tmp_path, monkeypatch):
    runner = O.OpencodeRunner(cache_dir=tmp_path)
    msgs = [{"role": "user", "content": "hi"}]
    key = O._cache_key(runner.model, {"max_tokens": 1024, "temperature": 0.0, "seed": 42}, msgs)
    path = tmp_path / "chat" / key[:2] / f"{key}.json"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"response": "cached-ok"}))
    monkeypatch.setattr(O.shutil, "which", lambda _b: None)  # no CLI at all
    assert runner.chat(msgs) == "cached-ok"
