> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Keep the Wrong Stuff In

**In one sentence:** Manus argues that agents should keep failed actions and error traces in the context so the model learns from them, and should add small structured variation to the context so the model does not copy its own past pattern into a rut.

## Key points
- Failure is part of the loop in multi-step tasks: models hallucinate, environments return errors, tools misbehave, and edge cases appear all the time.
- The common impulse is to hide errors (clean the trace, retry, or reset state and rely on "temperature"), but "Erasing failure removes evidence. And without evidence, the model can't adapt."
- When the model sees a failed action plus its observation or stack trace, it "implicitly updates its internal beliefs", which shifts its prior away from similar actions and lowers the chance of repeating the mistake.
- Manus treats error recovery as one of the clearest indicators of true agentic behavior, and says it is underrepresented in academic work and public benchmarks, which focus on task success under ideal conditions.
- Few-shot prompting can backfire in agents: models imitate the pattern of past action-observation pairs in context, even when that pattern is no longer optimal.
- The risk is highest in repetitive tasks; for example, reviewing a batch of 20 resumes in Manus often makes the agent fall into a rhythm, leading to drift, overgeneralization, or hallucination.
- The fix is diversity: small amounts of structured variation (different serialization templates, alternate phrasing, minor noise in order or formatting) break the pattern. "The more uniform your context, the more brittle your agent becomes."
- Conclusion: context engineering defines how fast an agent runs, how well it recovers, and how far it scales; Manus learned this through repeated rewrites and real-world testing across millions of users, and says the patterns are not universal truth.

---

## Keep the Wrong Stuff In

- Premise: "Agents make mistakes. That's not a bug—it's reality." Failure "is not the exception; it's part of the loop."
- Failure sources named: language-model hallucination, error returns from the environment, misbehaving external tools, unexpected edge cases.
- The tempting but costly response: hide errors by cleaning up the trace, retrying the action, or resetting the model's state and leaving it to the "magical" temperature. It feels safer and more controlled.
- The cost: erasing failure removes evidence, and the model cannot adapt without evidence.
- The recommended practice: "leave the wrong turns in the context."

| Approach | What the model sees | Effect |
|---|---|---|
| Hide errors (clean trace, retry, reset) | No evidence of the failure | Model cannot adapt |
| Keep errors in context | Failed action plus observation or stack trace | Prior shifts away from similar actions; fewer repeated mistakes |

- Manus's belief: "error recovery is one of the clearest indicators of true agentic behavior", yet it is "still underrepresented in most academic work and public benchmarks".

## Don't Get Few-Shotted

- Few-shot prompting is a common way to improve LLM outputs, but "in agent systems, it can backfire in subtle ways."
- Mechanism: "Language models are excellent mimics; they imitate the pattern of behavior in the context." A context full of similar past action-observation pairs pushes the model to follow that pattern even when it is no longer optimal.
- Where it hurts: tasks with repetitive decisions or actions. Example: using Manus to review a batch of 20 resumes, the agent "often falls into a rhythm", repeating similar actions because that is what it sees. Results: drift, overgeneralization, sometimes hallucination.
- The fix: increase diversity. Manus introduces "small amounts of structured variation in actions and observations":
  - different serialization templates
  - alternate phrasing
  - minor noise in order or formatting
- This "controlled randomness helps break the pattern and tweaks the model's attention."
- Takeaway: "don't few-shot yourself into a rut. The more uniform your context, the more brittle your agent becomes."

## Conclusion

- Context engineering "is still an emerging science—but for agent systems, it's already essential."
- Stronger, faster, cheaper models do not replace the need for memory, environment, and feedback.
- "How you shape the context ultimately defines how your agent behaves: how fast it runs, how well it recovers, and how far it scales."
- Manus learned these lessons "through repeated rewrites, dead ends, and real-world testing across millions of users", and says "None of what we've shared here is universal truth—but these are the patterns that worked for us."
- Closing line: "The agentic future will be built one context at a time. Engineer them well."

**Covers:** "Keep the Wrong Stuff In", "Don't Get Few-Shotted", and "Conclusion" sections (page footer and navigation text omitted).
