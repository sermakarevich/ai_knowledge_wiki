[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References [48]–[53] and Appendix Prompts
**In one sentence:** This chunk preserves bibliography entries [48]–[53] together with garbled figure-axis fragments and the Appendix A.1–A.2 prompt templates for topic-name refinement and keyword selection.
## Key points
- Entry [48] is Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych (2021), BEIR benchmark for zero-shot evaluation of information retrieval models, arXiv:2104.08663.
- Entry [49] is Henning Wachsmuth, Shahbaz Syed, and Benno Stein (2018), retrieval of the best counterargument without prior topic knowledge, ACL 2018 Volume 1: Long Papers, pages 241–251.
- Entry [50] is David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan, and Hannaneh Hajishirzi (2020), fact-or-fiction scientific-claim verification, arXiv:2004.14974.
- Entry [51] is Orion Weller, Kyle Lo, David Wadden, Dawn Lawrie, Benjamin Van Durme, Arman Cohan, and Luca Soldaini (2023), study of when generative query and document expansions fail, arXiv:2309.08541.
- Entry [52] is THW Westerveld, Wessel Kraaij, and Djoerd Hiemstra (2002), retrieving web pages using content, links, urls and anchors, TREC-10 2001, NIST, pages 663–672.
- Entry [53] is Le Zhao and Jamie Callan (2010), term necessity prediction, Proceedings of the 19th ACM international conference on Information and knowledge management, pages 259–268.
- Appendix A.1 specifies a few-shot template for natural-language topic-name generation that takes sample texts plus keywords and requires exactly one output line starting with `topic: ` followed only by the concise label.
---
## Bibliography entries [48]–[53]
| No. | Verbatim entry as present in chunk |
|---|---|
| [48] | Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. 2021. Beir: A heterogenous benchmark for zero-shot evaluation of information retrieval models. arXiv preprint arXiv:2104.08663 (2021). |
| [49] | Henning Wachsmuth, Shahbaz Syed, and Benno Stein. 2018. Retrieval of the best counterargument without prior topic knowledge. In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). 241–251. |
| [50] | David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan, and Hannaneh Hajishirzi. 2020. Fact or fiction: Verifying scientific claims. arXiv preprint arXiv:2004.14974 (2020). |
| [51] | Orion Weller, Kyle Lo, David Wadden, Dawn Lawrie, Benjamin Van Durme, Arman Cohan, and Luca Soldaini. 2023. When do generative query and document expansions fail? a comprehensive study across methods, retrievers, and datasets. arXiv preprint arXiv:2309.08541 (2023). |
| [52] | THW Westerveld, Wessel Kraaij, and Djoerd Hiemstra. 2002. Retrieving web pages using content, links, urls and anchors. In Tenth Text REtrieval Conference, TREC-10 2001. National Institute for Science and Technology (NIST), 663–672. |
| [53] | Le Zhao and Jamie Callan. 2010. Term necessity prediction. In Proceedings of the 19th ACM international conference on Information and knowledge management. 259–268. |

## Appendix A.1 — Prompt for Topic Name Refinement
- Heading present in chunk: `A.1 Prompt for Topic Name Refinement` with subheading `Few-shot Template for Natural Language Topic Name Generation`.
- Template instruction present: `You will extract a short topic label from given documents and keywords.`
- Template states: `Here are four examples of topics you created before:` followed by `Example 1`, `Example 2`, `Example 3`, `Example 4` (only Example 1 body is legible in this chunk).
- Verbatim Example 1 sample texts:
  - `But if you believe the price will go down, the only way to buy low and sell high is to sell first and buy later.`
  - `With your comment, you have stated that your scenario is that you believe that the stock will go up long term, but you also believe that the stock is at a short-term peak and will drop in the near future.`
  - `You believe that the stock is a long-term buy, but for some reason you are guessing that the stock will drop in the short-term.`
- Verbatim Example 1 keywords and label: `Keywords: stock, the stock price, stock price, stock is, the price, buy, sell, value, share` and `Topic: Short-Term Stock Trading`.
- Verbatim task placeholders: `Sample texts from this topic: [DOCUMENTS]` and `Keywords: [KEYWORDS]`.
- Verbatim output instruction: `You MUST generate a single line as your response.` / `This line MUST start EXACTLY with 'topic: ' (including the space after the colon).` / `Following 'topic: ', provide ONLY the concise topic label.` / `Do NOT add any other text, explanations, numbering, markdown, or any content before or after this single line.`

## Appendix A.2 — Prompt for Keywords Selection
- Heading present in chunk: `A.2 Prompt for Keywords Selection`; no further prompt body is legible in this chunk.

## Fragmented figure text interleaved in chunk
- Legible axis and legend fragments only, not complete claims: `nDCG@10`, `Recall@100`, `Doc2Query`, `Doc2Query--`, `Zero-shot`, `Few-shot`, `Doc2Query++ (Ours)`, `Text Only ( =0.0)`, `(fusion weight for expanded queries index)`, `(a) SCIDOCS`, and numeric fragments `0.13–0.17`, `0.30–0.42`, `0.34–0.40`, `0.62–0.68`.

**Covers:** References [48]–[53]; Appendix A.1–A.2 prompt headings/template; interleaved SCIDOCS figure fragments
