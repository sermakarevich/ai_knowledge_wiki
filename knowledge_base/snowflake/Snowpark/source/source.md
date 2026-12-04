# Snowpark: Performant, Secure, User-Friendly Data Engineering and AI/ML Next To Your Data
Source: https://arxiv.org/abs/2508.05904
Kind: pdf
Fetched: 2026-10-01T13:33:35.429869+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/snowflake/research/snowflake-interview
Topic: snowflake

   Snowpark: Performant, Secure, User-Friendly Data
      Engineering and AI/ML Next To Your Data
          Brandon Baker, Elliott Brossard, Chenwei Xie, Zihao Ye, Deen Liu, Yijun Xie, Arthur Zwiegincew, Nitya Kumar Sharma,
               Gaurav Jain, Eugene Retunsky, Mike Halcrow, Derek Denny-Brown, Istvan Cseri, Tyler Akidau, Yuxiong He
                                                              Snowflake, Inc


    Abstract—Snowflake revolutionized data analytics with an          extension to allow customers to run user-authored workloads in
elastic architecture that decouples compute and storage, enabling     Python and other programming languages to process data within
scalable solutions supporting data architectures like data lake,      Snowflake. We focused on three key objectives as we designed
date warehouse, data lakehouse, and data mesh. Building on this       Snowpark:
foundation, Snowflake has advanced its AI Data Cloud vision by             • High Performance - Customers adopt Snowflake for
introducing Snowpark, a managed turnkey solution that supports                  large volume data analytics. Therefore, Snowpark
data engineering and AI/ML workloads using Python and other                     needs to be price/performance competitive to serve
programming languages.
                                                                                large-scale data processing needs.
    This paper outlines Snowpark's design objectives towards high
performance, strong security and governance, and ease of use. We           • Security and Governance - Customers put business
detail the architecture of Snowpark, highlighting its elastic                   critical data and workloads in Snowflake. Therefore,
scalability and seamless integration with Snowflake core compute                robust security and governance are essential objectives
infrastructure. This includes leveraging Snowflake control plane                for Snowpark.
for distributed computing and employing a secure sandbox for               • Ease of Use - We’d like customers to focus on their
isolating Snowflake SQL workloads from Snowpark executions.                     own business logic rather than worrying about tuning
Additionally, we present core innovations in Snowpark that drive                the underlying infrastructure.
further performance enhancements, such as query initialization            To meet the above objectives, Snowpark builds on top of
latency reduction through Python package caching, improved            Snowflake’s virtual warehouse compute model and manages
workload scheduling for customized workloads, and data skew           secure sandboxes in virtual warehouses to isolate SQL data
management via efficient row redistribution. Finally, we showcase     analytics and extended compute. This architecture simplifies the
real-world case studies that illustrate Snowpark’s efficiency and     compute infrastructure management experience for customers,
effectiveness for large-scale data engineering and AI/ML tasks.       while guaranteeing strong security enforcement. Snowpark
                                                                      leverages Snowflake’s control plane to distribute compute
  Keywords—Data Cloud, Data Engineering, AI/ML, Serverless
                                                                      workloads across workers in virtual warehouses, sharing the
Compute, Python Programming
                                                                      scalability and elasticity of Snowflake. The shared control plane
                        I. INTRODUCTION                               provides the foundation for frictionless integration between
                                                                      Snowpark and Snowflake’s SQL compute, eliminating the needs
    Snowflake elastic data cloud [1] was introduced as a multi-       of moving data outside of Snowflake governance for extended
cloud offering in June 2015. Snowflake is designed as a multi-        processing.
tenant, transactional, secure, and highly scalable system, with           This paper presents the Snowpark architecture, detailing its
elasticity to handle diverse workloads. The system operates on a      essential components. Recognizing Python's significant impact
consumption model across multiple cloud providers, enabling           in data engineering and AI/ML areas, we present the Snowpark
customers to seamlessly manage and query their data through           Python interface, which encompasses stored procedures, the
familiar tools and interfaces. Snowflake’s novel multi-cluster,       DataFrame API, and user defined functions (UDFs). We discuss
shared-data architecture innovations unblock a wide variety of        the execution model for Python functions and illustrate how it
data analytics use cases for customers. And we see strong             leverages Snowflake’s existing infrastructure for scalability and
adoption momentum on Snowflake’s data cloud solution.                 ease of use. Furthermore, we explain the sandbox design and
    As customer needs evolve, there is growing interest to go         outline the security mechanisms for Snowpark’s stringent
beyond Snowflake’s core data analytics capabilities. A common         security requirements. Next, we present several critical
pattern we observed was that customers would conduct certain          innovations about performance optimization on top of the core
data analytics activities in Snowflake, but transferred data out to   architecture. And lastly, we conduct real production case studies
other systems, such as Spark [14], for data engineering or            on common use cases to show how Snowpark brings
AI/ML tasks, and moved the results back to Snowflake for              performance, security, and ease of use advantages to customers.
further analytics. This approach has multiple drawbacks for               The rest of this paper is organized as follows. Section 2
customers. The data movements across system boundaries incur          covers the background of Snowflake architecture. Section 3
high latency, ingress and egress cost, and security risks. It also    presents the Snowpark architecture built on top of existing
requires customers to set up and maintain certain additional          Snowflake infrastructure. We then discuss key performance
infrastructure, which is a burden and distraction from handling       optimizations in Section 4 and show real-world production case
customers’ core business logics. To address these obstacles for       studies in Section 5. Finally, Section 6 concludes the paper.
customers, we made the decision to introduce Snowpark as the
          II. BACKGROUND - SNOWFLAKE OVERVIEW                         is the infrastructure to isolate customers’ Snowpark workloads
    Snowflake [1] is built to be an enterprise-ready service,         from Snowflake SQL workloads. To minimize performance
prioritizing high usability, interoperability, and availability. It   overhead, security risk, and simplify customers’ resource
utilizes a service-oriented architecture that is both highly fault-   management experience, Snowpark fits the computation into
tolerant and independently scalable. Services are organized into      Snowflake’s virtual warehouse model, where Snowpark secure
three main architectural layers.                                      sandboxes are provisioned in Snowflake virtual warehouses for
                                                                      user code execution, and share the same virtual warehouse
                                                                      compute resources.
                                                                          Given the popularity and significant impact of Python, in this
                                                                      section we will go through the key Snowpark components for
                                                                      Python and how they interact with each other, as well as
                                                                      Snowflake to achieve the Performance, Security, and Ease of
                                                                      Use objectives.
                                                                      A. Snowpark Python Interfaces
                                                                          Snowpark enables users to run Python programs as Python
                                                                      stored procedures. Within stored procedures, users can run
                                                                      arbitrary Python code, including issuing queries to Snowflake.
                                                                      Snowpark builds a Python DataFrame API to allow developers
                                                                      to write data processing logic directly in Python. The API layer
                                                                      takes Python DataFrame operations, and emits corresponding
                                                                      SQL statements to execute in Snowflake.
                                                                          Snowpark also supports User Defined Functions in Python
                    Fig. 1. Snowflake Architecture                    and other languages to process data in Snowflake. A UDF is
                                                                      executed on a per row basis, and can be invoked as part of SQL
    •     Data Storage - This layer leverages cloud providers’        statements. Snowflake handles data type conversions and data
          blob storages (e.g. Amazon S3 [3], Azure Blob Storage       transmission between the SQL layer and Python layer.
          [4], Google Cloud Storage [5]) to store both table data         Vectorized processing has been a very common approach [6,
          and query results efficiently.                              7] to boost performance for popular Python packages, such as
     • Virtual Warehouses: Serving as the “muscle” of the             NumPy [8], TensorFlow [9], PyTorch [10], etc. With the
          system, this layer runs queries using elastic clusters of   objective of fully leveraging such performance boost in Python
          virtual machines managed by Snowflake.                      packages, we introduced vectorized interfaces for Python UDFs,
     • Cloud Services: Acting as the “brain”, which consists          where users can annotate UDFs to change the Python UDF from
          of a suite of services that manage virtual warehouses,      row-based processing to DataFrame processing. We adopted
          queries, transactions, as well as various metadata, such    Pandas [2] DataFrame as the concrete implementation.
          as database schemas, access control details, encryption         In addition to user defined scalar functions, Snowpark also
          keys, and usage statistics.                                 supports User Defined Table Functions (UDTFs) and User
    Snowflake’s architecture provides several advantages that         Defined Aggregate Functions (UDAFs). UDTFs return a set of
make Snowflake highly adaptable to a wide range of use cases.         rows (i.e. a table), and UDAFs operate on multiple rows of data
The separation of storage and compute allows for independent          and return a single aggregated result per group.
scaling, meaning that resources can be adjusted based on the          B. Python Function Execution
specific needs of different workloads without over-provisioning.
                                                                          Python Functions are executed as part of Snowflake SQL
This results in cost efficiency and performance optimization,
making Snowflake suitable for both small scale analytics and          queries. At query startup time, depending on users’ Python code,
large scale data processing. The use of cloud services to manage      necessary Python packages and imports are installed on the
transactions, metadata, and security ensures robust performance,      Snowflake virtual warehouse nodes within the Snowpark
                                                                      sandbox. Since Python prior to 3.13 has a global interpreter lock,
high availability, and strong governance.
                                                                      Snowpark creates many Python interpreter processes for each
               III. SNOWPARK ARCHITECTURE                             function in the query. Snowpark initializes the Python
                                                                      interpreter before forking additional processes to reduce
   Snowpark is a combination of libraries and code execution          initialization time. The virtual warehouse worker threads
environments that enable customers to run workloads in Python         communicate with the Snowpark Python interpreter processes
and other programming languages next to their data in                 through gRPC [11] to pass rowsets [12] for computation. Figure
Snowflake. Snowpark provides a DataFrame API to accept                2 presents the compute model for Snowpark Python functions
well-defined DataFrame operations and emits corresponding             and how it fits into Snowflake architecture.
SQL queries to execute in Snowflake, fully leveraging the                 When the query is done, Python packages and imports
scalability and elasticity of Snowflake’s SQL query engine.           remain in a local cache but the sandbox and Python interpreters
Furthermore, Snowpark provides the code execution                     are cleaned up. Re-running the same query, or another query that
environments where customers’ arbitrary user code can be              uses some of the same packages or imports, will be faster due to
pushed down to execute in Snowpark’s secure sandbox, which            the cache that Snowpark maintains.
                                                Fig. 2. Snowpark Python Function Compute Model

C. Secure Sandbox                                                              Over time, these syscall mechanisms have evolved, which
    Unlike SQL workloads which run defined SQL statements                  include changes of underlying syscall filtering implementation
in a constrained language, Snowpark runs arbitrary user code               itself, without appreciable user-visible changes to the code
inside of our virtual warehouse environment. As a result, it is at         execution environment inside the sandbox. This flexibility has
greater risk of exploitation. Therefore, Snowpark adopts a                 allowed us to improve security over time while also providing
secure sandbox comprised of several layers of defense as well              more functionality inside the sandbox – for example, adding
as additional security controls to achieve its security objectives         external network access or support for native code.
of strong isolation, data governance, and access control.                      In addition to Snowpark’s secure sandbox, to mitigate the
                                                                           risk of data exfiltration, we introduce another layer of defense
                                                                           through network egress policies and external egress proxies.
                                                                           These policies are generated by the control plane and enforced
                                                                           at the network edge. This ensures that in the event of
                                                                           compromise of user code inside a sandbox, or even in the event
                                                                           of a sandbox compromise itself, user data cannot be exfiltrated
                                                                           to external destinations outside of predefined, user-specified
                                                                           egress policies.
                                                                           D. Architecture Advantages
                                                                               Snowpark’s architecture integrates with the Snowflake core
                                                                           infrastructure seamlessly, and eliminates the need for users to
                                                                           transfer data outside of Snowflake for extended data processing.
                                                                           This sets the foundation to achieve Snowpark’s design goals.
                                                                               Performance: Local data processing avoids the network
                                                                           overhead and data movement cost across systems’ boundaries.
                                                                           This architecture also allows Snowpark to inherit Snowflake’s
                                                                           scalability and elasticity naturally.
                                                                               Security and Governance: By embedding the extended
                                                                           compute in Snowflake virtual warehouses, Snowpark makes
                     Fig. 3. Snowpark Sandbox                              sure the data does not leave Snowflake, and customers can
                                                                           naturally leverage Snowflake’s data governance features.
   •    Namespaces and cgroups: We use namespaces to isolate                   Ease of Use: Snowpark’s design choice of building on top
        processes, and cgroups to manage resources, such as                of Snowflake’s existing infrastructure brings the natural benefits
        CPU and memory. This isolation allows different                    that customers don’t need to maintain any additional compute
        workloads to run independently without interfering with            resources. All Snowflake’s built-in easy-to-use features are also
        each other.                                                        immediately accessible to Snowpark customers.
   •    Syscall filtering: We introduced a syscall filtering layer             On top of the Snowpark architecture, we introduce several
        to make sure insecure syscalls are blocked. The layer              additional Snowpark infrastructure performance optimizations,
        maintains a list of allowed or conditionally allowed               which are discussed in the next section.
        syscalls and denies other potentially malicious syscalls.
   •    Supervisor Process: We introduced a supervisor process                 IV. OPTIMIZATIONS TOWARDS HIGH PERFORMANCE
        to provide the logging capabilities to track all denied               To address complex data engineering and AI/ML use cases,
        syscalls in the sandbox. We leverage these logging data            other than inheriting native Snowflake advantages of scalability,
        to monitor workloads’ patterns and identify potential
        malicious actors.
elasticity and simplicity, this section describes the additional key       Figure 4 illustrates Snowpark Python queries’ initialization
innovations we’ve made towards high performance computing.             latency comparison of the three settings against the production
                                                                       workload at P75 (75th percentile), P90, and P95. In general, the
A. Python Package Caching                                              solver cache can reduce query initialization latency by around
     Caching is a common mechanism in OLAP systems to speed            85%, while the environment cache provides an additional
up data processing. Unlike SQL query computation, where data           reduction of 65% to 85%. With both caching layers combined,
processing starts immediately when data is ready, Snowpark             query initialization is accelerated by a factor of 18 to 48, across
needs to address the additional challenges of efficiently setting      different percentiles.
up environments for Python code execution, which involves                  In addition to the two caching layers, to speed up cold start
downloading and installing Python packages referenced in               latency, as part of the provisioning process, Snowpark will pre-
users’ Python code. To achieve the performance objective, we           create the root directory to contain necessary system libraries
introduced multiple layers of caching optimizations around             and dependencies as the base environment for Python runtime
Python packages.                                                       initialization. Furthermore, we built a Python package prefetch
     Solver Cache: To make sure Python code referenced                 mechanism that prefetches popular Python packages to the
packages work properly in the Sandbox, Snowpark invokes the            virtual warehouse nodes before the first workload starts. Both
conda solver to identify the package dependencies. This process        mechanisms play the role of warming up virtual warehouses for
is time consuming, especially when users’ Python code                  Snowpark Python workloads to reduce cold start latencies.
references multiple packages, where the solver needs to identify
the transitive closure of required packages and guarantee that         B. Historical Stats based Scheduling
there are no version conflicts among those packages. Snowpark              In general, scheduling involves generating estimations for
keeps a global solver cache to map package combinations to             workloads’ resource consumption, and placing the workloads in
their corresponding fully expanded package dependencies.               the system correspondingly. While Snowpark naturally inherits
When there is a cache hit, this allows Snowpark queries to skip        workloads placement strategy from Snowflake, it’s infeasible to
the package dependency solving phase and directly start                directly adopt Snowflake resource consumption estimations. In
individual package preparation. Since the cache is around              classic SQL data warehouses [15, 17], the data processing is
package metadata and global across all customer accounts and           broken down into well-defined SQL operators. And since these
virtual warehouses, the solver cache hit rate in production is as      operators are implemented natively in the query engine, along
high as 99.95%.                                                        with the metadata inputs, such as number of rows processed, size
     Environment Cache: Snowpark enables installed package             of rows, etc, the scheduler is able to calculate the resource
reuse across queries within the same virtual warehouse through         consumption. On the other hand, Snowpark workloads run
the environment cache. When a query finishes in the virtual            arbitrary user code, making it infeasible to inspect the detailed
warehouse, the environment cache will maintain two mappings.           operations in user code to project the resource consumption.
One mapping is between the query's package combination and                 Instead of adopting a single default value for static resource
the runtime environment, and the other is between each                 allocation, or following the other popular user code execution
individual package ID and the actual installed package binary.         systems, such as Spark [14] or Kubernetes [16], which rely on
If a new query lands on the same virtual warehouse, and uses the       users to manually annotate the consumption, we introduced an
exact same list of packages as in a previous query, Snowpark           approach to estimate resource consumption based on historical
will directly load the corresponding runtime environment to start      execution stats.
the user code execution. Otherwise, Snowpark will go through               Memory is the primary resource in terms of Snowpark’s
new query’s package list and create a new runtime environment,         scheduling consideration, since oversubscribing memory can
leveraging cached individual packages in the virtual warehouse         cause Out Of Memory (OOM) issues and crash workloads.
as well as downloading missing packages from the central               Snowpark built a historical workload execution stats tracking
package repository. The packages are evicted on LRU basis, and         framework. During Snowpark query execution, the query
the environment cache gets reset when the virtual warehouse            periodically reports the current memory consumption. The
machines are recycled by cloud providers. In production, we            framework tracks the max memory consumption through the life
observe on average 92.58% environment cache hit rate.                  cycle of a query and stores that max value in the query’s
                                                                       metadata as the current execution’s memory consumption stat.
                                                                       When a new execution of the same query starts, it looks back at
                                                                       the past K executions’ memory consumption stats, and takes the
                                                                       P percentile value, with a multiplier factor F, as the query’s
                                                                       memory consumption estimation.




            Fig. 4. Query Initialization Latency Comparison                    Fig. 5. Static Memory Allocation vs. Dynamic Estimation
    Figure 5 presents the visualization of 50 sampled production        We validated the redistribution approach using the TPCx-
workloads across different memory consumption ranges to             BB [13] benchmark. Among queries with UDFs, we see
demonstrate the advantage of this approach against the static-      performance improvements from 0.6% to 28.1%, as illustrated
memory-allocation approach. While the baseline approach will        in Figure 6. This matches the above mentioned intuition that not
cause memory wasting for certain workloads, reflected as longer     all queries can benefit from row level redistribution, such as
workloads queuing time, and also cause OOM crashes for other        cases where rows’ distribution is already balanced, or
workloads, the dynamic-estimation approach can effectively          redistribution’s overhead offsets the performance gains. In
estimate the consumptions, especially for production workloads,     production, we observe redistribution is applied to 37.6%
which are usually stable, or evolve gradually. This approach        Snowpark UDF queries, and by A/B replaying applicable
helps Snowpark reduce the OOM rate below 0.0005%, while             queries, it shows on average 20.4% performance gain when
keeping the 90 percentile query queueing time below 5ms in          redistribution is applied.
production.
                                                                                   V. PRODUCTION CASE STUDIES
C. Row Redistribution for User Defined Functions
                                                                       Since Snowpark for Python became generally available in
    Snowflake achieves scalability by distributing workloads to     June 2022, adoption has grown rapidly. As of June 2024, over
multiple workers within a virtual warehouse. Snowpark also          50% of Snowflake customers are using Snowpark, with more
runs multiple Python interpreter processes for highly parallel      than 100 million Snowpark queries running every day. The large
UDF computing. This architecture setup can introduce data           number of Snowpark use cases can be categorized into data
skew issues when unevenly distributed workloads are assigned        engineering scenarios and AI/ML scenarios. In below sections,
to worker processes, and lead to performance degradation.           we present case studies in both scenarios from Snowpark
    Since Snowpark’s Python user code may take a longer time        customer stories to show the efficiency and effectiveness of
to process a single row, data skew issue can bring more obvious     Snowpark.
performance degradation to Snowpark, making it a blocker for
performant computing. To resolve this issue, we introduced an       A. Data Engineering Case Study
optimization to redistribute the rows when Snowpark workloads           Chicago Trading Company (a.k.a CTC) [18], a leading
are involved. During the execution stage, the source rowset         derivatives trading firm, runs tens of thousands of ETL jobs
operator will redistribute the rows across all Python interpreter   every day to process various datasets, including feeds from
processes in different virtual warehouse nodes using a round-       every exchange they trade on, historical trading prices and third-
robin approach, ensuring full parallelism.                          party data. These data engineering jobs transform a large volume
    Redistribution is not free, and to achieve even distribution,   of data every night to produce the insights that traders need when
the source rowset operator may need to send rows to the Python      markets open the following morning.
interpreter processes in a remote node. This will increase the          Historically, CTC operated Spark [14] clusters for data
number of networking calls issued to the processes as well as the   engineering tasks, and struggled with performance as well as
overhead to move data between different nodes. When overhead        frequent job failures, impacting critical SLAs. With migration
exceeds the impact of data skew, performance is even worse          from Spark to Snowpark, CTC observed the below advantages:
with redistribution applied.                                            • Reduced costs and stronger security by eliminating data
    In order to minimize the overhead for redistribution, we                movement: By moving toward a fully integrated
examine the workload’s per-row execution time from historical               solution, CTC cut down costs by 54%, saving millions
stats and define a threshold (T) to determine whether it is worth           each year by getting better visibility into spend and
row level redistribution. Furthermore, to reduce the networking             avoiding costly data transfers, which also pose security
calls for redistributing rows, as the source rowset operator                risks.
generating output rows, we buffer the rows and asynchronously           • Increased reliability and speed for more efficient data
redistribute them to the target rowset operator when the receiver           processing: In addition to resolving the reliability issues
finishes the previous batch of work.                                        it saw on managed Spark, the CTC team was able to hit
                                                                            their SLA deadline every day for the first time in the
                                                                            company's history — a milestone it hadn't been in a
                                                                            position to track until Snowpark put the goal within
                                                                            reach.
                                                                        • Simplified ecosystem for improved usability and
                                                                            innovation: The new system is less taxing on CTC’s
                                                                            engineers, who can now report on the ROI of their efforts
                                                                            and focus more on bringing new value to the firm
                                                                            through technological innovation.
                                                                        Overall, by moving to Snowpark, CTC’s research platform
                                                                    brings development to the data for quick, cost-effective and
                                                                    reliable data processing.
                                                                    B. AI/ML Case Study
                                                                        Fidelity [19] has consolidated company’s analytics data into
           Fig. 6. Performance Gain from Row Redistribution         their Enterprise Analytics Platform, which is engineered using
Snowflake. This platform is built with core guiding principles                                       REFERENCES
on minimizing data transfers across networks, reducing data
duplication, and prioritizing computation directly at the data        [1]  B. Dageville, T. Cruanes, M. Zukowski, V. Antonov, A. Avanes, J. Bock,
source whenever possible. Snowpark was chosen for its user-                J. Claybaugh, D. Engovatov, M. Hentschel, J. Huang, A. W. Lee, A.
friendly interface and seamless integration with Snowflake,                Motivala, A. Q. Munir, S. Pelley, P. Povinec, G. Rahn, S. Triantafyllis,
which aligns with Fidelity’s guiding principles and translates             and P. Unterbrunner. “The Snowflake Elastic Data Warehouse.” In Proc.
                                                                           of ACM SIGMOD, 2016.
into cost and performance benefits for customers.
    Specifically, Fidelity adopted Snowpark as the key solution       [2] W. McKinney. “Data Structures for Statistical Computing in Python.” In
                                                                           Proc. of the 9th Python in Science Conference, SciPy 2010.
to accelerate and simplify feature engineering processes, and
                                                                      [3] Amazon Simple Storage Service (S3). https://aws.amazon.com/s3/.
observed significant performance improvements across three
                                                                      [4] Microsoft Azure Blob Storage.
key scenarios:
                                                                           https://azure.microsoft.com/en-us/products/storage/blobs/.
    • Min-Max Scaling [20]: A critical preprocessing step for
        preparing data for modeling, where numerical values are       [5] Cloud Storage – Google Cloud Platform.
        scaled into a fixed range between 0 and 1. While the               https://cloud.google.com/storage.
        original baseline solution doesn’t scale on large datasets,   [6] T. Neumann. “Efficiently compiling efficient query plans for modern
                                                                           hardware.” PVLDB, 4(9):539–550, 2011.
        Snowpark eliminates all data movement and brings 77x
                                                                      [7] J. Sompolski, M. Zukowski, and P. Boncz. “Vectorization vs. compilation
        performance acceleration.                                          in query execution.” In Proc. of the Seventh International Workshop on
    • One-Hot Encoding [21]: A key feature transformation                  Data Management on New Hardware, 2011.
        technique for categorical values. Compared to the             [8] C. R. Harris, K. J. Millman, S. J. Van Der Walt, R. Gommers, P. Virtanen,
        original baseline solution, Snowpark parallelizes                  D. Cournapeau, E. Wieser, J. Taylor, S. Berg, N. J. Smith, R. Kern et al.
        processing for the data transformation and eliminates the          “Array programming with NumPy.” Nature. 2020 Sep 17;585(7825):357-
        data read and write times to bring 50x performance                 62.
        improvements for the customer.                                [9] M. Abadi, A. Agarwal, P. Barham, E. Brevdo, Z. Chen, C. Citro, G. S.
                                                                           Corrado et al. “TensorFlow: Large-scale machine learning on
    • Pearson Correlation [22]: A statistical measure used to              heterogeneous systems.” (2015).
        quantify the linear relationship between two variables.       [10] A. Paszke, S. Gross, F. Massa, A. Lerer, J. Bradbury, G. Chanan, T.
        By leveraging Snowpark for computing the values, the               Killeen et al. “Pytorch: An imperative style, high-performance deep
        customer observes 17x performance gain over the                    learning library.” Advances in neural information processing systems 32
        original baseline solution.                                        (2019).
    Overall, Fidelity has achieved significant time, performance      [11] gRPC - A High-Performance, Open-Source Universal RPC Framework.
and cost benefits by bringing the compute closer to the data. This         https://www.grpc.io/.
also has helped to consolidate the compute infrastructure to get      [12] R. Kimball, and M. Ross. “The Data Warehouse Toolkit: The Definitive
rid of unnecessary maintenance overhead.                                   Guide to Dimensional Modeling. 3rd ed.” Hoboken, NJ: John Wiley &
                                                                           Sons, 2013.
                       VI. CONCLUSION                                 [13] TPCx-BB - A Big Data Benchmark.
                                                                           https://www.tpc.org/tpcx-bb/default5.asp
    In summary, Snowpark provides capabilities for users to run
                                                                      [14] M. Zaharia, R. S. Xin, P. Wendell, T. Das, M. Armbrust, A. Dave, X.
Python and other programming language workloads in                         Meng, J. Rosen, S. Venkataraman, M. J. Franklin, et al. “Apache spark: a
Snowflake through user code conversion to SQL statements, as               unified engine for big data processing.” Communications of the ACM,
well as code execution in Snowpark secure sandboxes, which                 2016.
reside in Snowflake virtual warehouses. By building Snowpark          [15] S. Melnik, A. Gubarev, J. J. Long, G. Romer, S. Shivakumar, M. Tolton,
inside Snowflake, the two integrate seamlessly to bring extended           and T. Vassilakis. “Dremel: Interactive Analysis of Web-Scale Datasets.”
compute to customers’ data for high performance, strong                    PVLDB, 3(1), 2010.
security and governance, and ease of use. Through additional          [16] K. Senjab, S. Abbas, N. Ahmed, and A.U.R. Khan. “A survey of
                                                                           Kubernetes scheduling algorithms.” Journal of Cloud Computing 12, no.
optimizations, such as package caching mechanisms, historical              1 (2023): 87.
stats-based scheduling, and data skew handling through row            [17] R. Sethi, M. Traverso, D. Sundstrom, D. Phillips, W. Xie, Y. Sun, N.
level redistribution, Snowpark brings further performance                  Yegitbasi, H. Jin, E. Hwang, N. Shingte, and C. Berner. “Presto: SQL on
benefits to diverse workloads, varying from data engineering to            everything.” In ICDE, pages 1802--1813, 2019.
AI/ML tasks. These foundational focuses of performance,               [18] Chicago Trading Company Replaces Managed Spark for 54% Cost
security, and usability make Snowpark a powerful platform for              Savings. https://www.snowflake.com/en/customers/all-customers/case-
modern data-driven organizations.                                          study/chicago-trading-company/.
                                                                      [19] Fidelity Optimizes Feature Engineering With Snowpark ML.
                      ACKNOWLEDGMENT                                       https://medium.com/snowflake/fidelity-optimizes-feature-engineering-
                                                                           with-snowpark-ml-551228325eef.
    Snowpark is the result of the hard work and dedication of         [20] S. G. K. Patro and K. K. Sahu. “Normalization: A preprocessing stage.”
numerous talented individuals, far too many to mention                     arXiv preprint arXiv:1503.06462 (2015).
individually. We extend our gratitude to the entire Snowpark          [21] P. Rodríguez, M. A. Bautista, J. Gonzalez, and S. Escalera. “Beyond one-
team for their remarkable contributions, effort, and passion in            hot encoding: Lower dimensional target embedding.” Image and Vision
developing the product. Our thanks also go out to all the partner          Computing. 2018 Jul 1;75:21-31.
teams for their incredible support for Snowpark, and efforts          [22] J. Benesty, J. Chen, and Y. Huang. “On the importance of the Pearson
bringing this innovative solution to users. It is an honor and a           correlation coefficient in noise reduction.” IEEE Transactions on Audio,
                                                                           Speech, and Language Processing. 2008 Apr 15;16(4):757-65.
privilege to work with such an outstanding team, and we are
constantly inspired by their excellence.

