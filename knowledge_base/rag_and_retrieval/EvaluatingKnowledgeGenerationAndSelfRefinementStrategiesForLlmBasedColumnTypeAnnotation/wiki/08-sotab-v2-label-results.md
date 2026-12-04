[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SOTAB V2 Per-Label Results (Table 7)
**In one sentence:** For gpt-4o on SOTAB V2, error-based refined definitions lower errors in 8 of 10 high-error labels and raise F1 by 4.5% over zero-shot prompting.
## Key points
- In zero-shot prompting gpt-4o has 10 SOTAB V2 labels with more than 5 errors, and this count drops to 7 labels when refined definitions are added to the prompt.
- Refined definitions decrease errors in 8 out of 10 high-error labels, and these decreases contribute to a 4.5% F1 increase over zero-shot prompting.
- The largest error drops are Mass (25 to 11, Δ −14), ItemList (10 to 1, Δ −9), uniText (7 to 1, Δ −6), and QuantitativeValue (6 to 2, Δ −4).
- Two high-error labels get worse with refined definitions: Number (13 to 14, Δ +1) and Time (10 to 13, Δ +3).
- Smaller improvements are Distance (20 to 17, Δ −3), weight (11 to 10, Δ −1), Energy (9 to 8, Δ −1), and ProductModel (7 to 6, Δ −1).
- For SOTAB V2 and WikiTURL with larger models gpt-mini and gpt-4o, generating demonstration definitions from demonstrations is more beneficial than using those demonstrations in few-shot prompting, with +0.8–9.5% F1, while refined definitions add at least +3.6% over few-shot prompting (Δ5-shot).
- For WikiTURL, adding definitions makes the model more reluctant to predict multiple labels per column, raising precision and giving a 4.9% Hamming Score increase over zero-shot; 4 of the 5 highest-error labels improve by at least 8 errors with refined definitions.
---
## Table 7: SOTAB V2 labels with more than 5 errors (gpt-4o)
**Covers:** Per-label results on SOTAB V2 (Table 7).

Table 7 reports, for gpt-4o, SOTAB V2 labels with more than 5 errors for 0-shot and knowledge prompting with refined definitions, and their difference (Δ0-shot):

| Label | 0-shot | refined | Δ0-shot |
|---|---|---|---|
| Mass | 25 | 11 | -14 |
| Distance | 20 | 17 | -3 |
| Number | 13 | 14 | +1 |
| weight | 11 | 10 | -1 |
| ItemList | 10 | 1 | -9 |
| Time | 10 | 13 | +3 |
| Energy | 9 | 8 | -1 |
| ProductModel | 7 | 6 | -1 |
| uniText | 7 | 1 | -6 |
| QuantitativeValue | 6 | 2 | -4 |

## Error analysis: how refinement improves CTA
The chunk states the comparison explicitly:

> "To check in more detail how the error-based refinement method improves the score for CTA, we compare the errors that gpt-4o makes when we use zero-shot prompting compared to using the refined definitions in the prompt."

> "In zero-shot prompting, we have 10 labels that have more than 5 errors, while this number decreases to 7 when using the refined definitions."

> "Overall the inclusion of the refined definitions helps in decreasing the errors in 8 out of 10 high-errors labels. These decreases in errors contribute to the increase of 4.5% F1 score compared to zero-shot prompting."

## Few-shot versus definitions context in the chunk
> "Comparing few-shot prompting to the demonstration definitions, we observe that for SOTAB V2 and WikiTURL for the larger models gpt-mini and gpt-4o, using demonstrations to generate demonstration definitions is more beneficial then using these demonstrations in few-shot prompting, with an increase of 0.8-9.5% F1."

> "Furthermore, using refined definitions brings an increase of at least 3.6% compared to few-shot prompting for these two models and datasets (Δ5-shot in the tables)."

> "For the Limaye dataset, this pattern can not be found as for 3 out of 4 models, the definitions are not better performing than few-shot prompting. Overall, we do not find one method that works best for all models and all datasets."

## WikiTURL false-positive note in the same Error Analysis
> "Regarding the WikiTURL dataset, we notice that we have a high number of False Positives (FPs) errors. The CTA problem in WikiTURL is multi-label, and the model can choose to predict more than one label per column."

> "Comparing zero-shot prompting and refined definitions, we notice that when we include the definitions into the prompt, the model is more reluctant to predict more labels, making the precision of the model higher and bringing the large increase of 4.9% in the Hamming Score compared to the zero-shot scenario (see Table 6)."

> "Out of 5 labels that have the highest errors broadcast.artist, broadcast.broadcast, people.person, music.musical_group, organization.organization and film.film_director, 4 out of 5 labels are improved by at least 8 errors when using the refined definitions."

**Covers:** Per-label results on SOTAB V2 (Table 7).
