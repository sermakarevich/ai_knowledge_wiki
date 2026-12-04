> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Problem Description (Prompt Templates)

**In one sentence:** This appendix chunk shows the exact prompt templates (GSM8K, VarSum, MMLU, and the two-step "Retrieval before Reasoning" prompt for RULER QA1/QA2) that structure each input as Problem Description, Others (distraction), Question, Answer, plus a worked retrieval example.

## Key points
- Every prompt uses the same skeleton of markdown sections: `# Problem Description`, `# Others`, `# Question`, `# Answer`; the problem evidence goes under Problem Description and the filler or distracting context goes under Others.
- Figure 6 (GSM8K) has the slots `{problem description}`, `{cot}` (Analysis), `{distraction}` (Others) and `{question}`.
- The retrieval-task prompts (Figures 9 and 11) make the model first recite "# Problem Description" and "# Question" word by word, then think and answer in the "## Answer" subsection; the response is compared to the original question using exact match, and the model must not alter the original text.
- The non-retrieval MMLU prompt (Figure 10) asks the model to "Choose the option that best satisfies the problem description", to "Give only the number for the correct option", and ends with "The correct option is".
- Figure 12 gives the first step of the Retrieval before Reasoning strategy on RULER's QA1 and QA2: the model must choose the documents most relevant to the question and copy them fully word by word, using "# Document <number>" headers, without making up or repeating documents. The second step uses the original RULER prompt.
- The worked example asks "What type of film are both '500 Years Later' and 'Manson'?"; the first response copies only Document 2 (Manson) and Document 20 (500 Years Later), and the second input then contains just those retrieved documents.
- Appendix A.2 points to Tables 6, 7, 8 and 9 for detailed results; A.3 says the datasets are listed in Table 10 and are used for research purposes only, not redistributed.

---

## Prompt for GSM8K problems (Figure 6)
Template slots: `# Problem Description {problem description}`, `# Analysis {cot}`, `# Others {distraction}`, `# Question {question}`, `# Answer`.

## A.2 Detailed Results and A.3 Scientific Artifacts
- A.2: "See Tables 6, 7, 8, and 9."
- A.3: the datasets used are presented in Table 10. "This work only uses the artifacts for research purposes and does not redistribute them."

## Prompt for VarSum, retrieval task (Figure 9)
Layout: `# Problem Description {evidence}`, `# Others {distraction}`, `# Question {question}`, `# Answer`. Instruction: "Let's first recite '# Problem Description' and '# Question' word by word, and then think and answer in the '## Answer' subsection. Your response will be compared to the original question using exact match. When reciting, do not alter the original text." The answer then starts with `## Problem Description`.

## Prompt for MMLU problems (Figure 10)
```
# Problem Description
{evidence}
# Others
{distraction}
# Question
Choose the option that best satisfies the problem description.
{options}
Give only the number for the correct option.
# Answer
The correct option is
```

## Prompt for MMLU, retrieval task (Figure 11)
Same layout, but the question has no "Give only the number" line, and the answer section says: "Let's first recite '# Problem Description' and '# Question' word by word, and then think and answer in the '## Answer' subsection." It ends with `## Problem Description`.

## Retrieval before Reasoning prompt, RULER QA1/QA2 (Figure 12)
- Step 1: "Read the question based on the given documents. Choose the documents most relevant to the question and copy them fully WORD BY WORD." Followed by `{context}`, then: "Only give me the relevant documents and do not output any other words. Do not make up documents. Do not repeat documents. Use '# Document <number>' at the start of each document, then copy its full content." and `Question: {question}`.
- Step 2 uses the original prompt from RULER.

## Worked example
| Part | Content |
|---|---|
| Question | "What type of film are both '500 Years Later' and 'Manson'?" |
| First response, Document 2 | Manson (film): a documentary film made in 1973 about Charles Manson and his followers, directed by Robert Hendrickson and Laurence Merrick. |
| First response, Document 20 | 500 Years Later: an independent documentary film directed by Owen 'Alik Shahadah, written by M. K. Asante, Jr., released in 2005; won five international film festival awards in the category of Best Documentary (including UNESCO "Breaking the Chains Award"). |
| Second input | "Answer the question based on the given documents. Only give me the answer and do not output any other words." followed by the retrieved documents (Document 2 shown). |

The chunk's text is partly garbled by two-column PDF extraction (figure captions and template lines interleave), so the template layouts above are reconstructed from it.

**Covers:** Appendix figures 6 and 9–12, sections A.2–A.3, and the "500 Years Later" / "Manson" retrieval example.
