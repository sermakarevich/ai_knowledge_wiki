> [[index|Wiki]] | [[summary|Summary]]
# Syntax is boring: A mental model to learning a new programming language fast! - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen mo — Digest
## 1. [[wiki/01-type-system|The Type System]]
**In one sentence:** Learn the type system first — whether types are checked at compile time or runtime, how much is inferred, how null is handled, and how generics/polymorphism work — because that map of guarantees, pitfalls, and vocabulary makes the rest of the language faster to learn and safer to use.
## Key points
- A type system is the set of rules telling the compiler or runtime what kind of data something is and what is allowed with it, catching misuse before it becomes a runtime crash (e.g. a function expecting Boolean cannot return int; a List variable cannot take a HashMap).
- Static typing (Java) checks every variable's type at compile time so assigning a String to an int refuses to build, while dynamic typing (Python) checks at runtime so `age + 1` only crashes when that line executes.
- Type inference is still static typing: Kotlin `val age = 30` infers Int and `val name = "Alice"` infers String with the type fixed at compile time; Java added only limited inference with `var` in Java 10, while Kotlin uses inference as the default with less ceremony and the same safety.
- Polymorphism lets one implementation operate on different types: Java generics replace redundant `findMax(int[])` / `findMax(double[])` overloads with a single `<T extends Comparable<T>> T findMax(T[] arr)`, and Kotlin is more expressive still via extension functions and sealed classes while staying type-safe.
- Grasping the system early tells you what the language guarantees (Kotlin or Rust versus Python), surfaces pitfalls on day one (Java primitive vs reference types, boxing/unboxing, null on Integer vs int; Kotlin nullability in the type with `String` vs `String?`; Rust with no null at all), and gives vocabulary (generics, variance, sealed classes, inference) that makes other constructs look like deliberate design decisions.
- Five diagnostic questions map any new type system against a known language: statically or dynamically typed, how much inference, how null is handled, whether/how generics and variance work, and how polymorphism is supported.
## 2. [[wiki/02-behavioral-functional-constructs|Behavioral & Functional Constructs]]
**In one sentence:** Behavioral, memory, and library constructs plus semantics and idioms reveal a language's philosophy, so mapping Java behavior to Kotlin equivalents builds an accurate mental model faster than memorizing syntax.
## Key points
- Java lambdas require a functional interface to work against, while Kotlin treats function types (e.g. `() -> Unit`) as first-class citizens in the type system.
- Java `static` becomes Kotlin `companion object` with `const val`/`var`, `synchronized` exists in both, and Java `volatile`/`transient` become Kotlin annotations `@Volatile`/`@Transient`.
- Kotlin replaces Java ceremony with string templates (`"Hello, $name!"`), nullable types instead of `Optional`, and collection extensions instead of most `Stream` use.
- `static` semantics means the field belongs to the class and is shared across all instances, so the chunk's `Counter` example prints `2` in both Java (`Counter.count`) and Kotlin (`Counter.count` via `companion object`).
- Null semantics differ in timing: Java allows any reference to be null and fails with `NullPointerException` at runtime, while Kotlin makes nullability part of the type (`String` vs `String?`) and fails at compile time unless handled with `?.`.
- Java passes everything by value — primitives copy the value, objects copy the reference — so `list.add()` mutates the original but `list = new ArrayList<>()` does not; Kotlin keeps JVM semantics but exposes mutability in the type (`MutableList` vs `List`).
- Idiomatic code uses the language's intended constructs: `String.join`/`stream().collect(Collectors.joining)` over loop concatenation, `users.map { it.name }` over manual loops, `user?.address?.city` over nested null checks, and `User().apply { ... }` for configuration.
- Constructs, type system, semantics, and idioms are "not a curriculum" but "a lens" for pattern recognition: map what you know in Java to Kotlin and note what is missing, different, or genuinely new.
## 3. [[wiki/03-looking-for-presence-of-these-things|Looking for the Presence of These Things]]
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
## The argument in five moves
1. Start with the type system — static vs dynamic, inference, null handling, generics and polymorphism — because it maps what the language guarantees and where its pitfalls lie.
2. Survey what the language provides through behavioral, memory, and library constructs, since those choices reveal what it was designed to do well.
3. Look past similar-looking syntax to divergent semantics — shared static state, null timing, pass-by-value references — because divergences are where bugs come from.
4. Learn the idioms the community reaches for by default and read real production code, so new code fits the language instead of translating old habits.
5. Apply the four presence/divergence questions to build the mental model first and let syntax fill in by writing, flipping to paradigm-first order when crossing wide paradigm boundaries.
