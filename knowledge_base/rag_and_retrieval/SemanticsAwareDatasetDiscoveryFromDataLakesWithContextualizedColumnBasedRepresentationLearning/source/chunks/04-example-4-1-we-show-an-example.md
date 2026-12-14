# _Example 4.1._ We show an example

_Example 4.1._ We show an example of computing the table unionability score in Figure 7. Suppose there are two tables _𝑆_ and _𝑇_ with
4 and 3 columns respectively and the threshold _𝜏_ for column unionablity score is 0.5. Since the cosine similarity between _𝑠_ 3 and _𝑡_ 3
is 0.3 ( _<_ _𝜏_ ), the edge between them is discarded (denoted with a
dash line). For the ease of presentation, we omit the remaining dash
lines between other nodes in the figure. The maximum bipartite
matching of this graph consists of the edges in red (solid lines),
which are ⟨ _𝑠_ 1 _,𝑡_ 1⟩, ⟨ _𝑠_ 2 _,𝑡_ 2⟩ and ⟨ _𝑠_ 4 _,𝑡_ 3⟩ with a score of 2.15.

In order to find the tables with top-k highest table unionability
scores with the given query table _𝑆_, a straightforward method is to
conduct a linear scan: we use a min-heap with cardinality of _𝑘_ to
keep the results of top-k search, then for each table _𝑇_ in the data
lake, we directly compute _𝑈_ ( _𝑆,𝑇_ ); and if the score is higher than
the top element of the min-heap, we replace the top element with
it and adjust the min-heap accordingly. However, since the time
complexity of weighted bipartite matching is O( _𝑛_ [3] log _𝑛_ ), where _𝑛_
is the total number of columns in two tables, it is rather expensive
to traverse all tables in a data lake. A scalable solution requires
reducing (i) the number of accessed tables and (ii) the computational
overhead of verifying each pair of tables.

We propose a filter-and-verification framework to address this
issue as illustrated in Algorithm 3. Instead of doing a linear scan over
all data lake tables, it employs filter mechanisms to identify a set of
candidate tables C for further verification (line: 3). As a result, it can
reduce the number of expensive verification operations Verify( _𝑆,𝑇_ ).
This is realized by the function findCandidates (Section 4.2). Then
for all the candidate tables, we further come up with a pruning
mechanism to estimate the lower bound **LB** ( _𝑆,𝑇_ ) and upper bound
**UB** ( _𝑆,𝑇_ ) of _𝑈_ ( _𝑆,𝑇_ ). If the lower bound is larger than the current
lowest score, we can directly replace it with the top element without
further verification (line: 10). Similarly, if the upper bound is no
larger than the current lowest score, we can directly discard it
(line: 12). This pruning mechanism is effective since **LB** and **UB**
are much more efficient to estimate than the exact verification
Verify( _𝑆,𝑇_ ) (Section 4.3).

**Algorithm 3:** Online Query Processing

**Input:** _𝑆_ : the query table; T: the set of data lake tables;
**Variables** **:** _𝑘_ : the number of desired results;

_𝜏_ : threshold of column unionable score;
**Output:** H: The top-k unionable tables

**1** Initialize H and C as ∅;

**2** **for** _all columns 𝑠_ ∈ _𝑆_ **do**

**3** C = C ∪ findCandidates( _𝑠,𝜏,_ T);

**4** **for** _all tables 𝑇_ ∈C **do**

**5** **if** |H| _< 𝑘_ **then**

**6** Compute Verify( _𝑆,𝑇_ ) and add _𝑇_ into H;

**7** **else**

**8** _𝑋_ ← the score of top element of H;

**9** **if** _**LB**_ ( _𝑆,𝑇_ ) _> 𝑋_ **then**

**10** Replace the top element of H with _𝑇_ ;

**11** **else if** _**UB**_ ( _𝑆,𝑇_ ) ≤ _𝑋_ **then**

**12** Discard _𝑇_ ;

**13** **else if** Verify( _𝑆,𝑇_ ) _> 𝑋_ **then**

**14** Replace the top element of H with _𝑇_ ;

**15** **return** H;

**4.2** **Reducing the Number of Candidates**

Given a column with its embedding vector, we need to quickly
identify tables from the data lake that contain unionable columns,
which is realized by the findCandidates function in Algorithm 3.
This is a problem of similarity search over high-dimensional vectors.
Locality Sensitivity Hashing (LSH) [19] has been used in previous
studies of table search to find joinable [59], unionable [40], and related columns [2] in sub-linear time. The basic idea is to use a family
of hash functions to map high-dimensional vectors into a number
of buckets, where the probability that two vectors are hashed into
the same bucket is correlated to the value of a certain similarity
metric between them. Following this work, we build a simHash [8]
LSH index to estimate the cosine similarity between column embedding vectors. Then for each query column vector _𝑠_, we can quickly
find a set of similar column vectors via an index lookup. Then the
candidate set C can be obtained by the union of candidates returned
by utilizing each column vector _𝑠_ to query the index. In addition
to LSH, we also explore the more recent HNSW [34]. HNSW is a
proximity graph with multiple layers where two vertices are linked
based on their proximity. It supports fast nearest neighbor search
with high recall. We find that HNSW improves the query time by
orders of magnitude and thus allows Starmie to support querying
over the WDC corpus with 50M tables, which is much larger than
the previously supported datasets for table union search.

Since such index structures return approximate instead of exact
results, there might be some false negatives in the top-k results.
Nevertheless, we find in the experiments that the effectiveness
loss caused by the false negatives is within a reasonable range.
Meanwhile, the query time can be reduced by one to three orders
of magnitude (details in Section 5.3).

**4.3** **Pruning Mechanism for Verification**

Once a candidate table is found, we can reduce the expensive verification cost by quickly computing lower and upper bounds on

the unionability score. We first look at how to estimate the upper
bound **UB** ( _𝑆,𝑇_ ) between two tables _𝑆_ and _𝑇_ . Recall that in maximum weighted bipartite matching, each column/node in both _𝑆_ and
_𝑇_ can be covered by at most 1 edge in the edges of the maximum

matching. If we remove this constraint, since nodes can appear in
multiple edges, the new optimal matching is easy to compute. Moreover, as it allows edges with greater weights, the total score forms
an upper bound of the true table unionability score _𝑈_ ( _𝑆,𝑇_ ). For
the upper bound **UB** ( _𝑆,𝑇_ ), we first sort the edges by their weights
in descending order. Then we add edges with the largest weights
into the matching in a greedy manner. This process is repeated
until all columns in _𝑆_ or _𝑇_ are covered or all edges are used. The
time complexity of the above process for calculating **UB** ( _𝑆,𝑇_ ) is
O(| _𝐸_ | log | _𝐸_ | + _𝑛_ ), where | _𝐸_ | is the number of edges in _𝐺_ . It is much
cheaper to compute than the real table unionability score.

Next, we introduce how to quickly estimate a meaningful lower
bound **LB** ( _𝑆,𝑇_ ). For lower bounds, we would like to find a set of
edges that do not violate the constraint of bipartite matching, i.e.,
each column in the two tables is covered by one edge. We can also
achieve this goal via a greedy algorithm. Similar to computing the
upper bound, we sort the edges by weight in descending order and
pick edges with the largest weights. After that, we remove edges
that are associated with the columns in the selected edges so as to
avoid violations. The termination condition of this process is also
the same as that of calculating the upper bound. Since the resulting
matching does not necessarily cover all nodes in _𝑆_ or _𝑇_, the total
weight **LB** ( _𝑆,𝑇_ ) is a lower bound of the maximum matching. The
time complexity of calculating **LB** ( _𝑆,𝑇_ ) is also O(| _𝐸_ | log | _𝐸_ | + _𝑛_ ).

_Example 4.2._ We use the example in Figure 7 to illustrate the
upper bound computation. Note this example is designed to illustrate the algorithm, not to model the actual distribution of weights
in a data lake. We fetch edges in the descending order of weight:
⟨ _𝑠_ 1 _,𝑡_ 2⟩, ⟨ _𝑠_ 1 _,𝑡_ 1⟩, ⟨ _𝑠_ 2 _,𝑡_ 2⟩, and ⟨ _𝑠_ 4 _,𝑡_ 3⟩. At this point, since all nodes
{ _𝑡_ 1 _,𝑡_ 2 _,𝑡_ 3} in _𝑇_ are covered, we stop here. The upper bound is
0 _._ 85 + 0 _._ 8 + 0 _._ 7 + 0 _._ 65 = 3, larger than the exact value 2.15.
To compute the lower bound, we start from edge ⟨ _𝑠_ 1 _,𝑡_ 2⟩ and
then remove all edges associated with _𝑠_ 1 and _𝑡_ 2. The remaining
edge with maximum weight is ⟨ _𝑠_ 4 _,𝑡_ 3⟩. After involving this edge
into the matching, there is no remaining one and the algorithm
stops here. Hence, the lower bound is 0 _._ 85 + 0 _._ 65 = 1 _._ 5, which is
smaller than the exact value 2.15.

**5** **EXPERIMENTS**

We now present an evaluation of Starmie on real-world data lake
corpora. First, we show that Starmie achieves new state-of-theart results on table union search by outperforming the previous
best methods by 6.8% in MAP and Recall. Next, our scalability experiments show that Starmie (especially with the HNSW index)
achieves significant performance gain (up to 3,000x) while preserving reasonable effectiveness performance. Lastly, we conduct case
studies to show how Starmie can generalize to another two dataset
discovery applications: column clustering and table discovery for
downstream machine learning tasks. We include additional results
and discussions in the appendix that is available in the full technical
report [14].

**5.1** **Experiment Setup**

_5.1.1_ _Environment._ We implement Starmie in Python using Pytorch and the Hugging Face Transformers library [50]. For contrastive learning, we use RoBERTa [33] as the base language model.
We set the hyper-parameters batch size to 64, learning rate to 5e-5,
and max sequence length to 256 across all the experiments. All experiments are run on a server with configurations similar to those
of a p4d.24xlarge AWS EC2 machine with 8 A100 GPUs. The server
has 2 AMD EPYC 7702 64-Core processors and 1TB RAM.

_5.1.2_ _Datasets._ We use five benchmark datasets with statistics
detailed in Table 2. Firstly, we evaluate the effectiveness on the
first three benchmark datasets, which are subsets of real Open
Data. Since accuracy requires manually labeled ground truth, such
datasets are not very large. We only use them to conduct the experiments of effectiveness reported in Section 5.2. The SANTOS Small
benchmark [23] consists of 550 real data lake tables drawn from
296 Canada, UK, US, and Australian open datasets, and 50 query
tables. From Table Union Search [40], there are two available benchmarks: TUS Small and TUS Large. TUS Small benchmark consists
of 1,530 data lake tables that are derived from 10 base tables from
Canada open data. We also use the larger benchmark, TUS Large,
which consists of ∼5,000 data lake tables derived from 32 base tables
from Canada open data. For these two benchmarks, we randomly
select 150 and 100 query tables, respectively, following previous
studies [23, 40]. The SANTOS [1] and TUS [2] benchmarks, along with
their ground truth of unionable tables, are publicly available.

The last two benchmark datasets are utilized in the experiments
for efficiency and scalability. Compared with the previous three
datasets, these two datasets do not have ground truth labels but
have much larger cardinalities. The SANTOS Large benchmark
contains ∼11K raw data lake tables from Canada and UK open data,
and 80 query tables. We also run experiments on the WDC web
tables corpus [26] which contains 50.8 million relational web tables
extracted from the Common Crawl. We randomly select 30 tables
as the query.

**Table 2: Effectiveness (top) and scalability (bottom) benchmarks.**

Benchmark # Tables # Cols Avg # Rows Size (GB)

SANTOS Small 550 6,322 6,921 0.45
TUS Small 1,530 14,810 4,466 1
TUS Large 5,043 54,923 1,915 1.5

SANTOS Large 11,090 123,477 7,675 11
WDC 50M 250M 14 500
