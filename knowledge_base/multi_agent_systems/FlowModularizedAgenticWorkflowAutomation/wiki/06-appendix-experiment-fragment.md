> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Experiment Setups: LaTeX Beamer, Gobang, Website, and LLM Variation
**In one sentence:** This appendix chunk specifies the task prompts, configurations, and 0/1-averaged evaluation metrics for LaTeX Beamer writing, Gobang game development, and ICLR2025 website design, plus two LLM-variation studies on workflow updates and performance.
## Key points
- LaTeX Beamer task is a 2-hour, ~30-page lecture-slides prompt covering reinforcement-learning algorithms with motivation, problem, intuitive solution, and detailed mathematical equations, tested in 5 configurations varying page count (30 vs 20) and required components (equations vs pseudocode vs motivation plus intuitive solution only).
- Beamer evaluation uses 3 binary metrics — Compilable (1 if LaTeX compiles to valid Beamer, else 0), Completeness (1 only if all required components present, else 0), and Page Limit (adherence to specified limits) — averaged and shown as percentage.
- Gobang task requires a game with naive AI and UI that ends on win or full board, indicates whose turn it is, announces the winner, and lets the user play black or white, developed via parallelism over game logic, AI move generation, and UI design, averaged over five trials.
- Gobang evaluation uses 3 binary metrics — Compilable (no terminating errors), Interactable (1 only if both user and AI movement work), and Game Rule (1 for correct termination on five aligned pieces) — averaged into a percentage.
- Website task requires an ICLR2025 site (April 27–May 1, 2025, San Francisco, California, United States, organized by the International Association for Learning Representations) with example HTML per section plus sample CSS, comprehensive schedule, and venue section with map, testing coordination over UI, functionality, and design guidelines.
- Website evaluation uses 3 binary metrics — Compilable (HTML renders, else 0), Basic Information (conference name, date, location, organizer all present, else 0), and Sections (required sections including schedule and venue present, else 0).
- LLM-variation studies run each task five times: the updates study compares GPT-3.5-Turbo vs GPT-4o-mini on Initial Tasks, Changed Tasks, and Changed Ratio (changed/init), while the performance study runs GPT-3.5-Turbo across frameworks where Flow reaches 87% overall on Gobang versus 40% AutoGen, 53% MetaGPT, and 67% CAMEL.
---
## LaTeX Beamer writing setup
**Covers:** Appendix Beamer experiment (lecturer prompt, Configs 1–5, metrics) plus Figures 4–5 captions

Verbatim user prompt:

> "I am a lecturer teaching a machine learning course to research students, I am preparing lecture slides on various reinforcement learning algorithms."
> "Note that: 1). Given that the lecture duration is 2 hours, the slides should span approximately 30 pages. 2). For each reinforcement learning algorithm covered, the slides will include the following key components: the motivation behind the algorithm, the problem it aims to solve, an intuitive solution, and the detailed mathematical equations that underpin the method. 3). It is essential that the lecture is comprehensive and self-contained, providing students with a clear understanding of each algorithm from both a conceptual and technical perspective."

Configurations tested:

| Config | Slides | Required components |
|---|---|---|
| Config 1 | 30-slide | motivation, problem statement, intuitive solution, detailed mathematical equations |
| Config 2 | 20-slide | motivation, problem statement, intuitive solution, detailed mathematical equations |
| Config 3 | 30-slide | motivation, problem statement, intuitive solution, pseudocode |
| Config 4 | 20-slide | only motivation and intuitive solution |
| Config 5 | 30-slide | motivation, problem statement, intuitive solution, detailed mathematical equations |

Stated goal: "examine the framework's ability to follow specific instructions while generating over 20 and 30 slides in different scenarios."

Why suited: "requires not only text generation but also an understanding of formatting and presentation logic" and "serves as a comprehensive test of multitasking and reasoning capabilities"; structured LaTeX allows "rigorous assessment of the agent's ability to manage complex, multicomponent tasks."

Metrics:

1. Compilable: generated LaTeX compiles into valid Beamer or not (1/0).
2. Completeness: final presentation includes all required components like motivation, problem, intuitive solution, and equations; missing any scores 0.
3. Page Limit: adheres to specified page limits as outlined in the prompt.

Final result "is calculated as the average of these three scores and is shown as percentage."

Figure captions in chunk:

- Figure 4: "Ranking distribution for website design across different frameworks. The results indicate that our method (Flow) outperforms others by achieving the highest percentage of first-place rankings."
- Figure 5: "Ranking distribution for gobang game development across different frameworks. The results indicate that our method (Flow) outperforms others by achieving the highest percentage of first-place rankings."

## Gobang game development setup (B.2)
**Covers:** B.2 Experiment setup: Gobang Game Development

Verbatim user prompt:

> "I am developing a Gobang game that includes a naive AI and a user interface. The game should end when either a player wins or the board is completely filled. The user interface must clearly indicate whose turn it is and display a message when the game concludes, specifying the winner. Additionally, the user should have the option to play as either black or white stones."

Definition given: Gobang, also called "Five in a Row", is a strategy board game where two players take turns placing black and white pieces on a grid; objective is first to align five consecutive pieces horizontally, vertically, or diagonally.

Method note: assesses "ability to efficiently develop the game by utilizing parallelism to divide the development process into smaller, manageable tasks, such as game logic, AI move generation, and user interface (UI) design"; "We apply the same approach, taking the average score from five trials."

Metrics:

1. Compilable: code compiles without errors; any terminating error scores 0.
2. Interactable: properly supports both user and AI movements; 1 if both achieved, else 0.
3. Game Rule: ends correctly when five pieces are aligned; correct termination scores 1.

Each metric scored 0 or 1; final result is average turned into percentage for "efficiency, accuracy, and adaptability."

## Website design setup (B.3)
**Covers:** B.3 Experiment setup: Website Design

Verbatim user prompt:

> "I am designing a website for the International Conference on Learning Representations (ICLR2025), which will take place from April 27, 2025, to May 1, 2025, in San Francisco, California, United States. The conference is organized by the International Association for Learning Representations."
> "Note that: 1). For each section, I would like to see example HTML content. Additionally, a sample CSS stylesheet should be provided to style the website. The content must be professional, clear, and appropriate for an international academic conference. 2). The website should include all the provided details, including a comprehensive conference schedule and a section dedicated to the conference venue, featuring a map."

Purpose: evaluate "ability to handle complex tasks that require both flexible task coordination and effective problem solving" over "multiple interdependent steps, such as designing user interfaces, ensuring functionality, and adhering to specific design guidelines."

Metrics:

1. Compilable: HTML renders into functioning website (1) or cannot render (0).
2. Basic Information: verifies conference name, date, location, and organizer; missing any scores 0.
3. Sections: ensures inclusion of all required sections, with focus on schedule and venue as prompted; missing required part scores 0.

Framing: "real-world scenario involving intricate requirements" to observe "how well the frameworks could break down a large project into manageable components and coordinate efforts."

## How different LLM affect updates (B.4)
**Covers:** B.4 How Different LLM Affect Updates + Table 5

Setup: tests both GPT-4o-mini and GPT-3.5-Turbo on three tasks; each task run five times on different models; average taken as final outcome.

Definitions:

- Init task: "number of subtasks that need to be executed within the workflow after selecting the optimal workflow but before the execution begins."
- Average changed task: "number of subtasks in the original workflow that were updated after the execution of the workflow."
- Average changed ratio: average changed task divided by init task, "providing a more intuitive reflection of the proportion of subtasks that were updated."

Table 5: Update information on GPT-3.5-Turbo and GPT-4o-mini:

| LLM-Agent | Task | Initial Tasks (avg.) | Changed Tasks (avg.) | Changed Ratio (avg.) |
|---|---|---:|---:|---:|
| GPT-3.5-Turbo | Gobang Game Development | 7.8 | 3.4 | 44% |
| GPT-3.5-Turbo | Website Design | 7.2 | 4.8 | 66% |
| GPT-3.5-Turbo | LaTeX Beamer Writing | 6.2 | 4.4 | 71% |
| GPT-4o-mini | Gobang Game Development | 8 | 2.8 | 35% |
| GPT-4o-mini | Website Design | 7.2 | 3.4 | 47% |
| GPT-4o-mini | LaTeX Beamer Writing | 9.2 | 4.8 | 53% |

## How different LLM affect performance (B.5)
**Covers:** B.5 How Different LLM Affect Performance + Table 6 (GPT-3.5-Turbo, Gobang)

Setup: "used the GPT-3.5-Turbo model to conduct experiments on three tasks in different frameworks. Each task was executed five times" with "the same scoring matrix described above."

Table 6: Comparison of LLM-based multi-agent frameworks on Gobang Game Development with GPT-3.5-Turbo — Success Rate (%):

| Model | Compilable | Intractable [Interactable in text] | Game Rule | Overall Score |
|---|---|---:|---:|---:|
| AutoGen [26] | 80 | 20 | 20 | 40 |
| MetaGPT [8] | 80 | 20 | 40 | 53 |
| CAMEL [10] | 80 | 80 | 40 | 67 |
| Flow (Ours) | 100 | 100 | 60 | 87 |

Note: Table 6 header in chunk reads "Intractable" where B.2 text defines "Interactable"; values transcribed as printed.

**Covers:** Appendix Beamer prompt + Configs 1–5 and B.2 Gobang, B.3 Website, B.4 Updates (Table 5), B.5 Performance (Table 6); Figures 4–5 captions
