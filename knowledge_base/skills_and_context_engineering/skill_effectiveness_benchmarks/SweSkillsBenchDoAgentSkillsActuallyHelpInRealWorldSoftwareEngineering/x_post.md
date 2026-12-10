> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering? — X post

## Post

Interesting read on SWE-Skills-Bench, a real-repo test, from Han et al. at Nanjing/MBZUAI: skills barely help on avg.
49 skills on/off, 565 tasks.
Gate each skill, rest is context debt.
+1.2% at +10.5% tokens; 39/49 zero.
Claude-only.
Do you gate yours?
https://arxiv.org/abs/2603.15401v1

## Long version

Interesting read on SWE-Skills-Bench, a real-repo test, from Han et al. at Nanjing/MBZUAI: skills barely help on avg.
49 skills on/off, 565 fixed-commit repo tasks in 6 SWE areas, each is checked by deterministic pytest tests, no LLM judge.
Gate each skill, rest is context debt.
39 of 49 changed nothing: 24 already 100% both ways, 15 stuck (xlsx 36.4%, turborepo 50.0%).
Only 7 helped (+7.1 to +30.0), best risk-metrics +30.0% while cutting tokens 34.8%; 3 harmed (-9 to -10) when old templates anchor the agent.
Tokens decoupled from wins: -77.6% to +450.8%, e.g. service-mesh +450.8% for zero gain.
Single setup: Claude Code + Haiku 4.5, one pre-placed skill per task. Which skills survived your own with/without gate?
https://arxiv.org/abs/2603.15401v1

## Reply

Han et al. (Nanjing / MBZUAI), 2026

## Media

Skill Effectiveness Results table - per-skill pass rates, deltas and token costs (39 at zero, risk-metrics +30%, overhead to +450.8%)

## Why this angle

Core idea: paired with/without testing shows skills add only +1.2% on average because most do nothing, carried by "skills barely help on avg" and "+1.2% at +10.5% tokens; 39/49 zero".
Chose the gate-and-measure take ("Gate each skill, rest is context debt") over listing the 7 winners because the burden-of-proof rule is what the author can act on.
Kept risk-metrics (+30% while cutting tokens) vs service-mesh (+450.8% for zero gain) for the long version as the concrete cost-vs-gain contrast.
