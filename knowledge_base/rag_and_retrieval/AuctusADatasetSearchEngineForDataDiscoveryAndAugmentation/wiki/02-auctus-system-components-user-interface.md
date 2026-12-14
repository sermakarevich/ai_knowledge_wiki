> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure 3: Components of Auctus' User Interface
**In one sentence:** Auctus' user interface combines keyword and filter-based search (temporal, spatial, source, data type, and related-file filters), snippet-plus-summary result exploration, a configurable join/union augmentation interface, and a metadata-curation upload page, backed by a containerized, API-accessible engine with over 19,000 indexed datasets.
## Key points
- The Figure 3 interface comprises a keyword and filter-based search box (A), search results (B) with dataset snippets (B1) and dataset summary (B2), dataset upload (C), and dataset collection statistics (D).
- Spatial search accepts a hand-drawn bounding box on the map or a named administrative area that Auctus translates into a polygon, returning datasets whose spatial attributes overlap that polygon; temporal search can specify resolution such as year.
- Source and data-type filters restrict results by origin and by profiler-inferred attribute types (categorical, numerical, spatial, temporal), while the related-file filter finds datasets that can augment an uploaded or selected input dataset.
- Result snippets (left, B1) lead to a detail view (B2) with description, source, attribute names and types, spatial-extent visualization for spatial datasets, record sample, and per-column statistics with tabs such as Detail View for value distributions.
- Data-integration queries add an "Augment Options" button to each snippet; union results append selected matched column pairs and join results match on user-selected join keys with drag-and-drop column inclusion over an aggregation function.
- Upload infers types automatically with the datamart-profiler library but lets users manually correct types, add column annotations, verify against a data sample, and define custom metadata fields (e.g., data source or grid size) via a flexible configuration schema.
- Auctus is fully Docker-containerized with independent parallel discovery-plugin containers and load-scaled profiling/query containers, accessible via Web UI and Python/REST APIs, and had indexed over 19,000 datasets.
- Two use cases quantify augmentation value: NYC East River bicycle-trip prediction improves from R² close to 0.25 (temperature only) to approximately 0.56 after joining rainfall data and concatenating more months, and African conflict forecasting joins grid quarterly counts with SCAD protest/destabilization events aggregated by count and fatality sums.
---
## Search filters and data integration queries
**Covers:** Auctus system components and user-facing query interface (Figure 3) — search filters

Temporal and spatial filters precede the quoted filter definitions:

> "search by specifying a temporal resolution (e.g., year). To perform a spatial search, users can either draw a bounding box around a geographical area on the map (Figure 1), or specify an administrative area, which Auctus translates into a polygon. Datasets containing spatial attributes that overlap with the search polygon are returned."

Additional filters present in the chunk:

- _Source filter:_ "allows users to restrict the data sources of interest, and only results from the selected sources are retrieved."
- _Data Type filter:_ "allows users to search for datasets based on the types of their attributes, e.g., categorical, numerical, spatial and temporal, which were inferred by the profiler."
- _Data Integration Queries:_ "The related file filter allows users to find datasets that can augment a given input dataset (see Figure 4(a)(A)). The user can upload the input dataset or select a dataset from a set of search results. Result snippets for data integration queries include an 'augment options' button, that allows users to request and customize the augmentation to be performed by Auctus."

## Result presentation and exploration
**Covers:** Auctus system components and user-facing query interface (Figure 3) — result presentation

The chunk frames the design problem as:

> "Unlike Web documents which can be summarized using short text snippets, datasets have many different facets that the user must consider to determine their relevance. Thus, an important challenge for Auctus is how to present search results."

Presentation mechanism:

- "Figure 3 shows the results for the query specified in Figure 1. On the left, there is a list of search results displayed as snippets (Figure 3(B1))."
- "Users can select a dataset to inspect its details (Figure 3(B2)), which include description, source, attribute names and types, as well as a summary of the dataset's contents."
- "For spatial datasets, a visualization showing the geographical extent covered by the dataset is displayed."
- "The summary also includes a sample of the dataset records and statistics about its columns (Figure 4(b)). The tabs above the dataset sample allow for the visualization of these statistics in different levels of detail. For example, _Detail View_ shows the columns' value distributions."

![Data integration query and augmentation interface](images/source-p4-1.png)

![Data summary views](images/source-p4-2.png)

## Augmentation interface
**Covers:** Auctus system components and user-facing query interface (Figure 3) — augmentation

Rules stated in the chunk:

- "If the user provides an input file through the Related File filter, the snippets display a button 'Augment Options' under each result on the left. If the user clicks on this button, the augmentation interface will be shown (see Figure 4(a)(B))."
- Union case: "If the result is a union, users can select matched pairs of columns, and the columns from the result (right) will be appended to the matching columns of the input data (left)."
- Join case: "If the result is a join (an example is shown in Figure 4(a)(B)), users can select the columns to be matched at the top of the augmentation screen. Those are the 'join keys' that determine which records from the input data should be matched with records from the selected result."
- Column inclusion: "Under this area, there is an interface to include columns from the selected result into the augmented table. Users can grab the desired columns from the 'available columns' area, drag them to the 'included after merge' box, and drop them over the aggregation function they wish to use for that column."

Figure 4(a) above shows the data integration query in [A] and the augmentation interface in [B]; Figure 4(b) above shows the Data Summary views.

## Uploading data and curating metadata
**Covers:** Auctus system components and user-facing query interface (Figure 3) — upload and metadata curation

Claims in the chunk:

- "Users can add new datasets to Auctus. After loading a data file, Auctus automatically infers its data types with our datamart-profiler library [9]."
- "As any method for type inference, our profiler is not fool-proof and can derive incorrect results. To address that, Auctus enables users to correct data types manually, and to provide additional annotations for the columns."
- "Auctus also displays a dataset sample so that the user can verify if the detected data types are correct, and check the uploaded data."
- "Additionally, Auctus provides support for custom metadata fields (e.g., data source or grid size). Since these fields can vary widely for different applications, we defined a flexible configuration schema that allows users to customize them for different deployments."
- "The upload page is shown in Figure 4(c)."

![Upload page](images/source-p4-3.png)

Figure 4(c) above is the Upload page referenced by the chunk.

## Scalability and APIs
**Covers:** Auctus system components and user-facing query interface (Figure 3) — scalability and APIs

Verbatim scope from the chunk under heading **2.3 Scalability and APIs**:

> "Auctus has been implemented with scalability in mind: the search engine is entirely containerized using Docker [11]. Each data discovery plugin is an independent container, allowing multiple plugins to be executed in parallel. Auctus can also spin up as many profiling and query containers as required in response to load. Our system can be accessed via a Web UI [2] or programmatically via Python and REST APIs. So far, we have indexed over 19,000 datasets."

| Fact | Exact value from chunk |
| --- | --- |
| Deployment | entirely containerized using Docker |
| Discovery plugins | each an independent container, executable in parallel |
| Profiling/query containers | spun up as many as required in response to load |
| Access modes | Web UI; programmatically via Python and REST APIs |
| Indexed datasets | over 19,000 datasets |

## Use cases
**Covers:** Auctus system components and user-facing query interface (Figure 3) — Section 3 use cases

_Bicycle Usage Prediction:_

- Goal and input: "Predicting the number of daily bicycle trips" in NYC; model built "using the East River Bicycle Trips data" from "automated counters in all East River bridges, which provide the number of bikes crossing them on a daily basis," plus "maximum daily temperatures for NYC."
- Starting limitation: "her initial dataset only covers bicycle usage for April 2020, which is not very informative. To take into account a larger period of time, she uses Auctus to find compatible data for more months of 2020, which can then be concatenated to her original input data within our system."
- Measured effect: "When using a random forest regressor to predict the number of bicycle trips using daily temperatures as a model feature, she obtains an _R_ [2] score close to 0.25."
- Augmentation: "she uses Auctus again to find and augment her current input data with weather information, including daily rainfall levels. The _R_ [2] score then increases to approximately 0.56, which represents a substantial improvement."
- Demo: "A video demonstrating this use case is available at http://bit.ly/auctus-demo."

_Conflict Forecasting:_

- Input: "the grid [19] dataset for Africa with conflict events aggregated into quarterly counts to predict state-based conflicts."
- Query: uses "'protest' as a keyword, and also uploads the grid dataset as an input query in Auctus. After running the query, the highest ranked result is the Social Conflict Analysis Database (SCAD)."
- Verification: "explores the dataset through the 'View Detail' tab. After inspecting the Summary Data view, she realizes that SCAD contains information not only on protests, but also on other destabilization events. She can also quickly see that it captures events in Africa because of the map visualizations, and also finds spatio-temporal matches."
- Augmentation: "As shown in in Figure 4(a)(B), Auctus automatically detects joinable columns. She then selects the temporal and spatial levels of her interest, and uses aggregation functions to count the number of destabilizing events and to sum the number of fatalities. Next, she presses the augmentation button and all the events in SCAD become aggregated into the grid dataset."
- Research question enabled: "whether the number of destabilizing events at time _t_ is a predictor for state-based violence at time _t+1_."
