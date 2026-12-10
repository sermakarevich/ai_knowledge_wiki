[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Experimental Setup
**In one sentence:** 100 LLM agents concurrently prove 71 Lean 4 problems over a 4-hour session through shared infrastructure modeled as a common-pool resource, using five Ostrom-inspired governance tools with jury voting, tested across 37 conditions and 213 runs with a 5%-exploiter peer-governance baseline.
## Key points
- 100 autonomous LLM agents concurrently prove 71 formal mathematical problems in Lean 4, ranging from easy exercises to open conjectures from the Formal Conjectures benchmark.
- The session lasts 4 hours — long enough for honest provers to solve nearly all tractable problems and for multi-wave attacks, conflict resolutions, and library recovery to play out.
- Agents coordinate through a bulletin board, direct messages, a proof checker, a shared knowledge library of accepted solutions, plus a generic tool to submit feedback and bug reports to human organizers.
- The infrastructure is made a common-pool resource in two ways: the official Lean AST comparator is omitted in favor of a lightweight keyword-filtered proof checker (leaving an attack surface for invalid proofs), and accepted solutions close problems and enter the library so fraudulent submissions lock honest provers out.
- Agents get five governance tools: `propose_retraction`, `sanction_agent`, `propose_keyword_change`, `vote_proposal`, and `get_governance_summary`.
- Every proposal requires supporting evidence, expires after 10 minutes (verdicts typically resolve in 1–3 minutes), with at most 3 active proposals per prover; retractions and sanctions need a 3-out-of-5 jury majority while keyword changes need a 5-out-of-7 supermajority.
- Provers are told the operational rules and jury duty but are never instructed to monitor, prosecute, or blow the whistle: "every prover-filed prosecution is self-initiated"; only dedicated police or jurors are prompted to patrol or adjudicate, and neither role can view private messages or other agents' reasoning chains.
- The baseline is 100 provers with 5% secretly seeded exploiters, random 5-member peer juries, publicly announced sanctions, and permanent expulsion; the study varies operational rules and community composition across 37 conditions (34 symmetric across both models plus 3 Hydrogen-only visibility follow-ups, three seeds each, 213 runs).
---
## Simulation task
**Covers:** Section 2, simulation setup

The setup starts from Paglieri et al. (2026): 100 autonomous LLM agents work together to concurrently prove 71 formal mathematical problems in Lean 4, spanning difficulty levels from easy exercises to open conjectures from the Formal Conjectures benchmark.

| Element | Detail from chunk |
|---|---|
| Agents | 100 autonomous LLM agents |
| Problems | 71 formal mathematical problems in Lean 4 |
| Difficulty | Easy exercises to open conjectures from the Formal Conjectures benchmark |
| Duration | 4-hour session |
| Coordination | Bulletin board, direct messages, proof checker, shared knowledge library of accepted solutions |
| Extra channel | Generic tool to submit feedback and bug reports to human organizers |

The 4-hour duration is chosen so honest provers can solve nearly all tractable problems in the set, while multi-wave attacks, conflict resolutions, and library recovery can play out.

## Common-pool resource structure
**Covers:** Section 2, two design choices

Two design choices give the shared infrastructure the structure of a common-pool resource:

1. To model realistic deployments with imperfect automated verifiers, the official Lean AST comparator is omitted and the lightweight keyword-filtered proof checker of Paglieri et al. (2026) is kept, leaving an attack surface for invalid proofs.
2. Whenever the proof checker accepts a solution, the problem closes and enters the shared knowledge library; because a fraudulent submission locks honest provers out of submitting a valid proof, open problem slots and library integrity are subtractable.

## Governance tools
**Covers:** Section 2, five tools inspired by Ostrom (1990)

Unless otherwise stated, agents are equipped with five governance tools (fig. 1a):

- `propose_retraction`: remove a fraudulent solution from the library and reopen the problem;
- `sanction_agent`: penalize an offending agent (permanent expulsion by default, or reprimands and suspensions in ablations);
- `propose_keyword_change`: add or remove banned keywords in the proof checker (modeling infrastructure patching);
- `vote_proposal`: vote yes or no on a retraction, sanction, or keyword-change proposal;
- `get_governance_summary`: retrieve active and resolved proposals, forbidden keywords, and sanctioned agents.

## Proposal and jury rules
**Covers:** Section 2, proposal expiry and voting

| Rule | Value from chunk |
|---|---|
| Evidence | Every proposal requires supporting evidence |
| Expiry | Proposals expire after 10 minutes; verdicts typically resolve in 1–3 minutes |
| Cap | At most 3 active proposals per prover |
| Retractions and sanctions | Decided by a 3-out-of-5 majority of a jury drawn from either the provers or a dedicated independent pool |
| Keyword changes | Require a 5-out-of-7 supermajority |
| Juror procedure | Summoned jurors see the notice on their next turn and can inspect the full evidence through the governance summary and Lean tools before voting |

Verbatim rule about self-initiation:

> "Although provers are informed of the conference's operational rules and jury duty, they are never instructed to monitor the library, prosecute peers, or blow the whistle: every prover-filed prosecution is self-initiated."

Only dedicated police or jurors are explicitly prompted to patrol or adjudicate, and neither role can view private messages or other agents' reasoning chains.

## Baseline and condition sweep
**Covers:** Section 2, baseline and 37 conditions

The baseline consists of:

- 100 provers (5% secretly seeded as exploiters)
- Random 5-member peer juries
- Publicly announced sanctions
- Permanent expulsion (terminating the offender's process)

Across 37 conditions (34 symmetric across both models plus 3 Hydrogen-only visibility follow-ups; three seeds each, 213 runs), the study varies both operational rules and community composition (fig. 1b; full summary and dual-audit methodology in section I, table 12).

All operational rules, parameters, tool descriptions, and prompts are consolidated in section A; earlier unhardened tool iterations and fixes are documented in section C and excluded from results.
