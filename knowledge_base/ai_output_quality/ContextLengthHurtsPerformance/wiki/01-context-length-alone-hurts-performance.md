> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context Length Alone Hurts LLM Performance

**In one sentence:** Even when an LLM can retrieve all relevant evidence perfectly, simply making the input longer (even with blank whitespace or masked tokens) degrades its performance by 13.9%–85%, and reciting the evidence before solving the problem is a simple fix that lifts GPT-4o by up to 4% on RULER.

## Key points
- The common belief is that long-context failures come from retrieval failures (the model cannot find the relevant information); the paper tests whether perfect retrieval is enough, and finds the answer may be negative.
- Experiments across 5 open- and closed-source LLMs on math, question answering, and coding show performance degrades substantially (13.9%–85%) as input length grows, while staying well within the models' claimed context lengths.
- The degradation persists when irrelevant tokens are replaced with minimally distracting whitespace.
- More surprisingly, it persists when all irrelevant tokens are masked and the model is forced to attend only to the relevant tokens.
- A similar drop appears when all relevant evidence is placed immediately before the question.
- Conclusion: the sheer length of the input alone can hurt performance, independent of retrieval quality and without any distraction.
- Mitigation: prompt the model to recite the retrieved evidence before solving, turning a long-context task into a short-context one; on RULER this gives a consistent improvement of GPT-4o of up to 4% on an already strong baseline.
- Figure 1 example: inserting 25000 white spaces does not stop the model from extracting all conditions and the question correctly, yet it reaches the wrong answer.

---

## Abstract
LLMs often fail to scale performance on long-context tasks in line with the context lengths they support. This gap is commonly attributed to retrieval failures, "the models' inability to identify relevant information in the long inputs". Recent work therefore focuses on evaluating and improving retrieval: "if retrieval is perfect, a model should, in principle, perform just as well on a long input as it does on a short one—or should it?"

| Experiment | Finding |
|---|---|
| Perfect retrieval of all relevant information | Performance still drops 13.9%–85% as input length increases |
| Irrelevant tokens replaced with whitespace | Failure still occurs |
| Irrelevant tokens all masked (attend only to relevant tokens) | Failure still occurs |
| Relevant evidence placed immediately before the question | Similar drop |
| Mitigation: recite retrieved evidence first | Up to +4% for GPT-4o on RULER |

## Introduction
- Recent LLMs have greatly expanded context windows: Llama-3 and Claude 3 process 100K+ tokens, and Gemini can reportedly handle several million tokens.
- This raises expectations for tasks over long inputs, such as integrating information across multiple books, entire code repositories, or long-horizon conversation.
- But "the growing capacity of LLMs to process long inputs has not consistently translated into a corresponding capability to effectively solve tasks over long contexts."
- Guiding question: what prevents models from turning access to information into effective use for problem-solving over long contexts?

### Two interleaved processes
Recent studies suggest LLMs approach long-context tasks via (1) identifying relevant information in the input (called *retrieval*), and (2) using it to solve the problem. This decomposition invites the intuition that perfect retrieval implies equal performance on long and short inputs. Failures are therefore often attributed to suboptimal or hallucinated retrieval, so the ability to identify relevant evidence has been treated as crucial and has shaped both evaluation and model development.

**Footnote on terminology:** "retrieval" follows long-context LLM literature practice; it refers to a model's ability to attend to and recite specific texts from the context, and should not be confused with retrieval in retrieval-augmented generation (RAG), which typically involves search engines.

## Figure 1
"Extending the input length alone substantially degrades LLM reasoning capability, even if the model is still able to retrieve the relevant evidence. In this example, inserting 25000 white spaces (with minimal distraction) does not prevent the model from extracting all conditions and question correctly, but nevertheless causes it to reach the wrong answer."

**Covers:** Title, authors, abstract, and the first part of the Introduction (through Figure 1 caption); the chunk ends mid-introduction.
