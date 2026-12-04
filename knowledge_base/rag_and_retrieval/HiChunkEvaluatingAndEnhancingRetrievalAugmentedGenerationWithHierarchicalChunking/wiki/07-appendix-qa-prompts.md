> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Prompts for QA Construction and Annotation
**In one sentence:** The appendix specifies the exact Listing A2 prompt for evidence-dense QA construction plus the Listing A3 evidence-retrieval and Listing A4 hierarchical-segmentation prompts used to build and annotate HiCBench.
## Key points
- Listing A2 defines the QA task as an "Evidence-dense Dependent Understanding task" where the answer must be found directly in the documents without any reasoning.
- Evidence-dense dependent means the facts for a generated question are widely distributed across all parts of the retrieved sections, not isolated sentences.
- The question MUST be detailed, explicitly document-based, include at least one entity, and avoid ambiguous references such as 'he', 'she', 'it', 'the report', 'the paper', and 'the document', using complete names instead.
- The context sentence grounding the question MUST include the entity name, e.g. unacceptable "He won a bronze medal in the 4 * 100 m relay" versus acceptable "Nils Sandstrom was a Swedish sprinter who competed at the 1920 Summer Olympics."
- Listing A2 requires JSON output with `"question"` and `"answer"` fields, filled from `{section_description}` document structure and `{section_content}` retrieved-section inputs.
- Listing A3 maps each numbered answer sentence `<id>: answer sentence content` to supporting numbered context sentences `[id]: context sentence content`, outputting only serial numbers in JSON.
- Listing A4 segments `"line number @ sentence content"` input into multi-level granularity segments where higher level numbers mean finer granularity, outputting `"{line number}, {segment level}, {be a title?}"` per segment start.
---
## Listing A2: Prompt for QA construction
**Covers:** Appendix prompts for QA construction and annotation

The chunk reproduces Listing A2 verbatim:

> "You are provided with a document that includes a detailed structure of sections and subsections, along with descriptions for each. Additionally, complete contents are provided for a few selected sections. Your task is to create a question and answer pair that effectively captures the essence of the selected sections. Finally, you need to extract the facts which are mentioned in the answer."

Task type:

> "<Type of Generated Q&A Task: Evidence-dense Dependent Understanding task> Understanding task means that, the generated question-answering pairs that require the responser to extract information from documents. The answer should be able to find directly in the documents without any reasoning. Evidence-dense dependent means that the facts about generated question are wildly distributed across all parts of the retrieved sections."

Criteria (verbatim):

- "The question MUST be detailed and be based explicitly on information in the document."
- "The question MUST include at least one entity."
- "Question must not contain any ambiguous references, such as 'he', 'she', 'it', 'the report', 'the paper', and 'the document'. You MUST use their complete names."
- "The context sentence the question is based on MUST include the name of the entity."
- "**THE MOST IMPORTANT: Evidence-dense dependency**, Questions must require understanding of ENTIRE selected sections. Never base Q&A on isolated few sentences."

Output format:

| Field | Format |
|---|---|
| `question` | "Your generated question here" |
| `answer` | "Your generated answer here" |

Inputs:

| Placeholder | Meaning |
|---|---|
| `{section_description}` | `<Document Structure and Description>` |
| `{section_content}` | `<Retrieved Section and Content>` |

## Listing A3: Prompt for evidence retrieval
**Covers:** Appendix prompts for QA construction and annotation

Task: "Analyze the relationship between context sentences and answer sentences."

Inputs given:

| Input | Format |
|---|---|
| Context fragment | `[serial number]: context sentence content` |
| Question and answer | `<serial number>: answer sentence content` |

Instruction: "For each sentence in the answer, identify which sentence(s) from the context provide the information used to construct that answer sentence."

Output JSON shape (verbatim placeholders):

```json
{
  "<answer_sentence_id_1>": "[context_sentence_id_1], ..., [context_sentence_id_n]",
  "<answer_sentence_id_2>": "[context_sentence_id_1], ..., [context_sentence_id_m]"
}
```

Notes (verbatim):

- "Only include answer sentences that have supporting evidence in the context."
- "If an answer sentence does not have a source in the context, do not include it in the JSON output."
- "Use only the serial numbers (not the full sentences) for both context and answer sentences in your JSON output."
- "If multiple context sentences support an answer sentence, list all relevant context sentence numbers, separated by commas."

Placeholders: `{context_sentence_list}`, `{question}`, `{answer_sentence_list}`.

## Listing A4: Prompt for model training
**Covers:** Appendix prompts for QA construction and annotation

Role verbatim: "You are an assistant good at reading and formatting documents, and you are also skilled at distinguishing the semantic and logical relationships of sentences between document context."

Input line format: `"{line number} @ {sentence content}"`.

Segmentation rules from chunk:

- "There are multiple levels of granularity for segmentation, the higher level number means the finer granularity of the segmentation."
- "Please ensure that each Level One segment is semantically complete after segmentation."
- "A Level One segment may contain multiple Level Two segments, and so on."
- "Please incrementally output the starting line numbers of each level of segments, and determine the level of the segment, as well as whether the content of the sentence at the starting line number can be used as the title of the segment."
- Output list element format: `"{line number}, {segment level}, {be a title?}"`.

Input marker: `">>> Input text :"`.

**Covers:** Appendix prompts for QA construction and annotation (Listings A2–A4, pp. 16–17)
