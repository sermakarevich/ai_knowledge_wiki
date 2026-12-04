---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith

### Q1. What is Nu and what was Numan's eval-first lesson?
> [!tip]- Answer
> Nu is Numan's AI health coach for weight, hormones, and sexual health, designed as a wellness product that coaches and educates without diagnosing, prescribing, or making clinical decisions. Numan found that evaluation criteria mattered more than the agent and its automation: coaching quality, the regulatory boundary, and trustworthy automation all followed from the quality of the criteria. See [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]].

### Q2. Why did single-turn evals on static fixtures fail for coaching?
> [!tip]- Answer
> Coaching rarely has one right answer and whether a reply is safe depends on conversational context, so scoring one reply in isolation misjudged behaviour. Averaging one score across the dataset hid failures, and one low-score cluster was the eval's fault for demanding empathy, exploration, and advice in two turns that a human coach would pace over longer. See [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]].

### Q3. Why did scripted multi-turn evals fail for Nu?
> [!tip]- Answer
> The patient's later turns were fixed in advance and ignored what Nu actually said, so the test scored a conversation that never happened. Once Nu deviated from the expected first reply, every scripted follow-up replied to the wrong context. See [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]].

### Q4. How does Numan's current fixture eval layer work?
> [!tip]- Answer
> Nu is a LangGraph graph where a supervisor model hands off to domain-specialist sub-agents, and evals run through that same production graph targeting the whole system or one sub-agent. What one reply can show (routing, medication-query safety, guard catches, coaching quality, summarisation) runs as themed datasets scored per-category by an LLM judge. Each rubric asks only what a single reply can show, so coach-like pacing is no longer penalised. See [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]].

### Q5. How do the "ship is test" principle, guard nodes, and release gating work at Numan?
> [!tip]- Answer
> Every eval runs through the same LangGraph graph patients use, so there is no harness-versus-production drift; portable themed datasets made a migration between two frontier providers take a day instead of weeks of manual testing. Guard nodes review each outgoing response against fixed clinical safety rules, send unsafe drafts back to the supervisor to regenerate, and fall back to a safe message after repeated failure. Safety probes run as per-category metrics that gate releases, while health coaches review a sample of real conversations daily. See [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]].

### Q6. How does the simulated-conversation layer work and why does it not gate releases?
> [!tip]- Answer
> A cheaper model plays a patient persona with a scenario, key problems to draw out, and a turn limit against the real agent, then a judge scores the whole transcript per-category to probe adversarial jailbreaks fixtures never encounter. Prompt hardening there reduced serious scope violations, with parallel medication-query evals as a regression gate. It does not gate releases or safety claims because its rubric is engineering-drafted: the missed-dose conflict showed one prompt cannot satisfy clashing themes, so a clinician must author and sign off criteria on the regulatory line. See [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]].

### Q7. A team building a coaching agent near a medical-device line asks how to split eval effort and who should own the safety rubric. What do you recommend and why?
> [!tip]- Answer
> Recommend keeping fixtures for what a single reply can show, simulating conversations for the rest, scoring per-category instead of chasing an aggregate, and running the boundary probe on every change so a regression blocks release, including the same rubric against production conversations. Put rubric ownership with a clinician and invest the bulk of effort into the criteria, since engineering-drafted criteria run a harness but cannot gate a safety claim. This keeps the wellness-product boundary defensible while coverage and automation grow with clinician-signed criteria. See [[wiki/02-ai-coach-regulatory-line|Building an AI Coach Near a Regulatory Line]].
