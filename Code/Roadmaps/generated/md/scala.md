# Scala

**Track:** `scala`
**Type:** skill
**Source stats:** 166 content boxes, 62 content edges, 16 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Scala is a programming language that blends object-oriented and functional programming ideas. It runs on the Java Virtual Machine (JVM) and can also be compiled to JavaScript. This makes it possible to use Scala for a wide variety of tasks, from building larg…

- **Docs**
  - Scala's official documentation is a fantastic place to start learning the language and its features. It provides comprehensive guides, tutorials, and API references that cover eve…
  - [Learn Scala](https://docs.scala-lang.org/)
- **Courses**
  - Courses offer a structured learning path, typically designed by experts, that guides you through the fundamentals to advanced concepts. They often include hands-on exercises, proj…
  - [Functional Programming in Scala Specialization](https://www.coursera.org/specializations/scala)
  - [Scala Fundamentals (Packt)](https://www.coursera.org/learn/packt-scala-fundamentals-ll2gw)
  - [courseFunctional Programming in Scala (JetBrains)](https://academy.jetbrains.com/course/23833-functional-programming-in-scala)

## 2. Setting Up Scala

Setting up Scala involves installing the Scala compiler and build tools on your system. This allows you to write, compile, and run Scala programs. Typically, this includes downloading the Scala SDK, which contains the compiler and essential libraries, and oft…

*No subtopics.*

## 3. Variables & Constants

Variables are named storage locations that hold data, and their values can be changed during the program's execution. In Scala, variables are declared using the `var` keyword. On the other hand, constants are also named storage locations, but their values can…

  - [Two Types of Variables | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/two-types-variables.html)
  - [Def, Var & Val in Scala | Baeldung on Scala](https://www.baeldung.com/scala/def-var-val)
  - [Difference between var, val, and def in Scala? Examples | Java67](https://www.java67.com/2017/05/difference-between-var-val-and-def-in-Scala.html)

*No subtopics.*

## 4. Standard operators

Operators are methods that can be used in a more readable and intuitive way. Scala supports standard arithmetic operators (+, -, \*, /), relational operators (==, !=, >, <, >=, <=), and logical operators (&&, ||, !). Additionally, Scala has specific operators…

  - [Introduction to Scala Operators | Baeldung on Scala](https://www.baeldung.com/scala/operators-intro)
  - [What do all of Scala's symbolic operators mean? - Stack Overflow](https://stackoverflow.com/questions/7888944/what-do-all-of-scalas-symbolic-operators-mean)
  - [Working with Arrows in Scala](https://blog.ssanj.net/posts/2017-07-02-working-with-arrows-in-scala.html)

*No subtopics.*

## 5. Conditionals

Conditional statements are primarily handled using if/else and match/case constructs. The if/else construct is straightforward and similar to other programming languages, allowing for simple conditional branching. The match/case construct is more powerful and…

  - [match Expressions | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/match-expressions.html)
  - [Mastering Conditional Statements in Scala: If-Else and Match Explained](https://www.developerindian.com/articles/mastering-conditional-statements-in-scala-if-else-and-match-explained)
  - [Scala: How to add ‘if’ expressions (guards) to match/case expressions](https://alvinalexander.com/scala/how-to-use-if-then-expressions-guards-in-case-statements-scala/)

*No subtopics.*

## 6. Data Structures: Class, Trait, and Object

Scala provides three fundamental building blocks for structuring data and behavior: classes, traits, and objects. A class is a blueprint for creating objects, encapsulating data (fields) and behavior (methods). A trait is similar to an interface but can also…

- **Object**
  - The object keyword is used to create a singleton object. A singleton object is a class that has only one instance. Singleton objects are often used to define methods and values th…
  - [Singleton Objects | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/singleton-objects.html)
  - [Scala - Classes & Objects | Tutorials Point](https://www.tutorialspoint.com/scala/scala_classes_objects.htm)
  - [Classes and Objects in Scala | Baeldung on Scala](https://www.baeldung.com/scala/classes-objects)

## 7. Loops

Loops are used to execute a block of code repeatedly. Scala supports the following types of loops. **while loop**: Repeats a statement or group of statements while a given condition is true. It tests the condition before executing the loop body. **for loop**:…

  - [for loops | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/for-loops.html)

*No subtopics.*

## 8. Try/catch

Exception handling is done using the try/catch/finally construct, similar to Java. The try block contains code that might throw an exception, the catch block handles the exception, and the finally block is used for cleanup or other operations that must be per…

  - [try/catch/finally Expressions | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/try-catch-finally.html)
  - [Handling Exceptions using Try/Catch/Finally in Scala | ScalaJobs.com](https://scalajobs.com/blog/handling-exceptions-using-try-catch-finally-in-scala)

- **Case classes** `(layout)`
  - Case classes are a special type of class that is particularly useful for modeling immutable data. They provide several conveniences over regular classes, including immutability, s…
  - [Case Classes | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/case-classes.html)
  - [Case Classes | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/case-classes.html)
  - [Difference Between Class and Case Class in Scala | Baeldung on Scala](https://www.baeldung.com/scala/case-class)
- **Sealed traits** `(layout)`
  - Sealed traits are used to define closed hierarchies where all possible subclasses are known. They can be extended only in the same file as their declaration, allowing the compiler…
  - [What is a sealed trait? - Stack Overflow](https://stackoverflow.com/questions/11203268/what-is-a-sealed-trait)
  - [Sealed Keyword in Scala | Baeldung on Scala](https://www.baeldung.com/scala/sealed-keyword)
- **The apply method** `(layout)`
  - The apply function is a so-called smart constructor. It's the most popular way in Scala to create new instances of data types. It's more flexible than a standard constructor becau…
  - [Universal Apply Methods](https://docs.scala-lang.org/scala3/reference/other-new-features/creator-applications.html)
  - [What is the apply function in Scala? - Stack Overflow](https://stackoverflow.com/questions/9737352/what-is-the-apply-function-in-scala)
  - [Apply Method in Scala | Baeldung on Scala](https://www.baeldung.com/scala/apply-method)
- **Enums** `(layout)`
  - In Scala 3, enums are used to define a type consisting of a set of named values. They provide a more concise and safer way to define enumerations compared to the traditional Enume…
  - [Enumerations | Scala documentation](https://docs.scala-lang.org/scala3/reference/enums/enums.html)
  - [Enums in Scala 3: Quickly Explained | Rock the JVM](https://rockthejvm.com/articles/enums-in-scala-3)
  - [Guide to Scala Enumerations | Baeldung on Scala](https://www.baeldung.com/scala/enumerations)
- **Case Objects** `(layout)`
  - Case objects are similar to regular Scala objects but with additional features that they share with case classes - immutable and with synthetic methods. They are often used for cr…
  - [Case Objects | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/case-objects.html)
  - [Difference between case object and object - Stack Overflow](https://stackoverflow.com/questions/5270752/difference-between-case-object-and-object)
  - [Difference Between Case Object and Object | Baeldung on Scala](https://www.baeldung.com/scala/case-object-vs-object)
- **The unapply method** `(layout)`
  - The unapply method is used to deconstruct instances through pattern matching. It is often used in extractor objects to extract data values compacted in objects. Resources
  - [Extractor Objects | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/extractor-objects.html)
  - [Understand how to use apply and unapply - Stack Overflow](https://stackoverflow.com/questions/18468786/understand-how-to-use-apply-and-unapply)
  - [Scala pattern matching: apply the unapply | by Linas Medžiūnas | Wix Engineering | Medium](https://medium.com/wix-engineering/scala-pattern-matching-apply-the-unapply-7237f8c30b41)

## 9. Working with Strings

Scala offers various ways to manipulate strings, such as combining them (concatenation), finding their length, or extracting parts of them. String interpolation is a feature that lets you embed variables directly within strings, making it easier to build dyna…

  - [String Interpolation | Scala 3 - Book | Scala Documentation](https://docs.scala-lang.org/scala3/book/string-interpolation.html)
  - [String Interpolation in Scala | Baeldung on Scala](https://www.baeldung.com/scala/string-interpolation)
  - [Scala - String Interpolation](https://www.tutorialspoint.com/scala/scala_string_interpolation.htm)

- **Functions returning functions** `(layout)`
  - In Scala, functions can return other functions. Currying is the process of converting a function with multiple arguments into a sequence of functions that take one argument each.…
  - [Currying in Scala | Baeldung on Scala](https://www.baeldung.com/scala/currying)
  - [Currying Functions in Scala](https://www.tutorialspoint.com/scala/currying_functions.htm)
  - [Partially Applied Functions and Currying](https://www.scalamatters.io/post/partially-applied-functions-and-currying)

## 10. Pattern Matching

Pattern matching is a way to check a value against a set of patterns. Think of it like a more powerful `switch` statement. You provide a value and then define different "cases" or patterns that the value might match. When a match is found, the code associated…

  - [Pattern Matching | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/pattern-matching.html)
  - [Pattern Matching in Scala | Baeldung on Scala](https://www.baeldung.com/scala/pattern-matching)

- **for-comprehensions** `(layout)`
  - For-comprehensions in Scala are used to evaluate expressions and return a sequence of values. They have the form for (enumerators) yield e, where enumerators refer to a list of en…
  - [For Comprehensions | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/for-comprehensions.html)
  - [A Comprehensive Guide to For-Comprehension in Scala | Baeldung on Scala](https://www.baeldung.com/scala/for-comprehension)
  - [Scala: comprehending the for-comprehension | by Linas Medžiūnas | Wix Engineering | Medium](https://medium.com/wix-engineering/scala-comprehending-the-for-comprehension-67c9f7953655)

## 11. Scope & Visibility

Scope and visibility in Scala determine where variables, methods, and classes can be accessed within your code. Scope defines the region of code where a variable is valid and accessible, while visibility controls whether a member (variable or method) of a cla…

- **private / protected**
  - The private and protected keywords are used to control the visibility of members (variables and methods) in classes, objects, or packages. If no access modifier is specified, the…
  - [Understanding Scala Access Modifiers](https://www.tutorialspoint.com/scala/scala_access_modifiers.htm)
  - [How to control Scala method scope with private, package, and more](https://alvinalexander.com/scala/how-to-control-scala-method-scope-object-private-package/)
  - [Scala access modifiers and qualifiers in detail](https://www.jesperdj.com/2016/01/08/scala-access-modifiers-and-qualifiers-in-detail/)
- **Views** `(layout)`
  - Views are used to create lazy versions of collections. They are essentially reusable iterators that implement the same interfaces as regular collections.
  - [Views | Collections | Scala Documentation](https://docs.scala-lang.org/overviews/collections-2.13/views.html)
  - [Views | Collections (Scala 2.8 - 2.12) | Scala Documentation:](https://docs.scala-lang.org/overviews/collections/views.html)
  - [What are views for collections and when would you want to use them? - Stack Overflow](https://stackoverflow.com/questions/3361478/what-are-views-for-collections-and-when-would-you-want-to-use-them)
- **package** `(layout)`
  - The package keyword is used to create namespaces that can contain entities such as classes, objects, and other packages. In Scala 2, package objects allow defining functions, vari…
  - [Top Level Definitions in Packages | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/package-objects.html)
  - [Packaging, Importing and Package Objects in Scala | Baeldung on Scala](https://www.baeldung.com/scala/package-import)
  - [Scala Package Objects](https://www.tutorialspoint.com/scala/scala_package_objects.htm)
- **LazyList** `(layout)`
  - A lazy list is an immutable linked list that computes its elements only when they are needed. Elements are memoized, meaning the value of each element is computed at most once.
  - [Scala Standard Library 2.13.4 - scala.collection.immutable.LazyList](https://www.scala-lang.org/api/2.13.4/scala/collection/immutable/LazyList.html)
  - [LazyList - Scala 3 - EPFL](https://dotty.epfl.ch/api/scala/collection/immutable/LazyList.html)
  - [LazyList in Scala | Baeldung on Scala](https://www.baeldung.com/scala/lazylist)

## 12. Laziness

Laziness is a feature that allows you to defer the evaluation of an expression until it is needed. This can be useful for optimizing performance and avoiding unnecessary computations.

  - [Let Them Be Lazy! | The Scala Programming Language](https://www.scala-lang.org/blog/2017/11/28/view-based-collections.html)
  - [Understand and implement laziness with examples in Scala, JavaScript, Swift and Racket](https://matt.might.net/articles/implementing-laziness/)
  - [Laziness in Scala | InfoWorld](https://www.infoworld.com/article/2072680/laziness-in-scala.html)

- **Lazy vals**
  - Lazy vals are used to defer the initialization of a variable until it is accessed for the first time. This can be useful for optimizing performance and avoiding unnecessary comput…
  - [Lazy Vals Initialization](https://docs.scala-lang.org/scala3/reference/changed-features/lazy-vals-init.html)
  - [Guide to lazy val in Scala | Baeldung on Scala](https://www.baeldung.com/scala/lazy-val)
  - [scala - What does a lazy val do? - Stack Overflow](https://stackoverflow.com/questions/7484928/what-does-a-lazy-val-do)
- **By-name parameters**
  - By-name parameters are defined using the => symbol before the parameter type. Such a parameter will be evaluated only when it is used inside the method's body. You can think of it…
  - [By-name Parameters | Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/by-name-parameters.html)
  - [How to Use By-Name Parameters in Scala | alvinalexander.com](https://alvinalexander.com/scala/fp-book/how-to-use-by-name-parameters-scala-functions/)
- **Lazy collections**
  - Lazy collections are used to describe successive transformation operations without evaluating intermediate transformations. They are particularly useful for creating infinite coll…
  - [Let Them Be Lazy!](https://www.scala-lang.org/blog/2017/11/28/view-based-collections.html)

## 13. Error handling

Scala offers multiple ways to handle errors, including try/catch/finally blocks, Option, Either, and Try. These methods allow developers to handle exceptions and errors in a functional and composable way.

  - [Functional Error Handling in Scala | Scala Book | Scala Documentation](https://docs.scala-lang.org/overviews/scala-book/functional-error-handling.html)
  - [Idiomatic Error Handling in Scala | Rock the JVM](https://rockthejvm.com/articles/idiomatic-error-handling-in-scala)

- **Option**
  - The Option class in Scala is used to represent optional values. It is a carrier of single or no element for a stated type, and is particularly useful for handling cases where a va…
  - [Scala Standard Library 2.13.3 - scala.Option](https://www.scala-lang.org/api/2.13.3/scala/Option.html)
  - [The Option Type in Scala | Baeldung on Scala](https://www.baeldung.com/scala/option-type)
- **Either** `(layout)`
  - The Either class in Scala is used to represent a value of one of two possible types (a disjoint union). An instance of Either is either an instance of scala.util.Left or scala.uti…
  - [Scala Standard Library 2.13.6 - scala.util.Either](https://www.scala-lang.org/api/2.13.6/scala/util/Either.html)
  - [Scala - Either class | by zeesh.arif | Medium](https://zeesh-arif.medium.com/scala-either-class-ca6cb44c3643)
  - [A Scala Either, Left, and Right example (like Option, Some, and None) | alvinalexander.com](https://alvinalexander.com/scala/scala-either-left-right-example-option-some-none-null/)
- **Try** `(layout)`
  - The Try class in Scala represents a computation that may fail during evaluation by raising an exception. It holds either a successfully computed value or the exception that was th…
  - [Scala Standard Library 2.13.6 - scala.util.Try](https://www.scala-lang.org/api/2.13.6/scala/util/Try.html)
  - [A Scala Try, Success, and Failure example | alvinalexander.com](https://alvinalexander.com/source-code/scala/scala-try-success-and-failure-example/)
  - [Handling Exceptions using Try/Catch/Finally in Scala | ScalaJobs.com](https://scalajobs.com/blog/handling-exceptions-using-try-catch-finally-in-scala)

## 14. Recursion basics

Recursion is a fundamental concept in computer science and mathematics where a function or process calls itself as part of its execution. This approach is particularly useful for tasks that can be defined in terms of similar subtasks, such as traversing tree…

  - [Scala Recursion Functions](https://www.tutorialspoint.com/scala/recursion_functions.htm)
  - [Simple Scala recursion examples (recursive programming) | alvinalexander.com](https://alvinalexander.com/scala/scala-recursion-examples-recursive-programming/)
  - [Scala Tutorial | Tail Recursion](https://www.scala-exercises.org/scala_tutorial/tail_recursion)

- **Tail recursion**
  - Tail recursion is a special form of recursion where the recursive call is the last operation in the function. This allows the Scala compiler to optimize the recursion to prevent s…
  - [Tail Recursion in Scala | Baeldung on Scala](https://www.baeldung.com/scala/tail-recursion)
  - [Scala Tutorial | Tail Recursion](https://www.scala-exercises.org/scala_tutorial/tail_recursion)
  - [Writing Tail-Recursive Algorithms in Scala (and the tailrec annotation) | alvinalexander.com](https://alvinalexander.com/scala/fp-book/tail-recursive-algorithms/)
- **Early returns**
  - This topic brings together several concepts you have already encountered: pattern matching, partial functions, the apply and unapply methods, and lazy collections. Its purpose is…
  - [Many Happy Early Returns](https://makingthematrix.wordpress.com/2021/03/09/many-happy-early-returns/)
- **Trampolines**
  - Trampolines in Scala are used to avoid stack overflow errors in deep recursion by moving the computation from the stack to the heap. The TailRec class is part of the scala.util.co…
  - [Recursion and Trampolines in Scala · GitHub](https://gist.github.com/eamelink/4466932a11d8d92a6b76e80364062250)
  - [Tail calls, @tailrec and trampolines](https://rd.nz/2009/04/tail-calls-tailrec-and-trampolines.html)
  - [How Trampoline Works in Scala](https://free.cofree.io/2017/08/24/trampoline/)

## 15. Build Tools

Build tools automate tasks like compiling code, running tests, and packaging applications. They streamline the development process and ensure consistency across projects. In the Scala ecosystem, popular build tools include `scalacli`, a newer option emphasizi…

*No subtopics.*

## 16. Know your ecosystem

Ecosystems in Scala are groups of frameworks and libraries that work well together and are often maintained and developed by the same organization. While nothing is stopping you from choosing any framework or library from the wide spectrum of Scala open-sourc…

- **Cats**
  - Cats provides core abstractions for functional programming in Scala. It aims to be modular, approachable, and efficient, while providing a foundation for an ecosystem of pure, typ…
  - [Cats Course on Rock the JVM](https://rockthejvm.com/courses/cats)
  - [Cats Effect Documentation](https://typelevel.org/cats-effect/)
  - [Cats GitHub Repository](https://github.com/typelevel/cats)
  - +1 more
- **Li Haoyi**
  - The Li Haoyi ecosystem is centered around making Scala easy to use and productive. It includes libraries like Ammonite REPL, Mill Build Tool, os-lib, uPickle, Cask, and Scalatags.…
  - [Li Haoyi's Programming Blog](http://www.lihaoyi.com/)
  - [com-lihaoyi GitHub Repository](https://github.com/com-lihaoyi)
  - [12 Years of the com.lihaoyi Scala Platform](https://www.lihaoyi.com/post/12yearsofthecomlihaoyiScalaPlatform.html)
  - +1 more
- **Akka / Pekko**
  - Akka and Pekko are toolkits for building concurrent, distributed, and resilient applications on the JVM using Scala. Akka, originally developed by Lightbend, introduced an actor m…
  - [Akka/Pekko Essentials Course on Rock the JVM](https://rockthejvm.com/courses/akka-apache-pekko-essentials-with-scala)
  - [Apache Pekko Official Website](https://pekko.apache.org/)
  - [Akka Documentation on Wikipedia](https://en.wikipedia.org/wiki/Akka_%28toolkit%29)
  - +1 more
- **No ecosystem**
  - The Scala open-source landscape outside of the major ecosystems often focuses on niche use cases or innovative ideas that may not be covered by the larger frameworks. Projects in…

## 17. Know your platform

A platform is a runtime environment in which code is compiled and executed. Scala is primarily known as a JVM language, alongside Java and Kotlin. Scala code is compiled into the same bytecode as these languages and runs in the Java Runtime Environment (JRE),…

- **JVM**
  - Scala's primary platform is the Java Virtual Machine (JVM). Scala code is compiled into Java bytecode, allowing it to run on any device with a JVM, independent of the underlying m…
  - [Scala Documentation on JDK Compatibility](https://docs.scala-lang.org/overviews/jdk-compatibility/overview.html)
  - [TutorialsPoint: Understanding Java JDK, JRE, and JVM](https://www.tutorialspoint.com/java/java-jdk-jre-jvm.htm)
  - [Scala and JVM Basics on Toptal](https://www.toptal.com/scala/scala-bytecode-and-the-jvm)
- **Scala Native** `(layout)`
  - Scala Native is an optimizing ahead-of-time compiler and lightweight managed runtime designed specifically for Scala. By leveraging LLVM, Scala Native compiles Scala code directly…
  - [Scala Native Documentation](https://scala-native.org/)
  - [Scala Native GitHub Repository](https://github.com/scala-native/scala-native)
  - [Getting Started with Scala Native: A Comprehensive Guide for Beginners](https://medium.com/@diehardankush/getting-started-with-scala-native-a-comprehensive-guide-for-beginners-dedafeed7f25)
  - +1 more
- **GraalVM Native Image**
  - GraalVM Native Image is a tool that compiles Java applications into native binary executables using ahead-of-time (AOT) compilation. When used with Scala, it can significantly imp…
  - [GitHub - scalameta/sbt-native-image: Plugin to generate native-image binaries with sbt](https://github.com/scalameta/sbt-native-image)
  - [GraalVM with Scala | Baeldung on Scala](https://www.baeldung.com/scala/graalvm)
  - [Packaging as GraalVM native images ⚡ | Scala CLI](https://scala-cli.virtuslab.org/docs/cookbooks/package/native-images/)

## 18. Referential Transparency

Referential transparency is a fundamental concept in functional programming where an expression can be replaced by its value without changing the behavior of the program. In Scala, this concept is closely tied to pure functions, which always return the same o…

  - [Scala Functional Programming Patterns book](https://www.oreilly.com/library/view/scala-functional-programming/9781783985845/ch01s05.html)
  - [Scala Best Practices - Referential transparency](https://nrinaudo.github.io/scala-best-practices/definitions/referential_transparency.html)
  - [Referential Transparency in Scala - liveBook by Manning](https://livebook.manning.com/concept/scala/referential-transparency)
  - [Referential Transparency - Learning Journal](https://www.learningjournal.guru/article/scala/functional-programming/referential-transparency/)
  - +1 more

- **Pure functions**
  - Pure functions in Scala are functions that always return the same output for the same input and do not have any side effects. They are fundamental to functional programming and pr…
  - [Pure Functions - Scala 3 Documentation](https://docs.scala-lang.org/scala3/book/fp-pure-functions.html)
  - [Pure Function vs Referential Transparency](https://edward-huang.com/functional-programming/tech/programming/scala/2020/01/30/pure-function-vs-referential-transparency/)
  - [Referential Transparency in Scala Pt. I - Pure functions](https://rafaelvindelamor.dev/posts/referential-transparency-in-scala-pt-i-pure-functions/)
  - +1 more

## 19. Monads

Monads in Scala are constructs that augment a value with additional features, known as effects. These effects can include managing the nullability of a variable or handling the asynchronicity of its computation. In Scala, common monads include Option\[T\], Fu…

  - [Monads in Scala | Baeldung on Scala](https://www.baeldung.com/scala/monads)
  - [An Introduction to Monads in Scala | Rock the JVM](https://rockthejvm.com/articles/an-introduction-to-monads-in-scala)
  - [Demystifying the Monad in Scala](https://medium.com/free-code-camp/demystifying-the-monad-in-scala-cc716bb6f534)

- **Category Theory** `(layout)`
  - Category Theory is a branch of mathematics that deals with structures and relationships between them. In the context of Scala and functional programming, Category Theory provides…
  - ["Category Theory for Programmers" by Bartosz Milewski](https://bartoszmilewski.com/2014/10/28/category-theory-for-programmers-the-preface/)

## 20. Capabilities

Scala 3 introduces a new feature called "capabilities" as an alternative way to model effects. In short, a capability is an implicit function passed as a parameter. The function that requires a capability as a parameter declares in this way, that it will only…

  - [https://nrinaudo.github.io/articles/capabilities.html](https://nrinaudo.github.io/articles/capabilities.html)

*No subtopics.*

## 21. Typeclasses

Typeclasses are a concept used in functional programming to achieve ad-hoc polymorphism. They define a set of functions that can be implemented for a type fulfilling certain requirements, providing a way to add functionality to existing types without modifyin…

  - [Type Classes | Scala 3 - Book | Scala Documentation](https://docs.scala-lang.org/scala3/book/ca-type-classes.html)
  - [Type classes in Scala - Ad-hoc polymorphism - Scalac.io](https://scalac.io/blog/typeclasses-in-scala/)
  - [Demystifying Type Classes in Scala: A Simple Guide | by Remis Haroon | Medium](https://medium.com/@remisharoon/demystifying-type-classes-in-scala-a-simple-guide-3a4766a59818)
  - [Type Classes in Scala | Baeldung on Scala](https://www.baeldung.com/scala/type-classes)

*No subtopics.*

## 22. Type system

The Scala type system supports both object-oriented and functional programming paradigms. It is designed to be expressive and flexible, allowing developers to write concise and type-safe code. The type system includes features such as type inference, generics…

  - [Types and the Type System | Scala 3 - Book | Scala Documentation](https://docs.scala-lang.org/scala3/book/types-introduction.html)
  - [Type Hierarchies in Scala | Baeldung on Scala](https://www.baeldung.com/scala/type-hierarchies)
  - [Chapter 6. The Type System · Scala in Depth](https://livebook.manning.com/book/scala-in-depth/chapter-6)

- **Context bounds**
  - Context Bounds in Scala is a feature that provides a shorthand syntax for expressing the common pattern of a context parameter that depends on a type parameter. Context bounds are…
  - [Context Bounds | Scala 3 - Book | Scala Documentation](https://docs.scala-lang.org/scala3/book/ca-context-bounds.html)
  - [Demystifying View and Context Bounds | Baeldung on Scala](https://www.baeldung.com/scala/view-context-bounds)
  - [Context Bounds - Scala 3 - EPFL](https://dotty.epfl.ch/docs/reference/contextual/context-bounds.html)
- **Context bounds**
  - Context Bounds in Scala is a feature that provides a shorthand syntax for expressing the common pattern of a context parameter that depends on a type parameter. Context bounds are…
  - [Context Bounds | Scala 3 - Book | Scala Documentation](https://docs.scala-lang.org/scala3/book/ca-context-bounds.html)
  - [Demystifying View and Context Bounds | Baeldung on Scala](https://www.baeldung.com/scala/view-context-bounds)
  - [Context Bounds - Scala 3 - EPFL](https://dotty.epfl.ch/docs/reference/contextual/context-bounds.html)

## 23. Macros

Macros enable advanced metaprogramming capabilities, such as code generation, optimizations, and the creation of domain-specific languages (DSLs). Scala 3 macros were redesigned to be more intuitive and flexible than the previous version.

  - [Scala 3 Macros | Macros in Scala 3 | Scala Documentation](https://docs.scala-lang.org/scala3/guides/macros/macros.html)
  - [Tutorial | Macros in Scala 3 | Scala Documentation](https://docs.scala-lang.org/scala3/guides/macros/)
  - [Scala 3 macros tips & tricks | SoftwareMill Blog](https://softwaremill.com/scala-3-macros-tips-and-tricks/)
  - [Guide to Scala 3 Macros | Rock the JVM](https://rockthejvm.com/articles/scala-3-macros-comprehensive-guide)

*No subtopics.*

## 24. Testing

Testing is the process of checking if a piece of software works as expected. It involves running the software with different inputs and conditions to find any errors, bugs, or unexpected behavior. The goal is to make sure the software is reliable, stable, and…

*No subtopics.*

## 25. Backend

Backend software development in the context of programming in Scala involves creating and maintaining the server-side components of applications that handle business logic, data processing, and communication with databases or other services. Frameworks like A…

- **sttp**
  - sttp is an open-source HTTP client for Scala that provides a clean, programmer-friendly API to describe HTTP requests and handle responses. It supports various approaches to writi…
  - [Usage examples - sttp 3 documentation](https://sttp.softwaremill.com/en/v3.0.0/examples.html)
  - [Sending HTTP requests with sttp | The Scala Toolkit | Scala Documentation](https://github.com/scalatra/scalatra)
  - [Introducing sttp | SoftwareMill](https://softwaremill.com/introducing-sttp-the-scala-http-client/)
- **Play**
  - The Play Framework is an open-source web application framework that follows the model–view–controller (MVC) architectural pattern. It is written in Scala and usable from other pro…
  - [Getting Started with Play Framework](https://www.playframework.com/getting-started)
  - [Play Framework - Wikipedia](https://en.wikipedia.org/wiki/Play_Framework)
  - [What Is Play Framework? (Definition, Uses, Alternatives) | Built In](https://builtin.com/software-engineering-perspectives/play-framework)
- **Akka HTTP**
  - Akka HTTP is a modern, fast, asynchronous, and streaming-first HTTP server and client. It implements a full server- and client-side HTTP stack on top of akka-actor and akka-stream…
  - [Introduction to Akka HTTP | Baeldung](https://www.baeldung.com/akka-http)
  - [Introduction to Akka HTTP in Scala | Baeldung on Scala](https://www.baeldung.com/scala/akka-http)
  - [Sending HTTP Requests in 5 Minutes With Scala and Akka HTTP](https://dzone.com/articles/sending-http-requests-in-5-mins-with-scala-and-akk)

## 26. GUI Frameworks and Libraries

GUI frameworks and libraries provide tools and components for creating graphical user interfaces in applications. These tools handle the visual elements like windows, buttons, text fields, and other interactive elements, along with event handling to make appl…

*No subtopics.*

## 27. Effect systems

An effect system is a programming paradigm that helps manage side effects in a controlled and predictable manner. In functional programming, side effects - such as input/output operations, state changes, or exceptions - can introduce complexity and make code…

- **Cats Effect**
  - Cats Effect is a high-performance, asynchronous, composable framework for building real-world applications in a purely functional style within the Typelevel ecosystem. It provides…
  - [Cats Effect · The pure asynchronous runtime for ScalaGitHub - typelevel/cats-effect: The pure asynchronous runtime for Scala](https://typelevel.org/cats-effect/)
  - [Learning Cats Effects - Undertstanding Effects 😼 | by Francisco Perrotta | Medium](https://github.com/typelevel/cats-effect)
  - [Resource Handling in Cats Effect | Baeldung on Scala](https://www.baeldung.com/scala/cats-effect-resource-handling)
- **ZIO**
  - ZIO is a Scala framework for asynchronous and concurrent programming. It is designed to be type-safe, composable, and highly scalable, allowing developers to build safe applicatio…
  - [GitHub - zio/zio: ZIO - A type-safe, composable library for async and concurrent programming in Scala](https://github.com/zio/zio)
  - [Introduction to ZIO | Baeldung on Scala](https://www.baeldung.com/scala/zio-intro)
  - [What is ZIO? - Overview, Benefits and Case Studies](https://scalac.io/zio/)

## 28. Concurrency

Next to backend software development, concurrent programming is the other niche where Scala shines. Scala offers a number of solutions from all over the board: effect systems, actors, and so-called direct style.

*No subtopics.*

## 29. Data Handling

Data handling involves the processes of gathering, storing, and manipulating data for various purposes. It encompasses activities like reading data from different sources, transforming it into a usable format, and performing operations to analyze or modify it…

*No subtopics.*

## 30. Distributed computing

Distributed computing involves creating systems where multiple computers work together to solve complex problems by sharing resources and processing tasks across a network. Scala is particularly well-suited for distributed computing due to its ecosystem of li…

- **Spark**
  - Apache Spark is a framework for big data processing that integrates seamlessly with Scala. It provides a unified engine for various data processing tasks, including batch processi…
  - [Spark Docs](https://spark.apache.org/docs/latest/)
  - [Big Data Analysis with Scala and Spark on Coursera](https://www.coursera.org/learn/scala-spark-big-data)
  - [Apache Spark with Scala Guide](https://www.chaosgenius.io/blog/apache-spark-with-scala/)
  - +1 more

## 31. Video game engines

The video game development landscape is ruled mainly by C++, but there is a small but active scene of games developed in JVM languages - for example, Minecraft was coded in Java. Scala's interoperability with Java makes it possible to develop video games usin…

- **Indigo**
  - Indigo is a game engine written in Scala, designed specifically for functional programmers. It aims to address challenges in testing games and managing data flow and state. Indigo…
  - [Indigo](https://indigoengine.io/)
- **CosPlay**
  - CosPlay is a 2D ASCII game engine for Scala. It is designed to be a standard Scala3-based program with minimal requirements for code organization. CosPlay allows for the creation…
  - [CosPlay](https://cosplayengine.com/)
- **LibGDX with Scala** `(layout)`
  - LibGDX is a popular JVM framework for game design that can be used with Scala. It provides a set of tools for creating cross-platform games. Scala developers can use LibGDX with b…
  - [Using libGDX with Scala](https://libgdx.com/wiki/jvm-langs/using-libgdx-with-scala)
  - [scala-libgdx-examples on GitHub](https://github.com/rathboma/scala-libgdx-examples)
  - [Game Programming in Scala with Libgdx and Box2D](https://blog.matthewrathbone.com/2012/10/22/game-programming-in-scala-with-libgdx-and-box2d.html)

## 32. Macros & the Type System

Macros are pieces of code that transform other code at compile time. They allow you to perform computations and generate code based on the structure of your program, enabling powerful metaprogramming capabilities. The type system, on the other hand, is a set…

- **Monocle**
  - Monocle is an optics library for Scala and Scala.js, strongly inspired by Haskell Lens. It provides functionalities for creating and manipulating lenses, prisms, and isomorphisms.…
  - [Monocle | Lens](https://www.scala-exercises.org/monocle/lens)
  - [Introduction to Optics in Scala Using Monocle](https://www.baeldung.com/scala/monocle-optics)
  - [Optics: a hands-on introduction in Scala](https://jonaschapuis.com/2018/07/optics-a-hands-on-introduction-in-scala/)
- **Chimney** `(layout)`
  - Chimney is a Scala library that provides typeclasses and macros for intuitive and type-safe transformations between data structures. It allows for automatic derivation of transfor…
  - [Chimney Cookbook](https://chimney.readthedocs.io/en/stable/cookbook/)
  - [Introduction to Chimney](https://www.baeldung.com/scala/chimney-data-transformation-library)
- **Shapeless**
  - Shapeless is a library for type-level programming in Scala, providing functionalities for generic programming using type classes and macros. It allows for type-safe manipulation a…
  - [Getting started with Shapeless](https://jto.github.io/articles/getting-started-with-shapeless/)
- **Scalameta**
  - Scalameta is a metaprogramming tool for Scala that provides high-quality syntactic and semantic analysis and code generation. It was widely used in Scala 2 for advanced metaprogra…
  - [Introduction to code generation with Scalameta](https://www.michaelpollmeier.com/2016/12/01/scalameta-code-generation-tutorial)
  - [Scalameta: A Redesigned Scala Macros Programming Tool Library](https://blog.krybot.com/t/scalameta-a-redesigned-scala-macros-programming-tool-library/2403)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Find Resources

- **Books**
  - Books offer a structured and comprehensive way to learn a new programming language. They typically cover fundamental concepts in detail, building upon previous knowledge to provid…
- **YouTube**
  - YouTube can be a fantastic resource for learning Scala. On the platform, you can find a wide variety of content, from beginner-friendly tutorials introducing basic concepts to in-…

### Main Data Types

- **Integers**
  - Integers are whole numbers, meaning they don't have any fractional or decimal parts. In Scala, integers can be positive (like 5), negative (like -10), or zero (0). They are used f…
- **Float**
  - Floats in Scala are used to represent numbers with decimal points. They are like regular numbers but can have a fractional part, such as 3.14 or -2.7. A float uses 32 bits of memo…
- **Strings**
  - Strings represent sequences of characters. They're used to store and manipulate text. You create them by enclosing characters within double quotes, like `"Hello, world!"`. Strings…

### Pick your IDE

- **IntelliJ IDEA**
  - IntelliJ IDEA is a popular integrated development environment (IDE) that offers support for Scala through its Scala Plugin. This plugin provides essential features for Scala devel…

### Generic Types

- **Booleans**
  - Booleans represent truth values: either `true` or `false`. They are fundamental for decision-making in programs, allowing you to control the flow of execution based on conditions.…
- **Unit**
  - Unit is a data type in Scala that represents a placeholder when no meaningful value needs to be returned. It's similar to `void` in languages like Java or C. The unit type has onl…
- **Nothing**
  - `Nothing` is a special type in Scala that sits at the bottom of the type hierarchy. It's a subtype of every other type, meaning it can be used anywhere any other type is expected.…
- **Type hierarchy**
  - Generic types allow you to write code that can work with different types while maintaining type safety. Generic classes and traits take a type as a parameter within square bracket…
- **Type parameters**
  - Type parameters are used to create generic classes, traits, and methods. Type parameters are enclosed in square brackets and can be used to define methods and classes that work wi…

### Secondary Options

- **VS Code**
  - Visual Studio Code (VS Code) is a popular IDE known for its lightweight design and extensive customization options. When equipped with the Metals extension, VS Code becomes a powe…
- **VIm**
  - Vim is a highly configurable text editor known for its efficiency and features. When equipped with the Metals plugin, Vim becomes a capable environment for Scala development, offe…
- **Emacs**
  - Emacs is a highly extensible and customizable text editor known for its features and flexibility. When equipped with the Metals plugin, Emacs becomes a robust environment for Scal…
- **Zed**
  - Zed is a modern, lightweight, and highly performant code editor designed for efficiency and ease of use. It offers features like real-time collaboration, a minimalistic interface,…
- **Sublime Text**
  - Sublime Text is a sophisticated text editor known for its speed, ease of use, and features. It supports a wide range of programming languages, including Scala, through plugins and…

### Collections

- **Conversions**
  - Implicit conversions allow the compiler to automatically convert one type to another in certain situations. In Scala 3, implicit conversions are defined by a given instance of typ…
- **Array**
  - An array is a fixed-size data structure that stores elements of the same data type. Arrays in Scala are mutable, meaning their elements can be updated. Arrays provide fast and con…
- **Range**
  - A `Range` in Scala represents an ordered sequence of integers (or other numeric types) with a consistent step size. You define a range by specifying its start, end (inclusive or e…
- **List**
  - Lists are ordered, immutable collections of elements of the same type. Once a list is created, you can't change its elements directly; instead, you create a new list with the desi…
- **Vector**
  - Vectors in Scala are indexed, immutable sequences. Think of them as similar to arrays, but with the key advantage of being immutable – meaning their contents cannot be changed aft…
- **Map**
  - A Map is a collection that holds key-value pairs. Think of it like a dictionary where each key is associated with a specific value. Keys are unique within a map, and you use a key…

### Functions & Methods

- **Class**
  - A class is a blueprint for creating objects. Classes can contain methods, values, variables, types, objects, and traits. The primary constructor is defined in the class signature.…
- **trait**
  - A trait is a type that defines a contract of fields and methods, which can be either abstract (unimplemented) or concrete (implemented). Traits are used to share behavior across c…
- **Functions & Methods**
  - Functions and methods are fundamental building blocks for organizing and reusing code. A function is essentially a block of code that performs a specific task. You give it some in…
- **Method calls**
  - Method calls can be made using different syntaxes and conventions. Methods can be called using the standard dot notation (e.g., obj.method(params)) or using the infix notation (e.…
- **Anonymous Functions / Lambdas**
  - Anonymous functions, also known as lambdas, are functions without names. You define them inline where you need them, typically to pass them as arguments to other functions. They'r…
- **Total / partial functions**
  - A total function is a function that is defined for every possible input value it can be given. In contrast, a partial function is a function that is only defined for a subset of p…

### Common Collection Methods

- **Seq**
  - A `Seq` in Scala represents an ordered collection of elements. Think of it like a list where the order in which you add items matters. You can access elements by their position (i…
- **Set**
  - A Set in Scala is a collection that holds unique elements. This means no duplicates are allowed. Sets are useful when you need to ensure that each item is only present once, like…
- **Mutable collections**
  - Mutable collections are used when you need collections that can be updated or extended in place, usually for better performance. After the computations are done, you can transform…
- **find**
  - The `find` method is used on collections (like Lists, Sets, or Maps) to locate the first element that satisfies a given condition. You provide `find` with a function that checks e…
- **Filter**
  - The `filter` method in Scala collections lets you pick out the elements you want based on a condition. You give it a function that takes an element and returns `true` if you want…
- **foreach**
  - The foreach method is used to apply a function to each element of a collection for its side effects. Unlike methods like map or filter, foreach does not return a value; it is used…
- **map**
  - The map method is used to apply a function to each element of a collection and create a new collection with the same number of elements, where each element is the result of applyi…
- **flatMap**
  - The flatMap method is used to apply a function to each element of a collection and then flatten the results into a new collection. It is essentially a combination of the map metho…
- **foldLeft**
  - The foldLeft method is used to produce a single result by "folding" all the elements of a collection. The algorithm starts with a "zero" element which is paired with the first ele…
- **collect / collectFirst**
  - The collect and collectFirst methods are used to apply a partial function to elements of a collection. The collect method takes a partial function as its parameter and applies it…

### What different items mean

- **Regex**
  - Regular expressions are supported through the Regex class in the scala.util.matching package. Regular expressions (regex) are patterns used to match character combinations in stri…
- **-I2xIkYxxMhrTaajRQmG3**

### Other side boxes

- **Iterators**
  - An iterator is a mechanism to access a collection's elements sequentially in a performant way. They are often used in loops. On the other hand, they are mutable, and careless use…
- **ZIO**
  - ZIO is a Scala framework designed for asynchronous and concurrent programming. It emphasizes type safety, composability, and resource safety, making it suitable for building scala…
- **Magnolia**
  - Magnolia is a generic macro for automatic materialization of typeclasses for datatypes composed from case classes (products) and sealed traits (coproducts). It supports recursivel…

### Scala-centered

- **Implicit parameters**
  - Implicit parameters are passed to functions without having to explicitly specify them at the call site. This can make your code more concise and readable, especially when dealing…
- **ScalaCLI**
  - ScalaCLI is a command-line tool designed to simplify the process of learning and using Scala. It is optimized for speed and ease of use, making it ideal for scripts, playgrounds,…

### Common to JVM

- **sbt**
  - sbt (Scala Build Tool) is a build tool designed for Scala and Java projects. It allows developers to define tasks in Scala and run them in parallel from an interactive shell. sbt…
- **Mill**
  - Mill is a build tool designed for Java, Scala, and Kotlin projects. It focuses on speed and efficiency by automatically caching and parallelizing build tasks and tests. Mill uses…
- **Gradle**
  - Gradle is widely used for building, testing, publishing, and deploying software packages. It is known for its flexibility and efficiency in managing dependencies and resolving ver…
- **Maven**
  - Maven is a build automation and dependency management tool primarily used for Java projects. It simplifies the build process by using a Project Object Model (POM) file, typically…

### Advanced Topics

- **Scala.js**
  - Scala.js is a Scala compiler that compiles Scala code to JavaScript, enabling Scala programs to run in web browsers or Node.js. It optimizes Scala code into highly efficient JavaS…

### Integration / Performance Testing

- **Capture checking**
  - Capture Checking is an experimental feature in Scala that allows you to track which designated values are captured (i.e., stored as references) by arbitrary other values. This tra…
- **ScalaTest**
  - ScalaTest is a flexible and comprehensive testing framework for Scala. It integrates with various tools like JUnit, TestNG, Ant, Maven, sbt, ScalaCheck, and mocking frameworks suc…
- **mUnit**
  - MUnit is a Scala testing library that offers actionable errors and extensible APIs. It is designed to provide clear and helpful error messages when tests fail, making it easier to…
- **ZIO Test**
  - ZIO Test is a testing library for Scala that makes it easy to test effectual programs. It is tightly integrated with ZIO, allowing tests to be treated as immutable values, which s…
- **ScalaTest**
  - ScalaTest is a versatile testing framework for Scala that helps programmers write both integration and performance tests. For integration testing, ScalaTest allows you to test the…

### Unit Testing

- **JUnit**
  - JUnit is a popular open-source unit testing framework for Java. It is part of the xUnit family and is designed to help developers write and run repeatable tests. JUnit is widely u…
- **uTest**
  - uTest is a simple and convenient testing library for Scala. It provides essential features in their minimal form, avoiding unnecessary complexity. uTest allows you to organize tes…
- **specs2**
  - specs2 is a library for writing executable software specifications in Scala. It allows you to write specifications for individual classes (unit specifications) or entire systems (…
- **Gatling**
  - Gatling is an open-source tool for performance and load testing, particularly well-suited for testing web applications. It is built on Scala, Akka, and Netty, and allows you to wr…

### Web

- **Scalatra**
  - Scalatra is a lightweight, Sinatra-like web framework for Scala. It is designed to be simple, accessible, and easy to use, making it a practical way to learn Scala and build high-…
- **Tapir**
  - Tapir is a library to describe HTTP APIs, expose them as a server, consume as a client, and automatically document using open standards. It is designed to be fast and developer-fr…
- **http4s**
  - bb http4s is a minimal, idiomatic Scala interface for HTTP services. It is built on FS2, a streaming library that allows for processing and emitting large payloads in constant spa…
- **Laminar**
  - Laminar is a UI library for Scala.js that focuses on simplicity, expressiveness, and safety. It allows developers to build web application interfaces while keeping the UI state in…
- **Calico**
  - Calico is a pure, reactive UI library for Scala.js. It enables developers to build reactive web applications using Scala.js, integrating with libraries such as Cats Effect and FS2.
- **Slinky**
  - Slinky is a framework for writing React apps in Scala, providing an experience similar to using ES6. It allows developers to leverage Scala's type safety and functional programmin…

### Streaming

- **Ox**
  - Ox is a Scala library designed for safe direct-style streaming, concurrency, and resiliency on the JVM. It offers a comprehensive set of tools for managing concurrency, error hand…
- **Gears**
  - Gears is an experimental asynchronous programming library for Scala 3. It is designed to enable direct-style programming, structured concurrency, and is cross-platform, working on…
- **FS2**
  - FS2 is a library for purely functional, effectful, and polymorphic stream processing in the Scala programming language. Its design goals are compositionality, expressiveness, reso…
- **Kyo**
  - Kyo is a toolkit for Scala development, providing a rich standard library for development across Native, JVM, and JavaScript platforms. It introduces a novel approach based on alg…
- **Akka & Pekko Streams**
  - Akka Streams, now succeeded by Pekko Streams, provide a powerful way to handle streams of data reactively and efficiently. These libraries offer tools to define data processing pi…
- **ZIO Streams**
  - ZIO Streams is a purely functional streaming library that uses the ZIO runtime. It is designed for working with large or infinite data, providing automatic backpressure handling,…
- **Akka**
  - Akka is a suite of modules designed for building scalable, resilient, and distributed systems using the actor model. It simplifies concurrency and fault tolerance by providing a f…
- **Pekko**
  - Pekko is an open-source framework for building applications that are concurrent, distributed, resilient, and elastic. It uses the Actor Model to provide intuitive high-level abstr…

### Desktop

- **React.js**
  - React.js is a popular JavaScript library for building user interfaces, developed and maintained by Facebook. It can be integrated with Scala.js, allowing developers to write React…
- **ScalaFX**
  - ScalaFX is a UI DSL written within the Scala Language that sits on top of JavaFX. Every ScalaFX application is also a valid Scala application. It supports full interoperability wi…
- **JavaFX**
  - JavaFX is a GUI toolkit for Java designed to create rich desktop applications with modern user interfaces. It provides a comprehensive set of UI controls, supports hardware-accele…

### Android

- **Scala Android Plugin**
  - The Scala Android Plugin is a tool that allows developers to build Android applications using the Scala programming language. It integrates with the Android build system, enabling…
- **Scala on Android**
  - This is a repo for examples, small tutorials, and some chaotic notes on how to write Android apps with GraalVM, Gluon Mobile, JavaFX, and Scala.

### Database

- **Doobie**
  - Doobie is a pure functional JDBC layer for Scala and Cats. It provides a functional way to construct programs and higher-level libraries that use JDBC. Doobie is designed to be ty…
- **ScalikeJDBC**
  - ScalikeJDBC is a tidy SQL-based database access library for Scala developers. It naturally wraps JDBC APIs and provides easy-to-use APIs, making it intuitive and highly flexible.…

### JSON

- **Quill**
  - Quill is a library for database access in Scala that provides a Quoted Domain Specific Language (QDSL) to express queries in Scala and execute them in a target language. It suppor…
- **Slick**
  - Slick is a Functional Relational Mapping (FRM) library for Scala that allows developers to query and access databases in a manner similar to working with Scala collections. It pro…
- **PlayJSON**
  - PlayJSON is a Scala JSON library originally developed for use with Play Framework. It uses Jackson for JSON parsing and offers features like custom validation while parsing and au…
- **Circe**
  - Circe is a JSON library for Scala that is part of the Cats ecosystem. It provides a functional way to handle JSON data, including encoding and decoding using Encoder and Decoder t…
- **Jsoniter**
  - Jsoniter is a library for compile-time generation of safe and ultra-fast JSON codecs for Scala. It uses Scala macros to generate codecs and has its own core mechanics for parsing…
- **uPickle**
  - uPickle is a simple, fast, and dependency-free JSON serialization library for Scala. It is designed to handle statically-typed, tree-shaped, immutable data structures efficiently.…
