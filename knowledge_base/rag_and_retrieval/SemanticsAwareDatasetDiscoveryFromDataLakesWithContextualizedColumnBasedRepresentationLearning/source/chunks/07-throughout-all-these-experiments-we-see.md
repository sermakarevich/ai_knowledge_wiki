# Throughout all these experiments, we see

Throughout all these experiments, we see that the design choice
with the HNSW index leads to the best performance. On the SANTOS Large benchmark in Figure 10(a), the k-scalability experiment
shows that Pruning is 2X faster than Linear, while LSH index is
20X faster than Linear. Meanwhile, HNSW index, which leads to
an average query time of around 300 ms, is 220X faster than Linear
and 11X faster than the popular LSH index. As the data lake grows
to its full size, there is a steady increase in query time of Linear and
Pruning; while that of LSH index and HNSW index remain stable,
with the query time of HNSW index remaining around 400 ms. On
the WDC benchmark in Figure 10(b), there is a similar trend as
the data lake grows to 1M tables. On the full WDC benchmark in
Figure 10(c), Linear and Pruning time out after 1M tables, while
LSH index times out after having an average query time of 2,520 sec
on 10M tables. Meanwhile, the query time for HNSW index stays
consistent at around 60 ms as the data lake grows to its full size
of 50M tables / 250M columns. The reason is that the hierarchical
graph-based structure of HNSW allows it to locate to the nearest
neighbors much faster than hash-based indexes [34]. Overall, the
design choices explored in this paper, especially HNSW index, show
a great improvement in the average query time, even when the
data lake grows to an immense size of 50M tables. Meanwhile, to
the best of our knowledge, the largest dataset that are evaluated by
existing solutions of table union search is with only 5,000 tables /
1M columns [40], which has 250 times smaller number of columns.
**Memory overhead.** Lastly, we examine the relative memory overhead of Starmie with different design choices (No index denotes

Linear Pruning LSH Index HNSW Index

800

600

400

200

0

|70 c)|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|70 c)|Col12|Col13|Col14|Col15|Col16|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|60<br>70<br> me (se|60<br>70<br> me (se|||||||||60<br>70<br> me (se||||||
|age Query Ti|10<br>20<br>30<br>40<br>~~50~~<br>|||||||||10<br>20<br>30<br>40<br>~~50~~<br>age Query Ti||||||
|Ave|10<br>20<br>~~0~~<br><br>|10<br>20<br>~~0~~<br><br>|10<br>20<br>~~0~~<br><br>|10<br>20<br>~~0~~<br><br>|30<br>40<br>5<br>K|30<br>40<br>5<br>K|30<br>40<br>5<br>K|0<br>60<br>.<br>~~0~~<br><br>Aver|0<br>60<br>.<br>~~0~~<br><br>Aver|0<br>60<br>.<br>~~0~~<br><br>Aver|K/24K<br>.4K/48K<br>|K/24K<br>.4K/48K<br>|K/72K<br>.8K/96K<br>|K/72K<br>.8K/96K<br>|K/1|
|||||||||2<br>D|2<br>D|2<br>D|4<br>6<br>ata Lake Size (|4<br>6<br>ata Lake Size (|8<br><br>  # tables/# col|8<br><br>  # tables/# col|umn|
||**Figure 1**|**Figure 1**|**Figure 1**|**Figure 1**|**(a) SAN**<br>** 0: Scalabili**|**(a) SAN**<br>** 0: Scalabili**|**(a) SAN**<br>** 0: Scalabili**|** TOS Large**<br>** ty on the S**|** TOS Large**<br>** ty on the S**|** TOS Large**<br>** ty on the S**|** benchmark**<br>** ANTOS Lar**|** benchmark**<br>** ANTOS Lar**|** ge bench**|** ge bench**|** ma**|
||<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|
|lin<br>po|ear scan an<br>rt the memo|ear scan an<br>rt the memo|ear scan an<br>rt the memo|ear scan an<br>rt the memo|pruning m<br> ry usage of|pruning m<br> ry usage of|pruning m<br> ry usage of|ethods from<br> Starmie re|ethods from<br> Starmie re|ethods from<br> Starmie re|Table 5). In<br> lative to the|Table 5). In<br> lative to the|Table 6, w<br>  total data|Table 6, w<br>  total data|e r<br>   lak|
|siz|e (11 GB) of|e (11 GB) of|e (11 GB) of|e (11 GB) of|SANTOS L|SANTOS L|SANTOS L|arge. The r|arge. The r|arge. The r|esults show|esults show|that Starm|that Starm|ie|

not only scalable but also memory efficient: its variations take up
around 3-7% space overhead. The memory saving is mainly due
to the condensed vector column representations of Starmie which
take up only 3% of the original data lake size.

**Table** **6:** **Relative** **Memory** **Overhead** **on** **the** **SANTOS** **Large**
**benchmark for** Starmie **with the data lake of 11 GB.**

Method Memory Usage Space Overhead

No Index 359 MB 3.26%
LSH Index 733 MB 6.66%
HNSW Index 749 MB 6.81%

**5.4** **Data discovery for ML tasks**

Next, we conduct a case study to show that Starmie can be applied
to another application scenario of dataset discovery, i.e., retrieving
relevant tables to improve the performance of downstream ML tasks.
For this case study, we consider a subset of 78k WDC tables used
in the evaluation of SATO [54], from which we collect all the 4,130
tables of at least 50 rows as the data lake tables. Among these tables,
we find that 25 tables of at least 200 rows contain a numeric column
called “Rating”. These 25 tables contain various types of ratings
including those for sportsmen, TV shows, US congress members,
etc. From these tables, we construct 25 regression tasks with the
goal of training an ML model that predicts “Rating” as the target
column. Since the ratings are from different domains, we normalize
their values to the range [0 _,_ 1]. More details about the setting can
be found in Appendix D.

For each task, we train a Gradient-Boosted Tree model [9] with
all non-target columns as features. We featurize the textual columns
using Sentence Transformers [42]. We split each dataset into training and test sets at a ratio of 4:1. Note that the original dataset may
not contain informative features. Figure 11 shows such a dataset of
US congress members.

To improve the model’s performance on these downstream tasks,
we leverage Starmie to retrieve relevant tables from the data lake to
join with the datasets (i.e., the query tables) to provide additional features. To showcase the effectiveness of Starmie, we use Starmie’s

|Col1|Col2|Col3|Col4|Col5|2500 ec)|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||2000<br><br> me (se|2000<br><br> me (se||||||||||
||||||~~1~~<br>1<br>rage Query Ti|500<br>~~000~~<br>500||||||||||
|||||||||||||||||
|/1M<br>|0K/2M<br>0K/3M<br>0|0K/2M<br>0K/3M<br>0|0K/2M<br>0K/3M<br>0|/4M<br>1M/5M<br>Ave|/4M<br>1M/5M<br>Ave|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M||
|a La|0<br>60<br>80<br> ke Size (# tables/|0<br>60<br>80<br> ke Size (# tables/|0<br>60<br>80<br> ke Size (# tables/|# columns)|# columns)|2<br><br><br>1<br><br>Data Lake Size (|2<br><br><br>1<br><br>Data Lake Size (|2<br><br><br>1<br><br>Data Lake Size (|2<br><br><br>1<br><br>Data Lake Size (|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|s)|
|** DC**<br>** of**|** (Sample) benc**<br>** 1M WDC tab**|** (Sample) benc**<br>** 1M WDC tab**|** (Sample) benc**<br>** 1M WDC tab**|**hmark**<br>**  les, and the f**|**hmark**<br>**  les, and the f**|**(c) WDC (Full)**<br>**    ull WDC ben**|**(c) WDC (Full)**<br>**    ull WDC ben**|**(c) WDC (Full)**<br>**    ull WDC ben**|**(c) WDC (Full)**<br>**    ull WDC ben**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**||
|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>||
|ext<br> th|ualized column<br> at contains a c|ualized column<br> at contains a c|ualized column<br> at contains a c|embeddings t<br>  olumn having|embeddings t<br>  olumn having|o retrieve from<br>   the highest co|o retrieve from<br>   the highest co|o retrieve from<br>   the highest co|o retrieve from<br>   the highest co|the data lake<br>    sine similarity|the data lake<br>    sine similarity|the data lake<br>    sine similarity|the data lake<br>    sine similarity|the data lake<br>    sine similarity||
|a n|on-target colu|on-target colu|on-target colu|mn of the quer|mn of the quer|y table. Finall|y table. Finall|y table. Finall|y table. Finall|y, we augment|y, we augment|y, we augment|y, we augment|y, we augment||

the query table by performing a left-join with the retrieved table to
ensure that the size of the augmented table stays unchanged. We
also consider two popular similarity methods for this task, Jaccard
and Overlap [13, 58], as baselines by replacing the cosine similarity
scores with the corresponding similarity functions.

Table 7 summarizes the results of the 3 evaluated methods. While
all 3 methods result in performance improvement (i.e., reduction of
MSE), Starmie achieves significantly better overall improvements
with a 14.75% MSE reduction, on 15/25 tasks improved, and by an
average of 20.64%. By inspecting the retrieved tables, we find that
Starmie indeed retrieves qualitatively better candidate tables. As
Figure 11 shows, for the same US congress members table, Jaccard
similarity retrieves an irrelevant table of dog competitions that
also contains a similar “State” column, but the two tables are not
semantically relevant. On the other hand, Starmie retrieves a table
consisting of the amount of money raised from different interest
groups, which is a potentially relevant feature to “Rating”. Indeed,
by joining with the retrieved table by Starmie, the MSE of the model
drops from 0.1598 to 0.1198 (by _>_ 25%).

**Table 7: Performance gain of data discovery methods on 25 rating**
**prediction tasks from WDC.**

NoJoin Jaccard Overlap Starmie

Avg. MSE 0.0820 0.0753 0.0748 0.0699
Improvement   - 8.23% 8.82% **14.75%**
#improved    - 13 12 **15**
avg. Improve    - 14.74% 14.05% **20.64%**

**5.5** **Case study: Column clustering**

Finally we show another application scenario of Starmie in dataset
discovery: column clustering. Specifically, we apply Starmie as
a column encoder to provide embeddings for clustering all the
119,360 columns from the 78k WDC tables used in the experiments
of Sherlock, SATO, and others [21, 45, 54]. These columns are annotated with 78 ground truth semantic types such as population,
city, name, etc. The goal of column clustering is to discover clusters
of columns that are semantically relevant. The task of semantic

Query Table:

|State|Office|District|Name|Party|Rating|
|---|---|---|---|---|---|
|AZ|U.S. House|8|Trent Franks|Republican|95.0|
|TX|U.S. House|3|Sam Johnson|Republican|95.0|
|OH|U.S. House|4|Jim Jordan|Republican|95.0|

Retrieved by Jaccard:

|SHOW|State|CITY|DATE|BREED|ENTRY|DOG PTS|BITCH PTS|
|---|---|---|---|---|---|---|---|
|Tucson Kennel<br>Club|AZ|Tucson|03/28/99|Chinese<br>Cresteds|NaN|NaN|NaN|
|Fort Bend Kc|TX|Richmond|11/17/96|Chinese<br>Cresteds|NaN|NaN|NaN|
|Marion Oh Kc|OH|Marion|07/26/98|Chinese<br>Cresteds|12.0|1.0|2.0|

Ours:

|Name|Party|State|$ From Interest Groups<br>That Supported|$ From Interest<br>Groups That Opposed|Vote|
|---|---|---|---|---|---|
|Trent Franks|R|AZ-2|$12,000|$0|Yes|
|Sam Johnson|R|TX-3|$4,000|$0|Yes|
|Jim Jordan|R|OH-4|$22,000|$0|Yes|

**Figure 11: Example tables retrieved by Jaccard vs.** Starmie **. By join-**
**ing the query table with the DL table retrieved by** Starmie **, the MSE**
**for predicting the “Rating” attribute drops from 0.1598 to 0.1195 (vs.**
**0.1544 when joining with the table retrieved by Jaccard).**
