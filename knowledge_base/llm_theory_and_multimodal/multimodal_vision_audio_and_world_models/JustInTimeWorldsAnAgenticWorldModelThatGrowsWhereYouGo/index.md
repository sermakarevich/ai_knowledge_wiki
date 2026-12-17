---
type: index
title: "Just-in-Time Worlds: An Agentic World Model That Grows Where You Go"
description: "Folder index for Just-in-Time Worlds (JiT-World), an agentic world model that builds a persistent, explorable world just in time as the user moves through it, separating agent-maintained 3D box state and NPC behaviour from box-conditioned streaming video rendering."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:46Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.22951
  - id: local-copy
    resource: source/source.md
tags:
  - world-models
  - agentic-systems
  - video-generation
  - just-in-time-worlds
  - spatial-interfaces
---

# Just-in-Time Worlds: An Agentic World Model That Grows Where You Go

JiT-World builds a persistent place just in time as a person moves through it, instead of making the whole place in advance. Coding agents and a shared world engine keep each object's identity, description, 3D box, and interaction state, plan new regions ahead of the person, and run user and NPC actions even out of sight, while a streaming video model renders each short clip only from the projected 2D boxes, text, and earlier clips retrieved by camera pose. This folder collects a short summary, three levels of reading, and detailed wiki pages on the box interface, streaming generation, history retrieval, evaluation, references, and supplement behind that claim.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence and limitations. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: the box interface, the persistent world engine, just-in-time construction and out-of-sight NPC behaviour, headline results, and future directions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses, with the box-versus-mesh cost and times in accessible form.
- [Intermediate](intermediate.md) — Detailed explanation of the three requirements, the five main ideas, the per-block loop, evidence, and how to apply the state/render split.
- [Expert](expert.md) — Critical assessment of claims versus evidence, what is genuinely new versus repackaged, weaknesses and blind spots, applicability, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-just-in-time-worlds-overview.md) | Title page, Abstract, Introduction, Related Work (§§2.1–2.3), and the opening of Method: agents specify 3D boxes and NPC programs on demand, a world engine executes them and projects boxes to 2D, and a streaming video model renders from boxes, text, and pose-retrieved history. |
| [02](wiki/02-box-interface-method-and-streaming-generation.md) | §3.1–3.4: boxes as an interface for spatial intent, the box-centric framework and persistent world state, exploration-driven construction and out-of-sight NPC interaction, and box-conditioned streaming generation with joint regional and temporal masked attention. |
| [03](wiki/03-retrieving-visual-history-from-world-coordinates.md) | Retrieving visual history by camera pose, plus §4 Experiments through §4.5: implementation and three-stage training, main results on 30 scenes, box-versus-mesh cost, out-of-sight dynamics, and box-conditioning and history-retrieval ablations. |
| [04](wiki/04-history-retrieval-evaluation-and-ablations.md) | History-retrieval visual-consistency evaluation (Tab. 4), §5 Conclusion, Limitations, and opening References [1]–[38] (partial): pose-based retrieval best on all four consistency metrics, and the box interface over persistent 3D state as the paper's conclusion. |
| [05](wiki/05-references.md) | References continuation only: tail of the InternVL3.5 entry and references [39]–[55] on world models, video generation, 3D scenes, and related multimodal methods, with no new argument or results. |
| [06](wiki/06-supplementary-material.md) | Supplementary Material §§A–F (Tables S1–S2, Figures S1–S10): controlled out-of-sight NPC persistence, box construction cost and layout quality versus coarse meshes, the mesh follow-versus-correct ambiguity, video timing, and camera control from 2D boxes alone. |

## Original Source

- Original paper: [Just-in-Time Worlds: An Agentic World Model That Grows Where You Go](https://arxiv.org/pdf/2612.22951) (arXiv, 2026).
- Local copy: [source/source.md](source/source.md).
