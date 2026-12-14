# **Auctus: A Dataset Search Engine for** **Data Discovery and Augmentation**

## **Auctus: A Dataset Search Engine for** **Data Discovery and Augmentation**

Sonia Castelo, Rémi Rampin, Aécio Santos, Aline Bessa, Fernando Chirigati and Juliana Freire

New York University
{s.castelo,remi.rampin,aecio.santos,aline.bessa,fchirigati,juliana.freire}@nyu.edu

**ABSTRACT**

The large volumes of structured data currently available, from Web
tables to open-data portals and enterprise data, open up new opportunities for progress in answering many important scientific,
societal, and business questions. However, finding relevant data
is difficult. While search engines have addressed this problem for
Web documents, there are many new challenges involved in supporting the discovery of structured data. We demonstrate how the
Auctus dataset search engine addresses some of these challenges.
We describe the system architecture and how users can explore
datasets through a rich set of queries. We also present case studies
which show how Auctus supports data augmentation to improve
machine learning models as well as to enrich analytics.

**PVLDB Reference Format:**
Sonia Castelo, Rémi Rampin, Aécio Santos, Aline Bessa, Fernando Chirigati
and Juliana Freire. Auctus: A Dataset Search Engine for
Data Discovery and Augmentation. PVLDB, 14(12): 2791 - 2794, 2021.
[doi:10.14778/3476311.3476346](https://doi.org/10.14778/3476311.3476346)

**1** **INTRODUCTION**

With the push towards transparency and openness, scientists, governments, and companies have been increasingly publishing structured datasets on the Web. Google Dataset Search alone indexes
over 30 million datasets [3]. The availability of these data creates
opportunities to answer many important scientific, societal, and
business questions.

**The** **Need** **for** **Data** **Discovery.** While data are abundant, finding _relevant data_ is difficult. Data are spread over a large number
of sites and repositories. Recognizing this challenge, a number of
approaches have been proposed to _organize and index data collec-_
_tions_ [6], from domain-specific repositories such as NYCOpenData,
which collects datasets from the various NYC agencies [18], general
data portal infrastructure and data lakes [10, 22], to Google Dataset
Search, which indexes a wide range of datasets published on the
Web [17]. While these present a significant step towards simplifying
data discovery, they have an important limitation: they only support simple, keyword-based search queries over published dataset
metadata. This greatly limits a user’s ability to express information
needs. In addition, published metadata is often incomplete, and in

This work is licensed under the Creative Commons BY-NC-ND 4.0 International
[License. Visit https://creativecommons.org/licenses/by-nc-nd/4.0/ to view a copy of](https://creativecommons.org/licenses/by-nc-nd/4.0/)
this license. For any use beyond those covered by this license, obtain permission by
[emailing info@vldb.org. Copyright is held by the owner/author(s). Publication rights](mailto:info@vldb.org)
licensed to the VLDB Endowment.
Proceedings of the VLDB Endowment, Vol. 14, No. 12 ISSN 2150-8097.
[doi:10.14778/3476311.3476346](https://doi.org/10.14778/3476311.3476346)

![](../images/source-p1-1.png)

**Figure 1: Searching for datasets that mention** _**“taxi"**_ **and con-**
**tain** **records** **within** **the** **NYC** **area** **for** **the** **2016-2021** **period.**

some cases it can be inconsistent with the actual data. Thus, relying
solely on the metadata also limits the discoverability of datasets.

**Our Approach.** Auctus is an _open-source dataset search engine that_
_was designed to support data discovery and augmentation_ . It supports
a rich set of discovery queries: in addition to keyword-based search,
users can specify spatial and temporal queries, data integration
queries (i.e., searching for datasets that can be concatenated to
or joined with a query dataset), and they can also pose complex
queries that combine multiple constraints, as shown in Figure 1.
These queries are enabled in part by a data profiler [9] that we developed to extract useful information from the actual datasets. This
includes not only summaries (or sketches) of column contents, but
also their data types. In particular, it detects columns that contain
spatial and temporal information. This information is then used to
construct indices that support efficient query evaluation. Users can
explore large dataset collections through an easy-to-use interface
that guides them in the process of specifying complex queries. To
help users identify relevant datasets, Auctus displays snippets that
summarize the contents of datasets.

Auctus has been developed in the context of the DARPA D3M
program [8], and it is currently being used in production and to
support research of different groups in the project [7, 15, 20]. In this
demo paper, we give an overview of the architecture and features of
Auctus (Section 2), and discuss a few use cases that we will present
during our demonstration (Section 3). Demo visitors will be able to
interact directly with Auctus to query over 19,000 datasets.

**Related** **Work.** Our work is related to methods for data profiling [1], and for the discovery of joinable [5] and unionable [16]
tables — which we use in our system. Moreover, Auctus is related
to multiple data discovery systems [14, 27]. In particular, it is related to JUNEAU [26], a system that supports search capabilities in
data science environments such as Jupyter notebooks. While our
work shares some features and goals with these systems, Auctus
provides a unique search interface that combines the familiar user

![](../images/source-p2-1.png)

**Figure 2: Overview of** **Auctus’ architecture.**

interface (UI) of Web search engines with visual metaphors of modern data analytics tools such as Tableau [23]. Auctus’ UI allows
users not only to perform expressive queries that include multiple
constraints, but also allows users to make sense of the tables returned as search results. Further, it supports the materialization of
joins and unions into CSV and D3M file formats, and communication through a REST API that allows for integration with external
interactive data analytics systems [4, 20, 21].

**2** **THE AUCTUS SYSTEM**

**2.1** **Auctus Architecture**

The high-level architecture of Auctus is depicted in Figure 2. In
what follows, we describe its key components.

**Data Ingestion.** Auctus makes use of plugins to retrieve datasets
from repositories using their APIs. This makes the system extensible and able to ingest data from many different sources. Currently,
it supports Socrata [22] (a platform for open government data),
Zenodo [25] (open-access data repository), the World Bank Open
Data [24] (datasets on global development), among others. Auctus
also allows users to upload their own datasets.

**Profiling.** Once datasets are ingested, Auctus profiles them to infer
relevant metadata necessary to support discovery queries as well as
to construct dataset summaries for result presentation. The profiler
performs different tasks, including: _type_ _detection_, i.e., it detects
whether columns correspond to categorical, numerical, spatial, or
temporal attributes; type-dependent _statistics computation_ (e.g., frequency of values, mean, and variance for numerical values), and
_data summarization_ (see below).

**Storing Data and Data Summaries.** Since Auctus was designed
to serve as a dataset discovery system, it stores dataset summaries
instead of the full datasets. These summaries are concise and sufficient to create the indices required to answer all queries supported
by the system. Currently, Auctus creates summaries for categorical,
numerical, spatial, and temporal attributes. The data summaries
generated by Auctus are represented by the ranges of their corresponding attributes. During the search phase, Auctus uses these
summaries to estimate the size of the intersection between two
attributes, concluding whether a join is feasible. To estimate join
intersections well, Auctus captures fine-grained ranges for data
attributes by using the clustering algorithm _𝑘_ -means. This strategy produces the desired results while also being efficient. Auctus
also stores provenance information to enable the retrieval of the
datasets. This allows the system to perform augmentations, and

users to download the datasets. Auctus can also cache datasets for
efficiency purposes.

**Indices.** After the metadata are generated, including data summaries, they are indexed in an Elasticsearch [13] server. Numerical
and temporal summaries are indexed using range data types, and
spatial summaries are indexed using geo-shape data types. To support joinable dataset search, we use Lazo [5], which is a method
for set-overlap search based on MinHash sketches and localitysensitive hashing (LSH), to build an index for categorical attributes.

**Querying and Ranking.** Auctus supports queries that combine
multiple constraints including keywords, temporal, spatial, data
type, and data source. The system also supports _data integration_
_queries_ : Given an input dataset _𝐷𝑄_, Auctus allows the user to search
for datasets that can be concatenated to or joined with _𝐷𝑄_ . The
dataset _𝐷𝑄_ must first be uploaded using a provided API or selected
from the set of indexed datasets. The system will then generate a
dataset profile which is used to probe those indices that support
join and union. Finally, the lists of matching datasets from different
indices are merged, ranked, and returned as search results.
_Join Search._ To find other datasets that can be joined with _𝐷_, Auctus
first searches, for each attribute _𝑎_ of _𝐷_, which other attributes, in
the index that corresponds to _𝑎_ ’s data type (e.g., temporal attributes
searched in the Elasticsearch range index, or categorical attributes
probed against the Lazo index), have summaries intersecting the
summary of _𝑎_ . Every dataset that has at least one intersecting
attribute is a potential join result.
_Union Search._ To find datasets that can be concatenated with _𝐷_, the
indices are searched for any dataset that has attributes with the
same data types present in _𝐷_, as well as similar names. Name similarity is computed with the _fuzzy query_ in Elasticsearch. Results
from union searches may match only a subset of _𝐷_ ’s attributes.
_Ranking._ The results of join and union searches, after being filtered
based on query _𝑄_, are ranked and returned as D. Join results are
ranked based on the intersection of the summaries; union results
are ranked based on the Levenshtein similarity between the names
of the matching attributes.

**Augmentation.** Besides providing search capabilities for data augmentation, Auctus also performs the actual augmentation. Users
can choose a dataset _𝑅_ ∈ D, and Auctus will materialize it (using
the provenance annotated in the metadata) and perform the join
or union operation with _𝐷_, returning the new, augmented dataset
_𝐴_ . If multiple attribute pairs match between _𝑅_ and _𝐷_ for a join
operation, users can choose which pair(s) they want for the join.
For temporal and spatial joins, the attributes are translated into the
same resolution before the augmentation.
**2.2** **Auctus User Interface**

Auctus provides an easy-to-use interface where users can query
for datasets, explore search results including data exploration and
augmentation options, explore ingested datasets, and upload new
datasets.

**Data Discovery Queries.** Users can query indices by specifying
keywords and constraints using various filters (see Figure 3(A)).
_Temporal and Spatial Search._ Users search for datasets by specifying
a date range (Figure 1) – datasets containing a temporal column
that overlaps with that range will be retrieved. They can refine the

![](../images/source-p3-1.png)
