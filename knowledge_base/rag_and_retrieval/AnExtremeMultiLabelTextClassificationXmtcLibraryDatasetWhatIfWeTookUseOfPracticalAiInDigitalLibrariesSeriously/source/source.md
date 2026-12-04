# An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously?
Source: https://arxiv.org/abs/2603.10876
Kind: pdf
Fetched: 2026-10-17T05:17:03.674705+00:00
Tool: pdftotext
Research-Target: tags: embedding records and label names in one space, direct label matching vs label transfer from similar records, tail-label results
Topic: rag_and_retrieval

                                         An Extreme Multi-label Text Classification (XMTC) Library Dataset:
                                         What if we took “Use of Practical AI in Digital Libraries” seriously?

                                          Jennifer D’Souza1 , Sameer Sadruddin1 , Maximilian Kähler2 , Andrea Salfinger3 ,
                                             Luca Zaccagna3 , Francesca Incitti3 , Lauro Snidaro3 , Osma Suominen4
                                                           1
                                                               TIB Leibniz Information Centre for Science and Technology, Germany
                                                                              2
                                                                                Deutsche Nationalbibliothek, Germany
                                                                                      3
                                                                                        University of Udine, Italy
                                                                                4
                                                                                  National Library of Finland, Finland
                                                                            {jennifer.dsouza,sameer.sadruddin}@tib.eu
                                                                                              Abstract
                                         Subject indexing is vital for discovery but hard to sustain at scale and across languages. We release a large




arXiv:2603.10876v1 [cs.CL] 11 Mar 2026
                                         bilingual (English/German) corpus of catalog records annotated with the Integrated Authority File (GND), plus a
                                         machine-actionable GND taxonomy. The resource enables ontology-aware multi-label classification, mapping text
                                         to authority terms, and agent-assisted cataloging with reproducible, authority-grounded evaluation. We provide a
                                         brief statistical profile and qualitative error analyses of three systems. We invite the community to assess not only
                                         accuracy but usefulness and transparency, toward authority-anchored AI co-pilots that amplify catalogers’ work.

                                         Keywords: Multilingual subject indexing, Extreme multi-label classification, Benchmark dataset

                                                         1.     Introduction                         operational taxonomy, the dataset enables studies
                                                                                                     of vocabulary grounding, cross-lingual consistency,
                                         Libraries have long relied on expert subject index-         polysemy and variant labels, and reliability under re-
                                         ing to make collections findable, interoperable, and        alistic label sparsity—questions that generic XMTC
                                         durable. Yet the rapidly growing, multilingual vol-         benchmarks only partially surface.
                                         ume of library catalog records increasingly strains
                                                                                                        At a high level, our contribution pairs real catalog
                                         purely manual indexing workflows. At the same
                                                                                                     records with stable links to authoritative subject con-
                                         time, large language models (LLMs) and emerg-
                                                                                                     cepts and packages them for reproducible evalua-
                                         ing agentic pipelines promise support—but they
                                                                                                     tion. This enables ontology-aware multi-label clas-
                                         must be grounded in authoritative vocabularies, au-
                                                                                                     sification, retrieval-augmented mapping from free
                                         ditable, and evaluated in library terms rather than
                                                                                                     text to authority terms, and agent workflows that
                                         by generic text-classification scores. We present a
                                                                                                     combine retrieval, suggestion, and curator feed-
                                         machine-learning-ready resource that directly ad-
                                                                                                     back—evaluated with protocols that reflect cata-
                                         dresses this gap: a bilingual (English/German),
                                                                                                     loging realities (e.g., usefulness and hierarchical
                                         multi-domain corpus of catalog records indexed
                                                                                                     consistency at the top of the record). We outline
                                         with subjects from the German Integrated Author-
                                                                                                     the resource, its construction and splits, and ini-
                                         ity File (Gemeinsame Normdatei, GND), released
                                                                                                     tial analyses and baselines, and we position the
                                         together with a machine-actionable version of the
                                                                                                     paper as a guidebook to the dataset: we sta-
                                         GND subject taxonomy and predefined train/de-
                                                                                                     tistically explore it to surface considerations for
                                         v/test splits. The goal is not merely scale, but struc-
                                                                                                     framing machine-learning solutions, and we con-
                                         tured scale—where every prediction links to a con-
                                                                                                     clude with qualitative error analyses of three sys-
                                         trolled vocabulary that libraries already trust.
                                                                                                     tems developed on our data—inviting the LREC
                                            This resource is designed to help the community
                                                                                                     community to test, compare, and reflect on what
                                         interrogate practical questions that matter for library
                                                                                                     successful, trustworthy AI assistance for subject
                                         science in the LLM era: How should automated sys-
                                                                                                     indexing should look like. This resource is re-
                                         tems align free text to controlled vocabularies while
                                                                                                     leased as TIB-SID (TIB Subject Indexing Dataset),
                                         preserving provenance and authority control? What
                                                                                                     a bilingual (English/German), multi-domain cor-
                                         counts as “useful” assistance—top-k quality at the
                                                                                                     pus of 136k catalog records annotated with GND
                                         point of description, hierarchical coherence, ex-
                                                                                                     subjects, available at https://github.com/
                                         plainable rationales, or cataloger effort saved? How
                                                                                                     sciknoworg/tib-sid (CC BY 4.0 license).
                                         can models cope with long-tail subjects, multilin-
                                         gual variation, and distribution shift across domains          The rest of the paper is structured as follows:
                                         and time? Where do agents best fit in human-in-             section 2 reviews related work, section 3 describes
                                         the-loop workflows (triage, suggestion, validation),        our dataset, and section 4 presents three systems
                                         and how should we measure their impact beyond               trained on it along with a brief qualitative analysis.
                                         batch metrics? By anchoring experiments in an               The article concludes in section 5.
              2.    Related Work                         Répertoire d’autorité-matière encyclopédique et al-
                                                         phabétique unifié (RAMEAU) vocabulary—likewise
Extreme Multi-label Text Classification (XMTC)           expose large SKOS/RDF authority datasets. How-
Datasets. XMTC benchmarks (Bhatia et al., 2016)          ever, these resources typically lack standardized
involve assigning items to very large label spaces       train/test splits and evaluation metrics.
with highly skewed long-tail distributions (Zhang           Comparative Outlook – Our Dataset. Unlike
et al., 2023). Notable examples include Wiki-            prior XMTC benchmarks with flat or user-defined
500K (1.8M Wikipedia entries, 500K categories)           labels and library linked-data releases without ML-
and AmazonCat-13K ( 1.5M product descriptions,           ready splits, our corpus pairs XMTC-scale long tails
13,330 categories). In both, most labels are ex-         with the structured GND taxonomy, bridging large-
tremely rare (e.g., only 2% of Wiki-500K labels          scale text classification and knowledge organiza-
occur more than 100 times; 30% of AmazonCat              tion. It provides a bilingual, ML-ready benchmark
labels appear in fewer than 10 samples) (Yu et al.,      with predefined train/dev/test splits and stable GND
2022; Zhang et al., 2023). Smaller domain-specific       links for ontology-aware modeling, multilingual eval-
corpora such as EurLex-4K (19,000 EU legal doc-          uation, and reproducible comparisons.
uments, 4,000 EuroVoc subjects) show similar
long-tail behavior. These datasets exemplify the            3.      Our Subject Indexing Dataset
statistical challenges of large label spaces but typi-
cally rely on generic or user-defined categories. In     This section introduces our subject indexing
contrast, our dataset represents fine-grained, tech-     dataset, which consists of two parts: the taxonomy
nically specialized subject annotations on library       (subsection 3.1) and the library records (subsec-
records over a wide range of research domains.           tion 3.2) that are subject-indexed using it.
   Biomedical Indexing with Large Taxonomies.
The biomedical domain has pioneered large-scale          3.1.      The Subject Indexing Taxonomy
semantic indexing with corpora such as BioASQ            As our subject indexing taxonomy, we use the
(Tsatsaronis et al., 2015; Krithara et al., 2023b),      GND (Gemeinsame Normdatei / Integrated Author-
which provides millions of PubMed abstracts an-          ity File), a set of integrated authority files created by
notated with Medical Subject Headings (MeSH), a          the German National Library and widely adopted
hierarchical vocabulary of about 30,000 descrip-         by German-speaking libraries to catalog and link
tors (NLM, 2000). Each article is typically assigned     entities such as people, organizations, topics, and
12–13 MeSH terms, framing the task as an XMTC            works. Among these, we specifically rely on the
problem. The multilingual MESINESP corpus ex-            Sachbegriff (subject terms).
tends this approach to Spanish and Portuguese               Readers can obtain the GND Sachbegriff by
using DeCS (Gasco et al., 2021). Together, these         following our how-to guide1 , which explains
benchmarks demonstrate how controlled domain             how to download the latest authorities-gnd-
taxonomies can support large-scale automated             sachbegriff_dnbmarc.mrc.xml.gz file. It is
subject indexing (Krithara et al., 2023a).               encoded in MARC 21—an international metadata
   Library Cataloging and Multilingual Linked            standard using numeric tags (e.g., 021 for identi-
Data. Multilingual subject-indexing datasets are         fier, 550 for related subjects). While highly inter-
only partially addressed in prior work, and openly       operable across library systems, MARC 21 is not
ML-ready benchmarks are scarce. Notable ef-              human-readable, so we converted it into a struc-
forts include the EHRI Multilingual Subject Indexing     tured JSON format2 using our internal schema.
Test Dataset—Holocaust archival descriptions la-         The resulting file contains 207,001 unique sub-
beled with a 900-term vocabulary in 12 languages         jects, each represented as a standardized JSON
(Dermentzi et al., 2025a,b); FAO’s AGRIS (16M+           object with fields mapped from MARC 21, includ-
records, 123 languages) indexed with the multilin-       ing the GND identifier (Code), classification num-
gual AGROVOC thesaurus (Caracciolo et al., 2013;         ber and name, preferred term (Name), variant la-
Panoutsopoulos and Brewster, 2022); and Euro-            bels (Alternate Name), related subjects, and
peana, the pan-European cultural-heritage aggre-         source, with optional entries for Definition and
gator, enriches records with multilingual subject        Source URL. When considering property cover-
links to controlled vocabularies such as the Virtual     age, all records include the core fields, while con-
International Authority File (VIAF), EuroVoc, or the     textual information varies—Alternate Name ap-
Art & Architecture Thesaurus (AAT), available via        pears in about half, Related Subjects in 80%,
data dumps and SPARQL endpoints (Isaac and               and Definition in 27%. This matters because
Haslhofer, 2013; Angjeli et al., 2016). National ini-    richer contextual information within the taxonomy
tiatives—the British Library’s British National Bibli-
ography (BNB) as Linked Open Data (Deliot, 2014)            1
                                                                tib-sid/GND/how-to
and the Bibliothèque nationale de France’s (BnF)            2
                                                                tib-sid/GND/subjects-taxonomy/GND-subjects.json
{                                                         {
 "Code": "gnd:4381803-1",                                  "Code": "gnd:4139622-4",
 "Classification Number": "19.3",                          "Classification Number": "27.7",
 "Classification Name": "Hydrologie, Meereskunde",         "Classification Name": "Allgemeine Therapie",
 "Name": "TOC",                                            "Name": "Naturheilverfahren",
 "Alternate Name": ["Total organic carbon","Gesamter       "Alternate Name": ["Biologische Heilweise","
      Organischer Kohlenstoff","Abwasseranalyse,                Naturheilweise"],
      Kennzahl"],                                          "Related Subjects": ["Erfahrungsheilkunde","
 "Related Subjects": ["Summenparameter"],                       Naturheilkunde"],
 "Source": "B 1986"                                        "Source": "Reallex. Med."
}                                                         }

{                                         {
 "Code": "gnd:4146660-3",                  "Code": "gnd:7576879-3",
 "Classification Number": "21.4",          "Classification Number": "18",
 "Classification Name": "                  "Classification Name": "Natur, Naturwissenschaften allgemein",
      Elementarteilchen, Kern-, Atom       "Name": "Copley-Medaille",
      -, Molekularphysik",                 "Alternate Name": ["Copleymedaille","Copley Medal"],
 "Name": "Brom-75",                        "Related Subjects": ["Naturwissenschaften","Preis,Auszeichnung"],
 "Alternate Name": ["Brom 75"],            "Source": "Wikipedia",
 "Related Subjects": ["Bromisotop"],       "Definition": "Seit 1731 jährlich von der Royal Society in London
 "Source": "Römpp (9.Aufl.)"                    vergeben, benannt nach Godfrey Copley."
}                                         }


                 Figure 1: Four example GND records in our internal JSON representation.


improves subject disambiguation, and thus en-              of dataset construction, the TIB catalog comprised
hances downstream subject indexing performance.            ∼5.7M bibliographic records and continued to grow,
   Figure 1 illustrates four example subject terms         of which an open dump of ∼200,000 records from
from our JSON file: TOC (total organic carbon)             the TIB bibliographic holdings (TIBKAT data) was
in hydrology, Naturheilverfahren (naturopathy) in          periodically released via the TIB open-data portal
medicine, Brom-75 (bromine isotope) in physics,            (listed under “The metadata as a dump” as TIBKAT
and Copley-Medaille (Copley Medal) in the natu-            data and metadata of freely available electronic
ral sciences. Each record captures both the pre-           collections). The dump includes metadata from
ferred term and its variants (e.g., TOC lists “Total       freely available electronic collections and the TIB
organic carbon,” and Naturheilverfahren [naturopa-         AV-Portal (including thumbnails), and is released
thy] lists “Biologische Heilweise” [biological heal-       under CC0 1.0, allowing unrestricted reuse. To ob-
ing method] and “Naturheilweise” [natural heal-            tain a machine-learning-ready dataset from this het-
ing method]) along with related subjects such              erogeneous and partially sparse raw dump, we ap-
as Summenparameter [aggregate parameter] or                plied four preprocessing steps: (i) language identifi-
Naturheilkunde [natural medicine]. The Source              cation using langdetect4 , which detected 48 lan-
field cites the reference from which the term origi-       guages in the raw dump (top five: German 108,637;
nates (e.g., B 1986, Reallex. Med., or Wikipedia),         English 76,735; French 1,741; Indonesian 945;
while some records also include a short explanatory        Spanish 311)5 , followed by retaining only the two
Definition, such as the description of the Cop-            predominant languages, German and English; (ii)
ley Medal as an annual scientific award by the Royal       removal of records without abstracts; (iii) pruning
Society of London. Thus the structured schema              of infrequent and/or unsuitable record types (e.g.,
preserves both lexical and contextual information.         periodicals, chapters); and (iv) removal of records
   We also provide a script3 to export the GND tax-        without GND subject annotations, operationalized
onomy to SKOS (Simple Knowledge Organization               as missing the dcterms:subject tag.
System) format, a W3C standard for representing                Resultingly, the cleaned collection contains
controlled vocabularies in RDF.                            136,569 records, placing it among the largest bilin-
   Next, we introduce our library records dataset          gual, multi-domain XMTC corpora of cataloged li-
annotated based on the GND. While the records              brary records. Binned by decade, the corpus is
appear in German or English, the GND subject               overwhelmingly modern: ∼0.8k (1970s) → 3.2k
terms themselves are predominantly in German,              (1980s) → 8.6k (1990s) → 33.2k (2000s), peaking
with English alternate names occasionally listed.          at 65.8k (2010s) with ∼24.6k so far in the 2020s
                                                           (2024 partial), indicating rapid mid-2010s growth
                                                           and a recent taper.
3.2.     Our Library Records Dataset
                                                              4
Our library-record corpus is derived from the open-             https://pypi.org/project/langdetect/
                                                              5
data collection of the TIB – Leibniz Information                Language tags in the raw dump are frequently miss-
Centre for Science and Technology. At the time             ing or noisy; we therefore used automatic language de-
                                                           tection. Some records remain mixed-language, but this
  3                                                        limited noise reflects real-world metadata and does not
      tib-sid/GND/scripts/convert_to_skos.py               hinder system development.
Type/Split             en             de            Total   by      Tim     Bedford     (dcterms:creator →
Article      1,738 (1.27)      10 (0.01)     1,748 (1.28)
  train      1,103 (0.81)       7 (0.01)     1,110 (0.81)   gnd:171970268), published by Oxford University
  dev          212 (0.16)       2 (0.00)       214 (0.16)   Press (dc:publisher), and linked to subjects
  test         423 (0.31)       1 (0.00)       424 (0.31)   such as Ergodentheorie (dcterms:subject
Book       44,877 (32.86) 55,704 (40.79) 100,581 (73.65)
  train    30,545 (22.37) 35,899 (26.29)   66,444 (48.65)
                                                            → gnd:4015246-7) and Hyperbolische Ge-
  dev        7,143 (5.23)   7,466 (5.47)   14,609 (10.70)   ometrie (gnd:4161041-6). Similarly, the record
  test       7,189 (5.26) 12,339 (9.03)    19,528 (14.30)   dev/Thesis/de/3A011101717.jsonld repre-
Conference   6,032 (4.42)   3,693 (2.70)     9,725 (7.12)   sents a doctoral dissertation by Reinhard O. Greil-
  train      4,237 (3.10)   2,339 (1.71)     6,576 (4.82)
  dev        1,015 (0.74)     484 (0.35)     1,499 (1.10)   ing (dcterms:creator → gnd:1090799454),
  test         780 (0.57)     870 (0.64)     1,650 (1.21)   published by Lang Verlag (dc:publisher) in
Report       2,131 (1.56)   2,509 (1.84)     4,640 (3.40)   Frankfurt am Main (rda:P60163), with subject
  train      1,463 (1.07)   1,653 (1.21)     3,116 (2.28)
  dev          348 (0.25)     372 (0.27)       720 (0.53)
                                                            links to Schwarzschiefer (dcterms:subject
  test         320 (0.23)     484 (0.35)       804 (0.59)   → gnd:4126782-5) and Silur (gnd:4181434-
Thesis       5,764 (4.22) 14,111 (10.33)   19,875 (14.55)   4). This representation supports interoperable
  train      3,985 (2.92)   9,221 (6.75)    13,206 (9.67)
  dev          954 (0.70)   1,953 (1.43)     2,907 (2.13)
                                                            bibliographic and semantic processing across
  test         825 (0.60)   2,937 (2.15)     3,762 (2.75)   linked-data resources.
Total      60,542 (44.34) 76,027 (55.66) 136,569 (100.00)   How are the records cataloged? A team of 17
                                                            subject specialists at the TIB covers a predefined
Table 1: Record counts and relative shares (%) by           set of 28 domains and assigns subject annotations
split, type, and language for the updated dataset.          to records in the TIB national library catalog, ensur-
Blue: type-level shares; Cyan: split-level (Total           ing broad and expert-curated coverage. Domain
column); Gray: totals. Cells ≥ 15% are shaded.              assignment is usually semi-automatic: new records
                                                            often arrive with domain metadata through the na-
                                                            tional library network; otherwise, an in-house AN-
   Table 1 summarizes our released library cata-
                                                            NIF instance is used (Suominen, 2019; Suominen
log dataset by record count and percentage of
                                                            et al., 2023). Records may carry multiple domains
the full collection. It is organized by the five
                                                            (range 1–7; mean 1.5, with 7 as an outlier). The dis-
main types of records cataloged at this library,
                                                            tribution is top-heavy: Social Sciences (∼24k), Eco-
viz. Article (1,748), Book (100,581), Conference
                                                            nomics (∼24k), and Educational Science (∼18k)
(9,725), Report (4,640), and Thesis (19,875). An-
                                                            dominate, alongside solid STEM representation
other level of organization is the language of the
                                                            (e.g., Computer Science ∼13k; Mathematics ∼12k)
records, viz. English (en; 60,542) and German
                                                            and a notable “Other” bucket (∼5k). Specialized
(de; 76,027). To support ML research on subject
                                                            areas form a long tail (e.g., Mining 166; Medical
indexing, we release the dataset with predefined
                                                            Technology 589; Sports Science ∼1.3k; Materials
train/dev/test splits balanced by record type and
                                                            Science ∼1.7k), indicating domain imbalance.
language (90,452 / 19,949 / 26,168 records).
                                                               In practice, libraries index content with con-
   Each library record in our dataset is represented
                                                            trolled vocabularies; in Germany, the GND is used
in json-ld, the JSON serialization of Linked
                                                            for subject cataloging. Subject librarians assign
Data, which encodes bibliographic metadata as
                                                            GND terms from titles, abstracts, and—where avail-
machine-readable triples. Most records include
                                                            able—full text, in a cooperative workflow across
both a title and abstract, providing crucial input
                                                            institutions. This work is done in a cooperative pro-
for machine-learning systems for subject indexing.
                                                            cess in various libraries and in different national
Across record types, abstract lengths average
                                                            library networks. Given sustained growth (≈15k
100–150 tokens; English abstracts are generally
                                                            newly indexed titles/month), this work is substan-
longer than German. Theses are longest in both
                                                            tial; NLP/AI offers clear potential to support it. In
languages (often > 140 tokens), while Reports
                                                            our dataset, records have on average three GND
are shortest (∼90–110). Other core bibliographic
                                                            subjects; the range is 1–39 (the upper extreme is
properties such as creator (dcterms:creator),
                                                            rare). Table 2 illustrates five example records with
contributor (dcterms:contributor), publisher
                                                            their domain and subject annotations.
(dc:publisher), issuing institution and place
of publication (rda:P60163), and date of issue
(dcterms:issued) are expressed as persistent                3.3.   Statistical Analysis of Subject
URIs using standard vocabularies including                         Annotations
Dublin Core, BIBO, and RDA. For each record,
annotated GND subject tags are recorded under               Sourced from an actual public library, this dataset
dcterms:subject, linking to controlled concept              reflects real-world practice and long-term quality
identifiers in the GND authority file. E.g., the record     constraints, shaped by evolving staff and workflows.
dev/Conference/en/3A019447183.jsonld                        Nevertheless, it offers a valuable resource for build-
describes a conference paper authored                       ing reliable AI tools for librarians—tools designed
               Record (title)
                                        Lang Type Domains                        Subjects
                  (Linked)
Chapter 86: Explaining the Comparative en Article Economics                      Experiment;       Wirtschaftswissenschaften;
Statics in Step-Level Public Good Games                                          Wirtschaftsforschung; Methodologie; Experi-
                                                                                 mentelle Wirtschaftsforschung
Das Beil von Wandsbek: Roman; 1938–            de   Book   Literature Studies    Nationalsozialismus
1943
Window on Freedom: Race, Civil Rights,         en   Book  Social Sciences; His- Außenpolitik; Rassendiskriminierung; Men-
and Foreign Affairs, 1945–1988                            tory                  schenrecht; Schwarze
Sicherung des Familieneinflusses in Fami-      de   Conf. Law                   Einfluss; Familienbetrieb; Familie
lienunternehmen: Symposium . . . (6./7. Okt.
2016)
Charge Carrier Recombination and Open          en   Thesis Electrical engineering; Organische Solarzelle;     Reihenschaltung;
Circuit Voltage in Organic Solar Cells: From               Physics                 Mehrschichtsystem; Fluor; Donator (Chemie);
Bilayer Model Systems to Hybrid Multi-                                             Dotierung; Rekombination
junctions

Table 2: Representative examples of multi-domain, multi-subject annotations from the library records
dataset. Only the title metadata are shown for compactness; links point to the full JSON-LD records.


around corpus-level patterns and principled reason-               3.3.2.    Distributional Divergence
ing rather than idiosyncratic particularities. Thus,
in this section, we statistically characterize the sub-           To move beyond overlap, we quantify frequency di-
ject space—quantifying split overlap and long-tail                vergence across splits with KL divergence (Kullback
sparsity, measuring distributional divergence (KL,                and Leibler, 1951), Jensen–Shannon divergence
JSD, and χ2 ), and assessing polysemy—to surface                  (JSD; link), and the Chi-Squared (χ2 ) test (Pearson,
implications for model design and evaluation.                     1900). KL spans 2–5 nats—KL(Train|Dev)=4.34,
                                                                  KL(Train|Test)=4.69 vs.         KL(Dev|Train)=1.99,
                                                                  KL(Test|Train)=1.89—indicating Train covers a
3.3.1.   Overlap and Long-Tail Phenomenon                         broader subject set while Dev/Test are narrower
From the nearly 200,000 subjects in the GND                       reweightings. JSD indicates moderate shifts (0.16
Sachbegriff, 41,218 unique subjects appear in our                 Train–Dev, 0.18 Train–Test, 0.26 Dev–Test). χ2
dataset (per-split counts released here). The an-                 statistics of ≈ 37k–49k with p<0.001 confirm differ-
notations span traditional subjects (Literatur, Ar-               ences are systematic rather than random variation.
chitektur, Philosophie) and contemporary ones                     Collectively, the corpus exhibits partial overlap but
(Digitalisierung, Nachhaltigkeit, Künstliche Intelli-             clear distributional drift. Methodologically, models
genz); 6,164 subjects occur in all three splits, ev-              must handle uneven frequencies and underrepre-
idencing pronounced long-tail sparsity in which                   sented topics—favoring regularization, calibration,
high-frequency labels (e.g., Literatur, Architek-                 and shift-aware validation and reporting.
tur, Unternehmen) coexist with specialized ones
(e.g., Robotik, Bioinformatik, Feminismus), requir-               3.3.3.    Assessing Polysemy
ing models to handle few-shot and zero-shot gener-
alization rather than rely on balanced head classes.              To assess potential polysemy, we operationalize it
Overall, the corpus bridges humanities, social sci-               as string identity shared across distinct GND iden-
ences, and technical domains but is dominated by                  tifiers and scan the taxonomy accordingly. Re-
a long tail that should inform training and evalu-                stricting to preferred labels, such cases are ex-
ation design. The Jaccard (1912) and weighted                     ceedingly rare—65 occurrences (0.03%) among
Jaccard (Tanimoto 1958) in Table 3 quantify split                 207,001 codes; for example, Alakaluf is the pre-
overlap: Jaccard gives the fraction of shared sub-                ferred label for both gnd:1071000497 (ethno-
jects (here ≈ 0.36, i.e., about one third), while the             graphic group, Kawésqar) and gnd:4001008-
weighted variant also accounts for subject frequen-               9 (broader folk-cultural classification), indicating
cies. Lower Tanimoto reflect that even shared sub-                parallel cataloging rather than genuine sense
jects occur at different rates, implying models must              ambiguity.      Including alternate labels raises
handle sparse labels and distribution shift.                      the incidence to 2,181 (0.52%): Abwasser-
                                                                  analyse,Kennzahl (“wastewater analysis, indica-
Metric         Train–Dev         Train–Test         Dev–Test      tor”) spans seven entries—gnd:4145594-0 (Bio-
Jaccard          0.3687            0.3608            0.3668       chemischer Sauerstoffbedarf ), gnd:4147637-2
Tanimoto         0.2064            0.2530            0.3771       (Chemischer Sauerstoffbedarf ), gnd:4185748-
                                                                  3 (Totaler Sauerstoffbedarf ), gnd:4360165-0
Table 3: Jaccard and Tanimoto scores showing                      (DOC), gnd:4381803-1 (TOC), gnd:4586442-
subject overlap across dataset splits.                            1 (Pges. ICP), gnd:4586443-3 (TNb)—each
denoting a measurement indicator; similarly,                goal of flagging only very similar terms. Their
SPSS,WINDOWS,Programm appears across five                   links are tight: Gemma connects Zukunft → Fu-
records for successive software versions. These             tur, Nutzung → Benutzung/Nutzungseignung,
findings suggest that duplicate strings predomi-            Instrument → (Musik)instrument, with occa-
nantly reflect terminological reuse across related          sional orthographic/morphemic effects (Ver-
entities rather than true polysemy; consequently,           größerung → Vergröberung; Zeit → Zeit-
alternate labels broaden retrieval but should not be        maß/Zeitmittel/Saatzeit). Jina is stricter still at
treated as interchangeable with preferred labels in         0.90, mostly surfacing crisp pairs (Nutzung → Be-
downstream modeling and evaluation.                         nutzung; Differenzierung → Dedifferenzierung;
   We now go beyond exact name matches and use              Instrument → Musikinstrument/A-Instrument)
semantic embeddings to surface near-duplicates              while many high-level nouns (Verhandlung, En-
and potential sense conflations. Before encoding,           twicklung, Werk, Ziel) have degree 0—behaviour
we exclude acronym/code-like labels (fragile under          that is desirable if the aim is to flag only plausible
distributional similarity), leaving N = 203,763 sub-        sense conflations. For the rows against the view
jects from 207,001. We compare three embedding              context in Table 4, we embed a compact string
families (Table 4): Google’s EmbeddingGemma-                that joins the preferred label with short definitional
300m (compact multilingual, general-purpose rep-            cues and a capped list of alternates (Name [SEP]
resentations) (Vera et al., 2025), multilingual-E5-         DEF:...[SEP] ALT:...). For Gemma and E5
small (contrastive, retrieval-oriented) (Wang et al.,       this generally sharpens meanings and prunes
2024), and jina-v2-base-de (German-focused, high-           superficial, name-only links, whereas for Jina
precision bilingual encoder) (Mohr et al., 2024). In        it sometimes consolidates genuine German
all cases we construct a graph where an undirected          paraphrases into small, tighter clusters—exactly
edge links two subjects whose cosine similarity ex-         the kind of behavior desired for a high-precision
ceeds 0.90; degree ≥ 2, i.e. if a subject node has          polysemy screen.         Overall, polysemy in the
more than 2 similar terms, is a more pronounced             GND appears rare: with conservative encoders
signal of possible polysemy than isolated pairs.            (Gemma/Jina) at a strict 0.90 cosine, only ≈1–2%
                                                            of subjects participate in multi-item clusters
Model   View N(≥1) N(≥2) Mean Max                           (degree ≥ 2) while about 90–93% have no near
Gemma- name ∼19.8K ∼4.0K 0.15        83                     neighbor at all—indicating that genuine ambiguity
300m   context ∼15.7K ∼3.6K 0.13     75                     is exceptional rather than pervasive.
E5-    name ∼195.7K ∼188.1K 38.77 1.49K
small  context ∼165.8K ∼147.0K 24.62 800
Jina-  name ∼15.0K ∼2.8K 0.11        36                                  4.    Three Systems
v2-DE  context ∼14.5K ∼3.7K 0.13     53
                                                            To illustrate how the dataset can be used for au-
Table 4: Semantic-similarity graph at cosine ≥ 0.90         tomated subject indexing, we report results from
(topK= 50), N = 203,763 subjects. N(≥1): count              three representative systems evaluated in the
of subjects that have at least one similar neighbor;        LLMs4Subjects shared tasks at SemEval 2025
N(≥2): subjects with at least two similar neighbors         (D’Souza et al., 2025) and GermEval 2025, both
(stronger polysemy signal).                                 of which used this dataset. The task is formulated
                                                            as follows: given a record consisting of a title and
   Results in Table 4 show clear differences across         abstract, a system should retrieve up to 20 relevant
encoders. E5 produces very dense neighborhoods              subjects from the GND taxonomy, ranked in de-
(name view: ∼ 195.7K nodes with neighbors;                  scending order of confidence. This constitutes an
mean degree 38.77; max 1.49K), which is useful for          information retrieval (IR) problem with ranked out-
retrieval but tends to overstate polysemy by group-         puts, evaluated over the top-k predicted subjects
ing topical associates and word-family variants             (Schütze et al., 2008). As the primary evaluation
rather than only near-duplicates. This is visible in        metric, we use nDCG@k (Normalized Discounted
concrete cases: Vergrößerung links to 76 items              Cumulative Gain) (Järvelin and Kekäläinen, 2002),
mixing near-synonyms (Erweiterung, Erhöhung),               a rank-based measure that assesses how closely
antonyms (Verkleinerung), derivational relatives            a system’s predicted subject ranking matches the
(Verfilmung, Versilberung), and broad associates            ground truth. Unlike recall@k, which measures
(Darstellung, Durchmesser); Zeit pulls a long tail          only how many relevant subjects appear among
of compounds/contexts (Zeitmessung, Zeitraum,               the top-k predictions, nDCG@k additionally consid-
Zeitalter, Zeitzone, Zeitarbeit, . . . ); Differenzierung   ers their positions in the ranking, rewarding correct
balloons to 160 neighbors across mathematics,               subjects that appear higher in the list through a
sociology, and linguistics. By contrast, Gemma              logarithmic discount. The score is normalized be-
and Jina yield much sparser graphs (mean degree             tween 0 and 1, where 1 is a perfect ranking with all
≈ 0.11–0.15, max ≤ 83), aligning better with our            relevant subjects at the top.
   In practice, this task is commonly addressed us-      record–subject pairs closer in representation space
ing XMTC methods. XMTC methods for controlled-           (Jiang et al., 2025), Burst Attention–enhanced re-
vocabulary subject indexing typically combine scal-      trieval methods that refine embeddings by mod-
able candidate generation over very large label          eling interactions across embedding dimensions
spaces with a ranking stage optimized for top-k          before top-k retrieval (Islam et al., 2025), RAG-style
predictions. Early approaches relied on sparse one-      subject selection pipelines that retrieve candidate
vs-rest linear classifiers such as DiSMEC (Babbar        subjects and then use an LLM to verify or rank
and Schölkopf, 2017) and PD-Sparse/PPD-Sparse            them in context, leveraging the OntoAligner Python
(Yen et al., 2016, 2017), which train independent lin-   toolkit (Tekanlou et al., 2025; Babaei Giglou et al.,
ear models for each label while exploiting sparsity      2025), and LLM finetuning pipelines with synthetic
and distributed optimization to scale to very large      data generation and preference optimization to bet-
label sets. Tree-based methods such as FastXML           ter align outputs with human indexing behavior
(Prabhu and Varma, 2014), Parabel (Prabhu et al.,        (Tian et al., 2025b; Ho, 2025). Across these submis-
2018), and Bonsai (Khandagale et al., 2020) im-          sions, strong performance was typically associated
proved efficiency by organizing labels into hierarchi-   with multi-stage architectures rather than single-
cal partitions, allowing inference to focus on a much    model prediction alone, with common strategies
smaller candidate subset at prediction time. Em-         including candidate retrieval followed by reranking,
bedding and nearest-neighbor approaches such             model ensembling, multilingual processing, and
as SLEEC (Bhatia et al., 2015) and AnnexML               LLM-assisted augmentation or refinement. The
(Tagami, 2017) instead learn low-dimensional rep-        three systems presented below were selected not
resentations for instances and labels, reframing         because they exhaust this design space, but be-
XMTC as a semantic retrieval problem in which            cause they provide clear, interpretable exemplars
relevant labels are recovered via nearest-neighbor       of its main families and thus serve well as reference
search. More recent neural methods, including            points for understanding the dataset.
XML-CNN (Liu et al., 2017), AttentionXML (You
et al., 2019), X-Transformer (Chang et al., 2020),
and XR-Transformer (Zhang et al., 2021), combine
                                                         4.1.   Approaches
deep text encoders with label shortlisting to im-        System 1 (Salfinger et al., 2025). Library cor-
prove contextual semantic matching while preserv-        pora commonly exhibit long-tailed subject dis-
ing scalability. For library subject indexing, these     tributions: a few high-level subjects occur fre-
families of methods can be understood as variants        quently, while many fine-grained subjects appear
of a common retrieve-and-rank design pattern: first      rarely. Models trained directly on such data
narrowing the controlled vocabulary to plausible         tend to overpredict frequent subjects and overlook
candidate subjects, then estimating which labels         rare but meaningful ones. To mitigate this, sys-
are most appropriate for final assignment. Toolkits      tem 1 reframes multi-label classification as seman-
such as PECOS (Yu et al., 2022) make this con-           tic retrieval in a shared 768-dimensional embed-
nection explicit by unifying hierarchical indexing,      ding space using sentence-transformers/all-mpnet-
learned matching, and ranking within modular in-         base-v2 (Song et al., 2020). Both training records
dex → match → rank pipelines.                            (title + abstract) and subject labels (names + al-
                                                         ternates) are embedded into the same space to
   Given this task formulation and methodologi-
                                                         enable semantic comparison with a query record.
cal landscape, we focus on three representative
                                                         The method combines two complementary strate-
systems from the LLMs4Subjects shared tasks:
                                                         gies: ontological reasoning, which compares the
LA2 I2 F (Salfinger et al., 2025), KIFSPrompt (Kähler
                                                         query embedding directly to subject embeddings,
et al., 2025), and Annif (Suominen et al., 2025).
                                                         and analogical reasoning, which retrieves similar
Together, they capture key design patterns that
                                                         training records and transfers their assigned sub-
emerged in the shared tasks, from prompting-
                                                         jects. Candidate subjects from both sources are
based pipelines to hybrid trained XMTC systems.
                                                         merged, deduplicated, and ranked by embedding
Beyond these three, the broader submissions cov-
                                                         distance, with the top results predicted.
ered a diverse methodological space, including
                                                             System 2 builds upon system 1’s analogical rea-
retrieval-only pipelines that transfer subjects from
                                                         soning thread with a few-shot retrieval strategy.
similar indexed records (Tian et al., 2025a; Singh
et al., 2025), bi-encoder plus cross-encoder rerank-
ing pipelines that first retrieve candidates and then    System 2 (Kähler et al., 2025). This approach im-
rescore them more precisely (Dorkin and Sirts,           plements a four-stage pipeline combining retrieval-
2025), multilingual BERT ensembles that combine          augmented few-shot prompting with controlled vo-
predictions from several language-specific or multi-     cabulary mapping and ranking. Retrieve. The input
lingual encoders (Hahn, 2025), contrastively fine-       record is embedded with the multilingual BGE-M3
tuned embedding models that explicitly pull relevant     model (Chen et al., 2024), and a Weaviate vector
   Team Name               nDCG@k
                  k=5    k=10   k=15   k=20
   System 1      0.3639 0.3977 0.4143 0.4247
   System 2      0.4919 0.4880 0.4879 0.4879
   System 3      0.6020 0.6391 0.6560 0.6652

Table 5: nDCG@k scores at different ranked cutoffs
for three systems on our subject indexing dataset.


store retrieves the L most similar training docu-
ments in the same language. Complete. These
examples, together with their GND subject anno-
tations, are inserted into an on-the-fly few-shot
prompt for the Ministral-8B-Instruct model, which
                                                        Figure 2: nDCG@5 scores by the five record types.
generates free-form keyword suggestions. Map.
The generated keywords are embedded with BGE-
M3 and mapped to GND subjects using hybrid
HNSW + BM25 search (Robertson et al., 2009;
Malkov and Yashunin, 2018), aligning free vocab-
ulary to the controlled taxonomy. Rank. Finally,
Llama-3.1-8B-Instruct (Dubey et al., 2024) assigns
each mapped term a 0–10 relevance score used to
normalize and rank the final subject list. Like sys-
tem 1, this pipeline relies entirely on off-the-shelf
models without fine-tuning and performs only a sin-
gle generation and ranking pass per record.             Figure 3: nDCG@5 scores by the two languages.
   Finally, in contrast to systems 1 and 2, system 3
combines LLMs with traditional XMTC algorithms
via the ANNIF toolkit (Suominen, 2019).
                                                        heavily engineered System 3 proved most effective,
                                                        while System 2 showcased a clever extension of
System 3 (Suominen et al., 2025). This hybrid
                                                        System 1’s ideas by using dynamically retrieved
approach uses LLMs for data preprocessing and
                                                        few-shot examples to elicit strong task performance
final reranking while relying on XMTC models for
                                                        from LLMs without training. In practical library set-
subject prediction. Translate. Records and vocab-
                                                        tings, the usefulness of AI assistance depends on
ularies are first translated into monolingual English
                                                        having the most relevant subjects appear early in a
and German collections using google/gemma-3-4b-
                                                        concise prediction list. Based on librarian feedback,
it and CohereLabs/aya-expanse-8b, respectively.
                                                        we set the optimal list length to k = 20, balancing
Synthesize. Several LLMs then generate synthetic
                                                        coverage and efficiency. Figure 2 and Figure 3
training data, producing four additional records per
                                                        show performance by record type and language
original entry in both languages. Train and predict.
                                                        at nDCG@5. System 1 performed best on article
Two monolingual ensembles (English and Ger-
                                                        records, while System 3 led across the other four
man) are trained using three Annif backends:
                                                        types. By language, System 1 was strongest on
Omikuji Bonsai (Khandagale et al., 2020) for par-
                                                        English records, whereas Systems 2 and 3 per-
titioned label-tree classification, MLLM (Maui-like
                                                        formed better on German. Overall, System 2 estab-
(Medelyan, 2009) lexical matching) for text–term
                                                        lishes a baseline for untrained LLM-based meth-
matching, and XTransformer, a transformer-based
                                                        ods (nDCG@5 = 0.4919), and System 3 sets the
XMTC ranking model within the PECOS framework
                                                        benchmark for hybrid, model-trained approaches
(Yu et al., 2022). Each backend is trained sepa-
                                                        (nDCG@5 = 0.6020).
rately on monolingual datasets created via LLM
translation and combined into language-specific
ensembles. Merge and rerank. Finally, predictions       4.3.   Qualitative Results
are reranked using mistralai/Mistral-Small-3.1-24B-
Instruct-2503, and bilingual outputs are merged to      We asked subject librarians to manually assess
produce the final ranked list of subjects.              outputs from the three systems as a form of hu-
                                                        man spot-checking (Figure 4). Ten random test
                                                        records across five domains—Linguistics, Litera-
4.2.   Quantitative Results
                                                        ture Studies, Mathematics, Economics, and Traffic
Table 5 presents the quantitative results on our re-    Engineering—were each reviewed by a specialist.
leased test set for the three systems. Overall, the     For every predicted subject, librarians marked Y
   (a) Case 1 - Treating both Y (correct) and I (irrelevant but technically correct) subject predictions as correct.




                       (b) Case 2 - Treating only Y (correct) subject predictions as correct.


Figure 4: nDCG@k scores, where k=5,10,15,20, for qualitative evaluation on 10 records per five domains.
For this exercise, subject predictions were manually labeled Y and I by subject specialists at the library.


(correct), I (technically correct but irrelevant), or        ferred all subjects from a similar training record,
N (incorrect). Figure 4a shows nDCG scores at                even though only some applied. For example, in
k=5,10,15,20 when Y and I are treated as correct             “Sprachwissenschaft im Fokus”, the system inferred
(case 1), while Figure 4b shows results when only            Englisch, Spanisch, and Romanische Sprachen
Y counts as correct (case 2).                                merely because they co-occurred with the correct
   For case 1 and 2, the relative domain-wise                label Deutsch in the retrieved record, leading to
nDCG@20 rankings show consistent patterns                    many false positives and underscoring the need
across systems. System 1 performed best in Eco-              for filtering contextually relevant subjects. For Sys-
nomics, followed by Mathematics and Literature               tem 2, most errors arose in the Map component
Studies, while Traffic Engineering lagged behind.            linking LLM-generated keywords to GND terms, in-
System 2 achieved its strongest results in Math-             cluding mapping errors due to unknown or ambigu-
ematics and Economics, showing generally bal-                ous concepts in the GND; and correctly mapped
anced performance across domains. System 3                   but irrelevant yet technically valid suggestions (cat-
outperformed both, reaching near-perfect scores              egory I). Overall, the system tended to produce
in Economics and Mathematics and maintaining                 plausible but overly broad terms rather than pre-
strong results across all domains, reflecting the ad-        cise subject matches, which was also the case in
vantage of its hybrid learning and ensemble design.          many of system 3 errors.
The differences between case 1 (Y + I counted)
and case 2 (Y only) reveal that many high-ranked                               5.    Conclusion
subjects were contextually related but not exact
matches—indicating that systems, especially LLM-             This paper introduced an XMTC dataset of library
based ones, capture topical proximity well but still         records paired with a rich subject taxonomy, offer-
struggle to distinguish semantically distinct subjects       ing a novel resource for subject indexing research.
within a record. This highlights a key challenge             We presented three complementary approaches.
for future models: promoting conceptual diversity            The best scoring system relied heavily on traditional
among top-ranked predictions rather than cluster-            machine learning, raising questions about the ap-
ing around near-synonyms.                                    plicability and generalizability of purely LLM-based
  A closer look at System 1’s output for these spot          approaches, which remain largely untapped. Our
checked records revealed that the analogical rea-            dataset provides a challenging benchmark for as-
soning branch dominated due to its similarity com-           sessing how LMs capture the nuanced semantics
putation: embeddings of training records yielded             required for library indexing. Future work will bench-
more similar distances to test records than em-              mark multilingual embeddings, explore small LMs
beddings of GND subject terms. Consequently,                 as efficient alternatives, and investigate LM distilla-
correctly identified subjects from the ontological           tion for practical deployment. It also supports eval-
branch were often ranked lower. Another common               uating subject indexing by hierarchy, transparency,
error occurred when the analogical branch trans-             and usefulness in real library work.
     6.   Bibliographical References                    Corine Deliot. 2014. Publishing the british national
                                                          bibliography as linked open data. Catalogue &
                                                          Index, 174:13–18.

Anila Angjeli, Emmanuelle Bermès, Dean Birkett,         Maria Dermentzi, Mike Bryant, Herminio García-
  Maarten Brinkerink, Valentine Charles, Mariana         González, and Fabio Rovigo. 2025a. Ehri multi-
  Damova, Cécile Devarenne, Maria Gäde, Sergiu           lingual subject indexing test dataset.
  Gordea, David Haskiya, Timothy Hill, Antoine          Maria Dermentzi, Mike Bryant, Fabio Rovigo, and
  Isaac, Lukas Koster, Hugo Manguinhas, Gregory          Herminio García-González. 2025b. Multilingual
  Markus, Mark A. Matienzo, and Vivien Petras.           Automated Subject Indexing: a comparative
  2016. White paper on best practices for multilin-      study of LLMs vs alternative approaches in the
  gual access to digital libraries. Technical report,    context of the EHRI project. Working paper or
  Europeana Foundation. Open access white pa-            preprint.
  per.
                                                        Aleksei Dorkin and Kairit Sirts. 2025. Tartunlp at
Hamed Babaei Giglou, Jennifer D’Souza, Oliver             semeval-2025 task 5: Subject tagging as two-
 Karras, and Sören Auer. 2025. Ontoaligner: A             stage information retrieval. In Proceedings of
 comprehensive modular and robust python toolkit          the 19th International Workshop on Semantic
 for ontology alignment. In European Semantic             Evaluation (SemEval-2025), pages 2449–2454.
 Web Conference, pages 174–191. Springer.
                                                        Jennifer D’Souza, Sameer Sadruddin, Holger Is-
Rohit Babbar and Bernhard Schölkopf. 2017. Dis-           rael, Mathias Begoin, and Diana Slawig. 2025.
  mec: Distributed sparse machines for extreme            SemEval-2025 task 5: LLMs4Subjects - LLM-
  multi-label classification. In Proceedings of           based automated subject tagging for a national
  the tenth ACM international conference on web           technical library’s open-access catalog. In Pro-
  search and data mining, pages 721–729.                  ceedings of the 19th International Workshop on
                                                          Semantic Evaluation (SemEval-2025), pages
K. Bhatia, K. Dahiya, H. Jain, P. Kar, A. Mittal,
                                                          2570–2583, Vienna, Austria. Association for
  Y. Prabhu, and M. Varma. 2016. The extreme
                                                          Computational Linguistics.
  classification repository: Multi-label datasets and
  code.                                                 Abhimanyu Dubey, Abhinav Jauhri, Abhinav
                                                          Pandey, Abhishek Kadian, Ahmad Al-Dahle,
Kush Bhatia, Himanshu Jain, Purushottam Kar,             Aiesha Letman, Akhil Mathur, Alan Schelten,
  Manik Varma, and Prateek Jain. 2015. Sparse lo-        Amy Yang, Angela Fan, et al. 2024. The llama
  cal embeddings for extreme multi-label classifica-      3 herd of models. arXiv e-prints, pages arXiv–
  tion. Advances in neural information processing         2407.
  systems, 28.
                                                        FAO. 2023. Introducing agris 2.0! Online news
Kathi Canese and Sarah Weis. 2013. Pubmed:                article. Accessed: <add your access date>.
  the bibliographic database. The NCBI handbook,
  2(1):2013.                                            Luis Gasco, Anastasios Nentidis, Anasta-
                                                          sia Krithara, Darryl Estrada-Zavala, Re-
Caterina Caracciolo, Armando Stellato, Ahsan Mor-         nato Toshiyuki Murasaki, Elena Primo-Peña,
  shed, Gudrun Johannsen, Sachit Rajbhandari,             Cristina Bojo Canales, Georgios Paliouras,
 Yves Jaques, and Johannes Keizer. 2013. The              Martin Krallinger, et al. 2021. Overview of
  agrovoc linked dataset. Semantic Web, 4(3):341–         bioasq 2021-mesinesp track. evaluation of
  348.                                                    advance hierarchical classification techniques
                                                          for scientific literature, patents and clinical trials.
Wei-Cheng Chang, Hsiang-Fu Yu, Kai Zhong, Yim-
                                                          CEUR Workshop Proceedings.
 ing Yang, and Inderjit S Dhillon. 2020. Tam-
 ing pretrained transformers for extreme multi-         Jim Hahn. 2025. Jim at semeval-2025 task 5: Multi-
 label text classification. In Proceedings of the         lingual bert ensemble. In Proceedings of the 19th
 26th ACM SIGKDD international conference on              International Workshop on Semantic Evaluation
 knowledge discovery & data mining, pages 3163–           (SemEval-2025), pages 2407–2412.
 3171.
                                                        Clara Wan Ching Ho. 2025. UBFFM at the
Jianlv Chen, Shitao Xiao, Peitian Zhang, Kun              GermEval-2025 LLMs4Subjects task: What if
  Luo, Defu Lian, and Zheng Liu. 2024. Bge                we take “you are an expert in subject indexing”
  m3-embedding: Multi-lingual, multi-functionality,       seriously? In Proceedings of the 21st Confer-
  multi-granularity text embeddings through               ence on Natural Language Processing (KON-
  self-knowledge distillation.   arXiv preprint           VENS 2025): Workshops, pages 471–478, Han-
  arXiv:2402.03216.                                       nover, Germany. HsH Applied Academics.
Antoine Isaac and Bernhard Haslhofer. 2013. Eu-        Yu A Malkov and Dmitry A Yashunin. 2018. Effi-
  ropeana linked open data–data. europeana. eu.          cient and robust approximate nearest neighbor
  Semantic Web, 4(3):291–297.                            search using hierarchical navigable small world
                                                         graphs. IEEE transactions on pattern analysis
Baharul Islam, Nasim Ahmad, Ferdous Barbhuiya,
                                                         and machine intelligence, 42(4):824–836.
  and Kuntal Dey. 2025. Nbf at semeval-2025 task
  5: Light-burst attention enhanced system for mul-    Olena Medelyan. 2009. Human-competitive auto-
  tilingual subject recommendation. In Proceed-          matic topic indexing. Ph.D. thesis, The University
  ings of the 19th International Workshop on Se-         of Waikato.
  mantic Evaluation (SemEval-2025), pages 953–
  958.                                                 Isabelle Mohr, Markus Krimmel, Saba Sturua, Mo-
                                                         hammad Kalim Akram, Andreas Koukounas,
Paul Jaccard. 1912. The distribution of the flora in     Michael Günther, Georgios Mastrapas, Vinit Rav-
  the alpine zone. 1. New phytologist, 11(2):37–50.      ishankar, Joan Fontanals Martínez, Feng Wang,
                                                         et al. 2024. Multi-task contrastive learning for
Kalervo Järvelin and Jaana Kekäläinen. 2002.
                                                         8192-token bilingual text embeddings. arXiv
  Cumulated gain-based evaluation of ir tech-
                                                         preprint arXiv:2402.17016.
  niques. ACM Transactions on Information Sys-
  tems (TOIS), 20(4):422–446.                          NLM. 2000. Medical subject headings, volume 41.
Hong Jiang, Jin Wang, and Xuejie Zhang. 2025.            US Department of Health and Human Ser-
 Ynu-hpcc at semeval-2025 task 5: Contrastive           vices, Public Health Service, National Library
 learning for gnd subject tagging with multilingual      of Medicine.
 sentence-bert. In Proceedings of the 19th In-         Hercules Panoutsopoulos and Christopher Brew-
 ternational Workshop on Semantic Evaluation            ster. 2022. Data-driven update of agrovoc using
 (SemEval-2025), pages 2443–2448.                       agricultural text corpora. In HAICTA, pages 260–
Maximilian Kähler, Lisa Kluge, and Katja Koner-         265.
 mann. 2025. DNB-AI-project at the GermEval-           Karl Pearson. 1900. X. on the criterion that a given
 2025 LLMs4Subjects task: KIFSPrompt -                   system of deviations from the probable in the
 knowledge-injected few-shot prompting. In Pro-          case of a correlated system of variables is such
 ceedings of the 21st Conference on Natural              that it can be reasonably supposed to have arisen
 Language Processing (KONVENS 2025): Work-               from random sampling. The London, Edinburgh,
 shops, pages 455–464, Hannover, Germany.                and Dublin Philosophical Magazine and Journal
 HsH Applied Academics.                                  of Science, 50(302):157–175.
Sujay Khandagale, Han Xiao, and Rohit Babbar.          Yashoteja Prabhu, Anil Kag, Shrutendra Harsola,
  2020. Bonsai: diverse and shallow trees for ex-        Rahul Agrawal, and Manik Varma. 2018. Parabel:
  treme multi-label classification. Machine Learn-       Partitioned label trees for extreme classification
  ing, 109(11):2099–2119.                                with application to dynamic search advertising.
Anastasia Krithara, James G. Mork, Anastasios            In Proceedings of the 2018 World Wide Web
  Nentidis, and Georgios Paliouras. 2023a. The           Conference, pages 993–1002.
  road from manual to automatic semantic index-
                                                       Yashoteja Prabhu and Manik Varma. 2014. Fastxml:
  ing of biomedical literature: a 10 years journey.
                                                         A fast, accurate and stable tree-classifier for ex-
  Frontiers in Research Metrics and Analytics, 8.
                                                         treme multi-label learning. In Proceedings of the
Anastasia Krithara, Anastasios Nentidis, Kon-            20th ACM SIGKDD international conference on
  stantinos Bougiatiotis, and Georgios Paliouras.        Knowledge discovery and data mining, pages
  2023b. Bioasq-qa: A manually curated corpus            263–272.
  for biomedical question answering. Scientific
                                                       Stephen Robertson, Hugo Zaragoza, et al. 2009.
  Data, 10(1):170.
                                                         The probabilistic relevance framework: Bm25
Solomon Kullback and Richard A Leibler. 1951. On         and beyond. Foundations and Trends® in Infor-
  information and sufficiency. The annals of math-       mation Retrieval, 3(4):333–389.
  ematical statistics, 22(1):79–86.
                                                       Andrea Salfinger, Luca Zaccagna, Francesca In-
Jingzhou Liu, Wei-Cheng Chang, Yuexin Wu, and            citti, Gianluca De Nardi, Lorenzo Dal Fabbro,
  Yiming Yang. 2017. Deep learning for extreme           and Lauro Snidaro. 2025. LA2I2F at SemEval-
  multi-label text classification. In Proceedings of     2025 task 5: Reasoning in embedding space –
  the 40th international ACM SIGIR conference            fusing analogical and ontology-based reasoning
  on research and development in information re-         for document subject tagging. In Proceedings
  trieval, pages 115–124.                                of the 19th International Workshop on Semantic
  Evaluation (SemEval-2025), pages 2413–2423,           Giglou. 2025. Homa at semeval-2025 task 5:
  Vienna, Austria. Association for Computational        Aligning librarian records with ontoaligner for
  Linguistics.                                          subject tagging. In Proceedings of the 19th In-
                                                        ternational Workshop on Semantic Evaluation
Gauri Salokhe, Irene Onyancha, James                    (SemEval-2025), pages 2400–2406.
 Weinheimer, Barbara Richards, Fynvola
 Le Hunte Ward, and Johannes Keizer. 2023.            Xia Tian, Yang Xin, Wu Jing, Xiu Heng, Zhang Xin,
 Agris 2.0: A more flexible, multilingual bib-          Li Yu, Gao Tong, Tan Xi, Hu Dong, Chen Tao,
 liographic platform.   Food and Agriculture            et al. 2025a. Ruc team at semeval-2025 task
 Organization of the United Nations (FAO),              5: Fast automated subject indexing: A method
 Knowledge Exchange and Capacity Building               based on similar records matching and related
 Division. Accessed: <add your access date>.            subject ranking. In Proceedings of the 19th In-
                                                        ternational Workshop on Semantic Evaluation
Hinrich Schütze, Christopher D Manning, and Prab-       (SemEval-2025), pages 2437–2442.
  hakar Raghavan. 2008. Introduction to informa-
  tion retrieval, volume 39. Cambridge University     Yicen Tian, Erchen Yu, Yanan Wang, Dailin Li, Jiaqi
  Press Cambridge.                                      Yao, Hongfei Lin, Linlin Zong, and Bo Xu. 2025b.
                                                        Dutir831 at semeval-2025 task 5: A multi-stage
Sumit Singh, Pankaj Goyal, and Uma Tiwary. 2025.        llm approach to gnd subject assignment for tibkat
  silp_nlp at semeval-2025 task 5: Subject rec-         records. In Proceedings of the 19th International
  ommendation with sentence transformer. In             Workshop on Semantic Evaluation (SemEval-
  Proceedings of the 19th International Workshop        2025), pages 363–372.
  on Semantic Evaluation (SemEval-2025), pages
  2455–2460.                                          George Tsatsaronis, Georgios Balikas, Prodro-
                                                       mos Malakasiotis, Ioannis Partalas, Matthias
Kaitao Song, Xu Tan, Tao Qin, Jianfeng Lu, and         Zschunke, Michael R Alvers, Dirk Weissenborn,
  Tie-Yan Liu. 2020. Mpnet: Masked and permuted        Anastasia Krithara, Sergios Petridis, Dimitris
  pre-training for language understanding. Ad-         Polychronopoulos, Yannis Almirantis, John
  vances in neural information processing systems,     Pavlopoulos, Nicolas Baskiotis, Patrick Gallinari,
  33:16857–16867.                                      Thierry Artiéres, Axel-Cyrille Ngonga Ngomo,
Osma Suominen. 2019. Annif: Diy automated sub-         Norman Heino, Eric Gaussier, Liliana Barrio-
 ject indexing using multiple algorithms. LIBER        Alvers, Michael Schroeder, Ion Androutsopou-
 Quarterly: The Journal of the Association of Eu-      los, and Georgios Paliouras. 2015. An overview
 ropean Research Libraries, 29(1):1–25.                of the bioasq large-scale biomedical semantic
                                                       indexing and question answering competition.
Osma Suominen, Juho Inkinen, and Mona Lehti-           BMC Bioinformatics, 16(1):138.
 nen. 2025.     Annif at the GermEval-2025
 LLMs4Subjects task: Traditional XMTC aug-            Henrique Schechter Vera, Sahil Dua, Biao Zhang,
 mented by efficient LLMs. In Proceedings of           Daniel Salz, Ryan Mullins, Sindhu Raghuram
 the 21st Conference on Natural Language Pro-          Panyam, Sara Smoot, Iftekhar Naim, Joe Zou,
 cessing (KONVENS 2025): Workshops, pages              Feiyang Chen, et al. 2025. Embeddinggemma:
 447–454, Hannover, Germany. HsH Applied Aca-          Powerful and lightweight text representations.
 demics.                                               arXiv preprint arXiv:2509.20354.

Osma Suominen, Juho Inkinen, Tuomo Virolainen,        Liang Wang, Nan Yang, Xiaolong Huang, Linjun
 Moritz Fürneisen, Bruno P. Kinoshita, Sara Veld-       Yang, Rangan Majumder, and Furu Wei. 2024.
 hoen, Mats Sjöberg, Philipp Zumstein, Robin            Multilingual e5 text embeddings: A technical re-
 Neatherway, and Mona Lehtinen. 2023. Annif.            port. arXiv preprint arXiv:2402.05672.

Yukihiro Tagami. 2017. Annexml: Approximate           Ian EH Yen, Xiangru Huang, Wei Dai, Pradeep
  nearest neighbor search for extreme multi-label       Ravikumar, Inderjit Dhillon, and Eric Xing. 2017.
  classification. In Proceedings of the 23rd ACM        Ppdsparse: A parallel primal-dual sparse method
  SIGKDD international conference on knowledge          for extreme classification. In Proceedings of the
  discovery and data mining, pages 455–464.             23rd ACM SIGKDD International Conference on
                                                        Knowledge Discovery and Data Mining, pages
T.T. Tanimoto. 1958. An Elementary Mathematical         545–553.
  Theory of Classification and Prediction. Interna-
  tional Business Machines Corporation.               Ian En-Hsu Yen, Xiangru Huang, Pradeep Raviku-
                                                        mar, Kai Zhong, and Inderjit Dhillon. 2016. Pd-
Hadi Bayrami Asl Tekanlou, Jafar Razmara, Mahsa         sparse: A primal and dual sparse approach to
  Sanaei, Mostafa Rahgouy, and Hamed Babaei             extreme multiclass and multilabel classification.
  In International conference on machine learning,       of False Negatives (FNs), i.e., ground-truth labels
  pages 3069–3077. PMLR.                                 missed by the system, according to the following
                                                         categories:
Ronghui You, Zihan Zhang, Ziye Wang, Suyang
 Dai, Hiroshi Mamitsuka, and Shanfeng Zhu.               FNM: aspect completely missed by the system
 2019. Attentionxml: Label tree-based attention-
                                                         FNC: aspect missed, but closely matched by other pre-
 aware deep model for high-performance extreme
                                                            dictions
 multi-label text classification. Advances in neural
 information processing systems, 32.                        By manually checking System 1’s top-5 ranked
                                                         predictions only, we obtain the following absolute
Hsiang-Fu Yu, Kai Zhong, Jiong Zhang, Wei-Cheng
                                                         counts on the 50 test set records using these defi-
  Chang, and Inderjit S Dhillon. 2022. Pecos:
                                                         nitions:
  Prediction for enormous and correlated output
  spaces. Journal of Machine Learning Research,                    Error Category            Absolute Count
  23(98):1–32.                                                     FNM                                   79
                                                                   FNC                                   41
                                                                   False Negatives (total)              120
Jiong Zhang, Wei-Cheng Chang, Hsiang-Fu Yu,
  and Inderjit Dhillon. 2021. Fast multi-resolution      Table 6: Distribution of false negatives for 250 sub-
  transformer fine-tuning for extreme multi-label        ject suggestions from System 1 (5 predicted labels
  text classification. Advances in Neural Informa-       per test set document) on 50 test-set documents
  tion Processing Systems, 34:7267–7280.                 with 161 gold-standard subjects.
Ruohong Zhang, Yau-Shian Wang, Yiming Yang,
 Donghan Yu, Tom Vu, and Likun Lei. 2023. Long-              As this fine-grained manual inspection, factoring
 tailed extreme multi-label text classification by the   in synonymous subjects, reveals, 34.1% of Sys-
 retrieval of generated pseudo label descriptions.       tem 1’s FNs did not retrieve the exact ground-truth
 In Findings of the Association for Computational        label but instead a closely matching synonym, while
 Linguistics: EACL 2023, pages 1092–1106.                65.8% correspond to missing ground-truth con-
                                                         cepts that are completely absent from System 1’s
                                                         top-5 predictions.
A.    System 1 Detailed Error Analysis                       When digging further into the reasons behind
                                                         this, we identify the following systematic error cat-
In the following section, we present a more detailed     egory introduced by System 1: In System 1’s im-
analysis of the different systematic types of errors     plemented fusion strategy, analogical reasoning
made by System 1 (LA2 I2 F) (Salfinger et al., 2025)     dominates. Analyzing the contributions from Sys-
on the test data set described in subsection 4.3. In     tem 1’s two reasoning branches to the fused re-
this qualitative analysis, subject-matter librarians     sults, we observe that the analogical branch drives
manually rated the system’s outputs by checking          the results: document-to-document distances tend
the 20 predicted labels for each of 50 test docu-        to be smaller than document-to-subject distances.
ments, covering 161 gold-standard subjects. Each         Subjects contributed from the ontological branch
prediction was marked as either Y (correct), I (tech-    thus are typically ranked behind those from the ana-
nically correct but irrelevant), or N (incorrect), al-   logical branch and therefore often do not make it
lowing us to analyze systematic error patterns in        into the fused list of top-k ranked subjects returned,
greater depth.                                           as illustrated by the test set record shown in Ta-
                                                         ble 7 (its gold-standard predictions can be found
False Negatives (Missed Ground Truth Labels).            in Table 9). In this case, the ground-truth label
In total, System 1 achieved a False Negative             AWACS was predicted by the ontological branch at
Rate (FNR) of 56.5%, i.e., the share of missed           rank 22, but got outranked in the fusion process by
ground-truth subject labels, when considering k =        the smaller document distances, i.e., higher cosine
20 predicted subjects per document, and an FNR           similarities, of the analogical branch, resulting in a
of 73.2% when considering only the system’s top-         correct prediction being filtered out in the merging
5 ranked predictions. However, due to the sheer          process. This indicates the need for developing
size of the GND ontology and the human-tagged            a more sophisticated fusion strategy, which could
training corpus, the specific selection of subject       include another downstream LLM-based relevancy
labels assigned to a document can be somewhat            filtering and re-ranking component, similar to Sys-
subjective and thus biased by the tagging expert,        tem 2.
especially if synonymous concepts are present in
the ontology. To account for such potential ambigu-      False Positives (Incorrect Predictions). An ad-
ities when evaluating the subject labels missed by       ditional downstream relevancy filtering component
the system’s predictions, we dissect our analysis        will also be needed to address another inherent
error category identified: System 1 currently imple-               In conclusion, this analysis confirms the hypoth-
ments an overly optimistic assumption for analogi-             esized complementarity of System 1’s fusion archi-
cal reasoning, considering all subject tags from the           tecture, with both reasoning branches identifying
closest training documents in embedding space                  complementary information, and identifies avenues
as appropriate tags for the new document. We                   for future work. The systematic error sources identi-
found this to be the dominant inherent error source            fied can be tackled by introducing additional filtering
for introducing false predictions not matching the             components for evaluating and re-ranking the iden-
new document, i.e., False Positives (FPs), in Sys-             tified (candidate) subjects, which should up-rank
tem 1. While related documents might overlap in                matching predictions contributed from the ontolog-
their subject labels, not necessarily all subjects             ical branch and eliminate FPs introduced by the
from document A might be appropriate for a similar             analogical branch.
document B.
                                                                B.   System 2 Detailed Error Analysis
Error Categories. In summary, we denote the
dominant identified systematic error categories as:            Manual inspection of the system output reveals
                                                               certain repeatedly occurring error patterns. In a
FPAR FP introduced by analogical reasoning                     close examination of the 50 test documents that
                                                               were also rated by the subject experts during
OROR Correct result from ontological reasoning out-
   ranked after fusion with analogical results                 qualitative evaluation, we observe 176 subject
                                                               terms suggested by System 2 (KIFSPrompt) (Käh-
  Table 7 illustrates some concrete examples of                ler et al., 2025) in total, including 110 false
these systematic errors on test set record ID                  positives that can be classified into a variety of
3A1007389885.                                                  subcategories. The entire data sheet for the
                                                               qualitative error analysis can be found at https:
 Prediction             R   Rank   Sim.    Eval.   Error       //github.com/sciknoworg/tib-sid/
                                                   Category
 Elektronische          A    1     0.687    N       FPAR       tree/main/evaluation/results/
 Gegenmaßnahme                                                 system2%20-%20additional%20analysis.
 [electronic counter-
 measure]                                                          Forty of the false positive suggestions were rated
 gnd:1082384615                                                by the subject experts as relevant, and 27 sug-
 Störsender             A    2     0.687    Y      – (TP, Y)
 [jammer]                                                      gestions were rated as not relevant but technically
 gnd:4273774-6                                                 correct. This leaves 43 false positive suggestions
 Radar                  A    3     0.687    Y        – (Y)
 [radar]                                                       (39%) that should be considered truly erroneous.
 gnd:4176765-2                                                 It is interesting to study how the system came to
 Sonar                  A    4     0.652    N       FPAR
 [sonar]                                                       make these truly erroneous suggestions. Indeed,
 gnd:4181785-0                                                 some of the errors can be attributed to issues oc-
 Signalverarbeitung     A    5     0.652    Y        – (Y)
 [signal processing]                                           curring during the mapping stage of the system,
 gnd:4054947-1                                                 where free keywords get matched to normalized
 AWACS                  O    22    0.406            OROR
 [airborne warning                                             subject terms. We observe two recurring patterns:
 and control sys-
 tem]
 gnd:4309079-5
                                                               MEU: mapping error, because a concept is unknown in
                                                                  the GND
Table 7: System 1’s predictions for the test set
                                                               MEA: mapping error, because a concept is ambiguous
record with ID 3A1007389885, “Recent advance-                     in the GND
ments in airborne radar signal processing: emerg-
ing research and opportunities”, dissecting which                 Let us illustrate these categories with examples.
reasoning branch (R) identified each predicted label           In our sample, a document titled "The Arden re-
– analogical (A) or ontological (O) reasoning. The             search handbook of Shakespeare and adaptation"
first five results are the top-5 predictions returned          is tagged with the gold-standard subject term Adap-
by the fusion system after merging the results from            tion (Literatur) (gnd:102289935X). The LLM sug-
both A and O branches; the last row shows an                   gested simply Adaption, which is used as an alter-
actual ground-truth subject excluded from the re-              native label for the GND subject term Anpassung
trieved list due to being outranked. Rank denotes              (gnd:4128128-7). The mapping used this alterna-
the ranking of each subject within each reasoning              tive label and found a perfect match. This is what
branch (analogical vs. ontological), Sim. shows                we mean by MEA: a mapping error due to ambigu-
the cosine similarity to the query document in em-             ity.
bedding space determining the ranking, and Eval.                  For an illustration of MEU, consider the title "Re-
lists the human expert’s judgment of the predicted             cent advancements in airborne radar signal pro-
label.                                                         cessing : emerging research and opportunities"
(record-ID 3A1007389885). Table 8 shows the out-                        Complementing the analysis of false positives,
put of System 2.                                                      we can also analyze this sample with a focus on
                                                                      recall and take a closer look at false negatives.
 LLM-suggested             Mapped GND term         Error Category       Using the false-negative categories introduced
 term
 Signalverarbeitung        Signalverarbeitung      FP, but relevant   earlier6 , we find the following absolute counts:
 [Signal processing]       gnd:4054947-1
                           [Signal processing]                                   Error Category            Absolute Count
 Jamming                   Störsender              TP                            FNM                             68
 [Jamming]                 gnd:4273774-6                                         FNC                             28
                           [jamming transmitter]                                 False Negatives (total)         96
 Spoofing                  betrügen                MEU
 [Spoofing]                gnd:4554780-4
                           [deceive]                                  Table 10: Distribution of false negatives for 176
 Luftfahrtradar            Wetterradar             MEU                subject suggestions from System 2 on 50 test-set
 [aviation radar]          gnd:4270420-0
                           [Weather radar]                            documents with 162 gold-standard subjects.

Table 8: System 2 output for the record-ID                              If we only count FNM as truly missing aspects,
3A1007389885 “Recent advancements in air-                             we find a micro average recall of
borne radar signal processing : emerging research
and opportunities” with error category annotation.                                                TP
                                                                                    Rec =               = 0.49
                                                                                               TP + FNM
  Table 9 shows the gold-standard annotations for
the same document.                                                     C.    System 3 Detailed Error Analysis
              Gold-standard term       GND identifier                 In a close examination of the 50 test-set documents
              Störsender               gnd:4273774-6                  that were also rated by the experts during qualita-
              [jamming transmitter]
              AWACS                    gnd:4309079-5                  tive evaluation and their top-5 subjects predicted
              [airborne warning and                                   by System 3 (Annif) (Suominen et al., 2025) (250
              control system]
              Raum-Zeit-               gnd:4834654-8                  predicted subject terms in total), as well as their
              Signalverarbeitung                                      TIBKAT ground-truth subjects (161 in total), we
              [space-time signal
              processing]                                             found 91 true positives and 70 false negatives. In
              Bordradar                gnd:4456131-3                  addition to the false-negative categories introduced
              [on board radar]
              Zielerkennung            gnd:4190792-9                  earlier, we define the following additional category:
              [target recognition]
              Täuschung (Militär)      gnd:4184333-2                  FNM5: aspect missed by the top-5 predictions but
              [deception (military)]                                     present in the subsequent top-20 predictions (sub-
                                                                         category of FNM)
Table 9: Gold-standard terms for the record-ID
3A1007389885.                                                            Using this classification, we found 61 cases of
                                                                      FNM, of which 25 were FNM5; that is, the subject
                                                                      did not appear among the top-5 predictions, but
   We see that the LLM-suggested candidate Spoof-
                                                                      was present further down the list of the top-20
ing is a close match to the concept Täuschung (Mil-
                                                                      predictions. We also found 9 cases of FNC. The full
itär), and Luftfahrtradar is close to both AWACS
                                                                      data for the error analysis can be found at https:
and Bordradar. However, as Spoofing and Luft-
                                                                      //github.com/sciknoworg/tib-sid/
fahrtradar do not exist directly in the GND, these
                                                                      tree/main/evaluation/results/
terms get matched to the wrong entities in the GND.
                                                                      system3%20-%20additional%20analysis.
In these cases, the LLM suggested concepts that
                                                                         To illustrate these categories with examples, con-
are unknown in the GND.
                                                                      sider the document titled "Dynamic term structure
   Out of the 43 truly erroneous suggestions in our                   modeling beyond the paradigm of absolute conti-
sample, 11 may be classified as MEU and 5 may                         nuity" (record-ID 3A168734406X). Table 11 shows
be classified as MEA.                                                 the top-5 predictions of System 3 for this document.
   Fine-tuning of the ranking stage and stricter filter-              Table 12 shows the gold-standard annotations for
ing based on cosine similarity might help alleviate                   the same document.
such errors in the future. Suggestions removed in                        This example document illustrates the difficulties
such a filtering step could also be used as candi-                    of accurately predicting the gold-standard subjects,
dates for new subject terms in the GND that need                      despite the predictions being rated as very relevant
to be added to the vocabulary (as synonyms or new
concepts). The problem of resolving ambiguity re-                        6
                                                                          Opposed to System 1 and System 3, System 2 has a
mains a severe challenge. In a productive setting,                    dynamically regulated number of suggestions per record,
analyzing these errors to enhance the vocabulary                      typically fewer than five. It is therefore irrelevant to ana-
for automated subject indexing would complement                       lyze whether an aspect was matched later in the ranking,
the system for improved performance.                                  as for the other systems
 Prediction            GND identifier     Eval.     Error Cat.
 Kreditrisiko          gnd:4114309-7       Y        FP, but relevant                     TP                   FNM5
 [credit risk]                                                                           FNM excluding FNM5   FNC
 Kreditmarkt           gnd:4073788-3       Y        FP, but relevant
 [credit market]                                                                15
 Zinsstrukturtheorie   gnd:4117720-4       Y        FP, but relevant

                                                                        Count
 [term structure                                                                10
 theory]
 Modellierung          gnd:4170297-9        I       FP, technically              5
 [modelling]                                        correct
 Semimartingal         gnd:4180967-1       Y        TP                           0
 [semimartingale]                                                                    0     1     3    7   5    1    7   1 9
                                                                                               2–  4– 8–1 6–3 –12 –51 116
                                                                                                           1 32 28 2–
                                                                                                                  1 51
Table 11: System 3 top-5 output for the record-ID
                                                                                               Train frequency (binned)
3A168734406X “Dynamic term structure modeling
beyond the paradigm of absolute continuity” with
expert evaluations and error category annotation.                      Figure 5: Train-frequency distribution (binned) for
                                                                       the System 3 predictions, split into true positives
  Gold-standard          GND identifier     Freq.     Error Cat.       and three false-negative subtypes.
  subject
  Arbitrage              gnd:4002820-3          0     FNM
  [arbitrage]
  Semimartingal          gnd:4180967-1          4     TP               than false negatives. Bin 2–3 is an outlier in this
  [semimartingale]
  Ausfallrisiko          gnd:4205942-2          4     FNM5             pattern where true positives dominate despite the
  [default risk]                                                       low training-set frequency.
  Zinsstruktur           gnd:4067855-6          1     FNC
  [term structure]                                                        Despite the outlier bin, the pattern is clear: Sys-
  HJM-Modell             gnd:4642940-2          1     FNM5             tem 3 struggles in the prediction of subjects that
  [HJM model]
                                                                       have a low frequency in the training set, while
Table 12: Gold-standard subjects for the record-                       higher-frequency subjects are more often correctly
ID 3A168734406X with train-set frequencies and                         predicted. This is expected, because out of the
error category annotation.                                             three algorithms that form the ensemble, only one
                                                                       (MLLM) is capable of predicting zero-shot subjects,
                                                                       while the other two algorithms (Omikuji and XTrans-
by the subject experts. Out of the top-five predic-                    former) rely on subject-specific training data and
tions in Table 11, only Semimartingal appears in the                   therefore cannot predict low-frequency subjects
gold-standard subjects and thus counts as a true                       very well, or indeed at all in the zero-shot case.
positive. Of the other four predictions, three were                    In the future, the system could be improved by in-
considered relevant (Y) and one was considered                         cluding more methods focused on predicting low-
technically correct but irrelevant (I) by the subject                  frequency terms, for example by matching docu-
experts.                                                               ment text to GND subjects via embeddings as in
   Looking at the same document from the perspec-                      System 1, or by using off-the-shelf LLMs to suggest
tive of the five gold-standard subjects in Table 12,                   possible candidate subjects as in System 2.
again only one is a true positive while the other
four are different kinds of false negatives: Arbitrage
was not predicted at all by the system, Ausfallrisiko
and HJM-Modell were not in the top-five predic-
tions but appeared within the remaining top-20, and
Zinsstruktur was not predicted, but the closely re-
lated concept Zinsstrukturtheorie was among the
top-five predictions. All five gold-standard subjects
for this document have a low frequency in the train-
ing set, ranging from 0 to 4 occurrences. This
makes it challenging to predict them using Sys-
tem 3, which mostly relies on models that learn to
distinguish each individual subject based on pat-
terns in the training data.
   Figure 5 shows a histogram of the subjects
binned by training-set frequency and split into true
positives and the three subtypes of false negatives
(in the diagram, FNM5 has been separated out from
the remaining FNM cases). For the low-frequency
bins 0, 1, and 4–7, false negatives dominate over
true positives. In the higher frequency bins from
8–15 upwards, true positives are more common

