> [[index|Wiki]] | [[summary|Summary]]

# jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates — Beginner

## What is this about?

A language model is a computer program trained on text.
Training is a process that changes numbers in a model by using examples.
A token is one small piece of text that a model reads or writes.
A prompt is the text given to a model for one request.
A probability is a number from 0 to 1. The probabilities for all offered answers add to 1.
A state is text that describes the current case.
A closed decision is a choice from a list given in the same request.
jina-decision-v1 is a language model made for closed decisions.
The program using the model supplies that list. It also supplies the meaning of each answer.
The model returns one probability for each answer in the list.
A marker is a special symbol used to tag one answer. Generating means producing text as output.
The model does not write an answer in words. It does not generate a marker token as output text.
The model was built from Gemma 4 26B-A4B. That is the main language model used as the starting point.
A benchmark is a test with set tasks and set scoring rules.
The paper tests the model on the public text Decision Index 0.3. That is a general decision benchmark.
The paper also tests the model on a new security benchmark. The security benchmark has 14 tasks.
Security means protection against harmful instructions and unwanted release of secrets.

## Why does it matter?

Many programs must make a closed decision during their work.
A support system must choose which team gets a ticket.
An agent is a program that takes steps to complete a task.
A tool call is a request for another program to do an action.
An agent must check whether a tool call is safe to run.
Triage is sorting cases by severity. A triage system must place a report on a severity scale.
Writing a full text answer is not needed for these choices. The answer list is already given.
Direct probabilities let the calling program act on the result.
Human review means a person checks the case.
The program can route a ticket to a team. It can block an unsafe action. It can pass a case for human review.
A missed security check can let a harmful action run.
Untrusted text has not been checked for harmful instructions.
Security checks run on untrusted text at each step of an agent.
A prompt injection is text that tries to make a program follow harmful instructions.
Secret exfiltration is unwanted sending of secret information out of a system.
The public decision test had no security area. The authors therefore built a security test.
Training one subject after another can weaken the earlier subject.
The model needs general decisions and security decisions in one model.

## How does it work (in plain steps)?

1. The calling program sends a state and one question in a prompt.
2. Each offered answer is tagged with a marker. The prompt ends with the words "The marker:".
3. One pass means the model processes the prompt once. The model processes the whole prompt in one pass.
4. A continuation is text produced after the prompt. The model does not write a continuation after the prompt.
5. At the final token, the model has internal numbers for the prompt.
6. A scoring head is a small part that turns internal numbers into scores.
7. The scoring head gives one score for each of 267 markers.
8. There are 255 markers for choice answers. There are 10 markers for ordered levels. There are 2 markers for yes and no.
9. Marker numbers only identify positions in the prompt. They have no fixed meaning.
10. The calling program defines the meaning of each marker on each request.
11. Scores are converted to probabilities using only the offered markers.
12. Probabilities are not converted across different questions. Each question is scored in its own prompt.
13. The system can reuse work on the same state for later questions.
14. A binary question has yes and no answers. It returns the probability of yes.
15. An ordinal question has ordered levels. It returns a probability for each level.
16. The expected level is an average level weighted by probability. An ordinal question also returns an expected level.
17. Training first teaches the new markers. During that stage, the main model numbers do not change.
18. A parameter is a number in a model that training can change.
19. A training mixture is a set of examples used in one training run.
20. A batch is a group of examples processed together. A step is one update of model numbers during training.
21. Three model versions are trained on the same mixture.
22. The first version changes the smallest set of parts. The second changes that set plus more parts. The third changes the second set plus more parts.
23. LoRA is a method that trains small added parts instead of all parts.
24. The three version results are averaged into one model. Parts changed by only one version receive a smaller weight.
25. Averaging reduces random differences between the three runs.
26. In 60% of training rows, marker assignment or answer order changes. The correct answer stays the same.
27. This change stops the model from relying only on marker position.
28. Final training uses general and security examples together. That training runs for 5,000 steps.
29. Calibration adjusts probabilities so they better match correct answers. Calibration uses separate data that is not in the tests.

## Where can this be used?

The model can be used inside programs that need a listed choice.
A support program can use it to route tickets to teams.
An agent can use it before running a tool call.
A guardrail is a check that can block an unsafe action.
The model can be used as a guardrail check at each agent step.
It can check text for prompt injection. It can check whether secret information is being sent out.
A skill for an agent is a capability the agent can use. It can help detect a malicious agent skill.
A malicious skill contains harmful instructions.
A policy is a set of rules for allowed actions. Refusal is a decision not to do a requested action.
The model can make policy and refusal decisions. It can support security reasoning and security triage.
Retrieval means finding relevant information. The model can support retrieval decisions about relevant information.
It can support decisions about tools and automation.
The model is limited to closed text questions. The answers must be listed in the request.
The model does not answer open questions in free text.

## Conclusions & takeaways

The model scored 82.3 on the 14-task security benchmark.
The best other system scored 74.4 on that benchmark. The difference is 7.9 points.
The model scored 69.81 on the public Decision Index 0.3.
The closest other system scored 69.70 on that index. That difference is very small.
Training general and security decisions together gave both scores.
Training one subject after another gave 82.0 for security. That order gave only 67.00 on the public index.
Averaging the three trained versions beat each single version.
The model was strongest on tools, with a score of 0.860. It was weakest on knowledge, with a score of 0.550.
Its score for secret exfiltration resistance was 96.2. The best other score for that task was 77.6.
Its score for malicious agent skill detection was 94.2. The best other score for that task was 78.3.
It scored lower on indirect prompt injection, 91.6 against 94.8.
It scored lower on tool-call guardrails, 87.4 against 91.5.
Quantization means storing model numbers with less precision. Quantization makes the model file smaller.
Two quantized versions had almost the same public score. Their files were 17.50 gigabytes and 25.98 gigabytes.
The file before quantization was 48.07 gigabytes.
Matched conditions means the same test conditions for both methods.
The paper did not test the marker method against generating normal answer words under matched conditions.
Calibration for new tasks has not been proven. Quality for very long text has not been proven.
Training used texts of 4,000 or 8,000 tokens.
A threshold is a probability level used to block or allow an action.
A low threshold can miss harmful input. A high threshold can block legitimate work.
Human review should be used for employment, credit, and healthcare decisions.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Language model | A computer program trained on text |
| Token | One small piece of text a model reads or writes |
| Prompt | The text given to a model for one request |
| Probability | A number from 0 to 1 for an answer |
| Marker | A special symbol that tags one offered answer |
| Binary question | A question with yes and no answers |
| Ordinal question | A question with ordered levels |
| Benchmark | A test with set tasks and set scoring rules |
| Training | Changing model numbers by using examples |
| Calibration | Adjusting probabilities to better match correct answers |
| Quantization | Storing model numbers with less precision to reduce file size |
| Guardrail | A check that can block an unsafe action |
