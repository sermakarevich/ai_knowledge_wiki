[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Behavioral & Functional Constructs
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
---
## Behavioral & Functional Constructs
**Covers:** Behavioral & Functional Constructs

> "These define how behavior is expressed and passed around."

| Language | Mechanism |
|---|---|
| Java | Lambda needs a functional interface, e.g. `Runnable r = () -> System.out.println("Hello");` |
| Kotlin | Function type is a direct type, e.g. `val greet: () -> Unit = { println("Hello") }`, `fun run(action: () -> Unit) = action()`, called as `run { println("Hello") }` |

> "Method references work similarly in both but Kotlin's are more flexible given the richer type system."

## Memory & Execution Constructs
**Covers:** Memory & Execution Constructs

> "These control where things live and how they behave at runtime."

| Java | Kotlin equivalent |
|---|---|
| `static` (`public static final String VERSION = "1.0";` in `class Config`) | `companion object` with `const val VERSION = "1.0"` in `class Config` |
| `synchronized` | `synchronized` exists in both |
| `volatile` / `transient` | Annotations `@Volatile` / `@Transient` |

> "static in Java becomes companion object in Kotlin, statics become actual objects with their own scope."

## Standard Library Constructs
**Covers:** Standard Library Constructs

> "Both languages treat certain standard library types as near language-level primitives."

| Construct | Java | Kotlin |
|---|---|---|
| String | `String greeting = "Hello, " + name + "!";` | `val greeting = "Hello, $name!"` via string templates |
| Collections (`List`, `Set`, `Map`, `Queue`), `Iterator`/`Iterable` | Present | Present, "generally requiring less ceremony" |
| `Optional` | Present | "Kotlin uses nullable types instead" |
| `Stream` | Present | "Kotlin has collection extensions that replace most stream use" |

## Why This Matters (constructs)
**Covers:** Why This Matters

> "The constructs a language gives you reflect what it was designed to do well."
> "Kotlin has data class, sealed class, and extension functions because it was designed to reduce boilerplate and model problems expressively."
> "Java's constructs reflect its object-oriented roots and its evolution over thirty years."
> "Learn the constructs and you learn the philosophy and that is what lets you write code that actually belongs in the language."

## Semantics
**Covers:** Semantics

> "Syntax is the grammar i.e. where the brackets go, how you declare a variable, what keywords look like. Semantics is what the code actually does when it runs."
> "Two languages can have similar syntax and completely different semantics, or different syntax and nearly identical semantics."

Semantics covers, per chunk:

- what happens to a variable when it goes out of scope
- whether a value is copied or referenced when passed to a function
- what a keyword actually does to memory
- when and how exceptions propagate

## Example 1: What static actually means
**Covers:** Example 1: What static actually means

Java: `static int count = 0` belongs to the class, shared across all instances; `Counter a = new Counter(); Counter b = new Counter(); System.out.println(Counter.count); // 2 — shared, not per instance`.

> "static means the field belongs to the class itself, not to any instance. Every object shares it."

Kotlin equivalent lives in a `companion object`:

- `class Counter { companion object { var count = 0 } valid: Int init { count++ id = count } }`, then `Counter(); Counter(); println(Counter.count) // 2`
- "Same semantic, shared state belonging to the type, not the instance; different construct."

## Example 2: Null semantics
**Covers:** Example 2: Null semantics

Java:

- `String name = null; // allowed — no type-level indication this is risky`
- `name.length(); // NullPointerException at runtime`
- "null can appear anywhere on a reference type, and the language will not stop you. The error surfaces at runtime."

Kotlin:

- `val name: String = null // compile error — String cannot be null`
- `val name: String? = null // allowed — the type explicitly permits null`
- `name.length // compile error — must handle null first`
- `name?.length // safe call — returns null if name is null`
- "Kotlin moves the null decision from runtime to compile time."

## Example 3: Pass by value vs pass by reference
**Covers:** Example 3: Pass by value vs pass by reference

> "Java passes everything by value. For primitives that means the value itself is copied. For objects it means the reference is copied; not the object."

| Java method | Effect |
|---|---|
| `void modify(List<String> list) { list.add("new item"); }` | "modifies the original — reference was passed by value" |
| `void reassign(List<String> list) { list = new ArrayList<>(); }` | "does nothing to the original — local copy of reference" |

> "Understanding this semantic prevents a specific category of bugs."

Kotlin:

- "Kotlin has the same semantics here because it runs on the JVM, but it adds val and var to make mutability intent explicit"
- `fun modify(list: MutableList<String>) { list.add("new item") // modifies original }`
- "The type MutableList vs List is now part of the semantic contract, whether something can be modified is visible at the call site."

## Why Semantics Matter When Learning a New Language
**Covers:** Why Semantics Matter When Learning a New Language

> "Semantics tells you how the language behaves; not how it looks."
> "If you only learn the syntax, you will write code that compiles but does not do what you expect."
> "When you understand the semantics of a language early, you stop being surprised by it."
> "Learning the semantics of a new language through the lens of a language you already know is one of the fastest ways to build an accurate mental model."
> "Those divergence points are where bugs come from, and knowing them upfront is a significant advantage."

## Idiomatic Usage
**Covers:** Idiomatic Usage

> "Idioms are the patterns an experienced developer in that language reaches for by default. Not the only way to do something, but rather, the preferred way."
> "Code that is non-idiomatic works but signals to anyone reading it that the author is new to the language."
> "The most useful exercise when learning idioms in a new language is to take something you would do naturally in your familiar language and ask: how does this community solve the same problem?"

## Example 1: Building a string with conditions
**Covers:** Example 1: Building a string with conditions

Non-idiomatic Java (C habits): `String result = ""; for (int i = 0; i < items.size(); i++) { result = result + items.get(i); // string concatenation in a loop }`.

Idiomatic Java:

- `String result = String.join(", ", items);`
- `String result = items.stream().collect(Collectors.joining(", "));`

> "Same output. The idiomatic version uses the tools the language provides rather than reimplementing them manually."

## Example 2: Transforming a list
**Covers:** Example 2: Transforming a list

| Style | Code |
|---|---|
| Non-idiomatic Java (C++ thinking) | `List<String> names = new ArrayList<>(); for (User user : users) { names.add(user.getName()); }` |
| Idiomatic Java | `List<String> names = users.stream().map(User::getName).collect(Collectors.toList());` |
| Idiomatic Kotlin | `val names = users.map { it.name }` |

> "All three produce the same result. The Kotlin version is the shortest not because of syntax alone but because Kotlin's collection extensions and lambda idioms are designed for exactly this pattern."

## Example 3: Null handling
**Covers:** Example 3: Null handling

Non-idiomatic Kotlin (Java thinking): `if (user != null) { if (user.address != null) { println(user.address.city) } }`.

Idiomatic Kotlin: `println(user?.address?.city)`.

> "The safe call operator is not just shorter. It is the construct Kotlin provides specifically for this pattern."

## Example 4: Scope functions
**Covers:** Example 4: Scope functions

> "Kotlin's scope functions: let, apply, run, also, with have no direct Java equivalent. They are idiomatic Kotlin for operating on an object within a contained scope."

Non-idiomatic Kotlin (Java thinking): `val user = User(); user.name = "Alice"; user.age = 30; user.email = "alice@example.com"; saveUser(user)`.

Idiomatic Kotlin: `val user = User().apply { name = "Alice" age = 30 email = "alice@example.com" }; saveUser(user)`.

> "apply runs a block on the object and returns the object itself. It is the idiomatic way to configure an object during construction."

## Why Idioms Matter / The Actual Point / Pattern Recognition
**Covers:** Why Idioms Matter When Learning a New Language; The Actual Point; The Real Benefit - Pattern Recognition

> "Learning idioms early does two things. First, it makes your code readable to other developers in that language."
> "The fastest way to pick up idioms is to find real codebases written by experienced developers in that language and read them."
> "The four things — constructs, type system, semantics, idioms, are not a curriculum. They are a lens."
> "The developer who learns a new language by reading the syntax guide is asking: how do I write this? The developer who uses these four lenses is asking: what does this language give me, how does it behave, and what does it expect of me?"
> "If you already know one language well, you already understand constructs, type systems, semantics, and idioms, you just know them in that language."
> "A developer who knows Java can look at Kotlin for a few hours and immediately map most of it. Classes exist. Interfaces exist. Generics exist. Null handling works differently. Static does not exist, companion object does. Data class is new. Sealed class is more powerful than Java's version. Scope functions have no equivalent."
> "That mapping, done through the lens of constructs, type system, semantics, and idioms, gives you an accurate picture of the language in a fraction of the time it would take to read through documentation linearly."

**Covers:** Language constructs pillar incl. behavioral and functional constructs plus semantics and idioms (Java/Kotlin examples).
