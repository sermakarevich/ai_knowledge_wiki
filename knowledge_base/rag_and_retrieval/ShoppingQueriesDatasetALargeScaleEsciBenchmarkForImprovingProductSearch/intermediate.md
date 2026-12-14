> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search — Intermediate

## The problem

Product search looks solved on head queries, yet it still fails where it matters for shoppers and for the business, because frequent queries already return
near-perfect results with modern search while the long tail of vague, negated, attribute-heavy, and price-sensitive queries produces mistakes that cost engagement and trust.

The failure is most visible on mobile and voice, where showing even a small number of irrelevant items hurts the experience far more than on desktop, since the shopper sees fewer results and has less patience for scrolling past misses
compared to browsing a full desktop results page.

Binary relevance cannot express what a shopper actually wants, because a result can be wrong on the letter of the query yet right on intent, whereas a strict relevant-versus-irrelevant split forces the engine to either over-show or under-show such near-misses
compared to a graded scheme that distinguishes exact matches from usable replacements and accessories.

The canonical example is a query for iPhone where an iPhone charger appears, which many shoppers issuing that short query intend to buy and expect the engine to understand, so labeling it simply relevant overstates the match while labeling it simply irrelevant understates its usefulness
compared to treating it as a complementary accessory to an exact phone match.

Random sampling cannot supply the benchmark the field needs, because a random draw from production traffic is dominated by already-solved frequent queries and offers little research signal
compared to deliberate sampling of queries that produced mistakes in production baselines.

The paper therefore builds a public multilingual benchmark from real customer searches and the public Amazon catalog, deliberately biased toward difficult cases with behavioral click anomalies, negations, complex parse patterns, and unusual price distributions,
compared to the easy near-perfect queries that were filtered out rather than kept for evaluation.

## Main ideas

1. **Graded ESCI relevance for shopping intent.** Exact means every query specification is satisfied, such as material plus size in plastic water bottle
compared to looser matches, while Substitute means some aspect fails but the item still works as a functional replacement, such as fleece shown for a sweater query compared to an exact sweater.

2. **Complement versus Irrelevant as separate failures.** Complement covers items that do not satisfy the query but combine with an exact item, such as track pants for a running shoes query
compared to a standalone exact shoe match, while Irrelevant covers items that miss a central requirement, such as socks for a telescope query or wheat-flour bread for a gluten-free bread query compared to a valid substitute that could still be used alone.

3. **Breadth plus depth at large multilingual scale.** The full collection holds a large query count together with deep per-query judgments, averaging around twenty results per query
compared to prior large retrieval collections that tend to offer either many queries or deep judgments but not both, and it spans English alongside Spanish and Japanese compared to English-only shopping sets.

4. **Hard-query sampling instead of random sampling.** Behavioral signals for non-representative clicks and purchases, negation patterns such as energy bar without nuts, linguistically complex parses such as gluten free english biscuits, and price-distribution anomalies select challenging queries,
compared to random sampling plus removal of perfect-result queries and short queries drawn from the NLQEC collection to add linguistic difficulty.

5. **Audited triple annotation with majority-vote gold labels.** Every query-product pair receives multiple independent judgments from annotators who see the full Amazon detail page as on the live site, aggregated by majority vote into a gold label
compared to single-judge labeling that would leave more noise unchecked, and a careful re-inspection audit quantifies agreement rather than assuming the labels are clean.

6. **Two dataset sizes with three stratified tasks and graded metrics.** A larger superset supports classification and substitute identification while a smaller harder filtered subset supports ranking, both stratified by query into a large training share
compared to smaller equal public-test and private-test shares, with ranking scored by graded nDCG that weights Exact above Substitute above Complement above Irrelevant compared to flat binary metrics.

## How it works

Each example pairs shopper query text and identifiers with a candidate product described by title, description, bullet points, brand, color, and locale, plus the gold ESCI label linked to the Amazon catalog, so a model sees multiple representation levels from short titles to long descriptions
compared to title-only retrieval setups that discard descriptive evidence.

Annotation starts from candidates surfaced for the sampled hard queries, then trained annotators judge each pair against the ESCI definitions using the detail page, with at least triple coverage per pair and automatic majority vote as gold
compared to adjudication by a single annotator whose individual bias would directly become the label.

Splits are stratified by query, meaning all judgments for one query stay in the same training, public-test, or private-test partition with the bulk assigned to training
compared to equally sized public and private test partitions, which prevents leakage where a model memorizes query-specific quirks from training and is then tested on the same query compared to unstratified random splitting of individual pairs.

Task one is ranking: given a query and an unordered list of up to several dozen candidates guaranteed to contain at least one non-Irrelevant item, sort them from Exact through Substitute and Complement down to Irrelevant, scored with nDCG using sharply decaying gains for Exact
compared to much smaller gains for Substitute and Complement and zero gain for Irrelevant, so pushing an Exact item down is penalized far more than pushing a Complement item down compared to ungraded precision.

Task two is four-way classification of each query-product pair into Exact, Substitute, Complement, or Irrelevant, scored with micro-averaged F1 that pools decisions across the imbalanced classes
compared to macro-averaging that would give the rare Complement class equal weight to the dominant Exact class.

Task three reuses the same pairs for binary substitute identification, asking whether each pair is a Substitute or not, scored with F1 on the positive substitute class
compared to micro-F1 across four classes in the multiclass task, which focuses effort on the commercially important near-miss case where a shopper may accept a replacement compared to treating all errors alike.

Ranking baselines contrast lexical with neural matching: a Terrier BM25 index over product titles ranks all locales together with default configuration compared to fine-tuned neural rankers encoding query plus title, namely an MS MARCO Cross-Encoder fine-tuned on the United States training portion for English
compared to locale-specific fine-tuned multilingual MPNet models scored by cosine similarity for Spanish and Japanese.

Classification baselines freeze multilingual BERT and train only a small head: max-pooled query and title representations are concatenated and passed through a compact fully connected layer with dropout followed by a classification layer, trained for a few epochs with Adam
compared to full fine-tuning of all BERT weights, which keeps the baseline cheap and comparable across languages compared to a heavier per-locale tuned model.

## Evidence

Scale and skew define the learning problem, with the large classification version holding about one hundred thirty thousand queries and about two point six million judgments
compared to the smaller ranking subset holding about forty-eight thousand queries and about one point one million judgments, and with average depth near twenty judgments per query in the large version compared to around twenty-three in the small harder version.

Label imbalance is strong and differs by version, with Exact share near sixty-five percent in the large version compared to near forty-four percent in the small version, Substitute share near twenty-two percent in the large version
compared to near thirty-four percent in the small version, Complement share near three percent in the large version compared to near five percent in the small version, and Irrelevant share near ten percent in the large version compared to near seventeen percent in the small version.

Language share is English-dominated, with English holding near seventy-five percent of queries in the large version compared to near sixty-two percent in the small version, Spanish holding near twelve percent in the large version
compared to near seventeen percent in the small version, and Japanese holding near fourteen percent in the large version compared to near twenty-two percent in the small version.

Annotation quality is high on the coarse distinction and noisier on fine substitute judgments, with overall agreement near ninety-one percent on a hundred-case per-language audit compared to over ninety-six percent agreement when Substitute, Complement, and Irrelevant are collapsed into Not-Exact versus Exact, while about half of discrepancies are Irrelevant labels that re-judges considered valid Substitutes
compared to only about fifteen percent extreme Exact-versus-Irrelevant confusions attributed to outright mistakes.

Ranking shows a large neural advantage over untuned lexical search, with the neural combination reaching about zero point eight five nDCG on the public test compared to about zero point five six nDCG for default Terrier BM25 in the results table and about zero point five five nDCG in the prose, a gap that remains large even allowing for the table-versus-prose BM25 difference
compared to claiming either BM25 number alone without its counterpart.

The BM25 average is dragged down by Japanese handling, scoring only about zero point one four nDCG on Japanese compared to about zero point six eight nDCG on English and about zero point seven nDCG on Spanish, because the baseline used default configuration without Japanese-specific preprocessing
compared to the neural approach that uses dedicated multilingual models per locale.

The neural ranker is consistent across languages, scoring about zero point eight six nDCG on English compared to about zero point eight five nDCG on Spanish and about zero point eight four nDCG on Japanese, a spread of less than two nDCG points across locales
compared to the BM25 spread of more than fifty points from Japanese to Spanish.

Classification baselines leave more headroom and favor English, with Task two micro-F1 near zero point six six overall, built from about zero point six nine on English
compared to about zero point five eight on Spanish and about zero point six on Japanese, a deficit of roughly ten points for Spanish and Japanese versus English compared to the much tighter neural ranking spread.

Substitute identification is easier in absolute terms but still English-favored, with Task three F1 near zero point seven eight overall compared to near zero point six six micro-F1 on the harder four-way Task two, and per-locale scores near zero point eight on English
compared to near zero point seven six on Spanish and near zero point seven four on Japanese, gaps about half the size of the Task two English advantage compared to the wider four-way gap.

The authors conclude that all tasks but especially the two classification tasks show large room above these baselines, framing stronger multilingual semantic matching, better substitute modeling, and investigation of the English classification advantage as the central opportunities
compared to treating the released Cross-Encoder, MPNet, and frozen-BERT baselines as ceilings.

## How to apply it

Use the small harder subset when the goal is ranking quality and the large superset when the goal is classification or substitute detection, because the small version filters out easier queries in nDCG terms
compared to keeping everything, while the large version preserves the fuller Exact-heavy distribution with near sixty-five percent Exact compared to near forty-four percent Exact in the small version.

Train rankers with graded targets that respect the Exact-greater-than-Substitute-greater-than-Complement-greater-than-Irrelevant order and the steep one point zero versus zero point one versus zero point zero one versus zero gain scale, rather than binarizing Exact to one
compared to zero for all other labels as the baseline did for training convenience, then evaluate with nDCG so position errors on Exact items cost more than errors on Complement items compared to flat recall.

Treat substitute modeling as its own binary product decision, because Task three F1 near zero point seven eight overall compared to Task two micro-F1 near zero point six six shows substitutes can be found more reliably than the full four-way distinction can be made, which supports fallback ranking, query relaxation, and out-of-stock replacement
compared to only showing exact matches or nothing.

Budget annotation and error analysis for the Substitute-versus-Irrelevant boundary, since about half of audit discrepancies are lenient Substitute calls compared to only about fifteen percent extreme Exact-versus-Irrelevant errors, so guidelines and adjudication should focus on when a mismatch is fundamental to the shopper
compared to spending equal effort on already-reliable Exact-versus-Not-Exact decisions that exceed ninety-six percent agreement compared to ninety-one percent overall.

Expect and measure multilingual gaps explicitly, allocating per-locale tokenization, pretraining, and error review to Spanish and Japanese classification, because Task two English near zero point six nine micro-F1 compared to Spanish near zero point five eight and Japanese near zero point six shows a clear deficit versus English, while even the stronger Task three English near zero point eight
compared to Spanish near zero point seven six and Japanese near zero point seven four retains an English lead compared to assuming one multilingual model performs equally everywhere.

Do not copy the BM25 baseline configuration into production for Japanese, because its near zero point one four nDCG on Japanese compared to near zero point six eight on English exposes missing language-specific preprocessing rather than a fundamental lexical ceiling, so any lexical stage should be
compared with proper Japanese tokenization and tuning before concluding that neural re-ranking with near zero point eight four Japanese nDCG compared to near zero point eight six English nDCG is required everywhere.
