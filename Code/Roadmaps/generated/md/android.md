# Android Developer

**Track:** `android`
**Type:** role
**Source stats:** 113 content boxes, 33 content edges, 11 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Pick a Language

Android development primarily uses Kotlin and Java. Kotlin is Google's officially preferred language since 2019, but Java remains fully supported and is still present in many existing codebases and libraries.

  - [Pick a Language](https://developer.android.com/studio/write/java8-support)
  - [Kotlin vs Java](https://developer.android.com/kotlin)

- **Kotlin**
  - Kotlin is a statically typed programming language developed by JetBrains and officially endorsed by Google for Android development. It runs on the JVM and is fully interoperable w…
  - [Visit the Dedicated Kotlin Roadmap](https://roadmap.sh/kotlin)
  - [Kotlin](https://kotlinlang.org/)
  - [Kotlin Documentation](https://kotlinlang.org/docs/home.html)
  - +1 more

## 2. The Fundamentals

The fundamentals cover the core programming and tooling concepts needed before building Android apps. This includes understanding Kotlin or Java basics, object-oriented programming principles, data structures and algorithms, Gradle as the build system, and ho…

  - [The Fundamentals](https://developer.android.com/guide/components/fundamentals)

- **Development IDE**
  - Android Studio is the official integrated development environment for Android development. It is built on IntelliJ IDEA and provides tools for code editing, debugging, performance…
  - [Android Studio](https://developer.android.com/studio)
  - [Android Studio Documentation](https://developer.android.com/studio/intro)
  - [Android Studio Tutorial (2024 Edition) - Part 1](https://www.youtube.com/watch?v=saKrGCWlJDs)
- **Basics of Kotlin**
  - Kotlin is a concise, multi-platform, and fun language developed by JetBrains. Learn how to use Kotlin for Android, server-side, and cross-platform development, and explore its fea…
  - [Visit the Dedicaated Kotlin Roadmap](https://roadmap.sh/kotlin)
  - [Kotlin](https://kotlinlang.org/)
  - [Kotlin Docs](https://kotlinlang.org/docs/getting-started.html)
- **Basics of Kotlin**
  - The basics of Kotlin cover the syntax and core concepts needed to write Kotlin programs. This includes variables, data types, control flow, functions, lambdas, classes, and Kotlin…
  - [Object-Oriented Programming - Wikipedia](https://en.wikipedia.org/wiki/Object-oriented_programming)
  - [OOP in Kotlin](https://developer.android.com/codelabs/basic-android-kotlin-compose-classes-and-objects)
- **Data Structures and Algorithms**
  - Data structures and algorithms cover how data is organized and processed efficiently in code. Common structures include lists, maps, sets, stacks, and queues; common algorithmic t…
  - [Data Structures and Algorithms in Android](https://medium.com/@pranamsharma.1997/importance-of-data-structure-and-algorithms-in-android-app-development-75eed9f73909)
- **What is and how to use Gradle?**
  - Gradle is the build system used in Android projects to compile code, manage dependencies, and package applications. It uses Groovy or Kotlin DSL scripts to define project configur…
  - [Gradle Build Tool](https://docs.gradle.org/current/userguide/userguide.html)
  - [Gradle Documentation](https://docs.gradle.org/current/userguide/getting_started_eng.html)
  - [Gradle Course for Beginners - 55minutes](https://www.youtube.com/watch?v=R6Z-Sxb837I)
  - +1 more
- **Create a Basic Hello World App**
  - Creating a Hello World app is the starting point for hands-on Android development. It involves setting up a new project in Android Studio, writing a simple activity, and running i…
  - [Create Your First Android Application](https://developer.android.com/codelabs/basic-android-kotlin-compose-first-app)

## 3. Version Control

Version control systems track changes to code over time and enable collaboration among developers. In Android development, Git is the standard version control tool, and platforms like GitHub, GitLab, and Bitbucket are used to host and manage repositories.

  - [What is Git? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [Version Control Systems](https://en.wikipedia.org/wiki/Version_control)
  - [What is Git? Explained in 2 minutes](https://www.youtube.com/watch?v=2ReR1YJrNOM)

- **Java** `(layout)`
  - Java was the original language for Android development and remains supported on the Android platform. It is a statically typed, object-oriented language that runs on the JVM. Many…
  - [Visit the dedicated Java Roadmap](https://roadmap.sh/java)
  - [Java](https://www.oracle.com/java/technologies/javase-jdk11-downloads.html)
  - [Java Documentation](https://docs.oracle.com/en/java/javase/11/docs/api/)
- **Git**
  - `Git` is a highly efficient and flexible distributed version control system that was created by **Linus Torvalds**, the creator of Linux. It allows multiple developers to work on…
  - [Visit the Dedicated Git and GitHub Roadmap](https://roadmap.sh/git-github)
  - [Why use Git? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [Git by Example - Learn Version Control with Bite-sized Lessons](https://antonz.org/git-by-example/)
  - +1 more
- **GitHub**
  - **GitHub** is a cloud-based hosting service for managing software version control using Git. It provides a platform for enabling multiple developers to work together on the same p…
  - [Git and GitHub Roadmap](https://roadmap.sh/git-github)
  - [GitHub](https://github.com/)
  - [GitHub Documentation](https://docs.github.com/)
- **Bitbucket**
  - Bitbucket is a Git repository hosting service by Atlassian. It integrates with other Atlassian tools like Jira and Confluence, making it a common choice for teams already using At…
  - [Bitbucket](https://bitbucket.org/)
  - [Bitbucket for Developers](https://www.atlassian.com/software/bitbucket)
- **GitLab**
  - GitLab is a DevOps platform that includes Git repository hosting, CI/CD pipelines, issue tracking, and a container registry in a single product. It can be used as a cloud service…
  - [GitLab](https://about.gitlab.com/)
  - [GitLab Documentation](https://docs.gitlab.com/)

## 4. App Components

App components are the building blocks of an Android application. The four main types are Activities, Services, Broadcast Receivers, and Content Providers. Each serves a different purpose and has its own lifecycle managed by the Android system.

  - [App Fundamentals](https://developer.android.com/guide/components/fundamentals)
  - [Android App Components](https://medium.com/android-hunger/android-app-components-activities-fragments-and-intents-ed7373455555)

- **Activity**
  - An Activity represents a single screen in an Android app with a user interface. Apps are typically made up of multiple activities that users navigate between. Activities have a li…
  - [Android Activity](https://developer.android.com/reference/android/app/Activity)
  - [Mastering Android Activities](https://medium.com/deuk/mastering-the-android-activity-lifecycle-best-practices-1d10f15d060a)

## 5. Interface and Navigation

In Android development, the concepts of "Interface" and "Navigation" are crucial. The "Interface" often refers to the Graphical User Interface (GUI) that users interact with. This includes buttons, text fields, image views, scroll views and other UI elements…

  - [Android Developers: Interface](https://developer.android.com/guide/topics/ui/declaring-layout.html)
  - [Android Developers: Navigation](https://developer.android.com/guide/navigation)

- **Jetpack Compose**
  - `Jetpack Compose` is a modern toolkit for building native Android UI. It simplifies and accelerates UI development on Android with less code, powerful tools, and intuitive Kotlin…
  - [Jetpack Compose](https://developer.android.com/jetpack/compose)
  - [Compose layout basics](https://developer.android.com/develop/ui/compose/layouts/basics)
  - [Jetpack Compose Crash Course](https://www.youtube.com/watch?v=6_wK_Ud8--0)
- **App Shortcuts**
  - App shortcuts in Android are designed to provide quick and convenient routes to specific actions or functions within your app from the device home screen. To use them, long-press…
  - [App Shortcuts](https://developer.android.com/guide/topics/ui/shortcuts)
- **Animations** `(layout)`
  - `Animations` can add visual cues that notify users about what's going on in your app. They are especially useful when the UI changes state, such as when new content loads or new a…
  - [Google developers: Animations](https://developer.android.com/develop/ui/views/animations/overview)
  - [Google developers: Animations](https://www.youtube.com/watch?v=N_x7SV3I3P0)
- **Navigation Components** `(layout)`
  - The **Navigation Components** are part of Android Jetpack and are designed to simplify the implementation of navigation in your Android app. These components help you follow best…
  - [Navigation Components](https://developer.android.com/guide/navigation)

## 6. Architecture and Design Patterns

**Design Architecture** refers to structuring the code in a way that increases its readability, maintainability, and testability. There are several ways to design architecture like Model-View-Controller (MVC), Model-View-Intent (MVI). Each of these define the…

  - [Android Architecture Components](https://developer.android.com/topic/libraries/architecture)
  - [Model-View-Controller (MVC)](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller)
  - [Model-View-Presenter (MVP)](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93presenter)
  - [Model-View-ViewModel (MVVM)](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93viewmodel)
  - +1 more

- **MVI** `(layout)`
  - MVI (Model-View-Intent) is an architectural pattern where user actions are modeled as Intents that flow into the Model, which produces a new immutable State rendered by the View.…
  - [MVI with Kotlin](https://proandroiddev.com/mvi-architecture-with-kotlin-flows-and-channels-d36820b2028d)

## 7. Storage

On Android devices, storage refers to where your data such as apps, photos, videos, and music are saved. It can be categorized into two types: internal and external storage. Internal Storage is where data is stored that's tied directly to your app. This data…

  - [Storage](https://developer.android.com/guide/topics/data/data-storage)

- **Shared Preferences**
  - Shared Preferences in Android are used to store data in key-value pairs. It works similar to a tiny database where you can save small pieces of data such as settings or the state…
  - [Shared Preferences Documentation](https://developer.android.com/training/data-storage/shared-preferences)
  - [SharedPreferences in Android](https://www.youtube.com/watch?v=rJ3uwqko9Ew)
- **DataStore**
  - DataStore is Jetpack's modern replacement for Shared Preferences. It provides two implementations: Preferences DataStore for key-value storage and Proto DataStore for typed, schem…
  - [Documentation](https://developer.android.com/topic/libraries/architecture/datastore)
  - [Introduction to DataStore](https://www.youtube.com/watch?v=9ws-cJzlJkU&list=PLWz5rJ2EKKc8to3Ere-ePuco69yBUmQ9C)
- **Room Database**
  - Room is an Android Jetpack library that provides an abstraction layer over SQLite. It uses annotations to define database entities, Data Access Objects (DAOs), and queries, and it…
  - [Room Database](https://developer.android.com/training/data-storage/room)
  - [The Full Beginner's Guide for Room in Android](https://www.youtube.com/watch?v=bOd3wO0uFr8&t=10s)
- **MVP** `(layout)`
  - MVP (Model-View-Presenter) is an architectural pattern where the Presenter acts as a mediator between the View and the Model. The View delegates user actions to the Presenter, whi…
  - [Model View Presenter](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93presenter)
- **MVC** `(layout)`
  - MVC (Model-View-Controller) is an architectural pattern that divides an application into three components: the Model holds data and business logic, the View renders the UI, and th…
  - [MVC](https://developer.mozilla.org/en-US/docs/Glossary/MVC)
  - [Model View Controller](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller)
- **File System**
  - The Android file system allows apps to read and write files to internal storage, external storage, and cache directories. Internal storage is private to the app, while shared stor…
  - [Android File System](https://developer.android.com/training/data-storage/)
  - [Android File System](https://www.androidauthority.com/android-file-system-1010817/)

## 8. Android Security

Android security encompasses the strategies and techniques used to protect Android devices and the data they contain from unauthorized access, use, disclosure, disruption, modification, or destruction. It involves various layers of protection, including hardw…

  - [Security checklist](https://developer.android.com/privacy-and-security/security-tips)
  - [Improve your app's security](https://developer.android.com/privacy-and-security/security-best-practices)
  - [Cryptography](https://developer.android.com/privacy-and-security/cryptography)
  - [Android Keystore system](https://developer.android.com/privacy-and-security/keystore)

- **Repository Pattern** `(layout)`
  - The `Repository Pattern` separates the data sources from the rest of the application. It acts as a mediator between different data sources, such as persistent models, web services…
  - [Repository Pattern](https://en.wikipedia.org/wiki/Repository_pattern)

## 9. Network

In Android, the `Network` component offers vital capabilities that enable communication and interaction among users, between users and remote servers, and between users and cloud services. Android provides a variety of APIs and services to interact with netwo…

  - [Network](https://developer.android.com/guide/topics/connectivity)
  - [ConnectivityManager](https://developer.android.com/reference/android/net/ConnectivityManager)
  - [WifiManager](https://developer.android.com/reference/android/net/wifi/WifiManager)

- **Builder Pattern** `(layout)`
  - The **Builder Pattern** in Android is used to construct complex objects step by step. It separates the construction of an object from its representation. The pattern involves a `B…
  - [Builder Pattern](https://developer.android.com/kotlin/style-guide#builder-pattern)
  - [Android Builder Pattern](https://medium.com/kayvan-kaseb/builder-design-pattern-in-android-a38dccb75485)
- **Factory Pattern** `(layout)`
  - The Factory pattern provides an interface for creating objects without specifying their exact class. It centralizes object creation logic, making it easier to swap implementations…
  - [Android: Factory Pattern](https://developer.android.com/guide/components/intents-filters#factory)
- **Retrofit** `(layout)`
  - Retrofit is a type-safe HTTP client for Android. It's designed to connect your application with an API or a back-end web service. Retrofit uses annotations to encode details about…
  - [Retrofit Documentation](https://square.github.io/retrofit/)
  - [Retrofit in Android Studio](https://www.youtube.com/watch?v=KJSBsRKqNwU)
- **Observer Pattern** `(layout)`
  - The Observer pattern defines a one-to-many dependency where multiple observers are notified automatically when a subject changes state. In Android, this pattern is the foundation…
  - [Observer Pattern](https://en.wikipedia.org/wiki/Observer_pattern)
  - [Observer Pattern](https://refactoring.guru/design-patterns/observer)
- **OkHttp** `(layout)`
  - `OkHttp` is an HTTP client that's extremely efficient, enabling several advanced features in Android app or other platforms that use Java. Developed by Square, it's built for high…
  - [OkHttp](https://square.github.io/okhttp/)
  - [OkHttp on GitHub](https://github.com/square/okhttp)
- **Flow** `(layout)`
  - `Flow` in Android development is part of the Kotlin Coroutines library. It is a type that can emit multiple values sequentially, making it perfect for working with any data stream…
  - [Flow](https://kotlinlang.org/docs/flow.html)
- **Apollo-Android** `(layout)`
  - Apollo Android is a GraphQL client for Android and Kotlin that generates type-safe Kotlin models from a GraphQL schema and query files. It handles query execution, caching, and su…
  - [Apollo Android](https://www.apollographql.com/docs/kotlin/v2/)
  - [Apollo Docs](https://www.apollographql.com/docs/kotlin/)
  - [apollographql/apollo-kotlin - GraphQL for Android](https://github.com/apollographql/apollo-kotlin)
- **RxKotlin** `(layout)`
  - `RxKotlin` is a lightweight library that adds convenient extension functions to `RxJava`. It allows developers to use RxJava with Kotlin in a more idiomatic way, thus making code…
  - [RxKotlin](https://github.com/ReactiveX/RxKotlin)
- **Timber** `(layout)`
  - Timber is a logging utility library for Android built on top of the standard android.util.Log API. It provides a cleaner logging interface, automatically includes class names in l…
  - [Timber on GitHub](https://github.com/JakeWharton/timber)
- **LiveData** `(layout)`
  - LiveData is a lifecycle-aware observable data holder from Android Jetpack. It delivers updates to UI observers only when they are in an active lifecycle state, preventing crashes…
  - [LiveData](https://developer.android.com/topic/libraries/architecture/livedata)
- **Leak Canary** `(layout)`
  - LeakCanary is an open-source memory leak detection library for Android. It automatically monitors objects that should be garbage collected and reports leaks with a detailed analys…
  - [Leak Canary](https://square.github.io/leakcanary/)
  - [LeakCanary on GitHub](https://github.com/square/leakcanary)

## 10. Asynchronism

Asynchronism in Android refers to running operations outside the main thread to prevent blocking the UI. Android provides several tools for this: Kotlin Coroutines as the modern recommended approach, Threads for low-level concurrency, RxJava and RxKotlin for…

  - [Asynchronous Tasks](https://developer.android.com/guide/background)
  - [Asynchronous Task Execution](https://medium.com/@cpvasani48/asynchronous-task-execution-in-android-a-guide-with-example-44732744f3b8)

- **Coroutines** `(layout)`
  - Kotlin Coroutines are a concurrency framework that allows writing asynchronous code in a sequential, readable style. They are lightweight, support structured concurrency, and inte…
  - [Coroutines](https://kotlinlang.org/docs/coroutines-overview.html)
- **Threads** `(layout)`
  - Threads are the basic unit of concurrency in the JVM. Android runs UI operations on the main thread and requires network, database, and other slow operations to run on background…
  - [Threads](https://developer.android.com/guide/components/processes-and-threads)
- **RxJava** `(layout)`
  - RxJava (Reactive Extensions for the JVM) is a powerful library for composing asynchronous and event-based programs using observable sequences in Java. If you are an Android develo…
  - [RxJava on GitHub](https://github.com/ReactiveX/RxJava)
- **RxKotlin** `(layout)`
  - RxKotlin is a lightweight Kotlin extension library for RxJava. It adds idiomatic Kotlin extension functions and DSL-style utilities for working with RxJava observables. Developers…
  - [ReactiveX/RxKotlin - RxKotlin on GitHub](https://github.com/ReactiveX/RxKotlin)
- **WorkManager** `(layout)`
  - WorkManager is a Jetpack library for scheduling deferrable, guaranteed background work. It supports constraints like requiring network connectivity or charging, survives app resta…
  - [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)

## 11. Common Services

Common Services covers widely used Google and third-party platform services that Android apps integrate with. These include Google Maps for location and mapping, Google Play Services for platform features, AdMob for advertising, and Firebase for a range of ba…

  - [Common Services](https://developer.android.com/guide/components/services)

- **Google Play Services** `(layout)`
  - Google Play Services is a background service that provides core Google APIs to Android apps, including authentication, location, maps, and in-app payments. It is automatically upd…
  - [Google Play Services](https://developer.android.com/google/play-services)
  - [Google Play Services Documentation](https://developers.google.com/android/guides/overview)
- **Google Maps** `(layout)`
  - The Google Maps SDK for Android allows apps to embed interactive maps, display markers, draw routes, and access geolocation data. It is used in apps that require navigation, locat…
  - [Google Maps](https://developers.google.com/maps/documentation/android-sdk/overview)
  - [Google Maps Documentation](https://developers.google.com/maps/documentation/android-sdk/intro)
- **Espresso** `(layout)`
  - Espresso is a testing framework provided by Android to create UI tests for Android applications. It automatically synchronizes your test actions with the UI of your application, e…
  - [Espresso](https://developer.android.com/training/testing/espresso)
- **JUnit** `(layout)`
  - JUnit is the standard testing framework for unit testing Java and Kotlin code on Android. Unit tests run on the local JVM without needing a device or emulator, making them fast to…
  - [Documentation](https://developer.android.com/training/testing/local-tests)
  - [Junit for android](https://www.youtube.com/watch?v=jE1vQGVHaQA)

## 12. Linting

`Linting` in Android is a tool that analyzes the source code of your application to identify potential errors, bugs, stylistic errors, and suspicious constructs. The term Linting came from a Unix utility that examined C language source code. In Android, it no…

  - [Linting](https://developer.android.com/studio/write/lint)

- **Ktlint** `(layout)`
  - Ktlint is a Kotlin linter and formatter that enforces the official Kotlin coding style. It can run manually, as part of a Gradle build, or as a pre-commit hook. Ktlint has minimal…
  - [Ktlint](https://ktlint.github.io/)
  - [Ktlint: Static Code Analysis for Kotlin](https://github.com/pinterest/ktlint)
- **Detekt** `(layout)`
  - Detekt is a static code analysis tool for Kotlin that identifies code smells, complexity issues, potential bugs, and style violations. It is more configurable than Ktlint and cove…
  - [Detekt](https://detekt.dev/)
  - [Detekt: Static Code Analysis for Kotlin](https://github.com/detekt/detekt)

## 13. Testing

Testing in Android ensures that app code behaves correctly and that UI interactions work as expected. JUnit is used for unit testing business logic, while Espresso handles UI testing by simulating user interactions on a device or emulator.

  - [Testing](https://developer.android.com/training/testing)

*No subtopics.*

## 14. Debugging

Debugging in Android involves identifying and fixing issues in app behavior, performance, and memory usage. Android Studio provides a built-in debugger, and specialized tools like Jetpack Benchmark, Chucker, LeakCanary, and Timber address specific categories…

  - [Debugging](https://developer.android.com/studio/debug)

- **Chucker** `(layout)`
  - Chucker is an in-app HTTP inspector for Android. It intercepts OkHttp network requests and responses and displays them in a dedicated UI within the app during development. Chucker…
  - [ChuckerTeam/chucker - Chucker On GitHub](https://github.com/ChuckerTeam/chucker)
  - [Network Traffic Inspection with Chucker](https://medium.com/tech-takeaways/simple-android-network-traffic-inspection-with-chucker-and-seismic-1e6162c51f64)
- **Jetpack Benchmark**
  - Jetpack Benchmark is a library within the Android Jetpack Suite that allows developers to quickly and accurately measure the performance of their apps. This library can help measu…
  - [Jetpack Benchmark](https://developer.android.com/studio/profile/benchmark)

## 15. Distribution

Distribution covers how Android apps are packaged and delivered to users. This includes generating a signed APK or AAB for release, and publishing through channels like the Google Play Store or Firebase App Distribution for internal testing and staged rollout…

  - [Google Play Developer Distribution](https://developer.android.com/distribute)

- **Firebase Distribution**
  - Firebase Distribution is a development tool within the Google Firebase suite that allows you to share pre-release versions of your Android apps with your development team. It enab…
  - [Firebase Distribution](https://firebase.google.com/docs/app-distribution)
- **Signed APK**
  - A signed APK is an Android application package that has been digitally signed with a developer's certificate. Signing is required before an app can be published to the Google Play…
  - [Signing Your App](https://developer.android.com/studio/publish/app-signing)
- **Google Playstore**
  - The Google Play Store is the official marketplace for distributing Android apps to users worldwide. Publishing an app requires a Google Play developer account, a signed AAB or APK…
  - [Google Play Store](https://play.google.com/store)
  - [Google Play Store Documentation](https://developer.android.com/distribute/googleplay)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Layouts

- **Services**
  - A Service is an app component that performs long-running operations in the background without a user interface. Services handle tasks like playing music, downloading files, or pro…
- **Content Provider**
  - A Content Provider manages access to a structured set of data and provides a standard interface for sharing data between apps. Platform apps like Contacts, Calendar, and Media Sto…
- **Broadcast Receiver**
  - A Broadcast Receiver is a component that listens for system-wide broadcast announcements. Common broadcasts include events like device boot, network connectivity changes, or batte…
- **Column and Row in Compose**
  - Column and Row are fundamental layout composables in Jetpack Compose used to arrange items vertically (Column) or horizontally (Row). They provide a simple and intuitive way to or…
- **Lazy Column and Row**
  - LazyColumn and LazyRow are composable functions in Jetpack Compose that efficiently display a large number of items in a scrollable list. Instead of composing all items at once, t…
- **Box Layout**
  - A Box layout allows you to arrange UI elements in a single direction, either vertically or horizontally. It's a simple and effective way to organize views in a row or a column, pr…
- **Scaffold**
  - Scaffold, in simple terms, is a structure that provides a foundation for building a user interface. It typically includes common screen elements like an app bar (top bar), a body…
- **ConstraintLayout**
  - ConstraintLayout is a flexible and powerful layout manager for Android that allows you to position and size views using constraints relative to other views, the parent layout, or…
- **TextView**
  - TextView displays text to the user. It's a fundamental UI element in Android used to show static or dynamically updated content. You can customize the appearance of the text, incl…

### Elements

- **Intent**
  - Intent in Android is a software mechanism used for late runtime binding between components, such as activities, content providers, and services. It is essentially a passive data s…
- **Implicit Intents**
  - **Implicit Intents** do not specify the target component explicitly like Explicit Intents. Instead, they allow the system to find a suitable component matching the Intent descript…
- **Explicit Intents**
  - **Explicit Intents** are primarily used within an application's own boundaries. In explicit intents you specify the component that needs to be responded to the intent. Therefore,…
- **Intent Filters**
  - Intent filters declare what types of intents a component can receive. They are defined in the AndroidManifest.xml file and describe the actions, data types, and categories a compo…
- **Text in Android Development**
  - Text in Android refers to the display and manipulation of textual information within an application. It involves using UI elements like TextViews and EditTexts to show static text…
- **Image**
  - An image, in the context of Android development, refers to a visual representation displayed within an application's user interface. It allows developers to incorporate graphics,…
- **Button**
  - A button is a fundamental UI element that triggers an action when tapped or clicked by the user. It allows users to initiate specific tasks within an application, such as submitti…

### UI Patterns

- **Activity LifeCycle**
  - The Activity lifecycle is a set of states and callbacks that an Activity goes through from creation to destruction. Key callbacks include onCreate, onStart, onResume, onPause, onS…
- **State Changes**
  - State changes occur when an Activity transitions between lifecycle states due to user actions or system events. Common triggers include pressing the Home button, rotating the devi…
- **Tasks & Backstack**
  - A task is a collection of activities that the user interacts with to accomplish a goal, and the back stack keeps track of the order in which those activities were opened. When the…
- **BottomSheet**
  - A BottomSheet is a UI pattern that presents supplementary content from the bottom edge of the screen. It typically appears as a sheet that slides up to reveal more information or…
- **Drawer**
  - The **Navigation Drawer** in Android is a sliding menu from the left that simplifies navigation between important app links. It opens by sliding or via an icon in the `ActionBar`.…
- **Animations**
  - Animations, in a broad sense, are visual effects that give the impression of movement by rapidly displaying a sequence of images or frames. In the context of user interfaces, anim…
- **Drawer**
  - A Drawer is a panel that slides in from the edge of the screen to display navigation options and app content. Typically, it's triggered by a "hamburger" menu icon and provides a h…
- **ConstraintLayout**
  - ConstraintLayout is a layout manager in Android that gives you flexible control over the positioning and sizing of views within your user interface. It allows you to create comple…

### Navigation & State

- **TextField**
  - A TextField allows users to input and edit text on the screen. It provides a visual component, such as a box or line, where users can type in characters, typically using an on-scr…
- **Card**
  - In Jetpack Compose, a Card is a composable that provides a container with a rounded corner background and a subtle shadow. It's used to group related pieces of information, creati…
- **ViewModel State**
  - ViewModel state refers to the data held within a ViewModel class that persists across configuration changes, such as screen rotations. It allows your UI data to survive these chan…
- **Side Effects**
  - In Jetpack Compose, side effects are actions that occur outside the composable function itself, such as updating a database, making a network request, or using shared mutable stat…
- **RecyclerView**
  - RecyclerView is a flexible and efficient view for displaying large sets of data in a scrollable list. It provides a mechanism for reusing view holders, which reduces memory consum…

### Legacy : XML Views

- **Icon in Compose**
  - In Jetpack Compose, an `Icon` is a composable function that displays a graphical image. You can use it to show vector drawables, raster images, or even custom shapes. It's a funda…
- **NavHost**
  - A NavHost is a special Android UI component, typically a Fragment, within your app that serves as a central point for navigating between different destinations. It's like the cont…
- **remember / State**
  - remember is a Compose function that retains a value across recompositions within a composable. Combined with mutableStateOf, it creates a state holder that triggers recomposition…
- **ImageView**
  - ImageView is a UI component that displays images in an Android application. It's used to show pictures, icons, and other visual content to users. You can set the image source from…
- **Fragments**
  - A `Fragment` represents a reusable portion of your app's UI. A fragment defines and manages its own layout, has its own lifecycle, and can handle its own input events. Fragments c…

### Firebase

- **Authentication**
  - Firebase Authentication provides backend services for authenticating users with email and password, phone numbers, or federated identity providers like Google, Facebook, and Apple…
- **Crashlytics**
  - `Crashlytics` is a lightweight, real-time crash reporter that helps you track, prioritize, and fix stability issues that dismantle your app's quality. It delivers fast and precise…
- **Remote Config**
  - Firebase Remote Config allows developers to change the behavior and appearance of an Android app without publishing an app update. Configuration values are stored in the cloud and…
- **Cloud Messaging**
  - Firebase Cloud Messaging (FCM) is a cross-platform messaging service for delivering push notifications and data messages to Android apps. Notifications can target individual devic…
- **FireStore**
  - Firestore is Firebase's scalable, flexible NoSQL cloud database. It stores data as collections of documents and supports real-time listeners that push updates to connected clients…
- **Google AdMob**
  - Google AdMob is a mobile advertising platform designed for app developers to monetize their apps by displaying ads from over 1 million Google advertisers. AdMob supports a wide ra…

### Other side boxes

- **MVVM**
  - MVVM (Model-View-ViewModel) is an architectural pattern that separates the UI layer (View) from the business logic and state layer (ViewModel). The ViewModel exposes state and eve…

### Ways to distribute

- **RxJava**
  - RxJava, standing for Reactive Extensions for the JVM, is a library in the Java and Android ecosystem that allows developers to write asynchronous, event-based programs. It is deve…
- **Dependency Injection**
  - Dependency Injection (DI) is a technique where objects receive their dependencies from an external source rather than creating them internally. In Android, DI frameworks manage th…
- **Dagger**
  - Dagger is a compile-time dependency injection framework for Java and Kotlin. It generates efficient DI code based on annotations, avoiding reflection at runtime. Dagger has a stee…
- **Hilt**
  - Hilt is a dependency injection library for Android that reduces the boilerplate code that you would normally need to write when setting up manual dependency injection in your proj…
- **Koin**
  - Koin is a lightweight dependency injection framework developed specifically for Kotlin developers. It uses functional resolution only - no proxy, no code generation, no reflection…

## Needs a human look

- 1 archived items could not be placed

## Unplaced archived items

- Kodein (`dc7k50PjCYZcElHhCk66p`): no matching graph node
