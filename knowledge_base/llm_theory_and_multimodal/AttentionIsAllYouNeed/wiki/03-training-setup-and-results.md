> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Training Setup and Results
**In one sentence:** The Transformer is trained on WMT 2014 English-German (4.5M pairs) and English-French (36M sentences) with length-batched ~25K-token batches on 8×P100 GPUs using Adam with 4000-step warmup plus residual dropout and label smoothing, and the resulting base and big models set new BLEU records at a fraction of prior training cost while ablations and parsing experiments support the design choices.
## Key points
- Training data: WMT 2014 English-German with about 4.5 million sentence pairs encoded by byte-pair encoding with a shared source-target vocabulary of about 37000 tokens; English-French uses the larger WMT 2014 set of 36M sentences with a 32000 word-piece vocabulary.
- Batching: sentence pairs are batched by approximate sequence length, with each training batch containing approximately 25000 source tokens and 25000 target tokens.
- Hardware and schedule: one machine with 8 NVIDIA P100 GPUs; base models take about 0.4 seconds per step for 100,000 steps (12 hours), while big models take 1.0 seconds per step for 300,000 steps (3.5 days).
- Optimizer: Adam with β1 = 0.9, β2 = 0.98 and ϵ = 10−9, with learning rate increased linearly for the first warmup_steps = 4000 steps and decreased thereafter proportionally to the inverse square root of the step number per Eq. (3).
- Regularization: residual dropout (Pdrop = 0.1 for the base model) applied to each sub-layer output before the add-and-normalize step and to embedding-plus-positional-encoding sums in both stacks, plus label smoothing with ϵ_ls = 0.1 that "hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score."
- Translation results: big model reaches 28.4 BLEU on WMT 2014 English-to-German newstest2014 (over 2.0 BLEU above the best prior models including ensembles) and 41.0 BLEU in text / 41.8 in Table 2 on English-to-French, with base at 27.3/38.1, using beam size 4, length penalty α = 0.6, checkpoint averaging, and FLOPs estimated from training time × GPUs × sustained single-precision capacity.
- Variations and parsing: single-head attention is 0.9 BLEU worse than the best head setting while too many heads also hurt, reducing key size dk hurts quality, bigger models are better and dropout prevents over-fitting, sinusoidal versus learned positional encodings give nearly identical results, and a 4-layer transformer scores 91.3 F1 WSJ-only and 92.7 F1 semi-supervised on WSJ Section 23.
---
## 5.1 Training Data and Batching
Sentence pairs were batched together by approximate sequence length. Each training batch contained "a set of sentence pairs containing approximately 25000 source tokens and 25000 target tokens."
- EN-DE: "standard WMT 2014 English-German dataset consisting of about 4.5 million sentence pairs", "encoded using byte-pair encoding [3], which has a shared source-target vocabulary of about 37000 tokens."
- EN-FR: "significantly larger WMT 2014 English-French dataset consisting of 36M sentences and split tokens into a 32000 word-piece vocabulary [38]."
## 5.2 Hardware and Schedule
"We trained our models on one machine with 8 NVIDIA P100 GPUs."
- Base: "each training step took about 0.4 seconds", "trained the base models for a total of 100,000 steps or 12 hours."
- Big (bottom line of Table 3): "step time was 1.0 seconds", "trained for 300,000 steps (3.5 days)."
## 5.3 Optimizer
"We used the Adam optimizer [20] with β1 = 0.9, β2 = 0.98 and ϵ = 10−9."
- Schedule (Eq. 3): `lrate = d_model^-0.5 · min(step_num^-0.5, step_num · warmup_steps^-1.5)`; "increasing the learning rate linearly for the first warmup_steps training steps, and decreasing it thereafter proportionally to the inverse square root of the step number."
- "We used warmup_steps = 4000."
## 5.4 Regularization
"We employ three types of regularization during training:"
- Residual dropout: "We apply dropout [33] to the output of each sub-layer, before it is added to the sub-layer input and normalized. In addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. For the base model, we use a rate of Pdrop = 0.1."
- Label smoothing: "During training, we employed label smoothing of value ϵ_ls = 0.1 [36]. This hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score."
## 6.1 Machine Translation
Table 2 (newstest2014 BLEU and training cost in FLOPs, as printed in chunk):

| Model | EN-DE BLEU | EN-FR BLEU | EN-DE FLOPs | EN-FR FLOPs |
|---|---|---|---|---|
| ByteNet [18] | 23.75 |  |  |  |
| Deep-Att + PosUnk [39] |  | 39.2 |  | 1.0·10^20 |
| GNMT + RL [38] | 24.6 | 39.92 | 2.3·10^19 | 1.4·10^20 |
| ConvS2S [9] | 25.16 | 40.46 | 9.6·10^18 | 1.5·10^20 |
| MoE [32] | 26.03 | 40.56 | 2.0·10^19 | 1.2·10^20 |
| Deep-Att + PosUnk Ensemble [39] |  | 40.4 |  | 8.0·10^20 |
| GNMT + RL Ensemble [38] | 26.30 | 41.16 | 1.8·10^20 | 1.1·10^21 |
| ConvS2S Ensemble [9] | 26.36 | 41.29 | 7.7·10^19 | 1.2·10^21 |
| Transformer (base model) | 27.3 | 38.1 | 3.3·10^18 |  |
| Transformer (big) | 28.4 | 41.8 | 2.3·10^19 |  |

- EN-DE: "the big transformer model (Transformer (big) in Table 2) outperforms the best previously reported models (including ensembles) by more than 2.0 BLEU, establishing a new state-of-the-art BLEU score of 28.4"; "Training took 3.5 days on 8 P100 GPUs"; "Even our base model surpasses all previously published models and ensembles, at a fraction of the training cost of any of the competitive models."
- EN-FR: "our big model achieves a BLEU score of 41.0, outperforming all of the previously published single models, at less than 1/4 the training cost of the previous state-of-the-art model"; "The Transformer (big) model trained for English-to-French used dropout rate Pdrop = 0.1, instead of 0.3."
- Decoding/averaging: "For the base models, we used a single model obtained by averaging the last 5 checkpoints, which were written at 10-minute intervals. For the big models, we averaged the last 20 checkpoints. We used beam search with a beam size of 4 and length penalty α = 0.6 [38]." "We set the maximum output length during inference to input length + 50, but terminate early when possible [38]."
- FLOPs method: "We estimate the number of floating point operations used to train a model by multiplying the training time, the number of GPUs used, and an estimate of the sustained single-precision floating-point capacity of each GPU", with "values of 2.8, 3.7, 6.0 and 9.5 TFLOPS for K80, K40, M40 and P100, respectively."
## 6.2 Model Variations
Evaluated on English-to-German newstest2013 dev with beam search, no checkpoint averaging; "Unlisted values are identical to those of the base model"; "Listed perplexities are per-wordpiece, according to our byte-pair encoding, and should not be compared to per-word perplexities."
- Base row: N=6, d_model=512, d_ff=2048, h=8, d_k=64, d_v=64, Pdrop=0.1, ϵ_ls=0.1, 100K steps, PPL(dev)=4.92, BLEU(dev)=25.8, params 65×10^6.
- Big row: N=6, d_model=1024, d_ff=4096, h=16, Pdrop=0.3, 300K steps, PPL(dev)=4.33, BLEU(dev)=26.4, params 213×10^6.
- Selected variation rows (train steps, PPL, BLEU, params where printed): (A) h=1 d_k=512 d_v=512 → 5.29/24.9; h=4 d_k=128 d_v=128 → 5.00/25.5; h=16 d_k=32 d_v=32 → 4.91/25.8; h=32 d_k=16 d_v=16 → 5.01/25.4; (B) d_k=16 → 5.16/25.1/58M, d_k=32 → 5.01/25.4/60M; (C) N=2 → 6.11/23.7/36M, N=4 → 5.19/25.3/50M, N=8 → 4.88/25.5/80M, d_model=256 with d_k=32 d_v=32 → 5.75/24.5/28M, d_model=1024 with d_k=128 d_v=128 → 4.66/26.0/168M, d_ff=1024 → 5.12/25.4/53M, d_ff=4096 → 4.75/26.2/90M; (D) Pdrop variations → 5.77/24.6 at 0.0, 4.95/25.5 at 0.2, and 4.67/25.3 at ϵ_ls=0.0, 5.47/25.7 at ϵ_ls=0.2; (E) "positional embedding instead of sinusoids" → 4.92/25.7.
- Findings quoted: "(A), we vary the number of attention heads and the attention key and value dimensions, keeping the amount of computation constant"; "While single-head attention is 0.9 BLEU worse than the best setting, quality also drops off with too many heads." "(B), we observe that reducing the attention key size dk hurts model quality. This suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial." "(C) and (D) that, as expected, bigger models are better, and dropout is very helpful in avoiding over-fitting." "(E) we replace our sinusoidal positional encoding with learned positional embeddings [9], and observe nearly identical results to the base model."
## 6.3 English Constituency Parsing
- Setup: "We trained a 4-layer transformer with d_model = 1024 on the Wall Street Journal (WSJ) portion of the Penn Treebank [25], about 40K training sentences"; semi-supervised with "the larger high-confidence and BerkleyParser corpora ... with approximately 17M sentences [37]." "We used a vocabulary of 16K tokens for the WSJ only setting and a vocabulary of 32K tokens for the semi-supervised setting."
- Tuning: "We performed only a small number of experiments to select the dropout, both attention and residual (section 5.4), learning rates and beam size on the Section 22 development set, all other parameters remained unchanged from the English-to-German base translation model."
- Challenge quoted: "This task presents specific challenges: the output is subject to strong structural constraints and is significantly longer than the input. Furthermore, RNN sequence-to-sequence models have not been able to attain state-of-the-art results in small-data regimes [37]."
- Table 4 (WSJ Section 23 F1): Vinyals & Kaiser et al. (2014) WSJ only 88.3; Petrov et al. (2006) WSJ only 90.4; Zhu et al. (2013) WSJ only 90.4; Dyer et al. (2016) WSJ only 91.7; Transformer (4 layers) WSJ only 91.3; Zhu et al. (2013) semi-supervised 91.3; Huang & Harper (2009) semi-supervised 91.3; McClosky et al. (2006) semi-supervised 92.1; Vinyals & Kaiser et al. (2014) semi-supervised 92.1; Transformer (4 layers) semi-supervised 92.7; Luong et al. (2015) multi-task 93.0; Dyer et al. (2016) generative 93.3.
**Covers:** Sections 5.1–6.3 (Training Data and Batching through English Constituency Parsing tables in this chunk)
