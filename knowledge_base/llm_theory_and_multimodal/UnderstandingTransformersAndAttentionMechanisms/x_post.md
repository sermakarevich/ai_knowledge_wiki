> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Understanding Transformers and Attention Mechanisms: An Introduction for Applied Mathematicians — X post

## Post

Interesting read on Transformers from Serret of Paul Scherrer Institute, as matrix math.
Attention is a lookup: queries score keys, weights mix values.
Sizing note, not new research: cached cost quadratic, not cubic.
Do you size KV cache before serving?
https://arxiv.org/pdf/2604.00965

## Long version

Interesting read on Transformers from Serret of Paul Scherrer Institute, as matrix math.
Attention is a lookup: queries score keys, weights mix values, heads in parallel catch different links.
I keep it as a sizing note, not new research: it shows if long context fits.
KV cache is 2 x layers x heads x length x width; uncached cost cubic, cached quadratic.
Sharpest point: latent cache equals standard attention, but rotary positions (RoPE) break the merge, so a side path is added.
Paper has no runs, only formulas plus tables for Llama 3 70B, Meta open model, and DeepSeek V2, mixture-of-experts model.
Do you size KV cache before serving long context?
https://arxiv.org/pdf/2604.00965

## Reply

Serret, Paul Scherrer Institute (arXiv, 2026)

## Media

Table 3 comparing Llama 3 70B, Gemma 3 27B and DeepSeek V2 configs

## Why this angle

The source's core idea is that the whole Transformer, through KV-cache and latent-attention savings, can be written as matrix math with explicit cost formulas; the post carries it in "as matrix math" plus "cached cost quadratic, not cubic".
I chose the sizing-note take over the RoPE-merging detail because the expert verdict rates it strong as teaching and sizing, weak as research, and the cubic-to-quadratic plus cache law is the one number a non-expert can use.
