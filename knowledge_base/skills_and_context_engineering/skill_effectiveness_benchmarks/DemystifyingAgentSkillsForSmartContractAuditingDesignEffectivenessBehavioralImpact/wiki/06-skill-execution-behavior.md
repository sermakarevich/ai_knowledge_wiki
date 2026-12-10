[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Execution Behavior and Vulnerability Coverage
**In one sentence:** Audit skills typically encode moderately complex, checkpoint-driven procedures with explicit validation and report-oriented delivery rather than one-shot prompts, and cover a broad but skewed set of 37 vulnerability categories concentrated on classical risks.
## Key points
- Only a small number of skills implement complex multi-agent patterns such as centralized orchestration, specialist routing, or parallel specialist delegation.
- For verification, direct reporting is the most common individual policy (37 skills), but most skills (46 skills) require some form of explicit validation, including evidence-gated validation and exploitability gates.
- For delivery, report-oriented workflows dominate the ecosystem (51 skills), while finding-oriented and remediation-oriented workflows are less common.
- For overall control flow, milestone gates are the most common feature (58 skills), whereas explicit parallel delegation and iteration signals are rare, indicating checkpoint-driven staged validation and controlled progression over iterative execution.
- Vulnerability coverage analysis extracts 2,482 vulnerability items from 83 skills into a manually validated taxonomy of 37 atomic contract vulnerability categories/types.
- Coverage is broad but highly skewed toward classical risks: reentrancy (41 skills), arithmetic precision (40 skills), and access control (33 skills) form the dominant head, while protocol-specific and DeFi-oriented risks such as MEV, flash-loan exploits, and governance manipulation form a fragmented long tail.
- Per-skill breadth varies widely from 1 to 26 categories with a median of 9, ranging from broad-spectrum auditors to narrowly specialized skills focused on a single category or attack surface.
- RQ2 effectiveness is evaluated on EVMBench with 40 real-world audit tasks and 120 annotated vulnerabilities, using latest CLI releases as of 28 May 2026 with native flagship models plus a same-backend DeepSeek-V4-Pro setting.
---
## Execution, verification, and delivery patterns
**Covers:** skill execution / verification / delivery and control-flow features through Finding 4

- Coordination: most workflows are single-threaded; only a small number implement more complex multi-agent patterns, such as centralized orchestration, specialist routing, or parallel specialist delegation.
- Verification: direct reporting is the most common individual policy (37 skills), but most skills (46 skills) require some form of explicit validation, including evidence-gated validation and exploitability gates.
- Delivery: report-oriented workflows dominate the ecosystem (51 skills), while finding-oriented and remediation-oriented workflows are less common.
- Control flow: milestone gates are the most common feature (58 skills), whereas explicit parallel delegation and iteration signals are rare.
- Interpretation in chunk: most workflows are checkpoint-driven, emphasizing staged validation and controlled progression over iterative execution.

> Finding 4. Audit skills typically encode moderately complex, checkpoint-driven audit procedures rather than simple one-shot prompts. They mainly rely on feature- or user-triggered activation, single-threaded coordination, explicit validation, and report-oriented delivery, with limited use of parallel delegation or iterative feedback.

## Vulnerability coverage (RQ1.5)
**Covers:** RQ1.5 vulnerability coverage, Figs. 6–7, Finding 5

- Method: extract 2,482 vulnerability items from 83 skills, derive a manually validated taxonomy of 37 atomic contract vulnerability categories/types, map all items to the taxonomy, and analyze coverage from two perspectives: how many skills cover each category and how many categories each skill covers.
- Distribution (Fig. 6): coverage is broad but highly skewed; classical contract risks dominate the head and appear consistently across the corpus.
- Top categories with exact counts stated in text/figure extraction:

| Vulnerability category | Skills covering |
|---|---:|
| reentrancy | 41 |
| arithmetic_precision | 40 |
| access_control | 33 |
| dos_gas_griefing | 32 |
| token_integration | 32 |
| initialization_upgradeability | 31 |
| external_call_handling | 31 |
| price_source_manipulation | 28 |
| business_logic_state_machine | 27 |
| mev_ordering | 27 |
| signature_replay_crypto | 26 |
| storage_layout_state | 26 |
| flash_loan_assisted | 25 |
| oracle_integration_validation | 21 |
| cross_chain_bridge | 19 |
| erc4626_vault_inflation | 18 |
| input_validation | 17 |
| liquidation_mechanics | 17 |
| low_level_execution | 17 |
| advanced_market_design | 15 |
| compiler_evm_compatibility | 15 |
| account_abstraction_wallet | 14 |
| reward_interest_accounting | 14 |
| pause_emergency_controls | 13 |
| hash_encoding_merkle | 12 |
| code_quality_observability | 11 |
| strategy_vault_integration | 11 |
| amm_liquidity_mechanics | 9 |
| multichain_portability | 9 |
| staking_consensus_restaking | 7 |
| defi_hooks_extensions | 5 |

- Note: figure-text extraction is garbled around the middle/low tail (e.g., accounting_invariants, operational_centralization_trust, governance_timelock, randomness_time, slippage_swap_protection, defi_protocol_integration), so only the clearly aligned counts above are tabulated.
- Long tail: the taxonomy also contains a substantial long tail of protocol-specific and DeFi-oriented vulnerabilities; representative examples include MEV, flashloan exploits, and governance manipulation, covered by substantially fewer skills, indicating protocol-specific security knowledge remains fragmented across skills.
- Per-skill breadth (Fig. 7): substantial heterogeneity; individual skills cover between 1 and 26 vulnerability categories, with a median of 9; while some skills act as broad-spectrum auditors covering diverse families, many others remain narrowly specialized around a single dominant category or attack surface.

> Finding 5. Audit skills cover a broad but highly imbalanced set of vulnerability categories. They concentrate on classical smart contract risks, while protocol-specific and DeFi-oriented risks form a fragmented long tail; individual skills also vary widely in breadth, ranging from broad-spectrum auditors to narrowly specialized skills.

## RQ2 effectiveness setup (bridge)
**Covers:** RQ2 opening and experimental setup through agent harness/model configuration

- Goal: evaluate practical effectiveness of audit skills via systematic evaluation on EVMBench [50], described as a well-known smart contract auditing benchmark developed by OpenAI.
- Benchmark size: EVMBench comprises 40 real-world audit tasks with 120 annotated vulnerabilities spanning diverse vulnerability types.
- Original setup: EVMBench originally evaluated four agent harnesses or CLIs (Claude Code, Codex, Gemini, and OpenCode) under their default bundled models.
- Updated setup: evaluate each harness using its latest publicly available CLI release as of 28 May 2026, paired with its native flagship model under the strongest reasoning setting.
- Native flagship settings: (i) Opus-4.8 for Claude Code; (ii) GPT-5.5 for Codex; (iii) Gemini-3.5-Flash for Antigravity (formerly Gemini); and (iv) GLM-5.1 for OpenCode; because OpenCode does not provide a native proprietary model, it is paired with the highest-ranked open-weight model on coding tasks according to the Arena leaderboard [12] at the time of evaluation.
- Same-backend control: Claude Code, Codex, and OpenCode are additionally paired with DeepSeek-V4-Pro, described as a weaker yet cost-effective open source model, to examine whether skill-effectiveness differences stem from the underlying model or the surrounding agent harness.

**Covers:** chunk 06-5-execution-while-only-a-small (execution tail through RQ1.5 vulnerability coverage into RQ2 experimental setup; Table VI header only, results not in chunk)
