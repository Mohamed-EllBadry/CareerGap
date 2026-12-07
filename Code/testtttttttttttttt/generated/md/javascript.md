# JavaScript Roadmap

**Track:** `javascript`
**Type:** skill
**Source stats:** 126 content boxes, 71 content edges, 12 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to JavaScript
*Beginner Topics / start with these*

JavaScript is a high-level, interpreted programming language created to add interactivity to web pages. It runs in the browser and, with Node.js, on the server as well. JavaScript is the only language that runs natively in web browsers, making it the foundati…

  - [You Don't Know JS Yet (book series)](https://github.com/getify/You-Dont-Know-JS)
  - [JavaScript MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
  - [The Modern JavaScript Tutorial](https://javascript.info/)
  - [JavaScript Crash Course for Beginners](https://youtu.be/hdI2bqOjy3c?t=2)

- **What is JavaScript** *[Beginner Topics / start with these]*
  - JavaScript is a scripting language used to create dynamic behavior in web applications. It can manipulate HTML and CSS, respond to user events, communicate with servers, and updat…
  - [The Modern JavaScript Tutorial](https://javascript.info/)
  - [A Comprehensive Course on JavaScript with Quizzes and Exercises - CodeGuage](https://www.codeguage.com/courses/js/)
  - [Exploring JS: JavaScript books for programmers](https://exploringjs.com/)
  - +1 more
- **History of JavaScript** *[Beginner Topics / start with these]*
  - JavaScript was initially created by Brendan Eich of NetScape and was first announced in a press release by Netscape in 1995. It has a bizarre history of naming; initially, it was…
  - [Brief History of JavaScript](https://roadmap.sh/guides/history-of-javascript)
  - [The Weird History of JavaScript](https://dev.to/codediodeio/the-weird-history-of-javascript-2bnb)
- **Javascript Versions** *[Beginner Topics / start with these]*
  - JavaScript, invented by Brendan Eich, achieved the status of an ECMA standard in 1997 and adopted the official name ECMAScript. This language has evolved through several versions,…
  - [JavaScript Versions: How JavaScript has changed over the years](https://www.educative.io/blog/javascript-versions-history)
  - [Brief History of JavaScript](https://roadmap.sh/guides/history-of-javascript)
- **How to run JavaScript** *[Beginner Topics / start with these]*
  - JavaScript can be run directly in a browser's developer console, embedded in an HTML page using a `<script>` tag, or executed on the server with Node.js. For development, tools li…
  - [How To Add JavaScript to HTML](https://www.digitalocean.com/community/tutorials/how-to-add-javascript-to-html)
  - [How To Write Your First JavaScript Program](https://www.digitalocean.com/community/tutorials/how-to-write-your-first-javascript-program)
  - [How To Use the JavaScript Developer Console](https://www.digitalocean.com/community/tutorials/how-to-use-the-javascript-developer-console)

## 2. All about Variables
*Beginner Topics / start with these*

Variables are named containers for storing data values in a program. In JavaScript, variables are declared using `var`, `let`, or `const`, each with different scoping and reassignment rules. Choosing the right declaration keyword affects how the variable beha…

  - [JavaScript Variables](https://javascript.info/variables)
  - [Storing the information you need — Variables](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/Variables)

- **Variable Declarations** *[Beginner Topics / start with these]*
  - Variable declarations introduce a variable name into the current scope. JavaScript provides three ways to declare variables: `var`, `let`, and `const`. The choice between them aff…
  - [Storing the information you need — Variables](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/Variables)
  - [JavaScript Variables - CodeGuage](https://www.codeguage.com/courses/js/variables)
- **Hoisting** *[Beginner Topics / start with these]*
  - Hoisting is JavaScript's behavior of moving variable and function declarations to the top of their containing scope before code execution. Variables declared with `var` are hoiste…
  - [What is Hoisting - MDN Docs](https://developer.mozilla.org/en-US/docs/Glossary/Hoisting)
  - [Understanding Hoisting](https://www.digitalocean.com/community/tutorials/understanding-hoisting-in-javascript)
  - [Learn JavaScript Hoisting In 5 Minutes](https://www.youtube.com/watch?v=EvfRXyKa_GI)
- **Naming Rules** *[Beginner Topics / start with these]*
  - A variable name should accurately identify your variable. When you create good variable names, your JavaScript code becomes easier to understand and easier to work with. Properly…
  - [JavaScript Variable Naming Tips - CodeGuage](https://www.codeguage.com/courses/js/variables#Tips_for_naming_variables)
  - [Naming JavaScript Variables](https://www.dummies.com/article/technology/programming-web-design/javascript/naming-javascript-variables-142522/)
  - [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html)
- **Variable Scopes** *[Beginner Topics / start with these]*
  - Scope determines where in a program a variable is accessible. JavaScript has three main scope levels: global, function, and block. Understanding scope is important for avoiding na…
  - [Scope](https://developer.mozilla.org/en-US/docs/Glossary/Scope)
  - [Deep dive into Scope Chains and Closures](https://www.freecodecamp.org/news/deep-dive-into-scope-chains-and-closures-21ee18b71dd9/)
  - [JavaScript Scope](https://www.w3schools.com/js/js_scope.asp)
  - +1 more
- **Prototypes** *[Intermediate Topics / pick these next]* `(layout)`
  - JavaScript is an object-oriented language built around a prototype model. In JavaScript, every object inherits properties from its prototype, if there are any. A prototype is simp…
  - [Prototypes in JavaScript - A Comprehensive Guide](https://www.codeguage.com/courses/js/objects-prototypes)
  - [Prototypes, Inheritance](https://javascript.info/prototypes)
  - [Object prototypes - MDN](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects/Object_prototypes)
  - +1 more
- **Prototypal Inheritance** *[Intermediate Topics / pick these next]* `(layout)`
  - The Prototypal Inheritance is a feature in javascript used to add methods and properties in objects. It is a method by which an object can inherit the properties and methods of an…
  - [JavaScript MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain)
  - [Prototype Inheritance](https://javascript.info/prototype-inheritance)

## 3. Datatypes
*Beginner Topics / start with these*

Data type refers to the type of data that a JavaScript variable can hold. There are seven primitive data types in JavaScript (Number, BigInt, String, Boolean, Null, Undefined and Symbol). Objects are non-primitives.

  - [JavaScript Data Types - CodeGuage](https://www.codeguage.com/courses/js/data-types)
  - [JavaScript data types and data structures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures)
  - [JavaScript Data Types](https://javascript.info/types)

- **Object** *[Beginner Topics / start with these]*
  - JavaScript object is a data structure that allows us to have key-value pairs; so we can have distinct keys and each key is mapped to a value that can be of any JavaScript data typ…
  - [Objects](https://javascript.info/object)
  - [Working with Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_Objects)
  - [Destructuring Objects](https://javascript.info/destructuring-assignment)
- **Built-in Objects** *[Beginner Topics / start with these]*
  - JavaScript provides a set of built-in objects that are available without any imports. These include `Math`, `Date`, `JSON`, `Array`, `RegExp`, `Promise`, and others. They provide…
  - [Standard built-in objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects)
  - [JavaScript Built-in Objects](https://www.tutorialride.com/javascript/javascript-built-in-objects.htm)
- **typeof operator** *[Beginner Topics / start with these]*
  - The `typeof` operator returns a string indicating the type of an operand. It works with primitives and functions but has some quirks, such as returning `"object"` for `null`. It i…
  - [typeof Reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)

## 4. Type Casting
*Beginner Topics / start with these*

Type conversion (or typecasting) means the transfer of data from one data type to another. Implicit conversion happens when the compiler (for compiled languages) or runtime (for script languages like [JavaScript](https://developer.mozilla.org/en-US/docs/Gloss…

  - [Type Conversions](https://javascript.info/type-conversions)
  - [Type Casting in JavaScript](https://www.tutorialspoint.com/type-casting-in-javascript)

- **Type Conversion/Coercion** *[Beginner Topics / start with these]*
  - Type coercion is the automatic or implicit conversion of values from one data type to another (such as strings to numbers). Type conversion is similar to type coercion because the…
  - [Type Conversion - MDN](https://developer.mozilla.org/en-US/docs/Glossary/Type_Conversion)
  - [Type Coercion - MDN](https://developer.mozilla.org/en-US/docs/Glossary/Type_coercion)
  - [Type Conversion and Coercion video](https://www.youtube.com/watch?v=jfQyMPzPTjY)
- **Implicit Type Casting** *[Beginner Topics / start with these]*
  - Implicit type conversion happens when the compiler or runtime automatically converts data types. JavaScript is loosely typed language and most of the time operators automatically…
  - [TutorialsPoint - JavaScript Tutorials](https://www.tutorialspoint.com/explain-typecasting-in-javascript)
  - [What you need to know about JavaScript Implicit Coercion](https://dev.to/promisetochi/what-you-need-to-know-about-javascripts-implicit-coercion-e23)
- **Explicit Type Casting** *[Beginner Topics / start with these]*
  - Type casting means transferring data from one data type to another by explicitly specifying the type to convert the given data to. Explicit type casting is normally done to make d…
  - [Type Conversion](https://www.c-sharpcorner.com/article/type-conversions-in-javascript/)
  - [Type conversion](https://developer.mozilla.org/en-US/docs/Glossary/Type_Conversion)
  - [Data Type Conversion](https://youtu.be/VQLYiFqetZM)

## 5. Data Structures
*Beginner Topics / start with these*

A Data structure is a format to organize, manage and store data in a way that allows efficient access and modification. JavaScript has primitive (built-in) and non-primitive (not built-in) data structures. Primitive data structures come by default with the pr…

  - [Introduction to the Stack Data Structure](https://youtu.be/4F-BnR2XwqU)
  - [Intro to Recursion: Anatomy of a Recursive Solution](https://youtu.be/yBWlPte6FhA)
  - [Dynamic Programming - Learn to Solve Algorithmic Problems & Coding Challenges](https://youtu.be/oBt53YbR9Kk)

- **JSON** *[Beginner Topics / start with these]* `(layout)`
  - JavaScript Object Notation (JSON) is a standard text-based format for representing structured data based on JavaScript object syntax. It is commonly used for transmitting data in…
  - [Working with JSON](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects/JSON)
  - [JSON Tutorial for Beginners](https://www.youtube.com/watch?v=iiADhChRriM)
- **Map** *[Intermediate Topics / pick these next]*
  - A `Map` is a keyed collection that stores key-value pairs and remembers insertion order. Unlike plain objects, Map keys can be of any type, including objects and functions. Maps a…
  - [Map - Keyed Collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)
  - [Map Data Type](https://javascript.info/map-set#map)
- **Structured Data** *[Beginner Topics / start with these]* `(layout)`
  - Structured data refers to data organized in a defined, parseable format. In JavaScript, JSON (JavaScript Object Notation) is the primary format for structured data exchange. It re…
  - [Google Developers docs](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- **Weak Map** *[Intermediate Topics / pick these next]*
  - A `WeakMap` is a collection of key-value pairs where the keys must be objects and are held weakly. If the key object is garbage collected, the entry is automatically removed from…
  - [WeakMap](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap)
  - [WeakMap and WeakSet](https://javascript.info/weakmap-weakset)
- **Set** *[Intermediate Topics / pick these next]*
  - A `Set` is a collection of unique values with no duplicates. Values in a Set can be of any type, and the Set maintains insertion order. Sets are useful for deduplicating arrays an…
  - [Set - JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set)
- **Keyed Collections** *[Beginner Topics / start with these]*
  - Keyed collections are data structures that store values indexed by keys. In JavaScript, `Map` and `WeakMap` are keyed collections that allow any value, including objects and funct…
  - [Keyed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections)
  - [ES6 keyed collections- Maps and sets](https://blog.logrocket.com/es6-keyed-collections-maps-and-sets/)
  - [Creating keyed collection](https://youtu.be/4UqSqF4foy4)
- **Weak Set** *[Intermediate Topics / pick these next]*
  - A `WeakSet` is a collection of objects held with weak references. Unlike a regular Set, it only accepts objects (not primitives), and entries are automatically removed when the ob…
  - [WeakSet](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet)
  - [WeakMap and WeakSet](https://javascript.info/weakmap-weakset)
- **Typed Arrays** *[Intermediate Topics / pick these next]*
  - Typed Arrays are array-like objects for working with raw binary data of a specific numeric type. Types include `Int8Array`, `Uint8Array`, `Float32Array`, and others, each represen…
  - [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Typed_arrays)
  - [Intro to Typed Arrays in JavaScript](https://www.youtube.com/watch?v=UYkJaW3pmj0)
- **Indexed collections** *[Beginner Topics / start with these]*
  - Indexed Collections are collections that have numeric indices i.e. the collections of data that are ordered by an index value. In JavaScript, an array is an indexed collection. An…
  - [What is Indexed collections?](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections)
  - [Indexed collections in JavaScript](https://www.tutorialspoint.com/indexed-collections-in-javascript)
  - [Javascript Arrays](https://youtu.be/XYq9QpgAx8g)
- **Arrays** *[Beginner Topics / start with these]*
  - Arrays are ordered, indexed collections that can hold values of any type. JavaScript arrays are dynamic, meaning they can grow and shrink, and provide a rich set of built-in metho…
  - [Working with Arrays in JavaScript](https://javascript.info/array)
  - [JavaScript Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
  - [JavaScript Arrays](https://www.youtube.com/watch?v=oigfaZ5ApsM)
- **The for loop** *[Beginner Topics / start with these]* `(layout)`
  - The `for` loop is a standard control-flow construct in many programming languages, including JavaScript. It's commonly used to iterate over given sequences or iterate a known numb…
  - [JavaScript for Loop - CodeGuage](https://www.codeguage.com/courses/js/loops-for-loop)
  - [The for Loop - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for)
- **break / continue** *[Beginner Topics / start with these]* `(layout)`
  - `break` exits a loop or switch statement immediately, skipping any remaining iterations. `continue` skips the rest of the current iteration and moves to the next one. Both can be…
  - [JavaScript MDN Docs - continue statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue)
  - [JavaScript MDN Docs - break statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break)
- **do...while statement** *[Beginner Topics / start with these]* `(layout)`
  - The `do...while` statement creates a loop that executes a specified statement until the test condition evaluates to `false`. The condition is evaluated after executing the stateme…
  - [do...while - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while)
- **for...of statement** *[Beginner Topics / start with these]* `(layout)`
  - The for...of statement executes a loop that operates on a sequence of values sourced from an iterable object. Iterable objects include instances of built-ins such as Array, String…
  - [for...of statement - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of)
- **while** *[Beginner Topics / start with these]* `(layout)`
  - The `while` loop executes a block of code as long as a specified condition is true. The condition is evaluated before each iteration, so if it is false from the start, the body ne…
  - [While Statement - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/while)
  - [The while Loop - CodeGuage](https://www.codeguage.com/courses/js/loops-while-loop)
- **for...in loop** *[Beginner Topics / start with these]* `(layout)`
  - The `for...in` loop iterates over the enumerable properties of an object, including inherited ones. It is mainly used for iterating over object keys. It is not recommended for arr…
  - [for...in statement - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)
  - [The for..in loop with examples](https://javascript.info/object#forin)

## 6. Equality Comparisons
*Beginner Topics / start with these*

Comparison operators are used in logical statements to determine equality or difference between variables or values. Comparison operators can be used in conditional statements to compare values and take action depending on the result.

  - [JavaScript Equality Operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#equality_operators)

- **isLooselyEqual** *[Advanced Topics / pick these at last]* `(layout)`
  - The abstract equality comparison (loose equality) is the algorithm behind the `==` operator. It defines the rules for how values of different types are coerced before comparison.…
  - [Loosely Equality (==) Operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Equality)
  - [Comparison - javascript.info](https://javascript.info/comparison)

## 7. Loops and Iterations
*Beginner Topics / start with these*

Loops and iterations allow code to execute repeatedly based on a condition or over a collection of values. JavaScript provides several loop constructs for different use cases: `while`, `do...while`, `for`, `for...in`, and `for...of`. Choosing the right loop d…

  - [Loops and iteration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration)

- **if...else** *[Beginner Topics / start with these]* `(layout)`
  - The `if...else` statement executes a block of code if a condition is true, and an optional `else` block if it is false. Additional conditions can be checked with `else if`. It is…
  - [if...else - MDN docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/if...else)
  - [Conditional branching: if, ? - javascript.info](https://javascript.info/ifelse)
- **Rest** *[Beginner Topics / start with these]* `(layout)`
  - The rest parameter syntax allows a function to accept an indefinite number of arguments as an array. It is defined by prefixing the last parameter with `...`, such as `function su…
  - [Rest Parameters - MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/rest_parameters)
- **try/catch/finally** *[Beginner Topics / start with these]* `(layout)`
  - The `try` block contains code that might throw an error. If an error occurs, execution jumps to the `catch` block, which receives the error object. The `finally` block runs regard…
  - [try...catch - JavaScript | MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
  - [JavaScript try...catch...finally](https://www.w3schools.com/jsreF/jsref_try_catch.asp)

## 8. Control Flow
*Beginner Topics / start with these*

Control flow refers to the order in which statements are executed in a program. JavaScript provides conditional statements (`if...else`, `switch`) to branch logic, and exception handling (`try/catch/finally`, `throw`) to manage errors. Writing clear control f…

  - [Control Flow - MDN](https://developer.mozilla.org/en-US/docs/Glossary/Control_flow)

- **Conditional statements** *[Beginner Topics / start with these]*
  - When you write code, you often want to perform different actions for different decisions. You can use conditional statements in your code to do this. In JavaScript, we have three…
  - [Making decisions in your code — conditionals](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/conditionals)
  - [Conditional branching: if, ?](https://javascript.info/ifelse)
- **Exception Handling** *[Beginner Topics / start with these]*
  - In JavaScript, all exceptions are simply objects. While the majority of exceptions are implementations of the global Error class, any old object can be thrown. With this in mind,…
  - [Throwing Exceptions in JavaScript](https://rollbar.com/guides/javascript/how-to-throw-exceptions-in-javascript)
  - [try, catch, finally, throw (video)](https://youtu.be/cFTFtuEQ-10)
- **Default Parameters** *[Beginner Topics / start with these]* `(layout)`
  - Default function parameters allow named parameters to be initialized with default values if no value or `undefined` is passed.
  - [Default Parameters - MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Default_parameters)
- **Throw Statement** *[Beginner Topics / start with these]*
  - The throw statement throws a user-defined exception. Execution of the current function will stop (the statements after throw won't be executed), and control will be passed to the…
  - [JavaScript MDN Docs](https://developer.mozilla.org/en-us/docs/web/javascript/reference/statements/throw)
  - [Error Handling](https://javascript.info/error-handling)
  - ["Throw" operator](https://javascript.info/try-catch#throw-operator)
- **Error Objects** *[Beginner Topics / start with these]* `(layout)`
  - JavaScript provides a set of built-in error types that extend the base `Error` class. These include `TypeError`, `RangeError`, `SyntaxError`, `ReferenceError`, and others. Each ha…
  - [Error Object - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)
  - [Control flow & Error handling - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling)

## 9. Expressions & Operators
*Beginner Topics / start with these*

Expressions are combinations of values, variables, and operators that evaluate to a value. Operators perform operations on values and include arithmetic, comparison, logical, assignment, and bitwise operators. Understanding operator precedence and behavior is…

  - [Expressions and operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators)

- **Conditional Operators** *[Beginner Topics / start with these]*
  - The conditional (ternary) operator is the only JavaScript operator that takes three operands: `condition ? valueIfTrue : valueIfFalse`. It is a concise alternative to `if...else`…
  - [JavaScript MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators#conditional_operator)
- **Comma operators** *[Beginner Topics / start with these]*
  - The comma operator (`,`) evaluates each of its operands (from left to right) and returns the value of the last operand. This lets you create a compound expression in which multipl…
  - [Comma operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_Operator)
- **Unary Operators** *[Beginner Topics / start with these]*
  - JavaScript Unary Operators are the special operators that consider a single operand and perform all the types of operations on that single operand. These operators include unary p…
  - [Unary Operators in JavaScript](https://www.educba.com/unary-operators-in-javascript/)
  - [Unary Operators - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#unary_operators)
- **Assignment Operators** *[Beginner Topics / start with these]*
  - An assignment operator assigns a value to its left operand based on the value of its right operand. The simple assignment operator is equal (`=`), which assigns the value of its r…
  - [Assignment Operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators#assignment_operators)
  - [Basic Operators](https://javascript.info/operators#assignment)
- **Comparison Operators** *[Beginner Topics / start with these]*
  - Comparison operators are the operators that compare values and return true or false. The operators include: `>`, `<`, `>=`, `<=`, `==`, `===`, `!=` and `!==`
  - [JavaScript MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators#comparison_operators)
- **Arithmetic Operators** *[Beginner Topics / start with these]*
  - Arithmetic operators perform mathematical operations on numbers. They include `+` (addition), `-` (subtraction), `*` (multiplication), `/` (division), `%` (remainder), and `**` (e…
  - [Arithmetic Operators - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#arithmetic_operators)
  - [Arithmetic Operators - JavaScript.info](https://javascript.info/operators#maths)
- **Bitwise Operators** *[Intermediate Topics / pick these next]*
  - Bitwise operators treat their operands as 32-bit integers and perform operations at the bit level. They include `&` (AND), `|` (OR), `^` (XOR), `~` (NOT), `<<` (left shift), `>>`…
  - [Bitwise Operators - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators#bitwise_operators)
  - [Bitwise Operators - JavaScript.info](https://javascript.info/operators#bitwise-operators)
- **Logical Operators** *[Beginner Topics / start with these]*
  - Logical operators combine or invert boolean expressions. The main logical operators are `&&` (AND), `||` (OR), and `!` (NOT). In JavaScript, `&&` and `||` return one of their oper…
  - [Logical Operators - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#binary_logical_operators)
- **BigInt Operators** *[Intermediate Topics / pick these next]*
  - Most operators that can be used with the `Number` data type will also work with `BigInt` values (e.g. arithmetic, comparison, etc.). However, the unsigned right shift `>>>` operat…
  - [BigInt Operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators#bigint_operators)
- **String Operators** *[Beginner Topics / start with these]*
  - In addition to the comparison operators, which can be used on string values, the concatenation operator (`+`) concatenates two string values together, returning another string tha…
  - [JavaScript MDN Tutorials](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_Operators#string_operators)
  - [String Concatenation - JavaScript.info](https://javascript.info/operators#string-concatenation-with-binary)

## 10. Functions
*Beginner Topics / start with these*

Functions exist so we can reuse code. They are blocks of code that execute whenever they are invoked. Each function is typically written to perform a particular task, like an addition function used to find the sum of two or more numbers. When numbers need to…

  - [Functions - MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)
  - [JavaScript Functions in Detail - CodeGuage](https://www.codeguage.com/courses/js/functions-basics)

- **Function Parameters** *[Beginner Topics / start with these]*
  - The parameter is the name given to the variable declared inside the definition of a function. There are two special kinds of syntax: default and rest parameters.
  - [Function Parameters](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions#function_parameters)
  - [Unlimited function parameters using Rest](https://www.amitmerchant.com/unlimited-function-parameters-with-using-rest-in-java-script/)
- **Arrow Functions** *[Beginner Topics / start with these]*
  - Arrow functions are a concise syntax for writing function expressions introduced in ES6. They use `=>` instead of the `function` keyword and do not have their own `this`, `argumen…
  - [MDN - Arrow Function Expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)
- **IIFEs**
  - An IIFE (Immediately Invoked Function Expression) is a function that is defined and called at the same time. It is written as `(function() { ... })()` or `(() => { ... })()`. IIFE…
  - [IIFE — MDN Docs](https://developer.mozilla.org/en-US/docs/Glossary/IIFE)
  - [JavaScript in Plain English - IIFE](https://javascript.plainenglish.io/https-medium-com-javascript-in-plain-english-stop-feeling-iffy-about-using-an-iife-7b0292aba174)
- **Recursion** *[Beginner Topics / start with these]*
  - One of the most powerful and elegant concept of functions, recursion is when a function invokes itself. Such a function is called a **_recursive function_**. As recursion happens,…
  - [Recursion and Stack](https://javascript.info/recursion)
  - [JavaScript Function Recursions - CodeGuage](https://www.codeguage.com/courses/js/functions-recursions)
  - [Recursion - MDN](https://developer.mozilla.org/en-US/docs/Glossary/Recursion)
- **Arguments object**
  - The arguments object is an Array-like object accessible inside functions that contains the values of the arguments passed to that function, available within all non-arrow function…
  - [The arguments object - MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments)
- **Lexical scoping** *[Intermediate Topics / pick these next]*
  - Before one can make an intuition of closures in JavaScript, it's important to first get the hang of the term '**_lexical environment_**'. In simple words, the lexical environment…
  - [What is a lexical environment? - JavaScript - CodeGuage](https://www.codeguage.com/courses/js/functions-closures#What_is_a_lexical_environment)
  - [Lexical scoping - JavaScript - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures#lexical_scoping)
- **Scope & Function Stack**
  - The function stack (call stack) is the mechanism that tracks the execution of function calls. Each time a function is called, a new frame is pushed onto the stack; when it returns…
  - [Function stack (call stack) - MDN](https://developer.mozilla.org/en-US/docs/Glossary/Call_stack)
  - [Kinds of Scope - MDN](https://developer.mozilla.org/en-US/docs/Glossary/Scope)
- **Closures** *[Intermediate Topics / pick these next]*
  - Function closures are one of the most powerful, yet most misunderstood, concepts of JavaScript that are actually really simple to understand. A closure refers to a function along…
  - [JavaScript Closures - The Simplest Explanation](https://www.codeguage.com/courses/js/functions-closures)
  - [JavaScript Closures Explained in 3 Minutes](https://medium.com/learning-new-stuff/javascript-closures-explained-in-3-minutes-5aae8dce2014)
- **Built in functions** *[Beginner Topics / start with these]*
  - JavaScript offers a variety of built-in functions that simplify common tasks, available globally or within specific objects without requiring explicit definition. Functions like p…
  - [JavaScript Built-in Functions](https://www.tutorialspoint.com/javascript/javascript_builtin_functions.htm)
  - [Built-in Methods in Javascript](https://dev.to/elpepebenitez/built-in-methods-in-javascript-4bll)
  - [Built-in Functions:](https://www.tutorialride.com/javascript/javascript-built-in-functions.htm)

## 11. DOM APIs
*Intermediate Topics / pick these next*

With HTML DOM, JavaScript can access and change all the elements of an HTML document such as its attributes, CSS styles, remove elements, add and create new elements on the page. Web API means application programming interface for the web. All browsers have a…

  - [DOM- MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

*No subtopics.*

## 12. Strict Mode
*Intermediate Topics / pick these next*

Strict mode is an opt-in variant of JavaScript that enforces stricter parsing and error handling. It is enabled by adding `"use strict"` at the top of a file or function. Strict mode prevents the use of undeclared variables, disallows duplicate parameter name…

  - [Strict mode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode)
  - [Strict mode in JavaScript](https://javascript.info/strict-mode)

*No subtopics.*

## 13. Using (this) keyword

The `this` keyword refers to the object that is currently executing the code. Its value depends on how and where a function is called, not where it is defined (except in arrow functions). Understanding `this` is one of the more complex aspects of JavaScript.

  - [This Keyword](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this)

- **this in a method** *[Intermediate Topics / pick these next]*
  - Methods are properties of an object which are functions. The value of this inside a method is equal to the calling object. In simple words, this value is the object “before dot”,…
  - [this in methods](https://javascript.info/object-methods#this-in-methods)
- **in a method** *[Intermediate Topics / pick these next]*
  - When a function is called as a method of an object, `this` refers to the object before the dot. For example, in `user.greet()`, `this` inside `greet` refers to `user`. This is the…
- **using it alone** *[Intermediate Topics / pick these next]*
  - When `this` is used outside any function, it refers to the global object. In a browser, that is `window`. In Node.js at the top level of a module, `this` refers to `module.exports…
- **in event handlers** *[Intermediate Topics / pick these next]*
  - In an event handler attached to a DOM element, `this` refers to the element that received the event. For example, in a click handler, `this` is the button or element that was clic…
- **Function Borrowing** *[Intermediate Topics / pick these next]* `(layout)`
  - Function borrowing allows us to use the methods of one object on a different object without having to make a copy of that method and maintain it in two separate places. It is acco…
  - [Function borrowing](https://medium.com/@ensallee/function-borrowing-in-javascript-4bd671e9d7b4)
  - [When would I use function borrowing](https://stackoverflow.com/questions/69892281/when-would-i-use-function-borrowing)
- **in arrow functions** *[Intermediate Topics / pick these next]*
  - Arrow functions do not have their own `this` binding. Instead, they inherit `this` from the lexical scope where they were defined. This makes arrow functions predictable in callba…
  - [this keyword and arrow function](https://stackoverflow.com/questions/66518020/javascript-this-keyword-and-arrow-function)
- **Explicit binding** *[Intermediate Topics / pick these next]* `(layout)`
  - Explicit binding is when you use the `call` or `apply` methods to explicitly set the value of `this` in a function. Explicit Binding can be applied using `call()`, `apply()`, and…
  - [Explicit Binding](https://medium.com/swlh/javascript-this-ac28f8e0f65d)
  - [Explicit Binding rule for this keyword](https://medium.com/@msinha2801/explicit-binding-rule-for-this-keyword-in-js-712405b0a11)
- **call()** *[Intermediate Topics / pick these next]* `(layout)`
  - The `call()` method allows you to invoke a function with a given `this` value, and arguments provided individually.
  - [Call Method - MDN Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call)
- **apply** *[Intermediate Topics / pick these next]* `(layout)`
  - The apply() method of Function instances calls this function with a given this value, and arguments provided as an array (or an array-like object).
  - [apply() - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply)
- **bind()** *[Intermediate Topics / pick these next]* `(layout)`
  - The `bind()` method in JavaScript allows you to create a new function with a specific context and optionally preset arguments. Unlike `call()` or `apply()`, `bind()` does not imme…
  - [bind()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/bind)
  - [Function binding](https://javascript.info/bind)

## 14. Asynchronous JavaScript

Asynchronous JavaScript allows code to start long-running operations, like network requests or timers, and continue executing other code while waiting for them to complete. JavaScript is single-threaded, so asynchronous patterns prevent the main thread from b…

  - [Asynchronous JavaScript - MDN](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous/Introducing)
  - [What The Hack is Event Loop and Asynchronous JavaScript - JSConf](https://youtu.be/8aGhZQkoFbQ)
  - [Asynchronous JavaScript - JavaScript Visualized](https://youtu.be/eiC58R16hb8)

- **Event Loop** *[Advanced Topics / pick these at last]* `(layout)`
  - The Event Loop is one of the most important aspects to understand about Node.js. Why is this so important? Because it explains how Node.js can be asynchronous and have non-blockin…
  - [The Node.Js Event Loop](https://nodejs.org/learn/asynchronous-work/event-loop-timers-and-nexttick)
  - [JavaScript Visualized: Event Loop](https://dev.to/lydiahallie/javascript-visualized-event-loop-3dif)
  - [What the heck is the event loop anyway?](https://www.youtube.com/watch?v=8aGhZQkoFbQ)
  - +1 more
- **Callbacks** *[Intermediate Topics / pick these next]*
  - A callback function is a function passed into another function as an argument, which is then invoked inside the outer function to complete some kind of routine or action.
  - [Callbacks in JavaScript](https://javascript.info/callbacks)
  - [Callback Functions](https://developer.mozilla.org/en-US/docs/Glossary/Callback_function)
- **Promises** *[Intermediate Topics / pick these next]*
  - Promises are a much better way to work with asynchronous code in JavaScript than the old and error-prone callback approach. They were introduced into JavaScript with ECMAScript 6.…
  - [A Detailed Introduction to Promises](https://www.codeguage.com/courses/advanced-js/promises-introduction)
  - [JavaScript Promises - Visualized](https://youtu.be/Xs1EMmBLpn4)
- **setTimeout** *[Beginner Topics / start with these]* `(layout)`
  - `setTimeout()` schedules a function to run after a specified delay in milliseconds. It is asynchronous: the rest of the code continues executing while the timer runs. It returns a…
  - [JavaScript MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/setTimeout)
  - [setInterval and setTimeout: timing events](https://www.youtube.com/watch?v=kOcFZV3c75I)
  - [Learn JavaScript setTimeout() in 6 minutes!](https://www.youtube.com/watch?v=shWr5DNVeCI)
- **Async/Await** *[Intermediate Topics / pick these next]*
  - `async/await` is a special syntax to work with promises in a more comfortable fashion. We use `async` keyword to declare a async function that return a Promise, and the `await` ke…
  - [Async/await](https://javascript.info/async-await)
  - [async function](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)
  - [JavaScript Promises - Chaining](https://www.codeguage.com/courses/advanced-js/promises-chaining)
- **setInterval** *[Beginner Topics / start with these]* `(layout)`
  - `setInterval()` repeatedly executes a function at a specified interval in milliseconds. It continues until `clearInterval()` is called with the returned ID. It is used for polling…
  - [Scheduling: setTimeout and setInterval](https://javascript.info/settimeout-setinterval)
- **XMLHttpRequest** *[Beginner Topics / start with these]* `(layout)`
  - `XMLHttpRequest` (XHR) is a built-in browser object that can be used to interact with server. XHR allows you to update data without having to reload a web page. Despite the word X…
  - [Using XMLHttpRequest](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/Using_XMLHttpRequest)
  - [Network request - XMLHttpRequest](https://javascript.info/xmlhttprequest)

## 15. Working with APIs
*Beginner Topics / start with these*

When working with remote APIs, you need a way to interact with those APIs. Modern JavaScript provides two native ways to send HTTP requests to remote servers, `XMLHttpRequest` and `Fetch`.

  - [Visit the Dedicated API Design Roadmap](https://roadmap.sh/api-design)
  - [Fetching data from the server](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs/Fetching_data)
  - [XMLHttpRequest](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest)
  - [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

- **Fetch** *[Beginner Topics / start with these]*
  - The `fetch()` method in JavaScript is used to request to the server and load the information on the webpages. The request can be of any APIs that return the data of the format JSO…
  - [Fetch MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
  - [Network request - Fetch](https://javascript.info/fetch)
  - [Abort a fetch request manually in JavaScript](https://www.amitmerchant.com/abort-fetch-request-manually-in-javascript/)

## 16. Classes
*Intermediate Topics / pick these next*

Classes are a template for creating objects. They encapsulate data with code to work on that data. Classes in JS are built on prototypes but have some syntax and semantics that are not shared with ES5 class-like semantics.

  - [Classes in JavaScript](https://javascript.info/classes)
  - [JavaScript Classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)

*No subtopics.*

## 17. Javascript Iterators and Generators
*Advanced Topics / pick these at last*

Iterators and generators, introduced into JavaScript with ECMAScript 6, represent an extremely useful concept related to iteration in the language. Iterators are objects, abiding by the iterator protocol, that allows us to easily iterate over a given sequence…

  - [Introduction to Iterators - Advanced JavaScript](https://www.codeguage.com/courses/advanced-js/iteration-introduction)
  - [A Detailed Discussion on Iterators - Advanced JavaScript](https://www.codeguage.com/courses/advanced-js/iteration-iterators)
  - [What Exactly Are Generators? - Advanced JavaScript](https://www.codeguage.com/courses/advanced-js/iteration-generators)

*No subtopics.*

## 18. Modules
*Intermediate Topics / pick these next*

Modules encapsulate all sorts of code like functions and variables and expose all this to other files. Generally, we use it to break our code into separate files to make it more maintainable. They were introduced into JavaScript with ECMAScript 6.

  - [Modules, introduction](https://javascript.info/modules-intro)
  - [Export and Import](https://javascript.info/import-export)
  - [Dynamic imports](https://javascript.info/modules-dynamic-imports)

- **CommonJS** *[Intermediate Topics / pick these next]* `(layout)`
  - CommonJS modules are the original way to package JavaScript code for Node.js. Node.js also supports the ESModules standard used by browsers and other JavaScript run-times, but CJS…
  - [How the CJS Module System Works](https://blog.risingstack.com/node-js-at-scale-module-system-commonjs-require/)
  - [How to Import and Export Modules in CJS](https://www.youtube.com/watch?v=XTND4rjATXA)
- **ESModules** *[Intermediate Topics / pick these next]*
  - ESModules is a standard that was introduced with ES6 (2015). The idea was to standardize how JS modules work and implement these features in browsers. This standard is widely used…
  - [Full ESM module overview from MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
  - [Full ESM module overview from js.info](https://javascript.info/modules)
  - [Node.js documentation for ESModules](https://nodejs.org/api/esm.html)
  - +1 more

## 19. Memory Management
*Advanced Topics / pick these at last*

Low-level languages like C, have manual memory management primitives such as `malloc()` and `free()`. In contrast, JavaScript automatically allocates memory when objects are created and frees it when they are not used anymore (garbage collection). This automa…

  - [JavaScript Garbage Collection](https://javascript.info/garbage-collection)
  - [Memory Management in JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_Management)

- **Memory Lifecycle** *[Advanced Topics / pick these at last]*
  - The memory lifecycle has three stages: allocation (memory is reserved when a value is created), use (memory is read and written during execution), and release (memory is freed whe…
  - [MDN docs - Memory Management](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_Management)
  - [Lifecycle in Memory Management](https://medium.com/swlh/the-lifecycle-of-memory-in-javascript-5b5bffc5ff4c)
- **Garbage Collection** *[Advanced Topics / pick these at last]* `(layout)`
  - Memory management in JavaScript is performed automatically and invisibly to us. We create primitives, objects, functions… All that takes memory. The main concept of memory managem…
  - [JavaScript Garbage Collection](https://javascript.info/garbage-collection)
  - [Memory Management in JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_Management)

## 20. Using Browser DevTools
*Intermediate Topics / pick these next*

Browser DevTools are the built-in developer tools available in browsers like Chrome and Firefox. They provide tools for inspecting HTML and CSS, debugging JavaScript, analyzing network requests, profiling performance, and detecting memory leaks. DevTools are…

  - [Official Docs](https://developer.chrome.com/docs/devtools/)
  - [Debug JavaScript with Chrome Dev Tools](https://developer.chrome.com/docs/devtools/javascript/)

- **Debugging Issues** *[Intermediate Topics / pick these next]*
  - The browser DevTools debugger allows developers to set breakpoints, step through code, inspect variable values, and trace the call stack. The console allows logging values and eva…
  - [Debugging JavaScript in the sources panel](https://developer.chrome.com/docs/devtools/javascript/)
- **Debugging Memory Leaks** *[Intermediate Topics / pick these next]*
  - In JavaScript, memory leaks commonly occur within heap allocated memory, where short lived objects are attached to long lived ones and the Garbage Collector cannot safely de-alloc…
  - [Catching memory leaks with Chrome DevTools](https://medium.com/coding-blocks/catching-memory-leaks-with-chrome-devtools-57b03acb6bb9)
  - [Effective Javascript Debugging](https://medium.com/swlh/effective-javascript-debugging-memory-leaks-75059b2436f6)
  - [Debugging JavaScript memory leaks](https://www.debugbear.com/blog/debugging-javascript-memory-leaks)
  - +1 more
- **Debugging performance** *[Intermediate Topics / pick these next]*
  - Enter the dev tools and check out the Lighthouse tab. This is essentially a series of tests that analyses the currently open website on a bunch of metrics related to performance,…
  - [Analyze runtime performance](https://developer.chrome.com/docs/devtools/performance)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **[var] keyword**
  - The var statement declares a function-scoped or globally-scoped variable, optionally initializing it to a value.
- **let**
  - `let` declares a block-scoped variable that can be reassigned after declaration. Unlike `var`, it is limited to the block, statement, or expression where it is defined. `let` is t…
- **[const] keyword**
  - Constants are block-scoped, much like variables declared using the `let` keyword. The value of a constant can't be changed through reassignment (i.e. by using the assignment opera…
- **Block**
  - Block scope limits a variable's visibility to the block of code enclosed in curly braces `{}` where it is declared. Variables declared with `let` and `const` are block-scoped. A v…
- **Function**
  - Function scope means a variable declared inside a function is only accessible within that function. Variables declared with `var` are function-scoped. Each function call creates a…
- **Global**
  - Global scope refers to variables declared outside any function or block, making them accessible from anywhere in the program. In browsers, global variables become properties of th…
- **Switch**
  - The `switch` statement evaluates an expression and executes the matching `case` block. It is an alternative to a long chain of `if...else if` statements when comparing one value a…
- **Callback Hell**
  - The callback hell is when we try to write asynchronous JavaScript in a way where execution happens visually from top to bottom, creating a code that has a pyramid shape with many…

### Primitive Types

- **String**
  - String is a primitive type that holds a sequence of characters. String in Javascript is written within a pair of single quotation marks `''`, double quotation marks `""`, or backt…
- **undefined**
  - `undefined` is the default value of a variable that has been declared but not assigned a value. It is also the return value of functions that do not explicitly return anything. Un…
- **number**
  - The `number` type represents both integers and floating-point values in JavaScript. It uses the IEEE 754 double-precision format, which means all numbers are stored as floats. Spe…
- **bigint**
  - `BigInt` is a primitive type for representing integers of arbitrary size, beyond the safe integer limit of the `number` type. A BigInt is created by appending `n` to an integer li…
- **boolean**
  - A boolean is a primitive type with only two possible values: `true` or `false`. Booleans are used in conditions, comparisons, and logical operations. JavaScript also has truthy an…
- **null**
  - `null` is a primitive value that explicitly represents the absence of any value or object. It is typically used to indicate that a variable intentionally holds no value. `typeof n…
- **Symbol**
  - Symbols are a unique and immutable primitive data type in JavaScript, introduced in ECMAScript 6 (ES6). They are often used to create unique property keys for objects, ensuring no…

### Value Comparison Operators

- **==**
  - The `==` operator compares two values for equality after performing type coercion if the types differ. For example, `"5" == 5` returns `true` because the string is converted to a…
- **===**
  - The `===` operator compares two values for equality without type coercion. Both the value and the type must match for the comparison to return `true`. It is the recommended equali…
- **Object.is**
  - `Object.is()` is a method for comparing two values with stricter behavior than `===`. It handles two edge cases differently: `Object.is(NaN, NaN)` returns `true` (while `NaN === N…

### Equality Algorithms

- **isStrictlyEqual**
  - The strict equality comparison is the algorithm behind the `===` operator. It returns `false` if the types differ, without any coercion. For the same type, it compares values dire…
- **SameValueZero**
  - SameValueZero is an equality algorithm used internally by JavaScript in methods like `Array.prototype.includes()` and `Map` key comparison. It behaves like `===` but treats `NaN`…
- **SameValue**
  - SameValue is the equality algorithm used by `Object.is()`. It is the strictest equality comparison in JavaScript: it returns `true` only when two values are identical, treating `N…
