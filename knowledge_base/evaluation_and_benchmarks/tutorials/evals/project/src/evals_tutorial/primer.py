"""Clean building blocks for the evals primer notebook.

Every function here does ONE thing and its name says what. The notebook
imports these instead of showing helper code, so each cell stays 2-5 lines:
the reader sees the IDEA (one function call), not the plumbing.

Only light dependencies: stdlib + numpy + scikit-learn (both already in
`pyproject.toml`). Live LLM calls go through `opencode_llm.OpencodeRunner`
(the opencode subscription, disk-cached, no Ollama).
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import numpy as np

from evals_tutorial.opencode_llm import OpencodeRunner


# -- locating the project ----------------------------------------------------
def project_root(start: str | Path | None = None) -> Path:
    """Find the tutorial `project/` dir from any cwd at, inside, or just above it."""
    here = Path(start or Path.cwd()).resolve()
    for cand in (here, *here.parents, here / "project"):
        if (cand / "data" / "tickets" / "tickets.jsonl").exists():
            return cand
    raise FileNotFoundError(f"could not find project/ above {here}")


# -- loading committed data ---------------------------------------------------
def load_tickets(root: str | Path) -> list[dict]:
    """All 80 customer tickets with their gold answers (dev 20 + test 60)."""
    root = Path(root)
    return [json.loads(line) for line in open(root / "data/tickets/tickets.jsonl")]


def load_handbook(root: str | Path) -> dict[str, str]:
    """The 12 policy documents, `{section_id: full text}`."""
    root = Path(root)
    return {p.stem: p.read_text() for p in sorted((root / "data/handbook").glob("*.md"))}


def load_human_labels(root: str | Path) -> list[dict]:
    """One hand-written grade per reply: pass/fail + failure modes (ch 03)."""
    root = Path(root)
    return [json.loads(line) for line in open(root / "data/labels/answer_v1.jsonl")]


def load_saved_reply(root: str | Path, run: str, ticket_id: str) -> str:
    """A reply recorded earlier, so the notebook works with zero live calls."""
    root = Path(root)
    trace = json.loads((root / "runs/traces" / run / f"{ticket_id}.json").read_text())
    out = trace["output"]
    return out if isinstance(out, str) else json.dumps(out)


def load_saved_triage(root: str | Path, run: str, ticket_id: str) -> dict:
    """A classification recorded earlier (`{category, priority, ...}`)."""
    root = Path(root)
    return json.loads((root / "runs/traces" / run / f"{ticket_id}.json").read_text())["output"]


def load_prompt(root: str | Path, name: str) -> str:
    """A versioned system prompt, e.g. `load_prompt(root, 'triage_v1')`."""
    root = Path(root)
    return (root / "src/evals_tutorial/prompts" / f"{name}.txt").read_text()


# -- live calls (subscription, cached; fall back to saved files offline) ------
def triage_live(root: str | Path, ticket_text: str, version: str = "v1") -> tuple[dict, bool]:
    """Classify one ticket through the opencode subscription. Returns (prediction, was_cached)."""
    from evals_tutorial import opencode_llm as backend

    llm = OpencodeRunner()
    misses_before = backend.usage_log["misses"]
    text = llm.chat(
        [
            {"role": "system", "content": load_prompt(root, f"triage_{version}")},
            {"role": "user", "content": ticket_text},
        ]
    )
    was_cached = backend.usage_log["misses"] == misses_before
    return json.loads(text[text.index("{"): text.rindex("}") + 1]), was_cached


def judge_one_claim(root: str | Path, ticket_text: str, handbook_excerpt: str, reply: str) -> tuple[str, str]:
    """Ask the subscription model: does the reply invent facts? Returns (verdict, critique).

    `verdict` is "pass" or "fail". One failure mode only — the simplest judge there is.
    """
    llm = OpencodeRunner()
    text = llm.chat(
        [
            {
                "role": "user",
                "content": (
                    "You grade ONE failure mode: UNSUPPORTED CLAIM "
                    "(a policy fact, number or rule NOT in the excerpts).\n"
                    f"TICKET: {ticket_text[:600]}\n"
                    f"EXCERPTS: {handbook_excerpt[:1500]}\n"
                    f"REPLY: {reply[:2000]}\n"
                    'Reply with ONLY JSON: {"verdict": "pass"|"fail", "critique": "<one sentence>"}',
                ),
            }
        ],
        max_tokens=300,
    )
    parsed = json.loads(text[text.index("{"): text.rindex("}") + 1])
    return parsed["verdict"], parsed.get("critique", "")


# -- level-1 metrics (pure code, no LLM) ---------------------------------------
def classification_accuracy(gold: list[str], predicted: list[str]) -> float:
    """Share of exact matches. Simple, but hides WHERE errors happen."""
    return sum(g == p for g, p in zip(gold, predicted)) / len(gold)


def classification_f1_macro(gold: list[str], predicted: list[str]) -> float:
    """F1 scored per category, then averaged — every category counts equally.

    Use this instead of accuracy when categories matter equally (ours do):
    accuracy lets big easy categories hide failures in small ones.
    """
    f1s = []
    for label in sorted(set(gold) | set(predicted)):
        true_pos = sum(1 for g, p in zip(gold, predicted) if g == label and p == label)
        false_pos = sum(1 for g, p in zip(gold, predicted) if g != label and p == label)
        false_neg = sum(1 for g, p in zip(gold, predicted) if g == label and p != label)
        denom = 2 * true_pos + false_pos + false_neg
        f1s.append(2 * true_pos / denom if denom else 0.0)
    return sum(f1s) / len(f1s)


def reply_check_rates(root: str | Path, run: str = "answer_v1") -> dict[str, float]:
    """Three deterministic checks over saved replies: nonempty, short enough, no banned promises."""
    root = Path(root)
    phrases = [
        line.split('"')[1]
        for line in open(root / "data/checks/forbidden_phrases.yaml")
        if line.strip().startswith('- "')
    ]
    saved = {
        path.stem: json.loads(path.read_text())["output"]
        for path in (root / "runs/traces" / run).glob("*.json")
    }
    tickets = {t["id"]: t for t in load_tickets(root)}
    test_ids = [tid for tid in saved if tickets[tid]["split"] == "test"]
    return {
        "nonempty": sum(1 for tid in test_ids if saved[tid].strip()) / len(test_ids),
        "max_words_150": sum(1 for tid in test_ids if len(saved[tid].split()) <= 150) / len(test_ids),
        "no_banned_promises": sum(
            1 for tid in test_ids if not any(ph in saved[tid].lower() for ph in phrases)
        ) / len(test_ids),
    }


def rouge_l_f(reference: str, hypothesis: str) -> float:
    """Word-overlap score (longest common subsequence F). High = similar wording.

    Regression detector, NOT a quality grade: a fluent but wrong reply can score high.
    """
    def words(text: str) -> list[str]:
        return [
            token.lower()
            for token in re.findall(r"\w+'?\w*|[^\s\w]", text or "")
            if token.isalnum() or token.isalpha()
        ]

    ref, hyp = words(reference), words(hypothesis)
    if not ref or not hyp:
        return 0.0
    prev = [0] * (len(ref) + 1)
    for word in hyp:
        cur = [0] * (len(ref) + 1)
        for j, other in enumerate(ref, 1):
            cur[j] = prev[j - 1] + 1 if word == other else max(prev[j], cur[j - 1])
        prev = cur
    longest = prev[-1]
    precision, recall = longest / len(hyp), longest / len(ref)
    return 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)


def rank_separation_auc(scores: list[float], human_pass: list[bool]) -> float:
    """How well a score separates good from bad replies (0.5 = coin flip, 1.0 = perfect).

    Answers: "if I sort by this score, do the good replies float to the top?"
    """
    good = [s for s, ok in zip(scores, human_pass) if ok]
    bad = [s for s, ok in zip(scores, human_pass) if not ok]
    wins = sum(1.0 if g > b else (0.5 if g == b else 0.0) for g in good for b in bad)
    return wins / (len(good) * len(bad))


def failure_mode_counts(labels: list[dict], tickets: dict[str, dict], split: str = "test") -> list[tuple[str, int]]:
    """Most common failure modes first — the list that tells you what to fix next."""
    return Counter(
        mode for row in labels if tickets[row["ticket_id"]]["split"] == split and not row["pass"] for mode in row["failure_modes"]
    ).most_common()


# -- level-2 statistics (pure code, no LLM) ------------------------------------
def confidence_interval_95(values: list[float], seed: int = 0) -> tuple[float, float]:
    """Range that holds the true average 95 times out of 100 (percentile bootstrap).

    Never quote a bare number again: `0.70, 95% CI [0.58, 0.82]` beats `0.70`.
    """
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, len(values), size=(2000, len(values)))
    dist = np.array([float(np.mean(np.asarray(values)[i])) for i in draws])
    return float(np.percentile(dist, 2.5)), float(np.percentile(dist, 97.5))


def paired_difference_ci(before: list[float], after: list[float], seed: int = 0) -> tuple[float, tuple[float, float]]:
    """Did version B really beat version A? Same tickets, resampled together.

    Returns (observed_difference, (low, high)). If the interval crosses zero,
    the "win" is noise — do not ship on it.
    """
    a = np.asarray(before, dtype=float)
    b = np.asarray(after, dtype=float)
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, len(a), size=(2000, len(a)))
    dist = np.array([float(np.mean(b[i] - a[i])) for i in draws])
    return float(np.mean(b - a)), (float(np.percentile(dist, 2.5)), float(np.percentile(dist, 97.5)))


def judge_agreement_kappa(human: list[bool], judge: list[bool]) -> float:
    """Agreement between judge and humans, corrected for lucky guesses (Cohen's kappa).

    0 = chance level, 1 = perfect. Below ~0.4 the judge is not a usable instrument.
    """
    n = len(human)
    observed = sum(h == j for h, j in zip(human, judge)) / n
    p_human = sum(human) / n
    p_judge = sum(judge) / n
    chance = p_human * p_judge + (1 - p_human) * (1 - p_judge)
    return (observed - chance) / (1 - chance) if chance < 1 else 1.0


# -- retrieval (pure code, local TF-IDF — no embedding server) -----------------
def retrieval_hit_and_recall(root: str | Path, top_k: int = 2, split: str = "test") -> dict[str, float]:
    """Grade the finder (not the writer): is the right handbook section in the top-k?

    hit@k = share of tickets with ANY gold section found. recall@k = share of gold
    sections found, averaged. Low numbers here mean: fix retrieval before touching prompts.
    """
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    root = Path(root)
    handbook = load_handbook(root)
    names = sorted(handbook)
    weighter = TfidfVectorizer(stop_words="english").fit([handbook[n] for n in names])
    section_vectors = weighter.transform([handbook[n] for n in names])
    tickets = [t for t in load_tickets(root) if t["split"] == split]
    hits = recalls = 0.0
    for ticket in tickets:
        sims = cosine_similarity(weighter.transform([ticket["text"]]), section_vectors)[0]
        top = [names[i] for i in np.argsort(-sims)[:top_k]]
        gold = ticket["gold"]["sections"]
        hits += any(g in top for g in gold)
        recalls += len(set(gold) & set(top)) / len(gold)
    return {f"hit@{top_k}": hits / len(tickets), f"recall@{top_k}": recalls / len(tickets)}


# -- composites the notebook calls in one line ---------------------------------
def overall_judge_kappa(root: str | Path, split: str = "test") -> tuple[float, float, int]:
    """Judge-vs-human scorecard on saved grades: (accuracy, kappa, n).

    Accuracy says "how often they agree". Kappa subtracts lucky guesses.
    """
    root = Path(root)
    rows = [
        json.loads(line)
        for line in open(root / "runs/05_judge_overall/predictions.jsonl")
        if json.loads(line)["split"] == split
    ]
    human = [r["true_pass"] for r in rows]
    judge = [r["pred_pass"] for r in rows]
    return sum(h == j for h, j in zip(human, judge)) / len(rows), judge_agreement_kappa(human, judge), len(rows)


def answer_v1_vs_v2(root: str | Path) -> tuple[float, float, float, tuple[float, float]]:
    """Judge pass rate for prompt v1, for v2, their difference, and its 95% CI.

    Same judge, same tickets — only the prompt changed. If the CI crosses zero,
    v2 did not really win.
    """
    root = Path(root)

    def rates(exp: str) -> dict[str, bool]:
        return {
            r["ticket_id"]: r["pred_pass"]
            for r in (json.loads(line) for line in open(root / "runs" / exp / "predictions.jsonl"))
            if r["split"] == "test"
        }

    v1, v2 = rates("05_judge_overall"), rates("07_answer_v2_judged_overall")
    common = sorted(set(v1) & set(v2))
    before = [1.0 if v1[tid] else 0.0 for tid in common]
    after = [1.0 if v2[tid] else 0.0 for tid in common]
    delta, ci = paired_difference_ci(before, after)
    return float(np.mean(before)), float(np.mean(after)), delta, ci


# -- the one results table ------------------------------------------------------
def mini_results(root: str | Path) -> list[tuple[str, str]]:
    """Key experiments as `experiment: primary = value` lines, read from metrics.json."""
    root = Path(root)
    out = []
    for exp in ["04_triage_v1", "04_checks_answer_v1", "05_judge_overall", "07_ab_answer_v2_vs_v1", "08_retrieval_answer_v1"]:
        path = root / "runs" / exp / "metrics.json"
        if not path.exists():
            out.append((exp, "—"))
            continue
        record = json.loads(path.read_text())
        metrics = record.get("metrics", {})
        primary = record.get("details", {}).get("primary", next(iter(metrics)))
        out.append((exp, f"{primary} = {metrics.get(primary):.3f}"))
    agent = root / "runs/10_agent_v1/metrics.json"
    if agent.exists():
        record = json.loads(agent.read_text())
        out.append(("10_agent_v1", f"pass^3 = {record.get('pass_pow_k'):.2f}"))
    return out


# -- notebook-facing wrappers: hide try/except and list plumbing ---------------
def load_reference_grades(root: str | Path) -> list[dict]:
    """One grade per reply from the reference-aware grader (a model that sees the
    gold answer, standing in for a human expert; 12 grades were checked by hand)."""
    return load_human_labels(root)


def load_reference_grade(root: str | Path, ticket_id: str) -> dict:
    """The saved reference grade for one ticket: `{pass, failure_modes, note}`."""
    return next(r for r in load_reference_grades(root) if r["ticket_id"] == ticket_id)


def triage_once(root: str | Path, ticket: dict) -> tuple[str, str]:
    """Sort one ticket into a category, live if the network allows.

    Returns (category, how) where `how` is "live", "live (cached)" or
    "saved copy (offline)" so the reader always knows which one they got.
    """
    try:
        prediction, was_cached = triage_live(root, ticket["text"])
        return prediction["category"], "live (cached)" if was_cached else "live"
    except Exception:
        return load_saved_triage(root, "triage_v1", ticket["id"])["category"], "saved copy (offline)"


def _key_term(fact: str) -> str:
    """The one word that must appear for a fact to count as mentioned: its first number, else its first long word."""
    numbers = re.findall(r"\d+%?", fact)
    if numbers:
        return numbers[0]
    return next(w.lower() for w in re.findall(r"[A-Za-z]+", fact) if len(w) > 3)


def missing_required_facts(reply: str, answer_points: list[str]) -> list[str]:
    """Which required facts does the reply never mention? A keyword check, nothing smarter."""
    return [fact for fact in answer_points if _key_term(fact) not in reply.lower()]


def judge_once(root: str | Path, ticket: dict, reply: str) -> tuple[str, str, str]:
    """Model-grade one reply for invented facts, live if the network allows.

    Returns (verdict, critique, how); offline it returns the saved reference grade instead.
    """
    handbook = load_handbook(root)
    excerpt = "\n\n".join(handbook[s] for s in ticket["gold"]["sections"])
    try:
        verdict, critique = judge_one_claim(root, ticket["text"], excerpt, reply)
        return verdict, critique, "live judge"
    except Exception:
        grade = load_reference_grade(root, ticket["id"])
        return ("pass" if grade["pass"] else "fail"), grade["note"], "saved reference grade (offline)"


def load_test_triage(root: str | Path, run: str = "triage_v1") -> tuple[list[str], list[str]]:
    """Gold categories and the app's saved predictions for the 60 test tickets, aligned."""
    test = [t for t in load_tickets(root) if t["split"] == "test"]
    gold = [t["gold"]["category"] for t in test]
    predicted = [load_saved_triage(root, run, t["id"])["category"] for t in test]
    return gold, predicted


def reference_grade_summary(root: str | Path, split: str = "test") -> tuple[int, int, list[tuple[str, int]]]:
    """(replies that pass, replies graded, failure modes most common first) on one split."""
    tickets = {t["id"]: t for t in load_tickets(root)}
    grades = [g for g in load_reference_grades(root) if tickets[g["ticket_id"]]["split"] == split]
    return sum(g["pass"] for g in grades), len(grades), failure_mode_counts(grades, tickets, split)


def similarity_separation_auc(root: str | Path, run: str = "answer_v1", split: str = "test") -> float:
    """How well word overlap with the gold answer separates passing from failing replies (AUC)."""
    tickets = {t["id"]: t for t in load_tickets(root)}
    grades = [g for g in load_reference_grades(root) if tickets[g["ticket_id"]]["split"] == split]
    scores = [
        rouge_l_f(" ".join(tickets[g["ticket_id"]]["gold"]["answer_points"]), load_saved_reply(root, run, g["ticket_id"]))
        for g in grades
    ]
    return rank_separation_auc(scores, [g["pass"] for g in grades])


def judge_scorecard(root: str | Path, split: str = "test") -> dict[str, float]:
    """Judge vs reference grades, as counts a reader can check by hand.

    Keys: n, reference_pass, judge_pass, agree, bad_total, bad_caught, kappa.
    """
    rows = [
        json.loads(line)
        for line in open(Path(root) / "runs/05_judge_overall/predictions.jsonl")
        if json.loads(line)["split"] == split
    ]
    reference = [r["true_pass"] for r in rows]
    judge = [r["pred_pass"] for r in rows]
    return {
        "n": len(rows),
        "reference_pass": sum(reference),
        "judge_pass": sum(judge),
        "agree": sum(h == j for h, j in zip(reference, judge)),
        "bad_total": sum(not h for h in reference),
        "bad_caught": sum((not h) and (not j) for h, j in zip(reference, judge)),
        "kappa": judge_agreement_kappa(reference, judge),
    }


def retrieval_failure_split(root: str | Path) -> dict[str, int]:
    """Of the replies that failed, how many failed because the wrong section was found? Read from the ch 08 run."""
    record = json.loads((Path(root) / "runs/08_retrieval_answer_v1/metrics.json").read_text())
    return record["details"]["failure_split"]
