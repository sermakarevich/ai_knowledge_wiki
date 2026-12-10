# CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL
Source: https://arxiv.org/abs/2311.01173
Kind: pdf
Fetched: 2026-10-17T08:21:41.170733+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                             CRUSH4SQL: Collective Retrieval Using Schema Hallucination For
                                                                      Text2SQL

                                        Mayank Kothyari∗ and Dhruva Dhingra and Sunita Sarawagi∗ and Soumen Chakrabarti
                                                           Department of Computer Science and Engineering
                                                        Indian Institute of Technology Bombay, Mumbai, India



                                                                Abstract                                  benchmarks such as SPIDER (Yu et al., 2018) and
                                                                                                          WikiSQL (Zhong et al., 2017), and even “datasets
                                            Existing Text-to-SQL generators require the                   in the wild,” like SEDE (Hazoom et al., 2021), are
                                            entire schema to be encoded with the user
                                                                                                          all associated with modest-sized schema. E.g., the




arXiv:2311.01173v1 [cs.CL] 2 Nov 2023
                                            text. This is expensive or impractical for large
                                            databases with tens of thousands of columns.
                                                                                                          average number of tables and columns in any one
                                            Standard dense retrieval techniques are inad-                 schema for SPIDER is 5.3 tables and 28.1 columns,
                                            equate for schema subsetting of a large struc-                and for SEDE is 29 tables and 212 columns.
                                            tured database, where the correct semantics of                   In contrast, real-life datasets may have thousands
                                            retrieval demands that we rank sets of schema                 of tables with hundreds of columns per table. E.g.,
                                            elements rather than individual elements. In                  a real-life data warehouse of data about various so-
                                            response, we propose a two-stage process for                  cial indicators of a country comprises of more than
                                            effective coverage during retrieval. First, we
                                                                                                          17.8 thousand columns! For such large schema, we
                                            instruct an LLM to hallucinate a minimal DB
                                            schema deemed adequate to answer the query.                   cannot afford to include the entire schema in the
                                            We use the hallucinated schema to retrieve a                  prompt preceding each query; only a high-recall
                                            subset of the actual schema, by composing                     subset of the schema can be attached to each ques-
                                            the results from multiple dense retrievals. Re-               tion. LLM-as-a-service usually charges for each
                                            markably, hallucination — generally consid-                   token exchanged between client and server, so we
                                            ered a nuisance — turns out to be actually use-               want the subset to be as small as possible while
                                            ful as a bridging mechanism. Since no exist-
                                                                                                          ensuring high recall. Even for in-house (L)LMs or
                                            ing benchmarks exist for schema subsetting
                                            on large databases, we introduce three bench-
                                                                                                          other Text-to-SQL methods, admitting extraneous
                                            marks. Two semi-synthetic datasets are de-                    schema elements as candidates for use in the gen-
                                            rived from the union of schemas in two well-                  erated SQL reduces its accuracy (Li et al., 2023a).
                                            known datasets, SPIDER and BIRD, result-                         Retrieving a subset of a corpus of passages to
                                            ing in 4502 and 798 schema elements respec-                   augment the LLM prompt has become an emerg-
                                            tively. A real-life benchmark called SocialDB                 ing area (Shi et al., 2023; Ram et al., 2023) for
                                            is sourced from an actual large data warehouse                non-Text-to-SQL applications as well. Most re-
                                            comprising 17844 schema elements. We show
                                                                                                          trieval modules depend on standard “dense passage
                                            that our method1 leads to significantly higher
                                            recall than SOTA retrieval-based augmentation                 retrieval” (DPR) based on similarity between the
                                            methods.                                                      question embedding and an embedding of a docu-
                                                                                                          ment (Khattab and Zaharia, 2020) or schema ele-
                                        1    Introduction                                                 ment (Nogueira et al., 2020; Muennighoff, 2022).
                                                                                                             We argue (and later demonstrate) that Text-to-
                                        State-of-the-art language model based Text-to-SQL                 SQL needs a more circumspect approach to jointly
                                        generators provide impressive accuracies on well                  leverage the strengths of LLMs and dense retrieval.
                                        known benchmarks, but they require the entire                     Consider a question “What is the change in fe-
                                        DB schema as input, along with the user question                  male school enrollment and GDP in Cameroon
                                        text (Scholak et al., 2021; Li et al., 2023a; Liu                 between 2010 and 2020?”, to be answered from
                                        et al., 2023; Rajkumar et al., 2022). Widely-used                 a large database like World bank data2 . An ef-
                                             ∗
                                               Corresponding authors: maykat2017@gmail.com,               fective Text-to-SQL system needs to realize that
                                        sunita@iitb.ac.in                                                 GDP and female school enrollment are two key
                                           1
                                             The code and dataset for the paper are available at https:
                                                                                                             2
                                        //github.com/iMayK/CRUSH4SQL                                             https://datacatalog.worldbank.org/
’atoms’ in the question and match these to ta-           maximize coverage of distinct elements of the hal-
bles Development indicators and Education                lucinated schema while rewarding connectivity of
statistics respectively. Additionally, it needs to       the selected subset in the schema graph.
generalize Cameroon to Country, and 2010,2020               Our second contribution involves the creation
to year to match correct columns in these ta-            of three novel benchmarks for the task of retrieval
bles. This requires generalization and phrase-level      augmentation related to Text-to-SQL conversion on
matching via LLMs (with all the world knowl-             a large schema. We developed two semi-synthetic
edge they incorporate); pre-deep-NLP and ‘hard’          benchmarks, encompassing 4502 and 768 columns
segmentation techniques (Gupta and Bendersky,            respectively, by taking a union of all databases
2015), as well as token-decomposed deep retrieval,       from the well-known SPIDER benchmark, as well
such as ColBERT (Khattab and Zaharia, 2020), are         as the relatively recent BIRD benchmark. The
unlikely to suffice.                                     third benchmark is sourced from a production data
   Our setting thus requires us to retrieve, score       warehouse and features 17.8 thousand columns.
and select sets of schema elements that collectively     This serves to mitigate a critical limitation in ex-
cover or explain the whole query. This bears some        isting Text-to-SQL benchmarks, which have much
superficial similarity with multi-hop question an-       smaller schema. Beyond its large scale, our third
swering (QA). Closer scrutiny reveals that, in multi-    benchmark introduces additional challenges such
hop QA benchmarks such as HotPotQA, each ques-           as a significantly higher overlap in column names,
tion comes with only 10 passages, out of which 8         and challenging lexical gaps (when compared to
are ‘distractors’ and two need to be selected to ex-     SPIDER), between schema mentions in the ques-
tract the answer. The best-performing systems (Li        tion and the actual schema name.
et al., 2023c; Yin et al., 2022) can afford exhaus-         Using these benchmarks, we present an exten-
tive pairing of passages along with the question,        sive empirical comparison between CRUSH and
followed by scoring using all-to-attention — such        existing methods. We show consistent gains in
techniques do not scale to our problem setting with      recall of gold schema elements, which translates
thousands of tables and hundreds of columns per          to increased accuracy of Text-to-SQL generation.
table, where as many as 30 schema elements may           The results of our analysis provide valuable in-
be involved in a query.                                  sights into the weaknesses of the existing single-
Our contributions: In this paper, we propose a           embedding or token-level representations.
new method called CRUSH3 that leverages LLM
hallucination (generally considered a nuisance) in       2   Notation and problem statement
conjunction with dense retrieval, to identify a small,   We are given a large database schema D consist-
high-recall subset of schema elements for a down-        ing of a set of tables T , with each table t ∈ T
stream Text-to-SQL stage. CRUSH first uses few-          comprising of a set of columns c ∈ C(t). We will
shot prompting of an LLM to hallucinate a minimal        use d to denote a schema element (‘document’),
schema that can be used to answer the given query.       which can be either a table or a column. A schema
In the example above, the LLM might hallucinate          element d has a textual name or description S(d).
a schema that includes tables like                       The text associated with a column t.c is written as
• Indicators(name, country, year) and                    the concatenation S(t).S(c) as shown in Figure 1.
• Education enrollment data(type,                           Apart from the database, the input includes a nat-
   country, year, value)                                 ural language question x. Question x is associated
The hallucinated schema contains strings that are        with a (possibly unknown) correct (‘gold’) SQL
significantly closer to the gold table names men-        query q(x). The gold SQL query q(x) mentions
tioned earlier. We use the hallucinated schema           a subset R(q(x)) of the schema elements from D.
elements to define a collection of index probes for      Almost always, |R(q(x))| ≪ |D|.
fast index-based retrieval of the actual schema ele-
                                                            Our goal is to retrieve from D, a (small) subset
ments in the DB. Finally, CRUSH approximately
                                                         R(x) ⊂ D that includes R(q(x)), i.e., R(q(x)) ⊆
solves a novel combinatorial subset selection objec-
                                                         R(x). The question x will be concatenated with
tive to determine a high-recall, small-sized schema
                                                         the schema subset R(x) and input to a Text-to-SQL
subset. The objective includes special terms to
                                                         model to convert the question into an SQL query.
   3
       Collective Retrieval Using Schema Hallucination   There are multiple reasons to minimize |R(x)|.
           Prompt prefix for decomposition                                       Real schema
                                                                         college.student.age, club.student.age,

      Hallucinate the minimal schema of a relational               club.club.clubid, college.student.stu_num,
      database that can be used to answer the natural           shop_membership.membership_register_branch.branch_id,
      language question. Here are some Examples:
      Example 1: Question: Show the season, the player,
                                                                    club.member_of_club.club_id,
                                                                                                                                         Solve collective objective
      and the name of the team that the player belongs                shop_membership.branch.membership_amount,
                                                                                                                                                in Eqn. (6)
      to.                                                        club.student.major, club.club.clublocation,
      Tables: 1. match_season(season, team, player),                             college.student.stu_class,
              2. team(name, team identifier)
                                                               shop_membership.membership_register_branch.member_id,
      Example 2: ...
                                                              club.student.stuid, e_learning.students.student_id,
        : Count the number of members in the                  shop_membership.membership_register_branch.register_year,                         club.student.age,
      Bootup Baltimore Club older than 18.                                   club.club.clubname,                                       club.member_of_club.clubid,
                                                                          shop_membership.member.member_id,
                                                                                                                                        club.member_of_club.stuid
                                                            student_assessment.students.student_id, coffee_shop.member.age,
                            LLM                            club.member_of_club.stuid, gymnast.people.age,
                                                                   debate.people.age, culture_company.book_club.year,
                                                                     journal_committee.editor.age, dorm.student.age,
                                                                           club.member_of_club.position,
             Hallucinated schema                          riding_club.club.club_id, baseball.team.attendance, club.student.advisor,
                                                                                                                                                Text2SQL
                                                           riding_club.club.start_year, university_baskteball.university.enrollment,
           club(name, id, location, description),                                 club.clubdesc,
           member_of_club(club id, student id),
                                                                student_assesment.student_course_attendance.student_id,
                    student(id, age)
                                                                          behavior_monitoring.students.student_id




Figure 1: Illustration of how CRUSH works. We prefix a decomposition prompt with in-context examples to the
question x and submit to an LLM. The response has a hallucinated schema K(x) with ‘query elements’ k. The real
schema D has ‘documents’ d, which may be connected to each other via same-table-as and primary-foreign-key
relations ed,d′ . The queries from the hallucinated schema are used to get candidate real schema elements C(x).
Similarities cos(k, d) lead to sk,d scores. B is the budget size of R(x), the relevant real schema subset to be
returned by the optimizer. R(x) is used by the downtream Text-to-SQL system.

(1) The size of D is significantly larger than can                                            erly to gold schema D, containing such schema
be fitted in a prompt to a LLM. (2) LLM-as-a-ser-                                             elements as Age, Club description, and Club
vice usually charges usage fees in proportion to                                              members, etc., we need to perform multiple types
the number of tokens exchanged with the client.                                               of lexical and syntactic reasoning on the question
(3) The performance of even in-house (L)LMs or                                                and schema:
other Text-to-SQL systems degrade when extra-                                                 • extract segments like older than 18 and Bootup
neous schema elements are presented as possible                                                 Baltimore Club,
candidates for inclusion in the SQL query. In this                                            • generalize the first segment to a likely schema
paper we focus on the task of efficiently retrieving                                            element Age, and,
R(x) from D, while maximizing the recall of gold                                              • for the second segment, instead of attempting
schema elements in R(q(x)).                                                                     to match strings like Bootup Baltimore verba-
   We assume that the schema D is indexed in a                                                  tim, match to a schema element called Club
pre-processing step. Each table t(c1 , . . .) in the                                            description.
database D is exploded into the form t.c for each                                                To bridge such large lexical gap between the
column, where ‘.’ is a separator character. Each col-                                         tokens of x and the gold schema R(q(x)), we de-
umn now acts as a ‘document’ d in an information                                              signed a two-phase approach. In the first phase,
retrieval system, except that we will retrieve sets                                           we transform x into an intermediate form K(x)
of documents. Each document is sent into a pre-                                               comprising of multiple generalized segments lever-
trained transformer, SGPT (Muennighoff, 2022),                                                aging an LLM. In the second phase, we use K(x)
or the LLM service to get an embedding d.                                                     to retrieve from the DB schema D suitable schema
                                                                                              element subset R(x), by approximately optimizing
3   The CRUSH4SQL Approach                                                                    a combinatorial objective that collectively maxi-
Successfully matching a user question x to a rel-                                             mizes coverage of all elements of K(x). We de-
evant schema R(q(x)) could be quite non-trivial,                                              scribe these two phases next.
since the schema element names or descriptions
                                                                                              3.1           LLM-based Query Transformation
are often not directly mentioned in the question.
For example, consider the question x = Count the                                              Our goal here is to infer from the question text x,
number of members in the Bootup Baltimore Club                                                a set K(x) of intermediate search strings, which,
older than 18. In order to match this question prop-                                          when used to probe a suitable index over the client’s
DB schema, will retrieve R(x). After unsuccessful           2: apply a pretrained transformer,
attempts with query decomposition and token-level               SGPT (Muennighoff, 2022)
retrieval methods, we proposed to harness an LLM             3: get per-token contextual embedding vectors
to aid with this task.                                       4: average-pool per-token embeddings into k
   Initially, we attempted to use the LLM to extract       (Through experiments, we will show that using the
variable name mentions or perform conventional             form “x t.c” improves recall, compared to not pre-
query decomposition like in (Pereira et al., 2022).        fixing x.) At this stage, K(x) has been converted
While these showed promise, we obtained much               into a bag of vectors {k}. We perform a nearest
better results when we took a leap and harnessed           neighbor search on D using each key vector k, and
the power of an LLM to directly hallucinate a DB           retain some number of top matches per probe k
schema that could be used to answer the question x.        based on cosine similarity of their embeddings.
   We use state-of-the-art LLMs with few-shot              This gives us the candidate set C(x) of schema
prompting to hallucinate such a schema. We em-             elements from D. See Figure 1.
ploy GPT-3 (text-davinci-003) with a fixed prompt
comprising of six in-context examples as shown             Cosine baseline: A baseline method may simply
in the first half of Table 1 for one of our datasets.      return C(x). However, C(x) thus collected was ob-
We create the desired output K(x) corresponding            served to be biased toward generic, uninformative
to each x in the prompt guided by the gold schema          schema names such as Name and Identifier that
R(q(x)) in the SQL corresponding to x. In the              appear across many tables. This hurts coverage.
second half of Table 1 we show examples of a few           Therefore, we design a more careful optimization
hallucinated schema from the LLM in response               around C(x), described next.
to the prompt. In each of the four examples, we            3.2.2   Retrieval objective
see that the LLM has produced very reasonable
                                                           We extract from the candidate set C(x) a manage-
schemas applying the right level of generalization
                                                           able subset R(x) with size |R(x)| ≤ B for some
to constants and implicitly segmenting the query
                                                           size budget B, that provides coverage to all parts
across multiple tables in the hallucinated schema.
                                                           of K, and also to reward connectivity in the schema
The same trend holds for the significantly more
                                                           graph on the retrieved subset. Recall that a large
challenging examples from the SocialDB dataset
                                                           budget not only results in a higher expense to use
as seen in Table 11, and is also observed in the
                                                           an LLM-as-a-service, but may also provide a more
BirdUnion dataset as shown in Table 12.
                                                           challenging generation task for the downstream
   We experimented with a few other prompt types,
                                                           Text-to-SQL module.
and we will present a comparison in Section 5.4 of
our empirical evaluation.                                  Entropy-guided similarity: Instead of just co-
                                                           sine as the distance between a k ∈ K and d ∈ D,
3.2   Collective Retrieval                                 we refine the similarity to score match of rarer
In this stage our goal is to retrieve a subset R(x)        columns higher. Consider some k ∈ K(x) that
from D so that collectively R(x) is closest to the         has good matches with many schema elements
halluncinated schema K in the context of x. First,         d ∈ C(x). In information retrieval, this is anal-
we retrieve a candidate set C(x) using K as probes         ogous to a query word with low inverse document
on the indexed embeddings in D, and then we col-           frequency (IDF) (Manning et al., 2008), and its ef-
lectively match C(x) to K(x).                              fect on scores should be damped down. In the deep
                                                           retrieval regime, we use a notion of entropy to act
3.2.1 Retrieving candidate set C(x)
                                                           as a surrogate for IDF. Specifically, let cos(k, d)
K(x) consists of a set of hallucinated tables with         be the cosine score between k and d. Fix k and
their hallucinated columns, each of the form               consider the multinomial probability distribution
t(c1 , . . .). These are written out as a set of “t.c1 ”     (
                                                                      1
                                                                                                        )
column names prefixed with table names. Hence-                        2 (1 + cos(k, d))
                                                               P           1              ′
                                                                                              : d ∈ C(x) (1)
forth, we regard K(x) as a set of such hallucinated               d′ ∈C(x) 2 (1 + cos(k, d ))
texts {k}. Each k ∈ K(x) is converted into an              in the multinomial simplex ∆|C(x)−1| . This multi-
embedding vector k for retrieving ‘real’ schema            nomial distribution has an entropy, which we will
elements, via the following steps:                         denote by H(k). If H(k) is large, that means k
  1: form concatenation “x t.c”                            has no sharp preference for any schema element
in C(x), so its impact on the perceived similar-         neighbors in a dense embedding space. First a lan-
ity cos(k, d) should be dialed down, inspired by         guage model (LM) M like SGPT (Muennighoff,
TFIDF vector space model from information re-            2022) or OpenAI’s Similarity and Search Em-
trieval. We achieve this effect via the score            beddings API (model text-embedding-ada-002)
           1                                             converts each string S(d) into a fixed-length em-
    sk,d = (1 + cos(k, d)) σ(H̄ − H(k)), (2)
           2                                             bedding vector which we denote d = M (S(d)).
where σ(·) is the standard sigmoid shifted by the        Given a question x, we obtain the embedding x of
average entropy H̄ defined as the average H(k)           x, i.e., x = M (x), and then retrieve the K nearest
over all k ∈ K.                                          neighbors of x in D as R(x) = K-NN(x, {d : d ∈
Coverage score: We will assume that the hal-             D}). This method has the limitation that the top-K
lucinated schema elements are all informative, so        retrieved elements may be skewed towards captur-
we would like to ‘cover’ all of them using R(x).         ing similarity with only a subset of the gold schema
We score coverage of a k by R(x) using a soft            R(q(x)). The RESDSQL (Li et al., 2023a) Text-to-
maximization function defined Xas                        SQL system, too, selects the most relevant schema
   smx(skd : d ∈ R(x)) = log       exp(skd ) (3)         items for the encoder, using a cross-encoder (based
                                 skd                     on RoBERTa) between the question and the whole
The first part of our collective objective is            schema. Although the early-interaction encoder
                   X
  O1 (R(x)) =            smx(skd : d ∈ R(x))      (4)    may implicitly align question tokens to schema to-
                 k∈K(x)                                  kens, there is no apparent mechanism to ensure
Connections between ‘documents’: Schema el-              phrase discovery and (LLM knowledge mediated)
ements are not isolated, but related to each other       measurement of coverage of question phrase with
using the rich structure of the schema graph (Wang       schema element descriptions.
et al., 2020, Figure 2). For example, two columns        LLMs for ranking: Sun et al. (2023) use an
may belong to the same relation, or they may be-         LLM for relevance ranking in information retrieval.
long to different tables connected by a foreign          They show that a properly instructed LLM can beat
key-primary key link. A scalar connectivity score        supervised learning-to-rank approaches. No query
e(d, d′ ) ≥ 0 characterizes the strength of such a       decomposition of multi-hop reasoning is involved.
connection between d, d′ ∈ C(x). In our experi-          Other uses of LLMs in scoring and ranking items
ments we choose e(d, d′ ) to be a non-zero constant      are in recommender systems (Gao et al., 2023; Hou
γ for all column pairs that are part of the same table   et al., 2023): turning user profiles and interaction
or connected by a foreign key. We should choose          history into (recency focused) prompts, encoding
R(x) to also maximize                                    candidates and their attributes into LLM inputs,
                 X
  O2 (R(x)) =        smx(e(d, d′ ) : d′ ∈ R(x)) (5)      and asking the LLM to rank the candidates. No-
              d∈R(x)                                     tably, LLMs struggle to rank items as the size of
The function smx is chosen instead of directly           the candidate set grows from 5 to 50.
summing e(d, d′ ) for all pairs in R(x) to prevent       LLMs for question decompostion and retrieval:
quadratically growing rewards for large subgraphs.       Decomposing complex questions has been of inter-
Overall objective: Combining the two desider-            est for some years now (Wolfson et al., 2020). In
ata, we get our overall objective as                     the context of LLMs, Pereira et al. (2022) propose
                                                         a question answering system where supporting evi-
                                    
    R(x) = argmax O1 (R) + ♣ O2 (R) , (6)
             R⊆C(x)                                      dence to answer a question can be spread over mul-
              |R|=B                                      tiple documents. Similar to us, they use an LLM
with a balancing hyperparameter ♣. It is possible to     to decompose the question using five in-context
express the above optimization as a mixed integer        examples. The subquestions are used to retrieve
linear program. In practice, we find it expeditious      passages. A more general architecture is proposed
to use a simple greedy heuristic. Also, we fix ♣ =       by Khattab et al. (2022). None of these methods use
1 in all experiments.                                    the notion of a hallucinated schema. They match
                                                         subquestions to passages, not structured schema
4   Related work
                                                         elements. They entrust the final collective answer
Dense Passage Retrieval (DPR): A default                 extraction to an opaque LM. In contrast, we have
method of identifying R(x) is based on nearest           an interpretable collective schema selection step.
    #    LLM prompt: Hallucinate a minimal schema of a relational database that can be used to answer the natural language
         question. Here are some examples:
    x    Count the number of members in the Bootup Baltimore Club older than 18.
    K    Club(Name, id, description, location), member_of_club(club id, student id), Student(id, age)
    x    What are the names of all stations with a latitude smaller than 37.5?
    K    Station(Name, Latitude)
    x    Show the season, the player, and the name of the team that players belong to.
    K    Match_season(season, team, player), Team(name, team identifier)
    x    Find the first name and age of the students who are playing both Football and Lacrosse.
    K    SportsInfo(sportname, student id), Student(age, first name, student id)
    x    What are the names of tourist attractions reachable by bus or is at address 254 Ottilie Junction?
    K    Locations(address, location id), Tourist_attractions(how to get there, location id, name)
    x    Give the name of the highest paid instructor.
    K    Instructor(Name, Salary)
                                         Hallucinated K generated by LLM given input x
    x    What are the names of properties that are either houses or apartments with more than 1 room?
    K    Property(name, type, number of rooms)
    x    Which employee received the most awards in evaluations? Give me the employee name.
    K    Employee(name, employee id), Evaluations(employee id, awards)
    x    What is the document name and template id with description with the letter ’w’ in it?
    K    Document(name, description, template id)
    x    What semester ids had both Masters and Bachelors students enrolled?
    K    Semester(id, start date, end date), Enrollment(semester id, student id, degree), Student(id, name)
Table 1: Examples of in-context training examples given to the LLM to prompt it to hallucinate a minimal schema
of a database that can be used to answer the given question.

5       Experiments                                             question in the test set, since the gold SQL is
                                                                available, we have access to the gold retrieval set
In this section we compare CRUSH with existing
                                                                R(q(x)) ⊂ D. We measure recall only over col-
methods for schema subsetting. We also present a
                                                                umn names, since if a column name is selected in
detailed ablation on the various design options for
                                                                R(x), the table name is always implicitly selected.
CRUSH.
                                                                BirdUnion: Following the same approach as
5.1      Datasets                                               with SpiderUnion, we created BirdUnion from
We test on the following two benchmarks that                    BIRD (Li et al., 2023b), a relatively new cross-
we designed, because of the absence of any pre-                 domain dataset, with 95 large databases and a total
existing large-schema benchmark.                                size of 33.4 GB. It covers more than 37 profes-
SpiderUnion: This is a semi-synthetic bench-                    sional domains, such as blockchain, hockey, health-
mark derived from SPIDER (Yu et al., 2018), a pop-              care, education, etc. To simulate a larger schema,
ular Text-to-SQL benchmark, where each question                 we combined 11 schemas in the development set
x corresponds to one of the 166 database schemas.               (where each schema covers approximately 6.82 ta-
These schemas cover various, somewhat overlap-                  bles and 10.64 columns), prefixing each table name
ping topics such as Singers, Concert, Orchestra,                with its corresponding database name. The unified
Dog Kennels, Pets, and so forth. Each schema is                 schema comprises 798 columns distributed across
compact, averaging approximately 5.3 tables and                 75 tables, constituting D. We evaluate the model
28 columns. To simulate a larger schema, we com-                using 1534 questions sourced from BIRD dev-set.
bine these 166 schemas, prefixing each table name               We adopt the same evaluation metric as with Spi-
with its corresponding database name. The uni-                  derUnion.
fied schema comprises 4,502 columns distributed                 SocialDB: We created this benchmark from a
across 876 tables, forming the D. We evaluate                   real-life data warehouse, which collates statistics
the model using 658 questions sourced from the                  on various social, economic, and health indicators
SPIDER development set after excluding questions                from a large country, featuring diverse geographical
where the gold SQL contains a ‘⋆’. Unlike in SPI-               and temporal granularities. The complete database
DER, the question x is not associated with one of               schema is publicly accessible, though we withhold
these 166 DB ids. Instead, the system has to find               the URL during the anonymity period. The ware-
the correct schema subset.                                      house holds approximately 1046 tables and a total
   Our evaluation metric, given a retrieved set                 of 18,685 columns. Each table and column carries
R(x), is recall, defined as |R(q(x))∩R(x)|
                               |R(q(x))|   . For each           descriptive names. From administrators of the Web-
       Data set       Method                                                Budget−→
                                              r@3     r@5          r @ 10   r @ 20 r @ 30      r @ 50    r @ 100
       SpiderUnion    Single DPR (SGPT)       0.50    0.61           0.76     0.86   0.89        0.92      0.95
                      Single DPR (OpenAI)     0.55    0.64           0.77     0.86   0.90        0.93      0.96
                      Token-level (ColBERT)   0.49    0.59           0.72     0.84   0.88        0.92      0.95
                      CRUSH (ours)            0.59    0.72           0.83     0.90   0.92        0.94      0.97
       SocialDB       Single DPR (SGPT)       0.35    0.40           0.45     0.52   0.58        0.67      0.73
                      Single DPR (OpenAI)     0.39    0.44           0.49     0.56   0.60        0.67      0.76
                      Token-level (ColBERT)   0.36    0.36           0.44     0.51   0.55        0.57      0.64
                      CRUSH (ours)            0.40    0.52           0.58     0.67   0.69        0.71      0.75
       BirdUnion      Single DPR (OpenAI)     0.33    0.43           0.56     0.66   0.72         0.8      0.93
                      CRUSH (ours)            0.39    0.54           0.71     0.82   0.88        0.92      0.97
Table 2: Comparison of recall for various column ranking methods on the test sets of SpiderUnion, SocialDB, and
BirdUnion datasets. We observe a significant boost in the recall by CRUSH of the gold schema at all budget levels.

 Data set         Method                                                    Budget−→
                                     3               5           10             20        30          50        100
 SpiderUnion Single DPR (OpenAI) 0.29/0.33       0.35/0.41    0.45/0.53      0.48/0.57 0.48/0.59   0.48/0.59 0.51/0.62
             CRUSH (ours)        0.35/0.39       0.46/0.53    0.52/0.60      0.53/0.64 0.54/0.64   0.52/0.63 0.52/0.62
 BirdUnion   Single DPR(OpenAI) 0.03/0.07        0.05/0.10    0.07/0.13      0.09/0.15 0.09/0.16   0.10/0.18     -/-
             CRUSH (ours)        0.04/0.07       0.07/0.11    0.09/0.15      0.11/0.19 0.11/0.19   0.12/0.21     -/-
Table 3: Exact Match (EM) / Execution Match (EX) accuracy when RESDSQL is used to generate SQL on schema
retrieved at various budgets from CRUSH and Single DPR (OpenAI). The higher recall of CRUSH’s retrievals lead
to more accurate SQLs. Very large budget worsens SQL accuracy.

site, we obtained 77 questions along with the gold             SocialDB.
tables, which contain the answers. Some examples
of questions and schema names can be found in                5.3     Overall Comparison
Table 11. We could not obtain gold column names              In Table 2 we present recall for different budgets
on this dataset, and thus our evaluation metric is           on the size of the retrieved set R(x) on the four
table recall measured as |Tables(q(x))∩Tables(R(x))|
                                 |Tables(q(x))|      .       different methods on both the SpiderUnion and
                                                             SocialDB datasets. Key observations:
5.2   Methods Compared
                                                             • We see a significant boost in the recall by
Single DPR (SGPT): This is the popular Dense                   CRUSH, particularly at low to medium budget
  Passage Retrieval (DPR) baseline where we use                levels. For example, on SpiderUnion at a budget
  the SGPT LM (Muennighoff, 2022) to embed                     of ten columns, we recall 83% of gold columns
  x into a single embedding vector x and retrieve              whereas the best existing method only gets up to
  from D based on cosine similarity with a d ∈ D.              77%. On the BirdUnion dataset, we recall 76%
Single DPR (OpenAI): As above, except we use                   with CRUSH, while the best alternative method
  OpenAI’s Similarity and Search Embeddings                    reaches only 56%. On the more challenging
  API (text-embedding-ada-002) as the LM.                      SocialDB dataset we recall 58% of gold tables
Token-level Embedding (ColBERT): Instead of                    whereas the best alternative method gets 49%.
  searching with a single embedding we perform               • Token-level methods are worse than even Single
  token-decomposed retrieval for finer-grained in-             DPR-based methods.
  teraction (Khattab and Zaharia, 2020).                     • Embedding of OpenAI is slightly better than than
CRUSH: Our proposed method, where we use                       of SGPT.
  OpenAI’s DaVinci to get hallucinated schema                In Table 10 we present anecdote that illustrates
  with prompts in Table 1 for SpiderUnion and Ta-            how CRUSH is able to more effectively cover the
  ble 11 for SocialDB. Embeddings are obtained               gold schema, compared to Single DPR. Single DPR
  using SGPT, because we need contextual em-                 gets swamped by matches to the student_id column
  beddings for tokens in x (not supported in Ope-            across many diverse tables, whereas CRUSH is
  nAI’s embedding API) to build embeddings for               able to cover all gold columns.
  k ∈ K. The default candidate set size is lim-
  ited to 100, with edge scores assigned a default           Impact of improved recall on Text-to-SQL gen-
  value of e(d, d′ ) = 0.01 for all edges in both            eration accuracy: We use the state-of-art RES-
  SpiderUnion and BirdUnion, while it is zero for            DSQL (Li et al., 2023a) model for generating the
 Example      Question
    x         Count the number of members in club Bootup Baltimore older than 18.
              Variables: Age, Club
              Relations: Age of club members, Name of the club
       x      What are the names of all stations with a latitude smaller than 37.5?
              Variables: Latitude, Station
              Relations: Latitude of the station, Name of the station
       x      Show the season, the player, and the name of the team that players belong to.
              Variables: Match, Season, Player
              Relations: Name of the team the player belongs to, Season(s) played by player, Name of the player
       x      Find the first name and age of the students who are playing both Football and Lacrosse.
              Variables: Student, Age, Game, Football
              Relations: Sports played by student, Age of student, Name of student
Table 4: Two alternative forms of transforming x into segments. Contrast these with the hallucinated schema in
Table 1. Only top-4 shown due to lack of space.

SQL using the schema subset selected by various                vated by the techniques in the question decompo-
systems. Following standard practice, we use Exact             sition literature. In Table 4 we present two such
Match (EM) and Execution Match (EX) accuracy                   alternatives. (1) Variables: that seeks to identify
to evaluate the quality of the generated SQL. As               key isolated variables mentioned in x, and (2) Rela-
seen in Table 3, the improved recall of schema                 tions: that relates the variables to a subject, roughly
subsetting translates to improved accuracy of Text-            analogous to a table name. We present a compari-
to-SQL generation. However, beyond a budget of                 son of different prompt types in Table 5. Observe
30, we see a drop in the accuracy of the generated             that the schema-based prompts of CRUSH are con-
SQL, presumably because the Text-to-SQL method                 sistently better than both the earlier prompts.
gets distracted by the irrelevant schema in the input.            In CRUSH, we used six examples of hallucinated
For the BirdUnion dataset, the RESDSQL system                  schema in the prompt for in-context learning. We
could not handle the larger schema at budget 100,              then explored the impact of varying this number of
but we expect a similar trend.                                 examples. The results of this exploration, including
      Prompt                 Budget                            the scenario with no in-context examples (zero-
      type      r @ 3 r @ 5 r @ 10 r @ 20 r @ 30               shot), are shown in Table 6.
      Variables 0.43 0.56     0.73   0.84   0.89
      Relations 0.57 0.66     0.80   0.89   0.92                  We observe that, even with as few as two exam-
      CRUSH      0.57 0.71    0.83   0.90   0.92               ples or without any examples, CRUSH outperforms
Table 5: Effect of prompt types. Compared to the               the baseline, demonstrating its inherent strength.
CRUSH prompt that ask for hallucinating a schema,              This is particularly evident in the SpiderUnion
the earlier two prompts, motivated by traditional ques-        dataset, which consists of simpler schema elements,
tion decomposition viewpoint, are much worse.                  where the zero-shot scenario with CRUSH clearly
 Dataset                          Budget
                                                               shows improved performance. However, when
                     r @ 3 r @ 5 r @ 10 r @ 20 r @ 30          it comes to the more complex SocialDBdataset,
                     SpiderUnion                               CRUSH presents a competitive zero-shot perfor-
 Single DPR (OpenAI) 0.55 0.64 0.77       0.86   0.90          mance when compared to the Single DPR baseline.
 CRUSH (0 shots)      0.58 0.72 0.84      0.90   0.92
 CRUSH (2 shots)      0.52 0.67 0.81      0.88   0.90
                                                               It’s noticeable, though, that the performance signif-
 CRUSH (4 shots)      0.58 0.70 0.82      0.89   0.92          icantly increases with the inclusion of a few-shot
 CRUSH (6 shots)      0.59 0.72 0.83      0.90   0.92          learning examples. This suggests that for more
                       SocialDB                                complex datasets like SocialDB, the additional con-
 Single DPR(OpenAI) 0.39 0.44 0.49        0.56   0.60
 CRUSH (0 shots)      0.33 0.43 0.52      0.65   0.68
                                                               text provided by few-shot examples can signifi-
 CRUSH (6 shots)      0.40 0.52 0.58      0.67   0.69          cantly boost the performance of CRUSH.
Table 6: Effect of varying the number of prompts, in-             In Table 7, we present the impact of two prompt
cluding zero-shot, on recall for SpiderUnion and So-           variations, ’Shuffling’ and ’Different’, on the Spi-
cialDB.                                                        derUnion dataset. For ’Shuffling’, the low standard
                                                               deviation in Recall, and EM/EX metrics shows that
                                                               changing the order of prompts doesn’t significantly
5.4     Robustness Across Prompt Variations
                                                               affect performance. In the ’Different’ variation,
Before we arrived at the schema hallucination ap-              despite changing the set of in-context examples,
proach, we experimented with other prompts moti-               the performance remains stable, as indicated by
                                                                   Budget
        Prompt Variation    Metric         3           5             10             20             30
                                                 SpiderUnion
                            Recall    0.58 ± 0.01 0.70 ± 0.01    0.82 ± 0.00   0.89 ± 0.00    0.92 ± 0.01
        Shuffling           EM        0.33 ± 0.02 0.45 ± 0.00    0.51 ± 0.01   0.51 ± 0.01    0.51 ± 0.02
                            EX        0.38 ± 0.01 0.52 ± 0.00    0.60 ± 0.01   0.61 ± 0.02    0.60 ± 0.02
                            Recall    0.60 ± 0.02 0.70 ± 0.01    0.80 ± 0.01   0.90 ± 0.01    0.90 ± 0.01
        Different           EM        0.34 ± 0.01 0.46 ± 0.02    0.52 ± 0.01   0.52 ± 0.02    0.51 ± 0.02
                            EX        0.38 ± 0.01 0.53 ± 0.01    0.60 ± 0.01   0.62 ± 0.02    0.61 ± 0.02
                                                  SocialDB
        Shuffling           Recall    0.37 ± 0.03 0.47 ± 0.03    0.56 ± 0.04   0.65 ± 0.02    0.69 ± 0.02
Table 7: Evaluation of Recall, EM/EX metrics for SpiderUnion, and Recall for SocialDB under varied CRUSH
prompt conditions: Shuffling and alternative in-context example selection.

the low standard deviation across Recall, EM/EX                                                 Budget
                                                                                   r @ 3 r @ 5 r @ 10 r @ 20 r @ 30
metrics. The table also includes Recall results for       CRUSH                     0.59 0.72 0.83      0.90   0.92
the SocialDBdataset when applying the ’Shuffling’         − x-contextual embedding 0.53 0.66 0.77       0.86   0.90
                                                          − Entropy                 0.54 0.67 0.81      0.89   0.91
prompt variation. This offers additional evidence         − Edge scores             0.57 0.71 0.83      0.90   0.92
of the model’s consistent performance under differ-       − Coverage                0.54 0.67 0.81      0.89   0.91
ent conditions. In Table 8, we explore the LLM’s         Table 9: Ablation on design choices of CRUSH on the
schema generation under different temperature set-       SpiderUnion dataset. Each row after the first, provides
tings, finding minimal impact on the results.            CRUSH with one of the key design elements of CRUSH
                                                         removed.
5.5   Ablation on Collective Retriever
                                                             lected items are not over-represented by matches
CRUSH includes a number of careful design                    to a few k ∈ K.
choices. In Table 9 we show the impact of each
design choice.                                           6      Conclusion
• During retrieval, we obtain the embeddings of a        While LLMs incorporate vast world knowledge
  k ∈ K jointly with x. In contrast, if we indepen-      and corpus statistics, they may be unfamiliar with
  dently embed k, the recall drops significantly.        (possibly private) client DB schemas, which can
• After retrieval, the overall objective of collec-      be very large, rendering impractical or expensive
  tive selection (Eq 6) incorporates three key ideas:    any attempt to upload the full schema in-context
  entropy guided similarity, edge scores, and cov-       along with questions for Text-to-SQL applications.
  erage of hallucinated schema elements. We study        Remarkably, we find a workable middle ground by
  the impact of each. We remove the entropy dis-         allowing the LLM to hallucinate a schema from the
  counting in Eqn. (2), and observe a drop in recall     question and limited in-context examples with no
  at low budget levels. When we remove the edge          reference to the client schema. Then we formulate
  scores, we also see a mild drop.                       a novel collective optimization to map the hallu-
• To study the impact of coverage, we replace the        cinated schema to real DB schema elements. The
  soft-max function smx() with a simple summa-           resulting real schema subset that is retrieved has a
  tion so that for each selected d ∈ D, the reward is    small size, yet high recall of the fold subset in our
  just the sum of similarity to each k ∈ K. We find      experiments involving two new datasets that we
  that the recall suffers. A coverage encouraging        also contribute. This schema subset can be readily
  objective is important to make sure that the se-       uploaded to (L)LM-based Text-to-SQL methods.
                                   Budget                The reduced space of client DB schema elements
                      r @ 3 r @ 5 r @ 10 r @ 20 r @ 30   also improves the accuracy of generated SQL for
                       SpiderUnion                       state-of-the-art Text-to-SQL implementations.
 Recall at temp = 0    0.59 0.72 0.83      0.90   0.92
 Recall at temp = 0.5 0.58 0.70 0.82       0.89   0.92
 Recall at temp = 1    0.58 0.69 0.82      0.89   0.91
                         SocialDB
 Recall at temp = 0    0.40 0.52 0.58      0.69   0.71
 Recall at temp = 0.5 0.41 0.50 0.61       0.67   0.71
 Recall at temp = 1    0.36 0.47 0.56      0.63   0.70
  Table 8: Effect of temperature changes on recall.
7   Limitations                                             International ACM SIGIR Conference on Research
                                                            and Development in Information Retrieval, SIGIR
Removing two limitations in CRUSH may be use-               ’20, page 39–48, New York, NY, USA. Association
ful in future work. First, at present, hallucination        for Computing Machinery.
is almost completely unguided by the client DB            Haoyang Li, Jing Zhang, Cuiping Li, and Hong Chen.
schema. It would be of interest to explore if the           2023a. Resdsql: Decoupling schema linking and
client DB schema can be compressed into a very              skeleton parsing for text-to-sql.
small prompt text to give some limited guidance to
                                                          Jinyang Li, Binyuan Hui, Ge Qu, Binhua Li, Jiaxi Yang,
the LLM schema hallucinator. At present the link             Bowen Li, Bailin Wang, Bowen Qin, Rongyu Cao,
weights e(d, d′ ) between schema elements d, d′ are          Ruiying Geng, Nan Huo, Chenhao Ma, Kevin C. C.
hardwired; it may be useful to extend the learning           Chang, Fei Huang, Reynold Cheng, and Yongbin Li.
optimization to fit these weights.                           2023b. Can llm already serve as a database interface?
                                                             a big bench for large-scale database grounded text-
                                                             to-sqls.
8   Acknowledgement
                                                          Xin-Yi Li, Wei-Jun Lei, and Yu-Bin Yang. 2023c. From
We thank Microsoft for sponsoring access to Azure           easy to hard: Two-stage selector and reader for multi-
OpenAI API via the Accelerate Foundation Models             hop question answering. In ICASSP.
Academic Research Initiative. A special thanks to
Niti Aayog’s NDAP team for letting us use their           Aiwei Liu, Xuming Hu, Lijie Wen, and Philip S. Yu.
                                                            2023. A comprehensive evaluation of chatgpt’s zero-
data schema and sharing their query workload. Ad-           shot text-to-sql capability.
ditionally, we extend our thanks to Mayur Datar
and Vinayak Borkar for stimulating discussions.           Christopher D. Manning, Prabhakar Raghavan, and Hin-
                                                            rich Schütze. 2008. Introduction to Information Re-
We thank IBM’s AI Horizons grant for partly sup-            trieval. Cambridge University Press, Cambridge,
porting this research. Soumen Chakrabarti was               UK.
partly supported by grants from IBM and SERB.
                                                          Niklas Muennighoff. 2022. Sgpt: Gpt sentence
                                                            embeddings for semantic search. arXiv preprint
                                                            arXiv:2202.08904.
References
Yunfan Gao, Tao Sheng, Youlin Xiang, Yun Xiong,           Rodrigo Nogueira, Zhiying Jiang, Ronak Pradeep, and
  Haofen Wang, and Jiawei Zhang. 2023. Chat-rec:            Jimmy Lin. 2020. Document ranking with a pre-
  Towards interactive and explainable llms-augmented        trained sequence-to-sequence model. In Findings
  recommender system.                                       of the Association for Computational Linguistics:
                                                            EMNLP 2020, pages 708–718, Online. Association
Manish Gupta and Michael Bendersky. 2015. Informa-          for Computational Linguistics.
 tion retrieval with verbose queries. In SIGIR, pages
 1121–1124.                                               Jayr Pereira, Robson Fidalgo, Roberto Lotufo, and Ro-
                                                             drigo Nogueira. 2022. Visconde: Multi-document qa
Moshe Hazoom, Vibhor Malik, and Ben Bogin. 2021.            with gpt-3 and neural reranking.
 Text-to-SQL in the wild: A naturally-occurring
 dataset based on stack exchange data. In Proceedings     Nitarshan Rajkumar, Raymond Li, and Dzmitry Bah-
 of the 1st Workshop on Natural Language Processing         danau. 2022. Evaluating the text-to-sql capabilities
 for Programming (NLP4Prog 2021), pages 77–87,              of large language models.
 Online. Association for Computational Linguistics.
                                                          Ori Ram, Yoav Levine, Itay Dalmedigos, Dor Muhlgay,
Yupeng Hou, Junjie Zhang, Zihan Lin, Hongyu Lu,             Amnon Shashua, Kevin Leyton-Brown, and Yoav
  Ruobing Xie, Julian McAuley, and Wayne Xin Zhao.          Shoham. 2023. In-context retrieval-augmented lan-
  2023. Large language models are zero-shot rankers         guage models.
  for recommender systems.
                                                          Torsten Scholak, Nathan Schucher, and Dzmitry Bah-
Omar Khattab, Keshav Santhanam, Xiang Lisa                  danau. 2021. Picard - parsing incrementally for
 Li, David Hall, Percy Liang, Christopher Potts,            constrained auto-regressive decoding from language
 and Matei Zaharia. 2022. Demonstrate-search-               models. In Proceedings of the 2021 Conference on
 predict: Composing retrieval and language mod-             Empirical Methods in Natural Language Processing.
 els for knowledge-intensive NLP. arXiv preprint            Association for Computational Linguistics.
 arXiv:2212.14024.
                                                          Weijia Shi, Sewon Min, Michihiro Yasunaga, Minjoon
Omar Khattab and Matei Zaharia. 2020. Colbert: Effi-        Seo, Rich James, Mike Lewis, Luke Zettlemoyer, and
 cient and effective passage search via contextualized     Wen tau Yih. 2023. Replug: Retrieval-augmented
 late interaction over bert. In Proceedings of the 43rd     black-box language models.
Weiwei Sun, Lingyong Yan, Xinyu Ma, Pengjie Ren,           Xiannian Hu, Xinyu Zhang, Zhao Cao, Xuanjing
 Dawei Yin, and Zhaochun Ren. 2023. Is chatgpt             Huang, and Xipeng Qiu. 2022. Rethinking label
 good at search? investigating large language models       smoothing on multi-hop question answering. arXiv
 as re-ranking agent.                                      preprint arXiv:2212.09512.
Bailin Wang, Richard Shin, Xiaodong Liu, Oleksandr       Tao Yu, Rui Zhang, Kai Yang, Michihiro Yasunaga,
  Polozov, and Matthew Richardson. 2020. Rat-sql:          Dongxu Wang, Zifan Li, James Ma, Irene Li, Qingn-
  Relation-aware schema encoding and linking for text-     ing Yao, Shanelle Roman, et al. 2018. Spider: A
  to-sql parsers. In Proceedings of the 58th Annual        large-scale human-labeled dataset for complex and
  Meeting of the Association for Computational Lin-        cross-domain semantic parsing and text-to-sql task.
  guistics, pages 7567–7578.                               In Proceedings of the 2018 Conference on Empiri-
                                                           cal Methods in Natural Language Processing, pages
Tomer Wolfson, Mor Geva, Ankit Gupta, Matt Gard-           3911–3921.
  ner, Yoav Goldberg, Daniel Deutch, and Jonathan
  Berant. 2020. Break it down: A question understand-    Victor Zhong, Caiming Xiong, and Richard Socher.
  ing benchmark. Transactions of the Association for       2017. Seq2sql: Generating structured queries
  Computational Linguistics.                               from natural language using reinforcement learning.
                                                           CoRR, abs/1709.00103.
Zhangyue Yin, Yuxin Wang, Yiguang Wu, Hang Yan,
    CRUSH4SQL: Collective Retrieval Using Schema Hallucination For
                             Text2SQL
                            (Appendix)
A   Anecdotes
In Table 10 we show examples of schema retrieved by baseline single embedding method and CRUSH.
Observe how retrieved set from single embedding is biased towards matching one of the columns of the
hallucinated schema.

B   Prompts for SocialDB and BirdUnion dataset
In Table 11, and Table 12 we show the six few-shot examples used in prompts for schema hallucination
for SocialDBand BirdUnion dataset, respectively. The bottom half of the table shows four hallucinated
schema obtained from the LLM.
          x        What are the ids of students who both have friends and are liked?
       R(q(x))     network.friend.student_id, network.likes.liked_id
        R(x)       Single Embedding (OpenAI)
                   college.student.id,
                   student_assessment.students.student_id,
                   school_player.school.school_id,
                   school_player.school_performance.school_id,
                   student_assessment.student_course_attendance.student_id,
                   student_assessment.candidate_assessments.candidate_id,
                   student_assessment.candidates.candidate_id,
                   voter.student.stuid
                   network_1.likes.student_id,
                   school_player.school.boys_or_girls
        R(x)       CRUSH
                   student_assessment.students.student_id
                   network_1.likes.student_id
                   e_learning.students.student_id
                   network_1.friend.friend_id
                   network_1.friend.student_id
                   network_1.likes.liked_id
                   student_assessment.students.student_details
                   student_assessment.student_course_attendance.student_id
                   student_assessment.student_course_registrations.student_id
                   network_2.personfriend.friend]
                 Table 10: Results from single embedding retrieval with OpenAI Vs CRUSH.
 #    LLM prompt: Hallucinate a minimal schema of a relational database that can be used to answer the natural language
      question. Here are some examples:
 x    What is the correlation between child nourishment and parental education in the state of Madhya Pradesh?
 K    Family_health_survey(child age, child nourishment), Population_census( state, age-group, male literate population,
      female literate population)
 x    Health center per population ratio at the village level or district level from the year 2015?
 K    Health_infrastructure(village, health care facility), Population_census(district, male population, female population)
 x    Distribution of medical professionals by type across regions from 2011 onwards from the state of Kerala.
 K    Health_statistics_statewise(medical professional)
 x    Correlation between road connectivity and Mother Mortality Rate (MMR) during 2011 from the state UK.
 K    Family_health_survey(state, year, maternal mortality), Road_statistics(state, road type)
 x    What is the trend for CPI of goods excluding food and fuel?
 K    Inflation_money_and_credit(year, Categories of Consumer Expenditure)
 x    Correlation between number of bank branches and district growth?
 K    Town_amenities_census(amenities, public works department), bank_details(number of branches, bank type)
                                      Hallucinated K generated by LLM given input x
 x    Which Central Public Sector Enterprise generated most employment in the 10 years?
 K    employment_statistics(enterprise, year, employment), enterprise_details(enterprise, sector)
 x    how awareness among women impact births in caesarean section?
 K    health_statistics_statewise(state, year, caesarean section births), women_awareness_survey(state, year, awareness level)
 x    what is the correlation between socio-economic status and health insurance enrollments?
 K    socio_economic_status(income, education level), health_insurance_enrollment(age, gender, income level)
 x    Trend of Total Export Volume of Select Commodities to Principal Countries based on New commodity classification as
      per 2009-10 over a period of 5 years?
 K    export_data(year, commodity, country, total export volume), commodity_classification(commodity, new commodity
      classification)
Table 11: Examples of in-context training examples (for SocialDB) given to the LLM to prompt it to hallucinate a
minimal schema of a database that can be used to answer the given question.




 #    LLM prompt: Hallucinate a minimal schema of a relational database that can be used to answer the natural language
      question. Here are some examples:
 x    What is the brand of the truck that is used to ship by Zachery Hicks?
 K    truck(truck_id, make), shipment(truck_id, driver_id), driver(driver_id, first_name, last_name)
 x    State the name of the city where Jose Rodriguez works.
 K    employee(locationID, firstname, lastname), location(locationID, locationcity)
 x    Please list all horror films that have a rating of 1.
 K    u2base(movieid, rating), movies2directors(movieid, genre)
 x    List all the names of the books written by Danielle Steel.
 K    book(book_id, title), book_author(book_id, author_id), author(author_id, author_name)
 x    How many female representatives are there in Michigan?
 K    current(bioguide_id, bioguide, gender_bio), current_terms(bioguide, type, state)
 x    How many stars does each of the 3 top users with the most likes in their reviews have?
 K    Tips(user_id, likes), Users(user_id, user_average_stars)
                                        Hallucinated K generated by LLM given input x
 x    Which country had the gas station that sold the most expensive product id No.2 for one unit?
 K    Product(product_id, price), Gas_Station(gas_station_id, country), Sales(gas_station_id, product_id, quantity)
 x    Please list the titles of the posts owned by the user csgillespie?
 K    Posts(post_id, title, user_id), Users(user_id, username)
 x    Which country is the constructor which got 1 point in the race No. 24 from?
 K    race(race_id, constructor_id), points(race_id, constructor_id, points), constructor(constructor_id, country)
 x    What is the administrator’s email address for the school with the highest number of test takers who received SAT scores
      of at least 1500?Provide the name of the school.
 K    Schools(school_id, school_name, administrator_email), Test_takers(school_id, SAT_score)
Table 12: Examples of in-context training examples (for BirdUnion) given to the LLM to prompt it to hallucinate a
minimal schema of a database that can be used to answer the given question.

