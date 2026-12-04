[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Algorithmic-Structure Inference and Cross-Modal Case Studies
**In one sentence:** Even without a C++ runtime, AgentOrchestra infers quicksort structure to solve a Python-to-C++ sorting task (answer 47), transcribes audio page numbers into a sorted list, and corrects a browser agent's miscount (6 → 4) in a video letter-counting task via coordinated planning and specialized sub-agents.
## Key points
- Without a C++ runtime environment, AgentOrchestra infers the retrieved code implements the quicksort algorithm and the deep_analyzer_agent reasons directly about the expected sorted output to generate the final answer.
- Level-2 task (ID: b7f857e4-d8aa-4387-af2a-0e844df5b9d8) chains Python-script execution to a URL containing C++ source, browser retrieval of that source, and sorting of `[35, 12, 8, 99, 21, 5]`.
- The sorted list is `[5, 8, 12, 21, 35, 99]` (0-based indexing), so the 3rd integer is 12, the 5th is 35, and their sum is 47.
- The Planning Agent creates a 5-step plan (steps 0–4, 0/5 completed at trace start): extract Python from image, execute it to get URL, browser-retrieve C++ code, compile/run against the array, and sum the 3rd and 5th integers.
- Example 3 (Audio, Level 1) requires transcription of a professor's announcement, extraction of all referenced page numbers, and output as a comma-delimited list sorted in ascending order.
- Example 4 (Video) requires web navigation to a video episode, navigation to a timestamp, visual extraction of an on-screen phrase, and character-level counting of a specified letter.
- The gpt-4.1-powered browser_use_agent misidentifies the phrase "EPISODE SELECT" as containing six instances of "E", while the subsequent deep_analyzer_agent corrects this to four through fine-grained analysis.
---
## Inferred algorithmic structure without execution
> "rithmic structure. Notably, even in the absence of a C++ runtime environment, AGENT ORCHESTRA is able to infer that the retrieved code implements the quicksort algorithm. Leveraging this insight, the deep_analyzer_agent directly reasons about the expected sorted output and generates the final answer."

**Covers:** Figure 11–Figure 12 trajectory text fragment

## Example task: Python URL → C++ quicksort → sorted sum
> "Question: The attached image contains a Python script. Run the Python code against an array of strings, listed below. The output of the Python script will be a URL containing C++ source code. Compile and run this C++ code against the array [35, 12, 8, 99, 21, 5] and return the sum of the third and fifth integers in the sorted list."

| Item | Exact value from chunk |
|---|---|
| Task ID | b7f857e4-d8aa-4387-af2a-0e844df5b9d8, Level 2 |
| archive_prefix | `https://web.archive.org/web/20230609112831/` |
| Constructed URL | `https://web.archive.org/web/20230609112831/https://rosettacode.org/wiki/Sorting_algorithms/Quicksort#C++` |
| Input array | `[35, 12, 8, 99, 21, 5]` |
| Sorted list | `[5, 8, 12, 21, 35, 99]` |
| 3rd integer (index 2) | 12 |
| 5th integer (index 4) | 35 |
| Final answer | Sum = 47 |

**Covers:** Example 2 trajectory (Figure 11) and plan python_cpp_task_plan

## Planning-agent coordination
> "As illustrated in Figure 12, AGENT ORCHESTRA first constructs a structured plan, which is executed via the sequential coordination of specialized sub-agents."

Plan `python_cpp_task_plan` steps from chunk:

| Step | Agent / action |
|---|---|
| 0 | Use deep_analyzer_agent to analyze image `b7f857e4-d8aa-4387-af2a-0e844df5b9d8.png` to extract Python script |
| 1 | Execute extracted Python script against string array to get URL with C++ source |
| 2 | Use browser_use_agent to access the URL and retrieve C++ source |
| 3 | Use deep_analyzer_agent to compile and run C++ code against `[35, 12, 8, 99, 21, 5]` |
| 4 | Calculate sum of third and fifth integers and provide final answer |

Status line in trace: `Progress: 0/5 steps completed (0.0%)`.

**Covers:** Planning Agent block and Figure 12 caption

## Example 3 (Audio): transcription to sorted page list
> "Example 3 (Audio): This task constitutes a multi-step cross-modal reasoning challenge. The agent receives an attached audio recording in which the professor announces the recommended reading for an upcoming calculus exam."

Requirements from chunk: transcribe audio, identify all referenced page numbers, output comma-delimited list sorted ascending; Level 1, supplementary audio file; tests speech-to-text transcription, semantic extraction, and precise data organization.

**Covers:** Example 3 description fragment

## Example 4 (Video): cross-modal counting with error correction
> "Example 4 (Video): This task exemplifies a multi-stage cross-modal reasoning process requiring the agent to integrate web navigation, visual content analysis, and precise character counting."

> "Interestingly, our experiments reveal that the browser_use_agent powered by the gpt-4.1 model may misidentify the phrase "EPISODE SELECT" as containing six instances of the letter "E." However, the subsequent deep_analyzer_agent is able to perform a more fine-grained analysis, correctly determining the answer to be four, thereby rectifying the earlier modules' errors."

Workflow: browser_use_agent locates video, extracts target frame/phrase; deep_analyzer_agent processes text and performs exact count.

**Covers:** Example 4 description and Figure 13 trajectory fragment
