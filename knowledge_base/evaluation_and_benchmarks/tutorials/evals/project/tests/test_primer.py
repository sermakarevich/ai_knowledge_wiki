"""Tests for the primer helpers (CPU, no network; live calls never made here)."""

from evals_tutorial import primer as P


def test_accuracy_and_f1_macro():
    gold = ["a", "a", "b", "b"]
    assert P.classification_accuracy(gold, gold) == 1.0
    assert P.classification_f1_macro(gold, gold) == 1.0
    # accuracy hides the failed class, macro-F1 does not
    pred = ["a", "a", "a", "a"]
    assert P.classification_accuracy(gold, pred) == 0.5
    assert P.classification_f1_macro(gold, pred) < 0.5


def test_rouge_identical_is_one_empty_is_zero():
    assert P.rouge_l_f("the cat sat", "the cat sat") == 1.0
    assert P.rouge_l_f("", "the cat sat") == 0.0
    assert 0.0 < P.rouge_l_f("the cat sat", "the cat ran") < 1.0


def test_auc_perfect_is_one():
    assert P.rank_separation_auc([0.9, 0.8, 0.2, 0.1], [True, True, False, False]) == 1.0
    assert P.rank_separation_auc([0.1, 0.2, 0.8, 0.9], [True, True, False, False]) == 0.0


def test_kappa_perfect_is_one_chance_is_zero():
    assert P.judge_agreement_kappa([True, False], [True, False]) == 1.0
    # judge says "pass" to everything on a 50/50 set: zero beyond chance
    assert P.judge_agreement_kappa([True, True, False, False], [True] * 4) == 0.0


def test_ci_contains_the_mean():
    lo, hi = P.confidence_interval_95([1.0] * 42 + [0.0] * 18)
    assert lo < 0.7 < hi and 0.0 <= lo <= hi <= 1.0


def test_paired_ci_zero_delta_crosses_zero():
    delta, (lo, hi) = P.paired_difference_ci([1.0, 0.0] * 30, [1.0, 0.0] * 30)
    assert delta == 0.0 and lo <= 0.0 <= hi
