# Node.js Developer

**Track:** `nodejs`
**Type:** skill
**Source stats:** 113 content boxes, 37 content edges, 11 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to Node.js

Node.js is a runtime environment that lets you run JavaScript on the server side. It is built on Chrome's V8 JavaScript engine and uses an event-driven, non-blocking I/O model. It is widely used to build web servers, APIs, and command-line tools.

  - [Node.js](https://nodejs.org/en/)
  - [Node.js Documentation](https://nodejs.org/en/docs/)

- **What is Node.js?** *[Beginner Topics / start with these]*
  - Node.js is a cross-platform, open-source JavaScript runtime that executes code outside of a browser. It was created by Ryan Dahl in 2009 to allow JavaScript to be used for server-…
  - [Node.js](https://nodejs.org/en/about/)
  - [Node.js - Getting Started](https://nodejs.org/en/learn/getting-started/introduction-to-nodejs)
  - [What is Node.js?](https://www.youtube.com/watch?v=uVwtVBpw7RQ)
  - +1 more
- **Why use Node.js?** *[Beginner Topics / start with these]*
  - Node.js is a good choice when you need high-throughput, real-time applications like chat servers, APIs, or streaming services. Its non-blocking architecture means it can handle ma…
  - [Learn Node.js](https://nodejs.org/en/learn/getting-started/introduction-to-nodejs)
  - [Why Choose Node.js?](https://medium.com/selleo/why-choose-node-js-b0091ad6c3fc)
  - [5 Reasons to Choose Node.js](https://www.bitovi.com/blog/5-reasons-to-choose-nodejs)
- **History of Node.js** *[Beginner Topics / start with these]*
  - Node.js was first released in 2009 by Ryan Dahl, who wanted a way to build scalable network applications using JavaScript. The project was eventually forked in 2014 to create io.j…
  - [Rising Stack - History of Node.js on a Timeline](https://blog.risingstack.com/history-of-node-js/)
  - [SAP Press - How Did Node.js Come About?](https://blog.sap-press.com/how-did-node.js-come-about)
  - [Node.js: The Documentary | An Origin Story](https://youtu.be/LB8KwiiUGy0)
- **Node.js vs Browser** *[Beginner Topics / start with these]*
  - Node.js and the browser both run JavaScript but in different environments with different APIs. The browser provides access to the DOM, window, and browser-specific APIs, while Nod…
  - [Differences between Node.js and the Browser](https://nodejs.org/en/learn/getting-started/differences-between-nodejs-and-the-browser/)
- **Running Node.js Code** *[Beginner Topics / start with these]*
  - You can run Node.js code from the terminal using the `node` command followed by a filename. For quick experiments, Node.js also includes a REPL (Read-Eval-Print Loop) that lets yo…
  - [Run Node.js from Command Line](https://nodejs.org/en/learn/command-line/run-nodejs-scripts-from-the-command-line/)
- **npx** *[Beginner Topics / start with these]* `(layout)`
  - npx is a tool that comes with npm and lets you run Node.js packages without installing them globally. It downloads and executes the package in a temporary environment, which is us…
  - [npx](https://docs.npmjs.com/cli/commands/npx/)
  - [Introduction to the npx Node.js Package Runner](https://medium.com/@maybekatz/introducing-npx-an-npm-package-runner-55f7d4bd282b)

## 2. Node.js Modules

We split our code into different files to maintain, organize and reuse code whenever possible. A module system allows us to split and include code and import code written by other developers whenever required. In simple terms, a module is nothing but a JavaSc…

  - [Modules: CommonJS modules](https://nodejs.org/api/modules.html#modules-commonjs-modules)
  - [CommonJS vs. ES Modules in Node.js](https://blog.logrocket.com/commonjs-vs-es-modules-node-js/)
  - [Modules in Node.js](https://www.youtube.com/watch?v=9Amxzvq5LY8&)

- **CommonJS vs ESM** *[Beginner Topics / start with these]* `(layout)`
  - CommonJS and ES (EcmaScript) are module systems used in Node. CommonJS is the default module system. However, a new module system was recently added to NodeJS - ES modules. Common…
  - [CommonJS vs ESM](https://blog.logrocket.com/commonjs-vs-es-modules-node-js/)
  - [Using CommonJS](https://www.javascripttutorial.net/nodejs-tutorial/nodejs-modules/)
  - [Using ES Modules](https://blog.logrocket.com/es-modules-in-node-today/)
  - +2 more
- **ESM** *[Beginner Topics / start with these]* `(layout)`
  - ESM (ECMAScript Modules) is a standardized module system in JavaScript that allows for the organized, maintainable, and reusable structuring of code. It uses import and export sta…
  - [ESM Documentation](https://nodejs.org/api/esm.html)
- **Creating & Importing** *[Beginner Topics / start with these]* `(layout)`
  - Creating a module means writing JavaScript in a file and exporting the parts you want to share. Importing means pulling those exports into another file using `require()` in Common…
  - [CommonJS vs ESM in Node.js](https://blog.logrocket.com/commonjs-vs-es-modules-node-js/)
  - [Modules and Imports in Node.js](https://reflectoring.io/nodejs-modules-imports/)
  - [Creating a Module in Node.js](https://www.youtube.com/watch?v=Cxo4UKpHv5s)
- **global keyword** *[Beginner Topics / start with these]* `(layout)`
  - In browsers, the top-level scope is the global scope, and its global object is called the `window` object. Within the browser, `var something` will define a new global variable in…
  - [global Keyword in Node.js](https://nodejs.org/api/globals.html#global)
  - [What is the 'global' object in NodeJS](https://stackoverflow.com/questions/43627622/)
  - [What is Global Object?](https://www.youtube.com/watch?v=jn8PZNBmKm0)
  - +1 more

## 3. npm

npm (Node Package Manager) is the default package manager for Node.js. It lets you install, update, and manage third-party libraries and tools for your project. npm also provides a registry at npmjs.com where developers publish and share their packages.

  - [NPM Documentation](https://docs.npmjs.com/)
  - [What is npm?](https://nodejs.org/en/learn/getting-started/an-introduction-to-the-npm-package-manager)
  - [NPM Crash Course](https://www.youtube.com/watch?v=jHDhaSSKmB0)

- **Semantic Versioning** *[Beginner Topics / start with these]* `(layout)`
  - Semantic versioning (SemVer) is a versioning convention used by npm packages. Version numbers follow the format MAJOR.MINOR.PATCH, where breaking changes increment the major numbe…
  - [Semver.org](https://semver.org/)
  - [Medium - Understanding Semantic Versioning](https://medium.com/codex/understanding-semantic-versioning-a-guide-for-developers-dad5f2b70583)
  - [Devopedia - Semver](https://devopedia.org/semantic-versioning)
- **Event Emitter** *[Intermediate Topics / pick these next]* `(layout)`
  - In Node.js, an event can be described simply as a string with a corresponding callback. An event can be "emitted" (or, in other words, the corresponding callback be called) multip…
  - [What are Event Emitters?](https://nodejs.org/en/learn/asynchronous-work/the-nodejs-event-emitter)
  - [Using Event Emitters in Node.js](https://www.digitalocean.com/community/tutorials/using-event-emitters-in-node-js)

## 4. Error Handling

Error handling is a way to find bugs and solve them as quickly as humanly possible. The errors in Node.js can be either operation or programmer errors. Read the articles linked below to understand how to handle different types of errors in Node.js

  - [Node.js Error Handling Best Practices](https://sematext.com/blog/node-js-error-handling)
  - [Error handling in Node.js](https://blog.logrocket.com/error-handling-node-js/)

- **System Errors** *[Beginner Topics / start with these]* `(layout)`
  - System errors occur when Node.js interacts with the underlying operating system and the operation fails. Examples include trying to read a file that does not exist or a network co…
  - [Node.js Errors](https://nodejs.org/api/errors.html#errors_class_systemerror)
  - [16 Common Errors in Node.js and How to Fix Them](https://betterstack.com/community/guides/scaling-nodejs/nodejs-errors/)

## 5. Async Programming

Asynchronous APIs let an operation complete later while other JavaScript continues to run. Declaring a function `async` does not move its code onto a background thread: it runs synchronously until it reaches an `await`, which suspends that function. Promises…

  - [Introduction to Async JS](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous/Introducing/)
  - [Asynchronous Vs Synchronous Programming](https://www.youtube.com/watch?v=Kpn2ajSa92c)

- **Event Loop** *[Advanced Topics / pick these at last]* `(layout)`
  - The Event Loop is one of the most critical aspects of Node.js. Why is this so important? Because it explains how Node.js can be asynchronous and have non-blocking I/O, it explains…
  - [The Node.JS Event Loop](https://nodejs.org/learn/asynchronous-work/event-loop-timers-and-nexttick)
  - [Don't Block the Event Loop](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop)
  - [JavaScript Visualized: Event Loop](https://dev.to/lydiahallie/javascript-visualized-event-loop-3dif)
  - +1 more

## 6. Working with Files

You can programmatically manipulate files in Node.js with the built-in `fs` module. The name is short for “file system,” and the module contains all the functions you need to read, write, and delete files on the local machine.

  - [File System Module](https://nodejs.org/docs/latest/api/fs.html)
  - [How To Work with Files using the fs Module in Node.js](https://www.digitalocean.com/community/tutorials/how-to-work-with-files-using-the-fs-module-in-node-js)

- **process.cwd()** *[Beginner Topics / start with these]*
  - `process.cwd()` returns the current working directory of the Node.js process, which is the directory from which the script was launched. Unlike `__dirname`, it reflects the shell'…
  - [process.cwd()](https://nodejs.org/api/process.html#processcwd)
  - [What's the difference between process.cwd() vs __dirname?](https://stackoverflow.com/questions/9874382/whats-the-difference-between-process-cwd-vs-dirname)
- **path module** *[Beginner Topics / start with these]*
  - The `path` module provides utilities for working with file and directory paths. It's built-in to Node.js core and can simply be used by requiring it.
  - [Path Documentation](https://nodejs.org/api/path.html)
  - [Learn Node.js File Paths](https://nodejs.org/en/learn/manipulating-files/nodejs-file-paths)
  - [Path Module in Node.js](https://youtu.be/j95Lwxvi9JY)
- **fs module** *[Beginner Topics / start with these]*
  - File System or `fs` module is a built in module in Node that enables interacting with the file system using JavaScript. All file system operations have synchronous, callback, and…
  - [fs module](https://nodejs.org/api/fs.html)
  - [Using fs](https://www.youtube.com/watch?v=ZySsdm576wE)
- **glob** *[Beginner Topics / start with these]* `(layout)`
  - `glob` is an npm package for matching files using shell-style wildcard patterns. For example, `**/*.js` matches all JavaScript files in all subdirectories. It is used in build too…
  - [NPM Glob](https://www.npmjs.com/package/glob)
- **globby** *[Beginner Topics / start with these]* `(layout)`
  - `globby` is a modern alternative to `glob` that supports promises and multiple patterns at once. It builds on top of `fast-glob` and provides a cleaner API. It is used when you ne…
  - [NPM Globby](https://www.npmjs.com/package/globby)
  - [GitHub Globby](https://github.com/sindresorhus/globby)

## 7. Command Line Applications

Command Line Applications are applications that can be run from the command line. They are also called CLI (Command Line Interface) applications. Users can interact with clients entirely by terminal commands. They are very useful for automation and building t…

  - [Build a Command Line Application with Node.js](https://developer.okta.com/blog/2019/06/18/command-line-app-with-nodejs)
  - [5-Minute Node.js CLI Project](https://www.youtube.com/watch?v=_oHByo8tiEY)

- **Exiting / Exit Codes** *[Beginner Topics / start with these]*
  - When a Node.js process finishes, it exits with a numeric exit code that signals whether it succeeded or failed. An exit code of `0` means success; any non-zero code indicates an e…
  - [Exit Documentation](https://nodejs.org/api/process.html#event-exit)
  - [How to Exit a Process in Node.js](https://betterstack.com/community/questions/how-to-exit-in-node-js/)

## 8. Building Consuming Apis
*Beginner Topics / start with these*

Building & Consuming APIs Node.js is commonly used to build HTTP APIs that other clients consume, as well as to consume external APIs from within your application. Building an API involves defining routes, handling requests, and returning responses. Consuming…

  - [What is an API?](https://aws.amazon.com/what-is/api/)
  - [What is an API (in 5 minutes)](https://youtu.be/ByGJQzlzxQg?si=9EB9lgRvEOgt3xPJ)

*No subtopics.*

## 9. Keep App Running
*Beginner Topics / start with these*

In Node.js, you need to restart the process to make changes take effect. This adds an extra step to your workflow. You can eliminate this extra step by using `nodemon` to restart the process automatically. Since Node.js 18.11.0, you can run Node with the `--w…

- **--watch**
  - The `--watch` flag in Node.js is a powerful feature introduced in Node.js version 19 that enables automatic reloading of your Node.js application whenever changes are detected in…
  - [Node.js CLI](https://nodejs.org/api/cli.html)
  - [Node.js --watch Docs](https://nodejs.org/api/cli.html#--watch)
  - [Medium - Watch Mode](https://medium.com/@khaled.smq/built-in-nodejs-watch-mode-52ffadaec8a8)
- **Nodemon**
  - In Node.js, you need to restart the process to make changes take effect. This adds an extra step to your workflow. You can eliminate this extra step by using nodemon or PM2 to res…
  - [Nodemon](https://nodemon.io/)
  - [PM2](https://pm2.keymetrics.io/docs/usage/quick-start/)
  - [How To Restart Your Node.js Apps Automatically with nodemon](https://www.digitalocean.com/community/tutorials/workflow-nodemon)

## 10. Template Engines
*Beginner Topics / start with these*

Template engines allow you to generate HTML dynamically by combining HTML structure with data. In Node.js, they are used in server-side rendered applications to produce HTML pages on the server before sending them to the client. Common template engines includ…

  - [Getting Started with Pug](https://pugjs.org/api/getting-started.html)
  - [Handlebars Package](https://www.npmjs.com/package/handlebars)
  - [EJS Package](https://www.npmjs.com/package/ejs)

- **EJS**
  - EJS is a template language or engine that allows you to generate HTML markup with pure JavaScript. And this is what makes it perfect for Nodejs applications. In simple words, the…
  - [EJS Documentation](https://ejs.co/#docs)
  - [EJS Package](https://www.npmjs.com/package/ejs)
  - [Try EJS Online](https://ionicabizau.github.io/ejs-playground/)
  - +1 more
- **Pug**
  - Pug is a JavaScript template engine. It is a high-performance template engine heavily influenced by Haml and implemented with JavaScript for Node.js and browsers. Pug was formerly…
  - [Getting started with PugJs](https://pugjs.org/api/getting-started.html)
  - [Pug.js tutorial](https://zetcode.com/javascript/pugjs/)
  - [Node.js + Express - Tutorial - PugJS Templating Engine](https://www.youtube.com/watch?v=DSp9ExFw3Ig)
- **Marko**
  - Marko is a fast and lightweight HTML-based templating engine that compiles templates to CommonJS modules and supports streaming, async rendering, and custom tags. It is HTML re-im…
  - [Marko Documentation](https://markojs.com/docs/introduction/getting-started)

## 11. What is Database
*Beginner Topics / start with these*

A database is an organized collection of structured information, or data, typically stored electronically in a computer system. A database is usually controlled by a database management system (DBMS).

  - [What is Database?](https://en.wikipedia.org/wiki/Database)
  - [What is Database - AWS](https://aws.amazon.com/what-is/database/)

*No subtopics.*

## 12. Testing
*Beginner Topics / start with these*

Software testing is the process of verifying that what we create is doing exactly what we expect it to do. The tests are created to prevent bugs and improve code quality. The two most common testing approaches are unit testing and end-to-end testing. In the f…

  - [Vitest](https://vitest.dev/)
  - [Jest](https://jest.io)
  - [Software Testing](https://en.wikipedia.org/wiki/Software_testing)

- **Vitest**
  - Vitest is a Vite-native unit testing framework that's Jest-compatible. Vitest is a powerful testing library built on top of Vite that is growing in popularity. You can use Vitest…
  - [Vitest](https://vitest.dev/)
  - [Vitest Documentation](https://vitest.dev/guide/)
- **node:test**
  - `node:test` is Node.js's built-in test runner, added in version 18. It provides a simple API for writing and running tests without any additional dependencies. For projects that w…
  - [Test Runner API Docs](https://nodejs.org/api/test.html)
  - [Node.js Test Runner](https://nodejs.org/en/learn/test-runner/using-test-runner)
- **Cypress**
  - Cypress is an end-to-end testing framework designed for web applications. It runs tests directly in the browser and provides a visual test runner for debugging. It is primarily us…
  - [Cypress](https://www.cypress.io/)
  - [Cypress Documentation](https://docs.cypress.io/)
- **Playwright**
  - Playwright is a browser automation and end-to-end testing tool developed by Microsoft. It supports multiple browsers (Chromium, Firefox, WebKit) and allows you to write tests that…
  - [Playwright](https://playwright.dev/)
  - [Playwright Docs](https://playwright.dev/docs/getting-started-vscode)
  - [Getting Started with Playwright](https://learn.microsoft.com/en-us/shows/getting-started-with-end-to-end-testing-with-playwright/)

## 13. Node.js Logging
*Beginner Topics / start with these*

**Logging** is an essential part of understanding the complete application life cycle of the `Node.js` application. We can much more easily and quickly fix errors by looking at logs throughout the development process, from creating to debugging to designing n…

  - [Node.js Logging](https://stackify.com/node-js-logging/)
  - [Logging best practices](https://blog.appsignal.com/2021/09/01/best-practices-for-logging-in-nodejs.html)

- **Winston**
  - winston is designed to be a simple and universal logging library with support for multiple transports. A transport is essentially a storage device for your logs. Each winston logg…
  - [winston](https://github.com/winstonjs/winston?tab=readme-ov-file#readme)
  - [A Complete Guide to Winston Logging in Node.js](https://betterstack.com/community/guides/logging/how-to-install-setup-and-use-winston-and-morgan-to-log-node-js-applications/)
- **Morgan**
  - Morgan is a NodeJS and express.js middleware to log the HTTP request and error, simplifying the debugging process. It provides flexibility in defining the format of log messages a…
  - [morgan package](https://www.npmjs.com/package/morgan)
  - [How to Use Morgan | DigitalOcean](https://www.digitalocean.com/community/tutorials/nodejs-getting-started-morgan)

## 14. Keep your app running in Production
*Intermediate Topics / pick these next*

PM2 lets you run your nodejs scripts forever. In the event that your application crashes, PM2 will also restart it for you.

  - [Running Node.js Apps with PM2 (Complete Guide)](https://betterstack.com/community/guides/scaling-nodejs/pm2-guide/)

- **Pm2**
  - PM2 is a production process manager for Node.js applications with a built-in load balancer. It allows you to keep applications alive forever, to reload them without downtime and t…
  - [Pm2](https://pm2.keymetrics.io/)
  - [Pm2 Documentation](https://pm2.keymetrics.io/docs/usage/quick-start/)

## 15. Nodejs Threads
*Advanced Topics / pick these at last*

Node.js is a single-threaded language and gives us ways to work parallelly to our main process. Taking note of nowadays multicore system single threading is very memory efficient.

  - [Single Thread vs Child Process vs Worker Threads vs Cluster in Node.js](https://alvinlal.netlify.app/blog/single-thread-vs-child-process-vs-worker-threads-vs-cluster-in-nodejs)

- **Child Process**
  - The child\_process module gives the node the ability to run the child process, established through IPC (inter-process communication) by accessing operating system commands. The th…
  - [Child Process Docs](https://nodejs.org/api/child_process.html#child-process)
  - [Securing Node.js Against Command Injection](https://www.nodejs-security.com/blog/securing-your-nodejs-apps-by-analyzing-real-world-command-injection-examples)
- **Cluster** `(layout)`
  - The Cluster module allows you to easily create child processes that each runs simultaneously on their own single thread, to handle workloads among their application threads.
  - [Node.js Cluster](https://nodejs.org/api/cluster.html#cluster)

## 16. Streams
*Advanced Topics / pick these at last*

Streams in Node.js are objects that let you read or write data in chunks, rather than loading everything into memory at once. They are useful for handling large files, HTTP requests, or any data that comes in over time. There are four types: readable, writabl…

  - [Stream API Documentation](https://nodejs.org/api/stream.html)
  - [Understanding Streams in Node.js](https://nodesource.com/blog/understanding-streams-in-nodejs)
  - [Node.js Streams tutorial](https://www.youtube.com/watch?v=GlybFFMXXmQ)

*No subtopics.*

## 17. Debugging
*Intermediate Topics / pick these next*

Debugging is the process of identifying and fixing issues in a Node.js application. Node.js provides built-in debugging capabilities via the `--inspect` flag, which connects to Chrome DevTools. Effective debugging involves using breakpoints, inspecting variab…

  - [Node.js - Getting Started](https://nodejs.org/en/learn/getting-started/debugging)
  - [Wikipedia - What is Debugging?](https://en.wikipedia.org/wiki/Debugging)

- **Garbage Collection**
  - Memory management in JavaScript is performed automatically and invisibly to us. We create primitives, objects, functions… All that takes memory. The main concept of memory managem…
  - [JavaScript Garbage Collection](https://javascript.info/garbage-collection)
  - [Memory Management in JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_Management)
- **Memory Leaks**
  - Memory leaks are caused when your Node.js app’s CPU and memory usage increases over time for no apparent reason. In simple terms, a Node.js memory leak is an orphan block of memor…
  - [Memory Leaks in Node.js](https://sematext.com/blog/nodejs-memory-leaks/)
  - [Memory Leaks Causes](https://sematext.com/blog/nodejs-memory-leaks/#what-causes-them-common-node-js-memory-leaks)
  - [Memory Leaks Detectors](https://sematext.com/blog/nodejs-memory-leaks/#node-js-memory-leak-detectors)
- **node --inspect**
  - The `--inspect` flag starts the Node.js process with a debugging interface enabled. You can then connect to it using Chrome DevTools or a compatible IDE like VS Code to set breakp…
  - [Debugging Node.js with Chrome DevTools](https://medium.com/@paul_irish/debugging-node-js-nightlies-with-chrome-devtools-7c4a1b95ae27)
- **Using APM**
  - APM (Application Performance Monitoring) tools provide real-time visibility into the performance of a Node.js application in production. They track metrics like response times, er…
  - [APM Logs: How to Get Started for Faster Debugging](https://last9.io/blog/apm-logs-for-faster-debugging/)
  - [Debugging using APM](https://stackify.com/node-js-debugging-tips/)

## 18. Nodejs core modules
*Beginner Topics / start with these*

These are the core modules that come with `Node.js` out of the box. This module provides tools or APIs for performing out certain standard `Node.js` operations. like interacting with the file system, url parsing, or logging information to the console.

  - [fs module](https://nodejs.org/api/fs.html)
  - [url module](https://nodejs.org/api/url.html)
  - [console module](https://nodejs.org/api/console.html)
  - [util module](https://nodejs.org/api/util.html)
  - +6 more

*No subtopics.*

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Installing Packages

- **Global Installation**
  - A global npm installation places a package in a system-wide location, making it available as a command-line tool from any directory. You use it for tools you want to run across mu…
- **Local Installation**
  - Locally installed packages are available only to the project where the packages are installed, while the globally installed packages can be used any where without installing them…
- **Updating Packages**
  - npm provides various features to help install and maintain the project's dependencies. Dependencies get updates with new features and fixes, so upgrading to a newer version is rec…
- **Running Scripts**
  - In Node.js, npm scripts are used for the purpose of initiating a server, starting the build of a project, and also for running the tests. We can define this scripts in the package…
- **npm workspaces**
  - npm workspaces allow you to manage multiple packages within a single repository (monorepo). You define workspace packages in the root `package.json`, and npm handles linking them…
- **Creating Packages**
  - npm packages allow you to bundle some specific functionality into a reusable package which can then be uploaded to some package registry such as npm or GitHub packages and then be…

### Types of Errors

- **User Specified Errors**
  - User specified errors can be created by extending the base Error object, a built-in error class. When creating errors in this manner, you should pass a message string that describ…
- **Assertion Errors**
  - An `AssertionError` in Node.js is an error that is thrown when the `assert` module determines that a given expression is not truthy. The `assert` module is a built-in Node.js modu…
- **JavaScript Errors**
  - JavaScript errors are runtime errors thrown by the language itself, such as `TypeError`, `RangeError`, and `ReferenceError`. These occur when code tries to perform an invalid oper…
- **Uncaught Exceptions**
  - An uncaught exception is an error that is not handled anywhere in the application, causing the Node.js process to crash. You can listen for these with the `process.on('uncaughtExc…
- **Async errors**
  - Asynchronous errors are handled according to the API. For promise-based code, use `.catch()` or wrap an awaited promise in `try...catch`; a surrounding `try...catch` does not catc…
- **Stack Trace**
  - The stack trace is used to trace the active stack frames at a particular instance during the execution of a program. The stack trace is useful while debugging code as it shows the…
- **Using Debugger**
  - Node.js includes a built-in debugger that can be activated with the `--inspect` flag or the `debugger` keyword in code. It lets you pause execution, step through code, and inspect…

### Writing Async Code

- **Promises**
  - A promise is an object representing the eventual result of an async operation. It can be in one of three states: pending, fulfilled, or rejected. Promises provide `.then()` and `.…
- **Async/Await**
  - An `async` function always returns a promise. Inside an async function, `await` pauses execution until a promise settles, then yields its fulfillment value or throws its rejection…
- **Callbacks**
  - Node.js, being an asynchronous platform, doesn't wait around for things like file I/O to finish - Node.js uses callbacks. A callback is a function called at the completion of a gi…
- **setTimeout**
  - `setTimeout()` executes a callback function once, after a specified delay in milliseconds. It does not block other code from running while waiting. It is one of the simplest ways…
- **setInterval**
  - `setInterval()` repeatedly executes a callback function at a fixed time interval, in milliseconds. It keeps running until cleared with `clearInterval()`. It is commonly used for p…
- **setImmediate**
  - `setImmediate()` schedules a callback to run in the check phase of the event loop, after I/O events have been processed. It is similar to `setTimeout(fn, 0)` but is guaranteed to…
- **process.nextTick()**
  - Every time the event loop takes a full trip, we call it a tick. When we pass a function to `process.nextTick()`, we instruct the engine to invoke this function at the end of the c…

### Environment Variables

- **process.env**
  - `process.env` is a Node.js object that contains all environment variables available to the current process. These can be set in the shell, in a `.env` file via a library like dote…
- **Dotenv Package**
  - dotenv package `dotenv` is an npm package that loads environment variables from a `.env` file into `process.env`. It is commonly used in development to manage configuration like A…
- **process.stdin**
  - `process.stdin` is a stream in Node.js that represents the standard input, typically the keyboard. It allows your Node.js programs to receive text input from the command line. The…
- **Inquirer Package**
  - Inquirer.js is a popular npm package for building rich, interactive command-line interfaces. It supports many input types including text, passwords, lists, checkboxes, and confirm…

### Opensource Packages

- **__dirname**
  - The `__dirname` in a node script returns the path of the folder where the current JavaScript file resides. `__filename` and `__dirname` are used to get the filename and directory…
- **__filename**
  - The `__filename` in Node.js returns the filename of the executed code. It gives the absolute path of the code file. The following approach covers implementing `__filename` in the…
- **fs-extra**
  - fs-extra adds file system methods that aren't included in the native fs module and adds promise support to the fs methods. It also uses graceful-fs to prevent EMFILE errors. It sh…
- **chokidar**
  - Chokidar is an npm package for watching file system changes. It wraps Node.js's native `fs.watch` and `fs.watchFile` with a more reliable and consistent API. It is widely used in…

### Taking Input

- **prompts package**
  - `prompts` is a lightweight npm package for building interactive command-line interfaces. It provides a simple API for prompting users with questions and collecting their answers i…
- **Process stdout**
  - The `process.stdout` property is an inbuilt application programming interface of the process module which is used to send data out of our program. A Writable Stream to stdout. It…
- **chalk package**
  - `chalk` is an npm package for styling terminal output with colors and formatting like bold, underline, and italic. It is used to make CLI output more readable by highlighting erro…

### Authentication

- **JSON Web Token**
  - JWT, or JSON-Web-Token, is an open standard for sharing security information between two parties — a client and a server. Each JWT contains encoded JSON objects, including a set o…
- **Passport js**
  - Passport.js is authentication middleware for Node.js. It makes implementing authentication in express apps really easy and fast. It is extremely flexible and modular. It uses "str…
- **http module**
  - The `http` module is Node.js's built-in module for creating HTTP servers and making HTTP requests. It provides low-level access to the HTTP protocol, giving you full control over…
- **Axios**
  - Axios is a promise-based HTTP Client for node.js and the browser. Used for making requests to web servers. On the server-side it uses the native node.js http module, while on the…
- **Ky**
  - Ky is a tiny and elegant HTTP client based on the browser Fetch API. Ky targets modern browsers and Deno.For older browsers, you will need to transpile and use a fetch polyfill.Fo…

### Printing Output

- **figlet package**
  - `figlet` is an npm package that renders text as ASCII art using large, decorative fonts. It is typically used in CLI tools to display a stylized application name or welcome messag…
- **cli-progress**
  - `cli-progress` is an npm package for displaying progress bars in the terminal. It is useful for long-running operations like file downloads, database migrations, or batch processi…
- **process.argv**
  - `process.argv` is an array containing the command-line arguments passed to the Node.js process. The first two elements are the path to Node.js and the script file; the remaining e…

### Frameworks

- **Express.js**
  - Express.js is the most widely used Node.js web framework. It provides a minimal set of features for routing HTTP requests and adding middleware. Its simplicity and large ecosystem…
- **fastify**
  - Fastify is a high-performance web framework for Node.js. It is designed to have low overhead and high throughput, making it one of the fastest Node.js HTTP frameworks available. I…
- **NestJS**
  - NestJS is a framework for building server-side Node.js applications. It uses TypeScript by default and draws heavily from Angular's architecture, using decorators, modules, and de…
- **Hono**
  - Hono is a lightweight, simple, and fast web framework for Cloudflare Workers, Deno, Bun, and other applications. It is a modern web application that is both fast and flexible. It…

### Making API Calls

- **fetch**
  - The `fetch()` method in JavaScript is used to request to the server and load the information on the webpages. The request can be of any APIs that return the data of the format JSO…
- **Got**
  - Got is a lighter, human-friendly, and powerful HTTP request library explicitly designed to work with Node.js. It supports pagination, RFC compliant caching, makes an API request a…
- **Jest**
  - Jest is a delightful JavaScript Testing Framework with a focus on simplicity. It works with projects using: Babel, TypeScript, Node, React, Angular, Vue and more!

### Command line args

- **Commander.js**
  - Commander is a light-weight, expressive, and powerful command-line framework for node.js. with Commander.js you can create your own command-line interface (CLI).
- **Mongoose**
  - Mongoose is an Object Data Modeling (ODM) library for MongoDB and Node.js. Mongoose provides a straight-forward, schema-based solution to model your application data. It includes…
- **Prisma**
  - Prisma provides an open source next-generation ORM in the TypeScript ecosystem. It offers a dedicated API for relation filters. It provides an abstraction layer that makes you mor…

### NoSQL DBs

- **Native Drivers (NoSQL)**
  - Native database drivers are npm packages provided by database vendors that let Node.js communicate directly with a NoSQL database. For example, the official MongoDB driver connect…
- **Drizzle**
  - Drizzle lets you build your project the way you want, without interfering with your project or structure. Using Drizzle you can define and manage database schemas in TypeScript, a…
- **TypeORM**
  - TypeORM is an ORM that can run in NodeJS, Browser, Cordova, PhoneGap, Ionic, React Native, NativeScript, Expo, and Electron platforms and can be used with TypeScript and JavaScrip…
- **Knex**
  - Knex.js is a "batteries included" SQL query builder for PostgreSQL, CockroachDB, MSSQL, MySQL, MariaDB, SQLite3, Better-SQLite3, Oracle, and Amazon Redshift designed to be flexibl…

### Relational

- **Sequelize**
  - Sequelize is a mature ORM for Node.js that supports PostgreSQL, MySQL, MariaDB, SQLite, and MSSQL. It provides model definitions, associations, query building, and migration suppo…
- **Prisma**
  - Prisma is an ORM that helps app developers build faster and make fewer errors. Combined with its Data Platform developers gain reliability and visibility when working with databas…
- **Native Drivers (Relational)**
  - Native drivers for relational databases let Node.js connect to databases like PostgreSQL or MySQL directly. Examples include the `pg` package for PostgreSQL and `mysql2` for MySQL…
- **Worker Threads**
  - Worker threads execute JavaScript in parallel within a Node.js process. They are useful for CPU-intensive tasks; the built-in asynchronous I/O APIs are generally more efficient fo…
