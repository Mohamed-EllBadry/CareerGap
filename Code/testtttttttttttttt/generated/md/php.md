# PHP Roadmap

**Track:** `php`
**Type:** skill
**Source stats:** 120 content boxes, 25 content edges, 5 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to PHP

PHP (Hypertext Preprocessor) is a server-side scripting language designed primarily for web development. It runs on the server and generates HTML that is sent to the client's browser. PHP powers a large portion of the web, including platforms like WordPress a…

  - [PHP](https://www.php.net/)
  - [PHP Documentation](https://www.php.net/docs.php)
  - [PHP Tutorial](https://www.phptutorial.net/)
  - [Learn PHP Interactively](https://www.learn-php.org/about)
  - +2 more

- **Evolution and History**
  - PHP, originally standing for Personal Home Page, is a popular scripting language used commonly for web development. Rasmus Lerdorf created it in 1994, and since then, it has evolv…
  - [History of PHP](https://www.php.net/history)
- **What is PHP?**
  - PHP, an acronym for Hypertext Preprocessor, is a popular server-side scripting language favored for web development. It's versatile, dynamic, and can be embedded seamlessly into H…
  - [What is PHP?](https://www.php.net/manual/en/introduction.php)
  - [Introduction to PHP](https://www.phptutorial.net/php-tutorial/what-is-php/)
- **PHP Versions and Features**
  - PHP (Hypertext Preprocessor) versions are critically important as each release comes with new features, improvements, and bug fixes. PHP versions start from PHP 1.0 released in 19…
  - [Versions and Features](https://www.php.net/manual/en/history.php.php)

## 2. Installing PHP

Installing PHP is an essential process to start developing PHP applications. PHP can be installed on Windows, macOS, and various distributions of Linux. Places to get PHP include the official PHP website, package managers like APT for Linux and Homebrew for m…

  - [Installation Guide](https://www.php.net/manual/en/install.php)

- **WAMP** `(layout)`
  - WAMP is a popular software stack used for developing PHP web applications on Windows systems. Acting as an abbreviation for Windows, Apache, MySQL, and PHP, WAMP provides all the…
  - [Windows Installation](https://www.php.net/manual/en/install.windows.manual.php)
- **XAMPP** `(layout)`
  - XAMP (Cross-Platform, Apache, MariaDB, PHP) is a lightweight local development stack. It bundles Apache, MariaDB, and PHP into a single installer, making it easy to run a web serv…
  - [Installing Apache2](https://www.php.net/manual/en/install.windows.apache2.php)
  - [XAMPP](https://www.apachefriends.org/)
- **LAMP** `(layout)`
  - LAMP stands for Linux, Apache, MySQL, and PHP. It is a widely used open-source web server stack for deploying PHP applications in production. Each component handles a specific rol…
  - [PHP Lamp](https://www.php.net/manual/en/introduction.php)

## 3. Arrays

Arrays in PHP are fundamental data structures that store multiple elements in a particular key-value pair collection. PHP offers extensive support for arrays, making them convenient for storing sets of data or complex collections.

  - [Arrays](https://www.php.net/manual/en/language.types.array.php)

- **Indexed Arrays**
  - Indexed arrays use numeric keys starting at zero. Values are accessed by their position, like `$arr[0]`. PHP assigns numeric keys automatically when you add items without specifyi…
  - [Indexed Arrays](https://www.php.net/manual/en/language.types.array.php)
- **Associative Arrays** `(layout)`
  - Associative arrays use named string keys instead of numeric indexes. You define them with explicit key-value pairs: `['name' => 'Alice', 'age' => 30]`. Values are accessed by key,…
  - [PHP Documentation - Associative Arrays](https://www.php.net/manual/en/language.types.array.php)
- **Multi-dimensional Arrays** `(layout)`
  - Multi-dimensional arrays contain other arrays as values, creating a nested structure. They are used to represent tables, grids, or grouped data. Access follows chained bracket not…
  - [Multi-dimensional Arrays](https://www.php.net/manual/en/language.types.array.php)

## 4. Conditionals

Conditionals in PHP, much like in other programming languages, allow for branching in code, meaning your program can choose to execute specific parts of code based on the state of variables or expressions. The most common conditional statements in PHP are "if…

  - [Control Structures](https://www.php.net/manual/en/language.control-structures.php)

- **Null Safe Operator**
  - The Null Safe Operator is a handy feature in PHP which deals with an issue that often pops up when working with objects: trying to access properties or methods on an object that m…
  - [The Basics - Manual](https://www.php.net/manual/en/language.oop5.basic.php)
  - [PHP RFC: Nullsafe operator](https://wiki.php.net/rfc/nullsafe_operator)

## 5. Loops

Loops repeat a block of code multiple times. PHP supports four loop types: `while`, `do...while`, `for`, and `foreach`. The right choice depends on whether you know the iteration count in advance and whether you're iterating over a sequence or a condition. `b…

  - [Loops](https://www.php.net/manual/en/language.control-structures.php)

*No subtopics.*

## 6. Functions

Functions are reusable blocks of code defined with the `function` keyword. They encapsulate logic, accept parameters, and can return values. PHP includes a large standard library of built-in functions, and you can define your own. Functions in PHP support def…

  - [Functions](https://www.php.net/manual/en/language.functions.php)

- **Function Declaration**
  - A function is declared using the `function` keyword, followed by the function name, parentheses for parameters, and a code block. Function names are case-insensitive in PHP. Funct…
  - [User Defined Functions](https://www.php.net/manual/en/functions.user-defined.php)
- **Parameters / Return Values**
  - Parameters are variables listed in the function signature that receive values when the function is called. PHP passes arguments by value by default, meaning changes inside the fun…
  - [Parameters / Return Values](https://www.php.net/manual/en/functions.arguments.php)
- **Default / Optional Params**
  - Default parameter values are assigned in the function signature with `=`. When a caller omits that argument, the default value is used instead. Default values must be constants or…
  - [Default Parameters](https://www.php.net/manual/en/functions.arguments.php#functions.arguments.default)
- **Named Arguments**
  - Named arguments let you pass values to a function by specifying the parameter name explicitly, like `str_pad(string: 'hello', length: 10)`. This removes the need to follow positio…
  - [Named Arguments](https://www.php.net/manual/en/functions.arguments.php#functions.named-arguments)
- **Anonymous Functions**
  - Anonymous functions (closures) are functions without a name, typically assigned to a variable or passed as a callback. They are created with the `function` keyword and can capture…
  - [Anonymous Functions](https://www.php.net/manual/en/functions.anonymous.php)
- **Callback Functions** `(layout)`
  - A callback function in PHP is a function that is passed as an argument to another function. The receiving function can then invoke this function as needed. Callback functions are…
  - [Callback Functions](https://www.php.net/manual/en/language.types.callable.php)
- **Arrow Functions** `(layout)`
  - Arrow functions provide a more concise syntax to create anonymous functions. The feature enthusiastically borrowed from modern Javascript significantly improves PHP's functional p…
  - [Arrow Functions](https://www.php.net/manual/en/functions.arrow.php)
- **Recursion** `(layout)`
  - Recursion is a technique where a function calls itself to solve a smaller version of the same problem. Each recursive call must move toward a base case that stops the recursion. P…
  - [Functions - Recursion](https://www.php.net/manual/en/language.functions.php)
- **Variadic Functions** `(layout)`
  - Variadic functions accept a variable number of arguments using the `...` spread operator in the parameter list, like `function sum(...$numbers)`. All extra arguments are collected…
  - [Variadic Functions](https://www.php.net/manual/en/functions.arguments.php#functions.variable-arg-list)

## 7. HTTP Methods

HTTP defines methods that indicate the intended action for a request. GET retrieves data, POST submits data, PUT replaces a resource, PATCH updates part of a resource, and DELETE removes a resource. PHP primarily handles GET and POST natively through superglo…

  - [HTTP Methods](https://www.php.net/manual/en/reserved.variables.server.php)

- **$_GET** `(layout)`
  - `$_GET` contains variables passed to the script via URL query parameters. For a URL like `page.php?id=5&lang=en`, `$_GET['id']` returns `5`. Query string data should always be val…
  - [$_GET](https://www.php.net/manual/en/reserved.variables.get.php)
- **$_POST** `(layout)`
  - `$_POST` holds variables submitted through an HTTP POST request, typically from HTML forms with `method="post"`. Unlike GET data, POST data is not visible in the URL. It is used f…
  - [$_POST](https://www.php.net/manual/en/reserved.variables.post.php)
- **$_REQUEST** `(layout)`
  - `$_REQUEST` merges the contents of `$_GET`, `$_POST`, and `$_COOKIE` into a single superglobal array. Because it combines multiple sources, it is less predictable and generally av…
  - [$_REQUEST](https://www.php.net/manual/en/reserved.variables.request.php)

## 8. Form Processing

Form processing in PHP involves reading submitted input from `$_GET` or `$_POST`, validating and sanitizing the values, and then performing an action such as saving to a database or sending an email. The Post/Redirect/Get (PRG) pattern is commonly used to pre…

  - [HTML Form Processing](https://www.php.net/manual/en/tutorial.forms.php)

*No subtopics.*

## 9. File Uploads

PHP handles file uploads through the `$_FILES` superglobal, which contains metadata about each uploaded file including its name, type, size, temporary path, and error code. Files are moved from the temp directory to a permanent location using `move_uploaded_f…

  - [File Uploads](https://www.php.net/manual/en/features.file-upload.php)

*No subtopics.*

## 10. State Management

HTTP is stateless, so PHP uses sessions and cookies to maintain state between requests. Sessions store data on the server and identify the user with a session ID sent in a cookie. Cookies store small pieces of data directly in the browser. Together they enabl…

  - [setcookie](https://php.net/manual/en/function.setcookie.php)

- **Cookies**
  - Cookies are small key-value strings stored in the user's browser and sent with every request to the matching domain. PHP sets cookies with `setcookie()` and reads them through `$_…
  - [Cookies](https://www.php.net/manual/en/features.cookies.php)
- **Sessions**
  - Sessions store user data on the server across multiple requests. A session is started with `session_start()`, and data is stored in the `$_SESSION` superglobal. PHP sends the sess…
  - [Sessions](https://www.php.net/manual/en/book.session.php)
- **Input Validation** `(layout)`
  - Input validation checks that user-supplied data conforms to expected formats and constraints before processing it. PHP's `filter_var()` function supports filters for emails, URLs,…
  - [Input Validation](https://www.php.net/manual/en/book.filter.php)

## 11. OOP Fundamentals

Object-Oriented Programming (OOP) in PHP organizes code around classes and objects. A class defines properties and methods; an object is an instance of a class. OOP enables encapsulation, inheritance, and polymorphism, making large codebases easier to organiz…

  - [OOP](https://php.net/manual/en/language.oop5.basic.php)

- **Classes and Objects**
  - PHP supports object-oriented programming, offering a multi-paradigm way of coding through classes and objects. A class is like a blueprint for creating objects that encapsulate al…
  - [Classes](https://www.php.net/manual/en/language.oop5.php)
- **Constructor / Destructor**
  - The constructor (`__construct`) is a special method called automatically when an object is instantiated. It initializes the object's properties. The destructor (`__destruct`) runs…
  - [PHP Constructors and Destructors](https://www.php.net/manual/en/language.oop5.decon.php)
- **Properties and Methods**
  - Properties are variables defined within a class that hold an object's state. Methods are functions defined within a class that define its behavior. Both can be `public`, `protecte…
  - [Properties and Methods](https://www.php.net/manual/en/language.oop5.properties.php)
- **Access Specifiers**
  - Access specifiers, also known as access modifiers, in PHP are keywords used in the class context which define the visibility and accessibility of properties, methods and constants…
  - [Access Specifiers & Visibility](https://www.php.net/manual/en/language.oop5.visibility.php)
- **Static Methods and Properties**
  - Static members belong to the class itself rather than to any instance. They are declared with the `static` keyword and accessed using `ClassName::method()` or `self::`. Static pro…
  - [Static Methods and Properties](https://www.php.net/manual/en/language.oop5.static.php)
- **Polymorphism** `(layout)`
  - Polymorphism allows different classes to be used through a common interface while each provides its own implementation. In PHP, this is achieved through method overriding and inte…
  - [Polymorphism](https://www.phptutorial.net/php-oop/php-polymorphism/)
- **Inheritance**
  - Inheritance allows a class to extend another class, inheriting its properties and methods. The child class uses `extends` and can override parent methods or add new ones. PHP supp…
  - [Inheritance](https://www.php.net/manual/en/language.oop5.inheritance.php)

## 12. PHP-FIG

PHP-FIG, also known as the PHP Framework Interoperability Group, is a vital part of PHP's ecosystem. This group has the main goal of creating PHP standards that promote interoperability among PHP frameworks, libraries, and other pieces of PHP based software.…

  - [PHP FIG](https://www.php-fig.org/psr/)

- **Magic Methods** `(layout)`
  - Magic methods are special PHP methods with double-underscore prefixes that are triggered automatically in response to specific events. Common ones include `__construct`, `__toStri…
  - [Magic Methods](https://www.php.net/manual/en/language.oop5.magic.php)
- **Dependency Injection** `(layout)`
  - Dependency injection (DI) is a design pattern where a class receives its dependencies from outside rather than creating them internally. This makes classes easier to test and redu…
  - [Understand Dependency Injection in PHP](https://php-di.org/doc/understanding-di.html)
- **Type Declarations** `(layout)`
  - Type declarations specify the expected types for function parameters, return values, and class properties. PHP supports scalar types (`int`, `string`, `bool`, `float`), compound t…
  - [Type Declarations](https://www.php.net/manual/en/language.types.declarations.php)
- **PSR Standards**
  - PSR (PHP Standard Recommendations) are specifications published by PHP-FIG that define common interfaces and conventions for PHP projects. Key PSRs include PSR-4 (autoloading), PS…
  - [PSR Standards](https://www.php-fig.org/psr/)
- **Profiling Techniques** `(layout)`
  - Profiling identifies which parts of a PHP application consume the most time or memory. Xdebug's profiler generates cachegrind files visualized with tools like KCachegrind. Blackfi…
  - [Xdebug Profiler](https://xdebug.org/docs/profiler)
- **Caching Strategies** `(layout)`
  - Caching Strategies are integral to Performance Optimization in PHP. Caching minimizes server load and enhances application speed by temporarily storing results of expensive operat…
  - [Opcache](https://www.php.net/manual/en/book.opcache.php)

## 13. Style Tools

Style Tools in PHP are primarily coding standard tools that help maintain a consistent coding style throughout your PHP project. PHP\_CodeSniffer is a popular tool in this category. It tokenizes PHP, JavaScript, and CSS files and detects violations of a defin…

  - [PHP_CodeSniffer](https://github.com/PHPCSStandards/PHP_CodeSniffer/)
  - [PHP code quality tools](https://www.jetbrains.com/help/phpstorm/php-code-quality-tools.html)

- **PHPUnit** `(layout)`
  - PHPUnit is the de facto testing framework for PHP. It supports unit tests, integration tests, and test doubles (mocks, stubs, fakes). Test classes extend `PHPUnit\Framework\TestCa…
  - [PHP Unit](https://phpunit.de/getting-started/phpunit-7.html)
- **Pest** `(layout)`
  - Pest is a modern PHP testing framework built on top of PHPUnit. It offers a more expressive, function-based syntax that reduces boilerplate and improves readability. Pest supports…
  - [Pest](https://pestphp.com/)
  - [Pest Installation](https://pestphp.com/docs/installation)
- **PHP CodeSniffer** `(layout)`
  - PHP CodeSniffer is a tool used to ensure your PHP code adheres to a defined coding standard. It works by tokenizing your code and detecting violations of a pre-configured set of r…
  - [PHP_CodeSniffer](https://github.com/PHPCSStandards/PHP_CodeSniffer/)
- **PHP CS Fixer** `(layout)`
  - PHP CS Fixer automatically reformats PHP code to comply with coding standards. It supports PSR standards and allows custom rule configurations. Unlike PHP_CodeSniffer, its primary…
  - [CS Fixer](https://cs.symfony.com/)

## 14. Static Analysis

Static analysis examines PHP code for errors, type inconsistencies, and potential bugs without executing it. Tools analyze the codebase and report issues like undefined variables, incorrect method calls, or type mismatches. Static analysis catches bugs early…

  - [PHP Stan](https://phpstan.org/)
  - [PHP Stan - Getting Started](https://phpstan.org/user-guide/getting-started)

- **PHPStan**
  - PHPStan is a static analysis tool for PHP that finds bugs by analyzing types and logic without running the code. It operates on configurable strictness levels (0–9), with higher l…
  - [PHP Stan](https://phpstan.org/user-guide/getting-started)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Output and Debugging

- **Basic PHP Syntax**
  - PHP syntax is generally considered similar to C-style syntax, where code blocks are defined with curly braces, variables start with a dollar sign ($), and statements end with a se…
- **Variables and Scope**
  - Variables in PHP are declared with a `$` prefix and hold values of any type. Scope determines where a variable is accessible: variables defined outside a function are global and n…
- **Data Types**
  - PHP supports several data types: integers, floats, strings, booleans, arrays, objects, NULL, and resources. The language is loosely typed, so PHP will automatically convert types…
- **Casting Data Types**
  - Type casting in PHP converts a value from one type to another. You cast explicitly by placing the target type in parentheses before the value, like `(int)$value`. PHP also perform…
- **echo**
  - `echo` outputs one or more strings to the browser or command line. It is a language construct, not a function, so parentheses are optional. `echo` can accept multiple comma-separa…
- **print**
  - The 'print' statement in PHP is an in-built function used for outputting one or more strings. Unlike 'echo', it is not a language construct and has a return value. However, it is…
- **var_dump**
  - `var_dump()` outputs the type and value of one or more variables. For arrays and objects, it recursively displays the structure and types of all nested values. It is primarily use…
- **print_r**
  - The print\_r function in PHP is used to print human-readable information about a variable, ranging from simple values to more complex, multi-dimensional arrays and objects. It's e…
- **Constants**
  - Constants are identifiers for fixed values that cannot be changed during script execution. They are defined using `define()` or the `const` keyword. Unlike variables, constants do…

### Local Server

- **MAMP**
  - MAMP (Mac, Apache, MySQL, PHP) is a local server environment designed for macOS, though a Windows version also exists. It packages Apache or Nginx, MySQL, and PHP together and pro…
- **if/else**
  - The `if/else` structure executes a block of code when a condition is true and a different block when it is false. `elseif` adds additional conditions to check in sequence. PHP als…
- **switch**
  - The `switch` statement compares a single expression against multiple possible values using `case` labels. PHP uses loose comparison (`==`) in switch cases. Each case should end wi…
- **match**
  - The `match` expression works like `switch` but uses strict comparison (`===`) and returns a value rather than executing statements. Each arm maps one or more conditions to an expr…
- **Null Coalescing Operator**
  - The Null Coalescing Operator (??) in PHP is a simple and useful tool for handling variables that might not be set. It allows developers to provide a default value when the variabl…

### Include and Require Files

- **require**
  - `require` includes and evaluates a specified PHP file. If the file is not found, PHP throws a fatal error and halts execution. It is used when the included file is mandatory for t…
- **require_once**
  - `require_once` works like `require` but checks whether the file has already been included and skips it if so. This prevents duplicate declarations of classes, functions, or consta…
- **include**
  - `include` inserts the contents of another PHP file into the current script. If the file is not found, PHP emits a warning but continues execution. It is appropriate when the inclu…
- **include_once**
  - `include_once` works like `include` but skips inclusion if the file has already been loaded. It avoids redeclaring functions or classes when the same file is referenced multiple t…
- **Reading Files**
  - PHP reads file contents using functions like `file_get_contents()` for reading the entire file as a string, and `fopen()` with `fread()` for reading in chunks. `file()` reads a fi…
- **Writing Files**
  - PHP writes to files using `file_put_contents()` for simple writes or `fopen()` with `fwrite()` for more control. The `FILE_APPEND` flag appends to an existing file instead of over…

### Super Global Variables

- **$_SERVER**
  - `$_SERVER` is a superglobal array containing information about the server environment and the current HTTP request. Common entries include `$_SERVER['REQUEST_METHOD']`, `$_SERVER[…

### File Operations

- **CSV Processing**
  - PHP handles CSV files using `fgetcsv()` to read rows as arrays and `fputcsv()` to write arrays as CSV lines. For reading an entire CSV into memory, `array_map('str_getcsv', file($…
- **JSON Processing**
  - PHP encodes data to JSON with `json_encode()` and decodes JSON strings with `json_decode()`. `json_decode()` returns an object by default or an associative array when the second a…
- **File Permissions**
  - File permissions control who can read, write, or execute a file. PHP uses `chmod()` to set permissions programmatically and `fileperms()` to read them. On Unix-based systems, perm…
- **XML Processing**
  - PHP processes XML using two main approaches: SimpleXML for straightforward access to XML data as objects, and the DOM extension for full programmatic control over the document tre…
- **SQL Injection**
  - SQL injection occurs when unvalidated user input is interpolated directly into a SQL query, allowing attackers to manipulate the query. The fix is to use prepared statements with…
- **CSRF Protection**
  - Cross-Site Request Forgery (CSRF) tricks authenticated users into submitting unintended requests. The standard defense is generating a unique, unpredictable token per session, emb…

### Basics of Security

- **XSS Prevention**
  - Cross-Site Scripting (XSS) occurs when untrusted data is rendered in the browser as executable script. The primary defense in PHP is escaping output with `htmlspecialchars()` when…
- **Auth Mechanisms**
  - When you are developing PHP application, security should always be a top priority and authentication mechanism forms it's very core. It ensures proper establishing of user identit…
- **Password Hashing**
  - PHP provides `password_hash()` to securely hash passwords using bcrypt or Argon2. The resulting hash includes the algorithm, cost factor, and salt, so no separate salt storage is…
- **Sanitization Techniques**
  - Sanitization removes or encodes unsafe characters from user input before using it in output, queries, or commands. PHP provides `htmlspecialchars()` to escape HTML, `strip_tags()`…

### Advanced Database Techniques

- **Object-Relational Mapping (ORM)**
  - An ORM maps database tables to PHP classes and rows to objects, allowing you to interact with the database using object-oriented code instead of raw SQL. Doctrine is the most wide…
- **Database Transactions**
  - Database transactions in PHP refer to a unit of work performed within a database system, which is treated in a coordinated manner. This technique is vital when dealing with critic…
- **Connection Pooling**
  - Connection pooling reuses existing database connections instead of opening a new connection for each request. PHP itself is stateless per request, so persistent connections (`PDO:…
- **Performance Optimization**
  - PHP performance optimization focuses on reducing response time and server load. Common approaches include using opcode caching with OPcache, reducing database queries, leveraging…
- **Database Migrations**
  - Database migrations are versioned scripts that define incremental changes to a database schema, such as creating tables, adding columns, or modifying indexes. They allow teams to…
- **Interfaces**
  - Interfaces define a contract of methods that implementing classes must provide. A class can implement multiple interfaces, unlike inheritance which is limited to a single parent.…
- **Traits**
  - Traits are a mechanism for code reuse in single-inheritance languages like PHP. A trait defines methods that can be inserted into any class using the `use` keyword. A class can us…
- **Namespaces**
  - Namespaces organize PHP code into logical groups and prevent naming conflicts between classes, functions, and constants in different libraries. They are declared with the `namespa…

### Database Connectivity

- **Database Connectivity > PDO**
  - PDO (PHP Data Objects) is a database abstraction layer that provides a consistent interface for connecting to multiple database types, including MySQL, PostgreSQL, and SQLite. It…
- **Database Connectivity > MySQLi**
  - MySQLi is a MySQL-specific database extension that offers both procedural and object-oriented APIs. Like PDO, it supports prepared statements and bound parameters. MySQLi provides…
- **Abstract classes**
  - Abstract classes in PHP are those which cannot be instantiated on their own. They are simply blueprints for other classes, providing a predefined structure. By declaring a class a…

### Popular Frameworks

- **Yii**
  - Yii is a high-performance PHP framework suited for developing large-scale web applications. It uses a component-based architecture and includes built-in support for caching, authe…
- **Symfony**
  - Symfony is a mature PHP framework and a collection of reusable components. It follows MVC conventions and emphasizes flexibility through dependency injection, event dispatchers, a…

### Package Management

- **Composer**
  - Composer is the standard dependency manager for PHP. It reads a `composer.json` file to resolve and download packages from Packagist, records exact installed versions in `composer…
- **Packagist**
  - Packagist is the primary package repository for PHP, providing a service for hosting and distributing PHP package dependencies. Developers can use it to upload their PHP packages…
- **Autoloading**
  - Autoloading automatically loads PHP class files when they are first used, without requiring manual `include` or `require` calls. PHP's `spl_autoload_register()` registers a custom…
- **Guzzle**
  - Guzzle is a PHP HTTP client that simplifies making HTTP requests in PHP. It provides a straightforward and powerful way to send HTTP requests. Guzzle can simplify your life if you…

### External Integrations

- **cURL**
  - cURL is a library for making HTTP and other protocol requests from PHP. The `curl_*` functions allow you to send GET and POST requests, set headers, handle authentication, and fol…
- **Executing System Commands**
  - PHP can run shell commands using functions like `exec()`, `shell_exec()`, `system()`, and `passthru()`. Each differs in how it captures and returns output. User input must never b…

### Debugging Tools

- **Psalm**
  - Psalm is a static analysis tool developed by Vimeo that focuses on type safety in PHP. It uses PHPDoc annotations and native type hints to infer and check types across the codebas…
- **Phan**
  - Phan is a static analysis tool specially made for PHP language, greatly useful in catching common issues in the code before execution. It can analyze the syntax and behaviors in P…
- **Xdebug**
  - Xdebug is the most widely used PHP debugging and profiling extension. It supports step debugging via the DAP protocol, integrating with editors like VS Code and PhpStorm. Xdebug a…
- **Zend Debugger**
  - Zend Debugger is a PHP extension that enables remote debugging of PHP applications, typically within Zend-based development environments. It allows step-by-step execution, variabl…
- **Apache**
  - Apache is a popular web server that can efficiently host PHP applications. Apache integrates well with PHP, using its `mod_php` module, providing a stable and consistent environme…

### System Interactions

- **Process Control**
  - PHP can manage processes using the PCNTL extension, which provides functions for forking, signaling, and waiting on child processes. Process control is used in CLI scripts and lon…
- **Environment Variables**
  - Environment variables are key-value pairs set in the server environment and accessed in PHP via `$_ENV`, `getenv()`, or `$_SERVER`. They are the standard way to separate configura…
- **Configuration Files**
  - Configuration files are critical for PHP applications because they help manage dynamic settings like database connection information, error reporting, and many other PHP settings…

### Performance Optimization

- **Memory Management**
  - PHP allocates and frees memory automatically, but developers can influence it. The `memory_limit` directive in `php.ini` caps memory per request. Unset large variables with `unset…
- **Configuration Tuning**
  - PHP's behavior is controlled through `php.ini` settings covering memory limits, execution timeouts, error reporting, upload sizes, and more. Tuning these settings for production i…
- **Opcode Caching**
  - Opcode caching stores the compiled bytecode of PHP scripts in memory so subsequent requests skip the parsing and compilation step. OPcache is the built-in PHP opcode cache and is…
- **PHP-FPM**
  - PHP-FPM (FastCGI Process Manager) is an alternative PHP FastCGI implementation designed for high-traffic sites. It manages a pool of worker processes that handle incoming requests…

### Web Servers

- **Nginx**
  - Nginx is a high-performance web server and reverse proxy commonly used to serve PHP applications via PHP-FPM using the FastCGI protocol. It handles static file serving efficiently…
