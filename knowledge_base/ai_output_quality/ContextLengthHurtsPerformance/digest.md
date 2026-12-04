> [[index|Wiki]] | [[summary|Summary]]

# Context Length Alone Hurts LLM Performance Despite Perfect Retrieval — Digest

## 1. [[wiki/01-context-length-alone-hurts-performance|Context Length Alone Hurts LLM Performance]]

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

## 2. [[wiki/02-experimental-design|Experimental Design: Related Work and Setup]]

**In one sentence:** The paper argues that long-context work wrongly treats retrieval as the main bottleneck, and builds a controlled benchmark (evidence + distraction tokens + question; math, QA, code) where retrieval is made perfect and measured by strict exact match, so that the effect of length alone can be isolated.

## Key points
- Prevailing view: long-context ability = (1) retrieve relevant information, then (2) solve the task with it; so better retrieval (needle-in-a-haystack, passkey tests) is read as progress. The paper questions this premise.
- Headline example: Llama-3.1-8B Instruct (claimed 128K context) recites all evidence with exact match on 970 of 1000 MMLU problems extended to 30k tokens, matching its short-context retrieval, yet accuracy drops 24.2% versus the short-context case.
- The drop persists even when the irrelevant tokens are minimal whitespace, when the evidence sits right before the question, and (separate experiment) when all irrelevant tokens are masked so the model attends only to the evidence.
- Proposed mitigation: retrieve-then-reason. The model recites the evidence and it is prepended directly before the question, forming a short prompt; on GPT-4o with RULER this improves performance by up to 4% over an already high baseline.
- Retrieval is measured in the strictest way: the model must recite evidence and question verbatim; any difference gives a score of zero. Retrieval is evaluated separately from problem solving (no recitation before solving).
- Benchmark input form is `[Evidence] [Distraction Tokens] [Question]`; evidence is one consecutive chunk placed at the beginning (easiest position per Lost-in-the-Middle), question at the end; Paul Graham essays are the default distraction.
- Four tasks: VarSum (synthetic, 50 integer variables, sum of 3), GSM8K (math), MMLU (multiple-choice QA), HumanEval (coding); test sets used.
- Three distraction types ordered by decreasing strength: essay tokens, whitespace, masking all distraction tokens.

## 3. [[wiki/03-results-on-problem-solving-tasks|Results on Problem-Solving Tasks]]

**In one sentence:** Even when the model retrieves all the evidence correctly (retrieval drops by at most single digits), accuracy on VarSum, GSM8K, MMLU and HumanEval falls sharply with longer inputs, and this still happens when the filler text is replaced by whitespace, though closed-source models degrade less than the open-source Llama and Mistral.

## Key points
- Earlier studies cannot rule out retrieval failure as the cause of long-context drops; this paper measures retrieval on the exact evidence of the problem being solved, so it can isolate the effect of sheer length. The authors say they are "among the first attempts to measure long-context performance under explicit control for perfect retrieval."
- Retrieval (exact match) degrades only marginally until about 30K tokens; for inputs under 15K tokens both models extract the problem description except for no more than 8.2% of problems.
- Accuracy drops much more than retrieval on almost all tasks and lengths (the exception is Llama3 on GSM8K at 7k tokens). A large part of the drop happens within 7k tokens, well below the length where retrieval starts to degrade.
- On Var Sum, accuracy falls 59% from Llama's 96% baseline and 44% from Mistral's 0-context 68%, while retrieval falls only 8% and 2%. On HumanEval, Mistral's retrieval even increases on longer inputs while its accuracy keeps decreasing.
- With whitespace instead of essay text (minimum distraction), both open models still drop on every task: at least 7% at 30K space tokens (Llama on GSM8K), with a 48% drop for Llama on VarSum and 30% for Mistral on GSM8K.
- Closed-source models (GPT-4o, Claude, Gemini-2.0) are more robust: GPT-4o and Gemini reach perfect VarSum throughout. But most models and tasks still show substantial, mostly consistent degradation, with notable outliers such as Claude on MMLU (-41.7 at 7500, -67.6 at 30000).
- The authors frame perfect retrieval as an "upper bound" and do not diminish retrieval's importance; they ask the complementary question of whether the model can still use retrieved information in long contexts.

## 4. [[wiki/04-gsm8k-analysis-and-appendix|Distance Control, Masking, Retrieve-then-Solve Fix, and Conclusions]]

**In one sentence:** Even when evidence sits right next to the question and all distraction tokens are masked out, longer input alone still degrades Llama-3 and Mistral (up to 50% on HumanEval), and a simple "recite the evidence, then solve in a fresh short prompt" strategy recovers much of the loss (up to +31.2% on GSM8K for Mistral, and gains for GPT-4o on RULER QA1/QA2).

## Key points
- Moving the evidence to the end of the input (right before the question) keeps the evidence–question distance constant, yet a substantial drop remains: up to 17% for Mistral and 20% for Llama at 30K space tokens.
- The authors conclude degradation is tied to input length alone, regardless of evidence position; it still occurs when evidence is in the best positions (beginning and end of the text).
- With all distraction tokens masked from attention (input = [Evidence][Masks][Question]), Llama3 and Mistral still show a consistent drop of at least 7.9% at 30K masked tokens; for HumanEval, Llama3 drops 50% with masking versus only 19.4% with whitespace.
- The proposed fix, "Retrieve then Solve", first has the model recite all relevant information, then solves from the recited evidence alone in a new, shorter prompt (like starting a new ChatGPT chat); it assumes accurate retrieval as a prerequisite.
- On the synthetic GSM8K benchmark with essay distractions, Mistral-v0.3-7B Instruct improves from 35.5 to 66.7 at 26,250 tokens, an improvement of up to 31.2%.
- On RULER with GPT-4o, the method gives consistent gains: QA1 reaches 92.2% at 4K (baseline 90.4%), and QA2 improves by at most 4% at 32K.
- The results suggest that splitting long-context solving into "retrieval + problem solving" is inconclusive: a model may fail despite excelling at both, so evaluation should go beyond retrieval.
- Limitations: only two open-source models, three closed-source models and 4 tasks; the method needs near-perfect retrieval, which is hard in real tasks.

## 5. [[wiki/05-appendix-problem-description|Appendix: Problem Description (Prompt Templates)]]

**In one sentence:** This appendix chunk shows the exact prompt templates (GSM8K, VarSum, MMLU, and the two-step "Retrieval before Reasoning" prompt for RULER QA1/QA2) that structure each input as Problem Description, Others (distraction), Question, Answer, plus a worked retrieval example.

## Key points
- Every prompt uses the same skeleton of markdown sections: `# Problem Description`, `# Others`, `# Question`, `# Answer`; the problem evidence goes under Problem Description and the filler or distracting context goes under Others.
- Figure 6 (GSM8K) has the slots `{problem description}`, `{cot}` (Analysis), `{distraction}` (Others) and `{question}`.
- The retrieval-task prompts (Figures 9 and 11) make the model first recite "# Problem Description" and "# Question" word by word, then think and answer in the "## Answer" subsection; the response is compared to the original question using exact match, and the model must not alter the original text.
- The non-retrieval MMLU prompt (Figure 10) asks the model to "Choose the option that best satisfies the problem description", to "Give only the number for the correct option", and ends with "The correct option is".
- Figure 12 gives the first step of the Retrieval before Reasoning strategy on RULER's QA1 and QA2: the model must choose the documents most relevant to the question and copy them fully word by word, using "# Document <number>" headers, without making up or repeating documents. The second step uses the original RULER prompt.
- The worked example asks "What type of film are both '500 Years Later' and 'Manson'?"; the first response copies only Document 2 (Manson) and Document 20 (500 Years Later), and the second input then contains just those retrieved documents.
- Appendix A.2 points to Tables 6, 7, 8 and 9 for detailed results; A.3 says the datasets are listed in Table 10 and are used for research purposes only, not redistributed.

## 6. [[wiki/06-appendix-document-examples|Appendix: Document Example, Full Result Tables, and Resource Notes]]

**In one sentence:** The appendix tail shows a RULER retrieval-before-reasoning example (Figure 13) and tables 6–9 showing that accuracy on Var Sum, GSM8K, MMLU and HumanEval drops sharply as filler tokens (essay text, whitespace, or masked tokens) grow from 0 to 30,000, even when retrieval stays largely intact, plus compute and licence notes.

## Key points
- Figure 13 is a RULER example of the "Retrieval before Reasoning" strategy: the model gets a document ("500 Years Later", a 2005 documentary directed by Owen 'Alik Shahadah) and the instruction "Only give me the answer and do not output any other words." The question is "What type of film are both '500 Years Later' and 'Manson'?" and the second response is "Documentary film".
- Table 6 (essay-token filler between evidence and question): Llama3 Var Sum accuracy (baseline 96.0) drops by 59.0 points at 7,500 tokens and −85.0 at 30,000, while its retrieval only drops −8.0 to −17.0. Accuracy falls far more than retrieval.
- Table 6, Llama3 HumanEval: accuracy goes 57.3 → −20.1 (7,500), −40.9 (15,000), −47.6 (30,000), while retrieval stays near 100 (−1.0, −5.4, −10.8).
- Table 6, Llama3 MMLU: retrieval is essentially unchanged (−1.5, +1.4, 0.0) yet accuracy is −21.4, −20.0, −24.2.
- Table 6, Mistral HumanEval: retrieval actually rises (+14.8, +16.7, +9.5 from a base of 81.5) while accuracy still drops (−17.7, −23.8, −34.8; the last takes it from 34.8 to 0).
- Table 7 (whitespace tokens between evidence and question): the drops persist with meaningless whitespace. Llama VarSum goes −5.0 (3,750) to −48.0 (30,000); Llama MMLU −11.5 to −20.2; Mistral GSM8K −20.0 to −30.0.
- Table 8 (whitespace before the evidence, question adjacent to evidence) still shows degradation, e.g. Llama3 MMLU −12.1 at 7,500 growing to −19.4 at 30,000, and Llama3 Var Sum −8.0 to −20.0.
- Table 9 (masking) shows the largest drops: Llama3 VarSum reaches −70.0 at 26,250 tokens, and GSM8K −19.6 at 30,000.
- Compute: GH200 GPUs, about 20,000 GPU hours, each experiment run once and reported.

## The argument in five moves
1. Common belief: long-context failures are retrieval failures, so better needle-in-a-haystack retrieval should fix them ([[wiki/01-context-length-alone-hurts-performance|page 1]]).
2. The authors build a controlled benchmark (evidence + distraction + question across math, QA and code) where retrieval is made perfect and checked by strict exact-match recitation ([[wiki/02-experimental-design|page 2]]).
3. Even with retrieval nearly intact, accuracy on VarSum, GSM8K, MMLU and HumanEval falls sharply as input grows, and whitespace filler still hurts ([[wiki/03-results-on-problem-solving-tasks|page 3]]).
4. Controlling evidence–question distance and masking out all distraction tokens still leaves a drop, so length alone is the cause ([[wiki/04-gsm8k-analysis-and-appendix|page 4]]).
5. The fix: have the model recite the evidence, then solve in a fresh short prompt, which recovers much of the loss (Mistral GSM8K 35.5 to 66.7; GPT-4o up to 4% on RULER) ([[wiki/04-gsm8k-analysis-and-appendix|page 4]]).
6. The appendix gives the exact prompt templates behind these experiments ([[wiki/05-appendix-problem-description|page 5]]).
7. The full result tables show the drops hold across essay, whitespace and masked filler, even when retrieval stays flat or rises ([[wiki/06-appendix-document-examples|page 6]]).
