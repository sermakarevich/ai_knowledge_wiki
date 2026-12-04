[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Definition Examples: Initial vs Refined (Figure 5)
**In one sentence:** Figure 5 contrasts initial, refined, and comparative definitions for the label "Review", showing how refined definitions add mentions of other labels and demonstration definitions fit to SOTAB V2 domains, while early results show background-only definitions harm performance and demonstration/refined definitions improve F1.
## Key points
- Figure 5 compares initial, refined, and comparative definitions for the label "Review".
- Both initial and refined definitions contain a descriptive sentence about the term, while the comparative definition is based mostly on keywords and what column values should contain to be annotated with the label Review.
- Refined definitions mention other labels, as seen in the last sentence of the definition, while comparative definitions include a more detailed analysis of two labels.
- The initial definition gives a general overview of the meaning of the term review, while demonstration definitions are fitted to the training set, with mentioned domains books and products being domains in the SOTAB V2 dataset.
- All generated definitions are made available in the authors' repository.
- Definitions generated only from the model's background knowledge harm performance of all tested models in three datasets when compared to zero-shot.
- Including demonstration definitions increases F1 by an average of 2.4% in 11 out of 12 setups versus 0-shot (smallest: 0.1% for Limaye with Llama-8B; largest: 4.2% for gpt-4o Limaye), and refined definitions add an average 3.9% over demonstration definitions in 10 out of 12 cases, reaching the highest F1 in 10 out of 12 cases with at least 2.4% gain over zero-shot.
---
## Examples of generated definitions
**Covers:** Figure 5: Example of initial, refined and comparative definitions for the label "Review"

> "In Figure 5, we show a textual comparison between initial, refined and comparative definitions for the label "Review"."

- Initial and refined definitions each have "a descriptive sentence about the term", while "the comparative definition is based mostly on keywords and what the column values should contain to be able to be annotated with the label Review."
- "While in refined definitions we have mentions of other labels as seen in the last sentence of the definition, the comparative definitions include a more detailed analysis of two labels."
- "Finally, the initial definition includes a general overview of the meaning of term review, while in the demonstration definitions the definition is fitted to the training set as the domains mentioned, books and products, are domains in the SOTAB V2 dataset."
- "We make all the generated definitions available in our repository."

## Results and cost analysis
**Covers:** Section 5.2 Results and Cost Analysis; Table 5 (SOTAB V2 and Limaye), Table 6 (WikiTURL)

> "The results of using our four types of definitions on the SOTAB V2 and Limaye datasets are listed in Table 5, while the results for the WikiTURL dataset are listed in Table 6."

- "From the results, we see that the inclusion of the definitions generated only from the background knowledge of the model harms the performance of all the tested models in three datasets when compared to the zero-shot baseline."
- "On the other hand, including the demonstration definitions in the prompts increase the F1 score by an average of 2.4% in 11 out of 12 setups compared to 0-shot, with the smaller improvement for the Limaye dataset using the Llama-8B model with an increase of 0.1% and the largest improvement for gpt-4o Limaye results with an increase of 4.2%."
- "The refined definitions bring in 10 out of 12 cases an additional average increase of 3.9% to the F1 score compared to the demonstration definitions."
- "Comparing the usage of the refined definitions to the zero-shot scenario (Δ0-shot in the tables), we have an overall increase in F1 score of at least 2.4%."
- "Overall, in 10 out of 12 cases, the refined definitions help the models reach the highest F1 score out of all other definitions."
- "In contrast to our idea that comparative definitions can help the models distinguish better between the different labels, comparative definitions do not reach a higher F1 score than refined definitions in 11 out of 12 cases."

**Covers:** Figure 5 example of initial, refined and comparative definitions for "Review"; Section 5.2 results for definition types including zero-shot harm, demonstration (+2.4% avg, 11/12), refined (+3.9% avg over demonstration, 10/12; ≥2.4% over zero-shot; best in 10/12), comparative below refined in 11/12.
