> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: RL Training Curves and Context Length Awareness

**In one sentence:** The appendix shows RL training curves for Qwen3.5-9B on BrowseComp-Plus (Figure 21) and a diagnostic (Figure 22) showing that existing LMs estimate their own context length poorly at long lengths, though token-count hints help substantially.

## Key points
- Figure 21 reports RL training of Qwen3.5-9B on OpenResearcher, evaluated on BrowseComp-Plus with a 32K context limit, through training step 70.
- Figure 21(a) plots accuracy and prefix-reuse PFLOPs per question against training step; Figure 21(b) plots accuracy against compute, shaded light to dark by training step. (The chunk contains only garbled axis fragments, so the curve values are not recoverable.)
- Context length awareness is defined as the ability to estimate how much of the context budget has been consumed and to decide when context editing or offloading is needed.
- Without such awareness, agents may rely on frequent external system interventions, which can leave stale or redundant information in future turns after context editing.
- In the diagnostic, models are given prompts of varying lengths and asked to estimate the number of tokens in the current context; in the longer-context regime they tend to predict recurring bucketed values such as 6.2K, 9.8K, or 10.4K tokens.
- Claude-4.6-Sonnet tends to underestimate context length, while GPT-5.4 achieves the strongest alignment between estimated and actual token counts among the three models.
- Token-count hints improve estimation, and hints closer to the estimation point are more effective.
- Conclusion: existing LMs have limited context-length awareness at long lengths, and future CLM training may incorporate such signals.

---

## Figure 21: RL training curves
Caption: "RL training curves. Qwen3.5-9B trained on OpenResearcher and evaluated on BrowseComp-Plus with a 32K context limit, through training step 70. (a) Accuracy and prefix-reuse PFLOPs per question against training step. (b) Accuracy against compute, shaded from light to dark by training step."

The extracted text includes only stray axis labels (Accuracy (%), Training step, PFLOPs / question), with no readable data points.

## G. Analysis on the Context Length Awareness of Existing LMs
**Motivation.** "An important capability for CLMs is context length awareness: the ability to estimate how much of the context budget has been consumed and to decide when context editing or offloading is needed."

**Diagnostic.** Each model gets prompts of varying lengths and is asked to estimate the token count of the current context. Figure 22 compares estimated against actual lengths.

**Findings**
| Observation | Detail |
|---|---|
| Bucketed predictions | Recurring values in long contexts, e.g. 6.2K, 9.8K, 10.4K tokens |
| Conjecture | Buckets may reflect token-counting patterns seen in pretraining or post-training |
| Claude-4.6-Sonnet | Tends to underestimate context length |
| GPT-5.4 | Strongest alignment of estimated vs actual among the three models |
| Hints | Token-count hints improve estimation; closer hints work better |

**Figure 22 setup.** Each point compares a model's estimated context length with the provider-reported prompt length for the same 50 inputs. Panels vary the hint: none, or a token-count anchor at 25%, 50%, or 75% of the input. The dashed line is perfect calibration; legend values report mean absolute error (MAE) in tokens.

**Takeaway:** "These results indicate that existing LMs have limited context-length awareness at long context lengths, where environmental hints can help substantially. Future CLM training may incorporate such signals to improve context-length awareness."

**Covers:** Appendix Figure 21 (page 26) and Appendix section G with Figure 22 (page 27)
