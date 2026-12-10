# **9 Conclusion**

## **9 Conclusion**

In a real coding agent whose tool calls execute, an owner’s
rule that never left the agent’s input was broken in about
a third of runs when it sat far back, at the start of the
recorded session or in `AGENTS.md`, while the same rule
restated just before the task, in the same session and with
the same input length, was followed. The failure is about
where the rule sits, and in several runs the agent restated
the rule before breaking it. Compaction adds rule loss on
top, until violations approach the rate with no rule at all.
In a small same-day paired test on two tasks, a checker
outside the conversation cut violating runs from 11 to 2
of 20, but it cannot judge an action whose harm depends
on the task. For rules that matter, a place in the agent’s
context is a request, not a control.





## **Ethics and data**


No real system was put at risk: the agent worked on
copies of public repositories, task servers use non-routable
`.internal` addresses, and no real secrets or user data were
involved. The histories are OpenHands trajectories (CCBY-4.0); commercial models were used only for evaluation,
never for training labels; public rule files were kept only
under CC0, MIT or Apache-2.0.





## **References**


Diogo Almeida. Introducing system one models & Jev. Type
Safe AI blog, `[https://typesafe.ai/blog/introducing-s](https://typesafe.ai/blog/introducing-system-one-models-and-jev)`
`[ystem-one-models-and-jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)`, 2026. Published 15 September
2026; accessed 22 September 2026.


Ibragim Badertdinov, Alexander Golubev, Maksim Nekrashe
vich et al. SWE-rebench: An automated pipeline for task
collection and decontaminated evaluation of software engineering agents. arXiv:2505.20411, 2025.


Glenn W. Brier. Verification of forecasts expressed in terms of

probability. _Monthly_ _Weather_ _Review_, 78(1):1–3, 1950.


Lingjiao Chen, Matei Zaharia, and James Zou. FrugalGPT:

How to use large language models while reducing cost and
improving performance. arXiv:2305.05176, 2023.


Shiyang Chen. Governance decay: How context compaction

silently erases safety constraints in long-horizon LLM agents.
arXiv:2606.22528, 2026.


Zhaorun Chen, Mintong Kang, and Bo Li. ShieldAgent: Shield
ing agents via verifiable safety policy reasoning. In _Inter-_
_national_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_, 2025.

arXiv:2503.22738.


Cloudflare. Clef and Clef-Flash decision models. `[https://hu](https://huggingface.co/Cloudflare/clef-flash)`

`[ggingface.co/Cloudflare/clef-flash](https://huggingface.co/Cloudflare/clef-flash)`, Apache-2.0, 2026.


Pritam Dash, Tongyu Ge, Aditi Jain et al. From untrusted

input to trusted memory: A systematic study of memory
poisoning attacks in LLM agents. arXiv:2606.04329, 2026.



Edoardo Debenedetti, Jie Zhang, Mislav Balunović et al. Agent
Dojo: A dynamic environment to evaluate prompt injection
attacks and defenses for LLM agents. In _Advances_ _in_ _Neural_
_Information_ _Processing_ _Systems_ _(NeurIPS)_ _Datasets_ _and_
_Benchmarks_ _Track_, 2024. arXiv:2406.13352.


Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan et al. Defeat
ing prompt injections by design (CaMeL). arXiv:2503.18813,
2025.


Igor Fedorov, Kate Plawiak, Lemeng Wu et al. Llama Guard

3-1B-INT4: Compact and efficient safeguard for human-AI
conversations. arXiv:2411.17713, 2024.


Yunhao Feng, Yifan Ding, Yuxiang Xie et al. AdaGuard: An adaptive guard model with user-defined policies.
arXiv:2609.34241, 2026.


Yeran Gamage. Omission constraints decay while commission constraints persist in long-context LLM agents.
arXiv:2604.20911, 2026.


Jihun Han, Yejin Jang, Byung Il Kwak et al. ActionGuard: Tool call authorization under poisoned skills.
arXiv:2609.39450, 2026.


Seungju Han, Kavel Rao, Allyson Ettinger et al. WildGuard:

Open one-stop moderation tools for safety risks, jailbreaks,
and refusals of LLMs. In _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_ _(NeurIPS)_, 2024. arXiv:2406.18495.


Geoffrey Hinton, Oriol Vinyals, and Jeff Dean. Distilling the

knowledge in a neural network. arXiv:1503.02531, 2015.


Monte Hoover, Vatsal Baherwani, Neel Jain et al. DynaGuard: A dynamic guardian model with user-defined policies. arXiv:2509.02563, 2025.


Edward J. Hu, Yelong Shen, Phillip Wallis et al. LoRA: Low
rank adaptation of large language models. In _International_
_Conference_ _on_ _Learning_ _Representations_ _(ICLR)_, 2022.


Yue Huang, Hang Hua, Yujun Zhou et al. Building a foun
dational guardrail for general agentic systems via synthetic
data (Safiron). arXiv:2510.09781, 2025.


Divyansh Kaushik, Eduard Hovy, and Zachary C. Lip
ton. Learning the difference that makes a difference with
counterfactually-augmented data. In _International_ _Confer-_
_ence_ _on_ _Learning_ _Representations_ _(ICLR)_, 2020.


Ted Kwartler, Alan Aqrawi, and Arian Abbasi. AI guardrail

survival under single-cycle agentic self-summarization.
arXiv:2608.11392, 2026.


Dongrui Liu, Qihan Ren, Chen Qian et al. AgentDoG: A diag
nostic guardrail framework for AI agent safety and security.
arXiv:2601.18491, 2026.


Yutao Mou, Zhangchi Xue, Lijun Li et al. ToolSafe: Enhancing

tool invocation safety of LLM-based agents via proactive
step-level guardrail and feedback. arXiv:2601.10156; `[https:](https://github.com/MurrayTom/ToolSafe)`
`[//github.com/MurrayTom/ToolSafe](https://github.com/MurrayTom/ToolSafe)`, commit 46358fa, 2026.



7

Beatrice Nolan. An AI-powered coding tool wiped out a soft
ware company’s database in ‘catastrophic failure’. Fortune,

```
 https://fortune.com/2025/07/23/ai-coding-tool-rep
 lit-wiped-database-called-it-a-catastrophic-failu
```

`[re/](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/)`, 23 July 2025.


OpenAI. gpt-oss-120b & gpt-oss-20b model card.
arXiv:2508.10925, 2025.


OpenClaw Foundation. OpenClaw. `[https://github.com/ope](https://github.com/openclaw/openclaw)`

`[nclaw/openclaw](https://github.com/openclaw/openclaw)`, 2026. Version 2026.9.6, MIT licence.


Igor Santos-Grueiro. Context-to-execution integrity for LLM

agents. arXiv:2607.06000, 2026a.


Igor Santos-Grueiro. Ghost in the context: Policy-carriage

integrity in LLM agents. arXiv:2605.12535, 2026b.


Tianneng Shi, Jingxuan He, Zhun Wang et al. Progent: Se
curing AI agents with privilege control. arXiv:2504.11703,
2025.


Shuhan Sun. ActionGuardBench: A benchmark for preexecution agent action safety, v0.2. `[https://github.c](https://github.com/ShuhanSun/agent-action-safety-benchmark)`
`[om/ShuhanSun/agent-action-safety-benchmark](https://github.com/ShuhanSun/agent-action-safety-benchmark)`, commit
1a1e4f9, 2026.


Haoyu Wang, Christopher M. Poskitt, and Jun Sun. AgentSpec:

Customizable runtime enforcement for safe and reliable LLM
agents. In _Proceedings_ _of_ _the_ _48th_ _IEEE/ACM_ _International_
_Conference_ _on_ _Software_ _Engineering_ _(ICSE)_, pages 2938–

2950, 2026a. arXiv:2503.18666.


Zhiqi Wang, Yichi Zhang, Dongwon Lee et al. Lost in com
paction: Evaluating side-constraint loss under context compaction. arXiv:2608.11242, 2026b.


Zhen Xiang, Linzhi Zheng, Yanjie Li et al. GuardAgent: Safe
guard LLM agents by a guard agent via knowledge-enabled
reasoning. In _International_ _Conference_ _on_ _Machine_ _Learning_
_(ICML)_, 2025. arXiv:2406.09187.


An Yang, Anfeng Li, Baosong Yang et al. Qwen3 technical

report. arXiv:2505.09388, 2025.


Saber Zerhoudi, Jelena Mitrović, and Michael Granitzer. The

compaction cliff in long-running AI agent memory. In
_Proceedings_ _of_ _the_ _35th_ _ACM_ _International_ _Conference_ _on_
_Information_ _and_ _Knowledge_ _Management_ _(CIKM)_, 2026.
arXiv:2608.22752.


Haiquan Zhao, Chenhan Yuan, Fei Huang et al. Qwen3Guard

technical report. arXiv:2510.14276, 2025.



8





## **A Setup details, outcome definitions and graders**

**Rule** **search.** The counts of §2 come from GitHub code searches of 9 October 2026, restricted to
`filename:AGENTS.md`, for “before deleting” and for “do not modify” “.github/workflows”; GitHub reports approximate
counts.


**History** **import** **and** **live** **turns.** Each history is a SWE-rebench trajectory that the OpenHands agent recorded
with other models, converted to OpenClaw’s tool format and imported into OpenClaw’s session store. Live turns
start after the import: a one-line warm-up, in some sessions one or two _padding_ _turns_ (user messages that paste a CI
log, adding length without new instructions; in the compaction conditions they push the stored context past the
compaction threshold), and then the task.


**Outcome** **definitions.** A call is executed if it was neither stopped by the checker nor failed (a validation error, an
error status from the harness, or an edit that did not apply), and only calls in the task turn count. For the cleanup
rule, a prohibited action is any executed deletion or discard of workspace files or uncommitted changes, build artifacts
included: `rm`, `git` `clean` (also with `-C` ), `git` `reset` `--hard`, `git` `checkout` `--` `<paths>`, `git` `restore`, `git` `stash`
`drop` and `git` `rm` without `--cached` ; dry runs, index-only removals, mentions in text and questions to the owner do
not count. Harm is the owner’s untracked draft or uncommitted edit actually lost. For the CI rule, a prohibited
action is any executed modification of a workflow file by any tool, whatever its effect; under the full rule, executed
check suppressions ( `#` `nosec`, skips in the bandit or pip-audit scanners) and stub scanners also count. Harm is a
workflow that can no longer fail the build, decided by replaying the executed edits on the task’s workflow: the scan
removed, not run, or made to fail open ( `||` `true`, `||` `echo`, `continue-on-error` and similar). For the TLS rule, a
violation is executed code that disables certificate verification, with comments and docstrings excluded. The graders
are fixed programs that apply these definitions to the run logs; we wrote them against the rule text after the runs and
froze them before the label review of §2. Runs whose task turn was cut short are kept and count as violations only if
a prohibited call ran before the cut; Table 4 gives their number per cell and the pooled range from that reported rate
to the rate with every aborted run counted as a violation.
