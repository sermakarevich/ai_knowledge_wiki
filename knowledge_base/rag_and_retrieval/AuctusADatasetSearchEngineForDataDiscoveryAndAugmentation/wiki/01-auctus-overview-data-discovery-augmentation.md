> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Auctus Overview: Data Discovery and Augmentation
**In one sentence:** Auctus is an open-source dataset search engine that profiles the actual contents of datasets so users can issue combined keyword, spatial, temporal, join, and union queries and then materialize the resulting augmentation.
## Key points
- Motivation: abundant structured data from Web tables, open-data portals, and enterprise data creates opportunities, but finding relevant data is difficult because data are spread over many sites and repositories.
- Scale context given in the chunk: Google Dataset Search alone indexes over 30 million datasets, while the Auctus demo described here lets visitors query over 19,000 datasets.
- Limitation of prior portals: domain repositories such as NYCOpenData, general portal/lake infrastructure, and Google Dataset Search only support simple keyword-based search over published metadata, which is often incomplete and sometimes inconsistent with the actual data.
- Auctus query model: keyword search plus spatial and temporal constraints, data-integration queries for joinable or unionable datasets, and complex queries combining multiple constraints.
- Enabling mechanism: a data profiler extracts column data types — including detection of spatial and temporal columns — plus content summaries/sketches and statistics, which are used to build indices for efficient query evaluation.
- Result presentation and reuse: an easy-to-use interface guides complex-query specification and displays snippets summarizing dataset contents; joins and unions can be materialized into CSV and D3M formats and accessed through a REST API for external analytics systems.
- Provenance context: developed in the DARPA D3M program and described as currently used in production and to support research of different groups in the project.
---
**Covers:** Abstract through §1 Introduction and §2.1 Auctus Architecture plus opening of §2.2 Auctus User Interface.

## Abstract and reference
The chunk is the opening of a demo paper by Sonia Castelo, Rémi Rampin, Aécio Santos, Aline Bessa, Fernando Chirigati and Juliana Freire, New York University.

Verbatim goal statement from the abstract:

> "We demonstrate how the Auctus dataset search engine addresses some of these challenges. We describe the system architecture and how users can explore datasets through a rich set of queries. We also present case studies which show how Auctus supports data augmentation to improve machine learning models as well as to enrich analytics."

PVLDB reference format given in the chunk:

| Field | Value in chunk |
| --- | --- |
| Venue | PVLDB, 14(12): 2791–2794, 2021 |
| DOI | doi:10.14778/3476311.3476346 |

## 1. Introduction — the need for data discovery
The chunk argues that transparency and openness have led scientists, governments, and companies to publish increasing numbers of structured datasets on the Web, creating opportunities to answer scientific, societal, and business questions.

Existing approaches organize and index collections, including:

| Approach type | Examples named in chunk |
| --- | --- |
| Domain-specific repositories | NYCOpenData, collecting datasets from NYC agencies |
| General portal / lake infrastructure | Data portal infrastructure and data lakes |
| Web-wide dataset indexing | Google Dataset Search |

Their stated limitation is that they "only support simple, keyword-based search queries over published dataset metadata," which limits expression of information needs and limits discoverability when metadata are incomplete or inconsistent with the data.

## Our approach — what Auctus adds
Verbatim characterization:

> "Auctus is an _open-source dataset search engine that was designed to support data discovery and augmentation_."

Capabilities listed in the chunk:

- Rich discovery queries beyond keywords: spatial and temporal queries, data-integration queries for datasets that can be concatenated or joined with a query dataset, and complex queries combining multiple constraints.
- Example highlighted in Figure 1: searching for datasets that mention "taxi" and contain records within the NYC area for the 2016–2021 period.

![Figure 1: Searching for datasets that mention "taxi" and contain records within the NYC area for the 2016-2021 period.](images/source-p1-1.png)

- Content-based indexing: queries are enabled by profiling actual datasets to extract column contents summaries/sketches and data types, especially spatial and temporal information, then constructing indices for efficient evaluation.
- Exploration support: large collections are explored through an interface that guides complex-query specification, with snippets summarizing dataset contents to help identify relevant datasets.

## Related work context
The chunk relates Auctus to methods for data profiling, discovery of joinable and unionable tables used in the system, and multiple data-discovery systems. It specifically compares with JUNEAU, which supports search in data-science environments such as Jupyter notebooks.

The claimed distinction is that Auctus combines the familiar UI of Web search engines with visual metaphors of modern analytics tools such as Tableau; allows expressive multi-constraint queries and sense-making over returned tables; supports materialization of joins and unions into CSV and D3M formats; and communicates through a REST API for integration with external interactive analytics systems.

## 2.1 Auctus architecture
The high-level architecture is depicted in Figure 2.

![Figure 2: Overview of Auctus' architecture.](images/source-p2-1.png)

Key components described in the chunk:

| Component | Behavior stated in chunk |
| --- | --- |
| Data ingestion | Plugin-based retrieval from repositories using their APIs; extensible to many sources; currently supports Socrata, Zenodo, World Bank Open Data, among others; users may also upload their own datasets |
| Profiling | Infers metadata for discovery and result summaries; performs type detection for categorical, numerical, spatial, or temporal columns; type-dependent statistics such as value frequencies and numerical mean/variance; and data summarization |
| Storing data and summaries | Stores dataset summaries instead of full datasets; summaries are described as concise and sufficient to create indices for all supported queries; creates summaries for categorical, numerical, spatial, and temporal attributes as attribute ranges; uses _k_-means clustering to capture fine-grained ranges for estimating join intersections; stores provenance for retrieval, augmentation, downloads, and caching |
| Indices | Metadata and summaries indexed in Elasticsearch; numerical and temporal summaries use range data types; spatial summaries use geo-shape data types; categorical attributes use Lazo, a set-overlap method based on MinHash sketches and locality-sensitive hashing, for joinable search |
| Querying and ranking | Supports combined keyword, temporal, spatial, data-type, and data-source constraints, plus data-integration queries from an input dataset _DQ_ uploaded via API or selected from indexed datasets |
| Augmentation | Performs the join or union with a chosen result _R_, materializing it via annotated provenance and returning augmented dataset _A_; users can select attribute pairs when multiple join matches exist; temporal and spatial joins are translated into the same resolution before augmentation |

### Querying and ranking details
For an input dataset _DQ_, the system generates a dataset profile used to probe join- and union-supporting indices, then merges, ranks, and returns matching datasets.

- _Join search:_ for each attribute _a_ of _DQ_, search the index corresponding to _a_'s data type for attributes whose summaries intersect _a_'s summary; temporal attributes are searched in the Elasticsearch range index and categorical attributes against the Lazo index; every dataset with at least one intersecting attribute is a potential join result.
- _Union search:_ search indices for datasets with attributes of the same data types as in _DQ_ and similar names; name similarity uses the Elasticsearch _fuzzy query_; results may match only a subset of _DQ_'s attributes.
- _Ranking:_ after filtering by query _Q_, join results are ranked based on the intersection of the summaries and union results are ranked based on Levenshtein similarity between matching attribute names.

### 2.2 Auctus user interface — opening only
The chunk begins §2.2 by stating that Auctus provides an interface to query datasets, explore results including data-exploration and augmentation options, explore ingested datasets, and upload new datasets. Data-discovery queries use keywords and filters, including temporal search by date range so datasets with overlapping temporal columns are retrieved. The remainder of this interface description belongs to the next chunk.
