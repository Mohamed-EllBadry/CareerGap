# Ruby

**Track:** `ruby`
**Type:** skill
**Source stats:** 102 content boxes, 36 content edges, 5 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Ruby

Ruby is a dynamic, open-source programming language known for its simplicity and productivity. It emphasizes human readability, using a syntax that is easy to learn and write. Ruby is object-oriented, meaning everything is treated as an object, and it support…

  - [The Ruby Programming Language](https://github.com/maniramakumar/the-best-ruby-books/blob/master/books/The%20Ruby%20Programming%20Language.pdf)
  - [Ruby](https://www.ruby-lang.org/en/)
  - [Documentation](https://www.ruby-lang.org/en/documentation/)
  - [Ruby in Twenty Minutes](https://www.ruby-lang.org/en/documentation/quickstart/)
  - +4 more

*No subtopics.*

## 2. Installing Ruby

Installing Ruby involves setting up the Ruby interpreter and related tools on your system so you can run Ruby programs. This typically includes downloading a Ruby distribution, configuring your environment, and verifying the installation to ensure everything…

  - [Installing Ruby](https://www.ruby-lang.org/en/documentation/installation/)
  - [Installing Ruby](https://www.theodinproject.com/lessons/ruby-installing-ruby)
  - [How to Install Ruby on Windows, macOS, and Linux](https://dev.to/luigi_ichi/how-to-install-ruby-on-windows-macos-and-linux-35o3)
  - [Setting up Ruby on WSL2 using Rbenv](https://codex.org/2022/08/19/setting-up-ruby-wsl2.html)
  - +2 more

- **Package Managers**
  - Package managers simplify the process of installing and managing software, including Ruby, on your system. Instead of manually downloading and configuring Ruby, you can use a pack…
  - [Package Management Systems](https://www.ruby-lang.org/en/documentation/installation/#package-management-systems)
- **Installers**
  - Installers are software packages designed to simplify the process of setting up Ruby on your computer. They typically handle downloading the necessary files, configuring your syst…
  - [Installers - Ruby Docs](https://www.ruby-lang.org/en/documentation/installation/#installers)
  - [RubyInstaller (Windows)](https://rubyinstaller.org/)
  - [Ruby Stack](https://bitnami.com/stack/ruby/installer)
  - +2 more
- **Ruby Version Managers**
  - Ruby version managers are tools that allow you to install and manage multiple versions of Ruby on the same system. This is useful because different projects may require different…
  - [Managers - Ruby Docs](https://www.ruby-lang.org/en/documentation/installation/#managers)

## 3. Constants & Variables

In Ruby, variables are named storage locations that hold data, and their values can be changed during the program's execution. Constants, on the other hand, are also named storage locations, but their values are intended to remain fixed throughout the program…

  - [Variables](https://ruby-for-beginners.rubymonstas.org/variables.html)
  - [Ruby Variables](https://www.tutorialspoint.com/ruby/ruby_variables.htm)
  - [Everything You Need to Know About Ruby Constants](https://www.rubyguides.com/2017/07/ruby-constants/)
  - [Getting Started with Ruby Variables: A Beginner’s Guide](https://medium.com/@sz.soczewka/getting-started-with-ruby-variables-a-beginners-guide-d90a53eb5139)
  - +2 more

*No subtopics.*

## 4. Puts, Print, and P

`puts`, `print`, and `p` are methods in Ruby used to display output to the console. `puts` prints the given arguments followed by a newline character, `print` prints the arguments as they are without adding a newline, and `p` prints a human-readable represent…

  - [Understanding The Differences Between Puts, Print & P](https://www.rubyguides.com/2018/10/puts-vs-print/)
  - [Differences Between Print, Puts & P in Ruby](https://www.youtube.com/watch?v=9jSwVvyjAKE)

*No subtopics.*

## 5. Comments

Comments are notes in your code that the Ruby interpreter ignores. They're used to explain what the code does, making it easier for you and others to understand. You can create a single-line comment by starting a line with a `#`. For multi-line comments, you…

  - [Code Comments](https://docs.ruby-lang.org/en/master/syntax/comments_rdoc.html)
  - [How To Use Comments in Ruby](https://www.digitalocean.com/community/tutorials/how-to-use-comments-in-ruby)
  - [Comments | Ruby | Tutorial 25](https://www.youtube.com/watch?v=7wbX3OMgqn0)

*No subtopics.*

## 6. Naming Conventions

Naming conventions are a set of rules or guidelines for choosing names for variables, methods, classes, and other entities in a programming language. These conventions promote code readability, maintainability, and consistency across projects. Following a sta…

  - [Ruby Naming Convention](https://namingconvention.org/ruby/)

*No subtopics.*

## 7. Naming Conventions

Naming conventions are a set of rules or guidelines for choosing names for variables, methods, classes, and other entities in a programming language. These conventions promote code readability, maintainability, and consistency across a project. Following a st…

  - [Ruby Naming Convention](https://namingconvention.org/ruby/)

- **Integers**
  - Integers are whole numbers, meaning they don't have any fractional or decimal parts. They can be positive, negative, or zero. In programming, integers are used to represent counta…
  - [class Integer](https://docs.ruby-lang.org/en/master/Integer.html)
  - [Numbers](https://ruby-for-beginners.rubymonstas.org/built_in_classes/numbers.html)
  - [Numbers - Odin Project](https://www.theodinproject.com/lessons/ruby-basic-data-types#numbers)
- **Strings**
  - Strings are sequences of characters used to represent text. They are a fundamental data type for storing and manipulating textual information. Strings can contain letters, numbers…
  - [class String](https://docs.ruby-lang.org/en/master/String.html)
  - [Strings](https://ruby-for-beginners.rubymonstas.org/built_in_classes/strings.html)
  - [Strings - Odin Project](https://www.theodinproject.com/lessons/ruby-basic-data-types#strings)
  - +2 more
- **Arrays**
  - Arrays in Ruby are ordered collections of items. They can hold any type of data, including numbers, strings, symbols, or even other arrays. You create an array using square bracke…
  - [class Array](https://docs.ruby-lang.org/en/master/Array.html)
  - [Arrays](https://launchschool.com/books/ruby/read/arrays#whatisanarray)
  - [Arrays - Odin Project](https://www.theodinproject.com/lessons/ruby-arrays)
  - +3 more
- **Nil** `(layout)`
  - `nil` represents the absence of a value or a non-existent object. It's a special object in Ruby that signifies emptiness or the lack of a meaningful result. Think of it as a place…
  - [Nothingness and the truth](http://ruby-for-beginners.rubymonstas.org/conditionals/nothing_and_truth.html)
  - [Everything You Need to Know About Nil](https://www.rubyguides.com/2018/01/ruby-nil/)
  - [True, False, and Nil](https://ruby-for-beginners.rubymonstas.org/built_in_classes/true_false_nil.html)
  - +1 more
- **Symbols**
  - Symbols are lightweight, immutable strings often used as identifiers or names within a Ruby program. Unlike regular strings, symbols are guaranteed to be unique; Ruby only creates…
  - [class Symbol](https://docs.ruby-lang.org/en/master/Symbol.html)
  - [Symbols](https://ruby-for-beginners.rubymonstas.org/built_in_classes/symbols.html)
  - [What Are Ruby Symbols & How Do They Work?](https://www.rubyguides.com/2018/02/ruby-symbols/)
  - +1 more

## 8. Type Casting

Type casting, also known as type conversion, is the process of changing a value from one data type to another. This is often necessary when you need to perform operations that require specific data types or when you want to represent data in a different forma…

  - [Ruby type conversion](https://kddnewton.com/2021/09/09/ruby-type-conversion.html)
  - [How To Convert Data Types in Ruby](https://www.digitalocean.com/community/tutorials/how-to-convert-data-types-in-ruby)
  - [Confident Code - Ruby Implicit and Explicit Type Converters](https://whatapalaver.co.uk/ruby-implicit-explicit-type-conversion)

*No subtopics.*

## 9. Type Casting

Type casting, also known as type conversion, is the process of changing a value from one data type to another. This is often necessary when you need to perform operations that require specific data types or when you want to represent data in a different forma…

  - [Ruby type conversion](https://kddnewton.com/2021/09/09/ruby-type-conversion.html)
  - [How To Convert Data Types in Ruby](https://www.digitalocean.com/community/tutorials/how-to-convert-data-types-in-ruby)
  - [Confident Code - Ruby Implicit and Explicit Type Converters](https://whatapalaver.co.uk/ruby-implicit-explicit-type-conversion)

- **Arithmetic Operators**
  - Arithmetic operators are symbols that perform mathematical calculations on numerical values. These operators allow you to perform addition, subtraction, multiplication, division,…
  - [Arithmetical operators](https://ruby-for-beginners.rubymonstas.org/operators/arithmetical.html)
  - [Ruby - Operators](https://www.tutorialspoint.com/ruby/ruby_operators.htm)
- **Case Statements** `(layout)`
  - A `case` statement in Ruby provides a way to execute different blocks of code based on the value of a variable or expression. It's an alternative to using multiple `if/elsif/else`…
  - [Case statements](https://www.theodinproject.com/lessons/ruby-conditional-logic#case-statements)
  - [The Many Uses Of Ruby Case Statements](https://www.rubyguides.com/2015/10/ruby-case/)
  - [case..when in Ruby](https://www.youtube.com/watch?v=gsmexAC2eoM)
- **Comparison Operators**
  - Comparison operators are symbols used to compare two values. These operators evaluate to either `true` or `false` based on the relationship between the values being compared. Comm…
  - [Comparison operators](https://ruby-for-beginners.rubymonstas.org/operators/comparison.html)
  - [Ruby - Operators](https://www.tutorialspoint.com/ruby/ruby_operators.htm)
- **Logical Operators in Ruby**
  - Logical operators in Ruby let you combine or modify boolean expressions (true or false). The main ones are `&&` (and), `||` (or), and `!` (not). `&&` returns true only if both ope…
  - [Logical operators](https://ruby-for-beginners.rubymonstas.org/operators/logical.html)
  - [Ruby - Operators](https://www.tutorialspoint.com/ruby/ruby_operators.htm)
- **Assignment Operators**
  - Assignment operators in Ruby are used to assign values to variables. The most basic assignment operator is the equals sign (=), which assigns the value on the right-hand side to t…
  - [Assignment operators](https://kddnewton.com/2023/07/20/ruby-operators.html#assignment-operators)
  - [Ruby - Operators](https://www.tutorialspoint.com/ruby/ruby_operators.htm)
- **Ranges**
  - Ranges in Ruby are used to create a sequence of values. They are defined using two endpoints, which can be numbers, characters, or any objects that can be compared using the `<=>`…
  - [Range operators](https://kddnewton.com/2023/07/20/ruby-operators.html#range-operators)
  - [Ruby - Operators](https://www.tutorialspoint.com/ruby/ruby_operators.htm)

## 10. Conditional Statements

Conditional statements allow you to execute different blocks of code based on whether a certain condition is true or false. They provide a way to control the flow of your program, enabling it to make decisions and respond differently to various inputs or situ…

  - [Conditional Logic](https://www.theodinproject.com/lessons/ruby-conditional-logic#case-statements)
  - [Conditionals](https://launchschool.com/books/ruby/read/flow_control#conditionals)
  - [Ruby Explained: Conditionals and Flow Control](https://eriktrautman.com/posts/ruby-explained-conditionals-and-flow-control)

- **Unless**
  - `unless` is a conditional statement in Ruby that executes a block of code only if a specified condition is false. It's essentially the opposite of `if`. If the condition provided…
  - [Unless statements](https://www.theodinproject.com/lessons/ruby-conditional-logic#unless-statements)
  - [Read This Post 'Unless' You're Not A Ruby Developer](https://jesseduffield.com/Unless/)
  - [Ruby Programming Tutorial - 16 - unless](https://www.youtube.com/watch?v=2iysMciUQpw)
- **Conditional Statements (if, elsif, else)**
  - Conditional statements allow you to execute different blocks of code based on whether a certain condition is true or false. The `if` statement executes a block of code if a condit…
  - [Conditionals](https://ruby-for-beginners.rubymonstas.org/conditionals.html)
  - [The Beginner's Guide to Ruby If & Else Statements](https://www.rubyguides.com/ruby-tutorial/ruby-if-else/)
  - [Conditional logic](https://www.theodinproject.com/lessons/ruby-conditional-logic)
  - +1 more

## 11. Loops & Enumerations

Loops in Ruby allow you to execute a block of code repeatedly. Enumerations, on the other hand, are methods that iterate over collections like arrays and hashes, applying a block of code to each element. Both loops and enumerations provide ways to process dat…

  - [Loops and Iterators](https://launchschool.com/books/ruby/read/loops_iterators#simpleloop)
  - [Loops](https://www.theodinproject.com/lessons/ruby-loops)
  - [Ruby Loops: Repeating Something Many Times](https://www.rubyguides.com/ruby-tutorial/loops/)
  - [Ruby - Loops](https://www.tutorialspoint.com/ruby/ruby_loops.htm)

- **While Loops in Ruby**
  - A `while` loop in Ruby repeatedly executes a block of code as long as a specified condition is true. It checks the condition before each iteration, and if the condition is false f…
  - [While Loops](https://www.theodinproject.com/lessons/ruby-loops#while-loop)
  - [Ruby while Loop](https://www.programiz.com/ruby/while-loop)
  - [While Loops | Ruby | Tutorial 21](https://www.youtube.com/watch?v=3bXd6h8Zsfk)
- **For Loop**
  - The `for` loop in Ruby provides a way to iterate over a sequence of values, such as elements in an array or a range. It executes a block of code for each item in the sequence. Whi…
  - [For Loops](https://launchschool.com/books/ruby/read/loops_iterators#forloops)
  - [For loop](https://www.theodinproject.com/lessons/ruby-loops#for-loop)
  - [Ruby For Beginners #5 - Loops | For, While, Do, Do While](https://www.youtube.com/watch?v=Q_zP40toAMY)
- **Break Statement in Ruby**
  - The `break` statement in Ruby is a control flow tool used to exit a loop prematurely. When `break` is encountered within a loop (like `for`, `while`, `until`, or `each`), the loop…
  - [Understanding The Ruby Next & Break Keywords](https://www.rubyguides.com/2019/09/ruby-next-break-keywords/)
  - [Controlling Loop Execution](https://launchschool.com/books/ruby/read/loops_iterators#controllloop)
  - [Ruby Explained: Iteration](https://eriktrautman.com/posts/ruby-explained-iteration)

## 12. Conditional Statements

Conditional statements allow you to execute different blocks of code based on whether a certain condition is true or false. They provide a way to control the flow of your program, enabling it to make decisions and respond differently to various inputs or situ…

  - [Conditional Logic](https://www.theodinproject.com/lessons/ruby-conditional-logic)
  - [The Beginner's Guide to Ruby If & Else Statements](http://rubyguides.com/ruby-tutorial/ruby-if-else/)
  - [Ruby - if...else, case, unless](https://www.tutorialspoint.com/ruby/ruby_if_else.htm)

- **Querying Enumerable Collections**
  - Enumerable querying methods in Ruby allow you to gather information _about_ a collection without necessarily extracting or transforming its elements. These methods check for the p…
  - [Methods for Querying](https://ruby-doc.org/3.4.1/Enumerable.html#module-Enumerable-label-Methods+for+Querying)
  - [Getting to know Ruby's Enumerable Module](https://www.rafaelmontas.com/getting-to-know-ruby-enumerable-module/)
- **Fetching**
  - `Enumerable` comes with some methods that allow you to retrieve entries from the Enumerable, without modifying it. This includes methods to get leading and trailing elements, extr…
  - [https://ruby-doc.org/3.4.1/Enumerable.html#top](https://ruby-doc.org/3.4.1/Enumerable.html#top)
  - [Getting to know Ruby's Enumerable Module](https://www.rafaelmontas.com/getting-to-know-ruby-enumerable-module/)
  - [The Simple Yet Powerful Ruby Enumerable Module](https://www.cloudbees.com/blog/the-enumerable-module)
- **Searching and Filtering in Enumerable**
  - `Enumerable` comes with some methods that allow you to select specific elements from a collection based on certain criteria. This allows you to extract subsets of data that meet y…
  - [module Enumerable](https://ruby-doc.org/3.4.1/Enumerable.html#top)
  - [Getting to know Ruby's Enumerable Module](https://www.rafaelmontas.com/getting-to-know-ruby-enumerable-module/)
  - [Understanding Ruby - Enumerable - Searching and Filtering](https://dev.to/baweaver/understanding-ruby-enumerable-searching-and-filtering-23o7)
- **Sorting in Enumerable**
  - The `Enumerable` module in Ruby provides several methods for sorting collections. These methods allow you to arrange elements in ascending or descending order based on their natur…
  - [module Enumerable](https://ruby-doc.org/3.4.1/Enumerable.html#top)
  - [Understanding Ruby - Enumerable - Sorting and Comparing](https://dev.to/baweaver/understanding-ruby-enumerable-sorting-and-comparing-fff)
  - [Sorting short sequences with Enumerable#sort_by](https://silvercat.com/blog/sort-by-unexpected-ordering)
- **Iterating with Enumerable**
  - The `Enumerable` module in Ruby provides a collection of methods that allow you to traverse and process elements within a collection (like an array or hash). These iterating metho…
  - [module Enumerable](https://ruby-doc.org/3.4.1/Enumerable.html#top)
  - [Programación Iterating in Ruby: Enumerable and Enumerators](https://libreim.github.io/blog/2015/08/24/ruby-enumerators/)
  - [Understanding Ruby - Enumerable - Iterating and Taking](https://dev.to/baweaver/understanding-ruby-enumerable-iterating-and-taking-1fga)

## 13. Handling Exceptions

Exception handling is a mechanism to deal with errors that occur during the execution of a program. It involves identifying potential error-prone sections of code, anticipating possible exceptions, and implementing specific blocks of code to gracefully handle…

  - [Exceptions](https://docs.ruby-lang.org/en/master/language/exceptions_md.html)
  - [Exception Handling](https://docs.ruby-lang.org/en/3.4/syntax/exceptions_rdoc.html)
  - [Handling Exceptions in Ruby (begin/rescue)](https://medium.com/@alexfarmer/handling-exceptions-in-ruby-b4ba93caf538)
  - [Understanding Ruby Error Handling](https://betterstack.com/community/guides/scaling-ruby/ruby-error-handling/)
  - +1 more

- **Exception Handling with begin, rescue, and ensure**
  - Exception handling is a mechanism to deal with errors that occur during the execution of a program. In Ruby, the `begin`, `rescue`, and `ensure` keywords provide a structured way…
  - [How to Use The “Begin” & “Rescue” Keywords in Ruby](https://www.rubyguides.com/2019/06/ruby-rescue-exceptions/)
  - [Understanding Ruby Error Handling](https://betterstack.com/community/guides/scaling-ruby/ruby-error-handling/)
  - [Unlocking Ruby Keywords: Begin, End, Ensure, Rescue](https://vaidehijoshi.github.io/blog/2015/08/25/unlocking-ruby-keywords-begin-end-ensure-rescue/)
  - +1 more

## 14. Interactive Ruby (irb)

Interactive Ruby (irb) is a command-line tool that allows you to execute Ruby code interactively. It provides a read-eval-print loop (REPL) environment where you can type in Ruby expressions, and irb will immediately evaluate and display the result. This make…

  - [How To Use IRB to Explore Ruby](https://www.digitalocean.com/community/tutorials/how-to-use-irb-to-explore-ruby)
  - [Interactive Ruby](https://ruby-for-beginners.rubymonstas.org/your_tools/irb.html)
  - [Interactive Ruby](https://ruby-doc.org/docs/ruby-doc-bundle/Tutorial/part_01/first_steps.html)
  - [Interactive Ruby (irb) | Ruby | Tutorial 35](https://www.youtube.com/watch?v=9pKLGhh5mrM)

- **RubyGems** `(layout)`
  - RubyGems is a package management system for the Ruby programming language. It provides a standard format for distributing Ruby programs and libraries (called "gems"), a tool for e…
  - [RubyGems](https://rubygems.org/)
  - [Libraries](https://www.ruby-lang.org/en/libraries/)
  - [RubyGems Basics](https://guides.rubygems.org/rubygems-basics/)
  - +2 more

## 15. Date & Time

Date and Time represent specific points in time. They allow you to work with dates (year, month, day) and times (hour, minute, second) and perform operations like calculating durations, formatting dates for display, and comparing different points in time. The…

  - [class Date](https://docs.ruby-lang.org/en/master/Date.html)
  - [class Time](https://docs.ruby-lang.org/en/master/Time.html)
  - [How to Use Ruby Time & Date Classes](https://www.rubyguides.com/2015/12/ruby-time/)
  - [Ruby - Date & Time](https://www.tutorialspoint.com/ruby/ruby_date_time.htm)
  - +2 more

*No subtopics.*

## 16. Regular Expressions in Ruby

Regular expressions (regex) are patterns used to match character combinations in strings. In Ruby, you can use regex to search, replace, or validate text within strings. They are defined using forward slashes (`/pattern/`) or the `%r{pattern}` syntax and prov…

  - [class Regexp](https://docs.ruby-lang.org/en/master/Regexp.html)
  - [Mastering Ruby Regular Expressions](https://www.rubyguides.com/2015/06/ruby-regex/)
  - [Regular Expressions](https://ruby-for-beginners.rubymonstas.org/advanced/regular_expressions.html)
  - [Cool Ruby regex tricks](https://www.honeybadger.io/blog/ruby-regex-tricks/)
  - +2 more

*No subtopics.*

## 17. File I/O

File I/O involves reading data from and writing data to files. It allows your Ruby programs to interact with files on your computer's file system. You can open files, read their contents line by line or in chunks, write new data to them, or append data to exi…

  - [class IO](https://docs.ruby-lang.org/en/master/IO.html)
  - [Input & Output (IO) In Ruby: The Definitive Guide](https://www.rubyguides.com/2019/02/ruby-io/)
  - [Ruby - FIlei/o](https://www.tutorialspoint.com/ruby/ruby_input_output.htm)
  - [Reading Files | Ruby | Tutorial 26](https://www.youtube.com/watch?v=92li0A8d4io)
  - +1 more

- **Stacks & Queues** `(layout)`
  - Stacks and queues are fundamental data structures used to manage collections of items. A stack operates on the Last-In, First-Out (LIFO) principle, where the last element added is…
  - [Introduction: Stacks and Queues](https://codesignal.com/learn/courses/mastering-complex-data-structures-in-ruby/lessons/exploring-stacks-and-queues-in-ruby)
  - [Stack, Queue and Deque Data Structures in Ruby](https://medium.com/@paulndemo/stack-queue-and-deque-data-structures-in-ruby-64ce9a546247)
  - [How to Use Stacks in Ruby to Solve Problems](https://www.rubyguides.com/2017/03/computer-science-in-ruby-stacks/)
  - +1 more

## 18. Metaprogramming

Metaprogramming is essentially writing code that manipulates other code. It allows you to define methods, classes, or even modify existing ones at runtime. This means your program can dynamically adapt and change its behavior based on conditions or data it en…

  - [Metaprogramming Ruby.pdf](https://theswissbay.ch/pdf/Gentoomen%20Library/Programming/Ruby/Metaprogramming%20Ruby.pdf)
  - [Ruby Metaprogramming: How to Write Dynamic Code](https://betterstack.com/community/guides/scaling-ruby/metaprogramming/)
  - [An Introduction to Metaprogramming in Ruby](https://blog.appsignal.com/2023/07/26/an-introduction-to-metaprogramming-in-ruby.html)
  - [Ruby Metaprogramming: Real-World Examples](https://www.rubyguides.com/2016/04/metaprogramming-in-the-wild/)
  - +2 more

- **Send**
  - `send` in Ruby is a method that allows you to call other methods on an object dynamically by their name, which is passed as a symbol or string. It essentially bypasses the usual m…
  - [Metaprogramming with the send Method in Ruby](https://medium.com/nyc-ruby-on-rails/meta-programming-with-the-send-method-in-ruby-e88d568f868)
  - [send in ruby](https://www.youtube.com/watch?v=cY-wxg5z5bA)
- **define_method**
  - `define_method` is a method used to dynamically create new methods within a class or module. Instead of explicitly writing out the method definition with the `def` keyword, `defin…
  - [Dynamic method definition with ruby’s .define_method](https://medium.com/@camfeg/dynamic-method-definition-with-rubys-define-method-b3ffbbee8197)
  - [Explain Ruby's define_method like I'm five](https://dev.to/tiffanywismer/explain-rubys-definemethod-like-im-five-2807)
  - [define_method - Metaprogramming in Ruby](https://www.youtube.com/watch?v=I0itVuoprAY)
  - +1 more
- **method_missing**
  - `method_missing` is a Ruby method that gets called when you try to invoke a method on an object that doesn't exist. Instead of raising a `NoMethodError`, Ruby gives you a chance t…
  - [Metaprogramming in Ruby: method_missing](https://josh-works.medium.com/metaprogramming-in-ruby-method-missing-f6d7f7f6aef5)
  - [Ruby Metaprogramming - Method Missing](https://www.leighhalliday.com/ruby-metaprogramming-method-missing)
  - [How and why to use Ruby’s method_missing](https://www.youtube.com/watch?v=rp1luOKyT9g)
  - +1 more
- **Ruby DSLs**
  - A Domain Specific Language (DSL) is a programming language designed for a particular kind of application. Instead of being a general-purpose language that can solve a wide range o…
  - [Creating a Ruby DSL: A Guide to Advanced Metaprogramming](https://www.toptal.com/developers/ruby/ruby-dsl-metaprogramming-guide)
  - [Writing a Domain-Specific Language in Ruby](https://thoughtbot.com/blog/writing-a-domain-specific-language-in-ruby)
  - [Crafting a Ruby configuration DSL: Lessons learned](https://vaisakhvm.medium.com/crafting-a-ruby-configuration-dsl-lessons-learned-8bbb0958c670)

## 19. Concurrency & Parallelism

Concurrency and parallelism are techniques for improving the performance and responsiveness of programs by executing multiple tasks seemingly or actually at the same time. Concurrency deals with managing multiple tasks within a single program, allowing them t…

  - [Ruby Concurrency and Parallelism: A Practical Tutorial](http://toptal.com/developers/ruby/ruby-concurrency-and-parallelism-a-practical-primer)
  - [Parallelism and concurrency in Ruby](https://msuliq.medium.com/concurrency-and-parallin-ruby-91d10045d2fe)
  - [RailsConf 2016 - Introduction to Concurrency in Ruby by Thijs Cadier](https://www.youtube.com/watch?v=5AxtY4dfuwc)

- **Threads**
  - Threads allow you to run multiple blocks of code seemingly at the same time within a single program. Think of them as lightweight processes that share the same memory space. This…
  - [Thread](https://docs.ruby-lang.org/en/master/Thread.html)
  - [How to Use Ruby Threads: An Easy To Understand Tutorial](https://www.rubyguides.com/2015/07/ruby-threads/)
  - [Untangling Ruby Threads](https://thoughtbot.com/blog/untangling-ruby-threads)
  - +1 more
- **Threads**
  - Threads are a way to achieve concurrency within a single process. They allow multiple parts of a program to execute seemingly simultaneously by sharing the same memory space. This…
- **Mutex**
  - A mutex (mutual exclusion) is a synchronization primitive that provides exclusive access to a shared resource. It essentially acts as a lock, ensuring that only one thread or proc…

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Floats**
  - Floats represent real numbers with fractional parts in Ruby. They are used to store numerical values that require more precision than integers can provide. Floats are typically re…
- **Booleans**
  - Booleans represent truth values: either `true` or `false`. They are fundamental for decision-making in Ruby code, allowing programs to execute different blocks of code based on wh…
- **Ruby Hashes**
  - Hashes are collections of key-value pairs. Think of them like dictionaries, where each word (the key) has a definition (the value). Keys are unique within a hash, and they are use…

### Methods (aka functions)

- **Until Loop**
  - The `until` loop in Ruby executes a block of code as long as a specified condition is false. It repeatedly runs the code within the loop until the condition becomes true. Think of…
- **do/while Loops**
  - `do/while` loops are a type of control flow statement that executes a block of code at least once, and then repeatedly executes the block as long as a specified condition is true.…
- **Each**
  - `each` is a fundamental method in Ruby used to iterate over elements within a collection, such as an array or a hash. It applies a given block of code to each element in the colle…
- **Times Loop**
  - The `times` method in Ruby is a simple way to execute a block of code a specified number of times. It's called on an integer, and the block is executed that many times, with an op…
- **Next Keyword in Loops**
  - The `next` keyword in Ruby provides a way to skip the current iteration of a loop and proceed directly to the next iteration. When `next` is encountered within a loop (like `for`,…
- **Redo**
  - `redo` is a control flow statement in Ruby used within loops (like `for`, `while`, `until`) and iterators (like `each`, `map`). When `redo` is encountered, it restarts the current…
- **Defining Methods**
  - Methods, also known as functions in other programming languages, are reusable blocks of code designed to perform a specific task. Defining a method involves specifying its name, t…
- **Method Parameters**
  - Method parameters, also called arguments, are the values you pass into a method when you call it. There are several types: required parameters, which must be provided; optional pa…

### Blocks, Procs & Lambdas

- **Scope**
  - Scope refers to the visibility and accessibility of variables within different parts of a program. It determines where a variable can be accessed and used. Understanding scope is…
- **Chaining Methods**
  - Chaining methods in Ruby lets you call multiple methods on an object in a single line of code. This works because most methods in Ruby return an object (often `self`, the object t…
- **Blocks**
  - Blocks are chunks of code that can be passed to methods as if they were arguments. They are defined using either `do...end` or curly braces `{}`. Blocks are not objects themselves…
- **Procs**
  - A Proc in Ruby is an object that represents a block of code that can be stored, passed around, and executed later. Think of it as a named, reusable chunk of code. Unlike regular m…

### Package Management

- **Bundler**
  - Bundler is a dependency manager for Ruby. It ensures that an application uses the exact versions of gems (Ruby libraries) that it needs to function correctly. It tracks and instal…

### Environments

- **RVM**
  - RVM (Ruby Version Manager) is a command-line tool that allows you to easily manage multiple Ruby environments on a single system. It enables you to install, manage, and work with…
- **Rbenv**
  - Rbenv is a command-line tool that allows you to easily manage multiple Ruby environments (versions) on a single system. It works by intercepting Ruby commands and determining whic…

### Data Structures & Algorithms

- **Search Algorithms**
  - Search algorithms are methods used to find a specific element within a collection of data, like an array or a hash. These algorithms work by systematically checking each element i…
- **Sorting Algorithms**
  - Sorting algorithms are methods used to rearrange a collection of items (like numbers, strings, or objects) into a specific order, such as ascending or descending. These algorithms…
- **Recursion**
  - Recursion is a programming technique where a function calls itself within its own definition. This creates a loop-like behavior, but instead of using explicit loops (like `for` or…

### Classes & Objects

- **Lambdas**
  - Lambdas are anonymous functions, meaning they are functions without a name. They are objects in Ruby and can be treated like any other object, such as being passed as arguments to…
- **Defining Classes**
  - A class is a blueprint for creating objects. It defines the attributes (data) and behaviors (methods) that objects of that class will possess. Defining a class involves specifying…
- **Instance Variables**
  - Instance variables in Ruby are variables that hold data specific to an object. They are defined within a class but belong to individual instances (objects) of that class. You crea…
- **Attributes Accessors**
  - Attributes accessors provide a convenient way to access and modify the instance variables of a class. They automatically generate methods for reading (getting) and writing (settin…

### Advanced Topics

- **Inheritance**
  - Inheritance in Ruby allows a class (the subclass or derived class) to inherit properties and behaviors from another class (the superclass or base class). This promotes code reuse…
- **Modules & Mixins**
  - Modules in Ruby are collections of methods, classes, and constants. They provide a way to namespace and prevent naming conflicts. Mixins allow you to incorporate module functional…
- **Closures**
  - A closure is a block of code that can be passed around and executed later, even after the scope in which it was originally defined has ended. It "closes over" its surrounding envi…
- **Method Lookup**
  - Method lookup is the process a programming language uses to determine which method to execute when a method is called on an object. It involves searching through the object's clas…
- **Monkey Patching**
  - Monkey patching is a technique that allows you to add, modify, or replace existing code in a class or module at runtime. This means you can change the behavior of classes and modu…
- **Refinements**
  - Refinements provide a way to modify the behavior of a class or module within a specific scope, without affecting the global definition of that class or module. This allows you to…
- **Singleton Classes**
  - A singleton class in Ruby is a special kind of class that is associated with a single object. It allows you to define methods that are specific to that particular object, without…

### Debugging

- **Fibers**
  - Fibers are a lightweight concurrency construct that allows you to create code blocks that can be paused and resumed. They provide a way to implement cooperative multitasking withi…
- **Pry**
  - Pry is a powerful Ruby runtime developer console and an alternative to `irb`. It offers features like syntax highlighting, code browsing, documentation lookup, and the ability to…
- **Debugging with IRB**
  - IRB (Interactive Ruby) is a powerful tool for debugging Ruby code. It allows you to execute Ruby code line by line, inspect variables, and test code snippets in real-time. This in…
- **Byebug**
  - Byebug is a powerful debugger for Ruby programs. It allows you to step through your code line by line, inspect variables, set breakpoints, and evaluate expressions in real-time. T…

### Pick a Framework

- **Ruby on Rails**
  - Ruby on Rails is a server-side web application framework written in Ruby under the MIT License. Rails is a model-view-controller (MVC) framework, providing default structures for…
- **Rack**
  - Rack provides a minimal interface between web servers and Ruby frameworks. By abstracting the connection between the server and the application, Rack allows developers to write Ru…

### Testing

- **Debug**
  - `debug` is a powerful debugging tool integrated directly into Ruby. It allows developers to step through code execution, inspect variables, set breakpoints, and evaluate expressio…
- **RSpec**
  - RSpec is a testing tool for Ruby. It provides a domain-specific language (DSL) for writing tests in a clear and readable format. RSpec focuses on behavior-driven development (BDD)…
- **Minitest**
  - Minitest is a complete testing suite for Ruby. It provides support for test-driven development (TDD), behavior-driven development (BDD), mocking, and benchmarking. It's a lightwei…
- **Test::Unit**
  - Test::Unit is a testing framework for Ruby, providing a structure for writing and running tests. It allows developers to define test cases as methods within classes, making it eas…

### IDEs

- **Sinatra**
  - Sinatra is a lightweight and flexible Domain Specific Language (DSL) for creating web applications in Ruby with minimal effort. It provides a simple way to map routes to Ruby code…

### Linting & Formating

- **VS Code Ruby Extension**
  - The VS Code Ruby extension enhances the Visual Studio Code editor with features specifically designed for Ruby development. It provides functionalities like syntax highlighting, c…
- **RubyMine**
  - RubyMine is an Integrated Development Environment (IDE) specifically designed for Ruby and Ruby on Rails development. It provides a comprehensive suite of tools for coding, testin…
- **RuboCop**
  - RuboCop is a static code analyzer and formatter for Ruby. It inspects Ruby code and reports style issues, potential errors, and code smells based on a community-driven Ruby style…
- **Standard**
  - Standard is a Ruby gem that automatically formats and lints Ruby code, aiming to enforce a consistent style across projects. It combines the functionality of linters like RuboCop…

### Documentation

- **RDoc**
  - RDoc is a documentation generator for Ruby source code. It parses Ruby files and creates HTML or other formatted documentation based on comments and code structure. It's the stand…
- **YARD**
  - YARD (Yet Another Ruby Documentation) is a documentation generation tool for the Ruby programming language. It allows developers to create comprehensive and consistent documentati…

## Needs a human look

- 4 archived items could not be placed

## Unplaced archived items

- Enumerable (`7lMZv3oRfC1UWAOfRvvwC`): no matching graph node
- Fibers (`ZSBRUhjgQNJNbCuLYEiJJ`): no matching graph node
- Running Ruby (`cfT4N5gu00Gz1ST9c3o8-`): no matching graph node
- Everything is an Object (`vnDB786JPJGLIEbaQuXn2`): no matching graph node
