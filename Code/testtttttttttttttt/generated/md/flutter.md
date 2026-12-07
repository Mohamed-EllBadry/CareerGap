# Flutter Developer

**Track:** `flutter`
**Type:** skill
**Source stats:** 108 content boxes, 49 content edges, 15 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Dart Basics

Dart is an open-source, general-purpose, object-oriented programming language with C-style syntax developed by Google in 2011. The purpose of Dart programming is to create a frontend user interfaces for the web and mobile apps. It can also be used to build se…

  - [Dart Overview](https://dart.dev/overview)
  - [What is Dart?](https://www.youtube.com/watch?v=sOSd6G1qXoY)
  - [Dart in 100 Seconds](https://www.youtube.com/watch?v=NrO0CJCbYLA)

- **DartPad** *[Personal Recommendation / Opinion]*
  - DartPad is an online tool that allows developers to write and run Dart code snippets. It can also be used to run Flutter code, making it a convenient way to try out Flutter apps a…
  - [DartPad](https://dart.dev/tools/dartpad)
  - [DartPad in Tutorials](https://dart.dev/resources/dartpad-best-practices)
- **Variables** *[Personal Recommendation / Opinion]*
  - In Flutter, variables are used to store values. There are three types of variables in Flutter namely local, global and instance variables.Variables in Flutter can store values of…
  - [Variables](https://dart.dev/guides/language/language-tour#variables)
- **Built-in Types** *[Personal Recommendation / Opinion]*
  - There are several built-in data types, including int, double, String, bool, List, Sets, and Map. Additionally, there are other complex data types like dynamic, var, and Object in…
  - [Built-in types](https://dart.dev/language/built-in-types)
  - [Dart and Flutter Complete Guide — Mastering “Built-In Types”](https://medium.com/flutter-line/dart-and-flutter-mastering-built-in-types-b080ac72abfd)
- **Functions** *[Personal Recommendation / Opinion]*
  - Dart is a true object-oriented language, so even functions are objects and have a type, Function. This means that functions can be assigned to variables or passed as arguments to…
  - [Functions](https://dart.dev/language/functions)
- **Control Flow Statements** *[Personal Recommendation / Opinion]*
  - Dart's control flow statements manage program execution: `if-else` for conditional logic, `for`, `while`, and `do-while` loops for repetition, `switch-case` for multi-way selectio…
  - [Branches](https://dart.dev/language/branches)
  - [Loops](https://dart.dev/language/loops)

## 2. Development Environment

The development environment consists of the collection of software tools, editors, and SDKs required to build, compile, and run applications. It typically includes the Flutter SDK, which provides the framework's core libraries and command-line tools, paired w…

  - [Get Started with Flutter](https://docs.flutter.dev/get-started/install)
  - [Installing Dart SDK](https://dart.dev/get-dart)

*No subtopics.*

## 3. Widgets

Widgets in Flutter are the basic building blocks of the user interface. They define how the UI looks and behaves. Widgets can be combined to create complex user interfaces and can be easily customized. Widgets in Flutter are also designed to be highly reusabl…

  - [Introduction to Widgets](https://docs.flutter.dev/development/ui/widgets-intro)
  - [Widget Catalog](https://docs.flutter.dev/development/ui/widgets)
  - [Flutter Widgets Explained](https://www.youtube.com/watch?v=FU2Eeizo95o)

- **Responsive Widgets** *[Personal Recommendation / Opinion]*
  - Responsive widgets are specialized components in Flutter designed to adapt the layout and appearance of an application based on the size, orientation, or platform of the screen. T…
  - [Responsive Widget](https://docs.flutter.dev/ui/layout/adaptive-responsive)
- **Inherited Widgets** *[Personal Recommendation / Opinion]*
  - Inherited widgets in Flutter are a powerful mechanism for efficiently propagating data down the widget tree. They essentially create a shared data scope that descendant widgets ca…
  - [Inherited Widgets](https://api.flutter.dev/flutter/widgets/InheritedWidget-class.html)
- **Stateless Widgets** *[Personal Recommendation / Opinion]*
  - Stateless widgets in Flutter are widgets that don't maintain any mutable state. They are designed to be immutable and rebuild each time the framework needs to update the UI. They…
  - [StatelessWidget Class](https://api.flutter.dev/flutter/widgets/StatelessWidget-class.html)
  - [How to Create Stateless Widgets](https://medium.com/flutter/how-to-create-stateless-widgets-6f33931d859)
- **Git** *[Personal Recommendation / Opinion]* `(layout)`
  - Git is a free and open source distributed version control system designed to handle everything from small to very large projects with speed and efficiency.
  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [Git Documentation](https://git-scm.com/)
  - [Learn Git with Tutorials, News and Tips - Atlassian](https://www.atlassian.com/git)
  - +1 more
- **Stateful widgets** *[Personal Recommendation / Opinion]*
  - A stateful widget is dynamic: for example, it can change its appearance in response to events triggered by user interactions or when it receives data. Checkbox, Radio, Slider, Ink…
  - [StatefulWidget](https://api.flutter.dev/flutter/widgets/StatefulWidget-class.html)
  - [Flutter Tutorial - Stateful Widgets](https://www.youtube.com/watch?v=p5dkB3Mrxdo)
- **Styled Widgets** *[Personal Recommendation / Opinion]*
  - Styled widgets are a set of Flutter components designed to simplify the process of styling UI elements through method chaining. Instead of wrapping widgets in multiple parent cont…
  - [Use themes to share colors and font styles](https://docs.flutter.dev/cookbook/design/themes)
  - [Styling widgets](https://docs.flutter.dev/ui/widgets/styling)
  - [Material theming](https://docs.flutter.dev/ui/design/material)
  - +1 more

## 4. Working with Assets

Assets in Flutter are files that you bundle with your application, such as images, fonts, configuration files, or JSON data. You register these files in the `pubspec.yaml` file so the framework can include them in the final build. Once defined, you access the…

  - [Adding Assets in Flutter](https://docs.flutter.dev/development/ui/assets-and-images)
  - [Flutter Tutorial - Assets](https://www.youtube.com/watch?v=Hxh6nNHSUjo)

- **Operators** *[Personal Recommendation / Opinion]* `(layout)`
  - Flutter, and Dart, utilize various operators to manipulate data: arithmetic operators for math, relational operators for comparisons, logical operators for boolean logic, assignme…
  - [Operators](https://dart.dev/language/operators)
- **Fonts** *[Personal Recommendation / Opinion]* `(layout)`
  - Fonts in Flutter are text styles used to define the visual appearance of characters within an application. You can incorporate custom typefaces by adding font files to your projec…
  - [Fonts](https://docs.flutter.dev/cookbook/design/fonts)
  - [How to use custom fonts in Flutter](https://blog.logrocket.com/use-custom-fonts-flutter/)
- **Images** *[Alternative Option - Pick this or purple]* `(layout)`
  - Images in Flutter are visual components used to display graphical content within an application's user interface. You can load these files from your project's local directory by d…
  - [Adding Assets and Images](https://docs.flutter.dev/development/ui/assets-and-images)
  - [Images in Flutter](https://docs.flutter.dev/cookbook/images)
- **Other File Types in Flutter** *[Alternative Option - Pick this or purple]* `(layout)`
  - Flutter allows you to include various file types in your application beyond standard images, such as JSON files, configuration files, fonts, or raw text documents. These assets ar…
  - [File Class](https://api.flutter.dev/flutter/dart-io/File-class.html)

## 5. Version Control Systems

Version control systems allow you to track changes to your codebase/files over time. They allow you to go back to some previous version of the codebase without any issues. Also, they help in collaborating with people working on the same code – if you’ve ever…

  - [Visit the Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [What is Version Control? - GitHub](https://github.com/resources/articles/software-development/what-is-version-control)
  - [Version Control System Introduction](https://www.youtube.com/watch?v=zbKdDsNNOhg)
  - [Git & GitHub Crash Course For Beginners](https://www.youtube.com/watch?v=SWYqp7iY_Tc)

*No subtopics.*

## 6. Repo Hosting Services

Several popular repository hosting services, including GitHub, GitLab, Bitbucket, AWS CodeCommit, and Azure DevOps, support Flutter development by offering Git repository management, issue tracking, and collaboration tools. When selecting a service, developer…

  - [How to Deploy a Flutter Web App?](https://medium.com/solute-labs/flutter-for-web-how-to-deploy-a-flutter-web-app-c7d9db7ced2e)
  - [Deploying - Flutter](https://docs.flutter.dev/deployment/web#deploying-to-the-web)
  - [Host Flutter Website On GitHub Pages](https://www.youtube.com/watch?v=z-yOqoQ2q6s)

- **GitHub** *[Personal Recommendation / Opinion]*
  - GitHub is a web-based platform that provides hosting for software development and version control using Git. It is widely used by developers and organizations around the world to…
  - [Visit Dedicated GitHub Roadmap](https://roadmap.sh/git-github)
  - [GitHub Documentation](https://docs.github.com/en/get-started/quickstart)
  - [What is GitHub?](https://www.youtube.com/watch?v=w3jLJU7DT5E)
  - +1 more

## 7. Design Principles

Flutter development emphasizes design principles like Material Design, responsiveness, user-centeredness, simplicity, consistency, accessibility, and performance to create visually appealing and user-friendly applications that function seamlessly across vario…

  - [Design - Principles](https://docs.flutter.dev/cookbook/design)

- **Dependency Injection** *[Personal Recommendation / Opinion]*
  - Dependency Injection is a design pattern that allows objects to receive their dependencies from external sources instead of creating them internally. In Flutter, this can be usefu…
  - [Dependency Injection](https://docs.flutter.dev/app-architecture/case-study/dependency-injection)
  - [Dependency Injection In Flutter](https://medium.com/@rk0936626/dependency-injection-in-flutter-3e489ba1b988)
  - [Flutter Dependency Injection For Beginners](https://www.youtube.com/watch?v=vBT-FhgMaWM)
- **Design Patterns** *[Personal Recommendation / Opinion]*
  - Design patterns are solutions to common problems in software development that can be used to improve the quality and maintainability of your code.
  - [Flutter - Design](https://dart.dev/guides/language/effective-dart/design)
  - [Cookbook Designs in Flutter](https://docs.flutter.dev/cookbook/design)
  - [Design Patterns Explained in 10 Minutes](https://www.youtube.com/watch?v=tv-_1er1mWI)
- **SOLID Principles** *[Personal Recommendation / Opinion]*
  - SOLID is a mnemonic acronym for five design principles intended to make object-oriented designs more understandable, flexible, and maintainable.
  - [SOLID: The First 5 Principles of Object Oriented Design](https://www.digitalocean.com/community/conceptual-articles/s-o-l-i-d-the-first-five-principles-of-object-oriented-design)
  - [Overview of S.O.L.I.D Principles In Dart](https://medium.flutterdevs.com/s-o-l-i-d-principles-in-dart-e6c0c8d1f8f1)
  - [The S.O.L.I.D Principles in Pictures](https://medium.com/backticks-tildes/the-s-o-l-i-d-principles-in-pictures-b34ce2f1e898)
  - +1 more
- **OOP** *[Personal Recommendation / Opinion]*
  - Object-oriented programming (OOP) is a programming paradigm that is based on the concept of "objects," which are instances of a class. In OOP, a class is a blueprint for creating…
  - [Discover Object Oriented Programming](https://blog.hubspot.com/website/object-oriented-programming)
  - [Software Development Tutorial - What is object-oriented languages?](https://www.youtube.com/watch?app=desktop&v=SS-9y0H3Si8)
  - [Fundamental Concepts of Object Oriented Programming](https://www.youtube.com/watch?v=m_MQYyJpIjg&ab_channel=ComputerScience)

## 8. Package Manager

The package manager for Flutter is called pub. It is used to manage Flutter projects' dependencies and publish Flutter packages. It is included with the Flutter SDK and can be run from the command line using the `pub` command.

  - [Packages and Plugins](https://docs.flutter.dev/development/packages-and-plugins)
  - [Dart Package Manager (pub.dev) in Flutter](https://www.youtube.com/watch?v=F1VRO0_MKLs)

- **Material Widgets** *[Alternative Option - Pick this or purple]* `(layout)`
  - Material Widgets are a collection of pre-built UI components in Flutter that follow the Material Design guidelines developed by Google. These widgets provide a standardized look a…
  - [Material Components Widgets](https://docs.flutter.dev/development/ui/widgets/material)
  - [Widget catalog in Flutter](https://docs.flutter.dev/development/ui/widgets)
  - [Material Designs Guidelines](https://m2.material.io/design/guidelines-overview)
- **Cupertino Widgets** *[Alternative Option - Pick this or purple]* `(layout)`
  - Cupertino widgets are a set of Flutter widgets that mimic the look and feel of Apple's iOS user interface. They are designed to provide a consistent look and feel on both iOS and…
  - [Cupertino (iOS-style) Widgets](https://docs.flutter.dev/development/ui/widgets/cupertino)
  - [Flutter Cupertino Tutorial](https://blog.logrocket.com/flutter-cupertino-tutorial-build-ios-apps-native/)
  - [Flutter Cupertino Widgets](https://www.youtube.com/watch?v=L-TY_5NZ7z4)
- **pub.dev** *[Personal Recommendation / Opinion]* `(layout)`
  - `pub.dev` is the official package repository for Dart and Flutter packages. It is a platform for hosting, managing, and distributing Dart packages and Flutter plugins. Developers…
  - [pub.dev](https://pub.dev/)
  - [Using packages](https://docs.flutter.dev/development/packages-and-plugins/using-packages)
- **flutter pub / dart pub** *[Personal Recommendation / Opinion]* `(layout)`
  - `flutter pub` and `dart pub` are command-line tools used to manage dependencies in Flutter and Dart projects. These tools interact with the pub.dev package repository to download,…
  - [Overview of Dart pub](https://dart.dev/tools/pub/cmd)

## 9. Working with APIs in Flutter

Working with APIs involves connecting your application to external servers to fetch, send, or update data. Flutter developers typically use the `http` or `dio` packages to perform asynchronous network requests, which allow the app to communicate with RESTful…

  - [Visit the Dedicated API Design Roadmap](https://roadmap.sh/api-design)
  - [Using Google APIs](https://dart.dev/guides/google-apis)
  - [How to work with APIs in Flutter?](https://www.youtube.com/watch?v=uVo7HDWDUEQ)

- **JSON Serialization and Deserialization** *[Personal Recommendation / Opinion]*
  - JSON serialization and deserialization is the process of converting Dart objects into JSON strings for network transmission and transforming JSON data received from an API back in…
  - [JSON and serialization](https://docs.flutter.dev/development/data-and-backend/json)
  - [Using JSON](https://dart.dev/guides/json)
- **Web Sockets** *[Personal Recommendation / Opinion]* `(layout)`
  - In addition to normal HTTP requests, you can connect to servers using WebSockets. Web sockets allows for bidirectional communication between a client (such as a web browser) and a…
  - [Work with WebSockets](https://docs.flutter.dev/cookbook/networking/web-sockets)
  - [WebSocket vs HTTP: Which Protocol Should You Use?](https://roadmap.sh/network-engineer/websocket-vs-http)
  - [What is WebSocket and How It Works?](https://www.wallarm.com/what/a-simple-explanation-of-what-a-websocket-is)
- **GraphQL** *[Personal Recommendation / Opinion]* `(layout)`
  - GraphQL is a query language for your API that allows clients to request exactly the data they need, and nothing more. It was developed by Facebook and released as open source in 2…
  - [Visit Dedicated GraphQL Roadmap](https://roadmap.sh/graphql)
  - [GraphQL](https://graphql.org)
  - [Learn GraphQL](https://graphql.org/learn)
- **REST** *[Personal Recommendation / Opinion]* `(layout)`
  - REST, or REpresentational State Transfer, is an architectural style for providing standards between computer systems on the web, making it easier for systems to communicate with e…
  - [What is a REST API?](https://www.redhat.com/en/topics/api/what-is-a-rest-api)
  - [Roy Fieldings dissertation chapter, Representational State Transfer (REST)](https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
  - [Learn REST: A RESTful Tutorial](https://restapitutorial.com/)
- **Lists** *[Personal Recommendation / Opinion]* `(layout)`
  - Dart Flutter offers various widgets for displaying lists, including `ListView`, `ListTile`, `SingleChildScrollView` with `Column`, `GridView`, and `CustomScrollView` with `Slivers…
  - [List Class](https://api.flutter.dev/flutter/dart-core/List-class.html)
- **Collections** *[Personal Recommendation / Opinion]* `(layout)`
  - Dart provides built-in collections like Lists (ordered, indexed), Sets (unordered, unique), Maps (key-value pairs), Queues (FIFO), and Stacks (LIFO) for efficient data storage and…
  - [Generic Collections in Flutter](https://dart.dev/guides/language/language-tour#generic-collections-and-the-types-they-contain)
  - [Iterable Collections](https://dart.dev/codelabs/iterables)

## 10. Storage in Flutter

Storage in Flutter refers to the various methods and solutions used to persist data locally on a device so that information remains available even after an application is closed or restarted. Developers choose from different storage options based on the compl…

  - [Cloud Storage in Flutter](https://firebase.flutter.dev/docs/storage/overview/)
  - [Storage - Flutter Tutorial](https://www.youtube.com/watch?v=UpKrhZ0Hppks)

- **SQLite** *[Alternative Option - Pick this or purple]*
  - SQLite is an open-source, lightweight relational database management system (RDBMS) used to store and manage data. It is written in C and self-contained, meaning it does not requi…
  - [sqflite - pub.dev package](https://pub.dev/packages/sqflite)
  - [drift - pub.dev package](https://pub.dev/packages/drift)
- **Shared Preferences** *[Alternative Option - Pick this or purple]*
  - In Flutter, SharedPreferences is a plugin allowing you to store data in key-value pairs persistently. It is similar to a local database or cache, but it is specifically designed t…
  - [How do I Access Shared Preferences?](https://docs.flutter.dev/get-started/flutter-for/android-devs#how-do-i-access-shared-preferences)
  - [shared_preferences - pub.dev package](https://pub.dev/packages/shared_preferences)
- **Firebase** *[Order in roadmap not strict (learn anytime)]*
  - Firebase is Google's mobile development platform that provides backend services like authentication, the Cloud Firestore database, cloud storage, and push notifications. The Flutt…
- **Core Libraries** *[Personal Recommendation / Opinion]* `(layout)`
  - Dart has a rich set of core libraries that provide essentials for many everyday programming tasks such as working on collections of objects (dart:collection), making calculations…
  - [Core Libraries](https://dart.dev/guides/libraries)
  - [Libraries - Flutter API](https://api.flutter.dev/)
- **Streams** *[Personal Recommendation / Opinion]* `(layout)`
  - Streams in Flutter are a way to receive data over time as it becomes available. They are similar to observables in other languages and frameworks. Streams can be used for things l…
  - [Creating streams in Dart](https://dart.dev/articles/libraries/creating-streams)
  - [Understanding Streams in Dart and Flutter](https://medium.com/stackademic/understanding-streams-in-dart-and-flutter-0d153b559760)
  - [How to Use and Create Streams from Scratch in Dart and Flutter – a Beginner's Guide](https://www.freecodecamp.org/news/how-to-use-and-create-streams-in-dart-and-flutter/)
- **Futures** *[Personal Recommendation / Opinion]* `(layout)`
  - A Future represents a potential value or error that will be available at some time in the future. It is a core mechanism in Dart used for handling asynchronous operations, allowin…
  - [Futures and Error handling](https://dart.dev/guides/libraries/futures-error-handling)

## 11. Advanced Dart

Advanced Dart concepts crucial for Flutter development include generics for reusable code, `async`/`await` for clean asynchronous operations, mixins for multiple inheritance, abstract classes for base implementations, streams for continuous event handling, is…

  - [Tutorials - Dart](https://dart.dev/tutorials)
  - [Advanced Dart](https://techdynasty.medium.com/advanced-dart-in-flutter-elevating-your-development-skills-1c8ec309266f)

- **Lambdas** *[Personal Recommendation / Opinion]*
  - Lambdas, also known as anonymous functions, are a fundamental concept in Dart and Flutter. They are a way to create short, inline functions that can be passed as arguments to othe…
  - [Anonymous Functions](https://dart.dev/language/functions#anonymous-functions)
  - [Lambda Functions in Dart](https://medium.com/jay-tillu/lambda-functions-in-dart-7db8b759f07a)
  - [Anonymous Function in Dart | Lambda Function](https://www.youtube.com/watch?v=XTKKQdTAR0U)
- **Functional Programming** *[Personal Recommendation / Opinion]*
  - Dart supports functional programming through higher-order functions, immutable data structures, lambdas/closures, and pure functions, enabling developers to write code that emphas…
  - [Functional Programming - Flutter](https://docs.flutter.dev/resources/faq)
  - [Functional Programming in Dart & Flutter](https://yogi-6.medium.com/list/functional-programming-in-dart-flutter-2f3ac9d7fa39)
- **Isolates** *[Personal Recommendation / Opinion]* `(layout)`
  - Flutter Isolates are parallel execution contexts that enhance performance and concurrency by running intensive tasks in the background, preventing UI freezes. They provide isolate…
  - [How Isolates Work](https://dart.dev/guides/language/concurrency#how-isolates-work)
  - [Dart - Isolates and event loops](https://medium.com/dartlang/dart-asynchronous-programming-isolates-and-event-loops-bffc3e296a6a)
- **Async Await** *[Personal Recommendation / Opinion]*
  - Flutter's `async`/`await` pattern simplifies asynchronous programming by enabling code that appears synchronous. The `async` keyword designates a function as asynchronous, allowin…
  - [Asynchronous Programming: async, await](https://dart.dev/codelabs/async-await)
  - [Async widgets](https://docs.flutter.dev/development/ui/widgets/async)

## 12. State Management

State management in Flutter refers to the process of managing and updating the data or state of a Flutter application. In Flutter, the state of the widgets can change dynamically, for example, when a user interacts with the application.

  - [State Management in Flutter](https://docs.flutter.dev/development/data-and-backend/state-mgmt)

- **Value Notifier** *[Personal Recommendation / Opinion]*
  - Flutter's ValueNotifier is a lightweight tool for state management in Flutter. It efficiently handles a single value and notifies listeners of changes. With ValueNotifier, develop…
  - [ValueNotifier Class - Flutter](https://api.flutter.dev/flutter/foundation/ValueNotifier-class.html)
  - [ValuerNotifier & ValueListenableBuilder](https://medium.com/@avnishnishad/flutter-communication-between-widgets-using-valuenotifier-and-valuelistenablebuilder-b51ef627a58b)
- **ReduX** *[Alternative Option - Pick this or purple]* `(layout)`
  - Redux is a state management library for Flutter, commonly used with the Flutter framework to manage the application's state. It helps to maintain a single source of truth for the…
  - [flutter_redux](https://pub.dev/packages/flutter_redux)
  - [Redux - Tutorial](https://docs.flutter.dev/development/data-and-backend/state-mgmt/options#redux)
  - [Building a Flutter app with Redux](https://hillel.dev/2018/06/01/building-a-large-flutter-app-with-redux/)
- **Riverpod** *[Personal Recommendation / Opinion]*
  - Riverpod was created by the same author as Provider, and is designed to make it easier to manage application state by providing a more intuitive API and better performance than Pr…
  - [riverpod](https://pub.dev/packages/riverpod)
  - [Riverpod in Flutter](https://docs.flutter.dev/development/data-and-backend/state-mgmt/options#riverpod)
  - [riverpod Documentation](https://riverpod.dev/)
  - +1 more
- **Provider** *[Alternative Option - Pick this or purple]*
  - Provider is a wrapper around InheritedWidget (base class for widgets that efficiently propagate information down the tree) to make them easier to use and more reusable.
  - [Provider](https://pub.dev/packages/provider)
  - [Simple App State Management](https://docs.flutter.dev/development/data-and-backend/state-mgmt/simple)
- **Animation Controller** *[Personal Recommendation / Opinion]* `(layout)`
  - An Animation Controller is a special class in Flutter that manages the state of an animation by generating a sequence of values over a specific duration. It acts as the engine tha…
  - [AnimationController - Flutter](https://docs.flutter.dev/ui/animations/tutorial#animationcontroller)
  - [AnimationController class](https://api.flutter.dev/flutter/animation/AnimationController-class.html)
- **Hero Animations** *[Personal Recommendation / Opinion]* `(layout)`
  - Hero animations in Flutter refer to the motion that occurs when a widget transitions from one screen to another. By wrapping two widgets on different pages with a Hero widget and…
  - [Hero Animations](https://docs.flutter.dev/development/ui/animations/hero-animations)
  - [HeroAnimation class](https://docs.flutter.dev/development/ui/animations/hero-animations#heroanimation-class)

## 13. Reactive Programming

Reactive programming is a programming paradigm that allows for handling changing data streams and updating the UI based on those changes. Reactive programming in Flutter helps create dynamic and responsive apps that can handle changing data and update the UI…

  - [Reactive Programming in Flutter](https://www.youtube.com/watch?v=x4FKXw4Uvls)

- **Storage** *[Personal Recommendation / Opinion]* `(layout)`
  - In Flutter, you can use Firebase Storage to store and retrieve binary data, such as images, audio files, and videos. Firebase Storage is a cloud-based storage service provided by…
  - [Firebase Storage](https://firebase.google.com/docs/storage)
  - [How to Upload and Retrieve Images from Firebase Storage](https://www.youtube.com/watch?v=sM-WMcX66FI)
- **Firestore** *[Personal Recommendation / Opinion]* `(layout)`
  - Firebase Firestore is a cloud-based NoSQL document database service provided by Firebase that makes it easy to store, manage, and retrieve data in your Flutter app. Firestore is a…
  - [Firebase Firestore](https://firebase.google.com/docs/firestore)
  - [Using Firestore - Flutter](https://www.youtube.com/watch?v=DqJ_KjFzL9I)
- **Push Notifications** *[Personal Recommendation / Opinion]* `(layout)`
  - Implementing Firebase push notifications in Flutter involves setting up a Firebase project, integrating the FCM plugin, handling and displaying incoming notifications within the a…
  - [How do I Set up Push Notifications?](https://docs.flutter.dev/get-started/flutter-for/android-devs#how-do-i-set-up-push-notifications)
- **Remote Config** *[Personal Recommendation / Opinion]* `(layout)`
  - Firebase Remote Config, accessed in Flutter via the `firebase_remote_config` plugin, enables dynamic app behavior and appearance changes without app updates. This involves adding…
  - [Remote Config](https://firebase.google.com/docs/remote-config)
  - [Firebase Remote Config](https://www.youtube.com/watch?v=34ExOdNEMXI)
- **Firebase Cloud Functions** *[Personal Recommendation / Opinion]* `(layout)`
  - Cloud Functions for Firebase is a serverless computing platform that simplifies backend development by allowing developers to write JavaScript or TypeScript code, which runs autom…
  - [Cloud Functions](https://firebase.google.com/docs/functions)
  - [Getting Started with Firebase Cloud Functions](https://youtube.com/playlist?list=PLl-K7zZEsYLkPZHe41m4jfAxUi0JjLgSM&si=yx0EwIXxhG2PHRXp)
- **RxDart** *[Order in roadmap not strict (learn anytime)]* `(layout)`
  - RxDart is a library for Dart that provides additional functionality for working with reactive programming, specifically with the Streams and Observables classes. It extends the st…
  - [RxDart Documentation](https://pub.dev/documentation/rxdart/latest)
  - [Overview of RxDart in Flutter](https://docs.flutter.dev/development/data-and-backend/state-mgmt/options#bloc--rx)

## 14. Animations

Flutter’s animation support makes it easy to implement a variety of animation types. Many widgets, especially Material widgets, come with the standard motion effects defined in their design spec, but it’s also possible to customize these effects.

  - [Introduction to Animations](https://docs.flutter.dev/development/ui/animations)
  - [Animation library](https://api.flutter.dev/flutter/animation/animation-library.html)

- **AnimatedBuilder** *[Personal Recommendation / Opinion]*
  - AnimatedBuilder is a widget in Flutter that allows you to build animations. It takes an `Animation` object and a builder function as input, and it returns a widget that is rebuilt…
  - [AnimatedBuilder Class](https://api.flutter.dev/flutter/widgets/AnimatedBuilder-class.html)
  - [Refactoring with AnimatedBuilders](https://docs.flutter.dev/development/ui/animations/tutorial#refactoring-with-animatedbuilder)
- **AnimatedWidget** *[Personal Recommendation / Opinion]*
  - AnimatedWidget is a Flutter widget that takes an `Animation` object as an argument and automatically updates whenever the animation changes. This can be useful when you want to cr…
  - [Simplifying with Animated­Widget](https://docs.flutter.dev/development/ui/animations/tutorial#simplifying-with-animatedwidgets)
  - [AnimatedWidget Class](https://api.flutter.dev/flutter/widgets/AnimatedWidget-class.html)
- **CurvedAnimations** *[Personal Recommendation / Opinion]*
  - Curved animations in Flutter can be achieved using the "CurvedAnimation" class. This class takes in a "Curve" object that defines the rate of change of the animation over time. Th…
  - [Curved­Animation](https://docs.flutter.dev/development/ui/animations/tutorial)
  - [CurvedAnimation Class](https://api.flutter.dev/flutter/animation/CurvedAnimation-class.html)
- **Opacity** *[Personal Recommendation / Opinion]*
  - Opacity is a Flutter widget that allows you to control the transparency of its child widget. It takes a single opacity argument, which is a value between 0.0 and 1.0, where 0.0 re…
  - [Fade a Widget in and out](https://docs.flutter.dev/cookbook/animation/opacity-animation)
  - [AnimatedOpacity widget](https://docs.flutter.dev/codelabs/implicit-animations#animate-opacity-with-animatedopacity-widgets)

## 15. Testing

Testing is a crucial part of the development process in Flutter, as it helps you to verify the behavior and appearance of your app and ensure that it behaves correctly and consistently across different devices and platforms.

  - [Dart Testing](https://dart.dev/guides/testing)
  - [Testing Flutter Apps](https://docs.flutter.dev/testing)

- **Integration Testing** *[Personal Recommendation / Opinion]*
  - Integration tests in Flutter are tests that verify the behavior of your app as a whole, rather than individual widgets or functions. Integration tests allow you to test the intera…
  - [Introduction to Integration Testing](https://docs.flutter.dev/cookbook/testing/integration/introduction)
  - [Integration Tests](https://docs.flutter.dev/testing#integration-tests)
- **Unit Testing** *[Personal Recommendation / Opinion]* `(layout)`
  - Unit testing in Flutter is the process of testing individual units of code, such as functions or classes, to ensure that they behave as expected. Unit testing helps to catch bugs…
  - [Introduction to Unit Testing](https://docs.flutter.dev/cookbook/testing/unit/introduction)
  - [Unit Tests - Flutter](https://docs.flutter.dev/testing#unit-tests)
- **Widget Testing** *[Personal Recommendation / Opinion]* `(layout)`
  - Widget testing in Flutter is the process of testing the behavior and appearance of individual widgets, in isolation from the rest of your app. It allows you to verify that a widge…
  - [Introduction to Widget Testing](https://docs.flutter.dev/cookbook/testing/widget/introduction)
  - [Widget Tests - Flutter](https://docs.flutter.dev/testing#widget-tests)
- **TDD** *[Order in roadmap not strict (learn anytime)]* `(layout)`
  - Test-driven development (TDD) is a software development methodology in which tests are written before the implementation of the code they are testing. The idea behind TDD is to wr…
  - [Test-Driven Development in Flutter](https://techblog.geekyants.com/test-driven-development-in-flutter)
  - [Flutter TDD Clean Architecture Course](https://www.youtube.com/watch?v=KjE2IDphA_U)
- **BDD** *[Order in roadmap not strict (learn anytime)]* `(layout)`
  - Behavior-driven development (BDD) is a software development methodology that emphasizes collaboration between developers, testers, and stakeholders to define and verify the behavi…
  - [Build Flutter with BDD](https://medium.com/tide-engineering-team/build-flutter-with-bdd-b4507170a2fe)
  - [Tutorial - BDD in Flutter](https://www.youtube.com/watch?v=Kwvsc31FE_8)

## 16. Dev Tools
*Order in roadmap not strict (learn anytime)*

Flutter DevTools is a suite of development tools provided by Flutter to help developers build, test, and debug Flutter apps.

  - [Flutter - DevTools](https://docs.flutter.dev/development/tools/devtools/overview)
  - [Dart DevTools](https://dart.dev/tools/dart-devtools)

- **Flutter Inspector** *[Personal Recommendation / Opinion]*
  - It is a tool in the Flutter SDK that provides a visual representation of the widget tree in a Flutter app. It allows developers to inspect the widgets in their app, see the proper…
  - [Using the Flutter Inspector](https://docs.flutter.dev/development/tools/devtools/inspector)
  - [How to Use the Flutter Inspector](https://www.youtube.com/watch?v=CcLfGJZS8ns)
- **Flutter Outline** *[Personal Recommendation / Opinion]* `(layout)`
  - Flutter Outline is a feature in the Flutter development environment (IDE) that provides a tree-like representation of the widgets and elements in your Flutter app. It shows the hi…
  - [Flutter Widget Tree](https://docs.flutter.dev/tools/devtools/inspector#flutter-widget-tree)
- **Memory Allocation** *[Personal Recommendation / Opinion]* `(layout)`
  - Memory allocation is the process of reserving a portion of the device's memory for the use of your app. The memory allocation in Flutter is managed by the Dart virtual machine, wh…
  - [Using the Memory view](https://docs.flutter.dev/development/tools/devtools/memory)
- **Segment** *[Alternative Option - Pick this or purple]* `(layout)`
  - Segment is an analytics platform that provides a single API for collecting, storing, and routing customer data from various sources, including mobile apps built with Flutter. With…
  - [flutter_segment](https://pub.dev/packages/flutter_segment)
- **Mixpanel** *[Alternative Option - Pick this or purple]* `(layout)`
  - Mixpanel is a product analytics platform that provides insights into user behavior for mobile apps, including those built with Flutter. With Mixpanel, Flutter developers can track…
  - [Overview of Flutter Mixpanel](https://levelup.gitconnected.com/flutter-web-mixpanel-6046ffb664fb)
  - [Flutter Mixpanel Analytics Integration](https://medium.com/flutter-clan/flutter-mixpanel-analytics-integration-b5840b155f7b)

## 17. Flutter Internals
*Order in roadmap not strict (learn anytime)*

The internal workings of Flutter refer to the underlying mechanisms and architecture that make up the Flutter framework. Flutter is a reactive framework for building user interfaces, which means that it allows developers to build dynamic, responsive apps that…

  - [Inside Flutter](https://docs.flutter.dev/resources/inside-flutter)
  - [Overview of Flutter Internals](https://flutter.megathink.com/)
  - [A Guide To Flutter Internals](https://medium.com/@subroto.2003/a-guide-to-flutter-internals-ce8d64d01c50)
  - [Flutter and Dart | Widget & Flutter Internals](https://www.youtube.com/watch?v=FBXMvOmiOLE)

- **BloC** *[Alternative Option - Pick this or purple]* `(layout)`
  - Bloc (Business Logic Component) is a state management pattern used in Flutter to separate presentation logic from business logic. It helps to manage and maintain the app state, ma…
  - [BLoC in Flutter](https://docs.flutter.dev/development/data-and-backend/state-mgmt/options#bloc--rx)
  - [Get started with flutter_bloc](https://pub.dev/packages/flutter_bloc)
  - [Flutter bloc for beginners](https://medium.com/flutter-community/flutter-bloc-for-beginners-839e22adb9f5)
  - +1 more
- **GetX** *[Alternative Option - Pick this or purple]* `(layout)`
  - GetX is a lightweight and powerful solution for state management and navigation in Flutter. It provides a clean and simple API for managing app state and navigating between screen…
  - [GetX in Flutter](https://docs.flutter.dev/development/data-and-backend/state-mgmt/options#getx)
  - [Complete GetX State Management | Flutter](https://www.youtube.com/watch?v=CNpXbeI_slw)
- **Render Objects** *[Personal Recommendation / Opinion]* `(layout)`
  - RenderObject's can be defined as "Objects" that render and manipulate layouts, sizes and draw the UI, providing the actual application rendering. They clean up some resources when…
  - [RenderObject Documentation](https://api.flutter.dev/flutter/rendering/RenderObject-class.html)
  - [Get started with RenderObjects - Flutter](https://jasper-dev.hashnode.dev/getting-started-with-renderobjects-in-flutter)
- **Trees** *[Personal Recommendation / Opinion]* `(layout)`
  - A tree is a data structure that is used to represent the hierarchy of widgets in a Flutter app. The tree structure allows Flutter to manage the layout, styling, and behavior of th…
  - [Tree in Flutter](https://docs.flutter.dev/resources/inside-flutter#tree-surgery)
  - [Beginning Flutter — Understanding Tree](https://medium.com/@JediPixels/beginning-flutter-understanding-the-widget-tree-3513c94dc356)
- **Immutability** *[Personal Recommendation / Opinion]* `(layout)`
  - Immutability in Flutter refers to objects that cannot be changed once they are created. In Flutter, immutability is used to ensure that objects in the widget tree are not modified…
  - [Immutable Data in Flutter](https://dart.academy/immutable-data-patterns-in-dart-and-flutter/)
- **Fastlane** *[Personal Recommendation / Opinion]* `(layout)`
  - Fastlane is an open-source tool suite that automates the release process for mobile applications. It handles repetitive tasks such as generating screenshots, managing code signing…
  - [Fast Lane - CI/CD in Flutter](https://docs.flutter.dev/deployment/cd)
- **Codemagic** *[Alternative Option - Pick this or purple]* `(layout)`
  - Codemagic is a continuous integration and continuous delivery platform specifically designed to automate the build, test, and release process for Flutter applications. It integrat…
  - [Codemagic - Flutter](https://codemagic.io/start/)
  - [Create a build archive with Codemagic](https://docs.flutter.dev/deployment/ios#create-a-build-archive-with-codemagic-cli-tools)
- **Bitrise** *[Personal Recommendation / Opinion]* `(layout)`
  - Bitrise is a cloud-based continuous integration and delivery (CI/CD) platform that can be used with Flutter mobile app development. Bitrise provides a comprehensive suite of tools…
  - [Adding a Flutter app to Bitrise](https://devcenter.bitrise.io/en/getting-started/quick-start-guides/getting-started-with-flutter-apps.html)
- **GitHub Actions** *[Alternative Option - Pick this or purple]* `(layout)`
  - GitHub Actions is a workflow automation tool provided by GitHub that can be used to automate various tasks in a Flutter mobile app development process. With GitHub Actions, develo…
  - [GitHub Actions](https://github.com/features/actions)
  - [Flutter - GitHub Actions](https://github.com/nabilnalakath/flutter-githubaction)
- **Firebase App Distribution** *[Personal Recommendation / Opinion]* `(layout)`
  - Firebase App Distribution is a service that allows developers to easily distribute pre-release versions of their applications to trusted testers. It provides a centralized dashboa…
  - [Firebase Hosting](https://firebase.google.com/docs/hosting)

## 18. CI/CD

CI/CD (Continuous Integration and Continuous Deployment) is a software development practice that helps to automate the process of building, testing, and deploying mobile apps, including Flutter apps. With CI/CD, developers can automate the build, test, and de…

  - [CI/CD - Flutter](https://docs.flutter.dev/deployment/cd)

*No subtopics.*

## 19. Analytics

Analytics is a key aspect of understanding user behavior and measuring app performance for Flutter apps. There are a number of analytics tools available for Flutter apps, each with their own set of features and benefits.

  - [Top Flutter Analytics](https://fluttergems.dev/analytics-consumer-insights/)
  - [Flutter Analytics using Firebase](https://www.youtube.com/watch?v=31KpJXqCayo)

- **Firebase Analytics** *[Alternative Option - Pick this or purple]*
  - Firebase Analytics is a free analytics tool provided by Google that helps to understand user behavior and measure app performance for mobile apps, including those built with Flutt…
  - [Flutter - Firebase](https://docs.flutter.dev/development/data-and-backend/firebase)
  - [How To Add Firebase Analytics in Flutter](https://medium.datadriveninvestor.com/how-to-add-firebase-analytics-to-your-flutter-app-641fbda1d224?gi=ad489389a531)
- **Google Analytics** *[Alternative Option - Pick this or purple]* `(layout)`
  - Google Analytics is a free web analytics service provided by Google that helps to understand user behavior and measure app performance for mobile apps, including those built with…
  - [Google Analytics for Firebase](https://firebase.flutter.dev/docs/analytics/overview/)

## 20. Deployment

Deployment in Flutter refers to the process of releasing a Flutter app to end-users. Deploying a Flutter app involves a combination of technical skills and experience, as well as knowledge of the relevant app stores and their policies and requirements.

  - [Web Deployment](https://dart.dev/web/deployment)

- **Deployment Guidelines & Protocols** *[Personal Recommendation / Opinion]* `(layout)`
  - Deployment guidelines and protocols in Flutter encompass the standardized procedures and best practices required to prepare, build, and release applications to app stores or inter…
  - [Deployment](https://docs.flutter.dev/deployment)
  - [The Complete Flutter Android Deployment Guide: From Code to Play Store (2026 Edition)](https://medium.com/@izhar-khan/the-flutter-release-gauntlet-part-1-taming-the-green-robot-fa47a9edcf8c)
- **AppStore** *[Personal Recommendation / Opinion]* `(layout)`
  - The App Store is Apple's platform for distributing iOS and iPadOS applications. Publishing a Flutter app there requires an Apple Developer account, app metadata, signing with cert…
- **Playstore** *[Personal Recommendation / Opinion]* `(layout)`
  - The Google Play Store is an online store for Android apps, games, and other digital content. It is operated by Google and is the official app store for Android devices.
  - [Build and Release an Android App](https://docs.flutter.dev/deployment/android)
  - [Publish your App - Android Developer](https://developer.android.com/studio/publish)
  - [Publishing Flutter App To PlayStore](https://medium.flutterdevs.com/publishing-flutter-app-to-playstore-fa7543b61a7b)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### IDEs

- **Flutter CLI**
  - Flutter CLI (Command Line Interface) is a command-line tool that is used to develop, build, and run Flutter applications. It provides a set of commands and tools that developers c…
- **FVM (Flutter Version Manager)**
  - Flutter version manager is a tool used to manage different versions of Flutter SDK on a developer's machine. Flutter is a popular open-source mobile application development framew…
- **VS Code**
  - VS Code is a lightweight but powerful code editor developed by Microsoft that provides comprehensive support for Flutter development. It includes a dedicated extension that offers…
- **Android Studio**
  - Android Studio is the official integrated development environment for Android app development, built by Google on the JetBrains IntelliJ IDEA platform. It provides a comprehensive…
- **IntelliJ IDEA**
  - IntelliJ IDEA is a powerful Integrated Development Environment (IDE) created by JetBrains. Essentially, it's a software application that provides comprehensive facilities to compu…

### Other side boxes

- **Authentication**
  - Firebase Authentication is a service provided by Firebase that allows you to easily add user authentication to your Flutter app. With Firebase Authentication, you can authenticate…
- **Change Notifier**
  - Flutter's ChangeNotifier is a fundamental class for state management in Flutter. It allows developers to handle and notify listeners of data changes, ensuring efficient updates to…
