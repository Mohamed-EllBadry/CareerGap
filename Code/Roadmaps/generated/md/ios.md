# iOS Developer

**Track:** `ios`
**Type:** role
**Source stats:** 169 content boxes, 59 content edges, 16 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Objective-C

Objective-C is the original language for iOS and macOS development, widely used before Swift's introduction in 2014. It is a superset of C with Smalltalk-style message passing and object-oriented features. Many older iOS codebases and some Apple frameworks ar…

  - [Programming with Objective-C](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html#//apple_ref/doc/uid/TP40011210)

- **Interoperability with Swift** `(layout)`
  - Swift and Objective-C can coexist in the same Xcode project through a bridging header mechanism. Swift code can call Objective-C APIs, and Objective-C code can use Swift classes m…
  - [Swift and Objective-C Interoperability](https://developer.apple.com/videos/play/wwdc2015/401/)
  - [Bridging Swift And Objective C](https://www.youtube.com/watch?v=Wp_-8tE85hE)
- **Objective-C Basics**
  - Objective-C basics cover the core syntax and concepts needed to read and write Objective-C code. This includes pointers, message syntax, classes, categories, protocols, and proper…

## 2. Pick a Language

iOS development primarily uses Swift and Objective-C. Swift is Apple's modern recommended language for new projects, while Objective-C is still present in many legacy codebases and system frameworks.

  - [Swift Programming Tutorial | FULL COURSE | Absolute Beginner](https://www.youtube.com/watch?v=CwA1VWP0Ldw)
  - [Swift Programming For Beginners - No Programming Experience](https://www.udemy.com/course/swift-programming-for-beginners-no-experience/)
  - [Swift Programming Tutorial – Full Course for Beginners](https://www.youtube.com/watch?v=8Xg7E9shq0U)
  - [Learn Swift Fast (2020) - Full Course For Beginners](https://www.youtube.com/watch?v=FcsY1YPBwzQ)

*No subtopics.*

## 3. Swift (Recommended)

Swift is Apple's modern, statically typed programming language for iOS, macOS, watchOS, and tvOS development. Introduced in 2014, it has become the recommended choice for new iOS projects. Swift features a clean syntax, strong type inference, optionals for sa…

  - [Visit the Dedicated Swift & Swift UI Roadmap](https://roadmap.sh/swift-ui)
  - [Programiz - Swift Programming Tutorials](https://www.programiz.com/swift-programming)
  - [HackingWithSwift - 100 Days of Swift](https://www.hackingwithswift.com/100)
  - [Swift Documentation](https://www.swift.org/documentation/)

- **History and Why Swift?**
  - Swift was introduced by Apple in 2014 to address the limitations of Objective-C in terms of safety, performance, and developer experience. It was designed to be faster, more expre…
  - [Visit the Dedicated Swift & Swift UI Roadmap](https://roadmap.sh/swift-ui)
  - [About Swift](https://www.swift.org/about/)
  - [A Brief History](https://www.youtube.com/watch?v=4P_ZsOqELBo)
- **Benefits over Objective-C** `(layout)`
  - Swift offers several advantages over Objective-C including type safety with optionals, modern syntax that reduces boilerplate, cleaner closure support, and better performance in m…
  - [Visit the Dedicated Swift & Swift UI Roadmap](https://roadmap.sh/swift-ui)
  - [Swift vs Objective-C](https://www.waldo.com/blog/swift-vs-objective-c)
- **Swift Basics** `(layout)`
  - Swift basics cover the fundamental syntax and language features needed to write Swift programs. This includes variables, constants, data types, control flow, functions, closures,…
  - [Visit the Dedicated Swift & Swift UI Roadmap](https://roadmap.sh/swift-ui)
  - [Tour of Swift](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/guidedtour)

## 4. iOS Architecture

iOS architecture refers to the design principles and patterns used to build iOS applications. It focuses on how to structure code, manage data, and ensure a smooth user experience. These architectural patterns help developers create maintainable, scalable, an…

  - [Model-View-Controller Pattern in swift (MVC) for Beginners](https://ahmedaminhassanismail.medium.com/model-view-controller-pattern-in-swift-mvc-for-beginners-35db8d479832)
  - [MVVM in iOS Swift](https://medium.com/@zebayasmeen76/mvvm-in-ios-swift-6afb150458fd)
  - [MVC Design Pattern Explained with Example](https://youtu.be/sbYaWJEAYIY?t=2)
  - [MVVM Design Pattern Explained with Example](https://www.youtube.com/watch?v=sLHVxnRS75w)

- **Core OS** `(layout)`
  - Core OS is the bottom layer of the iOS architecture, sitting directly above the hardware. It provides the Darwin kernel, security frameworks, and low-level system interfaces. Fram…
  - [Kernel API](https://developer.apple.com/documentation/kernel)
  - [System Configuration](https://developer.apple.com/documentation/systemconfiguration)
  - [Apple File System Guide](https://developer.apple.com/documentation/foundation/file-system)
  - +1 more
- **Core Services** `(layout)`
  - Core Services is the second layer of the iOS architecture and provides fundamental system capabilities that apps depend on. It includes frameworks for networking, file access, dat…
  - [Core Services Layer Overview](https://developer.apple.com/documentation/coreservices)
- **Cocoa Touch**
  - Cocoa Touch is the topmost layer of the iOS architecture and provides the frameworks developers interact with most directly, including UIKit, SwiftUI, MapKit, and GameKit. It hand…
- **Media**
  - The iOS Media Layer is a collection of frameworks and technologies that enable developers to incorporate rich multimedia experiences into their apps. It includes tools for handlin…
- **Core Graphics** `(layout)`
  - Core Graphics, also known as Quartz, is a powerful 2D graphics rendering framework in iOS. It provides essential functions for drawing shapes, images, and text, handling low-level…
  - [Core Graphics Documentation](https://developer.apple.com/documentation/coregraphics)
  - [Introduction to Core Graphics](https://www.youtube.com/watch?v=won0gA05ce0)
- **Core Animation** `(layout)`
  - Core Animation is a powerful framework in iOS that allows developers to create rich and interactive animations. It works by compositing layers, each representing a view, and uses…
  - [Core Animation Documentation](https://developer.apple.com/documentation/quartzcore)
- **AVFoundation** `(layout)`
  - AVFoundation is a comprehensive framework for working with time-based audiovisual media on iOS-based platforms. It enables developers to play, create, and edit QuickTime movies an…
  - [AVFoundation Documentation](https://developer.apple.com/av-foundation/)
  - [Learning AVFoundation](https://medium.com/@divya.nayak/learning-avfoundation-part-1-c761aad183ad)
- **Core Image** `(layout)`
  - Core Image is a powerful framework in iOS for image processing and analysis. It provides a wide array of built-in filters for tasks such as enhancing photos, applying artistic eff…
  - [Core Image Tutorial](https://www.kodeco.com/30195423-core-image-tutorial-getting-started)
  - [Core Image Documentation](https://developer.apple.com/documentation/coreimage)

## 5. Core Programming Concepts

Core programming concepts for iOS development encompass fundamental principles essential for creating efficient and robust applications. These include understanding variables, data types, control structures (like loops and conditionals), functions, and object…

  - [Programming Fundamentals](https://www.theknowledgeacademy.com/blog/programming-fundamentals/)
  - [What are the basic fundamentals of programming?](https://www.educative.io/answers/what-are-the-basic-fundamental-concepts-of-programming)

- **OOP**
  - Object-Oriented Programming **(OOP)** is a style where code is organized around "objects," which are instances of classes combining data and methods. It emphasizes encapsulation,…
  - [Object-oriented Programming in 7 minutes](https://www.youtube.com/watch?v=pTB0EiLXUC8)
- **Functional Programming**
  - Functional programming is a style of programming where code is written using pure functions, avoiding changing state and mutable data. It emphasizes the use of mathematical functi…
  - [Functional programming - A general introduction](https://www.youtube.com/watch?v=8z_bUIl_uPo)
  - [Intro to Swift for Functional Programmers](https://www.youtube.com/watch?v=rYC-TnKoi40)
- **Memory Management**
  - iOS uses Automatic Reference Counting (ARC) to manage memory. ARC tracks how many strong references point to each object and deallocates it when the count drops to zero. Developer…
  - [WWDC2021: ARC in Swift: Basics and beyond](https://developer.apple.com/videos/play/wwdc2021/10216/)
  - [ARC(Automatic Reference Counting)](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/automaticreferencecounting/)
  - [About Memory Management](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/MemoryMgmt/Articles/MemoryMgmt.html)
  - +1 more
- **Core Audio** `(layout)`
  - Core Audio is a low-level framework in iOS designed for handling audio. It provides developers with advanced capabilities for recording, processing, playing back, and streaming au…
  - [Core Audio Documentation](https://developer.apple.com/documentation/coreaudio)
  - [Working with Core Audio](https://medium.com/@ios_guru/core-audio-for-working-with-audio-7c293382ffca)
- **ViewController Lifecycle**
  - The ViewController lifecycle in iOS refers to the sequence of methods called as a view controller transitions between states. It begins with initialization, followed by loading th…
  - [ViewController Life Cycle](https://guides.codepath.com/ios/View-Controller-Lifecycle)
  - [ViewController Life Cycle in iOS](https://medium.com/@knoo/viewcontroller-life-cycle-in-ios-29f7da4acfc7)
- **Error Handling**
  - Swift provides a structured error handling model using the throw, try, and catch keywords. Functions that can fail declare throws in their signature, and callers handle errors usi…
  - [General Error Handling Rules - Google](https://developers.google.com/tech-writing/error-messages/error-handling)
  - [Error Handling Patterns](https://andreabergia.com/blog/2023/05/error-handling-patterns/)
  - [Error Handling by Timoth Cain](https://www.youtube.com/watch?v=yhJEJKG-aK8)
- **Concurrency (GCD, async/await)**
  - Concurrency in iOS allows multiple tasks to run in parallel to keep the UI responsive. Grand Central Dispatch (GCD) is the traditional approach, using dispatch queues to schedule…

## 6. Version Control

Version control enables developers to track changes to code over time and collaborate with others. Git is the standard version control tool for iOS projects, and GitHub is the most common hosting platform for iOS team repositories and open-source libraries.

  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [Why version control? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [What is Version Control?](https://www.atlassian.com/git/tutorials/what-is-version-control)
  - [Version Control System (VCS)](https://www.youtube.com/watch?v=SVkuliabq4g)

- **GitHub**
  - GitHub is a web-based platform that uses Git for version control and collaboration. It provides a centralized repository for hosting and managing Git repositories, allowing develo…
  - [GitHub Docs](https://docs.github.com/en)
  - [What is GitHub](https://blog.hubspot.com/website/what-is-github-used-for)
  - [How to Use GitHub](https://www.youtube.com/watch?v=v_1iqtOnUMg)
- **Installing** `(layout)`
  - Installing Xcode is the first step in setting up an iOS development environment. Xcode is available for free from the Mac App Store and requires macOS and sufficient disk space. A…
  - [Xcode Command Line Tools Installation](https://mac.install.guide/commandlinetools/4)
  - [How to Install Xcode on Mac](https://www.youtube.com/watch?v=F6QZ2atZrDw)
- **Preferences** `(layout)`
  - Xcode preferences allow you to customize your development environment to suit your workflow. They offer various settings across multiple tabs, including General, Accounts, Behavio…
  - [Configuring Source Control Preferences](https://developer.apple.com/documentation/xcode/configuring-source-control-preferences-in-xcode)
  - [Customize Xcode](https://help.apple.com/xcode/mac/current/#/dev9d00ebc70)
- **New Project** `(layout)`
  - To create an Xcode project for your app, select a platform template such as iOS, macOS, watchOS, or tvOS, and choose the type of app you want to develop, like a single view, game,…
  - [Creating an Xcode project for an app](https://developer.apple.com/documentation/xcode/creating-an-xcode-project-for-an-app)
  - [Build Your First iOS App For Beginners](https://www.youtube.com/watch?v=nqTcAzPS3oc)

## 7. Xcode

Xcode is Apple’s integrated development environment (IDE) for macOS, used to develop software for iOS, macOS, watchOS, and tvOS. It includes a suite of tools for designing user interfaces, writing and testing code, and debugging applications. Xcode supports m…

  - [Xcode Documentation](https://developer.apple.com/xcode/)
  - [WWDC24: What’s new in Xcode 16](https://www.youtube.com/watch?v=BAQ9EhAm2eM)
  - [WWDC24: Xcode essentials](https://www.youtube.com/watch?v=EN7-6Oj7cL0)
  - [Xcode 15 Tutorial for Beginners (2024)](https://www.youtube.com/watch?v=8Xcq4yRQ0pU&pp=ygUTeGNvZGUgdHV0b3JpYWwgMjAyNA%3D%3D)

- **Git** `(layout)`
  - Git is a distributed version control system **(VCS)** used to track changes in source code during software development. It allows multiple developers to collaborate on a project b…
  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [Why use Git? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [Git by Example - Learn Version Control with Bite-sized Lessons](https://antonz.org/git-by-example/)
  - +1 more
- **Interface overview** `(layout)`
  - The Xcode interface is organized into a navigator panel on the left, an editor area in the center, an inspector panel on the right, and a debug area at the bottom. The toolbar at…
- **Toolbar** `(layout)`
  - The Xcode toolbar provides quick access to common actions, including running and stopping the app, selecting a target device or simulator, and showing or hiding the navigator and…
- **Navigators** `(layout)`
  - The navigator panel contains multiple navigators for different purposes. The Project Navigator shows the file hierarchy, the Issue Navigator displays errors and warnings, the Test…
- **Editors** `(layout)`
  - Xcode provides different editor modes depending on the file being viewed. The standard editor shows a single file, the assistant editor displays two files side by side, and the ve…
  - [Creating a source editor extension](https://developer.apple.com/documentation/xcodekit/creating-a-source-editor-extension)
  - [Source Editor](https://developer.apple.com/documentation/xcode/source-editor)
  - [Creating a Core Data Model](https://developer.apple.com/documentation/coredata/creating_a_core_data_model)
- **Project Files** `(layout)`
  - The Project Navigator organizes all files in an Xcode project, including Swift source files, assets, configuration files, and frameworks. Files are listed hierarchically and can b…
  - [Entitlements](https://developer.apple.com/documentation/bundleresources/entitlements)
  - [Managing Your App’s Information Property List](https://developer.apple.com/documentation/bundleresources/information_property_list/managing_your_app_s_information_property_list)
  - [.XCODEPROJ File Extension](https://fileinfo.com/extension/xcodeproj)
- **Groups** `(layout)`
  - Groups in Xcode are virtual folders used to organize files within the Project Navigator without necessarily reflecting the file system directory structure. They keep large project…
  - [Managing files and folders in your Xcode project](https://developer.apple.com/documentation/xcode/managing-files-and-folders-in-your-xcode-project)

## 8. UIKit

UIKit is Apple's foundational framework for building iOS and tvOS user interfaces. It provides the core building blocks including views, view controllers, navigation controllers, table views, and gesture recognizers. UIKit uses an imperative, event-driven mod…

  - [UIKit Documentation](https://developer.apple.com/documentation/uikit)
  - [Build Your First iOS App with UIKit](https://daily.dev/blog/build-your-first-ios-app-with-uikit-beginners-guide)
  - [Introduction to Programmatic UI - UIKit](https://www.youtube.com/watch?v=_U6_l58Cv4E)

- **Views** `(layout)`
  - UIKit views are the core visual elements in iOS interfaces, serving as the canvas for all user interface components. At its most basic, a view is an instance of UIView, representi…
  - [Views and Controls](https://developer.apple.com/documentation/uikit/views_and_controls)
  - [Performing iOS Animations On Views With UIKit And UIView](https://www.smashingmagazine.com/2019/11/performing-ios-animations-views-uikit-uiview)
  - [Intro to UIKit and UIViews](https://www.youtube.com/watch?v=w58ncTHKiK4)
- **View Controllers** `(layout)`
  - A UIViewController manages a single screen of content in a UIKit app. It owns a root view, handles the lifecycle events for that view, and coordinates between the model layer and…
  - [View Controllers](https://developer.apple.com/documentation/uikit/view_controllers)
  - [UIKit View Controllers](https://www.youtube.com/watch?v=WuSesaZcaMQ)
- **User Interactions**
  - UIKit User Interactions encompass the various ways users can engage with an iOS app's interface. This includes touch events (taps, swipes, pinches), gesture recognizers for comple…
  - [Interactions](https://developer.apple.com/documentation/uikit/uiview/2891054-interactions)
  - [How do I handle user interactions in iOS apps?](https://clouddevs.com/ios/user-interactions/)
- **Basic Interfaces** `(layout)`
  - Building a basic interface in UIKit involves adding views to a view controller's root view, setting up Auto Layout constraints, and wiring controls to code through IBOutlets and I…
  - [UINavigationBar](https://developer.apple.com/documentation/uikit/uinavigationbar)
  - [UITabBar](https://developer.apple.com/documentation/uikit/uitabbar)
  - [UIToolBar](https://developer.apple.com/documentation/uikit/uitoolbar)
  - +2 more
- **Declarative Syntax** `(layout)`
  - SwiftUI's declarative syntax allows developers to describe the desired UI state rather than the step-by-step process to achieve it. This approach uses Swift code to define what vi…
  - [Declarative and Imperative Programming using SwiftUI and UIKit](https://medium.com/@rmeji1/declarative-and-imperative-programming-using-swiftui-and-uikit-c91f1f104252)
  - [Apple's SwiftUI Declarative Framework](https://www.linkedin.com/pulse/apples-swiftui-declarative-framework-vivek-singh/)
  - [Imperative vs Declarative Programming](https://www.youtube.com/watch?v=yOBBkIJBEL8)
- **Storyboards** `(layout)`
  - Storyboards are XML-based files that define multiple view controllers and the transitions between them on a single visual canvas. Developers drag view controllers onto the canvas,…
  - [Storyboard](https://developer.apple.com/library/archive/documentation/General/Conceptual/Devpedia-CocoaApp/Storyboard.html)
- **Xibs**
  - UIKit Xibs (XML Interface Builder files) are resource files used to design individual view hierarchies or custom views in iOS development. Unlike Storyboards, which can represent…
  - [Building a Custom Component with XIB (iOS)](https://medium.com/@fsamuelsmartins/building-a-custom-component-with-xib-ios-f712840b651c)
  - [Working with XIBs and Storyboards](https://entangleddev.com/posts/uikit/workingwithxibstoryboards/)
  - [UITableView Tutorial with Custom Cells, XIB](https://www.youtube.com/watch?v=OOc-RhNQnLc)
- **Navigation** `(layout)`
  - Navigation helps users easily find their way around an app and locate the information they need, minimizing confusion. Utilizing familiar navigation patterns can simplify complex…
  - [WWDC2022: Explore navigation design for iOS](https://developer.apple.com/videos/play/wwdc2022/10001/)

## 9. SwiftUI

SwiftUI is Apple's declarative UI framework for building apps across iOS, macOS, watchOS, and tvOS. Introduced in 2019, it replaces UIKit's imperative approach with composable views written entirely in Swift. SwiftUI automatically handles layout, animations,…

  - [Visit the Dedicated Swift & Swift UI Roadmap](https://roadmap.sh/swift-ui)
  - [SwiftUI Documentation](https://developer.apple.com/xcode/swiftui/)
  - [Apple - SwiftUI Documentation](https://developer.apple.com/documentation/SwiftUI?changes=latest_minor)
  - [Build an iOS app with SwiftUI](https://www.swift.org/getting-started/swiftui/)

- **Components** `(layout)`
  - Components are built by composing primitive views like Text, Image, and Button, along with container views such as VStack and HStack. They can accept parameters for customization…
  - [Building Reusable SwiftUI Components](https://peterfriese.github.io/Building-SwiftUI-Components-Tutorial/tutorials/tutorial-table-of-contents/)
  - [SwiftUI Components](https://designcode.io/swiftui-handbook-components)
  - [Building SwiftUI Components](https://www.youtube.com/playlist?list=PLsnLd2esiGRTfzn8pq4ZMYyDsL8GEMZO8)
- **State Management** `(layout)`
  - State management in SwiftUI determines where data lives and how it flows through the view hierarchy. @State handles local view state, @StateObject owns an observable object, @Obse…
  - [Managing user interface state](https://developer.apple.com/documentation/swiftui/managing-user-interface-state)
  - [Apple Tutorials: State Management - Making classes observable](https://developer.apple.com/tutorials/app-dev-training/making-classes-observable)
  - [Apple Tutorials: State Management - Responding to events](https://developer.apple.com/tutorials/app-dev-training/responding-to-events)
  - +1 more
- **Data binding** `(layout)`
  - SwiftUI data binding is a mechanism that creates a two-way connection between a piece of data and a UI element. It uses the `@Binding` property wrapper to allow child views to sha…
  - [Binding](https://developer.apple.com/documentation/swiftui/binding)
  - [Apple Tutorials: Passing data with bindings](https://developer.apple.com/tutorials/app-dev-training/passing-data-with-bindings)
  - [How to use @Binding property wrapper in SwiftUI](https://www.youtube.com/watch?v=btDMzB5x2Gs)
  - +1 more
- **Breakpoints** `(layout)`
  - Breakpoints pause app execution at a specific line of code so the developer can inspect the current state of variables and the call stack. Xcode supports line breakpoints, symboli…
  - [Setting breakpoints to pause your running app](https://developer.apple.com/documentation/xcode/setting-breakpoints-to-pause-your-running-app)
  - [How to add and use a breakpoint in XCode](https://www.delasign.com/blog/xcode-add-use-breakpoint/)
  - [Debugging Apps with Xcode 15: Debugging with Breakpoints](https://www.youtube.com/watch?v=wYldJF-8fWA)
- **Debug Navigator** `(layout)`
  - The Debug Navigator appears during a debugging session and shows real-time data about the running app, including CPU, memory, disk, and network usage, as well as active threads an…
  - [Debugging](https://developer.apple.com/documentation/xcode/debugging)
  - [Exploring Xcode's Debugging Tools](https://cocoacasts.com/debugging-applications-with-xcode-exploring-xcode-debugging-tools)
- **Stepping** `(layout)`
  - Stepping controls in the Xcode debugger allow developers to move through code one statement at a time during a paused breakpoint session. Step Over executes the current line witho…
  - [Stepping through code and inspecting variables to isolate bugs](https://developer.apple.com/documentation/xcode/stepping-through-code-and-inspecting-variables-to-isolate-bugs)
  - [Stepping through code](https://www.jetbrains.com/help/rider/Stepping_Through_the_Program.html)
  - [Debugging Apps with Xcode 15: Stepping through Code With Breakpoints](https://www.youtube.com/watch?v=u2GoZl7iotg)
- **Building Interfaces** `(layout)`
  - Building interfaces in SwiftUI involves composing views using container types. VStack arranges views vertically, HStack arranges them horizontally, and ZStack layers them. The dec…
  - [ZStack](https://developer.apple.com/documentation/swiftui/zstack)
  - [VStack](https://developer.apple.com/documentation/swiftui/vstack)
  - [HStack](https://developer.apple.com/documentation/swiftui/hstack)
- **Views and Modifiers** `(layout)`
  - SwiftUI views are lightweight structs that describe a piece of UI. Modifiers are methods called on views that return a new, modified version, allowing chaining. Common modifiers i…
  - [Views and modifiers: Documentation](https://developer.apple.com/documentation/swiftui/viewmodifier)
  - [Apple Tutorials: Views - Using stacks to arrange views](https://developer.apple.com/tutorials/app-dev-training/using-stacks-to-arrange-views)
  - [Apple Tutorials: Views - Creating a card view](https://developer.apple.com/tutorials/app-dev-training/creating-a-card-view)
  - +1 more
- **Navigation** `(layout)`
  - Navigation in SwiftUI is managed with NavigationStack (iOS 16+) or NavigationView for older deployment targets. NavigationLink connects the current view to a destination, and the…
  - [Apple Tutorials: Navigation and modal presentation - Creating a navigation hierarchy](https://developer.apple.com/tutorials/app-dev-training/creating-a-navigation-hierarchy)
  - [Apple Tutorials: Navigation and modal presentation - Managing data flow between views](https://developer.apple.com/tutorials/app-dev-training/managing-data-flow-between-views)
  - [pointfreeco/swiftui-navigation](https://github.com/pointfreeco/swiftui-navigation)
  - +1 more

## 10. UI Design

UI design for iOS focuses on how apps should look and behave to feel native and intuitive on Apple platforms. The primary reference is Apple's Human Interface Guidelines (HIG), which provides principles and specific guidance on navigation patterns, controls,…

  - [Visit the Dedicated Product Design Roadmap](https://roadmap.sh/product-design)
  - [Sketch](https://www.sketch.com/)
  - [Figma](https://www.figma.com/)
  - [Design Patterns in iOS](https://shreethaanur.medium.com/design-patterns-in-ios-55d00c2eef4c)

- **View Transitions** `(layout)`
  - View transitions control how the app animates when moving between screens. UIKit provides built-in transition styles like push and modal presentation, and custom transitions are c…
  - [Kodeco - UIKit Transitions](https://www.kodeco.com/books/ios-animations-by-tutorials/v6.0/chapters/5-transitions)
  - [View Controller Transitions](https://developer.apple.com/documentation/uikit/animation_and_haptics/view_controller_transitions)
- **HIG**
  - Human Interface Guidelines (HIG) by Apple are a set of recommendations and best practices for creating user interfaces on Apple devices. These guidelines help developers and desig…
  - [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)

## 11. UIKit

UIKit is Apple's foundational framework for building iOS and tvOS user interfaces. It provides the core building blocks including views, view controllers, navigation controllers, table views, and gesture recognizers. UIKit uses an imperative, event-driven mod…

- **Views, View Controllers**
  - Views and view controllers are the two primary building blocks of UIKit's architecture. Views are responsible for displaying content and receiving touch input, while view controll…
  - [UIView Documentation](https://developer.apple.com/documentation/uikit/uiview)
  - [UIkit View Controllers](https://developer.apple.com/documentation/uikit/view_controllers)
  - [Intro to UIKit and UIViews](https://www.youtube.com/watch?v=w58ncTHKiK4)
- **Navigation Controllers, Segues** `(layout)`
  - UINavigationController manages a stack of view controllers with a navigation bar at the top. Segues are the transitions between view controllers defined in a Storyboard, triggered…
  - [UINavigationController](https://developer.apple.com/documentation/uikit/uinavigationcontroller)
  - [How to Nav Bar Programmatically](https://www.youtube.com/watch?v=wcN3-E1_ZxU)
- **Navigation Stacks** `(layout)`
  - The navigation stack in UIKit is managed by UINavigationController using a push-pop model. View controllers are pushed onto the stack when navigating forward and popped when the u…
- **Pushing Presenting** `(layout)`
  - Pushing a view controller adds it to the navigation stack with a standard slide animation from the right. Presenting a view controller modally overlays it on the current screen, o…
  - [presentViewController vs pushViewController](https://github.com/russell-archer/ModalStylesDemo)
  - [Pushing, Popping, Presenting, & Dismissing ViewControllers](https://medium.com/@felicity.johnson.mail/pushing-popping-dismissing-viewcontrollers-a30e98731df5)
  - [UINavigationController.PushViewController](https://learn.microsoft.com/en-us/dotnet/api/uikit.uinavigationcontroller.pushviewcontroller?view=xamarin-ios-sdk-12)
- **Modals and Navigation** `(layout)`
  - Modal presentation in UIKit shows a view controller over the current content, typically for tasks that need the user's attention before they can continue. Modals are dismissed pro…
  - [animate(withDuration:animations:completion:)](https://developer.apple.com/documentation/uikit/uiview/1622515-animate)
  - [@officialpushViewController](https://developer.apple.com/documentation/uikit/uinavigationcontroller/1621887-pushviewcontroller)
  - [UIKit Programmatic Navigation](https://www.youtube.com/watch?v=c0YSGtFmik8)

## 12. SwiftUI

SwiftUI is Apple's declarative UI framework for building apps across iOS, macOS, watchOS, and tvOS. Introduced in 2019, it replaces UIKit's imperative approach with composable views written entirely in Swift. SwiftUI automatically handles layout, animations,…

  - [Visit the Dedicated Swift & Swift UI Roadmap](https://roadmap.sh/swift-ui)

- **View Transitions** `(layout)`
  - View transitions in SwiftUI animate changes in the view hierarchy when views appear or disappear. The transition modifier specifies how a view enters and exits the screen using ef…
  - [Animating views and transitions](https://developer.apple.com/tutorials/swiftui/animating-views-and-transitions)
  - [How to add and remove views with a transition](https://www.hackingwithswift.com/quick-start/swiftui/how-to-add-and-remove-views-with-a-transition)
- **Navigation Stacks**
  - Navigation stacks in SwiftUI are managed by NavigationStack (iOS 16+), which maintains a path representing the current navigation state. Views are pushed onto the stack by navigat…
  - [NavigationStack](https://developer.apple.com/documentation/swiftui/navigationstack)
  - [NavigationStack](https://www.youtube.com/watch?v=DMsALlhObNk)
- **Navigation View** `(layout)`
  - NavigationView is the SwiftUI component for hierarchical navigation, used before NavigationStack was introduced in iOS 16. It wraps a view and provides a navigation bar and back n…
  - [Navigation View](https://developer.apple.com/documentation/swiftui/navigationview)
- **NavigationLink** `(layout)`
  - NavigationLink is a SwiftUI component used to create navigation hierarchies within an app. It enables developers to define navigation paths between views, typically within a Navig…
  - [NavigationLink Documentation](https://developer.apple.com/documentation/swiftui/navigationlink)
  - [Displaying a detail screen with NavigationLink](https://www.hackingwithswift.com/quick-start/swiftui/displaying-a-detail-screen-with-navigationlink)
  - [Displaying a detail screen with NavigationLink](https://www.youtube.com/watch?v=yGqmf8hnC8U)
- **Presenting / Dismissing views** `(layout)`
  - Presenting views in SwiftUI is done using modifiers like sheet, fullScreenCover, and popover that show views modally over the current screen. Dismissal is handled using the dismis…
  - [dismiss Documentation](https://developer.apple.com/documentation/swiftui/environmentvalues/dismiss)
  - [https://developer.apple.com/documentation/swiftui/view/sheet(ispresented:ondismiss:content:)](https://developer.apple.com/documentation/swiftui/view/sheet%28ispresented:ondismiss:content:%29)
  - [How to present a new view using sheets](https://www.hackingwithswift.com/quick-start/swiftui/how-to-present-a-new-view-using-sheets)
  - +1 more

## 13. Core Animation

Core Animation is a robust animation framework in iOS that enables developers to create smooth and visually engaging animations. It provides a simple yet powerful API for animating views and other visual elements, allowing for complex motion effects with mini…

  - [Core Animation Documentation](https://developer.apple.com/documentation/quartzcore)
  - [Introduction to Core Animation](https://www.youtube.com/watch?v=93bfh3GK79s)

- **IBOutlets** `(layout)`
  - An outlet is a property of an object that references another object. The reference is archived through Interface Builder. The connections between the containing object and its out…
  - [Outlets](https://developer.apple.com/library/archive/documentation/General/Conceptual/CocoaEncyclopedia/Outlets/Outlets.html)
- **IBActions** `(layout)`
  - IBActions connect UI controls in Interface Builder to methods in code that run when a user interacts with a control. Declaring a method with @IBAction allows it to be wired to a b…
  - [From outlets to actions: creating an IBAction](https://www.hackingwithswift.com/read/2/5/from-outlets-to-actions-creating-an-ibaction)
  - [IBOutlet & IBAction](https://www.youtube.com/watch?v=ztPpThdBHT0)
- **Auto layout** `(layout)`
  - Auto Layout is a constraint-based layout system that defines the size and position of views relative to each other and to the container. It automatically adapts layouts for differ…
- **Lottie**
  - Lottie is a cross-platform library for iOS, macOS, tvOS, visionOS, Android, and Web that natively renders vector-based animations and art in realtime with minimal code. Lottie loa…
  - [Lottie for iOS](https://github.com/airbnb/lottie-ios)
  - [How to Add Lottie Animations in iOS Apps](https://lottiefiles.com/blog/working-with-lottie-animations/how-to-add-lottie-animation-ios-app-swift)
  - [Lottie, with official support for SwiftUI](https://github.com/airbnb/lottie-ios/discussions/2189)
- **Basics / Creating Animations**
  - Creating animations with Core Animation involves working with CALayer and CAAnimation subclasses. CABasicAnimation animates a single property from one value to another, while CAKe…
  - [CALayer Documentation](https://developer.apple.com/documentation/quartzcore/calayer)
  - [CAKeyframeAnimation Documentation](https://developer.apple.com/documentation/quartzcore/cakeyframeanimation)
  - [https://developer.apple.com/documentation/quartzcore/cabasicanimation](https://developer.apple.com/documentation/quartzcore/cabasicanimation)
  - +1 more
- **MVP** `(layout)`
  - MVP (Model-View-Presenter) improves on MVC by separating UIKit view controllers into a passive View and a Presenter that contains all UI logic. The View delegates user interaction…
  - [MVP Wikipedia](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93presenter)
  - [Discover the MVP architecture in less than 90 seconds](https://www.youtube.com/watch?v=DUX0nr5rvnU)

## 14. Architectural Patterns

iOS development architectural patterns are structured approaches to organizing code for better maintainability, testability, and scalability. Each pattern has its strengths, and the choice often depends on project size, complexity, and team preferences. Under…

- **MVC** `(layout)`
  - MVC (Model-View-Controller) is the architectural pattern used by UIKit and historically recommended by Apple for iOS apps. The Model holds data and business logic, the View displa…
  - [Model-View-Controller](https://developer.apple.com/library/archive/documentation/General/Conceptual/DevPedia-CocoaCore/MVC.html)
  - [Model-View-Controller](https://developer.apple.com/library/archive/documentation/General/Conceptual/CocoaEncyclopedia/Model-View-Controller/Model-View-Controller.html)
  - [MVC in iOS – A Modern Approach](https://www.kodeco.com/1000705-model-view-controller-mvc-in-ios-a-modern-approach)
- **MVVM** `(layout)`
  - MVVM (Model-View-ViewModel) separates the UI layer from business logic using a ViewModel that exposes observable state. The View binds to the ViewModel and updates automatically w…
  - [https://www.youtube.com/watch?v=-xTqfilaYow](https://www.youtube.com/watch?v=-xTqfilaYow)
  - [Understanding MVVM: Model-View-ViewModel Architecture Explained](https://www.ramotion.com/blog/what-is-mvvm/)
  - [MVVM - Wikipedia](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93viewmodel)
  - +1 more
- **MVVM-C** `(layout)`
  - MVVM-C extends the MVVM pattern by adding a Coordinator component that manages navigation between screens. Coordinators handle routing logic that would otherwise live in view cont…
  - [iOS Architecture: MVVM-C, Introduction](https://medium.com/sudo-by-icalia-labs/ios-architecture-mvvm-c-introduction-1-6-815204248518)
  - [Everything you need to know about client arthitecture patterns](https://www.youtube.com/watch?v=I5c7fBgvkNY)
- **TCA** `(layout)`
  - The Composable Architecture (TCA) is an opinionated architecture library for Swift developed by Point-Free. It organizes app logic around unidirectional data flow with state, acti…
  - [The Composable architecture](https://github.com/pointfreeco/swift-composable-architecture)
  - [The Composable Architecture: Swift guide to TCA](https://medium.com/@dmitrylupich/the-composable-architecture-swift-guide-to-tca-c3bf9b2e86ef)
  - [Shai Mishali - A Newbie's Guide to The Composable Architecture](https://www.youtube.com/watch?v=XWZmgbylTpc)

## 15. Reactive Programming

Reactive Programming is a declarative programming paradigm focused on data streams and the propagation of change. It emphasizes the automatic distribution of changes through data flows. Key concepts include observable streams of data, operators to transform a…

  - [What is reactive programming?](https://www.baeldung.com/cs/reactive-programming#:~:text=Reactive%20programming%20is%20a%20declarative,or%20reactive%20systems%20in%20general.)
  - [What is reactive programming?](https://www.youtube.com/watch?v=X-DeG_uGFUU)

- **Combine and MVVM** `(layout)`
  - Combine integrates naturally with the MVVM pattern. ViewModels expose @Published properties that emit state changes, and Views subscribe to those values to update the UI automatic…
  - [MVVM Design Pattern with Combine Framework](https://medium.com/@mshcheglov/mvvm-design-pattern-with-combine-framework-on-ios-5ff911011b0b)
  - [MVVM and Combine](https://betterprogramming.pub/uikit-mvvm-combine-912c80c02262)
  - [MVVM Combine Swift (2022)](https://www.youtube.com/watch?v=KK6ryBmTKHg)
- **RxSwift** `(layout)`
  - RxSwift is the Swift implementation of the ReactiveX library, providing a comprehensive API for reactive programming. It introduces Observable sequences that emit items over time…
  - [ReactiveX Documentation](https://reactivex.io/intro.html)
  - [RxSwift Documentation](https://github.com/ReactiveX/RxSwift)
  - [RxSwift Basics](https://www.youtube.com/watch?v=ES5RuLSv61g)

## 16. Delegate Pattern

The delegate pattern is a core design pattern in iOS where one object delegates responsibility for certain behaviors to another through a protocol. UIKit uses delegation extensively, with UITableViewDelegate, UITextFieldDelegate, and URLSessionDelegate being…

  - [Mastering Swift Delegates](https://www.dhiwise.com/post/mastering-swift-delegates-a-comprehensive-guide)
  - [A Step-by-Step Guide to the Delegate Pattern in Swift](https://medium.com/@afonso.script.sol/a-step-by-step-guide-to-the-delegate-pattern-in-swift-91a28de1baf8)
  - [Swift Delegate Protocol Pattern Tutorial 2023](https://www.youtube.com/watch?v=qiOKO8ta1n4)

- **VIPER** `(layout)`
  - VIPER is an architectural pattern that divides app code into five distinct components: View, Interactor, Presenter, Entity, and Router. Each component has a single, clearly define…
  - [Understanding VIPER Architecture](https://medium.com/@pinarkocak/understanding-viper-pattern-619fa9a0b1f1)
  - [Getting Started with the VIPER Architecture Pattern for iOS Application Development](https://dev.to/marwan8/getting-started-with-the-viper-architecture-pattern-for-ios-application-development-2oee)
  - [Swift: VIPER Design Pattern](https://www.youtube.com/watch?v=hFLdbWEE3_Y)
- **Implementing Delegates**
  - Implementing a delegate involves defining a protocol with required methods, adding a weak delegate property to the delegating class, and calling delegate methods at the appropriat…
  - [Delegates in Swift](https://medium.com/@muhammad.cse11/delegates-in-swift-ios-application-6dfb37897f9b)
  - [What is a delegate in Swift](https://www.hackingwithswift.com/example-code/language/what-is-a-delegate-in-ios)
  - [Delegate protocol - Swift example](https://www.youtube.com/watch?v=Z9eSUE-lzig)
- **Understanding and using Closures** `(layout)`
  - Understanding closures involves knowing their syntax, how they capture surrounding values, and how to use them as function parameters and return values. Swift offers shorthand arg…
  - [Swift Closures](https://www.programiz.com/swift-programming/closures)
  - [A guide to closures in Swift](https://medium.com/swiftable/a-guide-to-closures-in-swift-368e6aca6d71)
  - [Introduction to Swift Closures](https://codewithchris.com/introduction-to-swift-closures-in-2023/)
- **Capturing Values & Memory Mgmt.** `(layout)`
  - Closures capture references to the variables and constants from their surrounding context. When a closure captures a class instance, it holds a strong reference by default, which…
  - [Capture lists in Swift](https://www.hackingwithswift.com/articles/179/capture-lists-in-swift-whats-the-difference-between-weak-strong-and-unowned-references)
  - [Swift’s closure capturing mechanics](https://www.swiftbysundell.com/articles/swifts-closure-capturing-mechanics/)
- **Callback Hell** `(layout)`
  - Callback hell refers to deeply nested, hard-to-read code that results from chaining multiple asynchronous operations through callbacks. This pattern, sometimes called the pyramid…
  - [Avoiding callback hell in Swift](https://swiftrocks.com/avoiding-callback-hell-in-swift)
  - [Say Goodbye to Callback Hell: A Beginner’s Guide to Async/Await in Swift](https://medium.com/@asumahbanda3/say-goodbye-to-callback-hell-a-beginners-guide-to-async-await-in-swift-4c3230183218)
  - [What is JavaScript Callback Hell?](https://www.youtube.com/watch?v=NOlOw03qBfw)

## 17. Callbacks

Callbacks are functions passed as arguments to be executed when an asynchronous operation completes. In Swift, callbacks are implemented as closures. They are used for network completion handlers, animation callbacks, and event notifications, particularly in…

  - [Use callback in swift (UIKit)](https://medium.com/@ravenst/use-callback-in-swift-uikit-7d5a85d37c9e)

- **Closures**
  - Closures are self-contained blocks of code that can capture and store references to values from the surrounding context. In Swift, closures are first-class types that can be passe…

## 18. Data Persistence

Data persistence covers the different mechanisms iOS apps use to store data on-device across app sessions. Options include Core Data for complex object graphs, User Defaults for simple preferences, Keychain for sensitive credentials, SQLite for relational dat…

  - [Apple Dev Training - Persisting Data](https://developer.apple.com/tutorials/app-dev-training/persisting-data)

- **Subjects** `(layout)`
  - Subjects in RxSwift act as both Observables and Observers, making them useful for bridging non-reactive code into reactive streams. PublishSubject emits only new items to subscrib…
  - [ReactiveX Subject Documentation](https://reactivex.io/documentation/subject.html)
  - [RxSwift Subjects Reference](https://docs.rxswift.org/rxswift/subjects)
  - [RxSwift Subjects](https://medium.com/@jhalekhnish/rxswift-subjects-45f65649aee6)
- **RxSwift with MVVM** `(layout)`
  - RxSwift integrates seamlessly with the MVVM (Model-View-ViewModel) architecture in iOS development. In this combination, ViewModels expose Observable properties that Views can bin…
  - [MVVM with RxSwift](https://github.com/yokurin/RxSwift-MVVM-iOS)
  - [How to use RxSwift with MVVM Pattern](https://www.vincit.com/blog/how-to-use-rxswift-with-mvvm-pattern)
  - [Implementing MVVM With RxSwift](https://betterprogramming.pub/ios-mvvm-with-rxswift-part-1-ff9f8102a3c9)
- **Core Data**
  - Core Data is Apple's framework for persisting complex object graphs and relational data on iOS. It provides an abstraction layer over SQLite with tools for defining data models, f…
  - [CoreData](https://developer.apple.com/documentation/coredata/)
  - [iOS Core Data Quick Start](https://www.youtube.com/watch?v=O7u9nYWjvKk)
- **User Defaults**
  - User Defaults is a simple key-value store for persisting lightweight user preferences and settings across app launches. It stores basic types like strings, numbers, booleans, and…
  - [UserDefaults](https://developer.apple.com/documentation/foundation/userdefaults)
  - [Reading and Writing basics: UserDefaults](https://www.hackingwithswift.com/read/12/2/reading-and-writing-basics-userdefaults)
  - [Reading and Writing basics: UserDefaults](https://www.youtube.com/watch?v=WHKLXI8baJk&t=1s)
- **Keychain**
  - The Keychain is iOS's secure, encrypted storage for sensitive data like passwords, tokens, and cryptographic keys. Data stored in the Keychain persists across app reinstalls and c…
  - [Keychain Services](https://developer.apple.com/documentation/security/keychain_services)
  - [Local storage in iOS: Keychain](https://medium.com/@omar.saibaa/local-storage-in-ios-keychain-668240e2670d)
- **File System**
  - The iOS file system sandboxes each app's data into private directories. The Documents directory is for user-facing files that should be backed up, the Caches directory is for rege…
  - [File System Basics](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html)
  - [About File System](https://developer.apple.com/documentation/foundation/file-system)
  - [FileManager](https://developer.apple.com/documentation/foundation/filemanager)
- **SQLite**
  - SQLite is a lightweight, serverless relational database engine embedded in iOS. Apps can use SQLite directly through its C API or through higher-level Swift wrappers like GRDB or…
  - [SQlite with Swift tutorial](https://www.kodeco.com/6620276-sqlite-with-swift-tutorial-getting-started)
  - [SQLite website](https://www.sqlite.org/)
  - [stephencelis/SQLite.swift](https://github.com/stephencelis/SQLite.swift)

## 19. Async / Await

Async/await is Swift's built-in structured concurrency model, introduced in Swift 5.5. Async functions can be suspended at await points without blocking a thread, allowing other work to proceed in the meantime. This makes asynchronous code significantly more…

  - [Async await in Swift explained with code examples](https://www.avanderlee.com/swift/async-await/)
  - [Swift async await](https://www.hackingwithswift.com/swift/5.5/async-await)
  - [Meet async/await in Swift](https://developer.apple.com/videos/play/wwdc2021/10132/)

- **Concurrency**
  - Swift's structured concurrency builds on async/await with additional primitives for parallel execution. async let runs multiple async operations concurrently, TaskGroup manages a…
  - [Swift Documentation (How to interact)](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)
  - [Apple Documentation (Signatures for interaction)](https://developer.apple.com/documentation/swift/concurrency)
  - [Concurrency bu Example](https://www.hackingwithswift.com/quick-start/concurrency)
- **CocoaPods** `(layout)`
  - CocoaPods is a dependency manager for Swift and Objective-C Cocoa projects. It has over 100 thousand libraries and is used in over 3 million apps. CocoaPods can help you scale you…
  - [CocoaPods](https://cocoapods.org/)
  - [How to install Cocoapods on Mac M1](https://www.youtube.com/watch?v=0EbUBgO681w)
  - [How to Fix Cocoapods Install Errors on an Apple Silicon Macs](https://www.youtube.com/watch?v=uZD2EQbBqPg)
- **Carthage** `(layout)`
  - Carthage is a decentralized dependency manager for iOS and macOS that builds frameworks from source and links them manually into the project. Unlike CocoaPods, Carthage does not m…
  - [Carthage - Getting Started](https://www.kodeco.com/7649117-carthage-tutorial-getting-started)
  - [carthage/carthage](https://github.com/Carthage/Carthage)

## 20. JSON / XML

JSON and XML are the two most common data interchange formats used when communicating with web services or storing structured data locally. iOS apps frequently parse JSON responses from REST APIs and serialize Swift models into JSON before sending them. XML i…

- **Parsing**
  - Parsing JSON in Swift is done using Codable and JSONDecoder, which automatically decode JSON data into Swift structs and classes. XMLParser provides a SAX-style parser for process…
  - [XMLParser](https://developer.apple.com/documentation/foundation/xmlparser)
  - [JSON Parsing in Swift explained with code examples](https://www.avanderlee.com/swift/json-parsing-decoding/)
  - [Parsing XML using Swift](https://medium.com/cracking-swift/parsing-remote-xml-using-swift-bfa9701fff84)
- **Serializing** `(layout)`
  - Serializing converts Swift data structures into JSON or XML format for storage or network transmission. JSONEncoder turns Codable types into Data. Proper serialization handles dat…
  - [Encoding, Decoding and Serialization](https://developer.apple.com/documentation/swift/encoding-decoding-and-serialization)
  - [Codable](https://developer.apple.com/documentation/swift/codable)
  - [Codable Cheat Sheet](https://www.hackingwithswift.com/articles/119/codable-cheat-sheet)
- **Accessibility Inspector** `(layout)`
  - Accessibility Inspector is a tool in Xcode that audits UI elements for accessibility issues. It displays the accessibility properties of each element, runs automated audits to cat…
  - [Accessibility Inspector](https://developer.apple.com/documentation/accessibility/accessibility-inspector)
  - [Inspecting the accessibility of the screens in your app](https://developer.apple.com/documentation/accessibility/inspecting-the-accessibility-of-screens)
  - [Perform accessibility audits for your app](https://developer.apple.com/videos/play/wwdc2023/10035/)

## 21. Networking

Networking in iOS covers how apps communicate with remote servers and APIs. The native foundation is URLSession for HTTP requests, and Alamofire is a popular third-party library that simplifies common networking tasks. iOS apps commonly consume REST APIs over…

  - [Visit the Dedicated Network Engineer Roadmap](https://roadmap.sh/network-engineer)

- **HTTP / HTTPs**
  - HTTP and HTTPS are the application-layer protocols used for communication between iOS apps and web servers. iOS enforces App Transport Security (ATS) by default, requiring HTTPS f…
  - [URLSession](https://developer.apple.com/documentation/foundation/urlsession)
  - [Mastering URLSession in Swift](https://elamir.medium.com/mastering-urlsession-in-swift-a-comprehensive-guide-d3a3aa740f6e)
- **REST** `(layout)`
  - REST (Representational State Transfer) is an architectural style for networked APIs that uses standard HTTP methods like GET, POST, PUT, PATCH, and DELETE. iOS apps consume REST A…
  - [REST API Calls in Swift: iOS Networking Architecture](https://matteomanferdini.com/swift-rest-api/)
  - [Sending and receiving Codable data with URLSession and SwiftUI](https://www.hackingwithswift.com/books/ios-swiftui/sending-and-receiving-codable-data-with-urlsession-and-swiftui)
- **GraphQL** `(layout)`
  - GraphQL is a query language for APIs that allows clients to request exactly the data they need in a single request. iOS apps interact with GraphQL APIs using libraries like Apollo…
  - [Visit the Dedicated GraphQL Roadmap](https://roadmap.sh/graphql)
  - [GraphQL Website](https://graphql.org/)
- **URLSession** `(layout)`
  - URLSession is Apple's built-in networking API for making HTTP and HTTPS requests. It supports data tasks for simple requests, download and upload tasks for large transfers, and ba…
  - [Fetching website data into memory](https://developer.apple.com/documentation/foundation/url_loading_system/fetching_website_data_into_memory)
  - [URLSession in Swift](https://janviarora.medium.com/urlsession-in-swift-f0f7348e37d5)
  - [Networking in iOS with URLSession](https://www.youtube.com/watch?v=zvfViYmETuc)
- **Alamofire** `(layout)`
  - Alamofire is a Swift networking library built on top of URLSession that simplifies common networking tasks. It provides a clean, chainable API for making requests, handling authen…
  - [Alamofire/Alamofire](https://github.com/Alamofire/Alamofire)
  - [Alamofire Tutorial with Swift (Quickstart)](https://codewithchris.com/alamofire/)
  - [How to Use Alamofire in Swift: A Guide](https://www.waldo.com/blog/how-to-use-alamofire)

## 22. Concurrency and Multithreading

Concurrency and multithreading allow iOS apps to perform multiple operations simultaneously without blocking the main UI thread. iOS provides Grand Central Dispatch (GCD) and Operation Queues as the two main systems for managing concurrent work. Swift's async…

- **GCD** `(layout)`
  - Grand Central Dispatch (GCD) is a C-based system for dispatching work to queues managed by the operating system. The main queue runs tasks on the main thread for UI updates, while…
  - [Dispatch](https://developer.apple.com/documentation/DISPATCH)
  - [Grand Central Dispatch (GCD) in iOS: The Developer's Guide](https://hackernoon.com/grand-central-dispatch-gcd-in-ios-the-developers-guide)
  - [Grand Central Dispatch in iOS](https://medium.com/@knoo/gcd-grand-central-dispatch-in-ios-b2dd665cabd5)
- **Operation Queues** `(layout)`
  - Operation Queues manage collections of NSOperation objects and execute them concurrently or serially. Operations support dependencies on each other, cancellation, and priority set…
  - [OperationQueue](https://developer.apple.com/documentation/foundation/operationqueue)
  - [Getting started with Operations and OperationQueues in Swift](https://www.avanderlee.com/swift/operations/)
  - [Working with Operation Queue in Swift: Managing Multithreading and Cancelling Operations](https://www.linkedin.com/pulse/working-operation-queue-swift-managing-multithreading-igor-rukaleev-2t1ye/)

## 23. Dependency Manager

Dependency managers automate adding, updating, and removing third-party libraries in an iOS project. The three main options are Swift Package Manager, CocoaPods, and Carthage. Each has different trade-offs around integration complexity, build speed, and the b…

- **Swift Package Manager**
  - The Swift Package Manager (SwiftPM) is a tool for managing the distribution of Swift code. It’s integrated with the Swift build system to automate the process of downloading, comp…
  - [Swift Package Manager](https://www.swift.org/documentation/package-manager/)
- **SwiftLint** `(layout)`
  - SwiftLint is an open-source tool developed by Realm, that facilitates maintaining standardized code development by enabling the definition and enforcement of project-specific conv…
  - [SwiftLint Documentation](https://github.com/realm/SwiftLint)
  - [Mastering SwiftLint for Code Readability](https://www.youtube.com/watch?v=4YQ6DJ-xovY)
- **Tailor** `(layout)`
  - Tailor is a static analysis tool for Swift that checks code style and detects common issues. It is configurable and integrates with Xcode and CI pipelines. Tailor is an alternativ…
  - [Tailor Website](https://sleekbyte.github.io/tailor/)
  - [sleekbyte/tailor](https://github.com/sleekbyte/tailor)
  - [Tailor](https://docs.codeclimate.com/docs/tailor)

## 24. Frameworks & Library

Frameworks and libraries are reusable packages of compiled code and resources that can be linked into iOS apps. Understanding the differences between XCFrameworks, static libraries, and dynamic libraries is important for packaging shared code, distributing SD…

- **XCFramework**
  - An XCFramework is a distributable binary format that bundles frameworks for multiple platforms and architectures in a single package. It supports iOS devices, iOS Simulator, macOS…
  - [Creating a multiplatform binary framework bundle](https://developer.apple.com/documentation/xcode/creating-a-multi-platform-binary-framework-bundle)
  - [Distributing binary frameworks as Swift packages](https://developer.apple.com/documentation/xcode/distributing-binary-frameworks-as-swift-packages)
  - [Creating an XCFramework](https://rhonabwy.com/2023/02/10/creating-an-xcframework/)
- **Static Library** `(layout)`
  - A static library is a compiled archive of object code that is copied directly into the app binary at link time. Static libraries increase binary size but have no runtime loading o…
  - [Static Library in iOS](https://swiftpublished.com/article/static-library-in-ios-part1)
  - [How to Create an XCFramework - Frameworks and Static Libraries](https://www.youtube.com/watch?v=40EmwraG4-k)
- **Dynamic Library** `(layout)`
  - A dynamic library is a compiled binary loaded into memory at runtime rather than being embedded in the app binary at link time. On iOS, third-party dynamic libraries must be bundl…
  - [Overview of Dynamic Libraries](https://developer.apple.com/library/archive/documentation/DeveloperTools/Conceptual/DynamicLibraries/100-Articles/OverviewOfDynamicLibraries.html)
  - [Static Library vs Dynamic Library in iOS](https://pratheeshbennet.medium.com/static-library-vs-dynamic-library-in-ios-55478ed53a03)

## 25. Accessibility

With built-in accessibility features, accessibility APIs, and developer tools, Apple operating systems provide extraordinary opportunities to deliver high-quality experiences to everyone, including people with disabilities. Take advantage of VoiceOver — the r…

  - [Accessibility](https://developer.apple.com/accessibility/)

- **Voice Over** `(layout)`
  - VoiceOver is iOS's built-in screen reader that allows users who are blind or have low vision to navigate and interact with apps using gestures and spoken audio feedback. Apps supp…
  - [VoiceOver](https://developer.apple.com/documentation/accessibility/voiceover/)
  - [Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/accessibility_for_uikit/supporting_voiceover_in_your_app)
- **Dynamic Type**
  - The Dynamic Type feature allows users to choose the size of textual content displayed on the screen. It helps users who need larger text for better readability. It also accommodat…
  - [Dynamic Type](https://web.archive.org/web/20241219200814/https://developer.apple.com/documentation/uikit/uifont/scaling_fonts_automatically/)
  - [WWDC24: Get started with Dynamic Type](https://www.youtube.com/watch?v=ZqDZjW9TpFw)
- **Unit & UI Testing** `(layout)`
  - iOS apps are tested at two levels: unit tests verify individual functions and classes in isolation, and UI tests verify app behavior from the user's perspective. XCTest is the fra…
- **XCTest** `(layout)`
  - XCTest is Apple's framework for writing unit tests in Swift and Objective-C. Tests are organized into subclasses of XCTestCase, and individual test methods begin with "test". XCTe…
  - [XCTest](https://developer.apple.com/documentation/xctest)

## 26. Code Quality Tools

Code quality tools for iOS enforce consistent style and detect potential issues in Swift code through static analysis. SwiftLint, Tailor, and SwiftFormat are the main tools available. Integrating them into the Xcode build process or CI pipeline ensures consis…

- **SwiftFormat**
  - SwiftFormat is a command-line tool that automatically reformats Swift source code to follow consistent style rules. Unlike SwiftLint, which reports violations, SwiftFormat directl…
  - [nicklockwood/SwiftFormat](https://github.com/nicklockwood/SwiftFormat)
  - [SwiftFormat Automation for iOS Apps](https://medium.com/@pranav.kasetti/swiftformat-automation-for-ios-apps-42c91000a9af)
  - [How to Setup Swift Format on XCode 14](https://www.youtube.com/watch?v=S7e_rp_ZRKY)

## 27. Debugging Techniques

Debugging in iOS involves identifying and resolving issues in app behavior, performance, and memory. Xcode provides a built-in debugger with breakpoints and variable inspection, and Instruments provides deep profiling for CPU, memory, energy, and network usag…

- **Xcode Debugger**
  - The Xcode debugger allows developers to pause execution at breakpoints, inspect variable values, evaluate expressions using LLDB commands in the console, and step through code lin…
  - [Xcode Debug Console Tour: Exploring All Options](https://www.avanderlee.com/xcode/xcode-debug-console/)
  - [Debugging in Xcode](https://www.youtube.com/watch?v=ZAqnJQn7xp4)
- **Profiling Instruments** `(layout)`
  - Instruments is a performance analysis tool bundled with Xcode that provides templates for profiling CPU usage, memory allocations, energy impact, network activity, and more. The T…
  - [5 Simple Steps to Find Slow Code Using Xcode Time Profiler](https://swiftsenpai.com/xcode/using-time-profiler/)
  - [An overview of the time profiler in Instruments](https://augmentedcode.io/2021/05/24/an-overview-of-the-time-profiler-in-instruments/)
  - [Getting Started with Instruments](https://developer.apple.com/videos/play/wwdc2019/411/)

## 28. App Store Distribution

Distributing an iOS app through the App Store requires a paid Apple Developer Program membership, building a release archive signed with a distribution certificate, and submitting it through App Store Connect. The app goes through Apple's review process befor…

  - [Distribute on App Store](https://developer.apple.com/distribute/)
  - [Distributing Custom Apps](https://developer.apple.com/custom-apps/)
  - [Creating the iOS Provisioning Profiles](https://support.staffbase.com/hc/en-us/articles/115003598691-Creating-the-iOS-Provisioning-Profiles)
  - [Submit App to App Store (Upload iOS App)](https://www.youtube.com/watch?v=bz_KJdXylh0)

- **XCUITest** `(layout)`
  - XCUITest is the UI testing component of XCTest that automates user interactions with a running iOS app. Tests launch the app, query elements by accessibility identifier or type, p…
  - [Getting Started with XCUITest](https://www.browserstack.com/guide/getting-started-xcuitest-framework)
  - [Learn the Fundamentals of XCUITest Framework](https://www.headspin.io/blog/a-step-by-step-guide-to-xcuitest-framework)
  - [Saucelabs - Getting Started with XCUITest](https://saucelabs.com/resources/blog/getting-started-with-xcuitest)
- **MapKit** `(layout)`
  - MapKit is Apple's framework for embedding maps and location-based features into iOS apps. It provides interactive map views, annotation pins, overlays, turn-by-turn directions, an…
  - [MapKit](https://developer.apple.com/documentation/mapkit/)
  - [Implement MapKit APIs](https://medium.com/simform-engineering/mapkit-swiftui-in-ios-17-1fec82c3bf00)
  - [Meet MapKit for SwiftUI](https://developer.apple.com/videos/play/wwdc2023/10043/)
- **Core ML** `(layout)`
  - Use `Core ML` to integrate machine learning models into your app. Core ML provides a unified representation for all models. Your app uses Core ML APIs and user data to make predic…
  - [Core ML](https://developer.apple.com/documentation/coreml/)
  - [Create machine learning models for use in your app.](https://developer.apple.com/machine-learning/create-ml/)
- **Test Plan & Coverage** `(layout)`
  - Test plans in Xcode define how tests are executed, including which test targets to include, environment variables, and configurations for multiple runs with different settings. Co…

## 29. TestFlight

TestFlight is Apple's platform for distributing beta versions of iOS apps to testers before public release. Internal testers with access to the developer's App Store Connect account can be added directly, while external testers receive email invitations. Test…

  - [Beta testing made simple with TestFlight](https://developer.apple.com/testflight/)
  - [What is TestFlight and how to use it](https://vikramios.medium.com/what-is-testflight-how-to-use-it-44dba5d2f263)
  - [Get started with TestFlight](https://developer.apple.com/videos/play/tech-talks/110343/)

*No subtopics.*

## 30. FastLane

Fastlane is an open-source automation tool for iOS development that handles repetitive tasks like building, testing, code signing, and uploading to App Store Connect. Workflows are defined in Ruby-based scripts called Fastfiles using reusable actions called l…

  - [FastLane Website](https://fastlane.tools)
  - [fastlane/fastlane](https://github.com/fastlane/fastlane)
  - [How to Submit an app to the AppStore using Fastlane](https://www.youtube.com/watch?v=zuoQS-ZFXW0&t=197s)

*No subtopics.*

## 31. CI / CD

Continuous Integration and Continuous Delivery (CI/CD) for iOS automates building, testing, and distributing apps on every code change. CI/CD pipelines run on platforms like CircleCI, Jenkins, GitHub Actions, GitLab, and Azure DevOps. Automated pipelines catc…

- **Jenkins**
  - Jenkins is an open-source automation server used for iOS CI/CD, particularly in enterprise environments. It runs on macOS machines and can execute Xcode builds, run tests, and inv…
  - [Jenkins Website](https://www.jenkins.io/)
  - [What is Jenkins?](https://www.spiceworks.com/tech/devops/articles/what-is-jenkins/)
  - [How to use Jenkins to build your iOS app](https://sabapathy7.medium.com/how-to-use-jenkins-to-build-your-ios-app-55a8d147e3b2)
- **CircleCI**
  - CircleCI is a cloud-based CI/CD platform that supports iOS development through macOS build environments with Xcode installed. It runs builds, executes test suites, and triggers Fa…
  - [CircleCI Website](https://circleci.com)
  - [Deploy iOS applications](https://circleci.com/docs/deploy-ios-applications/)
  - [Automate building and testing your iPhone application with CircleCI Cloud - iOS Conf SG 2023](https://www.youtube.com/watch?v=MyQ-e7Ae8y8)
- **GitHub Actions**
  - GitHub Actions provides CI/CD automation directly within GitHub repositories. For iOS development, it uses macOS runners with Xcode installed to build apps, run tests, and trigger…
  - [GitHub Actions Documentation](https://docs.github.com/en/actions)
  - [How to build an iOS app with GitHub Actions](https://www.andrewhoog.com/post/how-to-build-an-ios-app-with-github-actions-2023/)
  - [How to build an iOS app with GitHub Actions](https://www.youtube.com/watch?v=Sd7YhlxZrJw)
- **GitLab**
  - GitLab CI/CD is GitLab's built-in automation platform that runs pipelines on code changes. For iOS development, it uses GitLab Runners configured on macOS to execute Xcode builds…
  - [GitLab Website](https://about.gitlab.com/)
  - [Tutorial: iOS CI/CD with GitLab](https://about.gitlab.com/blog/2023/06/07/ios-cicd-with-gitlab/)
  - [Mobile DevOps - Apple App Store Integration Demo](https://www.youtube.com/watch?v=CwzAWVgJeK8)
- **Azure DevOps**
  - Azure DevOps is Microsoft's suite of developer tools that includes a CI/CD pipeline service supporting iOS development. It uses macOS-hosted agents to run Xcode builds and Fastlan…
  - [Azure DevOps Website](https://azure.microsoft.com/en-gb/products/devops)
  - [Build, test, and deploy Xcode apps](https://learn.microsoft.com/en-us/azure/devops/pipelines/ecosystems/xcode?view=azure-devops)
  - [Azure DevOps Tutorial for Beginners](https://www.youtube.com/watch?v=4BibQ69MD8c)

## 32. App Store Optimization (ASO)

App Store Optimization (ASO) is the process of improving an iOS app's visibility and conversion rate in the App Store. It involves optimizing the app name, subtitle, keywords, screenshots, and description to rank higher in relevant searches. Effective ASO inc…

  - [What is App Store Optimization (ASO)?](https://appradar.com/academy/what-is-app-store-optimization-aso)
  - [5 Essential ASO Strategies to Boost Your App Store Ranking in 2024](https://www.youtube.com/watch?v=bqM9x-oRZOA)
  - [Advanced App Store Optimization Strategies for 2024](https://www.youtube.com/watch?v=d8TOuMnMv74)

*No subtopics.*

## 33. Keeping Updated with WWDC

WWDC (Apple Worldwide Developers Conference) is Apple's annual developer event where new iOS, macOS, and framework announcements are made. Watching WWDC sessions, reading the associated documentation, and reviewing the release notes keeps iOS developers curre…

  - [Worldwide Developers Conference](https://developer.apple.com/wwdc)
  - [Apple Developer YouTube channel](https://www.youtube.com/@AppleDeveloper)
  - [WWDC videos collection by year](https://developer.apple.com/videos/)

- **Latest Swift Version**
  - Apple releases new Swift versions annually alongside Xcode and iOS updates. New Swift versions introduce language features, performance improvements, and standard library addition…
  - [Official Swift Website](https://www.swift.org/download/)
  - [Swiftversion.net](https://swiftversion.net/)
- **Latest iOS SDK** `(layout)`
  - The iOS SDK is updated each year with new APIs, deprecated frameworks, and changes to system behavior. New SDK features are announced at WWDC and documented in the release notes.…
  - [Apple Developer Website](https://developer.apple.com/develop/)
- **New Feature Announcements** `(layout)`
  - Apple announces new platform features at WWDC each year that affect how iOS apps are built and what they can offer users. Recent examples include StoreKit 2, Live Activities, Widg…
  - [Apple Developer What's New](https://developer.apple.com/whats-new/)
  - [Apple WDDC Community](https://developer.apple.com/wwdc24/)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Metal**
  - Metal is a high-performance graphics and compute framework for iOS, macOS, and tvOS, designed by Apple. It enables developers to harness the full power of the GPU for advanced 3D…
- **Components**
  - UIKit components are the built-in UI controls the framework provides, including UIButton, UILabel, UITextField, UISwitch, UISlider, UIImageView, and UITableView. Each component is…
- **Interface Builder**
  - Interface Builder is the visual design tool embedded in Xcode for creating UI layouts without writing code. Developers drag UI elements onto a canvas, configure properties through…
- **Combine**
  - Combine is Apple's built-in framework for reactive programming, using the same publisher-subscriber pattern as most modern approaches to this issue. Combine introduces the concept…
- **Publishers / Subscribers**
  - The Combine framework in iOS uses Publishers and Subscribers as core components for reactive programming. Publishers are types that can emit a sequence of values over time, repres…
- **Operators & Pipelines**
  - Combine operators transform, filter, and combine publishers into processing pipelines. Common operators include map, filter, flatMap, combineLatest, merge, and debounce. Chaining…
- **Observables & observers**
  - An Observable in RxSwift is a sequence that emits zero or more items over time before completing or erroring. Observers subscribe to Observables and receive emitted items, error n…
- **Operators**
  - RxSwift operators are functions that process, transform, or combine observable sequences. They allow developers to manipulate data streams in powerful ways. Common operators inclu…
- **Schedulers**
  - Schedulers in RxSwift control on which thread or queue Observable work executes. MainScheduler runs work on the main thread for UI updates, while ConcurrentDispatchQueueScheduler…
- **Frameworks**
  - Frameworks in iOS development are modular, reusable packages of code and resources that provide specific functionality to applications. They offer a hierarchical structure contain…
- **ARKit**
  - ARKit is Apple's augmented reality framework for iOS. It uses the device's camera and motion sensors to track the physical world and overlay digital content on top of it. ARKit pr…
- **HealthKit**
  - HealthKit is a powerful framework that allows developers to create health and fitness applications that can interact seamlessly with the iOS `Health app`. HealthKit provides a cen…
- **GameKit**
  - GameKit is Apple's framework for adding social gaming features to iOS apps. It provides APIs for leaderboards, achievements, multiplayer matchmaking, and real-time game sessions t…

## Needs a human look

- 1 archived items could not be placed

## Unplaced archived items

- Simple UI Building (`INYUFVZ-_4htveLZ6EvRu`): non lesson graph box
