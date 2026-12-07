# TypeScript

**Track:** `typescript`
**Type:** skill
**Source stats:** 93 content boxes, 40 content edges, 10 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to TypeScript

TypeScript is a programming language that builds on JavaScript by adding static types. It essentially acts as a superset of JavaScript, meaning that all valid JavaScript code is also valid TypeScript code. The key addition of static typing allows developers t…

  - [Overview of TypeScript](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html)
  - [TypeScript Official Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
  - [What Is TypeScript?](https://thenewstack.io/what-is-typescript/)
  - [Video: Where TypeScript Excels](https://youtu.be/BUo7B6UuoJ4)

- **TypeScript vs JavaScript**
  - TypeScript and JavaScript are both programming languages used for web development. JavaScript is a dynamic language that is interpreted at runtime by the browser, meaning that typ…
  - [Learning JavaScript and TypeScript](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html#learning-javascript-and-typescript)
  - [TypeScript vs. JavaScript](https://thenewstack.io/typescript-vs-javascript/)
- **Running TypeScript**
  - Running TypeScript involves converting your `.ts` files into JavaScript files that can be executed by a JavaScript runtime environment, such as a web browser or Node.js. This conv…
  - [Running your TypeScript](https://www.typescriptlang.org/docs/handbook/typescript-tooling-in-5-minutes.html)
- **TS and JS Interoperability**
  - TypeScript and JavaScript interoperability refers to the ability of TypeScript code to work seamlessly with existing JavaScript code and vice versa. This means you can use JavaScr…
  - [Type Checking JavaScript Files](https://www.typescriptlang.org/docs/handbook/type-checking-javascript-files.html)
  - [Using JavaScript in TypeScript](https://youtu.be/AZhZlEbBaB4)
- **Installation and Configuration**
  - The installation process of TypeScript generally includes installing the TypeScript compiler, which translates TypeScript code into JavaScript, and configuring your project with a…
  - [Install and Configure TypeScript](https://www.typescriptlang.org/download)
  - [TypeScript Getting Started](https://thenewstack.io/typescript-tutorial-a-guide-to-using-the-programming-language/)

## 2. TypeScript Types

TypeScript Types define the kind of values a variable can hold. They essentially act as labels that specify the allowed data types, like numbers, strings, or more complex objects. By assigning types, TypeScript can perform static type checking, catching poten…

  - [TypeScript - Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)

- **Type Assertions with as** `(layout)`
  - Type assertions in TypeScript are a way to tell the compiler the specific type of a variable. They allow you to override TypeScript's type inference when you know more about the t…
  - [Type assertions](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#type-assertions)

## 3. Type Inference

Type inference is the automatic deduction of the data type of an expression in a programming language. Instead of explicitly declaring the type of a variable, the compiler or interpreter can infer it based on the value assigned to it or how it's used within t…

  - [Type Inference](https://www.typescriptlang.org/docs/handbook/type-inference.html#handbook-content)

- **tsconfig.json** `(layout)`
  - `tsconfig.json` is a configuration file that specifies how the TypeScript compiler should transpile your TypeScript code into JavaScript. It controls various compilation options s…
  - [What is a tsconfig.json](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html#handbook-content)
- **Compiler Options** `(layout)`
  - Compiler options in TypeScript provide fine-grained control over how the TypeScript compiler (`tsc`) transforms `.ts` files into JavaScript. These options are typically configured…
  - [Compiler Options](https://www.typescriptlang.org/docs/handbook/compiler-options.html)

## 4. Type Compatibility

Type compatibility is a mechanism in TypeScript that determines whether one type can be assigned to another based on the structure of the types. Unlike languages that use nominal typing where compatibility is based on explicit declarations, TypeScript uses st…

  - [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)

- **Union Types** `(layout)`
  - Union types allow a variable to hold values of different types. This means you can specify that a variable can be, for example, either a `string` or a `number`. You define a union…
  - [Union Types in TypeScript](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types)
- **Intersection Types** `(layout)`
  - Intersection types in TypeScript allow you to combine multiple types into a single type. The resulting type has all the features (properties, methods, etc.) of all the constituent…
  - [Intersection Types in TypeScript](https://www.typescripttutorial.net/typescript-tutorial/typescript-intersection-types/)
- **Type Aliases** `(layout)`
  - Type aliases in TypeScript create a new name for an existing type. This new name can then be used anywhere you would normally use the original type. They don't create a new type;…
  - [Type Aliases](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#type-aliases)
- **keyof Operator** `(layout)`
  - The `keyof` operator in TypeScript creates a union of all the keys (property names) of a given object type. It essentially extracts the names of the properties as string literal t…
  - [keyof Type Operator](https://www.typescriptlang.org/docs/handbook/2/keyof-types.html#handbook-content)

## 5. Combining Types

Combining types in TypeScript allows you to create new, more complex types from existing ones. This is achieved through features like unions and intersections. A union type lets a variable hold values of different types, while an intersection type combines mu…

  - [Union Types in TypeScript](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types)
  - [Intersection Types in TypeScript](https://www.typescripttutorial.net/typescript-tutorial/typescript-intersection-types/)
  - [Type Aliases](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#type-aliases)
  - [Keyof Type Operator](https://www.typescriptlang.org/docs/handbook/2/keyof-types.html#handbook-content)

*No subtopics.*

## 6. Type Guards / Narrowing

Type guards and narrowing are techniques in TypeScript used to refine the type of a variable within a specific scope. They allow you to tell the TypeScript compiler that a variable is more specific than its declared type, enabling you to safely perform operat…

  - [Type Guards - TypeScript Docs](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#typeof-type-guards)

- **instanceof Operator**
  - The `instanceof` operator checks if an object is an instance of a specific class or constructor function. It determines if the prototype property of a constructor appears anywhere…
  - [instanceOf Operator](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#instanceof-narrowing)
- **typeof Type Guards**
  - `typeof` in TypeScript is a way to narrow down the type of a variable based on its JavaScript `typeof` operator result. This allows you to write more precise code by checking the…
  - [Type Guards and Differentiating Types](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#typeof-type-guards)
- **Equality in Type Guards and Narrowing**
  - Equality in the context of type guards and narrowing refers to using comparison operators (like `===`, `!==`, `==`, `!=`) to refine the type of a variable within a TypeScript prog…
  - [Equality Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#equality-narrowing)
- **Truthiness**
  - Truthiness in TypeScript, as in JavaScript, refers to the concept of a value evaluating to `true` when encountered in a Boolean context. Certain values are inherently "truthy" whi…
  - [Truthiness Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#truthiness-narrowing)
- **Type Predicates**
  - Type predicates are a way to refine the type of a variable within a TypeScript function. They're used to tell the TypeScript compiler that a specific condition guarantees a variab…
  - [Type Guards and Differentiating Types](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#using-type-predicates)

## 7. TypeScript Functions

Functions in TypeScript are reusable blocks of code designed to perform specific tasks. They can accept inputs (parameters), process them, and return a result. TypeScript enhances JavaScript functions by adding type annotations to parameters and return values…

  - [Functions in TypeScript](https://www.typescriptlang.org/docs/handbook/2/functions.html)

- **Typing Functions**
  - Functions in programming are reusable blocks of code that perform specific tasks. Typing functions in TypeScript means defining the types of the parameters a function accepts and…
  - [TypeScript Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html)
- **Function Overloading** `(layout)`
  - Function overloading allows you to define multiple function signatures with the same name but different parameter types or numbers of parameters. This lets you provide specific ty…
  - [Function Overloads](https://www.typescriptlang.org/docs/handbook/2/functions.html#function-overloads)
- **Partial Type** `(layout)`
  - The `Partial<Type>` utility type in TypeScript constructs a type where all properties of the original `Type` are set to optional. This means that when you use `Partial<Type>`, you…
- **Omit** `(layout)`
  - `Omit` is a utility type in TypeScript that constructs a new type by picking all properties from an existing type and then removing the specified properties (keys). Essentially, i…
  - [Omit\<Type, Keys\>](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)
- **Record Utility Type** `(layout)`
  - The `Record` utility type in TypeScript is used to construct a new type where the keys are of a specific type (typically a string, number, or symbol) and the values are of another…
  - [Record\<Keys, Type\>](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)

## 8. TypeScript Interfaces

Interfaces in TypeScript are a way to define a contract for the structure of an object. They describe the shape that an object should have, specifying the names, types, and optionality of its properties. Essentially, an interface names a specific combination…

  - [TypeScript - Interfaces](https://www.typescriptlang.org/docs/handbook/2/objects.html)

- **Types vs Interfaces**
  - In TypeScript, both types and interfaces are ways to define the shape of an object. They specify what properties an object should have and the data type of those properties. Types…
  - [Interfaces vs. Type Aliases](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#differences-between-type-aliases-and-interfaces)
  - [Interfaces vs Types in TypeScript](https://stackoverflow.com/questions/37233735/interfaces-vs-types-in-typescript)
- **Extending Interfaces**
  - Extending interfaces in TypeScript allows you to create new interfaces based on existing ones. This means a new interface can inherit all the properties and methods of a parent in…
  - [Extending Interfaces](https://www.typescriptlang.org/docs/handbook/2/objects.html)
- **Interface Declaration**
  - An interface declaration introduces a new named type into the TypeScript type system. It specifies a contract that an object (or other type) can adhere to, defining the names and…
  - [Extending Interfaces](https://www.typescriptlang.org/docs/handbook/2/objects.html)
- **Hybrid Types**
  - Hybrid types describe objects that act as both an object and a function. In essence, they possess properties and methods like a regular object, but they can also be invoked or cal…

## 9. Classes

Classes are blueprints for creating objects, encapsulating data (properties) and behavior (methods) into a single unit. They provide a structured way to define the characteristics and actions that an object of that class can possess. This allows for creating…

  - [Tutorial - Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html)

- **Constructor Parameters** `(layout)`
  - In TypeScript classes, constructor parameters provide a concise way to define and initialize class properties directly within the constructor's parameter list. By using access mod…
  - [TypeScript - Construct](https://www.typescriptlang.org/docs/handbook/2/classes.html#constructors)
- **Access Modifiers** `(layout)`
  - Access modifiers in object-oriented programming control the visibility of class members (properties and methods). They determine which parts of your code, or even external code, c…
  - [TypeScript Access Modifiers](https://www.typescripttutorial.net/typescript-tutorial/typescript-access-modifiers/)
- **Abstract Classes** `(layout)`
  - An abstract class is a class that cannot be instantiated directly. Its primary purpose is to define a blueprint for other classes. It can contain abstract methods (methods without…
  - [Abstract Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html#abstract-classes-and-members)
- **Inheritance vs. Polymorphism** `(layout)`
  - Inheritance is a mechanism where a class (the subclass or derived class) acquires the properties and methods of another class (the superclass or base class), establishing an "is-a…
  - [Dev.to - Mastering OOP in TypeScript](https://dev.to/rajrathod/mastering-object-oriented-programming-with-typescript-encapsulation-abstraction-inheritance-and-polymorphism-explained-c6p)
  - [Inheritance and Polymorphism In TypeScript](https://www.youtube.com/watch?v=Sn6K57YSuwU)
- **Method Overriding** `(layout)`
  - Method overriding allows a subclass to provide a specific implementation for a method that is already defined in its superclass. When a method in a subclass has the same name, sam…
  - [TypeScript - Overriding Methods](https://www.typescriptlang.org/docs/handbook/2/classes.html#overriding-methods)

## 10. Generics

Generics are a way to write code that can work with a variety of types without knowing those types ahead of time. They allow you to define type variables that can be used to represent the specific type that will be used when the code is actually executed. Thi…

  - [Hello World of Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html#hello-world-of-generics)

- **Generic Types**
  - Generic types allow you to write code that can work with a variety of types without sacrificing type safety. Think of them as placeholders for types that you specify later when yo…
  - [Hello World of Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html#hello-world-of-generics)
- **Generic Constraints**
  - Generic constraints in TypeScript allow you to limit the types that can be used as type arguments for a generic type or function. They ensure that the type argument satisfies a sp…
  - [Generic Constraints - TypeScript](https://www.typescriptlang.org/docs/handbook/2/generics.html#generic-constraints)

## 11. Decorators

Decorators are a special kind of declaration that can be attached to a class declaration, method, accessor, property, or parameter. They use the form `@expression`, where `expression` must evaluate to a function that will be called at runtime with information…

  - [Decorators](https://www.typescriptlang.org/docs/handbook/decorators.html#handbook-content)

- **Constructor Overloading** `(layout)`
  - Constructor overloading allows a class to have multiple constructors with different parameter lists. This enables you to create objects of the class in different ways, providing f…
  - [Constructors - TypeScript](https://www.typescriptlang.org/docs/handbook/2/classes.html#constructors)
- **Namespaces** `(layout)`
  - Namespaces in TypeScript are a way to organize code into logical groups, preventing naming collisions and improving code maintainability. They create a named container where you c…
  - [Overview of Namespaces](https://www.typescriptlang.org/docs/handbook/namespaces.html)
  - [Namespaces and Modules](https://www.typescriptlang.org/docs/handbook/namespaces-and-modules.html)
  - [TypeScript - Using Namespaces](https://typescriptlang.org/docs/handbook/namespaces-and-modules.html#using-namespaces)

## 12. Utility Types

Utility Types in TypeScript are built-in generic types that perform common type transformations. They allow you to create new types based on existing ones by applying operations like making properties optional, required, readonly, or picking specific properti…

  - [TypeScript - Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html)
  - [TypeScript Utility Types Guide](https://camchenry.com/blog/typescript-utility-types)

- **Pick**
  - `Pick` is a utility type that constructs a new type by selecting a set of properties from an existing type. You specify which properties you want to include in the new type using…
  - [Pick\<Type, Keys\>](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)
- **Readonly**
  - The `Readonly` utility type in TypeScript constructs a new type where all properties of the original type are set as read-only. This means that once a property is initialized, its…
- **Exclude**
  - `Exclude` is a utility type in TypeScript that constructs a new type by removing types from a union type. Given two types, `Type` and `ExcludedUnion`, `Exclude<Type, ExcludedUnion…
  - [Exclude\<UnionType, ExcludedMembers\>](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)
- **Extract** `(layout)`
  - Extract allows you to create a new type by picking out specific types from a union based on a condition. Essentially, it filters a union type, keeping only those members that are…
  - [Extract\<Type, Union\>](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union)
- **Awaited**
  - Awaited is a utility type that models the process of unwrapping a Promise. It is used to determine the type that a Promise resolves to, regardless of how many layers of nested Pro…
- **Parameters Utility Type**
  - The `Parameters` utility type in TypeScript extracts the parameter types of a function type into a tuple. This allows you to programmatically determine the expected arguments of a…
- **NonNullable Utility Type**
  - `NonNullable` is a utility type that removes `null` and `undefined` from a type. If you have a type that could potentially be `null` or `undefined`, applying `NonNullable` ensures…
- **ReturnType**
  - `ReturnType` is a utility type that extracts the return type of a function. Given a function type, `ReturnType<Type>` produces a new type that represents the type of value that th…
- **InstanceType**
  - InstanceType is a built-in utility type that constructs a type consisting of the instance type of a constructor function. It extracts the type returned by a class constructor when…

## 13. Advanced Types

Advanced types are sophisticated features in TypeScript that allow developers to create flexible and reusable code by composing existing types in complex ways. These tools include features like union types, intersection types, mapped types, and conditional ty…

  - [Advanced Topics](https://www.typescriptlang.org/docs/handbook/type-compatibility.html#advanced-topics)
  - [Tutorial of Typescript - Advanced Types](https://www.youtube.com/playlist?list=PLw5h0DiJ-9PBIgIyd2ZA1CVnJf0BLFJg2)

- **Mapped Types**
  - Mapped types in TypeScript allow you to create new types based on existing ones by transforming each property. They iterate over the keys of an existing type and apply a transform…
  - [Mapped Types](https://www.typescriptlang.org/docs/handbook/2/mapped-types.html#handbook-content)
- **Conditional Types** `(layout)`
  - Conditional types in TypeScript allow you to define types that depend on other types, similar to a ternary operator in JavaScript. They enable you to express type relationships th…
  - [Conditional Types](https://www.typescriptlang.org/docs/handbook/2/conditional-types.html#handbook-content)
  - [Conditional Types - Advanced TypeScript](https://www.youtube.com/watch?v=QFWrbNehKk0)
- **Literal Types** `(layout)`
  - Literal types are a feature that allows you to specify the exact value a variable can hold. Instead of just saying a variable is a `string` or a `number`, you can specify that it…
  - [Literal Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#literal-types)
- **Template Literal Types** `(layout)`
  - Template literal types in TypeScript are a way to create new string literal types by combining existing string literal types, much like template literals in JavaScript. They allow…
  - [Template Literal Types](https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html#handbook-content)
- **Recursive Types** `(layout)`
  - Recursive types in TypeScript allow you to define types that refer to themselves. This is especially useful for representing data structures that have a nested or hierarchical str…
  - [Recursive Types in TypeScript](https://www.typescriptlang.org/play/3-7/types-and-code-flow/recursive-type-references.ts.html)

## 14. TypeScript Modules

Modules in TypeScript (and JavaScript) are a way to organize code into reusable and manageable blocks. Each module encapsulates its own variables, functions, classes, and interfaces, preventing naming collisions and promoting code modularity. Modules explicit…

  - [Modules](https://www.typescriptlang.org/docs/handbook/modules.html#handbook-content)
  - [TypeScript - Modules](https://www.youtube.com/watch?v=EpOPR03z4Vw)

- **Ambient Modules** `(layout)`
  - Ambient modules in TypeScript are used to describe the shape of existing JavaScript code when you don't have the TypeScript declaration files (`.d.ts`) readily available. They ess…
  - [Ambient Modules](https://www.typescriptlang.org/docs/handbook/modules/reference.html#ambient-modules)
- **External Modules in TypeScript** `(layout)`
  - External modules in TypeScript are files containing code that can be imported and used in other files. They help organize and structure your project by dividing code into logical…
  - [TypeScript - External Module](https://learncodeweb.com/typescript/modules-in-typescript-explain-with-an-example/)
- **Namespace Augmentation** `(layout)`
  - Namespace augmentation in TypeScript allows you to add new properties or methods to an existing namespace, even if that namespace is defined in a separate file or module. This fea…
  - [Module Augmentation](https://www.typescriptlang.org/docs/handbook/declaration-merging.html#module-augmentation)
- **Global Augmentation**
  - Global augmentation in TypeScript lets you add or modify existing global types and interfaces. This is particularly useful when working with JavaScript libraries that don't have T…
  - [Global augmentation](https://www.typescriptlang.org/docs/handbook/declaration-merging.html#global-augmentation)

## 15. TypeScript Ecosystem

The TypeScript ecosystem refers to the collection of tools, libraries, frameworks, and resources that support and enhance TypeScript development. It includes everything from build tools and linters to UI libraries and server-side frameworks that have TypeScri…

- **Formatting**
  - Formatting tools automatically adjust the way your code looks, making it consistent and easier to read. These tools can handle things like spacing, indentation, and line breaks. T…
  - [Prettier Website](https://prettier.io)
  - [Why Prettier](https://prettier.io/docs/en/why-prettier.html)
  - [BiomeJS Website](https://biomejs.dev)
- **Linting**
  - Linting is the process of running a program that analyzes code for potential errors, stylistic issues, and code quality problems. It helps developers identify and fix issues early…
  - [ESLint Official Website](https://eslint.org/)
  - [Introduction to ESLint](https://dev.to/shivambmgupta/eslint-what-why-when-how-5f1d)
  - [ESLint Quickstart - find errors automatically](https://www.youtube.com/watch?v=qhuFviJn-es)
- **Useful Packages**
  - TypeScript has a large ecosystem of packages that can be used to extend the language or to add functionality to your project.
  - [zod](https://zod.dev/)
  - [valibot](https://valibot.dev/)
  - [ts-node](https://typestrong.org/ts-node)
  - +3 more
- **Build Tools**
  - Task runners automatically execute commands and carry out processes behind the scenes. This helps automate your workflow by performing mundane, repetitive tasks that you would oth…
  - [webpack is a static module bundler for modern JavaScript applications](https://webpack.js.org/)
  - [Vite Next Generation Frontend Tooling](https://vitejs.dev)
  - [Parcel is a zero configuration build tool for the web](https://parceljs.org/)
  - +1 more

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Primitive Types

- **TS Playground**
  - The TS Playground is an online, interactive environment that allows you to write, compile, and share TypeScript code directly in your web browser. It provides immediate feedback o…
- **tsc**
  - `tsc` is the command-line compiler for TypeScript. It takes TypeScript code as input and transforms it into JavaScript code that can be executed by browsers or other JavaScript ru…
- **Boolean Type in TypeScript**
  - A boolean type represents a logical value that can be either `true` or `false`. It is commonly used in programming to control the flow of execution based on certain conditions, al…
- **Number Type in TypeScript**
  - The `number` type in TypeScript represents numeric values. This includes integers (whole numbers like 1, 42, -10) and floating-point numbers (numbers with decimal points like 3.14…
- **String**
  - A string represents a sequence of characters. It's used to store and manipulate textual data, like words, sentences, or any sequence of symbols. Strings are typically enclosed in…

### Object Types

- **ts-node**
  - ts-node is a package that lets you directly run TypeScript code without needing to pre-compile it into JavaScript. It does this by providing a TypeScript execution environment for…
- **Interface**
  - An interface in TypeScript is a way to define a contract for the shape of an object. It names a set of properties and their types that an object must have. Think of it as a bluepr…
- **Class**
  - A class is a blueprint for creating objects (instances) that share similar characteristics. It defines the properties (data) and methods (functions) that the objects will possess.…
- **Enum**
  - An "enum" (short for enumeration) is a way to define a set of named constants. It provides a way to give more friendly names to sets of numeric values, making code more readable a…

### Bottom Types

- **Array**
  - An array is a data structure that stores an ordered collection of elements, where each element is accessed using its numerical index. Arrays are fundamental for managing lists of…
- **Tuple**
  - A tuple is a typed array with a pre-defined length and types for each index. Each position in the tuple can have its own specific type, allowing you to create arrays with a known…
- **Object Types in TypeScript**
  - In TypeScript, an object type defines the structure of a JavaScript object. It specifies the names, types, and optionality of the properties an object should have. You can define…
- **Never Type**
  - The `never` type in TypeScript represents the type of values that will never occur. This means a function that always throws an error or runs forever (infinite loop) implicitly re…

### Top Types

- **Void Type**
  - The `void` type in TypeScript represents the absence of a value. It is commonly used as the return type of functions that do not return any value, essentially indicating that the…
- **undefined**
  - `undefined` is a primitive type in TypeScript that represents a variable that has been declared but has not yet been assigned a value. When a variable is initialized without a val…
- **Null Type in TypeScript**
  - The `null` type represents the intentional absence of a value. It's a primitive data type that has only one possible value: `null`. It signifies that a variable or property has no…
- **Unknown Type**
  - The `unknown` type in TypeScript represents a value that can be anything. Unlike `any`, which essentially disables type checking, `unknown` forces you to perform type checks or ty…
- **any**
  - `any` is a type in TypeScript that acts as a top type by opting out of type checking for a variable. When a value is assigned the `any` type, you can perform any operation on it,…

### Assertions

- **as any**
  - The `as any` syntax in TypeScript is a type assertion that instructs the compiler to treat a value as the `any` type, effectively disabling all type checking for that specific exp…
- **as const**
  - `as const` is a TypeScript feature that allows you to tell the compiler to infer the narrowest or most specific type possible for an expression. Instead of the compiler widening t…
- **Non-null Assertion**
  - The non-null assertion operator in TypeScript is a way to tell the compiler that you are certain a value is not null or undefined, even if the TypeScript's type checker thinks it…
- **Satisfies Keyword**
  - The `satisfies` keyword in TypeScript is used to ensure that a value conforms to a specific type without explicitly declaring that type. This is particularly useful when you want…
