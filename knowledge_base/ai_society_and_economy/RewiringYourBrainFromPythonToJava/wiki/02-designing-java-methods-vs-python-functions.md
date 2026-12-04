[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Designing Java Methods vs Python Functions
**In one sentence:** Designing Java methods is almost nothing like designing Python functions because static typing, ordered parameters, overloading instead of defaults/keywords, weak lambdas, and single declared return types force a different way of decomposing problems.
## Key points
- Java is static-typed, so a variable's data type is locked in at declaration and callers must pass exactly those data types in exactly the signature order, which reduces flexibility but also reduces misuse.
- Python supports unordered keyword arguments, passing functions as arguments, and default values for optional parameters, exemplified by `def multiply(a, b, c=1): return a * b * c`, none of which transfer directly to Java.
- Java handles same-name methods with different parameter lists only via overloading, which requires writing a separate method version for each supported sequence of data types.
- Overloaded same-name methods are not otherwise linked: Java checks the passed data types, finds a method defined for that exact sequence, and calls it.
- There are no true default parameter values in Java: to provide a default you must overload the method and drop the default-value parameter from the list.
- Method signatures are distinguished by parameter data types, not variable names, so two `getArea(double)` versions cannot coexist even if one names the parameter `length` and the other `width`.
- Java's lambda support is described as "a far cry from functional programming," so attempting a functional-style solution in this object-oriented language invites disaster.
- Java methods declare exactly one return type in advance, whereas Python's apparent multi-value `return 1, 2, 3` actually returns one `tuple` object (`<class 'tuple'>`); in Java you must always know what your methods return.
---
## Strict, ordered, typed signatures
Java's strictness makes method calls "unruly pretty quickly" compared to Python's functional side with "unordered keyword arguments," passing functions, and "default values for optional parameters."

| Python | Java rule |
|---|---|
| `def multiply(a, b, c=1): return a * b * c` is totally valid | Static typing locks in the data type at declaration; callers must pass values of exactly that data type in exactly the same order as the method signature |

> "While this reduces flexibility, it also reduces misuse of your code."

**Covers:** Section 5, strict signatures and keyword/default/function arguments
## Overloading instead of flexibility
Java supports same-name methods with different parameter lists only through overloading:

> "Java handles this via overloading, which requires you to write a different version of the method to handle each sequence of data types you want to support as a parameter list."

> "Java checks the data types you passed, sees if there is a method defined for handling that sequence of data types, and calls that method––methods with the same name and different parameters aren't really linked in any other way."

Default values follow the same mechanism:

> "And if you want to provide a default value for one of your parameters? You have to overload that method and drop the default-value parameter from the list."

**Covers:** Section 5, overloading and default values
## Signatures keyed on types, not names
Because "signatures are defined by the data types in the parameter list instead of the name of the variable," Python-style default-argument thinking breaks:

```java
public static double getArea(double length, double width){
    return length * width;
}
```

Adding two single-`double` overloads fails:

```java
public static double getArea(double length) {
    return length * 10;
}
public static double getArea(double width) {
    return width * 5;
}
```

> "Both of these methods are called getArea and both expect a double, so when you call getArea(12.3);, Java does not know which path to go down."

**Covers:** Section 5, `getArea` type-vs-name example with `12.3`, `* 10`, and `* 5`
## Lambdas and single return types
Functional carryover is limited:

> "while Java does have some support for lambda expressions, they're a far cry from functional programming, and attempting to think through a functional solution in an object-oriented language is begging for disaster."

On returns:

> "Oh, and return types? Java limits you to one––and you have to specify the data type when you write the method, which requires you to know what you want to return well in advance."

Python's apparent multiple return values are a single object:

```python
def get_stuff():
   return 1, 2, 3
x, y, z = get_stuff()
```

```python
>>> type(get_stuff())
<class 'tuple'>
```

> "You can be surprisingly productive in Python without ever knowing this fact, but in Java you always have to know what your methods are returning."

**Covers:** Section 5, lambdas and return types
