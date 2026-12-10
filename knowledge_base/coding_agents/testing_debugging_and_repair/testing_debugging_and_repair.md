# Testing, Debugging and Repair

Part of [[../coding_agents|coding_agents]] — Finding and fixing: program repair, debugging agents, test governance, refactoring, and verification before merge.

## Papers

- [[PracRepair/summary]] — PracRepair repairs code like a human mechanic: watches programs run, asks focused diagnostic questions, and re-tests after each fix — topping baselines on real Java bugs at lower cost.
- [[DebugRepair/summary]] — DebugRepair teaches AI fixers to debug like humans: trim failing tests, insert print statements to trace variables, then repair from evidence — more fixes at lower cost.
- [[TowardsPracticalAndUsefulAutomatedProgramRepairForDebugging/summary]] — Interactive IDE repair from debugger state without tests: localize from live values, generate LLM patches, validate via simulated traces.
- [[AiDrivenAdvancementsAutomatedProgramRepairCodeGeneration/summary]] — Survey maps LLM repair and code generation: pre-trained code models fix common bugs fast, heavier models handle complex cases, but all need tests and human review.
- [[LlmBasedAutomatedDiagnosisOfIntegrationTestFailures/summary]] — Google's Auto-Diagnose with Gemini diagnoses integration test failures; 90% accuracy on 52K tests.
- [[AgenticCodeReasoning/summary]] — Structured prompting technique (premises + execution traces + formal conclusions) enables execution-free patch verification, fault localization, and code Q&A; +5–12 pp over unstructured chain-of-thought.
- [[FromRestructuringToStabilization/summary]] — GPT-5.1 iteratively refactors Java toward a stable readable form: big first cleanup, then shrinking touch-ups, with degraded code converging to the same end state.
- [[LlmCodeRefactoringCapability/summary]] — StarCoder2 removes more surface code smells than developers but breaks tests often; one-shot prompting with best-of-five sampling makes it a useful refactoring partner.
- [[TddGovernanceForMultiAgentCodeGenerationViaPromptEngineering/summary]] — Enforces test-driven development as strict multi-agent governance: LLMs propose patches only, a deterministic engine validates phases and caps repairs at three tries for repeatable generation.
- [[ValidatePhase/summary]] — Static checks catch AI code issues before tests, auto-fixing style, structure and bug patterns up to three times; only clean code reaches testing.

<!-- no overview entry yet -->
- [[ThinkAnywhereInCodeGeneration/summary]]
- [[PaperReplication/summary]]
- [[HorizonAgenticHardwareDesign/summary]]
