---
type: index
title: OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED
description: Sharp deterministic (n^-r/d) and randomized (n^-r/d-1/2+(1/p-1/2)_+) quadrature orders for weighted Sobolev and Besov classes with Jacobi weight on the ball.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-14T12:09:08Z'
sources:
- id: original
  resource: https://arxiv.org/abs/2201.06709
- id: local-copy
  resource: source/source.md
tags:
- numerical-integration
- randomized-algorithms
- Sobolev-spaces
- Jacobi-weight
---

# OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED

This folder distills the paper on optimal randomized quadrature for weighted Sobolev and Besov classes with Jacobi weight on the unit ball. The headline result is deterministic order `n^-r/d` versus randomized order `n^-r/d-1/2+(1/p-1/2)_+`, with randomization helping exactly when `p > 1`. Start with the summary, then move through beginner to expert before using the wiki pages for proofs and references.

## How to work through this

Read [summary](summary.md) (~2 min) for the TL;DR and main orders, then [beginner](beginner.md) (~5 min) for a plain-words picture of the fixed-point plus random-correction method. Continue with [intermediate](intermediate.md) (~10 min) for the deterministic versus randomized setup, filtered hyperinterpolation, and control-variate argument, then [expert](expert.md) (~10 min) for claims-versus-evidence, novelty, and limits. Finish with the wiki pages in order for the section-by-section proofs and bibliography.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, main ideas, key findings, and authors.
- [beginner](beginner.md) — Plain-words account of the ball, weight, smooth classes, and two-part estimator.
- [intermediate](intermediate.md) — Problem setup, six main ideas, hyperinterpolation mechanism, and application guidance.
- [expert](expert.md) — Sharp-rates assessment: what is new, what is transported, weaknesses, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-optimal-randomized-quadrature-weighted-sobolev.md) | Problem statement, deterministic vs randomized settings, six-item literature survey, Jacobi weight, and Theorems 1.1-1.2. |
| [02](wiki/02-function-spaces-remark.md) | Randomization gain by p-range, Sobolev/Besov definitions, filtered operator V_L, and Theorem 3.1 statement. |
| [03](wiki/03-weighted-spaces-remark.md) | Lemmas 3.3-3.4, Theorem 3.1 proof, optimal recovery Theorem 3.5, Theorem 1.1 proof, and Section 4 opening. |
| [04](wiki/04-lemma-4-1-lp-case.md) | Lemma 4.1 Monte Carlo estimate, control-variate upper bound (4.1), and Bakhvalov-Novak bump lower bound (5.1). |
| [05](wiki/05-references-weighted-quadrature.md) | Closing bibliography [21]-[43] and author affiliations; no theorems. |

## Original Source

- arXiv: [https://arxiv.org/abs/2201.06709](https://arxiv.org/abs/2201.06709)
- Local copy: [source/source.md](source/source.md)
