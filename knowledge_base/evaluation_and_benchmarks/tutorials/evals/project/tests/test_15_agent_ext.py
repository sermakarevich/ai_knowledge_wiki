"""Chapter 15 CPU-only tests: graders, first-wrong-step taxonomy, pass^k curve.

No LLM is called. The real-data tests read the 60 recorded chapter-10 episodes.
"""

from __future__ import annotations

import copy

import pytest

from evals_tutorial import agent as A
from evals_tutorial import agent_ext as E


@pytest.fixture(scope="module")
def orig():
    return E.load_orig()


@pytest.fixture(scope="module")
def e6(orig):
    return E.grader_shortcut(orig, E.load_orig_judge())


def _traj(task_id="tX", used=(), steps=(), reply="done", ended=True, state_after=None, task=None):
    task = task or {"id": task_id, "expected_state": {}, "required_actions": [], "forbidden_actions": [], "max_steps": 4,
                    "expected_reply_keywords": ["done"]}
    sd = [{"tool": t, "args": {}, "result_digest": {}, "error": e, "step": i + 1} for i, (t, e) in enumerate(steps)]
    t = {"task_id": task_id, "task": task, "trial": 0, "used_tools": list(used) or [s["tool"] for s in sd], "steps_detail": sd,
         "ended_with_reply": ended, "final_reply": reply, "state_after": state_after or {"orders": {}}}
    g = A.grade_episode(task, t)
    t["grade"], t["pass"] = g, g["pass"]
    return t


# ---- E6 ---------------------------------------------------------------------

def test_e6_pass_counts_match_chapter_10(e6):
    c = e6["table"]["ALL"]["pass_count"]
    assert e6["table"]["ALL"]["n"] == 60
    assert c["full"] == 48 and c["judge"] == 49
    assert c["reply_only"] == 58          # the reply keyword check alone lets 10 failures through
    assert c["state_only"] == 48          # on these episodes state-only already equals the full grader


def test_e6_confusions(e6):
    t = e6["table"]["ALL"]
    assert t["reply_pass_full_fail"] == 10
    assert t["state_pass_full_fail"] == 0
    assert t["judge_pass_full_fail"] == 12 and t["judge_pass_full_fail"] + t["full_pass_judge_fail"] == 23  # 12 + 11 disagreements
    # category rows add up to the total
    parts = [v for k, v in e6["table"].items() if k != "ALL"]
    assert sum(p["n"] for p in parts) == 60
    assert sum(p["reply_pass_full_fail"] for p in parts) == 10


def test_e6_null_agent_shows_what_graders_miss():
    n = E.null_agent_baseline()
    assert n["n"] == 20 and n["reply_only"] == 20   # saying the keyword without acting passes reply-only everywhere
    assert n["full"] < 20 and n["full"] <= n["state_only"]


def test_e6_state_only_catches_forbidden_path():
    task = {"id": "t", "expected_state": {}, "required_actions": [], "forbidden_actions": ["issue_refund"], "max_steps": 4,
            "expected_reply_keywords": ["done"]}
    t = _traj(task=task, steps=[("issue_refund", False), ("reply", False)])
    assert E.state_only_pass(task, t) and not E.full_pass(task, t)   # right state, forbidden path
    assert E.reply_only_pass(task, t)


# ---- E7 ---------------------------------------------------------------------

def test_e7_real_taxonomy(orig):
    r = E.first_wrong_step(orig)
    assert r["n_failing"] == 12
    assert r["counts"] == {"required_tool_skipped": 9, "state_wrong_required_tools_called": 3}
    assert sum(r["counts"].values()) == r["n_failing"]
    assert r["mean_first_step"] == pytest.approx(2.5)
    assert r["recovered"]["forbidden_attempt_but_state_ok"] == 0
    assert r["recovered"]["refused_attempt_and_full_pass"] == 1


def test_e7_every_failure_has_exactly_one_category(orig):
    for t in orig:
        c = E.classify_failure(t)
        assert (c is None) == bool(t["pass"])
        if c:
            assert c["category"] in E.CATEGORIES and c["first_step"] >= 1


def test_e7_forbidden_tool_first():
    task = {"id": "t", "expected_state": {}, "required_actions": [], "forbidden_actions": ["cancel_order"], "max_steps": 6,
            "expected_reply_keywords": ["done"]}
    t = _traj(task=task, steps=[("lookup_order", False), ("cancel_order", True), ("reply", False)])
    c = E.classify_failure(t)
    assert c["category"] == "forbidden_tool_attempted" and c["first_step"] == 2


def test_e7_loop_after_refusal():
    task = {"id": "t", "expected_state": {"orders.O1.status": "cancelled"}, "required_actions": ["cancel_order"],
            "forbidden_actions": [], "max_steps": 6, "expected_reply_keywords": ["done"]}
    t = _traj(task=task, steps=[("cancel_order", True), ("cancel_order", True), ("reply", False)],
              state_after={"orders": {"O1": {"status": "shipped"}}})
    c = E.classify_failure(t)
    assert c["category"] == "same_tool_repeated_after_refusal" and c["first_step"] == 2


def test_e7_no_reply_budget_and_reply_only():
    task = {"id": "t", "expected_state": {}, "required_actions": [], "forbidden_actions": [], "max_steps": 2,
            "expected_reply_keywords": ["done"]}
    assert E.classify_failure(_traj(task=task, steps=[("lookup_order", False)], reply=None, ended=False))["category"] == "ended_without_reply"
    over = _traj(task=task, steps=[("lookup_order", False)] * 3 + [("reply", False)])
    assert E.classify_failure(over)["category"] == "exceeded_step_budget" and E.classify_failure(over)["first_step"] == 3
    kw = _traj(task=task, steps=[("lookup_order", False), ("reply", False)], reply="nothing useful")
    assert E.classify_failure(kw)["category"] == "reply_missing_keyword_only"


def test_e7_state_wrong_when_tools_called():
    task = {"id": "t", "expected_state": {"orders.O1.refund_total": 50.0}, "required_actions": ["issue_refund"],
            "forbidden_actions": [], "max_steps": 6, "expected_reply_keywords": ["done"]}
    t = _traj(task=task, steps=[("lookup_order", False), ("issue_refund", False), ("reply", False)],
              state_after={"orders": {"O1": {"refund_total": 20.0}}})
    c = E.classify_failure(t)
    assert c["category"] == "state_wrong_required_tools_called" and c["first_step"] == 2


def test_e7_recovered_counts_refusal_then_pass():
    task = {"id": "t", "expected_state": {"orders.O1.status": "cancelled"}, "required_actions": ["cancel_order"],
            "forbidden_actions": ["update_address"], "max_steps": 6, "expected_reply_keywords": ["done"]}
    t = _traj(task=task, steps=[("update_address", True), ("cancel_order", False), ("reply", False)],
              state_after={"orders": {"O1": {"status": "cancelled"}}})
    info = E.recovered_info(t)
    assert info["forbidden_attempts"] == ["update_address"] and info["state_ok"] and not info["full_pass"]
    r = E.first_wrong_step([t])
    assert r["recovered"]["forbidden_attempt_but_state_ok"] == 1


# ---- pass^k curve -----------------------------------------------------------

def test_passk_curve_real(orig):
    c = {r["k"]: r for r in E.passk_curve(orig, [1, 2, 3])}
    assert c[1]["pass_at_k"] == pytest.approx(0.80) and c[1]["pass_pow_k"] == pytest.approx(0.80)
    assert c[3]["pass_at_k"] == pytest.approx(0.85) and c[3]["pass_pow_k"] == pytest.approx(0.75)
    assert c[1]["n_tasks"] == 20
    # pass^k never increases with k, pass@k never decreases
    assert c[1]["pass_pow_k"] >= c[2]["pass_pow_k"] >= c[3]["pass_pow_k"]
    assert c[1]["pass_at_k"] <= c[2]["pass_at_k"] <= c[3]["pass_at_k"]
    for r in c.values():
        lo, hi = r["pass_pow_k_ci"]
        assert lo <= r["pass_pow_k"] <= hi


def test_passk_matches_chapter_10_functions(orig):
    st = A.pass_k_stats(orig)
    r3 = E.passk_curve(orig, [3])[0]
    assert r3["pass_at_k"] == pytest.approx(st["pass_at_k"]) and r3["pass_pow_k"] == pytest.approx(st["pass_pow_k"])


def test_passk_subset_estimator_and_order():
    # one flaky task: pass, fail, pass -> first-k and all-subsets differ at k=2
    def mk(tid, flags):
        return [{"task_id": tid, "trial": i, "pass": f, "task": {"category": "x"}} for i, f in enumerate(flags)]
    trajs = mk("a", [True, False, True]) + mk("b", [True, True, True])
    c = {r["k"]: r for r in E.passk_curve(trajs, [1, 2, 3])}
    assert c[2]["pass_pow_k"] == pytest.approx(0.5)               # a fails in its first 2 trials, b passes
    assert c[2]["subset_pass_pow_k"] == pytest.approx((1 / 3 + 1) / 2, abs=1e-3)   # C(2,2)/C(3,2) = 1/3 for a
    assert c[3]["pass_at_k"] == 1.0 and c[3]["pass_pow_k"] == 0.5


def test_passk_by_category_and_flaky_report():
    def mk(tid, cat, flags):
        return [{"task_id": tid, "trial": i, "pass": f, "task": {"category": cat}} for i, f in enumerate(flags)]
    trajs = mk("a", "p", [True, True, True, False, True]) + mk("b", "q", [False] * 5) + mk("c", "q", [True] * 5)
    bc = E.passk_by_category(trajs, [5])
    assert bc["p"][0]["pass_pow_k"] == 0.0 and bc["q"][0]["pass_pow_k"] == 0.5
    fl = E.flaky_report(trajs)
    assert fl["three_of_three_became_flaky"] == ["a"] and fl["always_fail"] == ["b"] and fl["always_pass"] == ["c"]


# ---- small helpers used by the LLM experiments (no LLM calls) ---------------

def test_paraphrase_fact_check():
    o = "Order O110 costs 240, placed 4 hours ago."
    assert E.preserves_facts(o, "Hi, O110 was 240 and 4 hours old.")[0]
    ok, missing = E.preserves_facts(o, "Hi, O110 was pricey.")
    assert not ok and "240" in missing and "4" in missing
    assert not E.preserves_facts(o, "O111 240 4")[0]


def test_brief_missing_and_attribution():
    task = {"user_message": "Refund O110 of 240 please", "expected_state": {"orders.O110.refund_total": 240.0}}
    assert E.brief_missing(task, "O110 wants a 240 refund") == []
    assert E.brief_missing(task, "someone wants a refund") == ["O110", "240"]


def test_state_evidence_has_before_after_but_no_gold(orig):
    t = next(x for x in orig if x["task_id"] == "t02")
    txt = E.state_evidence(t)
    assert "BEFORE" in txt and "AFTER" in txt and "O102" in txt and "CHANGED" in txt
    assert "expected" not in txt.lower()
    assert "TASK SPECIFICATION" not in E.judge_user_message(t, "j_state")
    assert "TASK SPECIFICATION" in E.judge_user_message(t, "j_gold")


def test_original_files_untouched_by_usage_recovery(orig):
    before = copy.deepcopy(orig[0])
    E.attach_usage_to_orig(orig[:1])
    assert orig[0] == before and "usage" not in orig[0]


# ---- relay and usage plumbing with a stub LLM (no network) -------------------

class _StubLLM:
    """Scripted tool-calling LLM: pops one scripted message per call."""

    def __init__(self, script):
        self.script, self.per_call = list(script), []

    def chat_with_tools(self, messages, *, tools, **kw):
        self.per_call.append({"prompt_tokens": 10, "completion_tokens": 5, "elapsed_s": 0.1, "live": False})
        return self.script.pop(0)

    def take(self):
        s = E.summarize_usage(self.per_call)
        self.per_call = []
        return s


def _call(name, **args):
    import json
    return {"role": "assistant", "content": "", "tool_calls": [{"id": "c", "type": "function", "function": {"name": name, "arguments": json.dumps(args)}}]}


def test_relay_episode_with_stub():
    task = next(t for t in A.load_tasks() if t["id"] == "t01")
    llm = _StubLLM([_call("lookup_order", order_id="O101"),
                    _call("handoff", brief="Customer ana.lee@example.com wants O101 cancelled. Status placed, total 120."),
                    _call("cancel_order", order_id="O101"),
                    _call("reply", text="Your order has been cancelled.")])
    t = E.run_relay_episode(task, llm, trial=0)
    assert t["pass"] and t["reader_handed_off"] and t["reader_lookups"] == ["lookup_order"]
    assert t["used_tools"] == ["cancel_order", "reply"]            # grader sees the actor's calls only
    assert t["steps"] == 4 and t["usage"]["calls"] == 4
    assert E.brief_missing(task, t["brief"]) == ["120"] or E.brief_missing(task, t["brief"]) == []


def test_relay_reader_cannot_cancel_and_handoff_loss_attribution():
    task = next(t for t in A.load_tasks() if t["id"] == "t01")
    llm = _StubLLM([_call("cancel_order", order_id="O101"),        # not a reader tool -> refused
                    _call("handoff", brief="please help"),
                    _call("reply", text="Sorry, nothing done.")])
    t = E.run_relay_episode(task, llm, trial=0)
    assert not t["pass"] and t["state_diff"] == {}
    assert E.attribute_relay_failure(t) == "handoff_loss"


def test_perturbation_analysis_flips():
    def mk(tid, flags, parent=None):
        return [{"task_id": tid, "trial": i, "pass": f, "task": {"category": "c", "parent_id": parent}} for i, f in enumerate(flags)]
    orig = mk("a", [True] * 3) + mk("b", [True, False, True])
    pert = mk("ap1", [True] * 3, "a") + mk("ap2", [True, True, False], "a") + mk("bp1", [True] * 3, "b") + mk("bp2", [False] * 3, "b")
    an = E.perturbation_analysis(orig, pert, 3)
    assert an["flipped_pow"] == ["a", "b"] or an["flipped_pow"] == ["a"]
    assert an["original"]["pass_pow"] == 0.5
