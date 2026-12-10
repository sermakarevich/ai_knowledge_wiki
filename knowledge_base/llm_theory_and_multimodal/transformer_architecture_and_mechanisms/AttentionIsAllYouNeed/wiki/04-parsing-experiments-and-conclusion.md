> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Parsing Experiments and Conclusion
**In one sentence:** The Transformer generalizes to English constituency parsing with minimal task-specific tuning — beating all prior models except the Recurrent Neural Network Grammar — and the authors conclude it is the first fully attentional sequence-transduction model, faster to train and state-of-the-art on translation, with code released and future work aimed at other modalities and less sequential generation.
## Key points
- Constituency parsing used maximum output length of input length + 300, beam size 21, and α = 0.3 for both the WSJ-only and semi-supervised settings.
- Despite the lack of task-specific tuning, results in Table 4 are described as surprisingly well, better than all previously reported models except the Recurrent Neural Network Grammar [8].
- Unlike RNN sequence-to-sequence models [37], the Transformer outperforms the BerkeleyParser [29] even when training only on the WSJ training set of 40K sentences.
- The conclusion presents the Transformer as the first sequence transduction model based entirely on attention, replacing recurrent layers in encoder-decoder architectures with multi-headed self-attention.
- For translation, the Transformer trains significantly faster than recurrent- or convolutional-based architectures and reaches a new state of the art on both WMT 2014 English-to-German and English-to-French; on English-to-German the best model outperforms even all previously reported ensembles.
- Planned future work: extend the Transformer to input/output modalities other than text, investigate local restricted attention for large inputs/outputs such as images, audio, and video, and make generation less sequential.
- Training/evaluation code is available at https://github.com/tensorflow/tensor2tensor, with acknowledgements to Nal Kalchbrenner and Stephan Gouws.
---
## Constituency parsing setup
**Covers:** parsing experiment settings (chunk lines 3–4)

- Increased the maximum output length to input length + 300.
- Beam size of 21 and α = 0.3 for both WSJ only and the semi-supervised setting.

## Parsing results
**Covers:** Table 4 results discussion (chunk lines 5–9)

- "Our results in Table 4 show that despite the lack of task-specific tuning our model performs surprisingly well, yielding better results than all previously reported models with the exception of the Recurrent Neural Network Grammar [8]."
- "In contrast to RNN sequence-to-sequence models [37], the Transformer outperforms the BerkeleyParser [29] even when training only on the WSJ training set of 40K sentences."

## Conclusion
**Covers:** Section 7, Conclusion (chunk lines 11–22)

- "In this work, we presented the Transformer, the first sequence transduction model based entirely on attention, replacing the recurrent layers most commonly used in encoder-decoder architectures with multi-headed self-attention."
- "For translation tasks, the Transformer can be trained significantly faster than architectures based on recurrent or convolutional layers."
- "On both WMT 2014 English-to-German and WMT 2014 English-to-French translation tasks, we achieve a new state of the art. In the former task our best model outperforms even all previously reported ensembles."
- Future directions stated verbatim in spirit:
  - "We are excited about the future of attention-based models and plan to apply them to other tasks."
  - "We plan to extend the Transformer to problems involving input and output modalities other than text and to investigate local, restricted attention mechanisms to efficiently handle large inputs and outputs such as images, audio and video."
  - "Making generation less sequential is another research goals of ours."

## Code, acknowledgements, references
**Covers:** code link, acknowledgements, references [1]–[40], pages 10–12 (chunk lines 23–144)

- Code: "The code we used to train and evaluate our models is available at https://github.com/tensorflow/tensor2tensor."
- "Acknowledgements We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration."
- References [1]–[40] span pages 10–12, from Ba et al. layer normalization [1] through Zhu et al. shift-reduce constituent parsing [40]; key cited parsing baselines are Dyer et al. Recurrent neural network grammars [8], Petrov et al. BerkeleyParser [29], and Vinyals et al. Grammar as a foreign language [37].

## Attention-visualization fragment in this chunk
**Covers:** trailing figure-text fragment (chunk lines 145–164)

- Header fragment: "Input-Input Layer5 Attention Visualizations".
- Scattered tokens only (no usable claim): "American", "registration", "process", "<EOS>", "governments", "voting", "making", "difficult", "<pad>", plus fragments "It is ... spirit ... passed laws ... 2009 ...".
