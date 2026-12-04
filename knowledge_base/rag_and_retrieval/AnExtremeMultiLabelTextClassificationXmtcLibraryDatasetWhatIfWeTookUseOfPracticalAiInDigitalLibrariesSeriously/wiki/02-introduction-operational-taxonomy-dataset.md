> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Introduction, Operational Taxonomy, and the Dataset

**In one sentence:** The chunk introduces TIB-SID, a bilingual English/German multi-domain corpus of 136k catalog records indexed with GND subjects plus a machine-actionable GND subject taxonomy with predefined train/dev/test splits, to ground LLM/agentic subject-indexing assistance in an authoritative, library-evaluable vocabulary.

## Key points

- Libraries' expert subject indexing is strained by rapidly growing multilingual catalog volume, while LLM and agentic pipelines must be grounded in authoritative vocabularies, auditable, and evaluated in library terms rather than generic classification scores.
- The contribution pairs real catalog records with stable links to authoritative subject concepts as TIB-SID (TIB Subject Indexing Dataset): a bilingual (English/German), multi-domain corpus of 136k catalog records annotated with GND subjects, at https://github.com/sciknoworg/tib-sid under CC BY 4.0.
- The resource packages records plus a machine-actionable GND subject taxonomy and predefined train/dev/test splits, aiming for structured scale where every prediction links to a controlled vocabulary libraries already trust.
- It is designed to study vocabulary grounding, cross-lingual consistency, polysemy and variant labels, and reliability under realistic label sparsity, plus what counts as "useful" assistance (top-k quality at point of description, hierarchical coherence, explainable rationales, cataloger effort saved).
- Unlike prior XMTC benchmarks with flat or user-defined labels and library linked-data releases without ML-ready splits, the corpus pairs XMTC-scale long tails with the structured GND taxonomy with stable links for ontology-aware modeling, multilingual evaluation, and reproducible comparison.
- The GND Sachbegriff taxonomy file contains 207,001 unique subjects as standardized JSON objects with Code, classification number/name, preferred Name, Alternate Name, Related Subjects, Source, and optional Definition and Source URL; Alternate Name appears in about half, Related Subjects in 80%, and Definition in 27%.
- The paper is positioned as a guidebook: outline the resource, construction and splits, initial analyses and baselines, and qualitative error analyses of three systems, with Section 2 related work, Section 3 dataset, Section 4 three systems plus qualitative analysis, and Section 5 conclusion.

---

## 1. Introduction — gap and contribution

**Covers:** Introduction (Sections 1 framing through TIB-SID release and paper outline)

Libraries have long relied on expert subject indexing to make collections findable, interoperable, and durable, but growing multilingual catalog volume strains purely manual workflows. Large language models and emerging agentic pipelines promise support but must be grounded, auditable, and evaluated in library terms.

The stated goal is "not merely scale, but structured scale—where every prediction links to a controlled vocabulary that libraries already trust."

Practical questions the resource is designed to interrogate:

- How should automated systems align free text to controlled vocabularies while preserving provenance and authority control?
- What counts as "useful" assistance — top-k quality at the point of description, hierarchical coherence, explainable rationales, or cataloger effort saved?
- How can models cope with long-tail subjects, multilingual variation, and distribution shift across domains and time?
- Where do agents best fit in human-in-the-loop workflows (triage, suggestion, validation), and how should impact be measured beyond batch metrics?

Enabled uses named in the chunk: ontology-aware multi-label classification, retrieval-augmented mapping from free text to authority terms, and agent workflows combining retrieval, suggestion, and curator feedback — evaluated with protocols reflecting cataloging realities (e.g., usefulness and hierarchical consistency at the top of the record).

Release facts (verbatim):

> "released as TIB-SID (TIB Subject Indexing Dataset), a bilingual (English/German), multi-domain corpus of 136k catalog records annotated with GND subjects, available at https://github.com/sciknoworg/tib-sid (CC BY 4.0 license)."

Paper outline given: Section 2 reviews related work, Section 3 describes the dataset, Section 4 presents three systems trained on it with brief qualitative analysis, and the article concludes in Section 5.

## 2. Related work — XMTC, biomedical indexing, library linked data

**Covers:** Section 2 Related Work through Comparative Outlook

| Benchmark/corpus | Size / label space (as stated) | Long-tail / annotation note |
|---|---|---|
| Wiki-500K | 1.8M Wikipedia entries, 500K categories | Only 2% of labels occur more than 100 times |
| AmazonCat-13K | 1.5M product descriptions, 13,330 categories | 30% of labels appear in fewer than 10 samples |
| EurLex-4K | 19,000 EU legal documents, 4,000 EuroVoc subjects | Similar long-tail behavior; domain-specific |
| BioASQ / MeSH | Millions of PubMed abstracts; ~30,000 MeSH descriptors | Each article typically assigned 12–13 MeSH terms; framed as XMTC |
| MESINESP | Spanish and Portuguese via DeCS | Extends biomedical indexing beyond English |
| EHRI Multilingual Subject Indexing Test Dataset | Holocaust archival descriptions; 900-term vocabulary in 12 languages | Notable multilingual effort |
| FAO AGRIS | 16M+ records, 123 languages, indexed with multilingual AGROVOC thesaurus | Very large multilingual aggregation |
| Europeana | Pan-European aggregator enriching records with links to VIAF, EuroVoc, AAT via dumps/SPARQL | Multilingual subject links |

Additional context stated:

- XMTC benchmarks (Bhatia et al., 2016) involve very large label spaces with highly skewed long-tail distributions, but typically rely on generic or user-defined categories; by contrast the present dataset uses fine-grained, technically specialized subject annotations over many research domains.
- Biomedical indexing pioneered large-scale semantic indexing with controlled hierarchical vocabularies supporting automated subject indexing.
- Multilingual subject-indexing datasets are only partially addressed and openly ML-ready benchmarks are scarce; national initiatives cited include the British Library's British National Bibliography as Linked Open Data and the BnF's RAMEAU vocabulary, which expose large SKOS/RDF authority datasets but typically lack standardized train/test splits and evaluation metrics.
- Comparative claim: "our corpus pairs XMTC-scale long tails with the structured GND taxonomy, bridging large-scale text classification and knowledge organization."

## 3. Dataset and taxonomy — GND Sachbegriff in machine-actionable form

**Covers:** Section 3 introduction and Subsection 3.1 The Subject Indexing Taxonomy (through JSON examples)

The section introduces a subject-indexing dataset in two parts: the taxonomy (Subsection 3.1) and the library records subject-indexed with it (Subsection 3.2).

Taxonomy facts:

- Uses GND (Gemeinsame Normdatei / Integrated Authority File), integrated authority files created by the German National Library and widely adopted by German-speaking libraries to catalog and link entities such as people, organizations, topics, and works; specifically relies on the Sachbegriff (subject terms).
- Readers obtain it via the how-to guide at `tib-sid/GND/how-to`, downloading `authorities-gnd-sachbegriff_dnbmarc.mrc.xml.gz`, encoded in MARC 21 using numeric tags (e.g., 021 for identifier, 550 for related subjects).
- MARC 21 is described as highly interoperable but not human-readable, so it was converted into structured JSON via an internal schema at `tib-sid/GND/subjects-taxonomy/GND-subjects.json`.
- Result: 207,001 unique subjects, each a standardized JSON object with GND identifier (Code), classification number and name, preferred term (Name), variant labels (Alternate Name), related subjects, and source, with optional Definition and Source URL.
- Property coverage: all records include the core fields, while Alternate Name appears in about half, Related Subjects in 80%, and Definition in 27%; the chunk notes richer contextual information matters for the taxonomy.

Example records (verbatim JSON from chunk):

```json
{
  "Code": "gnd:4381803-1",
  "Classification Number": "19.3",
  "Classification Name": "Hydrologie, Meereskunde",
  "Name": "TOC",
  "Alternate Name": ["Total organic carbon","Gesamter Organischer Kohlenstoff","Abwasseranalyse, Kennzahl"],
  "Related Subjects": ["Summenparameter"],
  "Source": "B 1986"
}
```

```json
{
  "Code": "gnd:4139622-4",
  "Classification Number": "27.7",
  "Classification Name": "Allgemeine Therapie",
  "Name": "Naturheilverfahren",
  "Alternate Name": ["Biologische Heilweise","Naturheilweise"],
  "Related Subjects": ["Erfahrungsheilkunde","Naturheilkunde"],
  "Source": "Reallex. Med."
}
```
