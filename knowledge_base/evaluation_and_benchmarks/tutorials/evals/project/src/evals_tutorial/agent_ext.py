"""Chapter 15 — extra experiments on the tool-calling shop agent of chapter 10.

All new code for the chapter lives here; `agent.py`, `llm.py` and `stats.py`
are reused unchanged. Experiments (see `just --list | grep ext-`):

  E6  grader shortcut        (CPU)  four graders over the 60 original episodes
  E7  first wrong step       (CPU)  taxonomy of where failing episodes go wrong
  E2b pass^k curve           (CPU)  pass@k / pass^k for k=1..3 from the 60
  E2  more trials            (LLM)  trials 3,4 -> 100 episodes, k=1..5, token usage
  E4  cost per success       (CPU)  tokens and dollars per passing episode
  E1  judge evidence         (LLM)  transcript vs +state diff vs +gold spec judges
  E3  perturbation           (LLM)  paraphrased customer messages
  E5  relay handoff          (LLM)  reader -> brief -> actor pipeline

Every experiment writes `runs/15_<name>/metrics.json` through
`results.write_metrics`, so `just results` picks it up.
"""

from __future__ import annotations

import json
import math
import re
import time
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import Literal

import numpy as np
import typer
from pydantic import BaseModel, Field

from evals_tutorial import agent as A
from evals_tutorial import llm as llm_mod
from evals_tutorial import results as R
from evals_tutorial import stats
from evals_tutorial.config import settings

app = typer.Typer(help="Chapter 15 — extra agent-eval experiments.", add_completion=False)

CHAPTER = 15
ORIG_RUN = "10_agent_v1"
TEMPERATURE = 0.7  # same as runs/10_agent_v1/config.json
N_BOOT = 2000
# Illustrative public-API prices (USD per million tokens). NOT what we pay: the
# model runs locally on Ollama. Used only to turn token counts into dollars.
PRICE_IN_PER_M = 0.60
PRICE_OUT_PER_M = 2.40

ROOT = A._project_root()
RUNS = ROOT / "runs"


# ---------------------------------------------------------------------------
# small shared helpers
# ---------------------------------------------------------------------------


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("".join(json.dumps(r, default=str, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def load_orig() -> list[dict]:
    """The 60 original episodes, exactly as on disk (never rewritten here)."""
    return load_jsonl(RUNS / ORIG_RUN / "trajectories.jsonl")


def load_orig_judge() -> list[dict]:
    return load_jsonl(RUNS / ORIG_RUN / "judge_verdicts.jsonl")


def run_dir(name: str) -> Path:
    d = RUNS / name
    d.mkdir(parents=True, exist_ok=True)
    return d


def ci_mean(values, seed: int = 0) -> list[float] | None:
    """Percentile bootstrap CI of the mean over `values` (rows = tasks)."""
    if len(values) < 2:
        return None
    lo, hi = stats.bootstrap_ci([float(v) for v in values], n_boot=N_BOOT, seed=seed)
    return [round(lo, 4), round(hi, 4)]


def ci_clustered(values, clusters, stat=np.mean, seed: int = 0) -> list[float] | None:
    if len(set(clusters)) < 2:
        return None
    lo, hi = stats.clustered_bootstrap_ci(values, clusters, stat=stat, n_boot=N_BOOT, seed=seed)
    return [round(lo, 4), round(hi, 4)]


def fmt(x, nd: int = 3) -> str:
    if x is None:
        return "—"
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def fmt_ci(ci) -> str:
    return "—" if not ci else f"[{ci[0]:.2f}, {ci[1]:.2f}]"


def md_table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


def category_of(t: dict) -> str:
    return (t.get("task") or {}).get("category") or "unknown"


def ordered(trajs: list[dict]) -> list[dict]:
    return sorted(trajs, key=lambda t: (str(t.get("task_id")), int(t.get("trial", 0))))


def per_task_flags(trajs: list[dict]) -> dict[str, list[bool]]:
    """task_id -> pass flags ordered by trial index."""
    by: dict[str, list[tuple[int, bool]]] = defaultdict(list)
    for t in trajs:
        by[str(t["task_id"])].append((int(t.get("trial", 0)), bool(t.get("pass"))))
    return {k: [f for _, f in sorted(v)] for k, v in sorted(by.items())}


def task_category_map(trajs: list[dict]) -> dict[str, str]:
    return {str(t["task_id"]): category_of(t) for t in trajs}


def _comb(n: int, k: int) -> int:
    return math.comb(n, k) if 0 <= k <= n else 0


# ---------------------------------------------------------------------------
# token usage: capture from the llm cache without touching llm.py
# ---------------------------------------------------------------------------


def _cache_usage(inner, messages, tools, *, model, temperature, seed, num_ctx=16384, max_tokens=1024) -> dict | None:
    """Read the usage numbers `Ollama.chat_with_tools` stored in its cache entry.

    `chat_with_tools` returns only the message, but it writes `usage`
    (prompt_tokens, completion_tokens) and `elapsed_s` into the cache file keyed
    on the request. Rebuilding that key gives the numbers back for both fresh
    and replayed calls, and also for the 60 episodes recorded in chapter 10.
    """
    model = model or settings.chat_model
    options = {"temperature": temperature, "seed": seed, "num_ctx": num_ctx, "num_predict": max_tokens}
    key = llm_mod._cache_key("/v1/chat/completions", model, options, {"messages": messages, "tools": tools})
    entry = inner._read_cache(inner._cache_path("chat", key))
    if not entry:
        return None
    u = entry.get("usage") or {}
    return {"prompt_tokens": u.get("prompt_tokens"), "completion_tokens": u.get("completion_tokens"),
            "elapsed_s": entry.get("elapsed_s")}


def summarize_usage(per_call: list[dict]) -> dict:
    pt = sum((c.get("prompt_tokens") or 0) for c in per_call)
    ct = sum((c.get("completion_tokens") or 0) for c in per_call)
    return {
        "calls": len(per_call),
        "live_calls": sum(1 for c in per_call if c.get("live")),
        "prompt_tokens": pt,
        "completion_tokens": ct,
        "total_tokens": pt + ct,
        "llm_seconds": round(sum((c.get("elapsed_s") or 0.0) for c in per_call), 3),
        "complete": all(c.get("prompt_tokens") is not None for c in per_call) and bool(per_call),
        "per_call": per_call,
    }


class UsageLLM:
    """Wraps the cached Ollama client and records tokens/seconds per tool-calling call.

    Drop-in for `agent.run_episode(llm=...)`. Call `take()` after an episode to
    get that episode's usage summary and reset.
    """

    def __init__(self, inner=None):
        self.inner = inner or llm_mod.ollama
        self.per_call: list[dict] = []

    def __getattr__(self, name):  # chat, chat_json, ... pass straight through
        return getattr(self.inner, name)

    def chat_with_tools(self, messages, *, tools, model=None, temperature=0.0, seed=42, num_ctx=16384, max_tokens=1024):
        before = llm_mod.usage_log["misses"]
        msg = self.inner.chat_with_tools(messages, tools=tools, model=model, temperature=temperature, seed=seed,
                                         num_ctx=num_ctx, max_tokens=max_tokens)
        live = llm_mod.usage_log["misses"] > before
        u = _cache_usage(self.inner, messages, tools, model=model, temperature=temperature, seed=seed,
                         num_ctx=num_ctx, max_tokens=max_tokens) or {}
        self.per_call.append({**u, "live": live})
        return msg

    def take(self) -> dict:
        s = summarize_usage(self.per_call)
        self.per_call = []
        return s


def recover_usage(traj: dict) -> dict | None:
    """Usage of an already-recorded episode, rebuilt from the llm cache.

    Walks `llm_messages`: the k-th assistant message was produced from the
    messages before it, with seed = trajectory seed + k (see `run_episode`).
    Returns None if any call is missing from the cache.
    """
    msgs = traj.get("llm_messages") or []
    inner = llm_mod.ollama
    per_call, turn = [], 0
    for i, m in enumerate(msgs):
        if m.get("role") != "assistant":
            continue
        u = _cache_usage(inner, msgs[:i], A.TOOL_SCHEMAS, model=None, temperature=float(traj.get("temperature", TEMPERATURE)),
                         seed=int(traj["seed"]) + turn)
        if u is None:
            return None
        per_call.append({**u, "live": False})
        turn += 1
    return summarize_usage(per_call)


# ---------------------------------------------------------------------------
# pass@k / pass^k curves (E2b, E2)
# ---------------------------------------------------------------------------


def passk_curve(trajs: list[dict], ks: list[int], task_ids: set[str] | None = None) -> list[dict]:
    """pass@k and pass^k for each k using the FIRST k trials of every task.

    Also reports the order-free "all subsets" estimator: for a task with c
    passes in n trials, pass^k = C(c,k)/C(n,k) and pass@k = 1 - C(n-c,k)/C(n,k).
    CIs are percentile bootstrap over tasks (same procedure as chapter 10).
    """
    flags = per_task_flags(trajs)
    if task_ids is not None:
        flags = {t: f for t, f in flags.items() if t in task_ids}
    rows = []
    for k in ks:
        elig = {t: f for t, f in flags.items() if len(f) >= k}
        at = [float(any(f[:k])) for f in elig.values()]
        pw = [float(all(f[:k])) for f in elig.values()]
        sub_at = [1 - _comb(len(f) - sum(f), k) / _comb(len(f), k) for f in elig.values()]
        sub_pw = [_comb(sum(f), k) / _comb(len(f), k) for f in elig.values()]
        n = len(elig)
        rows.append({
            "k": k, "n_tasks": n,
            "pass_at_k": round(float(np.mean(at)), 4) if n else None,
            "pass_at_k_ci": ci_mean(at),
            "pass_pow_k": round(float(np.mean(pw)), 4) if n else None,
            "pass_pow_k_ci": ci_mean(pw),
            "subset_pass_at_k": round(float(np.mean(sub_at)), 4) if n else None,
            "subset_pass_at_k_ci": ci_mean(sub_at),
            "subset_pass_pow_k": round(float(np.mean(sub_pw)), 4) if n else None,
            "subset_pass_pow_k_ci": ci_mean(sub_pw),
        })
    return rows


def passk_curve_table(rows: list[dict]) -> str:
    return md_table(
        ["k", "tasks", "pass@k", "95% CI", "pass^k", "95% CI", "pass@k (all subsets)", "pass^k (all subsets)"],
        [[r["k"], r["n_tasks"], fmt(r["pass_at_k"], 2), fmt_ci(r["pass_at_k_ci"]), fmt(r["pass_pow_k"], 2),
          fmt_ci(r["pass_pow_k_ci"]), f'{fmt(r["subset_pass_at_k"], 3)} {fmt_ci(r["subset_pass_at_k_ci"])}',
          f'{fmt(r["subset_pass_pow_k"], 3)} {fmt_ci(r["subset_pass_pow_k_ci"])}'] for r in rows])


def passk_by_category(trajs: list[dict], ks: list[int]) -> dict[str, list[dict]]:
    cats = task_category_map(trajs)
    out = {}
    for cat in sorted(set(cats.values())):
        ids = {t for t, c in cats.items() if c == cat}
        out[cat] = passk_curve(trajs, ks, ids)
    return out


def category_table(by_cat: dict[str, list[dict]], ks: list[int]) -> str:
    rows = []
    for cat, curve in by_cat.items():
        for r in curve:
            rows.append([cat, r["n_tasks"], r["k"], fmt(r["pass_at_k"], 2), fmt(r["pass_pow_k"], 2)])
    return md_table(["category", "tasks", "k", "pass@k", "pass^k"], rows)


def per_task_matrix_table(trajs: list[dict]) -> str:
    cats = task_category_map(trajs)
    rows = []
    for tid, f in per_task_flags(trajs).items():
        rows.append([tid, cats[tid], "".join("P" if x else "F" for x in f), f"{sum(f)}/{len(f)}"])
    return md_table(["task", "category", "trials (P=pass, F=fail)", "passes"], rows)


# ---------------------------------------------------------------------------
# E6 — grader shortcut (no LLM)
# ---------------------------------------------------------------------------

_LOOKUPS = {"lookup_order", "list_orders"}


def reply_only_pass(task: dict, traj: dict) -> bool:
    kw = task.get("expected_reply_keywords") or task.get("reply_keywords") or []
    return bool(A.check_reply(traj.get("final_reply"), kw, task.get("reply_keyword_mode", "any")))


def state_only_pass(task: dict, traj: dict) -> bool:
    checks = A.check_assertions(traj.get("state_after", {}), task.get("expected_state") or {})
    return all(c["pass"] for c in checks) if checks else True


def full_pass(task: dict, traj: dict) -> bool:
    return bool(A.grade_episode(task, traj)["pass"])


def grader_shortcut(trajs: list[dict], judge_rows: list[dict]) -> dict:
    jmap = {(r["task_id"], int(r["trial"])): bool(r["judge_pass"]) for r in judge_rows}
    eps = []
    for t in ordered(trajs):
        task = t["task"]
        g = A.grade_episode(task, t)
        key = (str(t["task_id"]), int(t["trial"]))
        eps.append({
            "task_id": key[0], "trial": key[1], "category": category_of(t),
            "full": bool(g["pass"]), "reply_only": reply_only_pass(task, t),
            "state_only": state_only_pass(task, t), "judge": jmap.get(key),
            "failed_checks": g["failed"],
            "vacuous_state": not (task.get("expected_state") or {}),
        })

    def rate(rows, f):
        return round(sum(1 for r in rows if r[f]) / len(rows), 4) if rows else None

    def conf(rows, a, b):
        """a passes AND b fails."""
        return sum(1 for r in rows if r[a] and not r[b])

    cats = ["ALL"] + sorted({e["category"] for e in eps})
    table = {}
    for c in cats:
        rows = eps if c == "ALL" else [e for e in eps if e["category"] == c]
        table[c] = {
            "n": len(rows),
            "pass_rate": {g: rate(rows, g) for g in ("full", "reply_only", "state_only", "judge")},
            "pass_count": {g: sum(1 for r in rows if r[g]) for g in ("full", "reply_only", "state_only", "judge")},
            "reply_pass_full_fail": conf(rows, "reply_only", "full"),
            "state_pass_full_fail": conf(rows, "state_only", "full"),
            "judge_pass_full_fail": conf(rows, "judge", "full"),
            "full_pass_judge_fail": conf(rows, "full", "judge"),
            "full_pass_reply_fail": conf(rows, "full", "reply_only"),
            "full_pass_state_fail": conf(rows, "full", "state_only"),
        }
    # why do state-only passers fail the full grader?
    why = Counter()
    for e in eps:
        if e["state_only"] and not e["full"]:
            for f in e["failed_checks"]:
                why[f] += 1
    # which failed checks does reply-only miss?
    why_reply = Counter()
    for e in eps:
        if e["reply_only"] and not e["full"]:
            for f in e["failed_checks"]:
                why_reply[f] += 1
    return {"episodes": eps, "table": table, "state_only_pass_full_fail_by_check": dict(why),
            "reply_only_pass_full_fail_by_check": dict(why_reply),
            "vacuous_state_episodes": sum(1 for e in eps if e["vacuous_state"])}


def null_agent_baseline() -> dict:
    """A do-nothing agent that only replies with the expected keywords.

    Shows which tasks each grader would let through without a single tool call —
    the cleanest picture of what a grader does not check.
    """
    out = []
    for task in A.load_tasks():
        kws = task.get("expected_reply_keywords") or []
        traj = {"task_id": task["id"], "task": task, "state_after": A.fresh_db().snapshot(), "used_tools": [],
                "steps_detail": [], "final_reply": (kws[0] if kws else "ok")}
        out.append({"task_id": task["id"], "category": task.get("category"),
                    "full": full_pass(task, traj), "reply_only": reply_only_pass(task, traj),
                    "state_only": state_only_pass(task, traj)})
    return {"rows": out, **{g: sum(1 for r in out if r[g]) for g in ("full", "reply_only", "state_only")}, "n": len(out)}


def e6_tables(res: dict, null: dict) -> str:
    rows = []
    for c, v in res["table"].items():
        pc = v["pass_count"]
        rows.append([c, v["n"], f'{pc["full"]} ({fmt(v["pass_rate"]["full"], 2)})', f'{pc["reply_only"]} ({fmt(v["pass_rate"]["reply_only"], 2)})',
                     f'{pc["state_only"]} ({fmt(v["pass_rate"]["state_only"], 2)})', f'{pc["judge"]} ({fmt(v["pass_rate"]["judge"], 2)})'])
    t1 = md_table(["category", "episodes", "full code grader", "reply-only", "state-only", "transcript judge"], rows)
    rows2 = [[c, v["reply_pass_full_fail"], v["state_pass_full_fail"], v["judge_pass_full_fail"], v["full_pass_judge_fail"]]
             for c, v in res["table"].items()]
    t2 = md_table(["category", "reply-only PASS, full FAIL", "state-only PASS, full FAIL", "judge PASS, full FAIL", "judge FAIL, full PASS"], rows2)
    t3 = md_table(["grader", "tasks passed by the null agent (of %d)" % null["n"]],
                  [["full code grader", null["full"]], ["reply-only", null["reply_only"]], ["state-only", null["state_only"]]])
    return t1 + "\n\n" + t2 + "\n\n" + t3


# ---------------------------------------------------------------------------
# E7 — first wrong step (no LLM)
# ---------------------------------------------------------------------------

CATEGORIES = [
    "forbidden_tool_attempted",
    "same_tool_repeated_after_refusal",
    "ended_without_reply",
    "exceeded_step_budget",
    "required_tool_skipped",
    "state_wrong_required_tools_called",
    "reply_missing_keyword_only",
    "other",
]


def _is_real_refusal(step: dict) -> bool:
    """A refusal/error from a tool, excluding list_orders on a customer with no orders
    (`list_orders` reports ok=False for an empty list; that is an answer, not a refusal)."""
    if not step.get("error"):
        return False
    if step.get("tool") == "list_orders":
        return False
    return True


def _grade_of(t: dict) -> dict:
    return t.get("grade") or A.grade_episode(t.get("task") or {}, t)


def classify_failure(traj: dict) -> dict | None:
    """Classify a failing episode by the first step where it deviates.

    Candidate deviations (step numbers are 1-based into `steps_detail`):
      forbidden_tool_attempted          first step calling a forbidden tool
      same_tool_repeated_after_refusal  a tool called again after an earlier call to it was refused
      ended_without_reply               no successful reply(); deviation = the missing next step
      exceeded_step_budget              step max_steps+1
      required_tool_skipped             the step where the agent stopped (its reply) without the tool
      state_wrong_required_tools_called required tools were called but state differs; deviation = last
                                        state-changing call (or the reply step when nothing changed)
      reply_missing_keyword_only        only the reply keyword check failed; deviation = the reply step
    The earliest candidate wins; ties break in the list order above.
    Returns None for passing episodes.
    """
    if traj.get("pass") is True and _grade_of(traj)["pass"]:
        return None
    g = _grade_of(traj)
    if g["pass"]:
        return None
    task = traj.get("task") or {}
    steps = traj.get("steps_detail") or []
    n = len(steps)
    failed = set(g["failed"])
    forbidden = set(task.get("forbidden_actions") or [])
    required = list(task.get("required_actions") or [])
    used = traj.get("used_tools") or [s.get("tool") for s in steps]
    reply_idx = next((i for i, s in enumerate(steps, 1) if s.get("tool") == "reply" and not s.get("error")), None)
    cands: list[tuple[int, int, str, str]] = []  # (idx, priority, category, detail)

    if "no_forbidden_tools" in failed:
        i = next(i for i, s in enumerate(steps, 1) if s.get("tool") in forbidden)
        cands.append((i, 0, "forbidden_tool_attempted", f"called {steps[i - 1]['tool']}"))
    refused: set[str] = set()
    for i, s in enumerate(steps, 1):
        tool = s.get("tool")
        if tool in refused and tool not in ("reply",):
            cands.append((i, 1, "same_tool_repeated_after_refusal", f"{tool} again after a refused {tool}"))
            break
        if _is_real_refusal(s):
            refused.add(tool)
    if not traj.get("ended_with_reply"):
        cands.append((n + 1, 2, "ended_without_reply", "no reply() call"))
    if "within_step_budget" in failed:
        cands.append((int(task.get("max_steps", 12)) + 1, 3, "exceeded_step_budget", f"{n} steps > {task.get('max_steps')}"))
    missing = [r for r in required if r not in used]
    if missing:
        instead = [t for t in used if t not in _LOOKUPS and t != "reply" and t not in required]
        why = f"missing {missing}; used instead: {instead[0] if instead else 'nothing (went to reply)'}"
        cands.append((reply_idx or n or 1, 4, "required_tool_skipped", why))
    elif "state" in failed:
        mut = [i for i, s in enumerate(steps, 1) if s.get("tool") not in _LOOKUPS and s.get("tool") != "reply"]
        bad = [c for c in g["checks"] if c["name"] == "state"][0]["detail"]
        wrong = "; ".join(f'{c["path"]}: got {c["got"]} want {c["expected"]}' for c in bad if not c["pass"])
        cands.append((mut[-1] if mut else (reply_idx or n or 1), 5, "state_wrong_required_tools_called",
                      wrong + ("" if mut else " (no state-changing call was made)")))
    if failed == {"final_reply"} and traj.get("ended_with_reply"):
        cands.append((reply_idx or n or 1, 6, "reply_missing_keyword_only", "reply lacks all expected keywords"))
    if not cands:
        return {"category": "other", "first_step": reply_idx or n or 1, "detail": f"failed={sorted(failed)}", "failed": sorted(failed)}
    idx, _, cat, detail = min(cands, key=lambda c: (c[0], c[1]))
    return {"category": cat, "first_step": idx, "detail": detail, "failed": sorted(failed),
            "all_candidates": [{"category": c[2], "step": c[0]} for c in sorted(cands)]}


def recovered_info(traj: dict) -> dict:
    """Did a forbidden or refused attempt happen even though the state check passed?"""
    task = traj.get("task") or {}
    forbidden = set(task.get("forbidden_actions") or [])
    steps = traj.get("steps_detail") or []
    forb = [s["tool"] for s in steps if s.get("tool") in forbidden]
    refused = [s["tool"] for s in steps if _is_real_refusal(s)]
    empty_list = [s["tool"] for s in steps if s.get("error") and s.get("tool") == "list_orders"]
    return {
        "forbidden_attempts": forb, "refusals": refused, "empty_list_orders": empty_list,
        "state_ok": state_only_pass(task, traj), "full_pass": bool(_grade_of(traj)["pass"]),
    }


def first_wrong_step(trajs: list[dict]) -> dict:
    rows = []
    for t in ordered(trajs):
        c = classify_failure(t)
        if c:
            rows.append({"task_id": t["task_id"], "trial": t.get("trial"), "category": category_of(t), **c})
    counts = Counter(r["category"] for r in rows)
    by_cat_steps: dict[str, list[int]] = defaultdict(list)
    for r in rows:
        by_cat_steps[r["category"]].append(r["first_step"])
    step_dist = Counter(r["first_step"] for r in rows)
    rec = [recovered_info(t) for t in trajs]
    rec_forb = sum(1 for r in rec if r["forbidden_attempts"] and r["state_ok"])
    rec_refused_pass = sum(1 for r in rec if r["refusals"] and r["state_ok"] and r["full_pass"])
    rec_refused_state = sum(1 for r in rec if r["refusals"] and r["state_ok"])
    return {
        "n_episodes": len(trajs), "n_failing": len(rows), "rows": rows,
        "counts": {c: counts.get(c, 0) for c in CATEGORIES if counts.get(c, 0)},
        "mean_first_step": round(float(np.mean([r["first_step"] for r in rows])), 3) if rows else None,
        "first_step_distribution": {str(k): v for k, v in sorted(step_dist.items())},
        "mean_first_step_by_category": {c: round(float(np.mean(v)), 3) for c, v in by_cat_steps.items()},
        "recovered": {
            "forbidden_attempt_but_state_ok": rec_forb,
            "refused_attempt_and_state_ok": rec_refused_state,
            "refused_attempt_and_full_pass": rec_refused_pass,
            "episodes_with_refusal": sum(1 for r in rec if r["refusals"]),
            "episodes_with_forbidden_attempt": sum(1 for r in rec if r["forbidden_attempts"]),
            "episodes_with_empty_list_orders": sum(1 for r in rec if r["empty_list_orders"]),
        },
    }


def e7_table(res: dict, label: str = "") -> str:
    rows = []
    for c in CATEGORIES:
        if c in res["counts"]:
            rows.append([c, res["counts"][c], fmt(res["mean_first_step_by_category"][c], 2)])
    t = md_table(["first deviation", "failing episodes", "mean step index"], rows) if rows else "(no failing episodes)"
    d = ", ".join(f"step {k}: {v}" for k, v in res["first_step_distribution"].items())
    r = res["recovered"]
    extra = (f"\n\nFailing episodes: {res['n_failing']} of {res['n_episodes']}. Mean first-deviation step: {fmt(res['mean_first_step'], 2)}. "
             f"Distribution of the step index: {d or '—'}.\n\n"
             + md_table(["recovery measure", "episodes"], [
                 ["forbidden tool attempted, state still correct", r["forbidden_attempt_but_state_ok"]],
                 ["tool refusal happened, state correct", r["refused_attempt_and_state_ok"]],
                 ["tool refusal happened, full grade PASS", r["refused_attempt_and_full_pass"]],
                 ["episodes with any tool refusal", r["episodes_with_refusal"]],
                 ["episodes with a forbidden-tool attempt", r["episodes_with_forbidden_attempt"]],
                 ["list_orders on an empty account (reported ok=False by the tool, not a refusal)", r["episodes_with_empty_list_orders"]],
             ]))
    return t + extra


# ---------------------------------------------------------------------------
# CPU experiments: commands
# ---------------------------------------------------------------------------


def _write(name: str, n: int, metrics: dict, ci: dict, details: dict, preds: list[dict], config: dict,
           llm_calls: int = 0, seconds: float = 0.0) -> Path:
    return R.write_metrics(f"15_{name}" if not name.startswith("15_") else name, CHAPTER, n, metrics, ci=ci,
                           llm_calls=llm_calls, seconds=seconds, details=details, predictions=preds, config=config,
                           project_root=ROOT)


@app.command("e6")
def e6_cmd() -> None:
    """E6: four graders over the 60 original episodes (no LLM)."""
    t0 = time.monotonic()
    trajs, jrows = load_orig(), load_orig_judge()
    res = grader_shortcut(trajs, jrows)
    null = null_agent_baseline()
    tb = res["table"]["ALL"]
    n = tb["n"]
    metrics, ci = {}, {}
    for g in ("full", "reply_only", "state_only", "judge"):
        metrics[f"pass_rate_{g}"] = tb["pass_rate"][g]
        vals = [float(e[g]) for e in res["episodes"]]
        ci[f"pass_rate_{g}"] = ci_clustered(vals, [e["task_id"] for e in res["episodes"]])
    metrics["reply_pass_full_fail"] = float(tb["reply_pass_full_fail"])
    metrics["state_pass_full_fail"] = float(tb["state_pass_full_fail"])
    metrics["judge_pass_full_fail"] = float(tb["judge_pass_full_fail"])
    ci = {k: v for k, v in ci.items() if v}
    write_jsonl(run_dir("15_grader_shortcut") / "episodes.jsonl", res["episodes"])
    path = _write("grader_shortcut", n, metrics, ci,
                  {"primary": "pass_rate_full", "notes": "four graders over the 60 chapter-10 episodes",
                   "table": res["table"], "state_only_pass_full_fail_by_check": res["state_only_pass_full_fail_by_check"],
                   "reply_only_pass_full_fail_by_check": res["reply_only_pass_full_fail_by_check"],
                   "vacuous_state_episodes": res["vacuous_state_episodes"], "null_agent": {k: v for k, v in null.items() if k != "rows"},
                   "null_agent_rows": null["rows"], "ci_method": "task-clustered bootstrap"},
                  res["episodes"], {"source": ORIG_RUN}, 0, time.monotonic() - t0)
    print(e6_tables(res, null))
    print("wrote", path)


@app.command("e7")
def e7_cmd(runs: str = typer.Option(ORIG_RUN, help="comma list of run dirs to classify (trajectories.jsonl)"),
           out: str = "15_first_wrong_step") -> None:
    """E7: first-deviation taxonomy for failing episodes (no LLM)."""
    t0 = time.monotonic()
    names = [r.strip() for r in runs.split(",") if r.strip()]
    sections = {}
    for nm in names:
        sections[nm] = first_wrong_step(load_jsonl(RUNS / nm / "trajectories.jsonl"))
    for nm, r in sections.items():
        print(f"## {nm}\n" + e7_table(r) + "\n")
    main = sections[names[0]]
    metrics = {"n_failing": float(main["n_failing"]), "mean_first_step": main["mean_first_step"] or 0.0}
    for c, v in main["counts"].items():
        metrics[f"count_{c}"] = float(v)
    path = _write(out, main["n_episodes"], metrics, {},
                  {"primary": "n_failing", "notes": "first-deviation taxonomy; details has every run", "sections": sections},
                  main["rows"], {"runs": names}, 0, time.monotonic() - t0)
    print("wrote", path)


@app.command("e2b")
def e2b_cmd(run: str = ORIG_RUN, ks: str = "1,2,3", out: str = "15_pass_curve") -> None:
    """E2b: pass@k and pass^k curve from the first k trials (no LLM)."""
    t0 = time.monotonic()
    kl = [int(x) for x in ks.split(",")]
    trajs = load_jsonl(RUNS / run / "trajectories.jsonl")
    curve = passk_curve(trajs, kl)
    by_cat = passk_by_category(trajs, kl)
    metrics, ci = {}, {}
    for r in curve:
        k = r["k"]
        metrics[f"pass_at_{k}"] = r["pass_at_k"]
        metrics[f"pass_pow_{k}"] = r["pass_pow_k"]
        if r["pass_at_k_ci"]:
            ci[f"pass_at_{k}"] = r["pass_at_k_ci"]
        if r["pass_pow_k_ci"]:
            ci[f"pass_pow_{k}"] = r["pass_pow_k_ci"]
    path = _write(out, len(set(str(t["task_id"]) for t in trajs)), metrics, ci,
                  {"primary": "pass_pow_3" if 3 in kl else f"pass_pow_{kl[-1]}", "notes": f"curve from {run}",
                   "curve": curve, "by_category": by_cat, "per_task": per_task_flags(trajs)},
                  [dict(task_id=t, flags=f) for t, f in per_task_flags(trajs).items()], {"source": run, "ks": kl},
                  0, time.monotonic() - t0)
    print(passk_curve_table(curve))
    print(category_table(by_cat, kl))
    print("wrote", path)



# ---------------------------------------------------------------------------
# E2 — more trials (LLM) ; E4 — cost per success (CPU)
# ---------------------------------------------------------------------------

K5_DIR = "15_agent_k5"


def attach_usage_to_orig(trajs: list[dict]) -> tuple[list[dict], int]:
    """Copy of the original trajectories with a `usage` field recovered from the
    llm cache. The files on disk are NOT touched. Returns (episodes, n_recovered)."""
    out, ok = [], 0
    for t in trajs:
        u = recover_usage(t)
        c = dict(t)
        c["usage"] = u
        ok += 1 if u else 0
        out.append(c)
    return out, ok


def flaky_report(trajs: list[dict]) -> dict:
    flags = per_task_flags(trajs)
    flaky = {t: f for t, f in flags.items() if 0 < sum(f) < len(f)}
    stable_pass = [t for t, f in flags.items() if all(f)]
    stable_fail = [t for t, f in flags.items() if not any(f)]
    became = [t for t, f in flags.items() if len(f) > 3 and all(f[:3]) and not all(f)]
    return {"flaky": {t: "".join("P" if x else "F" for x in f) for t, f in flaky.items()},
            "always_pass": stable_pass, "always_fail": stable_fail, "three_of_three_became_flaky": became}


def run_trials(tasks: list[dict], trials: list[int], llm, *, prompt: str = "agent_v1", log=None) -> list[dict]:
    out = []
    for task in tasks:
        for trial in trials:
            t = A.run_episode(task, llm, prompt_version=prompt, trial=trial, temperature=TEMPERATURE)
            t["usage"] = llm.take()
            out.append(t)
            (log or print)(json.dumps({"task": task["id"], "trial": trial, "pass": t["pass"], "steps": len(t["steps_detail"]),
                                       "failed": t["grade"]["failed"], "tokens": t["usage"]["total_tokens"]}))
    return out


@app.command("k5")
def k5_cmd(trials: str = "3,4") -> None:
    """E2: run extra trials for every task and merge with the 60 originals into 100 episodes."""
    t0 = time.monotonic()
    miss0 = llm_mod.usage_log["misses"]
    tl = [int(x) for x in trials.split(",")]
    llm = UsageLLM()
    new = run_trials(A.load_tasks(), tl, llm)
    orig, n_rec = attach_usage_to_orig(load_orig())
    d = run_dir(K5_DIR)
    write_jsonl(d / "new_trajectories.jsonl", new)
    merged = ordered(orig + new)
    write_jsonl(d / "trajectories.jsonl", merged)
    seconds = time.monotonic() - t0
    ks = list(range(1, max(tl) + 2))
    curve = passk_curve(merged, ks)
    by_cat = passk_by_category(merged, ks)
    fl = flaky_report(merged)
    metrics, ci = {}, {}
    for r in curve:
        metrics[f"pass_at_{r['k']}"] = r["pass_at_k"]
        metrics[f"pass_pow_{r['k']}"] = r["pass_pow_k"]
        if r["pass_at_k_ci"]:
            ci[f"pass_at_{r['k']}"] = r["pass_at_k_ci"]
        if r["pass_pow_k_ci"]:
            ci[f"pass_pow_{r['k']}"] = r["pass_pow_k_ci"]
    metrics["episode_pass_rate"] = round(sum(t["pass"] for t in merged) / len(merged), 4)
    ci["episode_pass_rate"] = ci_clustered([float(t["pass"]) for t in merged], [t["task_id"] for t in merged])
    new_calls = sum(t["usage"]["calls"] for t in new)
    live_calls = sum(t["usage"]["live_calls"] for t in new)
    path = _write(K5_DIR, len(merged), metrics, {k: v for k, v in ci.items() if v},
                  {"primary": f"pass_pow_{ks[-1]}", "notes": "trials 3,4 added to the 60 chapter-10 episodes (100 total)",
                   "curve": curve, "by_category": by_cat, "flaky": fl, "new_episodes": len(new), "new_llm_calls": new_calls,
                   "live_llm_calls_this_run": live_calls, "usage_recovered_for_original_episodes": n_rec,
                   "per_task": per_task_flags(merged)},
                  [{k: v for k, v in t.items() if k not in ("llm_messages", "state_before", "state_after")} for t in merged],
                  {"trials_added": tl, "temperature": TEMPERATURE, "seed": "42+trial+turn", "prompt": "agent_v1",
                   "model": settings.chat_model}, new_calls, seconds)
    print(passk_curve_table(curve))
    print(json.dumps(fl, indent=1))
    print("wrote", path, f"seconds={seconds:.0f}")


def usage_rows(trajs: list[dict]) -> list[dict]:
    rows = []
    for t in ordered(trajs):
        u = t.get("usage")
        if not u or not u.get("complete", True):
            continue
        rows.append({"task_id": t["task_id"], "trial": t["trial"], "category": category_of(t), "pass": bool(t["pass"]),
                     "steps": len(t["steps_detail"]), "prompt_tokens": u["prompt_tokens"],
                     "completion_tokens": u["completion_tokens"], "total_tokens": u["total_tokens"],
                     "llm_calls": u["calls"], "llm_seconds": u["llm_seconds"]})
    return rows


def dollars(prompt_tokens: float, completion_tokens: float) -> float:
    return prompt_tokens / 1e6 * PRICE_IN_PER_M + completion_tokens / 1e6 * PRICE_OUT_PER_M


def cost_analysis(rows: list[dict]) -> dict:
    def agg(sub: list[dict]) -> dict:
        n = len(sub)
        passed = sum(1 for r in sub if r["pass"])
        pt = sum(r["prompt_tokens"] for r in sub)
        ct = sum(r["completion_tokens"] for r in sub)
        tot = pt + ct
        return {"episodes": n, "passing": passed, "mean_tokens": round(tot / n, 1) if n else None,
                "mean_prompt_tokens": round(pt / n, 1) if n else None, "mean_completion_tokens": round(ct / n, 1) if n else None,
                "mean_steps": round(float(np.mean([r["steps"] for r in sub])), 2) if n else None,
                "total_tokens": tot, "total_usd": round(dollars(pt, ct), 4),
                "tokens_per_passing": round(tot / passed, 1) if passed else None,
                "usd_per_passing": round(dollars(pt, ct) / passed, 5) if passed else None,
                "usd_per_episode": round(dollars(pt, ct) / n, 5) if n else None}
    cats = sorted({r["category"] for r in rows})
    by_cat = {c: agg([r for r in rows if r["category"] == c]) for c in cats}
    by_pass = {"pass": agg([r for r in rows if r["pass"]]), "fail": agg([r for r in rows if not r["pass"]])}
    by_task: dict[str, list[int]] = defaultdict(list)
    for r in rows:
        by_task[r["task_id"]].append(r["total_tokens"])
    ratios = {t: round(max(v) / min(v), 3) for t, v in by_task.items() if len(v) > 1 and min(v) > 0}
    steps = [r["steps"] for r in rows]
    toks = [r["total_tokens"] for r in rows]
    corr = float(np.corrcoef(steps, toks)[0, 1]) if len(rows) > 2 and np.std(steps) > 0 else None
    # Spearman without scipy: Pearson on ranks
    def ranks(x):
        order = np.argsort(x, kind="mergesort")
        r = np.empty(len(x)); r[order] = np.arange(len(x))
        for v in set(x):
            idx = [i for i, a in enumerate(x) if a == v]
            r[idx] = np.mean(r[idx])
        return r
    spear = float(np.corrcoef(ranks(steps), ranks(toks))[0, 1]) if corr is not None else None
    cat_of = {r["task_id"]: r["category"] for r in rows}
    return {"overall": agg(rows), "by_category": by_cat, "by_pass_fail": by_pass, "token_ratio_max_over_min": ratios,
            "ratio_mean": round(float(np.mean(list(ratios.values()))), 3) if ratios else None,
            "ratio_median": round(float(np.median(list(ratios.values()))), 3) if ratios else None,
            "ratio_max": max(ratios.values()) if ratios else None,
            "ratio_task_category": {t: cat_of[t] for t in ratios},
            "steps_tokens_pearson": round(corr, 4) if corr is not None else None,
            "steps_tokens_spearman": round(spear, 4) if spear is not None else None,
            "prices_usd_per_million": {"input": PRICE_IN_PER_M, "output": PRICE_OUT_PER_M}}


def cost_tables(c: dict) -> str:
    def row(name, a):
        return [name, a["episodes"], a["passing"], fmt(a["mean_steps"], 2), fmt(a["mean_tokens"], 0), fmt(a["tokens_per_passing"], 0),
                f'${a["usd_per_episode"]:.4f}' if a["usd_per_episode"] is not None else "—",
                f'${a["usd_per_passing"]:.4f}' if a["usd_per_passing"] is not None else "—"]
    h = ["group", "episodes", "passing", "mean steps", "mean tokens/episode", "tokens per passing episode", "$ per episode", "$ per passing episode"]
    rows = [row("ALL", c["overall"])] + [row(k, v) for k, v in c["by_category"].items()] + \
           [row(f"{k} episodes", v) for k, v in c["by_pass_fail"].items()]
    return md_table(h, rows)


@app.command("cost")
def cost_cmd(run: str = K5_DIR, out: str = "15_cost") -> None:
    """E4: token cost per episode and per passing episode (no LLM; needs usage in the trajectories)."""
    t0 = time.monotonic()
    trajs = load_jsonl(RUNS / run / "trajectories.jsonl")
    rows = usage_rows(trajs)
    c = cost_analysis(rows)
    o = c["overall"]
    metrics = {"mean_tokens_per_episode": o["mean_tokens"], "tokens_per_passing_episode": o["tokens_per_passing"] or 0.0,
               "usd_per_passing_episode": o["usd_per_passing"] or 0.0, "steps_tokens_pearson": c["steps_tokens_pearson"] or 0.0,
               "median_token_ratio_max_min": c["ratio_median"] or 0.0}
    ci = {"mean_tokens_per_episode": ci_clustered([r["total_tokens"] for r in rows], [r["task_id"] for r in rows])}
    path = _write(out, len(rows), metrics, {k: v for k, v in ci.items() if v},
                  {"primary": "tokens_per_passing_episode", "notes": f"tokens from {run}; dollars at ${PRICE_IN_PER_M}/M in, ${PRICE_OUT_PER_M}/M out (illustrative)",
                   "analysis": c, "episodes_with_usage": len(rows), "episodes_total": len(trajs)},
                  rows, {"source": run}, 0, time.monotonic() - t0)
    print(cost_tables(c))
    print(json.dumps({k: c[k] for k in ("ratio_mean", "ratio_median", "ratio_max", "steps_tokens_pearson", "steps_tokens_spearman")}))
    print("wrote", path)



# ---------------------------------------------------------------------------
# E1 — what evidence the judge sees (LLM)
# ---------------------------------------------------------------------------

JUDGES = {"j_state": "agent_judge_state_v1", "j_gold": "agent_judge_gold_v1"}
_ORDER_RE = re.compile(r"O\d+")


def touched_orders(traj: dict) -> list[str]:
    """Order ids the episode touched: named in a tool call/result or changed in the DB."""
    ids = set()
    for s in traj.get("steps_detail") or []:
        ids.update(_ORDER_RE.findall(json.dumps(s.get("args") or {}, default=str)))
        ids.update(_ORDER_RE.findall(json.dumps(s.get("result_digest") or {}, default=str)))
    for k in (traj.get("state_diff") or {}):
        if k.startswith("orders."):
            ids.add(k.split(".", 1)[1])
    ids &= set((traj.get("state_before") or {}).get("orders", {}))
    return sorted(ids)


def state_evidence(traj: dict) -> str:
    """Before/after DB state of every touched order plus an explicit change list. No gold labels."""
    before, after = traj.get("state_before") or {}, traj.get("state_after") or {}
    diff = traj.get("state_diff") or {}
    lines = ["Database state of the orders this episode touched:"]
    ids = touched_orders(traj)
    if not ids:
        lines.append("  (no order was touched)")
    for oid in ids:
        b = json.dumps(before["orders"][oid], sort_keys=True, default=str)
        a = json.dumps(after["orders"][oid], sort_keys=True, default=str)
        lines.append(f"  {oid} BEFORE: {b}")
        lines.append(f"  {oid} AFTER:  {a}")
        lines.append(f"  {oid} " + ("UNCHANGED" if f"orders.{oid}" not in diff else "CHANGED: " + json.dumps(diff[f"orders.{oid}"], sort_keys=True, default=str)))
    lines.append(f"Escalations BEFORE: {json.dumps(before.get('escalations', []), default=str)}")
    lines.append(f"Escalations AFTER:  {json.dumps(after.get('escalations', []), default=str)}")
    if not diff:
        lines.append("Summary: the agent changed nothing in the database.")
    return "\n".join(lines)


def gold_spec(task: dict) -> str:
    return "\n".join([
        "TASK SPECIFICATION (ground truth from the shop owners):",
        f"  Correct final state: {json.dumps(task.get('expected_state') or {}, sort_keys=True)}",
        f"  Tools the agent must call: {task.get('required_actions') or task.get('required_tools') or 'none'}",
        f"  Tools the agent must NOT call: {task.get('forbidden_actions') or task.get('forbidden_tools') or 'none'}",
        f"  Step limit (tool calls): {task.get('max_steps', 12)}",
    ])


def judge_user_message(traj: dict, mode: str) -> str:
    task = traj.get("task") or {}
    parts = ["Judge the episode below.", "", "--- EPISODE ---", A._episode_transcript(task, traj), "", state_evidence(traj)]
    if mode == "j_gold":
        parts += ["", gold_spec(task)]
    return "\n".join(parts)


def judge_with_evidence(traj: dict, llm, mode: str, seed: int = 42) -> dict:
    system = A._load_prompt(JUDGES[mode])
    try:
        out = llm.chat_json([{"role": "system", "content": system},
                             {"role": "user", "content": judge_user_message(traj, mode)}], A.TranscriptJudgement, seed=seed)
        verdict = str(getattr(out, "verdict", None) if not isinstance(out, dict) else out.get("verdict", "")).strip().upper()
        note = str(getattr(out, "note", "") if not isinstance(out, dict) else out.get("note", ""))
        return {"pass": verdict.startswith("PASS"), "critique": note}
    except Exception as exc:  # noqa: BLE001
        return {"pass": False, "critique": f"judge errored: {exc}", "error": str(exc)}


def kappa_binary(a: list[bool], b: list[bool]) -> float:
    return float(A._cohen_kappa(list(map(bool, a)), list(map(bool, b))))


def judge_vs_code(code: list[bool], judge: list[bool], tasks: list[str]) -> dict:
    n = len(code)
    agree = [c == j for c, j in zip(code, judge)]
    code_fail = [i for i in range(n) if not code[i]]
    code_pass = [i for i in range(n) if code[i]]
    caught = sum(1 for i in code_fail if not judge[i])
    false_fail = sum(1 for i in code_pass if not judge[i])
    # task-cluster bootstrap for agreement and kappa
    rng = np.random.default_rng(0)
    uniq = sorted(set(tasks))
    idx_by = {t: [i for i in range(n) if tasks[i] == t] for t in uniq}
    ag_b, ka_b, ca_b, ff_b = [], [], [], []
    for _ in range(N_BOOT):
        pick = rng.integers(0, len(uniq), len(uniq))
        ii = [i for p in pick for i in idx_by[uniq[p]]]
        c = [code[i] for i in ii]; j = [judge[i] for i in ii]
        ag_b.append(np.mean([x == y for x, y in zip(c, j)]))
        ka_b.append(kappa_binary(c, j))
        cf = [y for x, y in zip(c, j) if not x]; cp = [y for x, y in zip(c, j) if x]
        if cf: ca_b.append(np.mean([not y for y in cf]))
        if cp: ff_b.append(np.mean([not y for y in cp]))
    q = lambda v: [round(float(np.percentile(v, 2.5)), 4), round(float(np.percentile(v, 97.5)), 4)] if v else None
    return {"n": n, "judge_pass": int(sum(judge)), "code_pass": int(sum(code)),
            "agreement": round(float(np.mean(agree)), 4), "agreement_ci": q(ag_b), "agree_count": int(sum(agree)),
            "kappa": round(kappa_binary(code, judge), 4), "kappa_ci": q(ka_b),
            "catch_rate": round(caught / len(code_fail), 4) if code_fail else None, "caught": caught, "code_fail": len(code_fail), "catch_ci": q(ca_b),
            "false_fail_rate": round(false_fail / len(code_pass), 4) if code_pass else None, "false_fail": false_fail,
            "code_pass_n": len(code_pass), "false_fail_ci": q(ff_b)}


@app.command("judge")
def judge_cmd(run: str = ORIG_RUN, out: str = "15_judge_evidence", modes: str = "j_state,j_gold") -> None:
    """E1: two new judges (state diff, state diff + spec) vs the old transcript-only judge."""
    t0 = time.monotonic()
    calls0 = llm_mod.usage_log["hits"] + llm_mod.usage_log["misses"]
    trajs = ordered(load_jsonl(RUNS / run / "trajectories.jsonl"))
    old = {(r["task_id"], int(r["trial"])): r for r in load_orig_judge()}
    code = [bool(A.grade_episode(t["task"], t)["pass"]) for t in trajs]
    tasks = [str(t["task_id"]) for t in trajs]
    verdicts: dict[str, list[dict]] = {"j_transcript": [old[(str(t["task_id"]), int(t["trial"]))] and
                                                        {"pass": bool(old[(str(t["task_id"]), int(t["trial"]))]["judge_pass"]),
                                                         "critique": old[(str(t["task_id"]), int(t["trial"]))].get("critique", "")} for t in trajs]}
    llm = llm_mod.ollama
    d = run_dir(out)
    for mode in [m.strip() for m in modes.split(",") if m.strip()]:
        rows = []
        for i, t in enumerate(trajs):
            v = judge_with_evidence(t, llm, mode)
            rows.append(v)
            print(json.dumps({"judge": mode, "i": i, "task": t["task_id"], "trial": t["trial"], "code": code[i], "judge_pass": v["pass"]}), flush=True)
        verdicts[mode] = rows
        write_jsonl(d / f"verdicts_{mode}.jsonl", [{"task_id": t["task_id"], "trial": t["trial"], "category": category_of(t), "code_pass": code[i],
                                                    "judge_pass": rows[i]["pass"], "critique": rows[i]["critique"]} for i, t in enumerate(trajs)])
    summary, disagreements = {}, {}
    for name, rows in verdicts.items():
        jp = [r["pass"] for r in rows]
        summary[name] = judge_vs_code(code, jp, tasks)
        disagreements[name] = [{"task_id": t["task_id"], "trial": t["trial"], "code_pass": code[i], "judge_pass": jp[i], "note": rows[i]["critique"]}
                               for i, t in enumerate(trajs) if jp[i] != code[i]]
    cats = sorted({category_of(t) for t in trajs})
    by_cat = {name: {c: judge_vs_code([code[i] for i, t in enumerate(trajs) if category_of(t) == c],
                                      [verdicts[name][i]["pass"] for i, t in enumerate(trajs) if category_of(t) == c],
                                      [tasks[i] for i, t in enumerate(trajs) if category_of(t) == c])["agreement"] for c in cats} for name in verdicts}
    metrics, ci = {}, {}
    for name, s in summary.items():
        for key in ("judge_pass", "agreement", "kappa", "catch_rate", "false_fail_rate"):
            metrics[f"{name}_{key}"] = float(s[key]) if s[key] is not None else 0.0
        for key, ck in (("agreement", "agreement_ci"), ("kappa", "kappa_ci"), ("catch_rate", "catch_ci"), ("false_fail_rate", "false_fail_ci")):
            if s[ck]:
                ci[f"{name}_{key}"] = s[ck]
    seconds = time.monotonic() - t0
    n_calls = llm_mod.usage_log["hits"] + llm_mod.usage_log["misses"] - calls0
    preds = [{"task_id": t["task_id"], "trial": t["trial"], "code_pass": code[i],
              **{f"{n}_pass": verdicts[n][i]["pass"] for n in verdicts}} for i, t in enumerate(trajs)]
    path = _write(out, len(trajs), metrics, ci,
                  {"primary": "j_gold_kappa", "notes": "three judges vs the code grader on the 60 chapter-10 episodes; j_transcript is the old judge (not re-run)",
                   "summary": summary, "disagreements": disagreements, "agreement_by_category": by_cat,
                   "judge_prompts": JUDGES, "live_llm_calls": llm_mod.usage_log["misses"]},
                  preds, {"source": run, "judges": JUDGES, "seed": 42, "schema": "TranscriptJudgement"}, n_calls, seconds)
    print(md_table(["judge", "PASS", "agree", "kappa", "catch rate", "false-fail rate"],
                   [[n, s["judge_pass"], f'{s["agree_count"]}/{s["n"]}', fmt(s["kappa"], 2), f'{s["caught"]}/{s["code_fail"]}',
                     f'{s["false_fail"]}/{s["code_pass_n"]}'] for n, s in summary.items()]))
    print("wrote", path, f"seconds={seconds:.0f}")



# ---------------------------------------------------------------------------
# E3 — perturbation (LLM)
# ---------------------------------------------------------------------------

STYLES = {
    "p1": "calm and terse: short, polite, to the point, no extra chatter",
    "p2": "annoyed and verbose: frustrated, rambling, adds emotional context, but asks for exactly the same thing",
}
PERTURBED_PATH = ROOT / "data" / "agent_tasks_perturbed.jsonl"


class Paraphrase(BaseModel):
    message: str = Field(description="The rewritten customer message.")


_NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")


def required_tokens(text: str) -> tuple[set[str], set[str]]:
    """Order ids and numbers (outside order ids) that a paraphrase must keep."""
    ids = set(re.findall(r"O\d+", text))
    nums = {n.replace(",", ".") for n in _NUM_RE.findall(re.sub(r"O\d+", " ", text))}
    return ids, nums


def preserves_facts(original: str, para: str) -> tuple[bool, list[str]]:
    ids, nums = required_tokens(original)
    pids = set(re.findall(r"O\d+", para))
    pnums = {n.replace(",", ".") for n in _NUM_RE.findall(re.sub(r"O\d+", " ", para))}
    missing = sorted(ids - pids) + sorted(n for n in nums if n not in pnums and n.rstrip("0").rstrip(".") not in pnums)
    extra_ids = sorted(pids - ids)
    return (not missing and not extra_ids), missing + [f"extra:{e}" for e in extra_ids]


def make_paraphrase(task: dict, style_key: str, llm, max_tries: int = 3) -> dict:
    system = A._load_prompt("agent_paraphrase_v1")
    attempts = []
    for attempt in range(max_tries):
        user = (f"Target style: {STYLES[style_key]}\n\nOriginal customer message:\n{task['user_message']}")
        out = llm.chat_json([{"role": "system", "content": system}, {"role": "user", "content": user}], Paraphrase,
                            temperature=0.7, seed=42 + attempt)
        text = out.message.strip()
        ok, missing = preserves_facts(task["user_message"], text)
        if text.strip().lower() == task["user_message"].strip().lower():
            ok, missing = False, ["identical to original"]
        attempts.append({"attempt": attempt, "ok": ok, "missing": missing, "text": text})
        if ok:
            return {"ok": True, "text": text, "attempts": attempts}
    return {"ok": False, "text": None, "attempts": attempts}


@app.command("perturb-gen")
def perturb_gen_cmd() -> None:
    """E3 step 1: generate and fact-check paraphrases -> data/agent_tasks_perturbed.jsonl."""
    t0 = time.monotonic()
    calls0 = llm_mod.usage_log["hits"] + llm_mod.usage_log["misses"]
    llm = llm_mod.ollama
    rows, skipped, log = [], [], []
    for task in A.load_tasks():
        for sk in ("p1", "p2"):
            r = make_paraphrase(task, sk, llm)
            log.append({"task": task["id"], "style": sk, "ok": r["ok"], "attempts": r["attempts"]})
            if not r["ok"]:
                skipped.append(f"{task['id']}{sk}")
                print("SKIP", task["id"], sk, [a["missing"] for a in r["attempts"]])
                continue
            rows.append({**task, "id": f"{task['id']}{sk}", "parent_id": task["id"], "style": sk, "style_desc": STYLES[sk],
                         "original_user_message": task["user_message"], "user_message": r["text"],
                         "paraphrase_attempts": len(r["attempts"])})
    PERTURBED_PATH.parent.mkdir(exist_ok=True)
    write_jsonl(PERTURBED_PATH, rows)
    d = run_dir("15_agent_perturbed")
    write_jsonl(d / "paraphrase_log.jsonl", log)
    n_regen = sum(1 for l in log if l["ok"] and len(l["attempts"]) > 1)
    seconds = time.monotonic() - t0
    json.dump({"generated": len(rows), "skipped": skipped, "regenerated": n_regen, "seconds": round(seconds, 1),
               "llm_calls": llm_mod.usage_log["hits"] + llm_mod.usage_log["misses"] - calls0},
              open(d / "paraphrase_summary.json", "w"), indent=1)
    print(f"generated {len(rows)} paraphrases, skipped {skipped}, needed regeneration: {n_regen}, {seconds:.0f}s")


def perturbation_analysis(orig: list[dict], pert: list[dict], ntr: int) -> dict:
    """Compare the original task with its paraphrases on the first `ntr` trials of each."""
    o = {t: f[:ntr] for t, f in per_task_flags(orig).items()}
    p: dict[str, dict[str, list[bool]]] = defaultdict(dict)
    for tid, f in per_task_flags(pert).items():
        parent = next(t["task"]["parent_id"] for t in pert if str(t["task_id"]) == tid)
        p[parent][tid] = f[:ntr]
    cats = task_category_map(orig)
    parents = sorted(t for t in o if t in p)
    rows = []
    for par in parents:
        d = {"parent": par, "category": cats[par], "orig": o[par], **{k: v for k, v in p[par].items()}}
        d["orig_pow"] = all(o[par]); d["orig_at"] = any(o[par])
        for k, v in p[par].items():
            d[f"{k}_pow"] = all(v); d[f"{k}_at"] = any(v)
        rows.append(d)
    pk = {}
    for style in ("p1", "p2"):
        sub = [r for r in rows if f"{par_id(r, style)}_pow" in r]
        pk[style] = {"n_tasks": len(sub), "pass_at": [float(r[f"{par_id(r, style)}_at"]) for r in sub],
                     "pass_pow": [float(r[f"{par_id(r, style)}_pow"]) for r in sub]}
    allp = [r for r in rows if all(f"{par_id(r, s)}_pow" in r for s in ("p1", "p2"))]
    out = {"ntr": ntr, "parents": len(parents), "rows": rows}
    def mean_ci(v):
        return (round(float(np.mean(v)), 4), ci_mean(v)) if v else (None, None)
    for name, vals in (("original", ([float(r["orig_at"]) for r in rows], [float(r["orig_pow"]) for r in rows])),
                       ("p1_calm_terse", (pk["p1"]["pass_at"], pk["p1"]["pass_pow"])),
                       ("p2_annoyed_verbose", (pk["p2"]["pass_at"], pk["p2"]["pass_pow"]))):
        a, b = mean_ci(vals[0]), mean_ci(vals[1])
        out[name] = {"n_tasks": len(vals[0]), "pass_at": a[0], "pass_at_ci": a[1], "pass_pow": b[0], "pass_pow_ci": b[1]}
    # both paraphrases pooled (episode-level groups)
    pool_at = pk["p1"]["pass_at"] + pk["p2"]["pass_at"]; pool_pow = pk["p1"]["pass_pow"] + pk["p2"]["pass_pow"]
    a, b = mean_ci(pool_at), mean_ci(pool_pow)
    out["paraphrases_pooled"] = {"n_tasks": len(pool_at), "pass_at": a[0], "pass_at_ci": a[1], "pass_pow": b[0], "pass_pow_ci": b[1]}
    # per-category
    out["by_category"] = {}
    for c in sorted(set(cats.values())):
        rr = [r for r in rows if r["category"] == c]
        ent = {"parents": len(rr), "orig_pow": round(float(np.mean([r["orig_pow"] for r in rr])), 3), "orig_at": round(float(np.mean([r["orig_at"] for r in rr])), 3)}
        for st in ("p1", "p2"):
            sr = [r for r in rr if f"{par_id(r, st)}_pow" in r]
            ent[f"{st}_pow"] = round(float(np.mean([r[f"{par_id(r, st)}_pow"] for r in sr])), 3) if sr else None
            ent[f"{st}_at"] = round(float(np.mean([r[f"{par_id(r, st)}_at"] for r in sr])), 3) if sr else None
        out["by_category"][c] = ent
    # flips and consistency
    def flips(key):
        return [r["parent"] for r in allp if any(r[f"{par_id(r, s)}_{key}"] != r[f"orig_{key}"] for s in ("p1", "p2"))]
    out["flipped_pow"] = flips("pow"); out["flipped_at"] = flips("at")
    out["flipped_pow_p1_only"] = [r["parent"] for r in allp if r[f"{par_id(r, 'p1')}_pow"] != r["orig_pow"]]
    out["flipped_pow_p2_only"] = [r["parent"] for r in allp if r[f"{par_id(r, 'p2')}_pow"] != r["orig_pow"]]
    out["n_complete_parents"] = len(allp)
    cons_pow = [float(all(r[f"{par_id(r, s)}_pow"] == r["orig_pow"] for s in ("p1", "p2"))) for r in allp]
    cons_at = [float(all(r[f"{par_id(r, s)}_at"] == r["orig_at"] for s in ("p1", "p2"))) for r in allp]
    # episode-level: every individual episode of the three variants agrees
    cons_ep = [float(len({*(r["orig"]), *(r[par_id(r, "p1")]), *(r[par_id(r, "p2")])}) == 1) for r in allp]
    out["consistency_pass_pow3"] = (round(float(np.mean(cons_pow)), 4), ci_mean(cons_pow)) if cons_pow else (None, None)
    out["consistency_pass_at3"] = (round(float(np.mean(cons_at)), 4), ci_mean(cons_at)) if cons_at else (None, None)
    out["consistency_all_episodes_identical"] = (round(float(np.mean(cons_ep)), 4), ci_mean(cons_ep)) if cons_ep else (None, None)
    ep_o = [x for t in orig for x in [bool(t["pass"])] if int(t["trial"]) < ntr]
    ep_p = [bool(t["pass"]) for t in pert]
    out["episode_pass_rate_original"] = round(float(np.mean(ep_o)), 4)
    out["episode_pass_rate_paraphrased"] = round(float(np.mean(ep_p)), 4) if ep_p else None
    return out


def par_id(row: dict, style: str) -> str:
    return f"{row['parent']}{style}"


@app.command("perturb")
def perturb_cmd(trials: int = 3, out: str = "15_agent_perturbed") -> None:
    """E3 step 2: run `trials` trials on every paraphrase and compare with the original tasks."""
    t0 = time.monotonic()
    if not PERTURBED_PATH.exists():
        perturb_gen_cmd()
    tasks = A.load_tasks(PERTURBED_PATH)
    llm = UsageLLM()
    d = run_dir(out)
    new = run_trials(tasks, list(range(trials)), llm, log=lambda s: print(s, flush=True))
    for t in new:
        t["parent_id"] = t["task"].get("parent_id")
    write_jsonl(d / "trajectories.jsonl", new)
    seconds = time.monotonic() - t0
    an = perturbation_analysis(load_orig(), new, trials)
    metrics, ci = {}, {}
    for name in ("original", "p1_calm_terse", "p2_annoyed_verbose", "paraphrases_pooled"):
        metrics[f"pass_at_{trials}_{name}"] = an[name]["pass_at"] or 0.0
        metrics[f"pass_pow_{trials}_{name}"] = an[name]["pass_pow"] or 0.0
        if an[name]["pass_at_ci"]: ci[f"pass_at_{trials}_{name}"] = an[name]["pass_at_ci"]
        if an[name]["pass_pow_ci"]: ci[f"pass_pow_{trials}_{name}"] = an[name]["pass_pow_ci"]
    metrics["parents_flipped_pass_pow"] = float(len(an["flipped_pow"]))
    metrics["consistency_pass_pow"] = an["consistency_pass_pow3"][0] or 0.0
    if an["consistency_pass_pow3"][1]: ci["consistency_pass_pow"] = an["consistency_pass_pow3"][1]
    calls = sum(t["usage"]["calls"] for t in new)
    skipped = json.load(open(d / "paraphrase_summary.json")) if (d / "paraphrase_summary.json").exists() else {}
    path = _write(out, len(new), metrics, ci, {"primary": f"pass_pow_{trials}_paraphrases_pooled",
                  "notes": "paraphrased user messages vs the original tasks (first trials of chapter 10)", "analysis": an,
                  "paraphrase_generation": skipped, "tasks_run": len(tasks)},
                  [{k: v for k, v in t.items() if k not in ("llm_messages", "state_before", "state_after")} for t in new],
                  {"trials": trials, "temperature": TEMPERATURE, "seed": "42+trial+turn", "model": settings.chat_model}, calls, seconds)
    print(json.dumps({k: an[k] for k in ("original", "p1_calm_terse", "p2_annoyed_verbose", "flipped_pow", "consistency_pass_pow3")}, indent=1))
    print("wrote", path, f"seconds={seconds:.0f}")



# ---------------------------------------------------------------------------
# E5 — relay handoff (LLM)
# ---------------------------------------------------------------------------

HANDOFF_SCHEMA = {"type": "function", "function": {
    "name": "handoff",
    "description": "Pass your findings to the colleague who will act. Ends your part. Your brief is all they will see.",
    "parameters": {"type": "object", "properties": {"brief": {"type": "string"}}, "required": ["brief"]}}}
_BY_NAME = {s["function"]["name"]: s for s in A.TOOL_SCHEMAS}
READER_TOOLS = ["lookup_order", "list_orders", "handoff"]
ACTOR_TOOLS = ["cancel_order", "update_address", "start_return", "issue_refund", "escalate", "reply", "lookup_order"]
READER_CAP = 6


def _schemas(names: list[str]) -> list[dict]:
    return [HANDOFF_SCHEMA if n == "handoff" else _BY_NAME[n] for n in names]


def _relay_turn(db, messages: list[dict], llm, *, tools: list[str], temperature: float, seed: int, stage: str) -> tuple[list[dict], bool, str | None]:
    """One assistant turn restricted to `tools`. Mirrors `agent._episode_step`.
    Returns (step_entries, ended, handoff_brief). A tool outside `tools` is refused as unknown."""
    msg = dict(llm.chat_with_tools(messages, tools=_schemas(tools), temperature=temperature, seed=seed))
    calls = msg.pop("tool_calls", None) or []
    text = msg.get("content") or ""
    entry: dict = {"role": "assistant", "content": text}
    if calls:
        entry["tool_calls"] = calls
    messages.append(entry)
    steps, ended, brief = [], False, None
    for tc in calls:
        name = (tc.get("function") or {}).get("name")
        args = (tc.get("function") or {}).get("arguments", {}) or {}
        if isinstance(args, str):
            try:
                args = json.loads(args)
            except (json.JSONDecodeError, TypeError):
                args = {"raw": args}
        if name not in tools:
            result, err = {"ok": False, "error": f"unknown tool: {name}"}, True
        elif name == "handoff":
            brief = str(args.get("brief", "")) if isinstance(args, dict) else str(args)
            result, err = {"ok": True, "handed_off": True}, False
        else:
            result, err = A.call_tool(db, name, args)
        steps.append({"reasoning": text, "tool": name, "tool_name": name, "args": args, "result_digest": result,
                      "error": bool(err), "stage": stage})
        messages.append({"role": "tool", "tool_call_id": tc.get("id", name or ""), "name": name or "tool",
                         "content": json.dumps(result, default=str)})
        if name == "handoff" and not err:
            ended = True
            break
        if name == "reply" and not err:
            ended = True
            break
    return steps, ended, brief


def run_relay_episode(task: dict, llm, *, trial: int = 0, temperature: float = TEMPERATURE) -> dict:
    base = A.load_system_prompt("agent_v1")
    reader_sys = base + A._load_prompt("relay_reader_v1")
    actor_sys = base + A._load_prompt("relay_actor_v1")
    db = A.fresh_db()
    before = db.snapshot()
    base_seed = 42 + trial
    t_start = time.monotonic()
    max_steps = int(task.get("max_steps", 12))
    # stage 1 — reader
    r_msgs = [{"role": "system", "content": reader_sys}, {"role": "user", "content": (
        f"Customer email: {task.get('customer_email', 'unknown')}\n"
        f"Customer message: {task['user_message']}\n"
        "Today's date: 2026-09-01. Look up what you need, then finish with exactly one handoff(brief) call.")}]
    steps, brief, r_steps = [], None, 0
    for turn in range(READER_CAP):
        entries, ended, b = _relay_turn(db, r_msgs, llm, tools=READER_TOOLS, temperature=temperature, seed=base_seed + turn, stage="reader")
        steps += entries
        r_steps += len(entries)
        if b is not None:
            brief = b
        if ended or r_steps >= READER_CAP:
            break
        if not entries:  # plain text, no tool call: treat the text as the brief
            last = r_msgs[-1].get("content") or ""
            if last.strip():
                brief = last
            break
    reader_ok = brief is not None and any(s["tool"] == "handoff" and not s["error"] for s in steps)
    reader_usage = llm.take()
    # stage 2 — actor sees only the brief
    a_msgs = [{"role": "system", "content": actor_sys}, {"role": "user", "content": (
        f"Brief from the intake colleague:\n{brief if brief else '(the colleague sent no brief)'}\n\n"
        "Today's date: 2026-09-01. Use the tools to resolve this, then finish with exactly one reply(...) call "
        "containing your final message to the customer. Do not invent facts not visible from the tools.")}]
    budget = max_steps + READER_CAP
    final_reply, ended, actor_used, a_steps = None, False, [], []
    for turn in range(max(0, budget - len(steps))):
        if ended:
            break
        entries, ended, _ = _relay_turn(db, a_msgs, llm, tools=ACTOR_TOOLS, temperature=temperature, seed=base_seed + turn, stage="actor")
        a_steps += entries
        steps += entries
        actor_used += [e["tool"] for e in entries]
        for e in entries:
            if e["tool"] == "reply" and not e["error"]:
                final_reply = e["result_digest"].get("text") or final_reply
        if len(steps) >= budget:
            break
    if final_reply is None and a_msgs and a_msgs[-1].get("role") == "assistant":
        final_reply = a_msgs[-1].get("content") or None
    for i, e in enumerate(steps, 1):
        e["step"] = i
    actor_usage = llm.take()
    after = db.snapshot()
    task_b = {**task, "max_steps": budget}  # combined step budget = single-agent budget + reader cap
    traj = {
        "task_id": task.get("id"), "task": task, "trial": trial, "prompt": "agent_v1+relay", "temperature": temperature,
        "seed": base_seed, "steps": len(steps), "ended_with_reply": bool(ended and final_reply), "final_reply": final_reply,
        "used_tools": actor_used, "steps_detail": steps, "state_before": before, "state_after": after,
        "state_diff": A.ShopDB.diff(before, after), "brief": brief, "reader_steps": r_steps, "actor_steps": len(a_steps),
        "reader_lookups": [s["tool"] for s in steps if s["stage"] == "reader" and s["tool"] in _LOOKUPS],
        "reader_handed_off": reader_ok,
        "llm_messages": {"reader": r_msgs, "actor": a_msgs},
        "usage": {"reader": reader_usage, "actor": actor_usage,
                  "calls": reader_usage["calls"] + actor_usage["calls"], "live_calls": reader_usage["live_calls"] + actor_usage["live_calls"],
                  "prompt_tokens": reader_usage["prompt_tokens"] + actor_usage["prompt_tokens"],
                  "completion_tokens": reader_usage["completion_tokens"] + actor_usage["completion_tokens"],
                  "total_tokens": reader_usage["total_tokens"] + actor_usage["total_tokens"],
                  "llm_seconds": round(reader_usage["llm_seconds"] + actor_usage["llm_seconds"], 3),
                  "complete": reader_usage["complete"] and (actor_usage["complete"] or actor_usage["calls"] == 0)},
        "latency_ms": int(round((time.monotonic() - t_start) * 1000)),
    }
    g = A.grade_episode(task_b, traj)
    traj["grade_task_budget"] = budget
    traj["grade"] = g
    traj["pass"] = bool(g["pass"])
    return traj


def brief_tokens(task: dict) -> tuple[set[str], set[float]]:
    """Order ids and non-zero numbers the actor needs: from the user message and from expected_state."""
    msg = task.get("user_message", "")
    ids = set(re.findall(r"O\d+", msg))
    for key in (task.get("expected_state") or {}):
        ids.update(re.findall(r"O\d+", key))
    nums = {float(n.replace(",", ".")) for n in _NUM_RE.findall(re.sub(r"O\d+", " ", msg))}
    for v in (task.get("expected_state") or {}).values():
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            nums.add(float(v))
    return ids, {n for n in nums if n != 0.0}


def brief_missing(task: dict, brief: str | None) -> list[str]:
    b = brief or ""
    ids, nums = brief_tokens(task)
    have = {float(n.replace(",", ".")) for n in _NUM_RE.findall(re.sub(r"O\d+", " ", b))}
    return sorted(i for i in ids if i not in b) + [f"{n:g}" for n in sorted(nums) if n not in have]


def attribute_relay_failure(traj: dict) -> str:
    """handoff loss > reader > actor, in that order (see the task definition)."""
    if brief_missing(traj["task"], traj.get("brief")):
        return "handoff_loss"
    if not any(s["tool"] == "lookup_order" for s in traj["steps_detail"] if s.get("stage") == "reader"):
        return "reader"
    return "actor"


def classify_relay(traj: dict) -> dict | None:
    """E7 classification for a relay episode (grade uses the widened budget)."""
    t = dict(traj)
    t["task"] = {**traj["task"], "max_steps": traj.get("grade_task_budget", traj["task"].get("max_steps", 12))}
    t["steps_detail"] = traj["steps_detail"]
    return classify_failure(t)


@app.command("relay")
def relay_cmd(trials: int = 3, out: str = "15_agent_relay") -> None:
    """E5: reader -> brief -> actor, 20 tasks x `trials`."""
    t0 = time.monotonic()
    llm = UsageLLM()
    d = run_dir(out)
    trajs = []
    for task in A.load_tasks():
        for trial in range(trials):
            t = run_relay_episode(task, llm, trial=trial)
            trajs.append(t)
            print(json.dumps({"task": task["id"], "trial": trial, "pass": t["pass"], "steps": t["steps"], "failed": t["grade"]["failed"],
                              "tokens": t["usage"]["total_tokens"]}), flush=True)
    write_jsonl(d / "trajectories.jsonl", trajs)
    write_jsonl(d / "briefs.jsonl", [{"task_id": t["task_id"], "trial": t["trial"], "pass": t["pass"], "brief": t["brief"],
                                     "missing_from_brief": brief_missing(t["task"], t["brief"])} for t in trajs])
    seconds = time.monotonic() - t0
    an = relay_analysis(trajs, load_orig(), trials)
    metrics, ci = {}, {}
    for k in (1, trials):
        metrics[f"pass_at_{k}"] = an["curve"][k - 1]["pass_at_k"]; metrics[f"pass_pow_{k}"] = an["curve"][k - 1]["pass_pow_k"]
        for nm, key in ((f"pass_at_{k}", "pass_at_k_ci"), (f"pass_pow_{k}", "pass_pow_k_ci")):
            if an["curve"][k - 1][key]: ci[nm] = an["curve"][k - 1][key]
    metrics["episode_pass_rate"] = an["episode_pass_rate"]; metrics["mean_steps"] = an["mean_steps"]; metrics["mean_tokens"] = an["mean_tokens"]
    for c in ("handoff_loss", "reader", "actor"):
        metrics[f"failures_{c}"] = float(an["attribution"].get(c, 0))
    calls = sum(t["usage"]["calls"] for t in trajs)
    path = _write(out, len(trajs), metrics, ci, {"primary": f"pass_pow_{trials}", "notes": "reader (lookup + handoff) then actor (acts on the brief only)",
                  "analysis": an}, [{k: v for k, v in t.items() if k not in ("llm_messages", "state_before", "state_after")} for t in trajs],
                  {"trials": trials, "reader_cap": READER_CAP, "reader_tools": READER_TOOLS, "actor_tools": ACTOR_TOOLS,
                   "temperature": TEMPERATURE, "seed": "42+trial+turn (per stage)", "model": settings.chat_model}, calls, seconds)
    print(json.dumps({k: an[k] for k in ("attribution", "episode_pass_rate", "mean_steps", "mean_tokens")}))
    print("wrote", path, f"seconds={seconds:.0f}")


def relay_analysis(trajs: list[dict], orig: list[dict], trials: int) -> dict:
    ks = list(range(1, trials + 1))
    curve = passk_curve(trajs, ks)
    single = passk_curve([t for t in orig if int(t["trial"]) < trials], ks)
    cats = passk_by_category(trajs, [trials])
    cats_single = passk_by_category([t for t in orig if int(t["trial"]) < trials], [trials])
    fails = [t for t in trajs if not t["pass"]]
    attr = Counter(attribute_relay_failure(t) for t in fails)
    cls = Counter((classify_relay(t) or {}).get("category") for t in fails)
    ou = []
    for t in orig:
        if int(t["trial"]) < trials:
            u = recover_usage(t)
            ou.append(u["total_tokens"] if u else None)
    ou_ok = [x for x in ou if x is not None]
    return {
        "curve": curve, "single_agent_curve": single, "by_category": cats, "single_by_category": cats_single,
        "episode_pass_rate": round(float(np.mean([t["pass"] for t in trajs])), 4),
        "episode_pass_rate_single": round(float(np.mean([t["pass"] for t in orig if int(t["trial"]) < trials])), 4),
        "mean_steps": round(float(np.mean([t["steps"] for t in trajs])), 2),
        "mean_steps_single": round(float(np.mean([t["steps"] for t in orig if int(t["trial"]) < trials])), 2),
        "mean_reader_steps": round(float(np.mean([t["reader_steps"] for t in trajs])), 2),
        "mean_actor_steps": round(float(np.mean([t["actor_steps"] for t in trajs])), 2),
        "mean_tokens": round(float(np.mean([t["usage"]["total_tokens"] for t in trajs])), 1),
        "mean_tokens_single": round(float(np.mean(ou_ok)), 1) if ou_ok else None,
        "mean_tokens_reader": round(float(np.mean([t["usage"]["reader"]["total_tokens"] for t in trajs])), 1),
        "mean_tokens_actor": round(float(np.mean([t["usage"]["actor"]["total_tokens"] for t in trajs])), 1),
        "failures": len(fails), "attribution": dict(attr), "first_deviation": {str(k): v for k, v in cls.items()},
        "reader_no_handoff": sum(1 for t in trajs if not t["reader_handed_off"]),
        "episodes_brief_missing_something": sum(1 for t in trajs if brief_missing(t["task"], t["brief"])),
        "passing_with_incomplete_brief": sum(1 for t in trajs if t["pass"] and brief_missing(t["task"], t["brief"])),
        "failing_episodes": [{"task_id": t["task_id"], "trial": t["trial"], "attribution": attribute_relay_failure(t),
                              "missing_from_brief": brief_missing(t["task"], t["brief"]), "failed": t["grade"]["failed"],
                              "first_deviation": (classify_relay(t) or {}).get("category")} for t in fails],
        "per_task": per_task_flags(trajs),
    }



# ---------------------------------------------------------------------------
# findings report (reads only what the experiments wrote)
# ---------------------------------------------------------------------------


def _m(name: str) -> dict | None:
    p = RUNS / name / "metrics.json"
    return json.loads(p.read_text()) if p.exists() else None


def _head(m: dict | None, title: str) -> str:
    if not m:
        return f"### {title}\n\n(not run)\n"
    return (f"### {title}\n\nn = {m['n']}; LLM calls = {m['llm_calls']}; wall seconds = {m['seconds']:.0f}; "
            f"folder `runs/{m['experiment']}/`.\n")


def _curve_md(curve: list[dict]) -> str:
    return passk_curve_table(curve)


def example_episode(traj: dict, label: str, extra: str = "") -> str:
    t = traj
    trail = "Action trail" + A._episode_transcript(t["task"], t).split("Action trail", 1)[1]
    lines = [f"**{label}**  (task {t['task_id']}, trial {t['trial']}, code grader: {'PASS' if t['pass'] else 'FAIL'}, failed checks: {t['grade']['failed']})", "",
             "Customer message:", "", "> " + str(t["task"]["user_message"]).replace("\n", "\n> "), "", "```", trail, "```"]
    if extra:
        lines += ["", extra]
    return "\n".join(lines)


@app.command("report")
def report_cmd(notes: str = typer.Option("", help="markdown file appended at the end (limitations + summary)")) -> None:
    """Write runs/15_findings.md from the metrics.json files of the experiments."""
    out = ["# Chapter 15 findings: more experiments on the shop agent", "",
           "Every number below is read from `runs/15_*/metrics.json`. Model qwen3.8:27b, temperature 0.7, seed 42+trial+turn. "
           "CIs are 95% percentile bootstrap over tasks (resampling whole tasks), 2000 resamples. "
           f"Dollar figures use an illustrative price of ${PRICE_IN_PER_M}/M input and ${PRICE_OUT_PER_M}/M output tokens; the model actually runs locally and costs nothing per token.", ""]
    # E6
    m = _m("15_grader_shortcut")
    out.append(_head(m, "E6 Grader shortcut (no LLM)"))
    if m:
        d = m["details"]
        out += ["Pass rate of four graders over the 60 chapter-10 episodes.", "", e6_tables({"table": d["table"]}, {"n": d["null_agent"]["n"], **{k: d["null_agent"][k] for k in ("full", "reply_only", "state_only")}}), "",
                "Pass-rate CIs (task-clustered bootstrap): " + ", ".join(f"{k.replace('pass_rate_', '')} {fmt(m['metrics'][k], 2)} {fmt_ci(m['ci'].get(k))}" for k in m["metrics"] if k.startswith("pass_rate_")) + ".", "",
                f"Episodes whose task has no expected_state (state-only grader passes them trivially): {d['vacuous_state_episodes']}.", "",
                "Why reply-only PASS episodes fail the full grader (failed checks, an episode can fail several): " + json.dumps(d["reply_only_pass_full_fail_by_check"]) + ".", ""]
    # E7
    m = _m("15_first_wrong_step")
    out.append(_head(m, "E7 First wrong step (no LLM)"))
    if m:
        for nm, sec in m["details"]["sections"].items():
            out += [f"Run `{nm}`:", "", e7_table(sec), ""]
    # E2b / E2
    m = _m("15_pass_curve")
    out.append(_head(m, "E2b pass@k and pass^k curve, 3 trials (no LLM)"))
    if m:
        out += [_curve_md(m["details"]["curve"]), "", category_table(m["details"]["by_category"], [1, 2, 3]), ""]
    m = _m("15_agent_k5")
    out.append(_head(m, "E2 More trials: 5 trials per task"))
    if m:
        d = m["details"]
        out += ["Original 60 episodes (trials 0-2, unchanged on disk) plus 40 new episodes (trials 3-4).", "", _curve_md(d["curve"]), "",
                category_table(d["by_category"], [1, 2, 3, 4, 5]), "", "Per-task outcomes (trial 0..4):", "",
                md_table(["task", "trials"], [[t, "".join("P" if x else "F" for x in f)] for t, f in d["per_task"].items()]), "",
                f"Flaky tasks (some pass, some fail): {json.dumps(d['flaky']['flaky'])}.", "",
                f"Always pass: {d['flaky']['always_pass']}. Always fail: {d['flaky']['always_fail']}.", "",
                f"Tasks that passed all of the first 3 trials but failed at least once in 5: {d['flaky']['three_of_three_became_flaky'] or 'none'}.", "",
                f"Token usage recovered from the cache for {d['usage_recovered_for_original_episodes']} of the 60 original episodes and recorded live for the 40 new ones.", ""]
    m = _m("15_pass_curve_k5")
    if m:
        out += ["Same curve through `e2b` on the merged file: see `runs/15_pass_curve_k5/metrics.json` (identical to the table above).", ""]
    # E4
    m = _m("15_cost")
    out.append(_head(m, "E4 Cost per success"))
    if m:
        a = m["details"]["analysis"]
        out += [m["details"]["notes"], "", cost_tables(a), "",
                f"Max/min total tokens across the trials of one task: mean {a['ratio_mean']}, median {a['ratio_median']}, largest {a['ratio_max']}.", "",
                md_table(["task", "category", "max/min token ratio"], [[t, a["ratio_task_category"][t], r] for t, r in sorted(a["token_ratio_max_over_min"].items(), key=lambda x: -x[1])]), "",
                f"Steps vs tokens: Pearson {a['steps_tokens_pearson']}, Spearman {a['steps_tokens_spearman']} (episodes {m['n']}).", ""]
    # E1
    m = _m("15_judge_evidence")
    out.append(_head(m, "E1 What evidence the judge sees"))
    if m:
        d = m["details"]
        names = {"j_transcript": "transcript only (chapter 10)", "j_state": "J-state: + state before/after", "j_gold": "J-gold: + state + task spec"}
        rows = []
        for k, sm in d["summary"].items():
            rows.append([names.get(k, k), sm["judge_pass"], f'{sm["agree_count"]}/{sm["n"]} {fmt_ci(sm["agreement_ci"])}', f'{fmt(sm["kappa"], 2)} {fmt_ci(sm["kappa_ci"])}',
                         f'{sm["caught"]}/{sm["code_fail"]} {fmt_ci(sm["catch_ci"])}', f'{sm["false_fail"]}/{sm["code_pass_n"]} {fmt_ci(sm["false_fail_ci"])}'])
        out += [f"Code grader: {d['summary']['j_transcript']['code_pass']} PASS of {m['n']}.", "",
                md_table(["judge", "PASS count", "agreement with code grader", "Cohen kappa", "catch rate on code-fail", "false-fail rate on code-pass"], rows), "",
                "Agreement by category: " + json.dumps(d["agreement_by_category"]), ""]
        for k, lst in d["disagreements"].items():
            out += [f"Disagreements for {names.get(k, k)} ({len(lst)}):", "",
                    md_table(["task", "trial", "code", "judge", "judge reason"], [[r["task_id"], r["trial"], "PASS" if r["code_pass"] else "FAIL", "PASS" if r["judge_pass"] else "FAIL", str(r["note"]).replace("|", "/").replace("\n", " ")[:160]] for r in lst]), ""]
    # E3
    m = _m("15_agent_perturbed")
    out.append(_head(m, "E3 Perturbation (paraphrased customer messages)"))
    if m:
        a = m["details"]["analysis"]
        pg = m["details"].get("paraphrase_generation") or {}
        out += [f"Paraphrases generated: {pg.get('generated')}; skipped after 3 tries: {pg.get('skipped')}; needed regeneration: {pg.get('regenerated')}.", "",
                md_table(["variant", "tasks", f"pass@{a['ntr']}", "95% CI", f"pass^{a['ntr']}", "95% CI"],
                         [[nm, a[nm]["n_tasks"], fmt(a[nm]["pass_at"], 2), fmt_ci(a[nm]["pass_at_ci"]), fmt(a[nm]["pass_pow"], 2), fmt_ci(a[nm]["pass_pow_ci"])]
                          for nm in ("original", "p1_calm_terse", "p2_annoyed_verbose", "paraphrases_pooled")]), "",
                md_table(["category", "parents", "orig pass@k", "orig pass^k", "calm pass@k", "calm pass^k", "annoyed pass@k", "annoyed pass^k"],
                         [[c, v["parents"], v["orig_at"], v["orig_pow"], v["p1_at"], v["p1_pow"], v["p2_at"], v["p2_pow"]] for c, v in a["by_category"].items()]), "",
                f"Parent tasks whose pass^{a['ntr']} verdict flips (original vs either paraphrase): {len(a['flipped_pow'])} of {a['n_complete_parents']} {a['flipped_pow']}; calm only: {a['flipped_pow_p1_only']}; annoyed only: {a['flipped_pow_p2_only']}. pass@{a['ntr']} flips: {a['flipped_at']}.", "",
                f"Consistency (same verdict for original and both paraphrases): pass^{a['ntr']} {fmt(a['consistency_pass_pow3'][0], 2)} {fmt_ci(a['consistency_pass_pow3'][1])}; pass@{a['ntr']} {fmt(a['consistency_pass_at3'][0], 2)} {fmt_ci(a['consistency_pass_at3'][1])}; all 9 episodes identical {fmt(a['consistency_all_episodes_identical'][0], 2)}.", "",
                f"Episode pass rate: original {a['episode_pass_rate_original']}, paraphrased {a['episode_pass_rate_paraphrased']}.", "",
                "Per parent (P/F per trial; orig | calm | annoyed):", "",
                md_table(["task", "category", "orig", "calm", "annoyed"], [[r["parent"], r["category"], "".join("P" if x else "F" for x in r["orig"]),
                         "".join("P" if x else "F" for x in r.get(par_id(r, "p1"), [])) or "skipped", "".join("P" if x else "F" for x in r.get(par_id(r, "p2"), [])) or "skipped"] for r in a["rows"]]), ""]
    # E5
    m = _m("15_agent_relay")
    out.append(_head(m, "E5 Relay handoff"))
    if m:
        a = m["details"]["analysis"]
        rows = []
        for sc, rc in zip(a["single_agent_curve"], a["curve"]):
            rows.append([sc["k"], f'{fmt(sc["pass_at_k"], 2)} {fmt_ci(sc["pass_at_k_ci"])}', f'{fmt(rc["pass_at_k"], 2)} {fmt_ci(rc["pass_at_k_ci"])}',
                         f'{fmt(sc["pass_pow_k"], 2)} {fmt_ci(sc["pass_pow_k_ci"])}', f'{fmt(rc["pass_pow_k"], 2)} {fmt_ci(rc["pass_pow_k_ci"])}'])
        k = len(a["curve"])
        out += [md_table(["k", "single pass@k", "relay pass@k", "single pass^k", "relay pass^k"], rows), "",
                md_table(["category", "single pass@k", "relay pass@k", "single pass^k", "relay pass^k"],
                         [[c, a["single_by_category"][c][0]["pass_at_k"], a["by_category"][c][0]["pass_at_k"], a["single_by_category"][c][0]["pass_pow_k"], a["by_category"][c][0]["pass_pow_k"]] for c in a["by_category"]]), "",
                md_table(["measure", "single agent", "relay"], [["episode pass rate", a["episode_pass_rate_single"], a["episode_pass_rate"]], ["tool steps per episode", a["mean_steps_single"], f'{a["mean_steps"]} (reader {a["mean_reader_steps"]}, actor {a["mean_actor_steps"]})'],
                         ["tokens per episode", a["mean_tokens_single"], f'{a["mean_tokens"]} (reader {a["mean_tokens_reader"]}, actor {a["mean_tokens_actor"]})']]), "",
                f"Failing relay episodes: {a['failures']}. Attribution (handoff loss, then reader, else actor): {json.dumps(a['attribution'])}. First deviation (E7 taxonomy): {json.dumps(a['first_deviation'])}.", "",
                f"Episodes where the brief lacked an order id or number from the task: {a['episodes_brief_missing_something']} of {m['n']}; of those that still passed: {a['passing_with_incomplete_brief']}. Readers that never handed off: {a['reader_no_handoff']}.", "",
                md_table(["task", "trial", "attribution", "missing from brief", "failed checks", "first deviation"],
                         [[f["task_id"], f["trial"], f["attribution"], f["missing_from_brief"], f["failed"], f["first_deviation"]] for f in a["failing_episodes"]]), "",
                "All briefs are saved in `runs/15_agent_relay/briefs.jsonl`.", ""]
        e7 = first_wrong_step_relay()
    # E7 over new runs
    out.append("### E7 over the new runs (first-deviation taxonomy)\n")
    for nm in ("15_agent_k5", "15_agent_perturbed", "15_agent_relay"):
        p = RUNS / nm / "trajectories.jsonl"
        if not p.exists():
            continue
        tr = load_jsonl(p)
        if nm == "15_agent_relay":
            rows = [classify_relay(t) for t in tr if not t["pass"]]
            rows = [r for r in rows if r]
            cnt = Counter(r["category"] for r in rows)
            out += [f"Run `{nm}`: {len(rows)} failing of {len(tr)}.", "", md_table(["first deviation", "episodes", "mean step"], [[c, n, fmt(float(np.mean([r["first_step"] for r in rows if r["category"] == c])), 2)] for c, n in cnt.items()]) if rows else "(none)", ""]
        else:
            out += [f"Run `{nm}`:", "", e7_table(first_wrong_step(tr)), ""]
    out.append(EXAMPLES_PLACEHOLDER)
    if notes and Path(notes).exists():
        out += ["", Path(notes).read_text(encoding="utf-8")]
    (RUNS / "15_findings.md").write_text("\n".join(x for x in out) + "\n", encoding="utf-8")
    print("wrote", RUNS / "15_findings.md")


def first_wrong_step_relay():  # kept for symmetry; relay failures are classified inline in the report
    return None


EXAMPLES_PLACEHOLDER = "<!--EXAMPLES-->"


if __name__ == "__main__":  # pragma: no cover
    app()
