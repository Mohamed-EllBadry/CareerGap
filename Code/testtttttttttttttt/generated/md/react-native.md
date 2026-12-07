# React Native Developer

**Track:** `react-native`
**Type:** skill
**Source stats:** 95 content boxes, 48 content edges, 14 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

React Native is an open-source framework developed by Facebook that allows developers to build mobile applications using JavaScript (or TypeScript) and React. It enables building apps for both iOS and Android platforms by offering a shared codebase, which sig…

  - [React Native](https://reactnative.dev/)
  - [Getting Started with React Native](https://reactnative.dev/docs/getting-started)
  - [React Native Course for Beginners in 2025 | Build a Full Stack React Native App](https://www.youtube.com/watch?v=f8Z9JyB2EIE)

- **React Native**
  - React Native is an open-source framework created by Meta that allows developers to build mobile applications for iOS and Android using JavaScript and React. It enables the creatio…
  - [Getting Started with React Native](https://reactnative.dev/docs/getting-started)
- **Why use React Native?**
  - React Native allows developers to build mobile applications for both iOS and Android using a single codebase written in JavaScript and React. It achieves this by bridging your cod…
  - [React Native: What is it? and, Why is it used?](https://medium.com/@thinkwik/react-native-what-is-it-and-why-is-it-used-b132c3581df)
- **React Native Alternatives**
  - React Native is a popular choice for cross-platform application development, but there are other options available. Some of the common alternatives to React Native are Flutter, Io…
  - [Flutter](https://flutter.dev/)
  - [Ionic](https://ionicframework.com/)
  - [Xamarin](https://dotnet.microsoft.com/apps/xamarin)

## 2. Learn the Pre-requisites

Before you start learning React Native, you should have a basic knowledge of JavaScript and React. You don't need to fully master these topics, but you should be familiar with them. Learn the basics of JavaScript (e.g. topics marked for beginners in JavaScrip…

  - [Visit Dedicated JavaScript Roadmap](https://roadmap.sh/javascript)
  - [Visit Dedicated React Roadmap](https://roadmap.sh/react)
  - [React Native Basics](https://reactnative.dev/docs/getting-started)

- **JavaScript Basics**
  - JavaScript is a versatile programming language that serves as the foundation for building interactive and dynamic applications. It enables developers to manipulate content, contro…
  - [Visit Dedicated JavaScript Roadmap](https://roadmap.sh/javascript)
- **CSS Basics**
  - CSS is a stylesheet language used for describing the look and formatting of a document written in HTML or XML. It is primarily used for styling web pages and user interfaces writt…
  - [Visit the Dedicated CSS Roadmap](https://roadmap.sh/css)
  - [CSS - W3.org](https://www.w3.org/Style/CSS/Overview.en.html)
  - [CSS - MDN](https://developer.mozilla.org/en-US/docs/Web/CSS)

## 3. Environment Setup

Environment setup involves configuring your local machine with the necessary tools, software, and dependencies required to build, run, and test mobile applications. This process typically includes installing Node.js, the React Native CLI or Expo CLI, and the…

  - [Set Up Your Environment](https://reactnative.dev/docs/set-up-your-environment)
  - [Get Started Without a Framework](https://reactnative.dev/docs/getting-started-without-a-framework)
  - [Create a project with Expo](https://docs.expo.dev/get-started/create-a-project/)

- **React Native CLI**
  - The React Native Community CLI (`@react-native-community/cli`) is the command-line tool for creating and running React Native apps without a framework such as Expo. This method re…
  - [Get Started Without a Framework](https://reactnative.dev/docs/getting-started-without-a-framework)
  - [React Native Community CLI](https://github.com/react-native-community/cli)
- **Metro Bundler**
  - Metro Bundler is the default bundler for React Native applications. It's a JavaScript module bundler that takes all your application code and dependencies, and bundles them togeth…
  - [Metro Bundler](https://metrobundler.dev/)
  - [Metro in React Native](https://reactnative.dev/docs/metro)
- **Expo**
  - Expo is a framework and platform for React Native that simplifies the development process by providing a set of tools and services that abstract away complex native code configura…
  - [Expo Documentation](https://docs.expo.dev/)

## 4. Development Workflow

The development workflow in React Native involves a continuous cycle of writing code, testing components, and refining the user interface across both iOS and Android platforms. Developers typically utilize tools like Metro Bundler to compile JavaScript code i…

  - [Running on Device](https://reactnative.dev/docs/running-on-device)
  - [Continuous Integration and Deployment for React Native Apps](https://dev.to/medaimane/continuous-integration-and-deployment-for-react-native-apps-streamlining-development-workflow-4i04)

- **Running on Device**
  - Running your React Native application on a physical device allows you to test your code in a real-world environment, providing a more accurate representation of performance, touch…
  - [Running on Device](https://reactnative.dev/docs/running-on-device)
- **Expo Tradeoffs** `(layout)`
  - Expo is a managed framework that simplifies React Native development by providing a set of pre-built tools, libraries, and services. While it offers a faster development cycle and…
  - [Should you use Expo or Bare React Native?](https://medium.com/@andrew.chester/should-you-use-expo-or-bare-react-native-8dd400f4a468/)
- **SafeAreaView**
  - SafeAreaView is a component designed to render content within the safe area boundaries of a device screen. It automatically applies padding to ensure that your UI elements, such a…
  - [SafeAreaView](https://reactnative.dev/docs/safeareaview)
- **View** `(layout)`
  - `View` is the fundamental layout container in React Native, similar to a `div` in web development. It supports flexbox layout, styling, touch handling, and nesting, and is the bui…
  - [View](https://reactnative.dev/docs/view)
- **KeyboardAvoidingView**
  - `KeyboardAvoidingView` is a built-in React Native component that automatically adjusts its children components' position when the keyboard opens, preventing them from being obscur…
  - [KeyboardAvoidingView](https://reactnative.dev/docs/keyboardavoidingview)

## 5. Core Components

Core Components are the fundamental building blocks provided by React Native that map directly to native platform UI elements. Instead of using standard web elements like `<div>` or `<span>`, React Native uses components such as `<View>` for layout, `<Text>`…

  - [Core Components and APIs](https://reactnative.dev/docs/components-and-apis)
  - [Core Components and Native Components](https://reactnative.dev/docs/intro-react-native-components)

- **Text Component**
  - The `Text` component is a basic element in React Native used to display text content on the screen. While it has some basic styling properties, you usually nest it inside other co…
  - [Text](https://reactnative.dev/docs/text)
- **Button**
  - A `Button` is a built-in React Native component used to create clickable buttons. It is a simple, customizable and easy-to-use component that captures touches and triggers an `onP…
  - [Button](https://reactnative.dev/docs/button)
- **Listings**
  - Listings in React Native — primarily `FlatList` and `SectionList` — are the core components for rendering scrollable lists. They are optimized for large data sets with lazy row re…
  - [Using List Views](https://reactnative.dev/docs/using-a-listview)
  - [FlatList](https://reactnative.dev/docs/flatlist)
  - [SectionList](https://reactnative.dev/docs/sectionlist)
- **ImageBackground**
  - `ImageBackground` is a React Native core component that allows you to display an image as a background while still being able to place content inside the component. This helps in…
  - [Image Background](https://reactnative.dev/docs/imagebackground)
- **Activity Indicator**
  - The `ActivityIndicator` is a core component in React Native that provides a simple visual indication of some ongoing activity or loading state within your application. It shows a…
  - [Activity Indicator](https://reactnative.dev/docs/activityindicator)
- **Modal**
  - A `Modal` is a component that displays content on top of the current view, creating an overlay that can be used for various purposes, such as displaying additional information, co…
  - [Modal](https://reactnative.dev/docs/modal)

## 6. Writing Platform Specific Code

Writing platform-specific code involves using specialized techniques to implement features or UI components that behave differently on iOS and Android. React Native provides tools like the `Platform` module to detect the operating system at runtime and file e…

  - [Platform-Specific Code](https://reactnative.dev/docs/platform-specific-code)
  - [App Extensions](https://reactnative.dev/docs/app-extensions)

- **Refresh Control** `(layout)`
  - `RefreshControl` is a component in React Native that is used to provide pull-to-refresh functionality for scrollable components like `ScrollView`, `ListView`, and `FlatList`.
  - [Refresh Control](https://reactnative.dev/docs/refreshcontrol)
  - [ScrollView](https://reactnative.dev/docs/ScrollView)
  - [FlatList](https://reactnative.dev/docs/FlatList)
- **Platform Module** `(layout)`
  - The Platform module in React Native provides a simple way to detect the operating system on which your application is currently running. It exposes a constant that allows you to b…
  - [Platform](https://reactnative.dev/docs/platform)
  - [Platform-Specific Code](https://reactnative.dev/docs/platform-specific-code)
- **File Extensions** `(layout)`
  - File extensions like `.ios.js` and `.android.js` allow React Native to automatically select the correct implementation based on the platform where the application is running. When…
  - [Platform-Specific Code](https://reactnative.dev/docs/platform-specific-code)
  - [App Extensions](https://reactnative.dev/docs/app-extensions)
- **React Native for Web** `(layout)`
  - React Native for Web is a library that allows developers to run React Native components and APIs on the web using React DOM. It maps React Native components, such as Views and Tex…
  - [react-native-web - npm](https://www.npmjs.com/package/react-native-web)
  - [Complete Guide to React Native for Web](https://blog.logrocket.com/complete-guide-react-native-web/)

## 7. Styling in React Native

Styling in React Native is handled using a system that closely resembles CSS but is implemented through JavaScript objects. Developers define styles using the `StyleSheet.create` method, which organizes layout properties such as flexbox, colors, and spacing t…

  - [Styling](https://reactnative.dev/docs/style)

- **Text Input** `(layout)`
  - `TextInput` is a core component in React Native that allows the user to enter text. It is commonly used to collect user data, like emails or passwords. You can customize the appea…
  - [Text Input](https://reactnative.dev/docs/textinput)
- **Image** `(layout)`
  - The `Image` component is used to display images in a React Native application. It allows you to load and display local as well as remote images, providing essential props and meth…
  - [Image](https://reactnative.dev/docs/image)
- **Pressable** `(layout)`
  - Pressable is a core component in React Native that makes any view respond properly to touch or press events. It provides a wide range of event handlers for managing user interacti…
  - [Pressable](https://reactnative.dev/docs/pressable)
- **Stylesheets in React Native**
  - In React Native, stylesheets are objects that define the appearance of components. They provide a way to separate styling from the component's logic. Stylesheets are created using…
  - [Stylesheets](https://reactnative.dev/docs/stylesheet)
- **Layouts & Flexbox** `(layout)`
  - Layouts and Flexbox in React Native provide a system for arranging elements on the screen. It is based on the CSS Flexbox algorithm, which allows you to define how components are…
  - [Flexbox](https://reactnative.dev/docs/flexbox)
  - [Layout Props](https://reactnative.dev/docs/layout-props)
- **Accessibility** `(layout)`
  - Accessibility (often abbreviated as a11y) in React Native is a crucial aspect of application development that ensures your applications are usable by everyone, including individua…
  - [Accessibility](https://reactnative.dev/docs/accessibility)

## 8. Networking in React Native

Networking in React Native allows applications to communicate with remote servers to fetch or send data using standard web protocols. Developers typically utilize the built-in Fetch API to perform HTTP requests, which handles asynchronous data retrieval in a…

  - [Networking](https://reactnative.dev/docs/network)
  - [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
  - [Axios](https://axios-http.com/docs/intro)
  - [Managing network connection status in React Native](https://blog.logrocket.com/managing-network-connection-status-in-react-native/)

- **Connectivity Status** `(layout)`
  - Connectivity refers to the mechanisms that allow data transfer between your React Native app and external resources through various means of communication. It is essential to ensu…
  - [React Native NetInfo](https://github.com/react-native-netinfo/react-native-netinfo)
  - [Managing network connection status in React Native](https://blog.logrocket.com/managing-network-connection-status-in-react-native/)
- **Websockets** `(layout)`
  - WebSockets are a protocol that allows full-duplex communication between a client and a server over a single, long-lived connection. They are useful when real-time communication is…
  - [Networking: WebSocket Support](https://reactnative.dev/docs/network)
  - [The WebSocket API (WebSockets) - Web APIs](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
  - [WebSocket vs HTTP: Which Protocol Should You Use?](https://roadmap.sh/network-engineer/websocket-vs-http)
  - +1 more

## 9. Push Notifications

Push notifications in React Native allow you to send timely and relevant information to users even when they aren't actively using your app. The original native push notification functionality in React Native has been deprecated. Now, you'll typically rely on…

  - [PushNotificationIOS](https://reactnative.dev/docs/pushnotificationios)
  - [Expo Notifications](https://docs.expo.dev/versions/latest/sdk/notifications/)
  - [Expo push notifications setup](https://docs.expo.dev/push-notifications/push-notifications-setup/)
  - [Expo Notifications with EAS | Complete Guide](https://www.youtube.com/watch?v=BCCjGtKtBjE)

*No subtopics.*

## 10. Interactions

Interaction in React Native means dealing with how the user can interact with your application. This typically involves handling touch events, gestures, and animations to provide a more engaging and dynamic user experience. There are several built-in componen…

  - [Animations](https://reactnative.dev/docs/animations)
  - [LayoutAnimations](https://reactnative.dev/docs/layoutanimation)

- **Touchables**
  - In React Native, `Touchable` components are used to handle user interactions like taps, long presses, and double-taps on the appropriate elements. Each of these components is from…
  - [Handling Touches](https://reactnative.dev/docs/handling-touches)
  - [TouchableOpacity](https://reactnative.dev/docs/touchableopacity)
- **Gesture Responder System**
  - Gesture handling is an essential and powerful feature in React Native that helps create interactive and responsive user interfaces. React Native provides several built-in componen…
  - [Animations](https://reactnative.dev/docs/animations)
  - [LayoutAnimations](https://reactnative.dev/docs/layoutanimation)
  - [Animated](https://reactnative.dev/docs/animated)
- **Scrolling and Swiping**
  - In React Native, scrolling and swiping interactions can be defined and customized with a set of built-in components. These components are efficient and provide fluid navigation th…
  - [Handling Touches](https://reactnative.dev/docs/handling-touches)
  - [Using a ScrollView](https://reactnative.dev/docs/using-a-scrollview)
  - [React Native Gesture Handler: Swipe, long-press, and more](https://blog.logrocket.com/react-native-gesture-handler-tutorial-examples/)
- **Screen Navigation**
  - In React Native, navigating from one screen to another is a crucial aspect of app development. The most commonly used navigation libraries are React Navigation and React Native Na…
  - [React Navigation](https://reactnavigation.org/)
- **Animations**
  - Animations in React Native allow developers to create smooth, fluid, and dynamic user interfaces by changing the properties of components over time. The framework provides the Ani…
  - [Animations](https://reactnative.dev/docs/animations)
  - [LayoutAnimations](https://reactnative.dev/docs/layoutanimation)
  - [Animated](https://reactnative.dev/docs/animated)

## 11. Deep Linking

Deep linking in React Native allows your app to open and navigate to a specific screen or content when a user clicks on a URL or a custom URI scheme. It essentially creates a direct pathway into a particular section of your application, bypassing the typical…

  - [Understanding deep linking in React Native](https://blog.logrocket.com/understanding-deep-linking-in-react-native/)
  - [Deep Linking in React Native: Navigating to Specific App Screens](https://clouddevs.com/react-native/deep-linking/)
  - [A Complete Guide to Deep Linking with Custom domain in React Native](https://dev.to/amitkumar13/a-complete-guide-to-deep-linking-with-custom-domain-in-react-native-bj3)

*No subtopics.*

## 12. Security

Security is a vital consideration in React Native application development, as it helps protect user data and sensitive information. Key best practices include using secure storage solutions for sensitive data, such as authentication tokens and user credential…

  - [Security](https://reactnative.dev/docs/security)
  - [Secure Authentication and Authorization in React Native](https://medium.com/@christopherobocha/secure-authentication-and-authorisation-in-react-native-a260f1787a89)

- **Authentication**
  - Authentication is the process of verifying the identity of a user before granting them access to specific features or data within a mobile application. In React Native, this typic…
  - [Authentication and Deep Linking](https://reactnative.dev/docs/security#authentication-and-deep-linking)
- **Networking Security in React Native**
  - Networking security in React Native involves protecting the data transmitted between your application and a backend server to prevent unauthorized access or interception. This is…
  - [Networking](https://reactnative.dev/docs/network)
  - [Efficient Network Communication](https://medium.com/@Blochware/efficient-network-communication-best-practices-for-handling-api-calls-in-react-native-b5bebbc8ba71)
- **Storage in React Native**
  - Storage in React Native refers to the various methods used to save data persistently on a mobile device so that information remains available even after the application is closed.…
  - [Async Storage](https://github.com/react-native-async-storage/async-storage)
  - [Best Data Storage Option for React Native Apps](https://dev.to/ammarahmed/best-data-storage-option-for-react-native-apps-42k)
- **Permissions**
  - Permissions in React Native are how your app requests access to sensitive user data or device features, like the camera, microphone, or location. When your app needs to use one of…
  - [PermissionsAndroid](https://reactnative.dev/docs/permissionsandroid)
  - [react-native-permissions](https://github.com/zoontek/react-native-permissions)
  - [Managing app permissions in React Native](https://blog.logrocket.com/react-native-permissions/)
  - +3 more

## 13. Storage

React Native offers several methods for persisting data locally within applications, each catering to different storage needs and use cases. The primary options include Async Storage, which provides a simple key-value storage system suitable for small-scale d…

  - [Best Data Storage Option for React Native Apps](https://dev.to/ammarahmed/best-data-storage-option-for-react-native-apps-42k)

*No subtopics.*

## 14. Testing

Testing a React Native app usually combines Jest for unit and component tests, React Native Testing Library for rendering components and interacting with them the way a user would, and an end-to-end tool such as Detox, Appium, or Maestro that drives the app o…

  - [Testing Overview](https://reactnative.dev/docs/testing-overview)
  - [Detox](https://wix.github.io/Detox/)
  - [React Native Testing Library](https://github.com/callstack/react-native-testing-library)

- **For Android** `(layout)`
  - Native modules in React Native provide a powerful way to access device-specific features and capabilities that are not available through the standard React Native APIs. For exampl…
  - [Android Native Modules](https://reactnative.dev/docs/legacy/native-modules-android)

## 15. Performance

Performance is a crucial aspect of any application, and React Native is no exception. Optimizing performance in your React Native apps will not only lead to a better user experience but also lessen the load on device resources.

  - [Performance](https://reactnative.dev/docs/performance)

- **Understand Frame Rates**
  - Frame rate measures the frequency at which individual images, known as frames, are displayed on a screen to create the illusion of motion. In React Native applications, maintainin…
  - [Performance Overview](https://reactnative.dev/docs/performance)
- **Common Problem Sources in React Native Performance**
  - Performance issues in React Native often stem from an overloaded JavaScript thread, which handles business logic, API calls, and state management. When this thread becomes blocked…
  - [Performance Problems](https://reactnative.dev/docs/performance#common-sources-of-performance-problems)
- **Speeding up Builds**
  - Building your React Native app could be expensive and take several minutes of developers time. This can be problematic as your project grows and generally in bigger organizations…
  - [Speeding up your Build phase](https://reactnative.dev/docs/build-speed)
- **Optimizing Flatlist Config**
  - Optimizing Flatlist configuration involves fine-tuning the properties of the Flatlist component to improve scrolling performance and memory usage in large data lists. By leveragin…
  - [Optimizing Flatlist Configuration](https://reactnative.dev/docs/optimizing-flatlist-configuration)
- **RAM Bundles + Inline Requires**
  - Inline requires defer loading a module until it is first used instead of at startup, which trims the time to interactive for apps with many screens or rarely used features. Random…
  - [Optimizing JavaScript loading](https://reactnative.dev/docs/optimizing-javascript-loading)
- **Profiling**
  - Use the built-in profiler to get detailed information about work done in the JavaScript thread and main thread side-by-side. Access it by selecting Perf Monitor from the Debug men…
  - [Profiling React Native](https://reactnative.dev/docs/profiling)

## 16. Using Native Modules

Native Modules allow React Native applications to access platform-specific features and native APIs that are not available through the default JavaScript bridge. By writing custom code in languages like Swift or Objective-C for iOS, and Java or Kotlin for And…

  - [Native Modules Introduction](https://reactnative.dev/docs/native-platform)

- **For iOS** `(layout)`
  - iOS native modules in React Native allow developers to tap into the rich ecosystem of iOS features and functionalities that are not directly accessible through the standard React…
  - [iOS Native Modules](https://reactnative.dev/docs/legacy/native-modules-ios)

## 17. Publishing Apps

Publishing React Native apps is the process of deploying your application on various app stores so that users can download and use your app. The two most popular app stores for publishing are the Apple App Store (iOS) and the Google Play Store (Android).

  - [Publishing to Apple App Store](https://reactnative.dev/docs/publishing-to-app-store)
  - [Publishing to Google Play Store](https://reactnative.dev/docs/signed-apk-android)

- **Publishing Apps in App Store**
  - The App Store is Apple's official platform for distributing iOS apps to users with iPhones, iPads, and iPod Touch devices. To publish an app on the App Store, you need to follow s…
  - [Publishing to Apple App Store](https://reactnative.dev/docs/publishing-to-app-store)
- **Google Play Store** `(layout)`
  - Google Play Store is a digital distribution platform that allows developers to publish and release their React Native applications to Android users worldwide. To distribute an app…
  - [Publishing to Google Play Store](https://reactnative.dev/docs/signed-apk-android)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### React Basics

- **JSX**
  - JSX is a syntax extension for JavaScript that allows you to write HTML-like code within your JavaScript code. It was developed to be used with React and has become an integral par…
- **Components**
  - React components are the building blocks of the user interface (UI) in a React application. They are used to break down the UI into reusable, isolated, and manageable pieces. Comp…
- **State**
  - State is an object that holds data managed within a React component. It allows components to become dynamic and interactive by keeping track of its data changes. When the state of…
- **Props**
  - In React, **props** are short for _properties_ and are used to pass data from a parent component to a child component. They are similar to function arguments, and they help make c…

### Other side boxes

- **Create Expo App**
  - `create-expo-app` is a command line tool that generates a React Native project that works out of the box with Expo. It is the easiest way to get started building a new React Nativ…
- **Expo Snack**
  - Expo Snack is an online playground and development environment for creating and testing React Native projects. With Snack, you can easily edit and preview your code changes direct…
- **Switch**
  - A Switch is a visual component in React Native that provides a toggle interface for users to switch between two states, typically on and off. It functions as a controlled componen…
- **StatusBar**
  - The `StatusBar` component is used to control the appearance of the status bar on the top of the screen. It may strike as a bit unusual since, unlike other React Native components,…
- **ListViews**
  - `ListView` was the original list component in React Native, now superseded by the more efficient `FlatList` and `SectionList`. These components render data in a performant, scroll…
- **FlatList**
  - `FlatList` is a `React Native` core component that displays a scrolling list of changing, but similarly structured, data. It is an efficient list component that makes use of a lim…
- **SectionList**
  - `SectionList` is a component used to render sections and headers in a scroll view. It helps to manage and optimize a large list of items divided into categories. It is one of the…

### Debugging

- **In-App Developer Menu**
  - The In-App Developer Menu is a built-in interface in React Native that provides essential tools for debugging and development. By triggering this menu through a specific gesture o…
- **Enabling Fast Refresh**
  - Fast Refresh is a React Native feature that allows you to get near-instant feedback while making changes in your code. It achieves this by reloading only the portion of the app th…
- **LogBox**
  - LogBox is React Native's in-app display for logs, warnings, and errors during development. It groups and formats them, with stack traces for errors, so problems are easier to spot…
- **Sourcemaps**
  - Sourcemaps are files that act as a bridge between your bundled, minified JavaScript code and the original source code you actually wrote. When an error occurs in a production envi…
- **DevTools**
  - React Native DevTools is the modern, built-in debugging experience for React Native. It is designed for debugging React app concerns, such as inspecting components, stepping throu…
- **Scroll View**
  - In React Native, the `ScrollView` is a generic scrolling container used to provide a scrollable view to its child components. It is useful when you need to display scrollable cont…

### Component Tests

- **Fetch**
  - _Fetch_ is a JavaScript function available in React Native that is used to make network requests, similar to XMLHttpRequest in web applications. It allows you to handle requests a…
- **React Native Testing Library**
  - React Native Testing Library (RNTL) is a collection of tools and utilities to test React Native components. It is built on top of the Testing Library ecosystem, designed to work s…
- **React Test Renderer**
  - React Test Renderer is a library provided by the React team that allows you to render React components as JavaScript objects without depending on the DOM or a native mobile enviro…

### Expo Ecosystem

- **React Native Async Storage**
  - Async Storage is an unencrypted, asynchronous, persistent key-value storage system for React Native. It was removed from React Native core and now lives in the community package `…
- **expo-secure-store**
  - Expo Secure Store is a built-in package provided by the Expo SDK to store encrypted data securely on users' devices. It is a key-value storage system, but it is not designed to st…
- **Expo File System**
  - Expo File System is a universal module that provides access to the file system on the device. Using this module, you can perform various file operations like reading, writing, cop…
- **expo-sqlite**
  - expo-sqlite is a module that provides an interface for a local SQLite database in React Native applications. It allows developers to store, query, and manage structured data direc…
- **Other Storage Options**
  - Beyond basic local storage solutions, React Native applications often require more specialized ways to manage data. These options include libraries like SQLite for relational data…

### E2E Testing

- **Jest**
  - Jest is a delightful JavaScript Testing Framework with a focus on simplicity. It works with projects using: Babel, TypeScript, Node, React, Angular, Vue and more!
- **Detox**
  - Detox is an end-to-end testing framework for React Native applications. It enables you to run tests on an actual device or in a simulator/emulator environment. The goal of Detox i…
- **Appium**
  - Appium is an open-source test automation framework for mobile devices, targeting native, hybrid, or mobile-web apps for iOS, Android, and Windows platforms. Appium works with mult…
