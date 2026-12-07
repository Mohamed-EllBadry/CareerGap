# Kotlin

**Track:** `kotlin`
**Type:** skill
**Source stats:** 153 content boxes, 55 content edges, 15 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to Kotlin

Kotlin is an open-source statically typed programming language that targets the JVM, Android, JavaScript, Wasm, and Native. Kotlin is an open-source, statically-typed programming language that supports both object-oriented and functional programming. It's des…

  - [Android Basics with Compose](https://developer.android.com/courses/android-basics-compose/course)
  - [Kotlin Docs](https://kotlinlang.org/docs/home.html)
  - [Teach Computer Science with Kotlin](https://kotlinlang.org/education/)
  - [Kotlin overview](https://developer.android.com/kotlin/overview)
  - +1 more

- **History of Kotlin**
  - Kotlin is a modern, statically typed programming language developed by JetBrains. It was initially conceived as a new language for the JVM, aiming to address some of the shortcomi…
  - [10 Years of Kotlin](https://kotlinlang.org/lp/10yearsofkotlin/past/)
  - [Kotlin | Wikipedia](https://en.wikipedia.org/wiki/Kotlin_%28programming_language%29)
- **Why Use Kotlin?**
  - Kotlin is a modern programming language that makes coding easier and more efficient. It's designed to be simple to learn and use, helping developers write cleaner and more reliabl…
  - [Kotlin FAQs](https://kotlinlang.org/docs/faq.html)
  - [Kotlin in 100 Seconds](https://www.youtube.com/watch?v=xT8oP0wy-A0)
- **Java Interoperability**
  - Kotlin is 100% interoperable with the Java programming language, and major emphasis has been placed on making sure that your existing codebase can interact properly with Kotlin. Y…
  - [Kotlin Comparison to Java](https://kotlinlang.org/docs/comparison-to-java.html)
  - [Calling Java from Kotlin](https://kotlinlang.org/docs/java-interop.html)
  - [Calling Kotlin from Java](https://kotlinlang.org/docs/java-to-kotlin-interop.html)
- **Setting up the Kotlin Environment**
  - Setting up the Kotlin environment involves installing the necessary tools and configuring your system to compile and run Kotlin code. This typically includes installing a Java Dev…
  - [Get started with Kotlin](https://kotlinlang.org/docs/getting-started.html#install-kotlin)
  - [Writing, Compiling, and Running Your First Kotlin Program](https://www.youtube.com/watch?v=bUm51_whyL8)
- **Type Checks & Casts** `(layout)`
  - Kotlin allows you to check the type of a variable at runtime using the `is` operator. This operator returns `true` if a variable is of a certain type. Furthermore, Kotlin's smart…
  - [Type checks and casts](https://kotlinlang.org/docs/typecasts.html)
  - [Navigating Kotlin’s Type System: A Guide to Type Checks and Casts with ‘is’ and ‘as’](https://medium.com/learn-to-earn/navigating-kotlins-type-system-a-guide-to-type-checks-and-casts-with-is-and-as-0368ae9e4337)

## 2. Code Organization

In pure Kotlin projects, the recommended directory structure follows the package structure with the common root package omitted. For example, if all the code in the project is in the `org.example.kotlin` package and its subpackages, files with the `org.exampl…

  - [Source code organization](https://kotlinlang.org/docs/coding-conventions.html#source-code-organization)
  - [Full 2025 Kotlin Crash Course For Beginners](https://www.youtube.com/watch?v=dzUc9vrsldM)

*No subtopics.*

## 3. Main Function

The `main` function serves as the entry point for a Kotlin program. When you execute a Kotlin application, the code within the `main` function is the first to be run. It's where the program's execution begins, and it typically orchestrates the overall flow an…

  - [Program Entry point](https://kotlinlang.org/docs/basic-syntax.html#program-entry-point)
  - [Kotlin Syntax](https://www.w3schools.com/kotlin/kotlin_syntax.php)

*No subtopics.*

## 4. Variables

Variables are named storage locations in a computer's memory that hold data. Think of them as containers that can store different types of information, like numbers, text, or boolean values (true/false). You give each variable a name so you can easily refer t…

  - [Variables](https://kotlinlang.org/docs/basic-syntax.html#variables)

- **Val vs Var**
  - In Kotlin, both `val` and `var` are used to declare variables, but they differ in mutability. A `val` variable is immutable, meaning its value cannot be changed after it's initial…
  - [Variables](https://kotlinlang.org/docs/basic-syntax.html#variables)
  - [Variable declaration](https://developer.android.com/kotlin/learn#:~:text=Kotlin%20uses%20two%20different%20keywords,variable%20whose%20value%20can%20change.)
  - [Learn Kotlin 02 Var vs Val Variables](https://www.youtube.com/watch?v=Klus0Uh40Lw)
- **Printing Data in Kotlin: print and println** `(layout)`
  - In Kotlin, `print` and `println` are fundamental functions used to display output to the console. The `print` function displays its argument without adding a newline character at…
  - [Print to the standard output](https://kotlinlang.org/docs/basic-syntax.html#print-to-the-standard-output)

## 5. Data Types in Kotlin

Kotlin, like other programming languages, uses data types to classify different kinds of values. These types define what operations can be performed on the data and how much memory it occupies. In Kotlin, everything is an object in the sense that you can call…

  - [Basic Types](https://kotlinlang.org/docs/basic-types.html)
  - [Data types in Kotlin](https://www.w3schools.com/kotlin/kotlin_data_types.php)

- **Type Inference**
  - Kotlin, a statically typed language, introduces type inference to enhance code readability and reduce redundancy, making coding simpler without losing type safety. With Kotlin typ…
  - [Type inference](https://kotlinlang.org/spec/type-inference.html)
  - [Understanding Kotlin Type Inference: What You Need to Know](https://www.dhiwise.com/post/understanding-kotlin-type-inference-what-you-need-to-know)
  - [How Type Inference Works in Kotlin](https://www.youtube.com/watch?v=Hyq_yho2JD8)

## 6. Comments

Comments are explanatory notes added to code to make it easier to understand. In Kotlin, you can add single-line comments using `//`. Anything after `//` on the same line is ignored by the compiler. For multi-line comments, you can use `/*` to begin the comme…

  - [Comments](https://kotlinlang.org/docs/basic-syntax.html#comments)

*No subtopics.*

## 7. Collections

Collections in Kotlin are structures that hold multiple items together. Think of them as containers for data. They can be lists of things, sets of unique items, or maps that pair keys with values. Kotlin provides built-in collection types like `List`, `Set`,…

  - [Collections](https://kotlinlang.org/docs/basic-syntax.html#collections)
  - [Collections Overview](https://kotlinlang.org/docs/collections-overview.html)
  - [Kotlin Collections](https://www.youtube.com/watch?v=NuuMC4mmzzQ)

- **Lists in Kotlin**
  - Lists in Kotlin are ordered collections of items. They can contain elements of the same type, and you can access these elements by their index (position) in the list. Kotlin provi…
  - [Lists](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-list/)
  - [Lists | Android](https://developer.android.com/codelabs/basic-android-kotlin-collections#2)
- **Sets in Kotlin** `(layout)`
  - Sets in Kotlin are unordered collections of unique elements. This means a set cannot contain duplicate values. Sets support basic operations like adding elements, removing element…
  - [Set](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-set/)
  - [Sets | Android](https://developer.android.com/codelabs/basic-android-kotlin-collections#3)
- **Maps in Kotlin** `(layout)`
  - Maps are data structures that store collections of key-value pairs, where each key is unique. They allow you to efficiently retrieve a value based on its associated key. Think of…
  - [Map](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-map/)
  - [Map Collection | Android](https://developer.android.com/codelabs/basic-android-kotlin-collections#4)
- **Read-Only vs. Mutable Collections**
  - Kotlin distinguishes between read-only and mutable collections. Read-only collections provide methods to access data but not to modify it, ensuring data integrity. Mutable collect…
  - [Collection Types](https://kotlinlang.org/docs/collections-overview.html#collection-types)
  - [Collection](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-collection/)
  - [MutableCollection](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-mutable-collection/)
  - +1 more
- **Iterators**
  - Iterators are objects that allow you to traverse through the elements of a collection (like a list or a set) one by one. They provide a way to access each item in the collection s…
  - [Iterators](https://kotlinlang.org/docs/iterators.html)
  - [Iterator](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-iterator/)
  - [Mastering Kotlin Iterators: A Complete Guide For Developers](https://www.dhiwise.com/post/mastering-kotlin-iterators-a-complete-guide-for-developers)
  - +1 more

## 8. Ranges

Ranges in Kotlin define an interval of values. You can create them using the `..` operator, for example, `1..5` creates a range from 1 to 5 (inclusive). Ranges are commonly used in `for` loops to iterate over a sequence of numbers or characters, and you can c…

  - [Ranges](https://kotlinlang.org/docs/ranges.html#range)
  - [Essential Insights into Kotlin Range: Syntax, Types, and Functions](https://www.dhiwise.com/post/essential-insights-into-kotlin-range-syntax-and-functions)

*No subtopics.*

## 9. Progressions

Progressions in Kotlin define a sequence of values within a specific range, typically with a defined step. They are most commonly used with numeric types like `Int`, `Long`, and `Char`. Progressions allow you to iterate over a series of numbers or characters…

  - [Progression](https://kotlinlang.org/docs/ranges.html#progression)

*No subtopics.*

## 10. Sequences

Sequences in Kotlin provide a way to perform operations on collections of data in a lazy manner. Instead of processing each element immediately, sequences evaluate operations only when the final result is needed. This can lead to significant performance impro…

  - [Sequences](https://kotlinlang.org/docs/sequences.html)
  - [Classification of Sequences](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.sequences/)
  - [Sequence Explained - Kotlin Collections](https://www.youtube.com/watch?v=_F4ZzK2Iquc)

- **if** `(layout)`
  - To use `if` in Kotlin, add the condition to check within parentheses `()` and the action to take if the result is true within curly braces `{}`. You can use `else` and `else if` f…
  - [Use if/else statements to express conditions](https://developer.android.com/codelabs/basic-android-kotlin-compose-conditionals#1)
  - [Use if/else and when as expressions](https://developer.android.com/codelabs/basic-android-kotlin-compose-conditionals#3)
  - [Control Flows | if else | when - the cooler switch](https://www.youtube.com/watch?v=Wp2UU4yKjqM)
- **When Expression** `(layout)`
  - In Kotlin, the `when` expression is a powerful control flow statement used to execute different blocks of code based on different conditions. It's similar to a `switch` statement…
  - [When expressions and statements](https://kotlinlang.org/docs/control-flow.html#when-expressions-and-statements)
  - [Use a when statement for multiple branches](https://developer.android.com/codelabs/basic-android-kotlin-compose-conditionals#2)
  - [Control Flows | if else | when - the cooler switch](https://www.youtube.com/watch?v=Wp2UU4yKjqM)

## 11. Printing Data in Kotlin

In Kotlin, you can display information to the console using the `println()` and `print()` functions. `println()` prints the given argument to the standard output and adds a newline character at the end, moving the cursor to the next line. `print()`, on the ot…

  - [Print to the standard output](https://kotlinlang.org/docs/basic-syntax.html#print-to-the-standard-output)

- **String Templates**
  - String templates in Kotlin allow you to embed variables and expressions directly within strings. Instead of using string concatenation, you can include variables by prefixing them…
  - [String Templates](https://kotlinlang.org/docs/strings.html#string-templates)

## 12. Conditional Expressions

Conditional expressions allow you to execute different blocks of code based on whether a condition is true or false. They provide a way to make decisions within your program, enabling it to respond differently to various inputs or situations. In Kotlin, this…

  - [If expression](https://kotlinlang.org/docs/control-flow.html#if-expression)

*No subtopics.*

## 13. Loops in Kotlin

Loops in Kotlin are used to execute a block of code repeatedly. They provide a way to automate repetitive tasks. Kotlin offers several types of loops, including `for` loops (for iterating over collections or ranges) and `while` loops (for executing a block as…

  - [For Loops](https://kotlinlang.org/docs/control-flow.html#for-loops)
  - [While Loops](https://kotlinlang.org/docs/control-flow.html#while-loops)
  - [Kotlin Loops](https://www.codecademy.com/resources/docs/kotlin/loops)
  - [How to Improve Loops in Kotlin](https://www.youtube.com/watch?v=i-kyPp1qFBA)

- **Label Loops** `(layout)`
  - Label loops in Kotlin allow you to control which loop is exited or continued when using `break` or `continue` statements within nested loops. By assigning a label (an identifier f…
  - [Returns and jumps](https://kotlinlang.org/docs/returns.html)
- **Break and Continue in Kotlin Loops** `(layout)`
  - In Kotlin, `break` and `continue` are control flow statements used within loops. The `break` statement immediately terminates the loop's execution and transfers control to the nex…
  - [Break and continue labels](https://kotlinlang.org/docs/returns.html#break-and-continue-labels)
  - [Break | Continue | Return - A fresh look](https://www.youtube.com/watch?v=qMyJd0ihUTg)
- **Kotlin For Loop** `(layout)`
  - The `for` loop in Kotlin is used to iterate over a range, collection, or any other iterable object. It executes a block of code for each element in the sequence. You can use it to…
  - [For Loops](https://kotlinlang.org/docs/control-flow.html#for-loops)
  - [Control Flow | for loop | in, rangeTo, downTo, step, until](https://www.youtube.com/watch?v=ghOI_etcjSk)
- **While and Do-While Loops** `(layout)`
  - In Kotlin, `while` and `do-while` loops are used to repeatedly execute a block of code based on a condition. The `while` loop checks the condition _before_ each execution of the b…
  - [While Loops](https://kotlinlang.org/docs/control-flow.html#while-loops)

## 14. Exceptions

Exceptions in Kotlin are a way to handle errors that occur during the execution of a program. When an error happens, an exception object is created and "thrown." This disrupts the normal flow of the program. To handle these exceptions, you can use `try`, `cat…

  - [Exceptions](https://kotlinlang.org/docs/exceptions.html)
  - [Kotlin: Beyond the Try/Catch (Exception Handling)](https://www.youtube.com/watch?v=ThlFnnaxsuE)

- **Throwing Exceptions**
  - Throwing exceptions indicate when a problem occurs. You can manually throw exceptions with the `throw` keyword. Throwing an exception indicates that an unexpected runtime error ha…
  - [Throw exceptions](https://kotlinlang.org/docs/exceptions.html#throw-exceptions)
- **Catching Exceptions** `(layout)`
  - Catching exceptions handle the unexpected exception manually by resolving the issue or notifying the developer or application user. When an exception is thrown, it interrupts the…
  - [Handle exceptions using try-catch blocks](https://kotlinlang.org/docs/exceptions.html#handle-exceptions-using-try-catch-blocks)

## 15. Standard Functions

Kotlin functions are declared using the `fun` keyword. `fun double(x: Int): Int { return 2 * x }` To call a functions, just: `val result = double(2)`

  - [Functions](https://kotlinlang.org/docs/functions.html)
  - [Kotlin Functions](https://www.w3schools.com/kotlin/kotlin_functions.php)
  - [Kotlin Functions in 20 minutes](https://www.youtube.com/watch?v=GlUnpf7MaO8)
  - [Basics of Functions](https://www.youtube.com/watch?v=0Lo3DIAL2y8)

- **Function Parameters**
  - Function parameters are values that you pass into a function when you call it. These parameters act as inputs, allowing the function to operate on different data each time it's in…
  - [Parameters](https://kotlinlang.org/docs/functions.html#parameters)
- **Return in Kotlin Functions**
  - In Kotlin, the `return` statement is used within a function to stop its execution and send a value back to the caller. The value returned must match the function's declared return…
  - [Explicit return types](https://kotlinlang.org/docs/functions.html#explicit-return-types)
  - [Unit-returning functions](https://kotlinlang.org/docs/functions.html#unit-returning-functions)
- **Varargs**
  - Varargs (variable arguments) in Kotlin allow a function to accept a variable number of arguments of the same type. Instead of defining multiple function overloads for different nu…
  - [Variable number of arguments (varargs)](https://kotlinlang.org/docs/functions.html#variable-number-of-arguments-varargs)
  - [Function expression & vararg](https://www.youtube.com/watch?v=lQhTdcT650I)

## 16. Local Functions

Local functions in Kotlin are functions defined inside another function. They provide a way to organize and reuse code within a specific function's scope. This means a local function can only be called from within the function it's defined in, and it has acce…

  - [Function scope](https://kotlinlang.org/docs/functions.html#function-scope)

*No subtopics.*

## 17. Member Functions

Member functions, also known as methods, are functions that are defined inside a class. They operate on the data of that class and can access its properties. You can think of them as actions that an object of that class can perform. They are declared using th…

  - [Member functions](https://kotlinlang.org/docs/functions.html#member-functions)

*No subtopics.*

## 18. Tail-recursive Functions

Kotlin supports a style of functional programming known as tail recursion. For some algorithms that would normally use loops, you can use a recursive function instead without the risk of stack overflow. When a function is marked with the tailrec modifier and…

  - [Tail-recursive Functions](https://kotlinlang.org/docs/functions.html#tail-recursive-functions)
  - [Kotlin Recursion (Recursive Function) and Tail Recursion](https://www.programiz.com/kotlin-programming/recursion)

*No subtopics.*

## 19. Function Types

In Kotlin, functions can be treated as data. A function type represents a specific kind of function, defined by the types of its parameters and its return type. You can assign a function to a variable, pass it as an argument to another function, or return it…

  - [Function types](https://kotlinlang.org/docs/lambdas.html#function-types)
  - [Use functions as a data type](https://developer.android.com/codelabs/basic-android-kotlin-compose-function-types-and-lambda#3)
  - [Function types](https://kt.academy/article/fk-function-types)

- **Higher-Order Functions**
  - Higher-order functions in Kotlin are functions that can take other functions as arguments, return functions, or both. This means you can pass a function into another function, tre…
  - [Higher-order functions](https://kotlinlang.org/docs/lambdas.html#higher-order-functions)
  - [Higher-order functions with collections](https://developer.android.com/codelabs/basic-android-kotlin-compose-higher-order-functions#0)
  - [Higher-Order Functions in Kotlin](https://medium.com/@anandgaur2207/higher-order-functions-in-kotlin-b35fc6b23f8e)
- **Lambda Functions**
  - Lambda functions in Kotlin are essentially nameless functions that you can treat like values. Think of them as mini-functions you can pass around, store in variables, or execute d…
  - [Lambda expressions and anonymous functions](https://kotlinlang.org/docs/lambdas.html#lambda-expressions-and-anonymous-functions)
  - [Kotlin Lambda Functions](https://medium.com/@guruprasadhegde4/kotlin-lambda-expressions-bb9d4e15b6fc)
  - [How to Use Simple Lambda Expressions in Kotlin](https://www.youtube.com/watch?v=unCjOegBSMI)
  - +1 more
- **Transformations in Kotlin Collections** `(layout)`
  - Transformations in Kotlin collections involve modifying the elements within a collection to create a new collection. These operations allow you to apply a function to each element…
  - [Collection transformation operations](https://kotlinlang.org/docs/collection-transformations.html)
  - [Collection Operations | Transformation | map | zip](https://www.youtube.com/watch?v=eN4CS--hE1Q)
- **Anonymous Functions**
  - Anonymous functions in Kotlin are functions without a name. They are defined using a lambda expression but with an explicit return type and the `return` keyword for returning valu…
  - [Anonymous Functions](https://kotlinlang.org/docs/lambdas.html#anonymous-functions)
  - [Kotlin Lambda Expressions + Kotlin Anonymous Functions](https://medium.com/huawei-developers/kotlin-lambda-expressions-kotlin-anonymous-functions-example-tutorial-88a4b622f8b9)

## 20. Extension Functions

Extension functions in Kotlin provide a way to add new functions to existing classes without inheriting from them or using any type of design pattern such as Decorator. This is achieved by defining a function that can be called as if it were a member of the c…

  - [Extension functions](https://kotlinlang.org/docs/extensions.html#extension-functions)

- **Filtering in Kotlin Collections** `(layout)`
  - Filtering in Kotlin collections involves selecting elements from a collection based on a specific condition. This process creates a new collection containing only the elements tha…
  - [Collection Filtering](https://kotlinlang.org/docs/collection-filtering.html)
  - [Kotlin For Beginners - Collection Filtering](https://www.youtube.com/watch?v=ZK9_qMxpqvk)
- **Plus & Minus Operators in Kotlin Collections** `(layout)`
  - The `plus` and `minus` operators in Kotlin collections provide a concise way to create new collections by adding or removing elements from existing ones. The `plus` operator (+) c…
  - [plus & minus Operators](https://kotlinlang.org/docs/collection-plus-minus.html)
  - [Kotlin Collections | Operations | filter | plus/minus](https://www.youtube.com/watch?v=59DUAaZnU54)

## 21. Defining Classes

In Kotlin, a class is a blueprint for creating objects (instances). You define a class using the `class` keyword, followed by the class name and curly braces. A class consists of three major parts: * Properties. Variables that specify the attributes of the cl…

  - [Classes](https://kotlinlang.org/docs/classes.html)
  - [Define a class](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#1)
  - [Kotlin Classes & Objects Explained 🚀 | OOP in Kotlin | Kotlin Crash Course](https://www.youtube.com/watch?v=1WF2Q_UJgps)

*No subtopics.*

## 22. Creating Instances

In Kotlin, creating an instance of a class is straightforward. You simply use the class name followed by parentheses, similar to calling a function. This invokes the class's constructor, which initializes the object. If the class has a primary constructor, yo…

  - [Creating instances of classes](https://kotlinlang.org/docs/classes.html#creating-instances-of-classes)
  - [Create an instance of a class](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#2)
  - [Kotlin Classes & Objects Explained 🚀 | OOP in Kotlin | Kotlin Crash Course](https://www.youtube.com/watch?v=1WF2Q_UJgps)

*No subtopics.*

## 23. Class Members in Kotlin

In Kotlin, a class member refers to the variables (properties) and functions (methods) that belong to a class. Properties hold data associated with the class, defining its state, while methods define the behavior or actions that the class can perform. These m…

  - [Class members](https://kotlinlang.org/docs/classes.html#class-members)
  - [Kotlin Classes & Objects Explained 🚀 | OOP in Kotlin | Kotlin Crash Course](https://www.youtube.com/watch?v=1WF2Q_UJgps)

- **Methods in Kotlin Classes**
  - Methods in Kotlin classes are functions defined within the class that operate on the class's data (properties). They define the behavior of objects created from the class. Methods…
  - [Member functions](https://kotlinlang.org/docs/functions.html#member-functions)
  - [Define class methods](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#3)
- **Constructors**
  - Constructors in Kotlin are special member functions within a class that are used to initialize objects of that class. They define how an object is created and what initial values…
  - [Constructors](https://kotlinlang.org/docs/classes.html#constructors)
  - [Define a constructor](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#5)
  - [Kotlin Classes and Constructors - Primary vs Secondary](https://www.youtube.com/watch?v=Ly_onmXpDiw)
- **Nested & Inner Classes**
  - Kotlin allows you to define classes inside other classes. A nested class is declared inside another class but doesn't have access to the outer class's instance. An inner class, on…
  - [Nested and inner classes](https://kotlinlang.org/docs/nested-classes.html)
  - [Understanding Nested and Inner Classes in Kotlin](https://medium.com/@sandeepkella23/understanding-nested-and-inner-classes-in-kotlin-ae1c4d699053)
  - [Kotlin Nested Classes](https://www.youtube.com/watch?v=duTShX-EL5w)
  - +1 more
- **Object Declarations**
  - Object declarations in Kotlin provide a way to define a singleton object. This means you create a class and simultaneously declare a single instance of it. The object is initializ…
  - [Object declarations and expressions](https://kotlinlang.org/docs/object-declarations.html#object-declarations.md)
  - [Kotlin Object Declarations and Expressions](https://www.programiz.com/kotlin-programming/object-singleton)

## 24. Inheritance in Kotlin

Inheritance in Kotlin allows you to create new classes (child classes or subclasses) based on existing classes (parent classes or superclasses). The child class inherits properties and functions from the parent class, and can also add its own unique propertie…

  - [Inheritance](https://kotlinlang.org/docs/inheritance.html)
  - [Implement a relationship between classes](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#6)
  - [Kotlin Newbie to Pro - INHERITANCE](https://www.youtube.com/watch?v=Xk3IPNHbLVk)

*No subtopics.*

## 25. Extension Functions

Extension functions in Kotlin provide a way to add new functions to existing classes without inheriting from them or using any type of design pattern such as Decorator. This is achieved by defining a function that can be called as if it were a member of the c…

  - [Extension Functions](https://kotlinlang.org/docs/extensions.html)
  - [5 Fun Ways to Use Extension Functions in Kotlin](https://www.youtube.com/watch?v=Q0RYVV9rZBI)

*No subtopics.*

## 26. Visibility Modifiers

Visibility modifiers control the accessibility of classes, objects, interfaces, constructors, properties, and functions in Kotlin. They determine from where these declarations can be accessed. Kotlin provides four visibility modifiers: `private`, `protected`,…

  - [Visibility modifiers](https://kotlinlang.org/docs/visibility-modifiers.html#visibility-modifiers.md)
  - [Visibility modifiers](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#7)
  - [Kotlin Newbie to Pro - VISIBILITY MODIFIERS](https://www.youtube.com/watch?v=Xk3IPNHbLVk)

*No subtopics.*

## 27. Property Delegates

Property delegation in Kotlin lets you reuse the logic for getting and setting a property. Instead of putting the getter and setter logic directly inside a class, you create a separate class (the delegate) that handles this logic. Then, you "delegate" the pro…

  - [Delegated properties](https://kotlinlang.org/docs/delegated-properties.html)
  - [Define property delegates](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects#8)
  - [Full Guide to Delegation in Kotlin - Android Studio Tutorial](https://www.youtube.com/watch?v=MfJB-JhRAoQ&t=185s)

*No subtopics.*

## 28. Kotlin Coroutines

To support efficient concurrency, Kotlin uses asynchronous programming built around coroutines, which let you write asynchronous code in a natural, sequential style using suspending functions. Coroutines are lightweight alternatives to threads. They can suspe…

  - [Coroutines](https://kotlinlang.org/docs/coroutines-overview.html#coroutines-overview.md)
  - [kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines)
  - [WHAT IS A COROUTINE? - Kotlin Coroutines](https://www.youtube.com/watch?v=ShNhJ3wMpvQ)

- **Null Safety** `(layout)`
  - Null safety is a feature that helps prevent null pointer exceptions, a common cause of program crashes. Kotlin distinguishes between nullable and non-nullable types. By default, v…
  - [Null safety](https://kotlinlang.org/docs/null-safety.html#null-safety.md)
  - [Nullability in Java and Kotlin](https://kotlinlang.org/docs/java-to-kotlin-nullability-guide.html)
  - [Kotlin NULL Safe Operators | Best Explanation Ever | Elvis Operator and Non Null Assertion Operators](https://www.youtube.com/watch?v=fxQbpy-s3Bw)
- **Nullable vs. Non-nullable Types** `(layout)`
  - In Kotlin, the type system distinguishes between variables that can hold null values (nullable types) and those that cannot (non-nullable types). By default, variables are declare…
  - [Nullable types and non-nullable types](https://kotlinlang.org/docs/null-safety.html#nullable-types-and-non-nullable-types)
  - [Use nullable variables](https://developer.android.com/codelabs/basic-android-kotlin-compose-nullability#1)
  - [Nullable & Non Nullable Types - Kotlin Programming](https://www.youtube.com/watch?v=0qWPmaOt3VU)
- **Nullability Check Operators** `(layout)`
  - Nullability check operators in Kotlin are tools that allow you to safely handle variables that might contain null values. They provide a concise way to access properties or call m…
  - [Null safety](https://kotlinlang.org/docs/null-safety.html)
  - [Kotlin NULL Safe Operators | Best Explanation Ever | Elvis Operator and Non Null Assertion Operators](https://www.youtube.com/watch?v=fxQbpy-s3Bw)
- **Safe Casts** `(layout)`
  - Safe casts in Kotlin provide a way to convert a variable of one type to another, but unlike regular casts, they handle the possibility of the cast failing gracefully. Instead of t…
  - [Safe casts](https://kotlinlang.org/docs/null-safety.html#safe-casts)
  - [Kotlin Safe Casting with 'as?'](https://www.youtube.com/watch?v=3ZvJb_f9jrU)

## 29. Suspending Functions

Suspending functions are the foundation of Kotlin's coroutine-based concurrency. They represent a computation that can be paused and resumed later, potentially without blocking the thread. This allows you to write asynchronous, non-blocking code in a sequenti…

  - [Coroutines basics](https://kotlinlang.org/docs/coroutines-basics.html)
  - [Composing suspending functions](https://kotlinlang.org/docs/composing-suspending-functions.html)
  - [Suspend Functions - Kotlin Coroutines](https://www.youtube.com/watch?v=yc_WfBp-PdE)

*No subtopics.*

## 30. Coroutine Builders

Coroutine builders in Kotlin are functions that start a new coroutine. They bridge the gap between regular, blocking code and the non-blocking, concurrent world of coroutines. Common builders include `launch`, which starts a coroutine without blocking the cur…

  - [Coroutines basics](https://kotlinlang.org/docs/coroutines-basics.html#your-first-coroutine)
  - [Kotlin Coroutine builders](https://medium.com/@appdevinsights/kotlin-coroutine-builders-6a6639cc478d)

*No subtopics.*

## 31. Packages

Packages are namespaces that organize related classes, interfaces, functions, and other declarations in Kotlin. They provide a way to group code logically, prevent naming conflicts, and control visibility. By using packages, you can structure your project int…

  - [Packages and imports](https://kotlinlang.org/docs/packages.html)
  - [Packages and Imports: Kotlin for Complete Beginners 045](https://www.youtube.com/watch?v=VGg3g2ZT9jQ)

*No subtopics.*

## 32. Coroutines Behavior

Launching a coroutine from a `CoroutineScope` creates a context that governs its execution. Builder functions like `.launch()` and `.async()` automatically create a set of elements that define how the coroutine behaves, including the `Job` interface, which tr…

  - [Coroutine concepts](https://kotlinlang.org/docs/coroutines-basics.html)
  - [Coroutine Contexts - Kotlin Coroutines](https://www.youtube.com/watch?v=71NrkkRNXG4)

*No subtopics.*

## 33. Asynchronous Flow

Asynchronous Flow in Kotlin is a feature built upon coroutines that allows you to represent a stream of data that is computed asynchronously. It's designed to handle sequences of values emitted over time, enabling you to perform operations on each emitted val…

  - [Asynchronous Flow](https://kotlinlang.org/docs/flow.html)
  - [Kotlin flows on Android](https://developer.android.com/kotlin/flow)
  - [Kotlin Flows in practice](https://www.youtube.com/watch?v=fSB6_KE95bU)

*No subtopics.*

## 34. Coroutines Best Practices

Coroutines in Kotlin simplify asynchronous programming, but using them effectively requires following certain best practices. These include using structured concurrency to manage coroutine lifecycles and prevent leaks, avoiding `GlobalScope` for most tasks an…

  - [Coroutine: Best Practices](https://medium.com/@vivekbansal19/coroutine-best-practices-affddb50ae1b)
  - [Best practices for coroutines in Android](https://developer.android.com/kotlin/coroutines/coroutines-best-practices)

- **Kotlin Test Library** `(layout)`
  - `kotlin.test` is a library in Kotlin that provides a set of tools and functions for writing and running unit tests. It allows developers to verify that their code behaves as expec…
  - [kotlin.test](https://kotlinlang.org/api/core/kotlin-test/)
  - [Test code using JUnit in JVM – tutorial](https://kotlinlang.org/docs/jvm-test-using-junit.html)
- **Coroutines** `(layout)`
  - Kotlin Coroutines provide a way to write asynchronous, non-blocking code in a sequential style. They allow you to perform long-running tasks, like network requests or database ope…
  - [Coroutines](https://kotlinlang.org/docs/coroutines-overview.html)
  - [kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines)
  - [Kotlin coroutines on Android](https://developer.android.com/kotlin/coroutines)
  - +1 more
- **Serialization** `(layout)`
  - Serialization is the process of converting an object's state into a format that can be stored or transmitted, and then reconstructed later. This allows you to save data to a file,…
  - [Serialization](https://kotlinlang.org/docs/serialization.html)
  - [kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization)
  - [How to Deserialize Inconsistent JSON Data With a Custom Kotlinx Serializer](https://www.youtube.com/watch?v=_KQBp5pwUO0&t=28s)
- **I/O Library** `(layout)`
  - Kotlin leverages both its own `kotlin.io` package and the standard Java `java.io` package for input and output operations. `kotlin.io` provides a set of extension functions and ut…
  - [kotlin.io](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io/)
  - [java.io](https://docs.oracle.com/javase/tutorial/essential/io/)
  - [kotlinx.io](https://github.com/Kotlin/kotlinx-io)
  - +1 more
- **Date & Time** `(layout)`
  - Kotlin leverages Java's `java.time` package (introduced in Java 8) for handling dates and times, offering classes like `LocalDate`, `LocalTime`, and `LocalDateTime`. Kotlin also p…
  - [Time measurement](https://kotlinlang.org/docs/time-measurement.html)
  - [java.time](https://docs.oracle.com/javase/8/docs/api/java/time/package-summary.html)
  - [kotlinx.datetime](https://github.com/Kotlin/kotlinx-datetime)
  - +1 more

## 35. Kotlin Standard Library

The Kotlin Standard Library is a collection of pre-built functions and classes that are available for use in any Kotlin project. It provides essential tools for common programming tasks, such as working with collections, strings, input/output, and more. This…

  - [kotlin-stdlib](https://kotlinlang.org/api/core/kotlin-stdlib/)
  - [The standard library](https://kotlinlang.org/docs/kotlin-tour-intermediate-libraries-and-apis.html#the-standard-library)

- **Default Imports**
  - Default imports are a set of pre-defined classes, functions, and interfaces that are automatically available in every Kotlin file without needing explicit import statements. These…
  - [Default Imports](https://kotlinlang.org/docs/packages.html#default-imports)
- **Opt-in Requirements** `(layout)`
  - Opt-in requirements in Kotlin provide a mechanism to enforce that certain APIs or code constructs are used only when the developer explicitly acknowledges and understands the asso…
  - [Opt in to APIs](https://kotlinlang.org/docs/kotlin-tour-intermediate-libraries-and-apis.html#opt-in-to-apis)

## 36. Importing Packages

Packages in Kotlin are namespaces that provide a way to organize and manage code, preventing naming conflicts and improving code reusability. Importing packages allows you to access classes, functions, and other declarations defined within those packages dire…

  - [Imports](https://kotlinlang.org/docs/packages.html#imports)
  - [Exploring Kotlin -Package](https://arunpandianm.medium.com/5-exploring-kotlin-package-2cb8c3e4438a)

*No subtopics.*

## 37. Kotlin Libraries

Kotlin benefits from a rich ecosystem of libraries, both those specifically designed for Kotlin and those written in Java. This interoperability allows Kotlin developers to seamlessly use existing Java libraries. Additionally, Kotlin offers its own set of lib…

  - [Kotlin libraries](https://kotlinlang.org/docs/kotlin-tour-intermediate-libraries-and-apis.html#kotlin-libraries)
  - [Klibs](https://klibs.io/)
  - [Calling Java from Kotlin](https://kotlinlang.org/docs/java-interop.html#how-to-enable-java-synthetic-property-references)

*No subtopics.*

## 38. Documentation

Kotlin uses KDoc, a documentation generation tool, to create API documentation from comments in your code. These comments, similar to Javadoc, are placed above declarations (classes, functions, properties, etc.) and use a specific syntax to describe the eleme…

- **KDoc**
  - KDoc is Kotlin's documentation generation tool, similar to Javadoc for Java. It allows developers to embed documentation directly within their code, using a specific syntax to des…
  - [Document Kotlin code: KDoc](https://kotlinlang.org/docs/kotlin-doc.html)
  - [KDoc for Kotlin Documentation — Clean Code Comments](https://nameisjayant.medium.com/kdoc-for-kotlin-documentation-clean-code-comments-bfcec73ad237)
- **Dokka**
  - Dokka is a documentation engine for Kotlin, similar to Javadoc for Java. It generates API documentation in various formats (like HTML, Markdown, and more) from Kotlin source code.…
  - [Dokka](https://kotlinlang.org/docs/dokka-introduction.html)
  - [Get started with Dokka](https://kotlinlang.org/docs/dokka-get-started.html)
  - [From Code to Clarity: How Dokka Transforms Kotlin and Java Documentation](https://thekaailashsharma.medium.com/dokka-docuemntation-ed08d5e37935)

## 39. Build Tools

Build tools in Kotlin automate tasks like compiling code, running tests, and packaging applications. They manage dependencies, ensuring your project has all the necessary libraries. Popular choices include Gradle and Maven, which use configuration files to de…

  - [Understanding Kotlin Build Tools Made Simple](https://www.dhiwise.com/post/understanding-kotlin-build-tools-made-simple)

- **Gradle Plugins in Kotlin** `(layout)`
  - Gradle plugins are reusable components that extend Gradle's build capabilities. They automate tasks like compiling code, running tests, and packaging applications. In Kotlin proje…
  - [Configure a Gradle project](https://kotlinlang.org/docs/gradle-configure-project.html)
  - [Using Plugins](https://docs.gradle.org/current/userguide/plugins.html)
- **Gradle** `(layout)`
  - Gradle is an open-source build automation tool known for its flexibility and performance. It's used to automate tasks like compiling, testing, and deploying software. Gradle uses…
  - [Gradle](https://kotlinlang.org/docs/gradle.html)
  - [Gradle user manual](https://docs.gradle.org/current/userguide/userguide.html)
  - [Get started with Gradle and Kotlin/JVM](https://kotlinlang.org/docs/get-started-with-jvm-gradle-project.html)
  - +1 more
- **Maven** `(layout)`
  - Maven is a powerful build automation tool primarily used for Java projects, but it also works seamlessly with Kotlin. It simplifies dependency management by allowing you to declar…
  - [Maven](https://kotlinlang.org/docs/maven.html)
  - [Apache Maven](https://maven.apache.org/)
  - [How to Add Kotlin to a Java Project with Maven](https://www.youtube.com/watch?v=4-qOxvjjF8g)
- **Build Tool API** `(layout)`
  - The Build Tool API in Kotlin provides a way for build tools like Gradle or Maven to interact with the Kotlin compiler and related tooling. It allows these tools to configure the c…
  - [Build tools API](https://kotlinlang.org/docs/build-tools-api.html)

## 40. CI/CD Tools

CI/CD tools are software that automates building, testing, and deploying code changes in a software development workflow, enabling faster and more reliable releases of high-quality software. They are the backbone of continuous integration (CI) and continuous…

- **TeamCity**
  - TeamCity is a powerful and flexible continuous integration and continuous delivery (CI/CD) server developed by JetBrains. It automates the processes of building, testing, and depl…
  - [TeamCity](https://www.jetbrains.com/teamcity/)
  - [Kotlin and continuous integration with TeamCity](https://kotlinlang.org/docs/kotlin-and-ci.html)
  - [TeamCity Kotlin DSL tutorials](https://www.youtube.com/playlist?list=PLQ176FUIyIUaW-RqAJLbSZe59l6r7t8wp)

## 41. IDEs

Integrated Development Environments (IDEs) provide developers with tools to write, test, and debug code more efficiently. Popular IDEs for Kotlin development include IntelliJ IDEA, which is developed by JetBrains (the creators of Kotlin) and offers excellent…

  - [IDEs for Kotlin development](https://kotlinlang.org/docs/kotlin-ide.html)
  - [What is an IDE (Integrated Development Environment)?](https://.amazon.com/what-is/ide/)

- **IntelliJ IDEA**
  - IntelliJ IDEA is a popular Integrated Development Environment (IDE) specifically designed for software development. It provides a comprehensive suite of tools for coding, debuggin…
  - [IntelliJ IDEA](https://www.jetbrains.com/idea/)
  - [IntelliJ IDEA](https://github.com/JetBrains/intellij-community)
  - [IntelliJ IDEA Tutorial](https://www.youtube.com/watch?v=XCqVCq249Iw)
- **Android Studio** `(layout)`
  - Android Studio is the official Integrated Development Environment (IDE) for Android app development, built on JetBrains' IntelliJ IDEA. It provides a comprehensive suite of tools…
  - [Android Studio](https://developer.android.com/studio)
  - [Develop Android apps with Kotlin](https://developer.android.com/kotlin)
  - [Android & Kotlin Development Masterclass – Full Course](https://www.youtube.com/watch?v=blKkRoZPxLc)
- **Kotlin Notebook** `(layout)`
  - Kotlin Notebook is an interactive environment for writing and executing Kotlin code, similar to Jupyter Notebook for Python. It allows you to combine code, text, and visualization…
  - [Kotlin Notebook](https://kotlinlang.org/docs/kotlin-notebook-overview.html)
  - [Create your first Kotlin Notebook](https://kotlinlang.org/docs/kotlin-notebook-create.html)
  - [Kotlin Notebook: Visual, Interactive, Fun | Kotlin Notebook Tutorial](https://www.youtube.com/watch?v=m4Cqz2_P9rI)
- **C Interoperability in Kotlin/Native** `(layout)`
  - C Interoperability in Kotlin/Native allows Kotlin code to interact with C libraries and code. This means you can use existing C libraries within your Kotlin/Native projects, and a…
  - [Interoperability with C](https://kotlinlang.org/docs/native-c-interop.html)

## 42. I/O in Kotlin

Input/Output (I/O) in Kotlin refers to how a program interacts with the outside world. This involves reading data from sources like files, the keyboard, or network connections, and writing data to destinations such as files, the console, or network sockets. K…

  - [kotlin.io](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io/)
  - [Working With Files In Kotlin - IO Essentials](https://www.youtube.com/watch?v=MSeI7XVzrvo)

- **Writing & Reading Files**
  - Writing and reading files in Kotlin involves using classes from the `java.io` package. To write to a file, you typically create a `File` object and then use classes like `FileWrit…
  - [File Handling in Kotlin: Reading & Writing Files Made Simple!](https://medium.com/@YodgorbekKomilo/day-18-file-handling-in-kotlin-reading-writing-files-made-simple-da774d449459)
  - [Working With Files In Kotlin - IO Essentials](https://www.youtube.com/watch?v=MSeI7XVzrvo)
- **Buffered Streams**
  - Buffered streams in Kotlin enhance the efficiency of reading from and writing to data sources. Instead of directly interacting with the underlying input or output stream for every…
  - [https://developer.android.com/reference/kotlin/java/io/BufferedInputStream](https://developer.android.com/reference/kotlin/java/io/BufferedInputStream)
  - [BufferedOutputStream](https://developer.android.com/reference/kotlin/java/io/BufferedOutputStream)
  - [Efficient IO With Buffered Reading & Writing In Kotlin - IO Essentials](https://www.youtube.com/watch?v=GFo5KPaY-zU)

## 43. Kotlin Multiplatform

Kotlin Multiplatform (KMP) is a feature of the Kotlin programming language that allows developers to write code that can be shared across multiple platforms, such as Android, iOS, JVM, JavaScript, and Native. This means you can write common business logic, da…

  - [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html)
  - [Kotlin Multiplatform Overview](https://developer.android.com/kotlin/multiplatform)
  - [What Is Kotlin Multiplatform And How Does It Work?](https://www.youtube.com/watch?v=RSBO1C_Du2U)

- **Compose Multiplatform**
  - Compose Multiplatform is a declarative UI framework that allows developers to share user interface code across multiple platforms, including Android, iOS, desktop (Windows, macOS,…
  - [Compose Multiplatform](https://www.jetbrains.com/compose-multiplatform/)
  - [Compose Multiplatform](https://github.com/JetBrains/compose-multiplatform)
  - [The Compose Multiplatform Crash Course for 2025](https://www.youtube.com/watch?v=WT9-4DXUqsM)

## 44. Kotlin/Java

Kotlin/Java allows Kotlin code to seamlessly interact with Java code and libraries. This interoperability means you can use existing Java code in your Kotlin projects and vice versa. It leverages the Java Virtual Machine (JVM) to run both Kotlin and Java code…

  - [Get started with Kotlin/JVM](https://kotlinlang.org/docs/jvm-get-started.html)
  - [Mixing Java and Kotlin in one project – tutorial](https://kotlinlang.org/docs/mixing-java-kotlin-intellij.html)
  - [Kotlin For Java Developers Complete Course](https://www.youtube.com/watch?v=dMyRywABp_c)

- **Java Interoperability from Kotlin**
  - Kotlin is designed to be fully interoperable with Java, meaning you can seamlessly use existing Java code within your Kotlin projects. This allows you to leverage existing Java li…
  - [Calling Java from Kotlin](https://kotlinlang.org/docs/java-interop.html)
- **Kotlin from Java**
  - Kotlin from Java refers to the process of using Kotlin code within existing Java projects. It allows developers to gradually introduce Kotlin into their codebase without requiring…
  - [Calling Kotlin from Java](https://kotlinlang.org/docs/java-to-kotlin-interop.html)
- **Spring Boot with Kotlin**
  - Spring Boot simplifies building Java applications by providing auto-configuration and a streamlined setup process. When used with Kotlin, it allows developers to leverage Kotlin's…
  - [Get started with Spring Boot and Kotlin](https://kotlinlang.org/docs/jvm-get-started-spring-boot.html)
  - [Building web applications with Spring Boot and Kotlin](https://spring.io/guides/tutorials/spring-boot-kotlin)
  - [Full 2025 Backend Dev Crash Course for Beginners With Spring Boot (Kotlin, JWT Auth, MongoDB)](https://www.youtube.com/watch?v=tXC9DQRWHUQ)

## 45. Kotlin/Native

Kotlin/Native is a technology for compiling Kotlin code to native binaries, which can run without a virtual machine. This allows Kotlin to be used for developing applications for platforms where a JVM is not suitable or available, such as embedded systems, iO…

  - [Kotlin/Native](https://kotlinlang.org/docs/native-overview.html)
  - [Get started with Kotlin/Native](https://kotlinlang.org/docs/native-get-started.html)

- **Swift/Objective-C Interop in Kotlin/Native**
  - Kotlin/Native allows you to use Swift and Objective-C code directly in your Kotlin projects, and vice versa. This means you can leverage existing iOS libraries and frameworks with…
  - [Interoperability with Swift/Objective-C](https://kotlinlang.org/docs/native-objc-interop.html#importing-swift-objective-c-libraries-to-kotlin)

## 46. Kotlin/WASM

Kotlin/WASM allows you to compile Kotlin code to WebAssembly (WASM), a binary instruction format designed for efficient execution in web browsers and other environments. This enables Kotlin developers to build high-performance applications that can run direct…

  - [Kotlin/Wasm](https://kotlinlang.org/docs/wasm-overview.html)
  - [Get started with Kotlin/Wasm and Compose Multiplatform](https://kotlinlang.org/docs/wasm-get-started.html)
  - [Kotlin and WebAssembly: Unleashing Cross-Platform Power](https://www.youtube.com/watch?v=t3FUWfJWrjU)

*No subtopics.*

## 47. Kotlin/JavaScript

Kotlin/JavaScript (Kotlin/JS) allows you to compile Kotlin code into JavaScript. This enables you to use Kotlin to develop web applications, Node.js applications, and other JavaScript-based projects. The resulting JavaScript code can then be executed in any e…

  - [Kotlin/JavaScript](https://kotlinlang.org/docs/js-overview.html)
  - [Let's Learn Kotlin/JS! (with Sebastian Aigner)](https://www.youtube.com/watch?v=_kM9Y6C0iRI)

*No subtopics.*

## 48. Kotlin Scripting

Kotlin Scripting allows you to use Kotlin as a scripting language. This means you can write Kotlin code that can be executed directly, without the need for a full-fledged application setup. It's useful for automating tasks, creating build scripts, or embeddin…

  - [Get started with Kotlin custom scripting – tutorial](https://kotlinlang.org/docs/custom-script-deps-tutorial.html)
  - [State of Kotlin Scripting 2024](https://blog.jetbrains.com/kotlin/2024/11/state-of-kotlin-scripting-2024/)

- **Spring** `(layout)`
  - Spring is a popular, open-source application framework for building robust and scalable Java applications. It provides a comprehensive infrastructure support for developing enterp…
  - [Spring Docs](https://docs.spring.io/spring-framework/reference/index.html)
  - [Introducing Kotlin support in Spring Framework](https://spring.io/blog/2017/01/04/introducing-kotlin-support-in-spring-framework-5-0)
  - [Kotlin and Spring: The modern server side stack | Rod Johnson](https://www.youtube.com/watch?v=NcAW-FZtpzk)

## 49. Server-Side Applications in Kotlin

Kotlin is a great fit for developing server-side applications. It allows you to write concise and expressive code while maintaining full compatibility with existing Java-based technology stacks, all with a smooth learning curve:

  - [Kotlin for server side](https://kotlinlang.org/docs/server-overview.html)
  - [Google's Journey from Java to Kotlin for Server Side Programming](https://www.youtube.com/watch?v=o14wGByBRAQ&t=1s)

- **Ktor**
  - Ktor is a framework for building asynchronous server-side applications, client applications, and more, in connected systems. It's built using Kotlin and coroutines, providing a si…
  - [ktor Docs](https://ktor.io/docs/welcome.html)
  - [ktor](https://github.com/ktorio/ktor)
  - [Managing Complexity With Ktor | Garth Gilmour](https://www.youtube.com/watch?v=RiNRQNLcpj8)
  - +1 more
- **Quarkus**
  - Quarkus provides first class support for using Kotlin. The framework is open source and maintained by Red Hat. Quarkus was built from the ground up for Kubernetes and provides a c…
  - [Using Kotlin with Quarkus](https://quarkus.io/guides/kotlin)
  - [Quarkus Docs](https://quarkus.io/guides/)
  - [Quarkus for Kotlin Developers](https://www.youtube.com/watch?v=faVGvVLWMmk)
- **Android SDK** `(layout)`
  - The Android SDK (Software Development Kit) is a set of tools, libraries, documentation, and sample code provided by Google that allows developers to create applications for the An…
  - [Kotlin for Android](https://kotlinlang.org/docs/android-overview.html)
  - [Android & Kotlin Development Masterclass – Full Course](https://www.youtube.com/watch?v=blKkRoZPxLc&ab_channel=freeCodeCamp.org)
  - [Develop Android apps with Kotlin](https://developer.android.com/kotlin)

## 50. Data Analysis with Kotlin

Data analysis involves examining raw data to draw conclusions about that information. Kotlin, primarily known for Android development, can also be used for data analysis. With Kotlin's Exploratory Data Analysis (EDA) tools, such as Kotlin notebooks, Kotlin Da…

  - [Kotlin for data analysis](https://kotlinlang.org/docs/data-analysis-overview.html)
  - [Kotlin and Java libraries for data analysis](https://kotlinlang.org/docs/data-analysis-libraries.html)
  - [A Step-by-Step Guide to Performing Data Analysis With Kotlin DataFrame](https://blog.jetbrains.com/kotlin/2024/04/a-step-by-step-guide-to-performing-data-analysis-with-kotlin-dataframe/)
  - [Data Analytics With Kotlin Notebooks](https://www.youtube.com/watch?v=_RYV7ZvMKpE)

- **Kotlin Notebooks**
  - Kotlin Notebooks provide an interactive environment for writing and executing Kotlin code, often within a web browser. They allow you to combine code, text, and visualizations in…
  - [Kotlin Notebook](https://kotlinlang.org/docs/kotlin-notebook-overview.html)
  - [Get started with Kotlin Notebook](https://kotlinlang.org/docs/get-started-with-kotlin-notebooks.html)
  - [10:00 YouTube · Kotlin by JetBrains Kotlin Notebook: Visual, Interactive, Fun](https://www.youtube.com/watch?v=m4Cqz2_P9rI)
- **Kotlin DataFrame**
  - Kotlin DataFrame is a library designed for in-memory data manipulation and analysis. It provides a tabular data structure, similar to data frames in R or Python's Pandas, allowing…
  - [Kotlin DataFrame](https://kotlin.github.io/dataframe/home.html)
  - [DataFrame](https://github.com/Kotlin/dataframe)
  - [Kotlin DataFrame Overview | Data Science with Kotlin](https://www.youtube.com/watch?v=qGou8F2asNw)
- **Kotlin Kandy**
  - Kandy is a Kotlin library designed for creating visualizations and performing data analysis. It provides a concise and expressive API for generating plots and charts directly from…
  - [Kandy Overview](https://kotlin.github.io/kandy/overview.html)
  - [Kandy](https://github.com/Kotlin/kandy)
  - [Kotlin for Data Analysis: Exploring Dataframes and Visualizations in Notebooks](https://www.youtube.com/watch?v=PIxGmHjTdu8)

## 51. Competitive Programming with Kotlin

Kotlin can be used for competitive programming due to its concise syntax, standard library, and interoperability with Java. It allows programmers to write efficient and readable code, which is crucial for solving algorithmic problems quickly. Kotlin's feature…

  - [Kotlin for competitive programming](https://kotlinlang.org/docs/competitive-programming.html)
  - [Start Competitive Programming with Kotlin](https://medium.com/codex/start-competitive-programming-with-kotlin-ab704fb5bcda)

*No subtopics.*

## 52. AI Development

Kotlin provides a modern and pragmatic foundation for building AI-powered applications. It can be used across platforms, integrates well with established AI frameworks, and supports common AI development patterns through its AI agentic framework, Koog. There…

  - [Kotlin for AI-powered app development](https://kotlinlang.org/docs/kotlin-ai-apps-development-overview.html)
  - [Kotlin AI Examples](https://github.com/Kotlin/Kotlin-AI-Examples)

- **Koog**
  - Koog is a Kotlin library designed to simplify the development of AI applications. It provides tools and abstractions for tasks such as neural network creation, training, and infer…
  - [Koog Overview](https://docs.koog.ai/)
  - [Koog](https://github.com/JetBrains/koog)
  - [Kickstarting AI Agent Development in Kotlin With Koog](https://www.youtube.com/watch?v=vysVNg4IuUo)
  - +1 more

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Basic Types

- **Integers in Kotlin**
  - Integers in Kotlin are whole numbers without any fractional or decimal parts. Kotlin provides several integer types, each differing in the range of values they can represent. Thes…
- **Floats in Kotlin**
  - Floats in Kotlin represent single-precision (Float) and double-precision (Double) floating-point numbers, used to store numbers with decimal points. `Float` uses 32 bits of memory…
- **Unsigned Integers**
  - Unsigned integers in Kotlin are data types that represent whole numbers that cannot be negative. Unlike regular integers (like `Int`), unsigned integers (like `UInt`) only store p…
- **Characters**
  - Characters in Kotlin represent single symbols, like letters, numbers, or punctuation marks. They are denoted by the `Char` type and are enclosed in single quotes (e.g., `'A'`, `'7…
- **Strings**
  - Strings in Kotlin represent sequences of characters. They are used to store and manipulate text. You can create strings using double quotes (") or triple quotes ("""). Strings are…
- **Booleans**
  - Booleans represent truth values: either `true` or `false`. They are fundamental for decision-making in code, allowing programs to execute different blocks of code based on whether…
- **Arrays in Kotlin**
  - Arrays in Kotlin are used to store a fixed-size, sequential collection of elements of the same data type. Think of them as a container that holds multiple values of the same kind,…

### Collection-specific Operations

- **Grouping**
  - Grouping in Kotlin involves organizing elements from a collection into subgroups based on a specific criterion. This operation creates a map where the keys represent the grouping…
- **Retrieving Collection Parts**
  - The Kotlin standard library contains extension functions for retrieving parts of a collection. Functions like `slice()`,`take()`,`drop()`, and `chunked()`, provide a variety of wa…
- **Retrieving single elements**
  - Kotlin collections provide a set of functions for retrieving single elements from list and sets. You can select single elements by position, by condition, with selectors, and even…
- **Ordering in Kotlin Collections**
  - Ordering in Kotlin collections involves arranging the elements within a collection (like lists or sets) based on a specific criterion. This can be done in ascending or descending…
- **List Operations in Kotlin**
  - Kotlin lists offer several operations beyond the general collection operations. These include accessing elements by index (using `get()` or the `[]` operator), adding or removing…
- **Set Operations**
  - Sets in Kotlin, like in mathematics, are collections of unique elements. Kotlin provides specific operations to manipulate these sets, including `union` (combining two sets), `int…
- **Maps**
  - Maps in Kotlin are collections that hold key-value pairs. Map-specific operations allow you to interact with these pairs in targeted ways. These operations include retrieving valu…
- **Aggregate Operations**
  - Aggregate operations in Kotlin collections transform a collection into a single result. These operations combine the elements of a collection using a specific function. Common exa…
- **Properties in Kotlin Classes**
  - Properties in Kotlin classes are variables declared directly inside a class. They represent the state of an object. Each property has a name, a type, and can optionally have a get…

### More on Classes & Objects

- **Abstract Class**
  - An abstract class in Kotlin is a class that cannot be instantiated directly. It's designed to be a blueprint for other classes. Abstract classes can contain both abstract members…
- **Interfaces**
  - Interfaces in Kotlin are blueprints for classes, defining a set of properties and abstract methods that implementing classes must provide. They allow you to define a contract, ens…
- **Data Classes**
  - Data classes in Kotlin are special classes designed to hold data. The compiler automatically generates useful methods like `equals()`, `hashCode()`, `toString()`, `componentN()` f…
- **Sealed Class**
  - A sealed class in Kotlin represents a restricted class hierarchy. It's used when a value can have one of a limited set of types, but no other types. Essentially, it's an abstract…
- **Enum Class**
  - An enum class in Kotlin is a special type of class that represents a fixed set of possible values, often called "enumerations". Think of it like a list of named constants. Each co…
- **Inline Class**
  - An inline class in Kotlin is a special type of class that holds only one property. At runtime, instances of inline classes are represented as the underlying value, avoiding the ov…
- **Class Generics**
  - Generics in Kotlin allow you to define classes that can work with different types of data without specifying those types upfront. Think of it like a template for a class. Instead…
- **Type Aliases**
  - A type alias in Kotlin provides an alternative name for an existing type. It doesn't create a new type; instead, it introduces a new identifier that you can use interchangeably wi…

### Other side boxes

- **JVM Metadata**
  - The `kotlin-metadata-jvm` library provides tools to read, modify, and generate metadata from Kotlin classes compiled for the JVM. This metadata, stored in the `@Metadata` annotati…
- **Creating Files**
  - In Kotlin, you can create new files using the `File` class from the `java.io` package. To do this, you first create a `File` object representing the desired file path. Then, you c…
- **Android Jetpack**
  - Android Jetpack is a suite of libraries, tools, and architectural guidance designed to help developers build robust, testable, and maintainable Android applications more easily. I…
- **Android Studio**
  - Android Studio is the official Integrated Development Environment (IDE) for Android app development, and it fully supports Kotlin. It provides tools for coding, debugging, testing…

### Popular Frameworks

- **Vert.x**
  - Vert.x is a toolkit for building reactive applications on the JVM. It provides a non-blocking, event-driven concurrency model, making it well-suited for building scalable and high…
