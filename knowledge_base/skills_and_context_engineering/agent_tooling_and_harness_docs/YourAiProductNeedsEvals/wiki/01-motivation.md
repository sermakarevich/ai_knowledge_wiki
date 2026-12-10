> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Motivation
**In one sentence:** Unsuccessful LLM products almost always lack robust evaluation systems, so success depends on iterating fast through evaluating, debugging and changing the system, and the author shows this through the Rechat/Lucy case study, starting with Level 1 unit tests (cheap assertions run on every code change).

## Key points
- Hamel (who led the team behind CodeSearchNet, a precursor to GitHub CoPilot) says unsuccessful LLM products "almost always share a common root cause: a failure to create robust evaluation systems."
- Vibe checks are useful but not enough; product evals tailored to users' tasks measure something different from general model benchmarks.
- Success hinges on iteration speed across three activities: evaluating quality (tests), debugging issues (logging and inspecting data), and changing behavior (prompt engineering, fine-tuning, code). Many people focus only on the third, which keeps their products at demo level.
- Lucy, Rechat's real estate AI assistant, plateaued after early prompt-engineering gains: fixing one failure caused others (whack-a-mole), visibility beyond vibe checks was limited, and prompts grew long and unwieldy.
- There are three evaluation levels: Level 1 unit tests, Level 2 model and human eval (including debugging), Level 3 A/B testing. Cost rises Level 1 < Level 2 < Level 3, which sets cadence: Level 1 on every code change, Level 2 on a set cadence, Level 3 only after significant product changes.
- Level 1 tests are assertions (like pytest) that must run fast and cheaply. They are organized by feature and scenario (e.g. Listing Finder: `len(listing_array)` equal to 1, greater than 1, equal to 0) plus generic ones (e.g. a regex asserting no UUID is exposed in the output).
- Test inputs can be generated synthetically with an LLM (Rechat prompt: "Write 50 different instructions…"), without waiting for production data. A good sign is the model struggling to pass them.
- Unlike traditional unit tests, a 100% pass rate is not required; the pass rate is a product decision. Rechat has hundreds of such tests, runs them in CI, and tracks results over time in Metabase.

---

## Motivation
- Author's background: led the team that created CodeSearchNet, a precursor to GitHub CoPilot.
- Claim: "I've found that unsuccessful products almost always share a common root cause: a failure to create robust evaluation systems."
- "To know whether your AI product is working, you need a way to measure success beyond vibe checks (which are useful, but not enough)."

## Iterating Quickly == Success
Like software engineering, success with AI hinges on how fast you can iterate. Processes and tools are needed for:

1. Evaluating quality (ex: tests).
2. Debugging issues (ex: logging & inspecting data).
3. Changing the behavior of the system (prompt eng, fine-tuning, writing code).

Doing all three well creates a virtuous cycle that separates great from mediocre AI products. Streamlining evaluation makes the other activities easy, like tests in software engineering: up-front investment, massive long-term dividends.

## Case Study: Lucy, A Real Estate AI Assistant
- Rechat is a SaaS application for real estate professionals (contracts, listing search, creative assets, appointments). Its thesis: do everything in one place instead of context switching between tools.
- Lucy is a conversational interface that removes the need to click, type and navigate the software.
- Early progress came from prompt engineering, then performance plateaued as Lucy's surface area grew. Symptoms:
  - Fixing one failure mode caused others to emerge (whack-a-mole).
  - Limited visibility into effectiveness across tasks beyond vibe checks.
  - Prompts expanded into long, unwieldy forms trying to cover edge cases and examples.
- Fix: a systematic approach to improving Lucy centered on evaluation. The author notes the diagram is a best-faith mental model; in reality the process is non-linear.

## The Types Of Evaluation
"Eval and Curation" sits at the center of the diagram (highlighted yellow); spend most time making evaluation robust and streamlined.

| Level | Type | Typical cadence (author) |
|---|---|---|
| 1 | Unit tests | Every code change |
| 2 | Model & human eval (includes debugging) | Set cadence |
| 3 | A/B testing | Only after significant product changes |

- Cost: Level 3 > Level 2 > Level 1.
- Conquer a good portion of Level 1 before model-based tests, which need more work and time.
- No strict formula for when to introduce each level; balance fast user feedback, user perception and product goals.

## Level 1: Unit Tests
- Unit tests for LLMs are assertions, organized for reuse beyond testing: data cleaning and automatic retries (using the assertion error to course-correct during inference).
- They must run fast and cheaply. If assertions are hard to think of, examine traces and failure modes, and use an LLM to brainstorm.

### Step 1: Write Scoped Tests
Break the LLM's scope into features and scenarios. Example feature: Listing Finder, a function call answering e.g. "Please find listings with more than 3 bedrooms less than $2M in San Jose, CA". The LLM turns this into a CRM query; the assertion checks the result count.

| Scenario | Assertion |
|---|---|
| Only one listing matches user query | `len(listing_array) == 1` |
| Multiple listings match user query | `len(listing_array) > 1` |
| No listings match user query | `len(listing_array) == 0` |

Generic test example (`noExposedUUID`): strip text inside double curly braces, then regex-search for UUIDs and expect zero matches ("Exposed UUIDs found" on failure). CRM results contain fields like UUIDs that must not surface; the prompt tells the LLM not to include them and a regex asserts it.

"Rechat has hundreds of these unit tests", updated as new failures appear. Many outgrow them, "but it is essential not to skip this step!"

### Step 2: Create Test Cases
- Generate inputs that trigger every scenario, often synthetically with an LLM. Rechat's contact prompt asks for 50 instructions to create contacts, each paired with a second instruction to look the contact up (returned as JSON pairs).
- Run the first input to create the contact, then the second to fetch it; if the CRM does not return exactly 1 result, creating or fetching failed. Generic assertions (e.g. no UUIDs) also apply.
- Keep updating tests from human evaluation and debugging; make them as challenging as possible while representing real user interactions.
- No need to wait for production data: guess usage, or let a small set of users refine the synthetic data strategy.
- "One signal you are writing good tests and assertions is when the model struggles to pass them" (those failures can later be addressed with e.g. fine-tuning).
- "Your pass rate is a product decision, depending on the failures you are willing to tolerate."

### Step 3: Run & Track Your Tests Regularly
- Rechat runs Level 1 tests via CI (GitHub Actions, GitLab Pipelines, etc.); tooling is nascent and evolving fast.
- Advice: pick the least-friction orchestration in your stack; start simple and reuse your existing analytics system.
- Track results over time, and keep metrics plus versions of tests/prompts outside the CI system for analysis.
- Rechat uses Metabase; the dashboard screenshot shows a particular error's prevalence in Lucy before vs after it was fixed.

## Level 2: Human & Model Eval (start)
After a solid Level 1 foundation, move to validation that assertions alone cannot do. Prerequisite: log your traces (continued in the next chunk).

**Covers:** Motivation through the start of "Level 2: Human & Model Eval" (Iterating Quickly, Lucy case study, types of evaluation, Level 1 steps 1–3)
