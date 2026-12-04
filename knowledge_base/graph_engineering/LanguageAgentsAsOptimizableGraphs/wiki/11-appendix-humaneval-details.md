> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: HumanEval Node-Optimization Details (E.3–G)
**In one sentence:** HumanEval nodes are optimized by updating demonstration examples every four problems, choosing between retained and newly sampled positive examples via a ten-input validation set, while the appendix also lists ReAct-style HumanEval prompts, GAIA agent settings, Mini Crosswords prompts, resource requirements, and limitations.
## Key points
- Each node is updated after every four new problem executions, classifying node input-output pairs as positive if the generated program passes tests and negative otherwise.
- Each node holds at most four demonstration examples, parameterized as routine `f_n^p` returning Python programs.
- Each optimization step compares existing examples `p1^n` against a pool `p2^n` built from positive examples of the four most recent problems, randomly selecting up to four unique examples.
- Selection uses `i = argmax` over `{1,2}` of pass counts on set `Z` of the last ten node inputs from first-seen problems, with indicator `1_z` for unit-test passage.
- Mini Crosswords REINFORCE utility is best-state word accuracy minus a 0.4 constant, so a perfect solution yields 0.6 and an empty solution yields −0.4.
- HumanEval prompts follow ReAct (Yao et al., 2022): Table 8 gives System, CodeWriting, and CodeWriting (ReAct) prompts; the ReAct variant injects prior attempt and internal unit-test feedback.
- GAIA uses GPT-4-Turbo with different node operations and swarm designs (Figure 9; Tables 9–10), and future work notes scaling past 100 agents as a communication-efficiency and robustness challenge.
---
## E.3.1. The Node Optimization Method
**Covers:** E.3–E.3.1

- For node optimization, chunk states: "we update each node after every four new problem executions."
- Executing `G(q)` on problem `q` produces program `s`, assessed against test examples for `q`; node input-output pairs from that run are positive if `s` passes, negative otherwise.
- Cap: "We limit each node to include a maximum of four demonstration examples."
- Node `n` with routine `f_n^p` returns Python programs parameterized by demonstrations `p`; an optimization step (application of `I` per Section 2.4) decides between retaining `p1^n` or augmenting with positives from the four most recent problems, then randomly selecting up to four unique examples (denoted `p2^n`).
- Verbatim selection rule: "let Z be the set of the last ten inputs of node n received when solving the first-seen problems" and select `p_i^n` with `i = argmax`, where the indicator `1_z` "determines whether a program passes the unit tests stated in z, and qz is the original graph input associated with z."
- Variance-reduction note (Mini Crosswords context in chunk): "we adjust the utility by subtracting a constant of 0.4. For example, a perfectly completed solution results in a utility of 0.6, while an empty solution yields a utility of −0.4."

## E.3.2. Hyper-parameters & Prompts (HumanEval)
**Covers:** E.3.2, Table 8

- "Table 8 shows the prompts used in our experiments following the principle of ReAct (Yao et al., 2022)."
- Table 8. Prompts for the Node Optimization experiments on HumanEval:

| Prompt purpose | Prompt |
|---|---|
| System prompt | "You are an AI that only responds with only Python code." |
| CodeWriting | "You will be given a function signature and its docstring by the user. Write your full implementation (restate the function signature). Use a Python code block to write your response. For example: "```python print('Hello world!') ```" {Demonstrations} {problem statement} |
| CodeWriting (ReAct) | Same base instruction plus: "Here is an unsuccessful attempt to solve the following question: Question: {problem statement} Attempted Solution: {previously generated program} Feedback: {internal unit test results} Rewrite the code based on the feedback and the following question: {problem statement}" |

## E.4. GAIA, Mini Crosswords prompts, Resources, Limitations
**Covers:** E.4–G, Tables 7–11

- E.4.1 Agent setting: "We design different agents and swarms. Representative agents and swarms are visualized in Figure 9."
- E.4.2: "We use GPT-4-Turbo for the experiments and design different node operations to solve the GAIA tasks. Table 9 and Table 10 show the prompts used in our experiments."
- Table 7 (Mini Crosswords) lists Candidate-words generation prompt ("Let's play a 5 x 5 mini crossword... list all possible answers ... with confidence levels (certain/high/medium/low)"), Pruning prompt (sure/maybe/impossible fit judgments with worked letter-constraint examples), and Suggestion Prompt (at most five sentences, "Do not include the phrase "next time"").
- F. Resource Requirements: "Table 11 presents the cost, token consumption, and time requirements of representative experiments."
- G. Limitation and Future Work (verbatim): "we focus on optimizing communication between agents" while "current methods optimize edge connections between agents, the internal node topology of each agent is also crucial"; "Dynamically changing the topology may enhance task planning"; "When the number of agents exceeds 100, maintaining communication efficiency and system robustness becomes a significant challenge."
