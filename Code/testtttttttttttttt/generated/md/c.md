# C Programming

**Track:** `c`
**Type:** skill
**Source stats:** 141 content boxes, 63 content edges, 15 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

C is a general-purpose programming language created in the early 1970s at Bell Labs by Dennis Ritchie. It gives direct access to memory and hardware while staying close to the machine, which makes it fast and predictable but also demands more care from the pr…

  - [Learn C](https://www.learn-c.org/)
  - [The C Programming Language - 2nd Edition](https://seriouscomputerist.atariverse.com/media/pdf/book/C%20Programming%20Language%20-%202nd%20Edition%20%28OCR%29.pdf)
  - [C Programming and Memory Management - Full Course](https://www.youtube.com/watch?v=rJrd2QMVbGM)
  - [C Programming Full Course for free](https://www.youtube.com/watch?v=xND0t1pr3KY)

- **Applications**
  - C shows up in operating system kernels (Linux, Windows internals), embedded systems and microcontrollers, device drivers, database engines, and performance-critical libraries. Man…
  - [Applications of C Programming That Will Make You Fall In Love With C](https://data-flair.training/blogs/applications-of-c/)
  - [What are common uses of C in the real world outside of embedded and OS dev?](https://www.reddit.com/r/C_Programming/comments/llwg2e/what_are_common_uses_of_c_in_the_real_world/)
- **C vs Assembly**
  - Assembly language maps almost directly to a specific CPU's instruction set, so code written for one processor architecture will not run on another without a rewrite. C sits one le…
  - [C versus Assembly](https://www.dspguide.com/ch28/5.htm#:~:text=Programs%20written%20in%20assembly%20can,almost%20always%20the%20first%20choice.)
  - [Comparing C to machine language](https://www.youtube.com/watch?v=yOyaJXpAYZQ)
- **C vs C++**
  - C is a procedural language with manual memory management and no built-in support for classes, inheritance, or exceptions. C++ extends C with object-oriented features, templates, t…
  - [Visit the Dedicated C++ Roadmap](https://roadmap.sh/cpp)
  - [C++ vs. C: When (and when not) to use each language](https://roadmap.sh/cpp/vs-c)
  - [C vs C++](https://www.reddit.com/r/C_Programming/comments/34tes5/c_vs_c/)
  - +1 more

## 2. Setting up

Setting up C means installing a compiler, choosing an editor, and confirming that a simple program builds and runs on the local machine. The exact steps differ by operating system, since Linux and macOS often ship with a compiler already available while Windo…

  - [C Get Started](https://www.w3schools.com/c/c_getstarted.php)
  - [C - Environment Setup](http://tutorialspoint.com/cprogramming/c_environment_setup.htm)
  - [Start C programming in 15 minutes! ⚙️](https://www.youtube.com/watch?v=2ciUcosJFBc)

- **Installing C**
  - Installing C means installing a compiler such as GCC or Clang, since C itself is just a language specification with no official installer. On Linux, package managers like apt or d…
  - [C - Environment Setup](https://www.tutorialspoint.com/cprogramming/c_environment_setup.htm)
  - [ES Skip navigation installing c Create Avatar image How to Set up Visual Studio Code for C and C++ Programming](https://www.youtube.com/watch?v=1PBD5qFWdq8)
- **Running your First Program**
  - Running a first C program means writing a small source file, usually one that prints "Hello, World!", compiling it with a tool like GCC, and executing the resulting binary. This p…
  - [C - Program Structure](https://www.tutorialspoint.com/cprogramming/c_program_structure.htm)
  - [C - Hello World](https://www.tutorialspoint.com/cprogramming/c_hello_world.htm)
  - [Your First Program in C (For Windows Users)](https://www.instructables.com/Your-first-program-in-C-For-Windows-users/)
  - +1 more
- **Code Editors / IDEs**
  - C can be written in a plain text editor, a lightweight code editor, or a full IDE, and the choice affects how much tooling support you get for things like autocomplete, debugging,…
  - [what are some good, simple C IDEs for the modern day?](https://www.reddit.com/r/C_Programming/comments/1ai3chm/what_are_some_good_simple_c_ides_for_the_modern/)

## 3. Variables

A variable in C is a named piece of memory that holds a value of a specific type, such as an integer or a character. Every variable must be declared with a type before use, since C is statically typed and does not infer types automatically. Variables can be r…

  - [C Variables](https://www.w3schools.com/c/c_variables.php)
  - [C - Variables](https://www.tutorialspoint.com/cprogramming/c_variables.htm)
  - [C variables 💰](https://www.youtube.com/watch?v=aIQk1O08zpg)

- **Declaration vs Definition**
  - A declaration tells the compiler that a variable or function exists and states its type, without necessarily allocating memory or providing a function body. A definition actually…
  - [C - Variables](https://www.tutorialspoint.com/cprogramming/c_variables.htm)
  - [Declaration vs. Definition of a variable in C](https://www.youtube.com/watch?v=TtJw4VUYsiM)
  - [C variables 💰](https://www.youtube.com/watch?v=aIQk1O08zpg)
- **Initialization**
  - Initialization is giving a variable its first value at the point it is created, as in `int count = 0;`. Uninitialized local variables in C hold indeterminate values, whatever bits…
  - [C - Variables](https://www.tutorialspoint.com/cprogramming/c_variables.htm)
- **Printing Variables**
  - Printing variables in C typically uses the `printf` function from the standard library, with format specifiers like `%d` for integers, `%f` for floats, or `%s` for strings telling…
  - [C Output (Print Text)](https://www.w3schools.com/c/c_output.php)
  - [printf() Function in C](https://www.tutorialspoint.com/cprogramming/c_printf_function.htm)
  - [printf Basics | C Programming Tutorial](https://www.youtube.com/watch?v=ycKZKDCMMzM)

## 4. Data Types

A data type in C defines what kind of value a variable can hold and how much memory it occupies, such as an integer, a floating-point number, or a character. C provides a small set of basic types built into the language, along with qualifiers and extended typ…

  - [C Data Types](https://www.w3schools.com/c/c_data_types.php)
  - [C - Data Types](https://www.tutorialspoint.com/cprogramming/c_data_types.htm)
  - [C data types 📊](https://www.youtube.com/watch?v=1eyf1-RU_eg)

- **Type Conversion**
  - Type conversion changes a value from one data type to another, either automatically by the compiler (implicit conversion) or explicitly by the programmer using a cast, such as `(i…
  - [Type Casting in C](https://www.tutorialspoint.com/cprogramming/c_type_casting.htm)
  - [C Type Conversion](https://www.w3schools.com/c/c_type_conversion.php)
  - [Type Conversion in C |](https://www.youtube.com/watch?v=xi2wf0Zy2Y4)
- **Type Qualifiers**
  - Type qualifiers add extra meaning to a variable's declaration beyond its basic type, telling the compiler how the variable can be used or how it might change. C provides four stan…
  - [Type Qualifiers](https://learn.microsoft.com/en-us/cpp/c-language/type-qualifiers?view=msvc-170)
  - [Type Qualifiers in C](https://www.naukri.com/code360/library/type-qualifiers-in-c)
  - [_Atomic keyword in C](https://aticleworld.com/what-is-_atomic-keyword-in-c/)

## 5. Operators

Operators in C are symbols that perform operations on values and variables, such as addition, comparison, or bitwise manipulation. They are grouped into categories including arithmetic, comparison, logical, bitwise, and ternary operators. Each category has it…

  - [C Operators](https://www.tutorialspoint.com/cprogramming/c_operators.htm)
  - [C Operators - C Programming for Beginners](https://www.youtube.com/watch?v=_57FcSBtJNU)

- **Comparison**
  - Comparison operators, such as `==`, `!=`, `<`, `>`, `<=`, and `>=`, evaluate two values and produce a result of 1 (true) or 0 (false). They are commonly used in conditions for `if…
  - [Comparison Operators](https://www.tutorialspoint.com/cprogramming/c_relational_operators.htm)
  - [C Comparison Operators](https://www.w3schools.com/c/c_operators_comparison.php)
- **Logical** `(layout)`
  - Logical operators, `&&` (AND), `||` (OR), and `!` (NOT), combine or invert boolean conditions and are typically used in control flow statements. C uses short-circuit evaluation, m…
  - [Logical Operators in C](https://www.tutorialspoint.com/cprogramming/c_logical_operators.htm)
- **Ternary** `(layout)`
  - The ternary operator, written as `condition ? value_if_true : value_if_false`, is a compact way to write a simple if-else expression that returns a value. It is the only operator…
  - [Ternary Operator in C](https://www.tutorialspoint.com/cprogramming/c_ternary_operator.htm)
  - [Ternary Operator in C |](https://www.youtube.com/watch?v=05xv2nMj6Ls)
- **Bitwise**
  - Bitwise operators manipulate individual bits within a value, including AND (`&`), OR (`|`), XOR (`^`), NOT (`~`), and the shift operators (`<<`, `>>`). They are used in low-level…
  - [Bitwise operators](https://www.tutorialspoint.com/cprogramming/c_bitwise_operators.htm)
  - [C bitwise operators 🔣](https://www.youtube.com/watch?v=BGeOwlIGRGI)

## 6. Control Flow

Control flow determines the order in which statements in a program execute, using constructs like conditionals and loops instead of running every line top to bottom unconditionally. C provides `if`/`else` and `switch` for branching, and `for`, `while`, and `d…

  - [C - Decision Making & Control Statements](https://www.tutorialspoint.com/cprogramming/c_decision_making.htm)
  - [C - Loops](https://www.tutorialspoint.com/cprogramming/c_loops.htm)
  - [Conditionals & Loops in C](https://www.youtube.com/playlist?list=PLBlnK6fEyqRgZq4a-SMViZr-V8jlvCioJ)

- **if else / switch**
  - The `if`/`else` statement branches execution based on whether a condition evaluates to true or false, and can be chained with `else if` for multiple conditions. The `switch` state…
  - [If Statement](https://www.tutorialspoint.com/cprogramming/if_statement_in_c.htm)
  - [Switch Statement in C](https://www.tutorialspoint.com/cprogramming/switch_statement_in_c.htm)
  - [Conditionals (if-else, Nested if and else if)](https://www.youtube.com/watch?v=Led5aHdLoT4&list=PLBlnK6fEyqRgZq4a-SMViZr-V8jlvCioJ&index=1)
  - +1 more
- **for / while / do while loops**
  - C offers three loop constructs: `for`, which bundles initialization, condition, and increment in one line and suits a known number of iterations; `while`, which checks its conditi…
  - [For Loop](https://www.tutorialspoint.com/cprogramming/c_for_loop.htm)
  - [While Loop](https://www.tutorialspoint.com/cprogramming/c_while_loop.htm)
  - [Do-While Loop](https://www.tutorialspoint.com/cprogramming/c_do_while_loop.htm)
  - +1 more

## 7. Functions

A function in C is a named, reusable block of code that takes inputs (parameters), performs some computation, and optionally returns a value. Functions must be declared, either with a prototype or a full definition, before they are used, so the compiler knows…

  - [Functions in C](https://www.tutorialspoint.com/cprogramming/c_functions.htm)
  - [C Functions](https://www.w3schools.com/c/c_functions.php)
  - [C functions 📞](https://www.youtube.com/watch?v=ou_G7_zodR4)
  - [Function Basics | C Programming Tutorial](https://www.youtube.com/watch?v=NGQoKF2Ggt8)

- **main Function**
  - The `main` function serves as the designated entry point where the execution of every C program begins. When a program is run, the operating system calls this specific function to…
  - [C main Function](https://www.tutorialspoint.com/cprogramming/c_main_function.htm)
  - [Details about the main function](https://www.youtube.com/watch?v=2dsSGnmbXNM)
- **Recursive Functions**
  - A recursive function is one that calls itself, either directly or indirectly, to solve a problem by breaking it into smaller instances of the same problem. Every recursive functio…
  - [C Recursion](https://www.tutorialspoint.com/cprogramming/c_recursion.htm)
  - [Recursion in C](https://www.youtube.com/watch?v=kepBmgvWNDw)
- **Variable Scopes**
  - Variable scope determines where in a program a variable can be accessed. Variables declared inside a function or block are local and only visible within that block, while variable…
  - [C Scope Rules](https://www.tutorialspoint.com/cprogramming/c_scope_rules.htm)
  - [Scope of Variables - Local vs Global](https://www.youtube.com/watch?v=elMQ5YtZPxA&t=19s)
- **Variadic Functions**
  - Variadic functions accept a variable number of arguments, like `printf`, which can take any number of values depending on its format string. They are declared using an ellipsis (`…
  - [Variadic Functions in C](https://www.tutorialspoint.com/cprogramming/c_variadic_functions.htm)
  - [How to create functions with a variable number of arguments](https://www.youtube.com/watch?v=3iX9a_l9W9Y)
- **Command-Line Arguments**
  - Command-line arguments let a program receive input when it starts, passed through `main`'s parameters: `argc`, the count of arguments, and `argv`, an array of strings containing t…
  - [Command Line Arguments in C](https://www.tutorialspoint.com/cprogramming/c_command_line_arguments.htm)
  - [Command Line Arguments](https://www.youtube.com/watch?v=wa2AfzyOff0)

## 8. Pointers & Memory

Pointers and memory concepts cover how C represents and manages memory directly, rather than hiding it behind automatic garbage collection. A pointer is a variable that stores the memory address of another value, giving direct access to and control over memor…

  - [Pointers](https://www.learn-c.org/en/Pointers)
  - [C pointers](http://tutorialspoint.com/cprogramming/c_pointers.htm)
  - [Pointers: you will never ask about pointers again after watching this video](https://www.youtube.com/watch?v=2ybLD6_2gKM&t=438s)
  - [C pointers explained👉](https://www.youtube.com/watch?v=DplxIq0mc_Y)

*No subtopics.*

## 9. Arrays

An array in C is a fixed-size, contiguous block of memory holding multiple elements of the same type, accessed using an index starting at zero. The size of an array must be known at compile time unless it is allocated dynamically on the heap. Arrays decay int…

  - [C Arrays](https://www.w3schools.com/c/c_arrays.php)
  - [C Arrays](https://www.programiz.com/c-programming/c-arrays)
  - [Arrays in C are easy! 🗃️](https://www.youtube.com/watch?v=6Hk2aE_SRzY)

*No subtopics.*

## 10. Strings

C represents strings as arrays of `char` terminated by a null character (`\0`), rather than as a distinct string type. Because of this, string handling relies on knowing exactly where the null terminator is, and functions like `strlen`, `strcpy`, and `strcmp`…

  - [C Strings](https://www.w3schools.com/c/c_strings.php)
  - [C/Strings](https://www.cs.yale.edu/homes/aspnes/pinewiki/C%282f%29Strings.html)
  - [String Basics | C Programming Tutorial](https://www.youtube.com/watch?v=60OI5tzmkCw)
  - [String In Char Array VS. Pointer To String Literal](https://www.youtube.com/watch?v=Qp3WatLL_Hc)

- **Structs** `(layout)`
  - A `struct` groups multiple variables, possibly of different types, under a single name, so related data can be treated as one unit. Each field, or member, is accessed using the do…
  - [C Structures (structs)](https://www.w3schools.com/c/c_structs.php)
  - [Struct declaration](https://en.cppreference.com/c/language/struct)
  - [C structs 🏠](https://www.youtube.com/watch?v=oKXP1HZ8xIs)

## 11. Common Data Structures

Beyond the built-in array, C programmers commonly build their own data structures using structs and pointers, since the language does not provide these as ready-made library types. Common examples include dynamic arrays that grow as needed, linked lists that…

- **Dynamic Arrays**
  - A dynamic array is an array-like structure that can grow or shrink at runtime, typically implemented by allocating memory on the heap and reallocating a larger block, often using…
  - [Dynamic Arrays in C](https://www.bytesbeneath.com/p/dynamic-arrays-in-c?hide_intro_popup=true)
  - [Dynamic arrays in C: An implementation guide](https://medium.com/@sohaib.arshid101/dynamic-arrays-in-c-an-implementation-guide-4a959de94332)
  - [Dynamic Arrays in C](https://www.youtube.com/watch?v=_KSKH8C9Gf0)
- **Hash Maps** `(layout)`
  - A hash map stores key-value pairs and uses a hash function to convert each key into an index into an underlying array, allowing average constant-time lookup, insertion, and deleti…
  - [How to implement a hash table (in C)](https://benhoyt.com/writings/hash-table-in-c/)
  - [Understanding and implementing a Hash Table (in C)](https://www.youtube.com/watch?v=2Ti5yvumFTU)
- **Linked Lists**
  - A linked list stores a sequence of elements as separate nodes, where each node contains a value and a pointer to the next node, rather than storing elements contiguously like an a…
  - [Linked lists](https://www.learn-c.org/en/Linked_lists)
  - [Understanding and implementing a Linked List in C and Java](https://www.youtube.com/watch?v=VOpjAHCee7c)
- **Ring Buffers / FIFO Queues**
  - A ring buffer, or circular buffer, is a fixed-size buffer that wraps around to the beginning once it reaches the end, making it efficient for implementing first-in-first-out queue…
  - [Creating a Circular Buffer in C and C++](https://embeddedartistry.com/blog/2017/05/17/creating-a-circular-buffer-in-c-and-c/)
  - [Circular Buffer | Circular Buffer Implementation in C](https://www.youtube.com/watch?v=uvD9_Wdtjtw)

## 12. User-Defined Types

User-defined types let a programmer group related data or give existing types new names, going beyond the basic built-in types. C provides `struct` for grouping different types together, `union` for storing different types in the same memory, `enum` for namin…

  - [A Beginner’s Guide to Data Types in C Programming](https://medium.com/@c2w.extras/a-beginners-guide-to-data-types-in-c-programming-mastering-memory-and-variables-f2602a4a3464)
  - [User Defined Datatypes in C Language | C Tutorial for Beginners](https://www.youtube.com/watch?v=DIbmZn6ZgKU)

- **Typedef**
  - `typedef` creates an alias for an existing type, which can shorten complex type declarations or make code more portable and readable, for example `typedef unsigned long size_t;`.…
  - [Typedef in C](https://www.tutorialspoint.com/cprogramming/c_typedef.htm)
  - [C typedef 📛](https://www.youtube.com/watch?v=CI9dRTvzgqE)
- **Unions** `(layout)`
  - A `union` allows multiple members to share the same memory location, so only one member holds a valid value at any given time, and the union's size equals that of its largest memb…
  - [Unions in C](https://www.tutorialspoint.com/cprogramming/c_unions.htm)
  - [Union declaration](https://en.cppreference.com/c/language/union)
  - [Introduction to Unions in C](https://www.youtube.com/watch?v=oySsPUDr35U)
- **Enums**
  - An `enum` defines a type consisting of a set of named integer constants, making code more readable than using raw numbers to represent a fixed set of options, such as days of the…
  - [C Enumeration (enum)](https://www.w3schools.com/c/c_enums.php)
  - [Enumerations](https://en.cppreference.com/c/language/enum)
  - [Learn enums in 8 minutes! 📅](https://www.youtube.com/watch?v=sU0XQ3jSsu8)

## 13. Structuring Codebase

Structuring a C codebase covers how to organize code across multiple files as a project grows beyond a single source file. This includes splitting declarations into header files, controlling which variables and functions are visible outside a file using linka…

- **Header Files**
  - Header files, with a `.h` extension, contain declarations, such as function prototypes, struct definitions, and macros, that are shared across multiple source files using `#includ…
  - [Header Files in C](https://www.tutorialspoint.com/cprogramming/c_header_files.htm)
  - [C Organize Code](https://www.w3schools.com/c/c_organize_code.php)
  - [why do header files even exist?](https://www.youtube.com/watch?v=tOQZlD-0Scc)
- **Linkage**
  - Linkage determines whether a name, like a variable or function, refers to the same entity when it appears in multiple files. External linkage means the name is visible and shared…
  - [Linkage in C and C++](https://www.embedded.com/linkage-in-c-and-c/)
  - [Storage Duration and Linkage in C and C++ - Dan Saks](https://www.youtube.com/watch?v=0kgTuWkyorc)

## 14. Error Handling

C has no built-in exception mechanism like some other languages, so error handling relies on conventions such as checking return values, setting the global `errno` variable, and in some cases using program termination through exit codes. This puts more respon…

  - [C Error Handling](https://www.w3schools.com/c/c_error_handling.php)
  - [The different ways to handle errors in C](https://mccue.dev/pages/7-27-22-c-errors)
  - [Error Handling | C Programming Tutorial](https://www.youtube.com/watch?v=OOuZLI5ingc)

- **errno**
  - `errno` is a global variable, declared in `<errno.h>`, that many standard library functions set to a specific error code when they fail. It is not automatically reset to zero on s…
  - [Errno and Error Management in C](https://www.codequoi.com/en/errno-and-error-management-in-c/)
  - [A Guide to Error Handling in C](https://psychocod3r.wordpress.com/2019/04/02/a-guide-to-error-handling-in-c/)
  - [Handling Errors in C/Unix (perror, strerror, errno)](https://www.youtube.com/watch?v=IZiUT-ipnj0)
- **Exit Codes**
  - An exit code is a small integer that a program returns to the operating system when it finishes, indicating whether it succeeded or failed, and if it failed, sometimes why. By con…
  - [Exit Codes in Linux C Programming](https://medium.com/@linuxrootroom/exit-codes-in-linux-c-programming-14dd90c4b48d)
  - [exit](https://en.cppreference.com/c/program/exit)
  - [Getting exit status code in C](https://www.youtube.com/watch?v=DiNmwwQWl0g)
- **Input / Output** `(layout)`
  - The standard library's I/O functions, declared mainly in `<stdio.h>`, handle reading from and writing to streams, including the console and files. Common functions include `printf…
  - [File input/output](https://cppreference.com/c/io)
  - [File Access Basics | C Programming Tutorial](https://www.youtube.com/watch?v=HQNsriyMhtY)
- **setjmp / longjmp**
  - `setjmp` and `longjmp`, declared in `<setjmp.h>`, implement a non-local jump that lets a program save an execution point with `setjmp` and later jump back to it with `longjmp`, po…
  - [setjmp(), longjmp(), and Exception Handling in C](https://dev.to/pauljlucas/setjmp-longjmp-and-exception-handling-in-c-1h7h)
  - [Can I Handle Exceptions with Try Catch in C? (setjmp, longjmp)](https://www.youtube.com/watch?v=eQcRcgOnl9o)
- **Data Utilities** `(layout)`
  - Data utility functions, largely from `<stdlib.h>`, provide general-purpose operations such as memory allocation (`malloc`, `free`), converting strings to numbers (`atoi`, `strtol`…
  - [C stdlib (stdlib.h) Library](https://www.w3schools.com/c/c_ref_stdlib.php)
  - [C Library - \<stdlib.h\>](https://www.tutorialspoint.com/c_standard_library/stdlib_h.htm)

## 15. File I/O

File input/output in C is done through the standard library's stream-based functions, which let a program open, read from, write to, and close files. Streams abstract away the underlying operating system details of file access behind a consistent interface. F…

  - [C File Handling](https://www.programiz.com/c-programming/c-file-input-output)
  - [Exploring File I/O in C📁](https://dev.to/angelotheman/exploring-file-io-in-c-1j07)
  - [File Access Basics | C Programming Tutorial](https://www.youtube.com/watch?v=HQNsriyMhtY)
  - [Reading and Writing Files in C, two ways (fopen vs. open)](https://www.youtube.com/watch?v=BQJBe4IbsvQ)

- **Streams**
  - A stream in C is an abstraction representing a source or destination of data, such as a file, the keyboard, or the screen, accessed through a `FILE *` pointer. The standard librar…
  - [C programming/Stream IO](https://en.wikibooks.org/wiki/C_programming/Stream_IO)
- **Math & Time** `(layout)`
  - Math functions, from `<math.h>`, provide operations like square roots, trigonometric functions, and logarithms that go beyond the basic arithmetic operators. Time functions, from…
  - [C math (math.h) Library](https://www.w3schools.com/c/c_ref_math.php)
  - [C Library - \<math.h\>](https://www.tutorialspoint.com/c_standard_library/math_h.htm)
- **File Pointers**
  - A file pointer, of type `FILE *`, is returned by `fopen` and represents an open file along with its current read/write position and buffering state. It is passed to subsequent I/O…
  - [C Files](https://www.w3schools.com/c/c_files.php)
  - [File Access Basics | C Programming Tutorial](https://www.youtube.com/watch?v=HQNsriyMhtY)
- **Diagnostics & Limits** `(layout)`
  - Diagnostic and limit headers, such as `<assert.h>` and `<limits.h>`, provide tools for catching bugs and understanding platform constraints. The `assert` macro checks that a condi…
  - [C Library - \<limits.h\>](https://www.tutorialspoint.com/c_standard_library/limits_h.htm)
  - [C Library - \<assert.h\>](https://www.tutorialspoint.com/c_standard_library/assert_h.htm)
- **Binary vs Text Mode**
  - Text mode may translate certain characters, most notably line endings, when reading or writing a file, converting between the operating system's native line-ending convention and…
  - [C File Handling](https://www.programiz.com/c-programming/c-file-input-output)
  - [Binary File Access Introduction | C Programming Example](https://www.youtube.com/watch?v=UtckqNKZFrA)

## 16. Standard Library

The C standard library is a collection of functions and macros, grouped into headers like `<stdio.h>` and `<stdlib.h>`, that come bundled with every standards-compliant C compiler. It covers common needs such as input/output, string handling, memory allocatio…

- **Preprocessors** `(layout)`
  - The preprocessor runs before actual compilation begins, handling directives that start with `#`, such as `#include`, `#define`, and conditional compilation directives. It performs…
  - [C Preprocessor and Macros](https://www.w3schools.com/c/c_macros.php)
  - [Preprocessors in C](https://www.tutorialspoint.com/cprogramming/c_preprocessors.htm)
  - [Preprocessor](https://cppreference.com/c/preprocessor)

## 17. Build & Compilation

Building and compiling a C program is the process of transforming human-readable source code into an executable binary, passing through stages including preprocessing, compilation, assembly, and linking. Understanding this pipeline helps explain common errors…

- **strace** `(layout)`
  - strace is a Linux diagnostic tool that traces and logs the system calls a running program makes to the operating system kernel, such as opening files, reading input, or allocating…
  - [strace Command in Linux](https://www.tutorialspoint.com/unix_commands/strace.htm)
  - [Spying on Running Programs (strace, ltrace, system calls vs function calls)](https://www.youtube.com/watch?v=2AmP7Pse4U0)
- **Conditional Compilation** `(layout)`
  - Conditional compilation uses preprocessor directives like `#ifdef`, `#ifndef`, `#if`, and `#endif` to include or exclude blocks of code before the compiler processes them, based o…
  - [Conditional compilation directives in C](https://fastbitlab.com/blog/microcontroller-embedded-c-programming-lecture-182-conditional-compilation-directives/)
  - [Conditional compilation - Wikipedia](https://en.wikipedia.org/wiki/Conditional_compilation)
  - [Conditional Compilation Directives](https://www.youtube.com/watch?v=rTNDAMyRpUs)

## 18. Debugging

Debugging in C involves finding and fixing defects in a program, often using dedicated tools since bugs like memory corruption or undefined behavior may not produce an obvious, immediate symptom. Debuggers like GDB and LLDB let a programmer pause execution, i…

  - [C Debugging](https://www.w3schools.com/c/c_debugging.php)
  - [C/Debugging](https://www.cs.yale.edu/homes/aspnes/pinewiki/C%282f%29Debugging.html)
  - [Debugging C Programs](https://www.youtube.com/watch?v=mfmXcbiRs0E&list=PL9IEJIKnBJjHGWPN_S9NS_Ky1-tC8ZrUI)

- **GDB**
  - GDB (GNU Debugger) is a command-line debugger that lets a programmer run a C program under its control, set breakpoints to pause execution at specific lines, inspect and modify va…
  - [GDB Docs](https://www.sourceware.org/gdb/)
  - [Debugging C code With GDB](https://medium.com/havingfun/debugging-c-code-with-gdb-90adb2f3da96)
  - [GDB is REALLY easy! Find Bugs in Your Code with Only A Few Commands](https://www.youtube.com/watch?v=Dq8l1_-QgAc)
- **Valgrind**
  - Valgrind is a dynamic analysis tool that runs a compiled program inside a virtual environment to detect memory errors, such as reading uninitialized memory, using memory after it…
  - [Guide to valgrind](https://web.stanford.edu/class/archive/cs/cs107/cs107.1174/guide_valgrind.html)
  - [C Dynamic Memory Debugging with Valgrind](https://www.youtube.com/watch?v=bb1bTJtgXrI)
- **ASan & LSan**
  - AddressSanitizer (ASan) and LeakSanitizer (LSan) are compiler-integrated tools, enabled with a flag like `-fsanitize=address`, that detect memory errors and leaks respectively by…
  - [AddressSanitizer](https://learn.microsoft.com/en-gb/cpp/sanitizers/asan?view=msvc-170)
  - [find memory errors quickly. (-fsanitize, addresssanitizer)](https://www.youtube.com/watch?v=tEbV21aPSKw)
  - [Detect C++ Memory Leaks with ALSan:](https://www.youtube.com/watch?v=9f5hd-8suVE)
- **Compilers** `(layout)`
  - A compiler translates C source code into machine code that can run directly on a specific processor and operating system. Popular choices include GCC and Clang, which support most…
  - [What is a Compiler? Compilers in C Explained for Beginners](https://www.freecodecamp.org/news/what-is-a-compiler-in-c/)
  - [How Does C Compilation Work?](https://medium.com/@bdov_/what-happens-when-you-type-gcc-main-c-a4454564e96d)
  - [Why is C Compiler So Smart?](https://www.youtube.com/watch?v=juWM6saNCZk)
- **TinyCC** `(layout)`
  - TinyCC, also called tcc, is a small, fast C compiler that prioritizes compilation speed over generating optimized machine code. It can compile and run C code almost instantly, mak…
  - [TinyCC Docs](https://bellard.org/tcc/tcc-doc.html#Introduction)
  - [TinyCC - Wikipedia](https://en.wikipedia.org/wiki/Tiny_C_Compiler)
  - [Tiny C Compiler setup and usage 2022](https://www.youtube.com/watch?v=7mmp06nmO44)

## 19. Testing

Testing in C verifies that code behaves correctly, an area the language itself provides minimal built-in support for beyond the simple `assert` macro. Dedicated testing frameworks like Unity, CMocka, and Check add structure for organizing test cases, running…

  - [Embedded C/C++ Unit Testing Fundamentals](https://www.parasoft.com/blog/embedded-unit-testing/)

- **assert.h**
  - `<assert.h>` provides the `assert` macro, which checks that a given condition is true and, if not, prints an error message with the file and line number before terminating the pro…
  - [C Library - \<assert.h\>](https://www.tutorialspoint.com/c_standard_library/assert_h.htm)
  - [How to use assertions in C](https://ptolemy.berkeley.edu/~johnr/tutorials/assertions.html)
  - [Find bugs faster using assertions.](https://www.youtube.com/watch?v=1Jh9BUxIw0U)
- **CMocka**
  - CMocka is a unit testing framework for C that includes support for mock objects, letting tests replace real function calls with controlled substitutes to isolate the code under te…
  - [CMocka](https://cmocka.org/)
  - [Unit testing C code with CMocka](https://blog.microjoe.org/2017/unit-tests-c-cmocka-coverage-cmake.html)
- **Check** `(layout)`
  - Check is a unit testing framework for C that runs each test case in its own separate process, so a crash or memory error in one test does not stop the rest of the test suite from…
  - [Check](https://libcheck.github.io/check/)
  - [check](https://github.com/libcheck/check)
- **Optimization Levels** `(layout)`
  - Optimization levels, set with compiler flags like `-O0` through `-O3` in GCC and Clang, control how aggressively the compiler transforms code to improve performance, often at the…
  - [Optimization of Computer Programs in C](https://icps.u-strasbg.fr/~bastoul/local_copies/lee.html)
  - [Optimizing compiler](https://en.wikipedia.org/wiki/Optimizing_compiler)
  - [C Compiler Optimization Fundamentals](https://www.youtube.com/watch?v=-gZpBCRaEak)

## 20. Idioms & Design Patterns

Idioms and design patterns in C are established techniques for achieving goals, like encapsulation or polymorphism, that the language does not support directly through built-in syntax the way object-oriented languages do. These patterns typically combine stru…

  - [Idioms for C programmers](https://www.cs.tufts.edu/comp/40-2011f/idioms.html)
  - [Tips for C Programming](https://www.youtube.com/watch?v=9UIIMBqq1D4)

- **Function pointers & Callbacks**
  - A function pointer stores the address of a function, allowing that function to be called indirectly, passed as an argument, or stored in a data structure, similar to how a regular…
  - [Function Pointers](https://www.w3schools.com/c/c_functions_pointers.php)
  - [Making Function Pointers Usable In C](https://vandervoord.net/blog/2015/6/2/making-function-pointers-usable-in-c)
  - [Function Pointers in C](https://www.youtube.com/watch?v=BRsv3ZXoHto)
- **Opaque Pointers**
  - An opaque pointer is a pointer to a struct whose full definition is hidden from the code using it, typically by only declaring the struct's existence in a header file without list…
  - [Practical Design Patterns: Opaque Pointers and Objects in C](https://interrupt.memfault.com/blog/opaque-pointers)
  - [Opaque Data Pointers](https://blog.aaronballman.com/2011/07/opaque-data-pointers/)
  - [Make your Data Type more Abstract with Opaque Types in C](https://www.youtube.com/watch?v=TsUOhPsZk6k)
- **Build Systems** `(layout)`
  - A build system automates the process of compiling and linking a project's source files into a final executable or library, tracking dependencies so that only files affected by a c…
- **Object-Oriented C**
  - Object-oriented programming techniques can be approximated in C, despite the language having no built-in classes, by combining structs to hold data with function pointers to simul…
  - [Object-Oriented C: A Primer](https://aartaka.me/oop-c.html)
  - [Object-Oriented Programming (OOP) in C](https://www.codementor.io/@michaelsafyan/object-oriented-programming-in-c-du1081gw2)
  - [OOP in Pure C](https://www.youtube.com/watch?v=6Riy9hVIFDE)
- **RAII-Simulated Cleanup**
  - RAII (Resource Acquisition Is Initialization) is a pattern from C++ where a resource's cleanup is tied automatically to an object's lifetime. C has no destructors to do this autom…
  - [RAII in C: Automating Resource Management with GCC Attributes](https://dev.to/ayush_saini/raii-in-c-automating-resource-management-with-gcc-attributes-3cgf)

## 21. Concurrency

Concurrency in C covers running multiple sequences of execution, such as threads or processes, at the same time or in an interleaved fashion. This includes using POSIX threads for shared-memory parallelism within a single process, mutexes to prevent multiple…

  - [Introduction to Concurrent Programming in C](https://storm-lang.org/progvis-book/book.pdf)
  - [Threads, Mutexes and Concurrent Programming in C](https://www.codequoi.com/en/threads-mutexes-and-concurrent-programming-in-c/)
  - [Concurrency in C](https://www.classes.cs.uchicago.edu/archive/2017/spring/12300-1/lab5.html)
  - [Introduction To Threads (pthreads) | C Programming Tutorial](https://www.youtube.com/watch?v=ldJ8WGZVXZk)

- **POSIX Threads**
  - POSIX Threads, commonly called pthreads, is a standardized API, defined in `<pthread.h>`, for creating and managing threads on Unix-like systems, letting a single process run mult…
  - [POSIX thread (pthread) libraries](https://www.cs.cmu.edu/afs/cs/academic/class/15492-f07/www/pthreads.html)
  - [POSIX Threads (pthreads) — The Simplest Way to Understand Real Multithreading in C](https://medium.com/@techdhaba.training/posix-threads-pthreads-the-simplest-way-to-understand-real-multithreading-in-c-c2f591ab7a03)
  - [How to create and join threads in C (pthreads).](https://www.youtube.com/watch?v=uA8X5zNOGw8)
- **Mutexes**
  - A mutex (mutual exclusion lock) is a synchronization primitive that ensures only one thread can access a shared resource, like a variable or data structure, at a time, preventing…
  - [Threads, Mutexes and Concurrent Programming in C](https://www.codequoi.com/en/threads-mutexes-and-concurrent-programming-in-c/)
  - [Using mutexes](https://www.ibm.com/docs/en/aix/7.1.0?topic=programming-using-mutexes)
  - [Mutex Introduction (pthreads) | C Programming Tutorial](https://www.youtube.com/watch?v=raLCgPK-Igc)
- **IPC** `(layout)`
  - Inter-process communication (IPC) covers mechanisms that let separate, independent processes exchange data, since processes do not share memory the way threads within one process…
  - [Inter Process communication](https://kuleuven-diepenbeek.github.io/osc-course/ch6-tasks/interprocess/)
  - [IPC: Inter-process communication in C programming](http://medium.com/@CesarPrz/ipc-inter-process-communication-in-c-programming-1d9069edc27f)
  - [Interprocess Communication](https://www.youtube.com/watch?v=dJuYKfR8vec)

## 22. Process Management

Process management covers creating, controlling, and terminating processes from within a C program, typically using POSIX functions like `fork` to create a new process, `exec` to replace a process's program with a new one, and `wait` to have a parent process…

  - [Process Management: Operating System](https://dev.to/harshm03/process-management-operating-system-18gl)
  - [Mastering fork() and exec() in C: The Complete Beginner’s Guide to Process Management in Unix-like Systems](https://levelup.gitconnected.com/mastering-fork-and-exec-in-c-a-beginners-guide-to-process-management-in-unix-like-operating-81b2b19b4dfe)
  - [Process Management (Processes and Threads)](https://www.youtube.com/watch?v=OrM7nZcxXZU)

- **vcpkg** `(layout)`
  - vcpkg is an open-source package manager from Microsoft for C and C++ libraries, supporting Windows, Linux, and macOS. It builds libraries from source for the target platform and c…
  - [vcpkg overview](https://learn.microsoft.com/en-gb/vcpkg/get_started/overview)
  - [vcpkg Crash Course](https://www.youtube.com/watch?v=0h1lC3QHLHU&t=80s)
- **Conan** `(layout)`
  - Conan is a package manager for C and C++ that manages both source and prebuilt binary packages, with a focus on handling different build configurations, such as debug versus relea…
  - [Conan Tutorial](https://docs.conan.io/2/tutorial.html)
  - [Introduction to C/C++ Package Management with Conan](https://www.youtube.com/watch?v=xBLjXdyh3zs&list=PLY0Zjn5rFo4OTu5_-pErorGBm0_-UNgCV)
- **C99** `(layout)`
  - C99, published in 1999, added several widely used features to the language, including the `bool` type via `<stdbool.h>`, variable-length arrays, `//` single-line comments, and the…
  - [C99 - Wikipedia](https://en.wikipedia.org/wiki/C99)
  - [c99 - compile standard C programs](https://pubs.opengroup.org/onlinepubs/009604499/utilities/c99.html)

## 23. C Standards

C has evolved through a series of standardized versions published by ANSI and ISO, each adding new features and clarifying existing behavior while aiming to remain largely compatible with earlier code. Notable versions include C89/C90, the first widely adopte…

  - [C - Standards (ANSI, ISO, C99, C11, C17)](https://www.tutorialspoint.com/cprogramming/c_standards.htm)
  - [8) C language GUIDE: standards (K&R, ANSI, C99, C11, C17, C2x)](https://www.youtube.com/watch?v=etJzrUzk5Rc)

- **C89 / C90**
  - C89, also called C90 after its later ISO ratification, was the first standardized version of C, published in 1989 by ANSI. It established the core language and standard library th…
  - [ANSI C - Wikipedia](https://en.wikipedia.org/wiki/ANSI_C)
  - [Understanding the Standard](https://www.davros.org/c/understand.html)
- **C11**
  - C11, published in 2011, introduced support for multithreading through `<threads.h>`, atomic operations via `_Atomic` and `<stdatomic.h>`, and improved Unicode support. It also add…
  - [C11 (C standard revision) - Wikipedia](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29)
- **C23**
  - C23 is the most recent major revision of the C standard, adding features such as improved type inference with `auto` in some contexts, new attributes, and additional standard libr…
  - [C23 (C standard revision) - Wikipedia](https://en.wikipedia.org/wiki/C23_%28C_standard_revision%29)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Basic Types

- **vim / nvim**
  - vim and its modern fork neovim are terminal-based text editors known for keyboard-driven, modal editing rather than a traditional mouse-and-menu interface. They are lightweight an…
- **VSCode**
  - Visual Studio Code is a free, extensible code editor from Microsoft that supports C through extensions like the C/C++ extension pack. It offers syntax highlighting, IntelliSense a…
- **integers**
  - Integer types in C, such as `int`, `short`, and `long`, store whole numbers without a fractional part. Their exact size in bytes is not fixed by the language and can vary between…
- **float**
  - The `float` type stores single-precision floating-point numbers, meaning it can represent fractional values but with limited precision, typically around 6 to 7 significant decimal…
- **char**
  - The `char` type stores a single byte, most often used to represent a character encoded as its numeric value, such as ASCII. It can be signed or unsigned depending on the compiler…
- **double**
  - The `double` type stores double-precision floating-point numbers, offering roughly twice the precision of `float`, around 15 to 17 significant decimal digits, and typically occupy…
- **Fixed-width integers**
  - Fixed-width integer types, defined in `<stdint.h>`, such as `int32_t` or `uint8_t`, guarantee an exact bit width regardless of platform, unlike `int` or `long` whose sizes can var…
- **booleans**
  - C did not originally have a dedicated boolean type, relying instead on the convention that zero means false and any nonzero value means true. Since C99, the `<stdbool.h>` header p…
- **Extended Types**
  - Extended types cover additional numeric and specialized types beyond the basic set, such as `long long` for larger integer ranges, `long double` for extended floating-point precis…
- **Arithmetic**
  - Arithmetic operators perform basic mathematical operations: `+` for addition, `-` for subtraction, `*` for multiplication, `/` for division, and `%` for remainder (modulo). Divisi…

### Memory

- **const**
  - The `const` qualifier marks a variable as read-only after initialization, so any attempt to modify it later triggers a compile-time error. It is commonly used for function paramet…
- **volatile**
  - The `volatile` qualifier tells the compiler that a variable's value can change unexpectedly, outside the normal flow of the program, such as through hardware registers or signal h…
- **restrict**
  - The `restrict` qualifier, introduced in C99, is a hint to the compiler that a pointer is the only way to access the memory it points to during its lifetime. This allows the compil…
- **_Atomic**
  - The `_Atomic` qualifier, introduced in C11, marks a variable so that reads and writes to it happen as a single, indivisible operation, even when accessed from multiple threads. Th…
- **break / continue**
  - `break` immediately exits the nearest enclosing loop or `switch` statement, skipping any remaining iterations or cases. `continue` skips the rest of the current loop iteration and…
- **Memory Model**
  - C's memory model describes how a running program's memory is organized into distinct regions: the stack for local variables and function call information, the heap for dynamically…

### Pointer Mechanics

- **Stack vs Heap**
  - The stack is a region of memory that automatically manages local variables and function call data, growing and shrinking as functions are called and return, and it is fast but lim…
- **Lifetime of Objects**
  - The lifetime of an object is the period during program execution when its memory is guaranteed to hold valid data. Local variables on the stack typically live only until the enclo…
- **Pointer Basics & Syntax**
  - A pointer is declared with an asterisk, such as `int *p`, and holds the memory address of a value rather than the value itself. The `&` operator retrieves a variable's address, wh…
- **Null Pointers**
  - A null pointer is a pointer that intentionally points to no valid memory location, conventionally written as `NULL` in C. It is used to indicate that a pointer does not currently…

### Memory Management

- **void Pointers**
  - A `void` pointer, declared as `void *`, can point to any data type but cannot be dereferenced directly, since the compiler has no type information about what it points to. It is t…
- **Pointer Arithmetic**
  - Pointer arithmetic lets you add or subtract integers from a pointer to move it to a different memory location, with the step size automatically scaled by the size of the type the…
- **malloc**
  - `malloc` is a function used to reserve a specific amount of memory during the execution of a program. When called, it allocates a block of memory of a requested size in bytes on t…
- **calloc**
  - `calloc` is a function used to allocate a specified number of blocks of memory, each of a set size, and initializes every byte in that memory to zero. It takes two arguments: the…
- **realloc**
  - `realloc` is a function used to change the size of a previously allocated memory block. It takes a pointer to an existing memory block and a new size as arguments, then attempts t…
- **free**
  - `free` is a standard library function used to deallocate a block of memory that was previously reserved on the heap. When you call this function, it releases the specified memory…
- **Dynamic Memory Allocation**
  - Dynamic memory allocation reserves memory on the heap at runtime, when the amount of memory needed is not known in advance or needs to outlive the function that created it. C prov…
- **Memory Leakage**
  - A memory leak happens when dynamically allocated memory is no longer needed but is never freed, so it stays reserved and unavailable for the rest of the program's execution. Leaks…
- **Dangling Pointers**
  - A dangling pointer points to memory that has already been freed or otherwise become invalid, but the pointer itself still holds the old address. Using a dangling pointer, whether…
- **Undefined Behavior**
  - Undefined behavior refers to code whose outcome the C standard places no constraints on, meaning a compiler is free to produce any result, including seemingly correct output, a cr…
- **Buffer Overflow**
  - A buffer overflow occurs when a program writes more data into a fixed-size buffer, like an array, than it can hold, overwriting adjacent memory. This can corrupt other variables,…

### Other side boxes

- **static**
  - At file scope, `static` gives a variable or function internal linkage, restricting its visibility to the file it is defined in and preventing naming conflicts with other files. In…
- **extern**
  - The `extern` keyword declares that a variable or function is defined in another file, giving the compiler the information it needs to reference it without allocating storage again…
- **Text Processing**
  - Text processing functions, mostly from `<string.h>` and `<ctype.h>`, handle operations on C strings and characters, such as measuring length (`strlen`), copying (`strcpy`), concat…
- **OS & Signal Interfaces**
  - Operating system and signal interfaces, such as `<signal.h>` and parts of `<stdlib.h>`, let a C program interact with the underlying operating system, including handling asynchron…
- **WinDbg**
  - WinDbg is a debugger from Microsoft for Windows programs, capable of both live debugging and analyzing crash dump files after a program has already terminated. It is commonly used…
- **Macros**
  - A macro, defined with `#define`, is a preprocessor directive that gives a name to a piece of code, which is then substituted wherever that name appears before compilation. Macros…
- **Predefined Macros**
  - Predefined macros are macros that the compiler defines automatically without any explicit `#define`, providing information such as the current file name (`__FILE__`), line number…
- **Unity**
  - Unity is a lightweight unit testing framework for C, designed with embedded systems in mind, requiring minimal dependencies and working even on platforms without a full standard l…
- **GCC / Clang**
  - GCC (GNU Compiler Collection) and Clang are two widely used, open-source C compilers, each supporting multiple platforms and largely compatible command-line interfaces. GCC has a…
- **Symbol Tables**
  - A symbol table is a data structure maintained during compilation and linking that maps names, like function and variable identifiers, to information such as their memory addresses…
- **Linking**
  - Linking is the stage after compilation that combines multiple object files and libraries into a single executable, resolving references between them, such as a function called in…
- **GNU Make**
  - GNU Make is a build automation tool that reads a file called a Makefile, containing rules that specify how to build targets from their dependencies, and only rebuilds the parts of…
- **Ninja**
  - Ninja is a build system designed to run builds as fast as possible, focusing on quick incremental rebuilds rather than being written directly by hand. Its input files are typicall…
- **Package Managers**
  - Package managers for C, such as vcpkg and Conan, automate finding, downloading, and building third-party libraries so they can be linked into a project without manually managing s…
- **C17**
  - C17, published in 2018, is primarily a bug-fix and clarification release for C11, correcting defects and ambiguities in the standard's wording without introducing significant new…

### Advanced C

- **LLDB**
  - LLDB is a debugger built as part of the LLVM project, offering similar functionality to GDB, including breakpoints, stepping through code, and inspecting variables, with a largely…
- **ABI**
  - An ABI (Application Binary Interface) defines the low-level conventions that compiled code must follow to be compatible with other compiled code, including how function arguments…
- **CMake**
  - CMake is a cross-platform build system generator that reads a project description, written in its own CMake language, and produces native build files for the target platform, such…
- **Meson**
  - Meson is a build system that emphasizes speed and a simple, readable configuration language, generating backend build files for tools like Ninja rather than compiling directly its…

## Needs a human look

- 4 archived items could not be placed

## Unplaced archived items

- File Scope & Storage Duration (`Cby7X4MBWjNV1TkdV79o-`): no matching graph node
- Intrusive Data Structures (`H3YWNa07EK30ZLOSDxUoW`): no matching graph node
- Basic Functions (`I5qOTKJFzAYoLMBiReGdX`): no matching graph node
- Reading and Writing Files (`hLI_c5JJkkAaAK0f3eTa1`): no matching graph node
