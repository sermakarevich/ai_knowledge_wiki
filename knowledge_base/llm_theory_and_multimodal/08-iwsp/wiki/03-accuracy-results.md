> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Accuracy Results: Visible Accuracy, Parity, and Algorithmic vs NLP Models
**In one sentence:** iWSP-written models reach 100% hidden accuracy on algorithmic tasks (translating known algorithms into weights) but only crude, weaker approximations on NLP tasks, with all claims verified by a 200-word-description rebuild check.
## Key points
- Visible accuracy on NLP tasks is partial: TREC 87, Sentiment 72, Paraphrase 66, Inference 58 (per Figure 2a axis labels).
- Hidden accuracy reaches 100% on algorithmic tasks (Addition, Sorting, Boolean circuit, Digit counting, Decimal to binary, Multiplication, GCD, Linear interpolation, Edit distance, Date normalization, Smallest prime factor) but not on NLP tasks, where paraphrase stays below its baseline.
- Search improves over iterations: algorithmic runs reach 100% visible accuracy early and then find more compact models, while NLP runs taper off; thin lines track each run's best-so-far, thick lines average each group.
- Model-finding ability depends on the LLM: Claude Opus 5.5 finds far smaller models reaching 100% visible accuracy than Sonnet 5.5 or Haiku 5.5 (markers are geometric means over 2 runs, dashed lines are medians).
- GCD is implemented as the subtractive Euclidean algorithm: replacing (A, B) with (|A−B|, min(A,B)) preserves the GCD until (g, 0), built as one block of three ReLU units repeated 1,000 times.
- The best sentiment model has three stages: a shift register of attention heads feeding one neuron per each of 1,515 hand-written word patterns, a second attention layer that flips positive evidence after a negator within 15 characters, and a final summation layer.
- Vetting via the text bottleneck check: all 13 rebuilt models (2 seeds each) reach 100% hidden accuracy on algorithmic tasks, while rebuilt NLP models lose about 1.4 points of hidden accuracy on average.
## Figure 2 caption (verbatim claims)
**Covers:** Figure 2a–2f, Claude Opus 5.5 unless noted

> "Figure 2. iWSP writes exact, readable models for algorithmic tasks and weaker ones for NLP tasks."

- (a) Models reach 100% hidden accuracy on algorithmic tasks but not on NLP tasks, where paraphrase stays below its baseline; bars show hidden accuracy over 2 runs per task, and black lines mark always giving the most common answer.
- (b) The searches both improve over iterations: algorithmic runs reach 100% visible accuracy early and then find more compact models, while NLP runs taper off; thin lines follow each run's best model so far, and thick lines average each group from the open circle to the arrowhead.
- (c) The ability to find small accurate models depends on the LLM: Opus 5.5 finds far smaller models that reach 100% visible accuracy than Sonnet 5.5 or Haiku 5.5; markers show geometric means over 2 runs and dashed lines show medians.
- (d–e) GCD example: the subtractive Euclidean algorithm shown on one input pair (A=84→48→12→24→12→0→12; B=36→36→36→12→12→12→0, GCD 12), implemented as a simple repeating block of ReLU units computing max(A−B,0), max(B−A,0), max(A,0).
- (f) Sentiment example: "the character dramas which never reach satisfying conclusions" sums to −2 (Negative) because the negator flips a positive word (+1 → −1) within 15 characters; without "never" the same stem sums to +1 (Positive); blue +1, pink −1, gray passes through.
## iWSP models translate known algorithms into transformers
**Covers:** algorithmic-task implementations and caveats

- For algorithmic problems, the agent tends to implement known algorithms rather than conceiving new ideas.
- Edit distance uses one block per row of the dynamic-programming table; multiplication adds shifted partial products.
- GCD uses the subtractive Euclidean algorithm, using the fact that any common divisor of A and B also divides A − B, so replacing the pair with (|A−B|, min(A,B)) preserves the greatest common divisor until the pair reaches (g, 0).
- iWSP implements GCD as one block of three ReLU units, repeated 1,000 times.
- Caveat stated in chunk: "100% performance on our eval tasks does not guarantee correct outputs on all inputs, there could be adversarial inputs not considered in the task or generalizations for which the network completely fails, e.g. our GCD test only specifies 3-digit inputs."
## iWSP NLP models are crude but interpretable
**Covers:** sentiment-model construction

- Without a known algorithm, iWSP builds simple rules that approximate what an NLP task requires.
- The best sentiment classification model has three stages, each built from standard transformer parts.
- A shift register made of attention heads feeds one neuron for each of 1,515 hand-written word patterns; a second attention layer looks back for a negator and flips positive evidence that follows it; a final layer adds up the evidence.
- "The negator is a crude rule, but is effective at composing terms in a way that simple words/ngrams fail to."
## Vetting interpretability: 200-word description rebuild check
**Covers:** text bottleneck check and audits

- All 13 rebuilt models (with 2 seeds each) reach 100% hidden accuracy on the algorithmic tasks; on NLP tasks rebuilt models lose about 1.4 points of hidden accuracy on average.
- Audit (i): no rebuilt model computes its weights from task data (either through training or corpus statistics).
- Audit (ii): rerunning the weight-writing code of all 34 rebuilt models on altered task data leaves their weights unchanged.
- Audit (iii): no session read files outside its sandbox.
- Rebuilt models are much closer to the original than a control that rebuilds without a description: on algorithmic tasks, rebuilt models have 1.74 times the original's parameters on geometric mean, against 2,043 times for the control; on NLP tasks, rebuilt hidden-set predictions correlate 0.74 on average against 0.51 for the control.
