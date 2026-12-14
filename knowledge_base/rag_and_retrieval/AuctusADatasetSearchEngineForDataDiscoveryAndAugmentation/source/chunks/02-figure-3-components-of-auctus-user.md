# **Figure** **3:** **Components** **of** **Auctus’** **user**

**Figure** **3:** **Components** **of** **Auctus’** **user** **interface:** **keyword**
**and** **filter-based** **search** **box** **(A);** **search** **results** **(B);** **dataset-**
**snippets** **(B1);** **dataset** **summary** **(B2);** **dataset** **upload** **(C);**
**dataset collection statistics (D).**

search by specifying a temporal resolution (e.g., year). To perform
a spatial search, users can either draw a bounding box around a geographical area on the map (Figure 1), or specify an administrative
area, which Auctus translates into a polygon. Datasets containing
spatial attributes that overlap with the search polygon are returned.
_Source filter._ The source filter allows users to restrict the data sources
of interest, and only results from the selected sources are retrieved.
_Data_ _Type_ _filter._ The data type filter allows users to search for
datasets based on the types of their attributes, e.g., categorical,
numerical, spatial and temporal, which were inferred by the profiler.
_Data Integration Queries._ The related file filter allows users to find
datasets that can augment a given input dataset (see Figure 4(a)(A)).
The user can upload the input dataset or select a dataset from a
set of search results. Result snippets for data integration queries
include an “augment options” button, that allows users to request
and customize the augmentation to be performed by Auctus.

**Result Presentation and Exploration.** Unlike Web documents
which can be summarized using short text snippets, datasets have
many different facets that the user must consider to determine
their relevance. Thus, an important challenge for Auctus is how
to present search results. Figure 3 shows the results for the query
specified in Figure 1. On the left, there is a list of search results
displayed as snippets (Figure 3(B1)). Users can select a dataset to
inspect its details (Figure 3(B2)), which include description, source,
attribute names and types, as well as a summary of the dataset’s
contents. For spatial datasets, a visualization showing the geographical extent covered by the dataset is displayed. The summary
also includes a sample of the dataset records and statistics about its
columns (Figure 4(b)). The tabs above the dataset sample allow for
the visualization of these statistics in different levels of detail. For
example, _Detail View_ shows the columns’ value distributions.
_Augmentation._ If the user provides an input file through the Related File filter, the snippets display a button “Augment Options”
under each result on the left. If the user clicks on this button, the
augmentation interface will be shown (see Figure 4(a)(B)). If the
result is a union, users can select matched pairs of columns, and the
columns from the result (right) will be appended to the matching

columns of the input data (left). If the result is a join (an example is shown in Figure 4(a)(B)), users can select the columns to be
matched at the top of the augmentation screen. Those are the “join
keys” that determine which records from the input data should
be matched with records from the selected result. Under this area,
there is an interface to include columns from the selected result into
the augmented table. Users can grab the desired columns from the
“available columns” area, drag them to the “included after merge”

box, and drop them over the aggregation function they wish to use
for that column.

**Uploading** **Data** **and** **Curating** **Metadata.** Users can add new
datasets to Auctus. After loading a data file, Auctus automatically
infers its data types with our datamart-profiler library [9]. As any
method for type inference, our profiler is not fool-proof and can
derive incorrect results. To address that, Auctus enables users to
correct data types manually, and to provide additional annotations
for the columns. Auctus also displays a dataset sample so that the
user can verify if the detected data types are correct, and check the
uploaded data. Additionally, Auctus provides support for custom
metadata fields (e.g., data source or grid size). Since these fields can
vary widely for different applications, we defined a flexible configuration schema that allows users to customize them for different
deployments. The upload page is shown in Figure 4(c).

**2.3** **Scalability and APIs**

Auctus has been implemented with scalability in mind: the search
engine is entirely containerized using Docker [11]. Each data discovery plugin is an independent container, allowing multiple plugins to
be executed in parallel. Auctus can also spin up as many profiling
and query containers as required in response to load. Our system
can be accessed via a Web UI [2] or programmatically via Python
and REST APIs. So far, we have indexed over 19,000 datasets.

**3** **USE CASES**

Visitors will be able to see how Auctus is used for different use
cases (presented below), and interact with it through its interface.

**Bicycle Usage Prediction.** Predicting the number of daily bicycle
trips is an important step towards implementing better policies for
this means of transportation in NYC. Consider that an expert from
the NYC department of transportation decides to build a model
using the East River Bicycle Trips data. This department installed
automated counters in all East River bridges, which provide the
number of bikes crossing them on a daily basis. This number can
be used as a proxy for the overall bicycle usage in NYC. Besides
daily bicycle counts, the data also contains maximum daily temperatures for NYC. Unfortunately, her initial dataset only covers
bicycle usage for April 2020, which is not very informative. To
take into account a larger period of time, she uses Auctus to find
compatible data for more months of 2020, which can then be concatenated to her original input data within our system. When using
a random forest regressor to predict the number of bicycle trips
using daily temperatures as a model feature, she obtains an _𝑅_ [2] score
close to 0.25. She is relying on a single feature to make her predictions, so her model is probably underfitting. To improve it, she
uses Auctus again to find and augment her current input data with

![](../images/source-p4-1.png)

![](../images/source-p4-2.png)

![](../images/source-p4-3.png)

(a) (b) (c)

**Figure 4: (a) A data integration query in [A], and the augmentation interface in [B]. (b) Data Summary views. (c) Upload page.**

weather information, including daily rainfall levels. The _𝑅_ [2] score
then increases to approximately 0.56, which represents a substantial
improvement. A video demonstrating this use case is available at
[http://bit.ly/auctus-demo.](http://bit.ly/auctus-demo)

**Conflict Forecasting.** While analyzing conflict forecasting problems, researchers often use predictive modeling to guide policymaking decisions, and to assess and compare theories of conflict [12].
In this context, it is crucial to identify new data sources, merge
those data, and evaluate the contribution of different features. Furthermore, most conflicts materialize as events, and if they occur
in heterogenous spatio-temporal levels and need to be analyzed in
tandem, data integration can be challenging. Consider that a researcher is studying conflict events in Africa. She uses the grid [19]
dataset for Africa with conflict events aggregated into quarterly
counts to predict state-based conflicts. Since protest events data
can be very useful, and since her grid dataset does not have any
measure of protests, she decides to use Auctus to discover and
join this type of dataset to her input data. She uses "protest" as a
keyword, and also uploads the grid dataset as an input query in
Auctus. After running the query, the highest ranked result is the
Social Conflict Analysis Database (SCAD). To verify its suitability,
she explores the dataset through the "View Detail" tab. After inspecting the Summary Data view, she realizes that SCAD contains
information not only on protests, but also on other destabilization
events. She can also quickly see that it captures events in Africa
because of the map visualizations, and also finds spatio-temporal
matches. She then checks the possible augmentation options moving in to the augmentation interface. As shown in in Figure 4(a)(B),
Auctus automatically detects joinable columns. She then selects
the temporal and spatial levels of her interest, and uses aggregation
functions to count the number of destabilizing events and to sum
the number of fatalities. Next, she presses the augmentation button
and all the events in SCAD become aggregated into the grid dataset.
The augmented dataset can be used to explore new research questions, such as whether the number of destabilizing events at time _t_
is a predictor for state-based violence at time _t+1_ .

**ACKNOWLEDGMENTS**

This work was partially supported by the DARPA D3M program and
NSF award OAC-1640864. Any opinions, findings, and conclusions
or recommendations expressed in this material are those of the
authors and do not necessarily reflect the views of NSF and DARPA.

**REFERENCES**

[1] Ziawasch Abedjan, Lukasz Golab, and Felix Naumann. 2015. Profiling relational

data: a survey. _The VLDB Journal_ 24, 4 (2015), 557–581.

[2] Auctus Dataset Search Engine. 2021. [https://auctus.vida-nyu.org/.](https://auctus.vida-nyu.org/)

[3] Omar Benjelloun, Shiyu Chen, and Natasha Noy (Eds.). 2020. _Google Dataset_

_Search by the Numbers_ . [https://arxiv.org/abs/2006.06894](https://arxiv.org/abs/2006.06894)

[4] Aline Bessa, Sonia Castelo, Rémi Rampin, Aécio Santos, Mike Shoemate, Vito

D’Orazio, and Juliana Freire. 2021. An Ecosystem of Applications for Modeling
Political Violence. In _Proceedings of the 2021 International Conference on Man-_
_agement_ _of_ _Data_ (Virtual Event, China) _(SIGMOD/PODS_ _’21)_ . Association for
Computing Machinery, 2384–2388.

[5] R. Castro Fernandez, J. Min, D. Nava, and S. Madden. 2019. Lazo: A Cardinality
Based Method for Coupled Estimation of Jaccard Similarity and Containment. In
_2019 IEEE 35th International Conference on Data Engineering (ICDE)_ . 1190–1201.

[6] Adriane Chapman, Elena Simperl, Laura Koesten, George Konstantinidis,

Luis Daniel Ibáñez-Gonzalez, Emilia Kacprzak, and Paul T. Groth. 2019. Dataset
Search: A Survey. _CoRR_ abs/1901.00735 (2019).

[7] Nadiia Chepurko, Ryan Marcus, Emanuel Zgraggen, Raul Castro Fernandez, Tim

Kraska, and David Karger. 2020. ARDA: Automatic Relational Data Augmentation
for Machine Learning. _Proc. VLDB Endow._ 13, 9 (May 2020), 1373–1387.

[8] Data-Driven Discovery of Models (D3M). 2019. [https://www.darpa.mil/program/](https://www.darpa.mil/program/data-driven-discovery-of-models)

[data-driven-discovery-of-models.](https://www.darpa.mil/program/data-driven-discovery-of-models)

[9] Datamart Profiler Library. 2021. [https://pypi.org/project/datamart-profiler/.](https://pypi.org/project/datamart-profiler/)

[10] Dataverse. 2021. [https://dataverse.harvard.edu/.](https://dataverse.harvard.edu/)

[11] Docker. 2021. [https://www.docker.com/.](https://www.docker.com/)

[12] Vito D’Orazio. 2020. Conflict forecasting and prediction. In _Oxford Research_

_Encyclopedia of International Studies_ .

[13] Elasticsearch. 2021. [https://www.elastic.co/.](https://www.elastic.co/)

[14] R. Castro Fernandez, Z. Abedjan, F. Koko, G. Yuan, S. Madden, and M. Stonebraker.

2018. Aurum: A Data Discovery System. In _ICDE ’18_ . 1001–1012.

[15] Sungsoo Ray Hong, Sonia Castelo, Vito D’Orazio, Christopher Benthune, Aecio

Santos, Scott Langevin, David Jonker, Enrico Bertini, and Juliana Freire. 2020.
Towards Evaluating Exploratory Model Building Process with AutoML Systems.
_arXiv preprint arXiv:2009.00449_ (2020).

[16] Fatemeh Nargesian, Erkang Zhu, Ken Q. Pu, and Renée J. Miller. 2018. Table

Union Search on Open Data. _Proc. VLDB Endow._ 11, 7 (2018), 813–825.

[17] Natasha Noy, Matthew Burgess, and Dan Brickley. 2019. Google Dataset Search:
