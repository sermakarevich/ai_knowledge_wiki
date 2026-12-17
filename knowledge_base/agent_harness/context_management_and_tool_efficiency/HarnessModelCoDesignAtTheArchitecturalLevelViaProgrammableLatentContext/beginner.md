> [[index|Wiki]] | [[summary|Summary]]

# Harness/Model Co-Design at the Architectural Level via Programmable Latent Context — Beginner

## What is this about?

An AI model receives text and produces an answer. A token is a small piece of text that the model reads.
A harness is the software around the model. The harness sends requests and runs tools.
The harness also supplies information to the model. An engine is the software that runs the model.
A trajectory is the list of steps and replies in one long task. A trajectory can become too long for one request.
The harness must shorten long input before the model can use it. Shortening as text loses details.
The model must then guess missing details. The paper proposes Activation Contexts.
Activation Context is shortened here as AC. An AC is information stored as numbers inside the model.
It is not stored as ordinary written text. An encoder is a helper model that makes these numbers.
The main model that receives the numbers is the reader. In most tests the reader stayed frozen.
Frozen means its settings did not change. Only the encoder was trained in most tests.
A row is one position in the reader input. Ten times fewer rows is a compression ratio of 10.
An agent is a program that uses a model over many steps to complete a task.
Retrieval is searching for documents that match a question.

## Why does it matter?

Text shortening causes four problems. First, a summary of long work leaves out details.
The agent must redo work to recover those details. Second, a helper agent returns only its final answer.
The main agent does not see the steps behind that answer. Third, retrieval shows only a few documents.
Documents not shown cannot be used. Fourth, a long document used many times is read in full each time.
That reading costs time for each question. Cutting the document to parts also loses information.
ACs keep needed information in numbers. The reader receives fewer rows.
Answers stayed the same or improved in the tests. Some tasks also finished faster.
Preparing the numbers costs time. The cost is small with a small encoder.
The cost is also small when preparation is done in advance.

## How does it work (in plain steps)?

1. The harness chooses the information to pass.
2. The information may be messages, documents, or a full trajectory.
3. The harness names an encoder for that information.
4. The encoder reads the information and writes fewer numbers.
5. The engine places those numbers in the reader input.
6. The reader uses the numbers and gives its answer.

Placement inside the reader has three forms. The first form replaces the starting numbers of the input.
The paper calls this Input Embeddings. An embedding is a list of numbers for one piece of input.
The second form also adds numbers at selected middle layers. The paper calls this Hidden Residuals.
A hidden state is the numbers inside a middle layer. The third form writes directly to every layer.
The paper calls this All-Layer KVs. KV means keys and values.
Keys and values are stored numbers for earlier input. Later input uses them to find earlier information.
Attention is the method a model uses to select earlier numbers. This stored set is called the KV cache.
The third form is the most flexible form. It is also the most demanding to build.
An encoder can work at request time. This online form applies to new documents and new trajectories.
An AC can also be prepared in advance. This form needs no encoder at request time.
The paper calls this form encoder-free. It applies to a document used many times.
Training has two stages. First, the reader learns to recover the original input.
This stage is called reconstruction. Next, training uses the real task and its correct answer.
A protection rule keeps plain text behaviour unchanged. This matters when the reader also receives training.
The engine applies writes only to the new turn. It does not change positions already stored.
This rule keeps stored results correct.

## Where can this be used?

Retrieval question answering is one use. The system finds documents for a question.
The encoder turns many documents into ACs. The reader answers from those ACs.
At 100 documents the score was 58.0%. Text with the same documents scored 54.4%.
ACs used 1.3k rows instead of 12.1k rows. At 200 documents the score was 60.5%.
Text scored 57.6% and used 24.6k rows. ACs used 2.6k rows in that test.

Long health documents are a second use. Four documents each had 60k tokens.
Each document was stored at 10 times compression. Full text scored 79.5%.
ACs matched 79.5% after 0.5M training tokens. ACs reached 81.5% after 1M training tokens.
An older method reached 69% after 100M training tokens.

Long coding work is a third use. Work was stopped after about 20k tokens.
The earlier work was turned into ACs. The agent then continued the task.
ACs solved 69.5% of tasks. Full text solved 69.0% of tasks.
A text summary solved 70.5% of tasks. The summary needed more tokens to continue.
Making ACs took 1.09 seconds on average. Making a text summary took 6.16 seconds.

Choosing between agents is a fourth use. Three agents solved the same math problem.
Each full run was turned into an AC. A frozen reader picked a correct run.
It was correct on 86.6% of mixed problems. Text methods scored 76.5% to 77.2%.
Majority vote scored 69.5%. AC picking took 1.45 seconds per decision.
Text methods took 43.6 to 89.5 seconds.

## Conclusions & takeaways

ACs let the harness send numbers instead of only text. The numbers can hold more information in fewer rows.
The tests used about ten times fewer rows. Answers matched or exceeded the text results.
The reader usually stayed frozen. A small encoder made the method faster in several tests.
Preparing numbers in advance made the first answer much faster. Reconstruction training was needed for two placement forms.
All-Layer KVs could learn without that first stage. Input Embeddings needed reader training to work well.
In one test a larger encoder was more accurate but slower. A smaller encoder was faster but less accurate.
All-Layer KVs need a reader that uses attention at every layer. A recurrent layer is a layer that keeps state between steps.
Some readers use recurrent layers. KV writes cannot set that state directly.
ACs do not replace better retrieval or better summaries. ACs can work together with those methods.
The remaining gap to trained text readers was small. It was 1.7 points in the agent picking test.
It was 2 points in one controlled test.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Harness | Software around a model that sends requests, runs tools, and supplies information. |
| Token | A small piece of text that a model reads or writes. |
| Trajectory | The ordered list of steps, replies, and tool results in one long task. |
| Reader | The main model that receives the AC numbers and produces the answer. |
| Encoder | A helper model that turns input into numbers for the reader. |
| Activation Context (AC) | Compact numbers placed inside the reader instead of full text. |
| Embedding | A list of numbers that represents one piece of input in a model. |
| Hidden state | The numbers held inside one middle layer of a model. |
| KV cache | Stored keys and values from earlier input that later input can use. |
| LoRA adapter | A small trained addition to a model that changes its behaviour for a task. |
| Compression ratio | How much smaller the input becomes, such as 10 times smaller. |
| Frozen model | A model whose settings do not change during training or use. |
