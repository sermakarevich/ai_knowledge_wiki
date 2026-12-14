> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# **Auctus: A Dataset Search Engine for** **Data Discovery and Augmentation** — Intermediate

## The problem

Open data publishing has created a paradox of abundance without access. Scientists, city agencies, and companies now release
large numbers of structured tables that could answer societal and business questions, yet those tables remain scattered across
domain portals, general portal infrastructure, data lakes, and the wider Web.

The scale makes manual hunting impractical, with Web-wide coverage illustrated by Google Dataset Search indexing over 30 million
datasets compared against the much smaller Auctus demo deployment covering over 19,000 datasets, so recall matters as much as precision.

The dominant search model only makes the problem harder because portals typically support keyword search over published metadata alone.
That metadata is often missing, incomplete, or inconsistent with the actual rows and columns inside the files, so a relevant table
may never match the words a user types.

Keyword search also cannot express the constraints working engineers actually have, such as records that fall inside a particular city
boundary, records that cover a particular multi-year period, tables with a usable temporal column at a desired resolution, or tables
that can be joined or stacked with a dataset already in hand.

Auctus responds to that gap by treating dataset search as content-based discovery plus augmentation, where the engine profiles what tables
truly contain, answers combined keyword plus spatial plus temporal plus source plus type constraints, finds tables that can extend a query
dataset, helps users judge relevance from summaries rather than metadata blurbs, and then materializes the chosen join or union.

## Main ideas

1. **Content-based profiling and indexing of actual table contents.** Auctus does not trust published descriptions to describe a dataset.
It downloads tables through repository plugins, infers column data types for categorical and numerical and spatial and temporal attributes,
computes type-dependent statistics such as value frequencies and central tendency and spread, and builds concise summaries that capture
attribute ranges rather than storing every row. Those summaries become the index: numerical and temporal summaries use range types
in Elasticsearch, spatial summaries use geo-shape types, and categorical join keys use Lazo sketches based on MinHash and locality-sensitive
hashing for set-overlap search. The effect is that queries match observed content, including spatial and temporal coverage, compared against
metadata-only search that can only match the words publishers happened to write.

2. **Expressive multi-constraint and data-integration query model.** Keywords are only the starting point for narrowing a collection.
Users can add a spatial constraint by drawing a bounding box or naming an administrative area that Auctus converts into a polygon, add a temporal
constraint by date range and resolution, restrict by source repository, and restrict by profiler-inferred attribute type. For reuse, the related-file
path supports data-integration queries from an input dataset supplied by upload or selected from prior results. Join search probes the type-specific
indices for attributes whose summaries intersect the input attribute summary, while union search looks for datasets with compatible types and similar
column names using fuzzy matching, compared against keyword filtering that cannot test joinability or stackability at all. Join candidates are ranked
by summary intersection and union candidates by name similarity, so structural compatibility orders results rather than text relevance alone.

3. **Result presentation designed for sense-making over tables.** Web documents can be judged from short text snippets, while tables cannot.
Auctus therefore shows snippets alongside a detail view with description and source, attribute names and inferred types, a sample of records,
per-column statistics with progressively detailed views including value distributions, and map visualizations of geographic extent for spatial tables.
That presentation lets an engineer check whether temporal coverage overlaps, whether spatial coverage overlaps, whether join keys share values,
and whether column semantics plausibly align, compared against a metadata blurb that would hide all of those failure modes.

4. **Configurable augmentation with materialization and provenance.** Discovery is only useful if the selected table can actually be merged.
Union results allow selection of matched column pairs for appending rows, while join results allow selection of join keys that determine which input
records match which result records, including manual choice when several candidate key pairs exist. Users drag desired result columns into an
included-after-merge area over a chosen aggregation function, and Auctus normalizes temporal and spatial resolutions before merging, compared against
a naive join that would silently mismatch granularities. The merged table is materialized into portable CSV and machine-learning-ready formats with
annotated provenance for retrieval and augmentation and downloads and caching, and it is reachable through the Web interface and programmatic
interfaces for external analytics systems.

5. **Extensible containerized platform with upload curation and APIs.** Ingestion is plugin-based through repository interfaces, currently covering
sources such as Socrata and Zenodo and World Bank Open Data among others, with support for user-uploaded datasets that extend the searchable collection.
Upload runs automatic type inference with a data-mart profiler library, then shows a data sample so users can verify and manually correct types, annotate
columns, and define custom metadata fields through a flexible schema, compared against fully automatic inference that the authors describe as not foolproof.
Deployment is fully containerized, with independent parallel discovery-plugin containers and profiling and query containers that scale with load, compared
against a single static index that could not absorb new sources or demand spikes gracefully.

## How it works

Ingestion starts outside the index, with plugins pulling datasets from supported repositories and uploads adding project-specific tables. Each dataset
passes through a profiler that detects categorical and numerical and spatial and temporal columns, summarizes distributions and ranges, and preserves
provenance about where the table came from and how it was processed.

The profiler output feeds Elasticsearch indices for metadata and content summaries, plus a sketch index for categorical set overlap, so later queries can test
keyword match and range overlap and spatial overlap and join intersection without scanning raw files.

Query execution combines those signals in a single request, such as the running taxi example that seeks tables mentioning taxis with records in the New York
City area across a multi-year interval, compared against the same keyword query without spatial and temporal bounds that would return topically related
but geographically or temporally useless tables. Temporal predicates retrieve datasets whose temporal columns overlap the requested interval at the requested
resolution, while spatial predicates retrieve datasets whose spatial attributes overlap the requested polygon.

Data-integration execution adds a profiling step for the input dataset itself. Auctus profiles the uploaded or selected input, probes join indices for intersecting
summaries by type and probes union indices for compatible types with similar names, filters by the surrounding query, ranks join results by intersection strength
and union results by attribute-name similarity, and returns candidates with an augmentation action attached.

Augmentation execution is interactive rather than automatic. The user picks column pairs for unions or keys for joins, chooses which result columns to carry forward
and how to aggregate them, confirms resolution handling for time and space, and receives a materialized augmented table that can be downloaded or called
from downstream tools.

## Evidence

The paper is a system demonstration rather than a benchmark paper, so its evidence comes from deployment scale and paired before-and-after use cases
rather than precision-recall curves. Deployment scale is reported as over 19,000 indexed datasets in the described Auctus instance compared against over
30 million datasets indexed by Google Dataset Search, positioning Auctus as a deeper content-aware layer over a smaller curated collection rather than
a shallower Web-wide catalog.

The bicycle-demand case measures augmentation value directly. A random-forest model predicting daily East River bridge crossings from daily maximum temperature,
trained on only a single early-pandemic month plus temperature features, achieves explanatory power close to 0.25 of variance explained compared against
the later augmented setup that reaches approximately 0.56 of variance explained. The improvement follows combined augmentation steps: concatenating compatible
tables for additional months of the same year to lengthen the time series, then joining daily weather including rainfall levels to add a missing predictive signal.
That paired comparison matters because the same model family and prediction target are held fixed while the training table changes from thin single-month coverage
to longer multi-month coverage enriched with weather covariates.

The conflict-forecasting case provides qualitative end-to-end evidence for spatial and temporal joins. Starting from an African grid with quarterly conflict counts
and using protest as a keyword together with the grid itself as the input dataset, the top-ranked result is the Social Conflict Analysis Database compared against
lower-ranked tables that lack the same keyword plus join overlap. Inspection of summaries and map views confirms broader destabilization events beyond protests
and confirms African spatial coverage with spatio-temporal matches, after which automatically detected joinable columns are configured with chosen temporal
and spatial levels and aggregations that count events and sum fatalities. The resulting research design tests whether destabilizing events in the current period
predict state-based violence in the next period compared against the unaugmented grid that contains only prior conflict counts.

The systems comparison frames why those workflows are difficult elsewhere. Auctus is contrasted with notebook-oriented discovery and with portal and lake infrastructure
that support only keyword-over-metadata search, with the claimed advantage being combined Web-search familiarity and analytics-style visual inspection plus executable
joins and unions through programmatic interfaces compared against search that stops at a download link.

## How to apply it

Treat Auctus as a content-aware table finder and feature-store feeder rather than as a generic Web search box. Start from an explicit information need that includes
place and time and reuse intent, for example candidate tables that overlap a city polygon and a multi-year window and can join on a date column, compared against
a vague keyword-only request that will over-return irrelevant tables.

Profile the input dataset first when augmentation is the goal. Upload a representative sample, inspect inferred categorical and numerical and spatial and temporal types
against the visible sample, correct mistakes, and use that cleaned profile as the join and union probe, compared against uploading raw files without verification
and inheriting inference errors. Use snippets to prune aggressively, then use detail views to verify coverage before merging. Check record samples, value distributions,
temporal ranges, spatial extents, and candidate key overlap, compared against trusting titles and descriptions that may be incomplete or stale.

Configure augmentation conservatively. Select deliberate join keys, normalize temporal and spatial granularity explicitly, carry forward only needed columns with clear
aggregation rules, and preserve provenance for the selected source and merge logic, compared against joining on automatically suggested keys without inspection.

Finally, design ingestion for growth. Add repository plugins for the sources the team actually reuses, curate custom metadata fields for deployment-specific concerns such
as source trust or grid size, containerize profiling and query capacity to scale with load, and expose results through programmatic interfaces so downstream modeling
and retrieval pipelines can fetch augmented tables directly, compared against a one-off manual download workflow that cannot be repeated or audited.
