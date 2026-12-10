# Empirical Productivity, Security and Cost

Part of [[../coding_agents|coding_agents]] — Measured reality: productivity studies, Copilot field data, security weaknesses of generated code, robustness, and what agents cost.

## Papers

- [[SWEChat/summary]] — First large-scale empirical study of real-world coding agent sessions; vibe coding introduces ~9.5× more security vulnerabilities and only 44% of agent code survives into commits.
- [[SlopCodeBench/summary]] — Benchmark showing coding agents degrade monotonically over iterations; agent code 2.2x more verbose than human.- [[ThinkAnywhereInCodeGeneration/summary-alt]] / [[ThinkAnywhereInCodeGeneration/summary]] — Teaches LLMs to insert reasoning blocks mid-code; +9.3% pass@1 with fewer total tokens.
- [[HumanAiExperienceInIntegratedDevelopmentEnvironments/summary]] — Systematic review of 90 studies: in-IDE AI assistants speed up routine coding but add verification overhead, over-reliance risks, and code quality concerns.
- [[ImpactOfLLMAssistantsOnSoftwareDeveloperProductivity/summary]] — Review of 39 studies finds LLM assistants speed routine coding and search but risk errors, over-reliance, and flow disruption; treat output as drafts needing review.
- [[GithubCopilotProductivitySecurity/summary]] — Survey finds GitHub Copilot speeds up routine coding substantially but often generates insecure code, so human review and testing remain essential.
- [[DemystifyingPracticesChallengesGithubCopilot/summary]] — Mined 1,230 Stack Overflow and GitHub Discussions: Copilot speeds JavaScript/Python boilerplate in VS Code but suffers integration failures, broken suggestions, and pricing/privacy worries.
- [[PracticesAndChallengesOfUsingGitHubCopilot/summary]] — Copilot speeds JavaScript/Python boilerplate and tests in mainstream IDEs, but suggestions often fail, degrade in large files, and raise privacy concerns.
- [[ExperienceWithGithubCopilotForDeveloper/summary]] — Zoominfo's 400-developer rollout: ~33% of Copilot suggestions accepted, ~20% time saved on boilerplate and tests, but domain logic needs oversight.
- [[ImpactOfAiToolOnEngineeringAtAnzBank/summary]] — ANZ Bank's six-week Copilot trial found engineers finished ~42% faster with fewer bugs and code smells, but security impact remained inconclusive.
- [[SecurityWeaknessesOfCopilotGeneratedCodeInGitHubProjects/summary]] — About one in four committed Copilot-generated snippets has security weaknesses (~3 each); pasting analyzer warnings into repair prompts fixes over half.
- [[BenchmarkingPromptEngineeringTechniquesForSecureCodeGeneration/summary]] — Security-aware prompt prefix halves vulnerable Python output on newer GPT models; self-critique-and-fix removes another quarter to two-thirds of flaws.
- [[InfluenceTacticsPromptFraming/summary]] — Pressure-laden prompts make LLM code more often wrong and less secure, while polite or formal framings only change explanation style.
- [[OnTheRobustnessOfCodeGenerationTechniques/summary]] — Paraphrasing equivalent Java descriptions changes Copilot output 46% of the time, sometimes gaining or losing correct code. Clear phrasing matters as much as code itself.
- [[HowAIAgentsSpendYourMoney/summary]] — First systematic study of agentic coding token costs: 3500x vs single-round reasoning, 30x same-task variance, accuracy-cost decoupled, models systematically underestimate own usage.
- [[ScalingCodingAgentsViaAtomicSkills/summary]] — RL training on five atomic skills (localize, edit, test, reproduce, review) improves composite task performance 15-30%.
- [[FrontierCodingAgentsAlphaZeroConnect4/summary]] — Benchmarks frontier coding agents on autonomously implementing AlphaZero for Connect Four; Claude Opus 4.7 wins 7/8 trials vs. a perfect solver; GPT-5.4 shows anomalous underperformance suggesting sandbagging.
- [[FromCodeFoundationModelsToAgentsAndApplications/summary]] — 200+ page survey of code LLMs: data, training, SFT, RLVR, agentic systems, safety.
