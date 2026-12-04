> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Syntax is boring: A mental model to learning a new programming language fast! - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen mo — In Plain Language

## What is this about?

This piece argues that memorizing syntax is the slowest way to learn a new language.

Syntax is just notation: where brackets go, how you declare a variable, what keywords look like.
What actually matters is the mental model underneath: what the language gives you,
how it behaves when it runs, and what experienced users reach for by default.

The proposed lens has four parts:

- The type system: the rules about what kind of data each thing is.
- The constructs: the building blocks for behavior, memory, and everyday tasks.
- The semantics: what the code really does when it runs, even when it looks familiar.
- The idioms: the preferred patterns the community uses to solve common problems.

Learn those first, and syntax fills in by itself in days just by writing.
Learn syntax first, and you can write code that compiles but never quite fits.

For big jumps between very different kinds of languages, add one more step first:
understand the new paradigm before anything else.

## Why does it matter?

Because syntax-first learning has a low ceiling.

It teaches you variables, loops, and classes, but not what the language is good at,
what patterns it encourages, or what assumptions it makes about how you will work.
So you spend weeks writing code that works but looks foreign to everyone else.

A mental-model-first approach is faster and safer:

- You know early what the language guarantees and where errors will surface.
- You know where the traps are, so you avoid whole categories of bugs.
- Your code fits the language from the start and is readable to its community.
- You can skim everything that maps directly to a language you already know.

In short: stop asking "how do I write this?" and start asking
"what does this language give me, how does it behave, and what does it expect of me?"

## How does it work?

Work through five moves, using a language you know as the reference point.

**1. Start with the type system.**

Ask five diagnostic questions: is it checked at compile time or runtime?
How much does the compiler infer for you? How is missing data (null) handled?
How do generics and variance work? How is reuse across types supported?

Example: Java checks types at compile time, so putting text into an integer
refuses to build. Python checks at runtime, so the crash waits until that line runs.
Kotlin is still checked at compile time, but infers most types,
so `val age = 30` is an integer without you writing it out.

**2. Survey what the language provides.**

Look at behavioral, memory, and library building blocks, because they reveal
what the language was designed to do well.

Example: Java passes behavior through a functional interface, while Kotlin treats
a function type like `() -> Unit` as a plain type. Java `static` becomes a Kotlin
`companion object`. Java `volatile` becomes `@Volatile`. Java `Optional` and most
`Stream` use become nullable types and collection extensions in Kotlin.

Only study deeply what your old language lacks. Skim the rest.

**3. Look past similar syntax to different behavior.**

Same-looking code can do different things. Those divergence points deserve study
because that is where bugs come from.

Three classic examples from Java to Kotlin:

- Shared state: `static` in Java and `companion object` in Kotlin both mean the
  value belongs to the class, not to each object, so two counters still print `2`.
- Missing data: any Java reference can be empty and crash at runtime, while Kotlin
  writes it in the type — `String` can never be empty, `String?` can — and forces
  handling with `?.` at compile time.
- Passing arguments: Java always copies — the value for simple numbers, the pointer
  for objects — so adding to a list affects the original but replacing the whole
  list does not. Kotlin keeps the same rule but shows intent with `MutableList`.

**4. Learn the idioms from real code.**

Idioms are the default solutions experienced developers prefer. They are not the only
way, but non-idiomatic code signals "newcomer" even when it runs.

Examples: join strings with `String.join` instead of loop concatenation, transform
lists with `users.map { it.name }` instead of manual loops, collapse nested empty
checks into `user?.address?.city`, configure a fresh object with `apply { ... }`.
The fastest source is production codebases, not documentation.

**5. Adjust the order when the worldview changes.**

Within one family, such as Java to Kotlin, the order is: building blocks,
then everyday library, then syntax. Across distant families, learn the paradigm
first, then building blocks, then syntax last.

## Where can this be used?

- Same family, new dialect: Java to Kotlin. Most ideas map directly. Focus on what
  is missing (data classes), different (null in the type), or brand new (scope
  functions like `apply` and `let`).
- Neighboring family: Java to Scala. Learn the core paradigm shifts first,
  then the new building blocks, then syntax.
- Distant family: Java to Haskell, Python to Prolog, C to Erlang. The basic picture
  of computation changes — pure transformations, describing truths for search,
  or isolated actors passing messages — so paradigm comes first.
- Very first language ever: the order reverses. Start with syntax and basic blocks,
  and let the bigger picture form gradually through practice.

The rule of thumb: the wider the paradigm gap, the earlier paradigm comes in line.

## Conclusions & takeaways

- Syntax is notation. The mental model — rules, blocks, behavior, habits — is the language.
- Start with the type system: it predicts guarantees, pitfalls, and vocabulary.
- Study only what is new or divergent; skim everything that maps one-to-one.
- Behavior divergences are where bugs hide. Learn them upfront.
- Read production code to absorb idioms; write fitting code from day one.
- Model first, syntax by writing: fitting code in days beats compiling code in weeks.
- Crossing paradigms? Flip the order: paradigm first, blocks second, syntax last.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Static typing | The checker verifies data kinds before the program runs; mistakes refuse to build. |
| Dynamic typing | Data kinds are checked while the program runs; mistakes crash only when reached. |
| Type inference | The checker fills in types you did not write, still before the program runs. |
| Generics | One piece of logic that works for many data kinds without copy-paste versions. |
| Variance | Rules for when a container of one kind counts as a container of another kind. |
| Polymorphism | One interface or implementation handling many data kinds safely. |
| Semantics | What the code actually does when it runs, as opposed to how it looks. |
| Idiom | The preferred, community-standard way to solve a recurring problem. |
| Companion object | Kotlin's replacement for Java `static`: shared state living on the class itself. |
| Nullability | Whether "no value" is allowed, and whether the checker tracks it in the type. |
| Paradigm | The basic worldview of computation, such as step-by-step, functional, logic, or actors. |
