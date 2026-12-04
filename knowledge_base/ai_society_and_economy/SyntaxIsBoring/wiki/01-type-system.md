> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# 1. The Type System
**In one sentence:** Learn the type system first — whether types are checked at compile time or runtime, how much is inferred, how null is handled, and how generics/polymorphism work — because that map of guarantees, pitfalls, and vocabulary makes the rest of the language faster to learn and safer to use.
## Key points
- A type system is the set of rules telling the compiler or runtime what kind of data something is and what is allowed with it, catching misuse before it becomes a runtime crash (e.g. a function expecting Boolean cannot return int; a List variable cannot take a HashMap).
- Static typing (Java) checks every variable's type at compile time so assigning a String to an int refuses to build, while dynamic typing (Python) checks at runtime so `age + 1` only crashes when that line executes.
- Type inference is still static typing: Kotlin `val age = 30` infers Int and `val name = "Alice"` infers String with the type fixed at compile time; Java added only limited inference with `var` in Java 10, while Kotlin uses inference as the default with less ceremony and the same safety.
- Polymorphism lets one implementation operate on different types: Java generics replace redundant `findMax(int[])` / `findMax(double[])` overloads with a single `<T extends Comparable<T>> T findMax(T[] arr)`, and Kotlin is more expressive still via extension functions and sealed classes while staying type-safe.
- Grasping the system early tells you what the language guarantees (Kotlin or Rust versus Python), surfaces pitfalls on day one (Java primitive vs reference types, boxing/unboxing, null on Integer vs int; Kotlin nullability in the type with `String` vs `String?`; Rust with no null at all), and gives vocabulary (generics, variance, sealed classes, inference) that makes other constructs look like deliberate design decisions.
- Five diagnostic questions map any new type system against a known language: statically or dynamically typed, how much inference, how null is handled, whether/how generics and variance work, and how polymorphism is supported.
---
## What a type system is
**Covers:** definition and why it matters (chunk section "1. The Type System")

Think of a type system as "a set of rules that tells the compiler or runtime what kind of data something is, and what you are and are not allowed to do with it." The chunk calls it:

> "It is the grammar of a programming language."

It enforces correct usage across variables, functions, and other constructs. Concrete rule from the chunk:

> "if a function expects a Boolean, you cannot return an int. If a variable is declared as a List, you cannot assign a HashMap to it."

Beyond preventing errors, the chunk claims type systems make code "more readable, more maintainable, and more reliable," which matters especially in large-scale development with many developers on one codebase. Without the rules, "you'll constantly fight the compiler or face strange bugs."

## Static, Dynamic, and Type Inference
**Covers:** chunk subsection "Static, Dynamic, and Type Inference"

| Approach | When checked | Example language | Mechanism in chunk |
|---|---|---|---|
| Static typing | compile time; compiler knows every variable's type before run | Java | `int age = "thirty";` is a compiler error, caught before runtime; assigning String to int refuses to build |
| Dynamic typing | runtime, not compile time | Python | `age = "thirty"; age + 1` has no error until that line runs, then it crashes; flexibility with late-surfacing risk |
| Type inference | compile time (still static); compiler deduces the undeclared type from the value | Kotlin (extensively); Java limited `var` since Java 10 | `val age = 30` infers Int; `val name = "Alice"` infers String; "less ceremony, same safety" moving Java to Kotlin |

Verbatim distinction from the chunk:

> "This is not dynamic typing. The type is still fixed and checked at compile time; the compiler just deduces it from the value."

## Polymorphism
**Covers:** chunk subsection "Polymorphism"

Polymorphism is "the ability for functions and methods to operate on different types without redundancy" — write the logic once and let the type system handle the variation.

Java mechanism — generics:

```java
// without polymorphism - redundant
int findMax(int[] arr) {...}
double findMax(double[] arr) {...}
// with generics — one implementation, works for any comparable type
<T extends Comparable<T>> T findMax(T[] arr) {...}
```

Kotlin note from the chunk: "this becomes even more expressive. The type system is richer, and combined with extension functions and sealed classes, you can write highly general code that is still completely type-safe."

## Why Grasping the Type System Early Matters
**Covers:** chunk subsection "Why Grasping the Type System Early Matters"

Three reasons given, paraphrased closely with the chunk's mechanisms:

1. It tells you what the language can and cannot guarantee — "a language with a strong static type system like Kotlin or Rust is giving you a very different set of promises than Python," shaping function design, error handling, and data structure.
2. It surfaces common pitfalls immediately — Java primitive vs reference distinction causing "boxing and unboxing, null references on Integer vs int"; Kotlin puts "nullability is part of the type system itself, so the entire class of null pointer exceptions that Java developers spend years navigating is addressed at the language design level."
3. It gives you a vocabulary for the rest of the language — "Generics, variance, sealed classes, type inference. These concepts connect to each other," so constructs that look arbitrary start to make sense as deliberate design decisions.

## How to Identify What a Language Offers in Terms of Type System
**Covers:** chunk subsection "How to Identify What a Language Offers in Terms of Type System" (five questions)

When approaching a new language from a known one, ask:

| Question | Reference answers in chunk |
|---|---|
| Is it statically or dynamically typed? | First fork: tells whether errors surface at compile time or runtime and shapes the whole workflow |
| Does it have type inference? If so, how much? | Kotlin infers almost everything; Java infers sparingly; affects verbosity and how much the compiler does for you |
| How does it handle null? | Java allows null on any reference type and trusts you to check; Kotlin encodes it (`String` cannot be null, `String?` can); Rust has no null at all; reveals philosophy |
| Does it support generics? How does it handle variance? | Variance is the relationship between generic types when type parameters are in a subtype relationship; Java uses wildcards at the call site, Kotlin uses `in` and `out` at the declaration site — different mechanism, same problem |
| Does it support polymorphism through the type system? How? | Through inheritance, interfaces, generics, or something else like type classes in Haskell |

Closing verbatim claim:

> "Answering these questions about a new language, using your existing language as the reference point, gives you a working map of the type system in a short amount of time. That map then makes every other construct in the language easier to understand."
