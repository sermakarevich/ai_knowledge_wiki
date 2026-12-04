[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Looking for the Presence of These Things
**In one sentence:** When opening a new language, ask four presence/divergence questions — static vs dynamic type system, constructs yours lacks, behavior divergences, and real production idioms — to build a mental model first and pick up syntax in days, flipping to paradigm-first order when crossing major paradigm boundaries.
## Key points
- The static-vs-dynamic type system answer predicts language behavior and whether errors surface early (compile time) versus late (runtime).
- Only constructs the new language has that yours does not deserve deep study; everything that maps directly to known constructs can be skimmed.
- Semantic divergence points from prior expectations are where study time belongs because they are where bugs will come from.
- Production code written by experienced developers surfaces idioms faster than documentation.
- Syntax-first learning caps at code that compiles — variables, loops, classes — but leaves no feel for what the language is good at, what patterns it encourages, or what assumptions it makes.
- Building the constructs/type-system/semantics/idioms mental model first makes syntax fill in naturally as ideas already understood are expressed in new notation, so fitting code comes from the start and syntax arrives in days by writing.
- Same-paradigm moves (e.g., Java → Kotlin) stay smooth, while Java → Haskell (Imperative → Pure Functional), Python → Prolog (Imperative → Logic), and C → Erlang (Sequential → Actor Model / Concurrent) change the computational worldview so constructs feel alien.
- When paradigm distance is wide the order must flip to paradigm first, constructs second, syntax last — learning Haskell's typeclasses before pure functions is like studying luxury car features before understanding that engines exist.
---
## Looking for the Presence of These Things
**Covers:** Applying the four lenses as questions

When first opening a new language, the useful questions are:

- "Does this language have a static type system or a dynamic one? That one answer tells you a lot about how the language will behave and what kind of errors you will catch early versus late."
- "What constructs does this language have that mine does not? Those are the things worth spending real time on. Everything that maps directly to what you already know you can skim."
- "Where does this language's behavior diverge from what I expect? Those divergence points are the semantics worth studying. They are where the bugs will come from."
- "What does production code in this language actually look like? Reading real code written by experienced developers surfaces the idioms faster than any documentation."

"You do not need to study all four exhaustively. You need to be aware enough of them to know what questions to ask and where to focus your attention."

## Why It Is Faster Than Syntax-First
**Covers:** Mental-model-first vs syntax-first outcomes

"Syntax-first learning gives you the ability to write code that compiles. That is its ceiling. You can declare variables, write loops, define classes. But you have no feel for the language. You do not know what it is good at, what patterns it encourages, or what assumptions it makes about how you will use it."

"Learning through constructs, type system, semantics, and idioms gives you a working mental model first. Once you have that, the syntax fills itself in naturally as you write code. You are not memorizing notation; you are expressing ideas you already understand in a new notation. That is a fundamentally faster process."

"The developer who learns syntax first spends weeks writing code that works but does not fit the language. The developer who builds the mental model first writes code that fits from the start, and picks up the syntax in days just by writing."

## The Paradigm Caveat: When the Worldview Changes
**Covers:** Same-paradigm vs cross-paradigm transitions

"When moving between languages in the same paradigm, the transition is smooth. However, crossing a major paradigm boundary fundamentally changes the game":

- "Java → Haskell (Imperative → Pure Functional)"
- "Python → Prolog (Imperative → Logic)"
- "C → Erlang (Sequential → Actor Model / Concurrent)"

"In these cases, the constructs themselves feel alien because they rest on an entirely different computational worldview. Attempting to learn Haskell's typeclasses before understanding pure functions is like studying the luxury features of a car before understanding that engines exist. When the paradigm distance is wide, the learning order must flip: paradigm first, constructs second, syntax last."

## Internalizing a Paradigm Shift
**Covers:** Functional, Logic, and Actor worldviews

"Mastering a new paradigm requires absorbing the core rules that govern how the language approaches problems":

- "The Functional Worldview — functions are treated as first-class values that can be stored and passed. Immutability is the default state, shared state is eliminated, and computation is viewed as a series of data transformations rather than state mutations."
- "The Logic Worldview — programming becomes a matter of describing what is true, rather than writing step-by-step execution instructions. The runtime engine handles computation via search."
- "The Actor Worldview — concurrency is treated as the foundational mental model rather than an optimization detail. Isolated processes share absolutely no state, communicating entirely through asynchronous messages where system failure is expected and explicitly designed for."

## Choosing a Learning Order Based on the Situation
**Covers:** Optimal learning order by language relationship

| Relationship | Optimal Learning Order |
|---|---|
| Same paradigm, different language (e.g., Java → Kotlin) | Constructs → Standard library → Syntax |
| Adjacent paradigm (e.g., Java → Scala) | Core paradigm shifts → Constructs → Syntax |
| Different paradigm (e.g., Java → Haskell) | Paradigm → Mental model → Constructs → Syntax |
| First language ever | Syntax → Basic constructs → Paradigm gradually |
