# de-duplicate table T on column t_j

Starmie is generally robust in query time as the number of results
to return increases, and is sped up the most with HNSW index.

**E** **DISCOVERED COLUMN CLUSTERS**

We further inspect the column values within each cluster and find
that Starmie discovers clusters of finer-grained semantic types not
present in the original 78 types. Table 9 shows 3 such example
clusters. The majority types (from the 78 original types) of columns
in the 3 clusters are “type”, “name”, and “artist” respectively. After
inspecting the column values, we can interpret the types of the 3
clusters as names of schools, names of food/grocery stores, and
names of songs. It is difficult to discover such fine-grained types by
existing methods based on supervised classification.

Table 10 shows the full results of column clustering. We use
Sherlock, Sato, Starmie, and its single-column version to generate
the column embeddings. After obtaining the column embeddings,

**F** **FULL RESULTS FOR DATA DISCOVERY FOR**
**ML**

Table 11 shows the full results of the 25 rating prediction tasks
created from 4,130 WDC web tables of ≥50 rows. Each dataset is
split into a training and a testing set at a 4:1 ratio. The baseline
methods are:

**NoJoin:** Train a XGBoost model with numeric and textual features
from the original table _𝑆_ only. We featurize text attributes using
the Sentence Transformers library [42].

**Jaccard:** Perform an equal left-join with a table that contains a
column with the highest Jaccard similarity with any column in
the query table. Namely, given a query table _𝑆_ = { _𝑠_ 1 _, . . .,𝑠𝑛_ } of _𝑛_
non-target columns and a data lake T, we join _𝑆_ with the data lake
table

argmax

_𝑇_ ∈T

max
_𝑠𝑖_ ∈ _𝑆,𝑡_ _𝑗_ ∈ _𝑇_ [(][Jaccard][(] _[𝑠][𝑖][,𝑡]_ _[𝑗]_ [))]

where Jaccard( _𝑠𝑖,𝑡_ _𝑗_ ) is the token-level Jaccard similarity over tokens in query column _𝑠𝑖_ and data lake column _𝑡_ _𝑗_ . Note that we

**Table 9:** **Column clusters discovered by** Starmie **. We show the first 3 values from 3 columns of each cluster. The clusters have finer-grained**
**types (e.g., names of schools, grocery stores, song names) than the original ground truth types (e.g., type, name, artist).**

|1st Column|2nd Column|
|---|---|
|Emerson Elementary School<br>Banneker Elementary School<br>Silver City Elementary School|Choctawhatchee Senior High School<br>Fort Walton Beach High School<br>Ami Kids Emerald Coast|
|People’s Grocery Co-op Exchange<br>Prairieland Market<br>The Merc (Community Mercantile)|Amazing Grains<br>BisMan Community Food Cooperative<br>Bowdon Locker & Grocery|
|I Don’t Give A ...<br>I’m The Kinda<br>I U She|Spoken Intro<br>The Court<br>Maze|

**Table 10: Purity scores of clusters by** Starmie **vs. Sherlock and**
**Sato.**

n_clusters avg. cluster size Purity (%)

Sherlock 2,395 49.84 30.50
Sato 2,456 48.60 37.36
Starmie 2,297 51.96 51.19
Starmie (SingleCol) 9,252 12.90 20.38

exclude “rating” columns from _𝑇_ to avoid any potential label leakage.

**Overlap:** In this baseline, we simply replace Jaccard similarity from
above with the overlap score, i.e., Overlap( _𝑠𝑖,𝑡_ _𝑗_ ) := |tokens( _𝑠𝑖_ ) ∩
tokens( _𝑡_ _𝑗_ )|.

**Starmie:** For Starmie, we use the learned contextualized embeddings for measuring similarities of columns. Since the embeddings
capture the table context of each column, we expect the resulting

data tables to be semantically relevant to the query table. More
formally, let M be the learned column encoder, Starmie joins _𝑆_
with the table

argmax

_𝑇_ ∈T

( max
_𝑠𝑖_ ∈ _𝑆,𝑡_ _𝑗_ ∈ _𝑇_ [(][cos][(M(] _[𝑠][𝑖]_ [)] _[,]_ [ M(] _[𝑡]_ _[𝑗]_ [)))+]

max

_𝑡_ _𝑗_ ∈ _𝑇_ [(][cos][(M(] _[𝑠]_ [target][)] _[,]_ [ M(] _[𝑡]_ _[𝑗]_ [))))] _[.]_

Note that we use the second term with the source target column
_𝑠_ target (i.e., “Rating”) to take into account the similarity between
the target column with columns from the data lake table _𝑇_ .

Lastly, an important implementation detail is to make sure that
the join result has the exact same number of rows with the query
table _𝑆_ . This is done by properly left-joining with the data lake table
_𝑇_ . This is done via the pandas DataFrame command:

# de-duplicate table T on column t_j
T = T.drop_duplicates(subset=[t_j]).set_index(t_j)




# left-join on the column pair (s_i, t_j)
S.join(T, on=s_i)

**Table 11: Detailed MSE scores of 25 regressions tasks with different data discovery methods. The Reduction columns measure**
**the improvement of each method against NoJoin.**


#row (train+test) NoJoin Jaccard Reduction Overlap Reduction Starmie Reduction


200 0.0820 0.0885 -0.0790 0.0862 -0.0508 0.0862 -0.0508
200 0.2360 0.2359 0.0003 0.2368 -0.0033 0.2359 0.0003
200 0.0778 0.0653 0.1604 0.0803 -0.0316 0.0653 0.1604
250 0.0008 0.0008 0.0000 0.0008 0.0000 0.0008 0.0000
644 0.0865 0.0880 -0.0174 0.0880 -0.0174 0.0880 -0.0174
533 0.1065 0.1235 -0.1599 0.1235 -0.1599 0.1235 -0.1599
200 0.1269 0.1313 -0.0349 0.1223 0.0365 0.1223 0.0365
200 0.0236 0.0262 -0.1080 0.0232 0.0179 0.0262 -0.1080
535 0.0487 0.0409 0.1586 0.0409 0.1586 0.0409 0.1586
200 0.1598 0.1544 0.0337 0.1195 0.2520 0.1195 0.2520
200 0.0206 0.0214 -0.0389 0.0214 -0.0389 0.0214 -0.0389
529 0.0566 0.0441 0.2208 0.0441 0.2208 0.0441 0.2208
472 0.1731 0.1355 0.2176 0.1355 0.2176 0.1355 0.2176
200 0.0176 0.0197 -0.1178 0.0197 -0.1178 0.0192 -0.0865
200 0.0381 0.0350 0.0824 0.0381 -0.0001 0.0350 0.0824
200 0.0118 0.0097 0.1779 0.0101 0.1420 0.0092 0.2239
200 0.0515 0.0515 0.0000 0.0515 0.0000 0.0515 0.0000
387 0.0662 0.0655 0.0104 0.0685 -0.0344 0.0655 0.0104
434 0.0988 0.0765 0.2250 0.0765 0.2250 0.0765 0.2250
200 0.0177 0.0177 0.0018 0.0177 0.0018 0.0177 0.0018
200 0.1066 0.1066 0.0000 0.0904 0.1522 0.0129 0.8790
200 0.1064 0.0829 0.2210 0.1026 0.0352 0.0829 0.2210
200 0.1875 0.1929 -0.0285 0.1894 -0.0101 0.1894 -0.0101
300 0.0001 0.0001 0.1302 0.0001 -0.0222 0.0001 0.1302
250 0.1488 0.1077 0.2764 0.1152 0.2261 0.1077 0.2764


AVG 0.0820 0.0753 0.0533 0.0748 0.0480 0.0699 0.1050
