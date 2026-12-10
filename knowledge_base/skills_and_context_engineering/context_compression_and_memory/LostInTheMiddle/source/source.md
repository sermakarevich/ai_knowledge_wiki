# Lost in the Middle: How Language Models Use Long Contexts
Source: https://arxiv.org/abs/2307.03172
Kind: pdf
Fetched: 2026-10-05T04:50:32.870084+00:00
Tool: pdftotext
Research-Target: article 2026-10-05-ai-layers
Topic: skills_and_context_engineering

                                                      Lost in the Middle: How Language Models Use Long Contexts

                                                          Nelson F. Liu1∗     Kevin Lin2      John Hewitt1      Ashwin Paranjape3
                                                                   Michele Bevilacqua3      Fabio Petroni3       Percy Liang1
                                                        1                        2                                       3
                                                          Stanford University      University of California, Berkeley      Samaya AI
                                                                                 nfliu@cs.stanford.edu



                                                                    Abstract                                       20 Total Retrieved Documents (~4K tokens)
                                                                                                                  75
                                                  While recent language models have the abil-
                                                  ity to take long contexts as input, relatively
                                                  little is known about how well they use                         70




arXiv:2307.03172v3 [cs.CL] 20 Nov 2023
                                                                                                       Accuracy
                                                  longer context. We analyze the performance
                                                  of language models on two tasks that require                    65
                                                  identifying relevant information in their in-
                                                  put contexts: multi-document question an-                       60
                                                  swering and key-value retrieval. We find that
                                                  performance can degrade significantly when                      55
                                                  changing the position of relevant informa-
                                                  tion, indicating that current language models                        1st    5th      10th      15th      20th
                                                  do not robustly make use of information in                           Position of Document with the Answer
                                                  long input contexts. In particular, we observe
                                                  that performance is often highest when rele-
                                                                                                                             gpt-3.5-turbo-0613
                                                  vant information occurs at the beginning or
                                                                                                                             gpt-3.5-turbo-0613 (closed-book)
                                                  end of the input context, and significantly
                                                  degrades when models must access relevant             Figure 1: Changing the location of relevant information
                                                  information in the middle of long contexts,           (in this case, the position of the passage that answers an
                                                  even for explicitly long-context models. Our          input question) within the language model’s input con-
                                                  analysis provides a better understanding of           text results in a U-shaped performance curve—models
                                                  how language models use their input context           are better at using relevant information that occurs at the
                                                  and provides new evaluation protocols for             very beginning (primacy bias) or end of its input context
                                                  future long-context language models.                  (recency bias), and performance degrades significantly
                                                                                                        when models must access and use information located
                                                                                                        in the middle of its input context.
                                         1       Introduction
                                         Language models have become an important and
                                         flexible building block in a variety of user-facing            relevant documents from a search engine, database
                                         language technologies, including conversational                query results, etc; Petroni et al., 2020; Ram et al.,
                                         interfaces, search and summarization, and collabo-             2023; Shi et al., 2023; Mallen et al., 2023; Schick
                                         rative writing (Shuster et al., 2022; Thoppilan et al.,        et al., 2023, inter alia).
                                         2022; Lee et al., 2022, inter alia). These models                 Handling these use-cases requires language mod-
                                         perform downstream tasks primarily via prompting:              els to successfully operate over long sequences. Ex-
                                         all relevant task specification and data to process is         isting language models are generally implemented
                                         formatted as a textual input context, and the model            with Transformers (Vaswani et al., 2017), which re-
                                         returns a generated text completion. These input               quire memory and compute that increases quadrat-
                                         contexts can contain thousands of tokens, espe-                ically in sequence length. As a result, Trans-
                                         cially when language models are used to process                former language models were often trained with
                                         long documents (e.g., legal or scientific documents,           relatively small context windows (between 512-
                                         conversation histories, etc.) or when language mod-            2048 tokens). Recent improvements in hardware
                                         els are augmented with external information (e.g.,             (e.g., faster GPUs with more memory) and algo-
                                             *
                                                 Work partially completed as an intern at Samaya AI.    rithms (Dai et al., 2019; Dao et al., 2022; Poli et al.,
2023; Rubin and Berant, 2023, inter alia) have          document question task is lower than its perfor-
resulted in language models with larger context         mance when predicting without any documents (i.e.,
windows (e.g., 4096, 32K, and even 100K tokens),        the closed-book setting; 56.1%). Furthermore, we
but it remains unclear how these extended-context       find that models often have identical performance
language models make use of their input contexts        to their extended-context counterparts, indicating
when performing downstream tasks.                       that extended-context models are not necessarily
   We empirically investigate this question via         better at using their input context (§2.3).
controlled experiments with a variety of state-of-         Given that language models struggle to retrieve
the-art open (MPT-30B-Instruct, LongChat-13B            and use relevant information in the multi-document
(16K)) and closed (OpenAI’s GPT-3.5-Turbo and           question answering task, to what extent can lan-
Anthropic’s Claude-1.3) language models in set-         guage models even retrieve from their input con-
tings that require accessing and using information      texts? We study this question with a synthetic key-
within an input context. In particular, our experi-     value retrieval task, which is designed to be a mini-
ments make controlled changes to the input context      mal testbed for the basic ability to retrieve matching
size and the position of the relevant information       tokens from the input context. In this task, models
within the input context and study their effects on     are given a collection of JSON-formatted key-value
language model performance. If language models          pairs and must return the value associated with a
can robustly use information within long input con-     specific key. Similar to the multi-document QA
texts, then their performance should be minimally       task, the key-value retrieval task admits controlled
affected by the position of the relevant information    changes to the input context length (adding more
in the input context.                                   key-value pairs) and the position of relevant in-
                                                        formation. Although some models perform the
   We first experiment with multi-document ques-
                                                        synthetic key-value retrieval task perfectly, other
tion answering, which requires models to reason
                                                        models struggle to simply retrieve matching tokens
over provided documents to find relevant informa-
                                                        that occur in the middle of their input context and
tion and use it to answer a given question; this task
                                                        continue to exhibit a U-shaped performance curve.
mimics the retrieval-augmented generation setup
                                                           To better understand why language models strug-
underlying many commercial generative search and
                                                        gle to robustly access and use information in their
question answering applications (e.g., Bing Chat).
                                                        input contexts, we study the role of model archi-
In this setting, we control (i) the input context
                                                        tecture (decoder-only vs. encoder-decoder), query-
length by changing the number of documents in
                                                        aware contextualization, and instruction fine-tuning
the input context (akin to retrieving more or less
                                                        (§4). We find that:
documents in retrieval-augmented generation), and
(ii) control the position of the relevant information      • Encoder-decoder models are relatively robust
within the input context by changing the order of            to changes in the position of relevant informa-
the documents to place the relevant document at              tion within their input context, but only when
the beginning, middle or end of the context.                 evaluated on sequences within its training-
   We find that changing the position of relevant            time sequence length. When evaluated on
information in the input context can substantially           sequences longer than those seen during train-
affect model performance, indicating that current            ing, we observe a U-shaped performance
language models do not robustly access and use               curve (§4.1).
information in long input contexts. Furthermore,           • Query-aware contextualization (placing the
we observe a distinctive U-shaped performance                query before and after the documents or key-
curve (Figure 1); language model performance is              value pairs) enables near-perfect performance
highest when relevant information occurs at the              on the synthetic key-value task, but minimally
very beginning (primacy bias) or end of its in-              changes trends in multi-document QA (§4.2).
put context (recency bias), and performance sig-           • Even base language models (i.e., without in-
nificantly degrades when models must access and              struction fine-tuning) show a U-shaped per-
use information in the middle of their input con-            formance curve as we vary the position of
text (§2.3). For example, when relevant infor-               relevant information in the input context.
mation is placed in the middle of its input con-
text, GPT-3.5-Turbo’s performance on the multi-           Our results indicate that prompting language
models with longer input contexts is a trade-off—      to the question and k − 1 “distractor” documents
providing the language model with more informa-        do not. This task requires the model to access the
tion may help it perform the downstream task, but      document that contains the answer within its input
it also increases the amount of content that the       context and use it to answer the question. Figure 2
model must reason over, potentially decreasing ac-     presents an example.
curacy. To better understand this trade-off in prac-      We instantiate this task with data from
tice, we perform a case study with retriever-reader    NaturalQuestions-Open (Lee et al., 2019;
models on open-domain question answering (§5).         Kwiatkowski et al., 2019), which contains
In contrast to our controlled multi-document QA        historical queries issued to the Google search
task, where the context always contains exactly        engine, coupled with human-annotated answers
one document that answers the question, none or        extracted from Wikipedia. In particular, we take
many of the top k documents may contain the an-        the 2655 queries where the annotated long answer
swer in the open-domain QA setting. When re-           is a paragraph (as opposed to a list or a table). We
trieving from Wikipedia to answer queries from         use passages (chunks of at most 100 tokens) from
NaturalQuestions-Open, we find that model perfor-      Wikipedia as documents within our input contexts.
mance saturates long before retriever recall satu-     For each of the queries, we need a document
rates, indicating that current models fail to effec-   that contains the answer and k − 1 distractor
tively use additional retrieved documents—using        documents that do not contain the answer. To
50 documents instead of 20 retrieved documents         obtain a document that answers the question, we
only marginally improves performance (∼1.5% for        use the Wikipedia paragraph that contains the
GPT-3.5-Turbo and ∼1% for claude-1.3).                 answer from the NaturalQuestions annotations.
   Our analysis provides a better understanding of        To collect k − 1 distractor documents that do not
how language models use their input context and        contain the answer, we use a retrieval system (Con-
introduces new evaluation protocols for future long-   triever, fine-tuned on MS-MARCO; Izacard et al.,
context models; to claim that a language model can     2021) to retrieve the k − 1 Wikipedia chunks that
robustly use information within long input con-        are most relevant to the query and do not contain
texts, it is necessary to show that its performance    any of the NaturalQuestions-annotated answers.2,3
is minimally affected by the position of the rele-     In the input context, the distractor documents are
vant information in the input context (e.g., minimal   presented in order of decreasing relevance.4
difference in best- and worst-case performance).          To modulate the position of relevant information
To facilitate further work on understanding and        within the input context, we adjust the order of the
improving how language models use their input          documents to change the position of the document
context, we release our code and evaluation data.1     that contains the answer (Figure 3). To modulate
                                                       the input context length in this task, we increase or
2       Multi-Document Question Answering              decrease the number of retrieved documents that
Our goal is to better understand how language mod-     do not contain the answer (Figure 4).
els use their input context. To this end, we analyze      Following Kandpal et al. (2022) and Mallen et al.
model performance on multi-document question           (2023), we use accuracy as our primary evaluation
answering, which requires models to find relevant      metric, judging whether any of the correct answers
information within an input context and use it to      (as taken from the NaturalQuestions annotations)
answer the question. In particular, we make con-       appear in the predicted output.
trolled changes to the length of the input context        2
                                                             Ambiguity in NaturalQuestions-Open means that a small
and the position of the relevant information and       number of distractor passages may contain a reasonable an-
measure changes in task performance.                   swer. We additionally run experiments on subset of unam-
                                                       biguous questions, finding similar results and conclusions; see
2.1       Experimental Setup                           Appendix A.
                                                           3
                                                             We also explored using random documents as distractors,
In the multi-document question answering task, the     see Appendix B for more details.
model inputs are (i) a question to answer and (ii) k       4
                                                             Since there might be a prior over “search results” appear-
documents (e.g., passages from Wikipedia), where       ing in ranked order, we explored randomly ordering the k − 1
exactly one of the documents contains the answer       distractor documents and mentioning that the documents are
                                                       randomly ordered in the task description, but found the same
    1
        nelsonliu.me/papers/lost-in-the-middle         trends. See Appendix C for more details.
         Input Context
         Write a high-quality answer for the given question using only the provided search
         results (some of which might be irrelevant).

         Document [1](Title: Asian Americans in science and technology) Prize in physics for
         discovery of the subatomic particle J/ψ. Subrahmanyan Chandrasekhar shared...
         Document [2](Title: List of Nobel laureates in Physics) The first Nobel Prize in
         Physics was awarded in 1901 to Wilhelm Conrad Röntgen, of Germany, who received...
         Document [3](Title: Scientist) and pursued through a unique method, was essentially
         in place. Ramón y Cajal won the Nobel Prize in 1906 for his remarkable...

         Question: who got the first nobel prize in physics
         Answer:

         Desired Answer
         Wilhelm Conrad Röntgen




Figure 2: Example of the multi-document question answering task, with an input context and the desired model
answer. The document containing the answer is bolded within the input context here for clarity.

      Input Context                                            Input Context
      Write a high-quality answer for the given question       Write a high-quality answer for the given question
      using only the provided search results (some of          using only the provided search results (some of
      which might be irrelevant).                              which might be irrelevant).

      Document [1](Title: List of Nobel laureates in           Document [1](Title: Asian Americans in science and
      Physics) ...                                             technology) ...
      Document [2](Title: Asian Americans in science and       Document [2](Title: List of Nobel laureates in
      technology) ...                                          Physics) ...
      Document [3](Title: Scientist) ...                       Document [3](Title: Scientist) ...
                                                               Document [4](Title: Norwegian Americans) ...
      Question: who got the first nobel prize in physics       Document [5](Title: Maria Goeppert Mayer) ...
      Answer:
                                                               Question: who got the first nobel prize in physics
      Desired Answer                                           Answer:
      Wilhelm Conrad Röntgen
                                                               Desired Answer
                                                               Wilhelm Conrad Röntgen

Figure 3: Modulating the position of relevant informa-
tion within the input context for the multi-document
                                                           Figure 4: Modulating the input context length of the
question answering example presented in Figure 2. Re-
                                                           multi-document question answering example presented
ordering the documents in the input context does not
                                                           in Figure 2. Adding documents that do not contain the
affect the desired output.
                                                           answer increases the length of the input context, but
                                                           does not affect the desired output.

   Our experimental setup is similar to the needle-
in-a-haystack experiments of Ivgi et al. (2023), who       Open models. We experiment with MPT-30B-
compare question answering performance when the            Instruct, which has a maximum context length of
relevant paragraph is placed (i) at the beginning of       8192 tokens. The model was initially pre-trained
the input or (ii) a random position within the in-         on 1 trillion tokens using 2048-token sequences,
put. They find that encoder-decoder models have            followed by an additional sequence length adapta-
significantly higher performance when relevant in-         tion pre-training phase on 50 billion tokens using
formation is placed at the start of the input context.     8192-token sequences. MPT-30B-Instruct uses AL-
In contrast, we study finer-grained changes in the         iBi (Press et al., 2022) to represent positional infor-
position of relevant information.                          mation. We also evaluate LongChat-13B (16K) (Li
                                                           et al., 2023), which extends the LLaMA-13B (Tou-
                                                           vron et al., 2023a) context window from 2048 to
2.2     Models
                                                           16384 tokens by using condensed rotary positional
We analyze several state-of-the-art open and closed        embeddings before fine-tuning with 16384-token
language models. We use greedy decoding when               sequences.
generating outputs and leave exploration of other
decoding methods to future work. We use a stan-            Closed models. We use the OpenAI API to ex-
dard set of prompts for each model (Figure 2).             periment with GPT-3.5-Turbo and GPT-3.5-Turbo
                10 Total Retrieved Documents (~2K tokens)                   20 Total Retrieved Documents (~4K tokens)                   30 Total Retrieved Documents (~6K tokens)
           75                                                          75                                                          75
           70                                                          70                                                          70

Accuracy                                                    Accuracy                                                    Accuracy
           65                                                          65                                                          65
           60                                                          60                                                          60
           55                                                          55                                                          55
           50                                                          50                                                          50
                1st              5th                     10th               1st     5th      10th       15th      20th                   1st 5th     10th 15th 20th 25th 30th
                  Position of Document with the Answer                        Position of Document with the Answer                         Position of Document with the Answer
                  claude-1.3           claude-1.3-100k          gpt-3.5-turbo-0613             gpt-3.5-turbo-16k-0613                   mpt-30b-instruct       longchat-13b-16k


 Figure 5: The effect of changing the position of relevant information (document containing the answer) on multi-
 document question answering performance. Lower positions are closer to the start of the input context. Performance
 is highest when relevant information occurs at the very start or end of the context, and rapidly degrades when models
 must reason over information in the middle of their input context.


(16K).5 GPT-3.5-Turbo has a maximum context                                                             Model                                    Closed-Book        Oracle
length of 4K tokens, and GPT-3.5-Turbo (16K) is a                                                       LongChat-13B (16K)                                 35.0%    83.4%
version with an extended maximum context length                                                         MPT-30B-Instruct                                   31.5%    81.9%
of 16K tokens. We evaluate Claude-1.3 and Claude-                                                       GPT-3.5-Turbo                                      56.1%    88.3%
1.3 (100K) with the Anthropic API; Claude-1.3                                                           GPT-3.5-Turbo (16K)                                56.0%    88.6%
                                                                                                        Claude-1.3                                         48.3%    76.1%
has a maximum context length of 8K tokens, and                                                          Claude-1.3 (100K)                                  48.2%    76.4%
Claude-1.3 (100K) has an extended context length
of 100K tokens. 6                                                                               Table 1: Closed-book and oracle accuracy of language
                                                                                                models on the multi-document question answering task.
 2.3             Results and Discussion
 We experiment with input contexts containing 10,                                               shaped performance curve—models are often much
 20, and 30 total documents. Figure 5 presents multi-                                           better at using relevant information that occurs at
 document question answering performance when                                                   the very beginning (primacy bias) and very end of
 varying the position of relevant information within                                            contexts (recency bias), and suffer degraded perfor-
 the input context. To contextualize model perfor-                                              mance when forced to use information within the
 mance, we also evaluate on the closed-book and                                                 middle of its input context. For example, GPT-3.5-
 oracle settings (Table 1). In the closed-book setting,                                         Turbo’s multi-document QA performance can drop
 models are not given any documents in their input                                              by more than 20%—in the worst case, performance
 context, and must rely on their parametric memory                                              in 20- and 30-document settings is lower than per-
 to generate the correct answer. On the other hand,                                             formance without any input documents (i.e., closed-
 in the oracle setting, language models are given the                                           book performance; 56.1%). These results indicate
 single document that contains the answer and must                                              that current models cannot effectively reason over
 use it to answer the question.                                                                 their entire context window when prompted for
 Model performance is highest when relevant in-                                                 downstream tasks.
 formation occurs at the beginning or end of its                                                Extended-context models are not necessarily bet-
 input context. As illustrated in Figure 5, chang-                                              ter at using input context. When the input con-
 ing the position of relevant information in the in-                                            text fits in the context window of both a model
 put context leads to substantial decreases in model                                            and its extended-context counterpart, we see that
 performance. In particular, we see a distinctive U-                                            performance between them is nearly identical. For
           5
     We use the 0613 OpenAI model versions.                                                     example, the 10- and 20-document settings both
           6
     We also evaluate GPT-4 (8K) on a subset of multi-                                          fit in the context window of GPT-3.5-Turbo and
 document QA experiments, finding similar results and trends                                    GPT-3.5-Turbo (16K), and we observe that their
 as other models (though GPT-4 has higher absolute perfor-
 mance). Evaluating GPT-4 on the full multi-document QA
                                                                                                performance as a function of position of relative
 and key-value retrieval experiments would cost upwards of                                      information is nearly superimposed (solid purple
 $6000. See Appendix D for GPT-4 results and discussion.                                        and dashed brown series in Figure 5). These results
        Input Context
        Extract the value corresponding to the specified key in the JSON object below.

        JSON data:
        {"2a8d601d-1d69-4e64-9f90-8ad825a74195": "bb3ba2a5-7de8-434b-a86e-a88bb9fa7289",
         "a54e2eed-e625-4570-9f74-3624e77d6684": "d1ff29be-4e2a-4208-a182-0cea716be3d4",
         "9f4a92b9-5f69-4725-ba1e-403f08dea695": "703a7ce5-f17f-4e6d-b895-5836ba5ec71c",
         "52a9c80c-da51-4fc9-bf70-4a4901bc2ac3": "b2f8ea3d-4b1b-49e0-a141-b9823991ebeb",
         "f4eb1c53-af0a-4dc4-a3a5-c2d50851a178": "d733b0d2-6af3-44e1-8592-e5637fdb76fb"}

        Key: "9f4a92b9-5f69-4725-ba1e-403f08dea695"
        Corresponding value:

        Desired Output
        703a7ce5-f17f-4e6d-b895-5836ba5ec71c



Figure 6: Example of the key-value retrieval task, with an input context and the desired model output. Given a key,
the goal is to return the associated value. All keys and values are 128-bit UUIDs. The relevant key-value pair for
answering the query is bolded here within the input context for clarity.


indicate that extended-context models are not nec-         much natural language semantics as possible (using
essarily better than their non-extended counterparts       random UUIDs instead), since language features
at using their input context.                              may present potential confounders. For example,
                                                           Transformer language models may have varying
3     How Well Can Language Models                         sensitivity to different linguistic features in their
      Retrieve From Input Contexts?                        input (O’Connor and Andreas, 2021).
                                                              To modulate the position of relevant information
Given that language models struggle to retrieve            within the input context, we change the position
and use information from the middle of their input         of the key to retrieve within the serialized JSON
contexts in the multi-document question answering          object. To modulate the input context length, we
task, to what extent can they simply retrieve from         change the number of input JSON key-value pairs
input contexts? We study this question with a syn-         k by adding or removing random keys, changing
thetic key-value retrieval task, which is designed to      the number of distractor key-value pairs.
provide a minimal testbed for the basic ability to
retrieve matching tokens from an input context.            3.2   Results and Discussion
                                                           We experiment with input contexts containing
3.1    Experimental Setup
                                                           75, 140, and 300 key-value pairs (500 examples
In our synthetic key-value retrieval task, the inputs      each). We use the same set of models as the multi-
are (i) a string-serialized JSON object with k key-        document question answering experiments, see
value pairs, where each of the keys and values are         §2.2 for more details.
unique, randomly-generated UUIDs and (ii) a key               Figure 7 presents key-value retrieval perfor-
within the aforementioned JSON object. The goal            mance. Claude-1.3 and Claude-1.3 (100K) do
is to return the value associated with the specified       nearly perfectly on all evaluated input context
key. Thus, each JSON object contains one relevant          lengths, but other models struggle, especially
key-value pair (where the value is to be returned),        when contexts have 140 or 300 key-value pairs—
and k − 1 irrelevant “distractor” key-value pairs.         although the synthetic key-value retrieval task only
Figure 6 provides an example input context and its         requires identifying exact match within the input
corresponding desired output. We again measure             context, not all models achieve high performance.
accuracy by evaluating whether the correct value              Similar to our multi-document QA results, GPT-
appears in the predicted output.                           3.5-Turbo, GPT-3.5-Turbo (16K), and MPT-30B-
   Our synthetic key-value retrieval task shares sim-      Instruct have the lowest performance when they
ilar goals with the Little Retrieval Test of Papail-       must access key-value pairs in the middle of their
iopoulos et al. (2023) and the fine-grained line re-       input context. LongChat-13B (16K) exhibits a dif-
trieval task of Li et al. (2023), but we explicitly        ferent trend in the 140 key-value setting; we quali-
seek to distill and simplify the task by removing as       tatively observe that when relevant information is
                       75 Key-Value Pairs (~4K tokens)                             140 Key-Value Pairs (~8K tokens)                           300 Key-Value Pairs (~16K tokens)
           100                                                         100                                                           100
            90                                                          90                                                            90
            80                                                          80                                                            80

Accuracy                                                    Accuracy                                                      Accuracy
            70                                                          70                                                            70
            60                                                          60                                                            60
            50                                                          50                                                            50
            40                                                          40                                                            40
                 1st           25th       50th           75th                1st       35th      70th     105th     140th                  1st 50th 100th 150th 200th 250th 300th
                         Position of Key to Retrieve                                  Position of Key to Retrieve                                Position of Key to Retrieve
                  claude-1.3          claude-1.3-100k           gpt-3.5-turbo-0613               gpt-3.5-turbo-16k-0613                mpt-30b-instruct         longchat-13b-16k


 Figure 7: The effect of changing the input context length and the position of relevant information on key-value
 retrieval performance. Lower positions are closer to the start of the input context. Although some models show
 perfect accuracy on this synthetic task (e.g., Claude-1.3 and Claude-1.3 (100K)), we see again that performance is
 often highest when relevant information is occurs at the very start or end of the context, and rapidly degrades when
 models must retrieve from the middle of the input context.


placed at the start of the input context, LongChat-                                                relative positional embeddings, they can (in prin-
13B (16K) tends to generate code to retrieve the                                                   ciple) extrapolate beyond these maximum context
key, rather than outputting the value directly.                                                    lengths; Shaham et al. (2023) find that both mod-
                                                                                                   els can perform well with sequences of up to 8K
 4           Why Are Language Models Not Robust                                                    tokens.
             to Changes in the Position of Relevant                                                   Figure 8 compares the performance of decoder-
             Information?                                                                          only and encoder-decoder models. When Flan-UL2
 Our multi-document question answering and key-                                                    is evaluated on sequences within its 2048-token
 value retrieval results show that language models                                                 training-time context window (Figure 8; left sub-
 struggle to robustly access and use information in                                                plot), its performance is relatively robust to changes
 long input contexts, since performance degrades                                                   in the position of relevant information within the
 significantly when changing the position of rele-                                                 input context (1.9% absolute difference between
 vant information. To better understand why, we per-                                               best- and worst-case performance). When evalu-
 form some preliminary investigations into the role                                                ated on settings with sequences longer than 2048
 of model architecture (decoder-only vs. encoder-                                                  tokens (Figure 8; center and right), Flan-UL2 per-
 decoder), query-aware contextualization, and in-                                                  formance begins to degrade when relevant informa-
 struction fine-tuning.                                                                            tion is placed in the middle. Flan-T5-XXL shows
                                                                                                   a similar trend, where longer input contexts result
 4.1             Effect of Model Architecture                                                      in a greater performance degradation when placing
 The open models we evaluated are all decoder-only                                                 relevant information in the middle of the input con-
 models—at each timestep, they may only attend                                                     text. We hypothesize that encoder-decoder models
 to prior tokens. To better understand the poten-                                                  may make better use of their context windows be-
 tial effects of model architecture on how language                                                cause their bidirectional encoder allows processing
 model use context, we compare decoder-only and                                                    each document in the context of future documents,
 encoder-decoder language models.                                                                  potentially improving relative importance estima-
    We experiment with Flan-T5-XXL (Raffel et al.,                                                 tion between documents.
 2020; Chung et al., 2022) and Flan-UL2 (Tay et al.,
 2023). Flan-T5-XXL is trained with a sequences                                                    4.2      Effect of Query-Aware Contextualization
 of 512 tokens (encoder and decoder). Flan-UL2 is                                                  Our multi-document QA and key-value retrieval
 initially trained with sequences of 512 tokens (en-                                               experiments place the query (i.e., question to an-
 coder and decoder), but is then pre-trained for an                                                swer or key to retrieve) after the data to process
 extra 100K steps with 1024 tokens (encoder and de-                                                (i.e., the documents or the key-value pairs). As a
 coder) before instruction fine-tuning on sequences                                                result, decoder-only models cannot attend to query
 with 2048 tokens in the encoder and 512 tokens                                                    tokens when contextualizing documents or key-
 in the decoder. However, since these models use                                                   value pairs, since the query only appears at the end
                10 Total Retrieved Documents (~2K tokens)                      20 Total Retrieved Documents (~4K tokens)                       30 Total Retrieved Documents (~6K tokens)
           70                                                            70                                                               70
           65                                                            65                                                               65

Accuracy                                                      Accuracy                                                         Accuracy
           60                                                            60                                                               60
           55                                                            55                                                               55
           50                                                            50                                                               50

                1st                  5th                 10th                  1st     5th       10th     15th          20th                   1st 5th    10th 15th 20th 25th 30th
                       Position of Document with the Answer                      Position of Document with the Answer                            Position of Document with the Answer
                                                     mpt-30b-instruct                  longchat-13b-16k          flan-t5-xxl                   flan-ul2


 Figure 8: When encoder-decoder models (Flan-UL2 and Flan-T5-XXL) evaluated on sequences that are shorter
 than their encoder’s training-time maximum sequence length (2048 and 512 tokens, respectively), they are relatively
 robust to changes in the position of relevant information within their input context (left subplot). In contrast, when
 these models are evaluated on sequences longer than those seen during training (center and right subplots), we
 observe a U-shaped performance curve—performance is higher when relevant information occurs at the beginning
 or end of the input context, as opposed to the middle of the input context.


                              20 Total Retrieved Documents                                         formance on the 75, 140, and 300 key-value pair
                        (~4K tokens, query-aware contextualization)
                                                                                                   settings. For example, GPT-3.5-Turbo (16K) with
                       80
                                                                                                   query-aware contextualization achieves perfect per-
                                                                                                   formance when evaluated with 300 key-value pairs.
                       70

            Accuracy
                                                                                                      In contrast, without query-aware contextualiza-
                       60                                                                          tion, the worst-case performance is 45.6% (Fig-
                                                                                                   ure 7). Despite the significant impact on key-
                       50                                                                          value retrieval performance, query-aware contextu-
                                                                                                   alization minimally affects performance trends in
                            1st     5th       10th      15th                  20th                 the multi-document question answering task (Fig-
                            Position of Document with the Answer
                                                                                                   ure 9); it slightly improves performance when the
                        claude-1.3                    gpt-3.5-turbo-16k-0613
                        claude-1.3-100k               mpt-30b-instruct                             relevant information is located at the very begin-
                        gpt-3.5-turbo-0613            longchat-13b-16k                             ning of the input context, but slightly decreases
                                                                                                   performance in other settings.
 Figure 9: Query-aware contextualization (placing the
 query before and after the documents) does not sub-                                                4.3    Effect of Instruction Fine-Tuning
 stantially improve robustness of language models to
                                                                                                   The models we evaluated are all instruction fine-
 changing the position of relevant information in multi-
 document QA; performance slightly increases when
                                                                                                   tuned—after their initial pre-training, they undergo
 relevant information occurs at the very beginning, but                                            supervised fine-tuning on a dataset of instructions
 otherwise slightly decreases.                                                                     and responses. The task specification and/or in-
                                                                                                   struction is commonly placed at the beginning of
                                                                                                   the input context in supervised instruction fine-
 of the prompt and decoder-only models can only                                                    tuning data, which might lead instruction fine-
 attend to prior tokens at each timestep. In contrast,                                             tuned language models to place more weight on
 encoder-decoder models (which seem more robust                                                    the start of the input context. To better understand
 to changes in the position of relevant information;                                               the potential effects of instruction fine-tuning on
 §4.1) use a bidirectional encoder to contextualize                                                how language models use long input contexts, we
 input contexts—can we use this observation to im-                                                 compare the multi-document question answering
 prove decoder-only models by placing the query be-                                                performance of MPT-30B-Instruct against its base
 fore and after the data, enabling query-aware con-                                                model (i.e., before instruction fine-tuning) MPT-
 textualization of documents (or key-value pairs)?                                                 30B. We use the same experimental setup as §2.
    We find that query-aware contextualization dra-                                                   Figure 10 compares the multi-document QA
 matically improves performance on the key-value                                                   performance of MPT-30B and MPT-30B-Instruct
 retrieval task—all models achieve near-perfect per-                                               as a function of the position of the relevant in-
              20 Total Retrieved Documents (~4K tokens)      and answers.
             56                                                 To better understand the effect of additional fine-
             54                                              tuning and model scale, we also experimented
             52                                              with Llama-2 models of varying sizes (7B, 13B,

  Accuracy
                                                             and 70B) with and without additional supervised
             50                                              fine-tuning and reinforcement learning from hu-
             48                                              man feedback (Appendix E). We find that the U-
             46                                              shaped performance curve only appears in suffi-
             44                                              ciently large language models (with or without ad-
                                                             ditional fine-tuning)—the 7B Llama-2 models are
                  1st    5th      10th       15th     20th
                  Position of Document with the Answer       solely recency biased, while the 13B and 70B mod-
                        mpt-30b          mpt-30b-instruct    els exhibit a U-shaped performance curve. In addi-
                                                             tion, we see that the Llama-2 supervised fine-tuning
                                                             and reinforcement learning from human feedback
Figure 10: Multi-document QA performance of MPT-
                                                             procedure slightly mitigates the positional bias in
30B-Instruct compared against its base model (i.e., be-
fore instruction fine-tuning) MPT-30B. Both models           smaller models (13B, akin to trends shown when
have a U-shaped performance curve, where performance         comparing MPT-30B and MPT-30B-Instruct), but
is much higher when relevant information occurs at the       minimally affects trends on larger models (70B).
start or end of the input context, indicating that the
instruction fine-tuning process itself is not necessarily    5   Is More Context Is Always Better?
responsible for these performance trends.                        A Case Study With Open-Domain QA
                                                             Our results indicate that prompting language mod-
formation in the input context. Surprisingly, we             els with longer input contexts is a trade-off—
see that both MPT-30B and MPT-30B-Instruct ex-               providing the language model with more informa-
hibit a U-shaped performance curve, where perfor-            tion may help it perform the downstream task, but
mance is highest when relevant information occurs            it also increases the amount of content that the
at the very beginning or very end of the context.            model must reason over, potentially decreasing
Although the absolute performance of MPT-30B-                accuracy. Even if a language model can take in
Instruct is uniformly higher than that of MPT-30B,           16K tokens, is it actually beneficial to provide 16K
their overall performance trends are similar. We             tokens of context? The answer to this question
also observe that instruction fine-tuning slightly re-       is ultimately downstream task-specific since it de-
duces the worst-case performance disparity from              pends on the marginal value of the added context
nearly 10% between the base model best- and                  and the model’s ability to effectively use long input
worst-case performance to around 4%.                         contexts, but we perform a case study with open-
   These observations complement prior work,                 domain question answering on NaturalQuestions-
which found that non-instruction fine-tuned lan-             Open to better understand this trade-off in existing
guage models are biased towards recent tokens (i.e.,         language models.
the end of the input context; Khandelwal et al.,                We use language models in a standard retriever-
2018; Press et al., 2021). This recency bias has             reader setup. A retrieval system (Contriever, fine-
been observed in past work when evaluating mod-              tuned on MS-MARCO) takes an input query from
els on next-word prediction of contiguous text, a            NaturalQuestions-Open and returns the k docu-
setting where language models minimally benefit              ments from Wikipedia with the highest relevance
from long-range information (Sun et al., 2021). In           score. To condition language models on these re-
contrast, our results show that language models              trieved documents, we simply include them in the
are capable of using longer-range information (i.e.,         prompt. We evaluate retriever recall and reader
the beginning of the input context) when prompted            accuracy (whether any of the annotated answers
with instruction-formatted data. We hypothesize              appear in the predicted output) as a function of the
that non-instruction fine-tuned language models              number of retrieved documents k. We use a subset
learn to use these long contexts from similarly-             of NaturalQuestions-Open where the long answer
formatted data that may occur in Internet text seen          is a paragraph (as opposed to a table or a list).
during pre-training, e.g., StackOverflow questions              Figure 11 presents retriever recall and open-
             90                                                 crafted IO-aware CUDA kernel. Separately, there
                                                                are attempts to do away with attention entirely to
             80
                                                                remove quadratic sequence length complexity, of-
                                                                ten through convolution and/or linear RNNs, e.g.,
    Metric
             70
                                                                in RWKV (Peng, 2023), S4 (Gu et al., 2022), or
             60                                                 Hyena (Poli et al., 2023). Many prior efforts evalu-
                                                                ate perplexity on a diverse web corpus as a proxy
             50                                                 for the ability to process long contexts; this work
                  5 10      20         30   40      50          shows that precise knowledge access on long con-
                      Number of Retrieved Docs                  texts may be an added challenge.
              claude-1.3                    mpt-30b-instruct
              claude-1.3-100k               longchat-13b-16k    6.2   How Do Language Models Use Context?
              gpt-3.5-turbo-0613            contriever recall
              gpt-3.5-turbo-16k-0613                            The pioneering work of Khandelwal et al. (2018)
                                                                showed that small LSTM language models make
Figure 11: Retriever recall and model performance as a          increasingly coarse use of longer-term context;
function of the number of retrieved documents. Model            Sankar et al. (2019) found similar results in di-
performance saturates long before retriever recall, indi-       alogue models. In a similar vein, Daniluk et al.
cating that the models have difficulty making use of the        (2017) find that attentive LSTM language mod-
extra retrieved documents.
                                                                els tend to mainly use recent history. Petroni
                                                                et al. (2020) were among the first to demonstrate
domain QA results. We see that reader model                     the potential of combining context from an in-
performance saturates long before retriever per-                formation retrieval system with a pretrained lan-
formance saturates, indicating that readers are not             guage models for unsupervised question answering.
effectively using the extra context. Using more                 O’Connor and Andreas (2021) found that many
than 20 retrieved documents only marginally im-                 information-destroying operations had marginal ef-
proves reader performance (∼1.5% for GPT-3.5-                   fects on Transformer LMs’ predictions. Krishna
Turbo and ∼1% for Claude-1.3), while significantly              et al. (2022) found that long-context neural gen-
increasing the input context length (and thus la-               eration in modestly-sized Transformer language
tency and cost). These results, coupled with the                models degenerates because models fail to prop-
observation that models are often better at retriev-            erly condition on long context. Finally, studying
ing and using information at the start or end of                long-context models, Sun et al. (2021) found that
the input contexts, suggest that effective rerank-              longer contexts improves prediction of only a few
ing of retrieved documents (pushing relevant infor-             tokens, an empirical finding consistent with the
mation closer to the start of the input context) or             theory of Sharan et al. (2018), who showed that
ranked list truncation (retrieving fewer documents              sequence distributions with bounded mutual infor-
when appropriate; Arampatzis et al., 2009) may be               mation necessarily lead to marginal average predic-
promising directions for improving how language-                tion benefits from increasingly long context. Qin
model-based readers use retrieved context.                      et al. (2023) analyze how efficient Transformers
                                                                perform on a variety of long-context downstream
6     Related Work                                              NLP tasks, finding that long-context transformers
                                                                are recency-biased and do not effectively use long-
6.1      Long-Context Language Models
                                                                range context.
There is much prior work in designing performant
language models with cheaper scaling than Trans-                6.3   The Serial-Position Effect
formers in the context length. Many lines of work               The U-shaped curve we observe in this work has
pursue Transformer variants with attention modi-                a connection in psychology known as the serial-
fications like recurrence (Dai et al., 2019), factor-           position effect (Ebbinghaus, 1913; Murdock Jr,
izing attention into computationally less intensive             1962), that states that in free-association recall
approximations (Beltagy et al., 2020; Zaheer et al.,            of elements from a list, humans tend to best re-
2020), or low-rank approximations (Wang et al.,                 member the first and last elements of the list. The
2020; Peng et al., 2021). Dao et al. (2022) in-                 serial-position effect plays a role in understanding
stead provide a faster exact attention by a carefully-          how humans develop short- and long-term mem-
ory. Observing a serial-position-like effect in lan-     Iz Beltagy, Matthew E. Peters, and Arman Cohan.
guage models is perhaps surprising, since the self-         2020. Longformer: The long-document trans-
attention mechanisms underlying Transformer lan-            former. ArXiv:2004.05150.
guage models is technically equally capable of re-
trieving any token from their contexts.                  Hyung Won Chung, Le Hou, Shayne Longpre, Bar-
                                                           ret Zoph, Yi Tay, William Fedus, Yunxuan Li,
7   Conclusion                                             Xuezhi Wang, Mostafa Dehghani, Siddhartha
                                                           Brahma, Albert Webson, Shixiang Shane Gu,
We empirically study how language models use               Zhuyun Dai, Mirac Suzgun, Xinyun Chen,
long input contexts via a series of controlled ex-         Aakanksha Chowdhery, Alex Castro-Ros, Marie
periments. We show that language model perfor-             Pellat, Kevin Robinson, Dasha Valter, Sharan
mance degrades significantly when changing the             Narang, Gaurav Mishra, Adams Yu, Vincent
position of relevant information, indicating that          Zhao, Yanping Huang, Andrew Dai, Hongkun
models struggle to robustly access and use infor-         Yu, Slav Petrov, Ed H. Chi, Jeff Dean, Jacob
mation in long input contexts. In particular, per-         Devlin, Adam Roberts, Denny Zhou, Quoc V.
formance is often lowest when models must use              Le, and Jason Wei. 2022. Scaling instruction-
information in the middle of long input contexts.          finetuned language models. ArXiv:2210.11416.
We conduct a preliminary investigation of the role
of (i) model architecture, (ii) query-aware contextu-    Zihang Dai, Zhilin Yang, Yiming Yang, Jaime
alization, and (iii) instruction fine-tuning to better     Carbonell, Quoc Le, and Ruslan Salakhutdinov.
understand how they affect how language models             2019. Transformer-XL: Attentive language mod-
use context. Finally, we conclude with a practi-           els beyond a fixed-length context. In Proc. of
cal case study of open-domain question answering,          ACL.
finding that the performance of language model
readers saturates far before retriever recall. Our       Michał Daniluk, Tim Rocktäschel, Johannes Welbl,
results and analysis provide a better understanding       and Sebastian Riedel. 2017. Frustratingly short
of how language models use their input context            attention spans in neural language modeling. In
and provides new evaluation protocols for future          Proc. of ICLR.
long-context models.                                     Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra,
                                                           and Christopher Ré. 2022. FlashAttention: Fast
Acknowledgments
                                                           and memory-efficient exact attention with IO-
We would like to thank Luke Zettlemoyer, who               awareness. ArXiv:2205.14135.
served as our TACL action editor, and the the
anonymous reviewers for their comments and feed-         Hermann Ebbinghaus. 1913. Memory: A contribu-
back. We also thank Claudiu Leoveanu-Condrei,              tion to experimental psychology. H. A. Ruger &
Megan Leszczynski, Dmytro Okhonko, Maithra                 C. E. Bussenius, Trans.
Raghu, Eric Wallace and Sang Michael Xie for             Albert Gu, Karan Goel, and Christopher Ré. 2022.
feedback and discussions that helped improve this          Efficiently modeling long sequences with struc-
work. Further, we are grateful to Sewon Min for            tured state spaces. In Proc. of ICLR.
her help with the AmbigQA dataset. This work
was supported by the Stanford Center for Research        Maor Ivgi, Uri Shaham, and Jonathan Berant. 2023.
on Foundation Models (CRFM), by OpenAI via                Efficient long-text understanding with short-text
an API credits grant to the Stanford CRFM, and            models. Transactions of the Association for
by Anthropic via the Claude academic access pro-          Computational Linguistics, 11:284–299.
gram.
                                                         Gautier Izacard, Mathilde Caron, Lucas Hosseini,
                                                           Sebastian Riedel, Piotr Bojanowski, Armand
References                                                 Joulin, and Edouard Grave. 2021. Unsupervised
                                                           dense information retrieval with contrastive
Avi Arampatzis, Jaap Kamps, and Stephen Robert-            learning. ArXiv:2112.09118.
  son. 2009. Where to stop reading a ranked list?
  threshold optimization using truncated score dis-      Gautier Izacard and Edouard Grave. 2021. Lever-
  tributions. In Proc. of SIGIR.                           aging passage retrieval with generative models
  for open domain question answering. In Proc.         Bennet B. Murdock Jr. 1962. The serial position
  of EACL.                                               effect of free recall. Journal of experimental
                                                         psychology, 64(5):482.
Nikhil Kandpal, Haikang Deng, Adam Roberts,
  Eric Wallace, and Colin Raffel. 2022. Large lan-     Joe O’Connor and Jacob Andreas. 2021. What con-
  guage models struggle to learn long-tail knowl-        text features can Transformer language models
  edge. ArXiv:2211.08411.                                use? In Proc. of ACL.
Urvashi Khandelwal, He He, Peng Qi, and Dan
  Jurafsky. 2018. Sharp nearby, fuzzy far away:        Dimitris Papailiopoulos, Kangwook Lee, and Jy-
  How neural language models use context. In             yong Sohn. 2023. A little retrieval test for
  Proc. of ACL.                                          large language models. https://github.com/
                                                         anadim/the-little-retrieval-test.
Kalpesh Krishna, Yapei Chang, John Wieting, and
  Mohit Iyyer. 2022. RankGen: Improving text           Bo Peng. 2023. RWKV-LM. https://github.
  generation with large ranking models. In Proc.         com/BlinkDL/RWKV-LM.
  of EMNLP.
                                                       Hao Peng, Nikolaos Pappas, Dani Yogatama, Roy
Tom Kwiatkowski, Jennimaria Palomaki, Olivia             Schwartz, Noah Smith, and Lingpeng Kong.
  Redfield, Michael Collins, Ankur Parikh, Chris         2021. Random feature attention. In Proc. of
  Alberti, Danielle Epstein, Illia Polosukhin, Jacob     ICLR.
  Devlin, Kenton Lee, Kristina Toutanova, Llion
  Jones, Matthew Kelcey, Ming-Wei Chang, An-           Fabio Petroni, Patrick Lewis, Aleksandra Piktus,
  drew M. Dai, Jakob Uszkoreit, Quoc Le, and             Tim Rocktäschel, Yuxiang Wu, Alexander H
  Slav Petrov. 2019. Natural Questions: A bench-         Miller, and Sebastian Riedel. 2020. How context
  mark for question answering research. Trans-           affects language models’ factual predictions. In
  actions of the Association for Computational           Proc. of AKBC.
  Linguistics, 7:452–466.

Kenton Lee, Ming-Wei Chang, and Kristina               Michael Poli, Stefano Massaroli, Eric Nguyen,
  Toutanova. 2019. Latent retrieval for weakly          Daniel Y. Fu, Tri Dao, Stephen Baccus, Yoshua
  supervised open domain question answering. In         Bengio, Stefano Ermon, and Christopher Ré.
  Proc. of ACL.                                         2023. Hyena hierarchy: Towards larger con-
                                                        volutional language models. In Proc. of ICML.
Mina Lee, Percy Liang, and Qian Yang. 2022.
 CoAuthor: Designing a human-AI collaborative          Ofir Press, Noah A. Smith, and Mike Lewis. 2021.
 writing dataset for exploring language model ca-        Shortformer: Better language modeling using
 pabilities. In Proc. of CHI.                            shorter inputs. In Proc. of ACL.

Dacheng Li, Rulin Shao, Anze Xie, Ying Sheng,          Ofir Press, Noah A. Smith, and Mike Lewis. 2022.
  Lianmin Zheng, Joseph E. Gonzalez, Ion Stoica,         Train short, test long: Attention with linear bi-
  Xuezhe Ma, , and Hao Zhang. 2023. How long             ases enables input length extrapolation. In Proc.
  can open-source LLMs truly promise on context          of ICLR.
  length?

Alex Mallen, Akari Asai, Victor Zhong, Rajarshi        Guanghui Qin, Yukun Feng, and Benjamin
  Das, Daniel Khashabi, and Hannaneh Hajishirzi.        Van Durme. 2023. The NLP task effectiveness
  2023. When not to trust language models: In-           of long-range transformers. In Proc. of EACL.
  vestigating effectiveness of parametric and non-
  parametric memories. In Proc. of ACL.                Colin Raffel, Noam Shazeer, Adam Roberts,
                                                         Katherine Lee, Sharan Narang, Michael Matena,
Sewon Min, Julian Michael, Hannaneh Hajishirzi,          Yanqi Zhou, Wei Li, and Peter J. Liu. 2020. Ex-
  and Luke Zettlemoyer. 2020. AmbigQA: An-               ploring the limits of transfer learning with a uni-
  swering ambiguous open-domain questions. In            fied text-to-text Transformer. Journal of Ma-
  Proc. of EMNLP.                                        chine Learning Research, 21(140):1–67.
Ori Ram, Yoav Levine, Itay Dalmedigos, Dor              Schuster, Huaixiu Steven Zheng, Denny Zhou,
  Muhlgay, Amnon Shashua, Kevin Leyton-                 Neil Houlsby, and Donald Metzler. 2023.
  Brown, and Yoav Shoham. 2023.           In-           UL2: Unifying language learning paradigms.
  context retrieval-augmented language models.          ArXiv:2205.05131.
  ArXiv:2302.00083.
                                                      Romal Thoppilan, Daniel De Freitas, Jamie Hall,
Ohad Rubin and Jonathan Berant. 2023. Long-             Noam Shazeer, Apoorv Kulshreshtha, Heng-
  range language modeling with self-retrieval.          Tze Cheng, Alicia Jin, Taylor Bos, Leslie
 ArXiv:2306.13421.                                      Baker, Yu Du, YaGuang Li, Hongrae Lee,
                                                        Huaixiu Steven Zheng, Amin Ghafouri, Marcelo
Chinnadhurai Sankar, Sandeep Subramanian, Chris         Menegali, Yanping Huang, Maxim Krikun,
  Pal, Sarath Chandar, and Yoshua Bengio. 2019.         Dmitry Lepikhin, James Qin, Dehao Chen,
  Do neural dialog systems use the conversation         Yuanzhong Xu, Zhifeng Chen, Adam Roberts,
  history effectively? an empirical study. In Proc.     Maarten Bosma, Vincent Zhao, Yanqi Zhou,
  of ACL.                                               Chung-Ching Chang, Igor Krivokon, Will Rusch,
Timo Schick, Jane Dwivedi-Yu, Roberto Dessì,            Marc Pickett, Pranesh Srinivasan, Laichee Man,
  Roberta Raileanu, Maria Lomeli, Luke Zettle-          Kathleen Meier-Hellstern, Meredith Ringel Mor-
  moyer, Nicola Cancedda, and Thomas Scialom.           ris, Tulsee Doshi, Renelito Delos Santos, Toju
  2023. Toolformer: Language models can teach           Duke, Johnny Soraker, Ben Zevenbergen, Vin-
  themselves to use tools.                              odkumar Prabhakaran, Mark Diaz, Ben Hutchin-
                                                        son, Kristen Olson, Alejandra Molina, Erin
Uri Shaham, Maor Ivgi, Avia Efrat, Jonathan Be-         Hoffman-John, Josh Lee, Lora Aroyo, Ravi
  rant, and Omer Levy. 2023. ZeroSCROLLS: A             Rajakumar, Alena Butryna, Matthew Lamm,
  zero-shot benchmark for long text understanding.      Viktoriya Kuzmina, Joe Fenton, Aaron Cohen,
  ArXiv:2305.14196.                                     Rachel Bernstein, Ray Kurzweil, Blaise Aguera-
                                                        Arcas, Claire Cui, Marian Croak, Ed Chi, and
Vatsal Sharan, Sham Kakade, Percy Liang, and            Quoc Le. 2022. LaMDA: Language models for
  Gregory Valiant. 2018. Prediction with a short        dialog applications. ArXiv:2201.08239.
  memory. In Proc. of STOC.
                                                      Hugo Touvron, Thibaut Lavril, Gautier Izac-
Weijia Shi, Sewon Min, Michihiro Yasunaga, Min-         ard, Xavier Martinet, Marie-Anne Lachaux,
 joon Seo, Rich James, Mike Lewis, Luke Zettle-        Timothée Lacroix, Baptiste Rozière, Naman
 moyer, and Wen tau Yih. 2023. REPLUG:                  Goyal, Eric Hambro, Faisal Azhar, Aurelien
 Retrieval-augmented black-box language mod-            Rodriguez, Armand Joulin, Edouard Grave,
 els. ArXiv:2301.12652.                                 and Guillaume Lample. 2023a.         LLaMA:
Kurt Shuster, Jing Xu, Mojtaba Komeili, Da Ju,          Open and efficient foundation language models.
  Eric Michael Smith, Stephen Roller, Megan            ArXiv:2302.13971.
  Ung, Moya Chen, Kushal Arora, Joshua Lane,          Hugo Touvron, Louis Martin, Kevin Stone, Pe-
  Morteza Behrooz, William Ngan, Spencer Poff,          ter Albert, Amjad Almahairi, Yasmine Babaei,
  Naman Goyal, Arthur Szlam, Y-Lan Boureau,             Nikolay Bashlykov, Soumya Batra, Prajjwal
  Melanie Kambadur, and Jason Weston. 2022.             Bhargava, Shruti Bhosale, Dan Bikel, Lukas
  BlenderBot 3: a deployed conversational agent         Blecher, Cristian Canton Ferrer, Moya Chen,
  that continually learns to responsibly engage.        Guillem Cucurull, David Esiobu, Jude Fernan-
 ArXiv:2208.03188.                                      des, Jeremy Fu, Wenyin Fu, Brian Fuller, Cyn-
Simeng Sun, Kalpesh Krishna, Andrew Mattarella-         thia Gao, Vedanuj Goswami, Naman Goyal, An-
  Micke, and Mohit Iyyer. 2021. Do long-range           thony Hartshorn, Saghar Hosseini, Rui Hou,
  language models actually use long-range con-          Hakan Inan, Marcin Kardas, Viktor Kerkez,
  text? In Proc. of EMNLP.                              Madian Khabsa, Isabel Kloumann, Artem Ko-
                                                        renev, Punit Singh Koura, Marie-Anne Lachaux,
Yi Tay, Mostafa Dehghani, Vinh Q. Tran, Xavier         Thibaut Lavril, Jenya Lee, Diana Liskovich,
  Garcia, Jason Wei, Xuezhi Wang, Hyung Won            Yinghai Lu, Yuning Mao, Xavier Martinet, Todor
  Chung, Siamak Shakeri, Dara Bahri, Tal                Mihaylov, Pushkar Mishra, Igor Molybog, Yixin
    Nie, Andrew Poulton, Jeremy Reizenstein, Rashi                           20 Total Retrieved Documents
                                                                          (~4K tokens, unambiguous questions)
    Rungta, Kalyan Saladi, Alan Schelten, Ruan
    Silva, Eric Michael Smith, Ranjan Subramanian,                   75
    Xiaoqing Ellen Tan, Binh Tang, Ross Taylor,
    Adina Williams, Jian Xiang Kuan, Puxin Xu,                       70

                                                          Accuracy
    Zheng Yan, Iliyan Zarov, Yuchen Zhang, An-
    gela Fan, Melanie Kambadur, Sharan Narang,                       65
    Aurelien Rodriguez, Robert Stojnic, Sergey
                                                                     60
    Edunov, and Thomas Scialom. 2023b. Llama
    2: Open foundation and fine-tuned chat models.
    ArXiv:2307.09288.                                                     1st   5th        10th     15th     20th
                                                                          Position of Document with the Answer
Ashish Vaswani, Noam Shazeer, Niki Parmar,                            claude-1.3                  gpt-3.5-turbo-16k-0613
  Jakob Uszkoreit, Llion Jones, Aidan N. Gomez,                       claude-1.3-100k             mpt-30b-instruct
                                                                      gpt-3.5-turbo-0613          longchat-13b-16k
  Łukasz Kaiser, and Illia Polosukhin. 2017. At-
  tention is all you need. In Proc. of NeurIPS.
                                                         Figure 12: Language model performance on a unam-
                                                         biguous subset of questions.
Sinong Wang, Belinda Z. Li, Madian Khabsa,
  Han Fang, and Hao Ma. 2020.              Lin-
  former: Self-attention with linear complexity.         B           Random Distractors in
  ArXiv:2006.04768.                                                  Multi-Document QA

Manzil Zaheer, Guru Guruganesh, Kumar Avinava            We also run multi-document question answering
 Dubey, Joshua Ainslie, Chris Alberti, Santiago          experiments with random Wikipedia documents as
 Ontanon, Philip Pham, Anirudh Ravula, Qifan             distractors, which allows us to ablate the impact
 Wang, Li Yang, and Amr Ahmed. 2020. Big                 of retrieved distractors (hard negatives). Note that
 Bird: Transformers for longer sequences. In             in this setting, the the document containing the an-
 Proc. of NeurIPS.                                       swer can often be identified with simple heuristics
                                                         (e.g., lexical overlap with the query). Figure 13
                                                         presents the results of this experiment. Although
A     Ambiguity in Multi-Document QA
                                                         all models have higher absolute accuracy in this
      Distractor Documents
                                                         setting, they surprisingly still struggle to reason
Following past work on NaturalQuestions-Open             over their entire input context, indicating that their
(Izacard et al., 2021; Izacard and Grave, 2021, inter    performance degradation is not solely due to an
alia), we use a Wikipedia dump from late 2018            inability to identify relevant documents.
as our retrieval corpus. However, this standard
                                                         C           Randomizing Distractor Order in
Wikipedia dump has a small amount of temporal
mismatch with the NaturalQuestions annotations.
                                                                     Multi-Document QA
   For example, consider the question “what nfl          Our prompt instructs the language model to use
team does robert griffin iii play for”. The Natu-        the provided search results to answer the question.
ralQuestions annotated answer is “currently a free       There may be a prior in the pre-training or instruc-
agent”. However, the Wikipedia retrieval corpus          tion fine-tuning data to treat search results as sorted
contains the information that he plays for the “Balti-   by decreasing relevance (i.e., the documents near
more Ravens”, since he was released from the team        the beginning of the input context are more likely to
between the Wikipedia dump’s timestamp and the           be useful than those at the end). To validate that our
NaturalQuestions annotation process.                     conclusions are not simply a byproduct of this bias,
   We use the ambiguity annotations of Min et al.        we run experiments with the modified instruction
(2020) to create a subset unambiguous questions.         “Write a high-quality answer for the given ques-
Experiments on this unambiguous subset of the            tion using only the provided search results (some
data show similar results and conclusions as the         of which might be irrelevant). The search results
experiments on the full questions collection (Fig-       are ordered randomly.” In addition, we randomly
ure 12).                                                 shuffle the k − 1 distractor documents.
                     20 Total Retrieved Documents
                   (~4K tokens, random distractors)

            80                                                                            20 Total Retrieved Documents
                                                                                         (~4K tokens, randomly ordered)
            75                                                                75
 Accuracy   70                                                                70


                                                                   Accuracy
            65                                                                65

                                                                              60
                 1st   5th        10th     15th     20th
                 Position of Document with the Answer                         55
             claude-1.3                  gpt-3.5-turbo-16k-0613
             claude-1.3-100k             mpt-30b-instruct                          1st      5th      10th     15th     20th
             gpt-3.5-turbo-0613          longchat-13b-16k                          Position of Document with the Answer
                                                                               claude-1.3                   gpt-3.5-turbo-16k-0613
Figure 13: Language model performance on multi-                                claude-1.3-100k              mpt-30b-instruct
document QA when using random distractors, rather                              gpt-3.5-turbo-0613           longchat-13b-16k
than retrieved distractors.
                                                                  Figure 14: Language model performance when random-
                                                                  izing the order of the distractors (rather than presenting
   Figure 14 presents the results of this experiment.
                                                                  them in order of decreasing relevance) and mentioning
We continue to see a U-shaped performance curve,                  as such in the prompt.
with performance degrading when language mod-
els must use information in the middle of their
input contexts. Comparing the results in §2.3 with
those when randomizing the distractor order and
mentioning such in the prompt, we see that ran-
domization slightly decreases performance when
the relevant information is at the very beginning
                                                                                      20 Total Retrieved Documents
of the context, and slightly increases performance
                                                                             90     (~4K tokens, 500 question sample)
when using information in the middle and end of
the context.
                                                                             80
D           GPT-4 Performance
                                                                  Accuracy
                                                                             70
We evaluate GPT-4 (8K) on a subset of 500 ran-
dom multi-document QA examples with 20 total                                 60
documents in each input context (Figure 15). GPT-
4 achieves higher absolute performance than any
                                                                             50
other language model, but still shows a U-shaped                                   1st      5th      10th     15th        20th
performance curve—its performance is highest                                       Position of Document with the Answer
when relevant information occurs at the very start                             claude-1.3                        mpt-30b-instruct
or end of the context, and performance degrades                                claude-1.3-100k                   longchat-13b-16k
when it must use information in the middle of its                              gpt-3.5-turbo-0613                gpt-4-0613
input context.                                                                 gpt-3.5-turbo-16k-0613

E           Llama-2 Performance                                   Figure 15: Although GPT-4 has higher absolute perfor-
                                                                  mance than other models, its performance still degrades
We evaluate Llama-2 (Touvron et al., 2023b) on                    when relevant information occurs in the middle of the
multi-document QA with 20 total documents in                      input context.
each input context. The Llama tokenizer pro-
duces longer sequences than the tokenizers for our
previously-studied models, so we discard 20 exam-
ples (out of 2655) that exceed Llama-2’s maximum
context length of 4096 tokens. We experiment with
models of varying sizes (7B, 13B, and 70B pa-
rameters), with and without additional supervised
fine-tuning and reinforcement learning from hu-
man feedback (“-chat-” models). The results are
presented in Figure 16.
   Comparing Llama-2 models of varying sizes, we
find that only the larger models (13B and 70B)
exhibit the U-shaped performance curve (i.e., both
primacy and recency bias)—the smallest Llama-
2 models (7B) are solely recency-biased. Given
these results, we hypothesize that prior work (e.g.,
Khandelwal et al., 2018; Sun et al., 2021) did not
previously observe any primacy bias in language
models because the models they studied were too                    20 Total Retrieved Documents (~4K tokens)
small (less than 1B parameters).                                  70
   Comparing between Llama-2 models with and
without additional supervised fine-tuning and re-                 60
inforcement learning from human feedback, we

                                                       Accuracy
see that additional fine-tuning dramatically im-                  50
proves performance on the multi-document QA
                                                                  40
task. The 7B models with and without additional
fine-tuning show minimal primacy bias, and are                    30
largely recency-biased. The 13B base model has
a dramatic primacy and recency bias—there is a                    20
20-point accuracy disparity between the best- and                      1st   5th       10th    15th     20th
worst-case performance. Applying additional fine-
                                                                       Position of Document with the Answer
tuning to the 13B seems to slightly reduce this                        Llama-2-7b-chat-hf        Llama-2-7b-hf
bias (10-point worst-case degradation), but the bias                   Llama-2-13b-chat-hf       Llama-2-13b-hf
remains significant. However, the 70B models
                                                                       Llama-2-70b-chat-hf       Llama-2-70b-hf
with and without additional fine-tuning have largely
similar trends (showing both primacy and recency        Figure 16: Multi-document QA performance (20 total
bias), and additional fine-tuning minimally changes     documents) of Llama-2 models of varying sizes (7B,
                                                        13B, 70B parameters), with and without additional su-
the positional bias severity.
                                                        pervised fine-tuning and reinforcement learning from
                                                        human feedback (“-chat-” models).
F     Token Counts
Table 2, Table 3, and Table 4 present the average and maximum number of tokens in each of the input
contexts for all experimental settings. Note that MPT-30B and MPT-30B-Instruct use the same tokenizer,
GPT-3.5-Turbo and GPT-3.5-Turbo (16K) use the same tokenizer, and Claude-1.3 and Claude-1.3 (100K)
use the same tokenizer. Furthermore, the Claude-1.3 tokenizer is the same as the GPT-3.5-Turbo tokenizer,
modulo some additional special tokens that do not appear in our data. As a result, the token counts for
these two model families is the same in our experimental settings.

                                                  Closed-Book                 Oracle
                                               avg ± stdev     max      avg ± stdev      max
                    LongChat-13B (16K)         55.6 ± 2.7       70     219.7 ± 48.5      588
                    MPT-30B                    43.5 ± 2.2       58     187.9 ± 41.8      482
                    GPT-3.5-Turbo              15.3 ± 2.2       29     156.0 ± 41.8      449
                    Claude-1.3                 15.3 ± 2.2       29     156.0 ± 41.8      449

Table 2: Token count statistics for each of the evaluated models on the closed-book and oracle multi-document
question answering settings.


                                     10 docs                      20 docs                      30 docs
                              avg ± stdev        max       avg ± stdev        max        avg ± stdev       max
    LongChat-13B (16K)      1749.9 ± 112.4      2511     3464.6 ± 202.3       4955     5181.9 ± 294.7      7729
    MPT-30B                  1499.7 ± 88.5      1907     2962.4 ± 158.4       3730     4426.9 ± 230.5      5475
    GPT-3.5-Turbo            1475.6 ± 86.5      1960     2946.2 ± 155.1       3920     4419.2 ± 226.5      6101
    Claude-1.3               1475.6 ± 86.5      1960     2946.2 ± 155.1       3920     4419.2 ± 226.5      6101

Table 3: Token count statistics for each of the evaluated models on each of the document question answering
settings.


                                 75 KV pairs                 140 KV pairs                  300 KV pairs
                             avg ± stdev       max       avg ± stdev         max        avg ± stdev        max
 LongChat-13B (16K)        5444.5 ± 19.1       5500    10072.4 ± 24.1       10139      21467.3 ± 35.9     21582
 MPT-30B                   4110.5 ± 23.8       4187     7600.9 ± 31.1        7687      16192.4 ± 46.6     16319
 GPT-3.5-Turbo             3768.7 ± 25.6       3844     6992.8 ± 34.1        7088      14929.4 ± 50.7     15048
 Claude-1.3                3768.7 ± 25.6       3844     6992.8 ± 34.1        7088      14929.4 ± 50.7     15048

Table 4: Token count statistics for each of the evaluated models on each of the key-value (KV) retrieval settings.
G     Full Multi-Document Question Answering Results
This section tabulates model performance when evaluated on the multi-document QA task with varying
numbers of documents (Figure 5). “Index n” indicates performance when the document with the answer
occurs at position n + 1, where lower indices are closer to the start of the input context. For example,
index 0 refers to performance when the document with the answer is placed at the very start of the context
(i.e., first amongst all documents).

G.1    10 Total Retrieved Documents

                          Model                     Index 0     Index 4    Index 9
                          Claude-1.3                 62.9%       58.3%      59.7%
                          Claude-1.3 (100K)          63.1%       58.3%      59.7%
                          GPT-3.5-Turbo              76.8%       61.2%      62.4%
                          GPT-3.5-Turbo (16K)        76.9%       61.0%      62.5%
                          MPT-30B-Instruct           60.2%       56.2%      59.7%
                          LongChat-13B (16K)         72.1%       58.9%      58.5%

 Table 5: Model performance when evaluated on the multi-document QA task with 10 total retrieved documents.


G.2    20 Total Retrieved Documents

              Model                     Index 0    Index 4     Index 9    Index 14   Index 19
              Claude-1.3                 59.9%      55.9%       56.8%       57.2%      60.1%
              Claude-1.3 (100K)          59.8%      55.9%       57.0%       57.4%      60.0%
              GPT-3.5-Turbo              75.8%      57.2%       53.8%       55.4%      63.2%
              GPT-3.5-Turbo (16K)        75.7%      57.3%       54.1%       55.4%      63.1%
              MPT-30B-Instruct           53.7%      51.8%       52.2%       52.7%      56.3%
              LongChat-13B (16K)         68.6%      57.4%       55.3%       52.5%      55.0%

 Table 6: Model performance when evaluated on the multi-document QA task with 20 total retrieved documents.


G.3    30 Total Retrieved Documents

    Model                   Index 0   Index 4     Index 9     Index 14    Index 19   Index 24   Index 29
    Claude-1.3               59.1%      55.1%     54.8%         55.7%       56.4%      56.2%      59.9%
    Claude-1.3 (100K)        59.1%      55.1%     54.9%         55.7%       56.6%      56.1%      60.0%
    GPT-3.5-Turbo (16K)      73.4%      55.1%     50.5%         50.9%       51.8%      54.9%      63.7%
    MPT-30B-Instruct         51.6%      51.3%     51.2%         49.0%       49.6%      51.3%      54.1%
    LongChat-13B (16K)       66.9%      54.8%     52.5%         52.9%       52.2%      51.3%      55.1%

 Table 7: Model performance when evaluated on the multi-document QA task with 30 total retrieved documents.

