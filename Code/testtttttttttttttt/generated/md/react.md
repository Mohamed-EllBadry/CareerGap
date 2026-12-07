# React Developer

**Track:** `react`
**Type:** skill
**Source stats:** 82 content boxes, 43 content edges, 13 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. CLI Tools

CLI tools are command line programs that help developers set up, run, and manage a React project without doing everything by hand. They handle tasks like creating a new project structure, starting a development server, or bundling code for production. Most mo…

  - [vite](https://vitejs.dev)

- **Vite** *[Personal Recommendation (Opinion)]*
  - Vite is a build tool that starts a development server almost instantly and updates the browser as soon as you save a file. It uses native ES modules during development instead of…
  - [Vite Website](https://vitejs.dev)
  - [Vite Documentation](https://vitejs.dev/guide)
  - [Vite Crash Course](https://youtu.be/LQQ3CR2JTX8)
  - +1 more
- **Component Life Cycle** *[Personal Recommendation (Opinion)]* `(layout)`
  - The component lifecycle describes the different stages a component goes through, from being created and added to the page, to updating, and finally being removed. In function comp…
  - [Lifecycle of Reactive Effects](https://react.dev/learn/lifecycle-of-reactive-effects)
  - [Class Component](https://react.dev/reference/react/Component)
  - [React component lifecycle: React lifecycle methods & hooks](https://tsh.io/blog/react-component-lifecycle-methods-vs-hooks/)
  - +1 more

## 2. Components

Components are the building blocks of a React application. Each one is a piece of code, usually a function, that returns some UI and can be reused across the app. Breaking an interface into components makes the code easier to read, test, and maintain.

  - [Creating and nesting components](https://react.dev/learn#components)
  - [Explore the different types of components in React](https://www.robinwieruch.de/react-component-types/)
  - [What is the difference between components, elements, and instances?](https://www.robinwieruch.de/react-element-component/)
  - [Components & Templates in React](https://www.youtube.com/watch?v=9D1x7-2FmTA)

- **Render Props** *[Personal Recommendation (Opinion)]* `(layout)`
  - A render prop is a pattern where a component takes a function as a prop and calls it to decide what to render. This allows the component to share logic with whatever gets rendered…
  - [Render Props in React](https://react.dev/learn/passing-props-to-a-component)
  - [How to create a Render Prop Component](https://www.robinwieruch.de/react-render-props/)
  - [Render Props Pattern](https://www.patterns.dev/posts/render-props-pattern/)

## 3. Hooks

Hooks are functions that let you use React features like state and lifecycle behavior inside function components. They were introduced to avoid the need for class components when handling things like data fetching or subscriptions. Every hook name starts with…

  - [Hooks Reference](https://react.dev/reference/react)

- **Writing Custom Hooks** *[Personal Recommendation (Opinion)]*
  - A custom hook is a function you write yourself that starts with "use" and calls other hooks inside it. It lets you extract reusable logic, such as fetching data or tracking window…
  - [Reusing Logic with Custom Hooks](https://react.dev/learn/reusing-logic-with-custom-hooks)
  - [How to create a custom Hook (2) followed by Examples](https://www.robinwieruch.de/react-custom-hook/)
  - [Custom Hooks in React](https://www.youtube.com/watch?v=I2Bgi0Qcdvc)
- **Hooks Best Practices** *[Personal Recommendation (Opinion)]*
  - To fully leverage the capabilities of React Hooks, it is crucial to adopt best practices that not only enhance code readability but also optimize performance. By adhering to these…
  - [Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks/)
  - [React Hooks Best Practices: Unlocking Efficiency and Elegance](https://medium.com/womenintechnology/react-hooks-best-practices-unlocking-efficiency-and-elegance-da23f7e1418a)
  - [Mastering React Hooks: Best Practices and Common Pitfalls](https://dev.to/codesensei/mastering-react-hooks-best-practices-and-common-pitfalls-3d9i)
  - +1 more

## 4. Rendering

Rendering is the process where React takes your component code and turns it into actual elements on the screen. React decides when to re-render a component based on changes to its state or props. Understanding how rendering works helps explain why an app upda…

  - [Render and Commit - Official Docs](https://react.dev/learn/render-and-commit)
  - [Rendering in React - ui.dev](https://ui.dev/why-react-renders)
  - [Fix the slow render before you fix the re-render](https://kentcdodds.com/blog/fix-the-slow-render-before-you-fix-the-re-render)

*No subtopics.*

## 5. Routing

A router in React handles navigation between different views or pages without reloading the whole browser page. It matches the current URL to a specific component and renders it, giving the app the feel of multiple pages while staying a single-page applicatio…

  - [How to use Routing in React JS: A Comprehensive Guide.](https://blog.logrocket.com/react-router-v6-guide/)
  - [React Router 6 – Tutorial for Beginners.](https://www.youtube.com/watch?v=59IXY5IDrBA)

- **React Router** *[Personal Recommendation (Opinion)]*
  - React Router is a standard library for routing in React applications. It enables navigation between different views or components within a single-page application (SPA) without re…
  - [React Router — Official Website](https://reactrouter.com/)
  - [What is React Router?](https://www.w3schools.com/react/react_router.asp)
  - [React Router V7: A Crash Course](https://dev.to/pedrotech/react-router-v7-a-crash-course-2m86)
- **TanStack Router** *[Alternative Option (Pick this or purple)]*
  - Tanstack Router is a routing library built with type safety in mind, generating types based on your route definitions. It supports features like nested routes, loaders for fetchin…
  - [TanStack Router Documentation](https://tanstack.com/router/latest/docs/framework/react/overview)
  - [TanStack Router - Crash Course](https://www.youtube.com/watch?v=4sslBg8LprE&list=PLOQjd5dsGSxJilh0lBofeY8Qib98kzmF5)
  - [TanStack Router Vite: Ultimate Guide for Beginners](https://www.youtube.com/watch?v=AN9rD7y9MS8)

## 6. Styling

While "CSS in JS" is the most predominant way of styling modern frontend applications, there are several different ways to style your React applications whether it is vanilla CSS, [CSS Modules](https://github.com/css-modules/css-modules), or [CSS in JS](https…

  - [Visit the Dedicated CSS Roadmap](https://roadmap.sh/css)
  - [Ways to CSS style a React application](https://www.robinwieruch.de/react-css-styling/)

- **Panda CSS** *[Alternative Option (Pick this or purple)]*
  - Panda CSS is a CSS-in-JS tool that generates static CSS at build time instead of at runtime. You write styles using a type-safe API in your components, and Panda extracts and comp…
  - [Official Website](https://panda-css.com)
  - [Tutorials and videos to get started with Panda!](https://panda-css.com/learn)
  - [Panda CSS – CSS-in-JS without Runtime Overhead](https://infinum.com/blog/panda-css-css-in-js-without-runtime-overhead/)
  - +1 more
- **CSS Modules** *[Alternative Option (Pick this or purple)]*
  - CSS Modules let you write regular CSS files where class names are automatically scoped to the component that imports them. This avoids the common problem of class name collisions…
  - [Project GitHub Repository](https://github.com/css-modules/css-modules)
  - [Using CSS Modules In React App](https://medium.com/@ralph1786/using-css-modules-in-react-app-c2079eadbb87)
  - [CSS Modules: Why are they great?](https://www.youtube.com/watch?v=pKMWU9OrA2s)
- **Tailwind CSS** *[Personal Recommendation (Opinion)]*
  - Tailwind CSS is a utility-first CSS framework where you style elements by combining small, single-purpose classes directly in your markup. Instead of writing custom CSS files, you…
  - [Tailwind Website](https://tailwindcss.com)
  - [Tailwind CSS Full Course for Beginners](https://www.youtube.com/watch?v=lCxcTsOHrjo)
  - [Tailwind CSS Crash Course](https://www.youtube.com/watch?v=UBOj6rqRUME)
  - +1 more

## 7. State Management

Application state management is the process of maintaining knowledge of an application's inputs across multiple related data flows that form a complete business transaction -- or a session -- to understand the condition of the app at any given moment. In comp…

  - [What is State Management?](https://www.techtarget.com/searchapparchitecture/definition/state-management)
  - [Overview of State in React](https://www.robinwieruch.de/react-state/)

- **Jotai** *[Personal Recommendation (Opinion)]*
  - Jotai is a state management library built around small, independent units of state called atoms. Instead of one large central store, you create atoms as needed and combine them ho…
  - [Official Website: Jotai](https://jotai.org/)
  - [State Management on React - Jotai](https://dev.to/kevin-uehara/state-management-on-react-part-3-jotai-i7f)
  - [Jotai React - Better Global State Management](https://www.youtube.com/watch?v=ZcKzPZN7Ids)
- **MobX** *[Alternative Option (Pick this or purple)]* `(layout)`
  - MobX is a state management library based on observable data, where changes to state automatically trigger updates in any component using that data. It relies on decorators or plai…
  - [Official Website: MobX](https://mobx.js.org/)
  - [How to Improve State Management in React with MobX](https://medium.com/whitespectre/how-to-improve-state-management-in-react-with-mobx-568808ff86a4)
  - [Mobx React - State Management](https://www.youtube.com/watch?v=AgcaGGkYy_8)
  - +1 more
- **Context** *[Alternative Option (Pick this or purple)]*
  - Context is a built-in React feature that lets you share data across the component tree without passing it through props at every level. You create a context, provide a value at so…
  - [Passing Data Deeply with Context](https://react.dev/learn/passing-data-deeply-with-context)
  - [State with useContext and useState/useReducer](https://www.robinwieruch.de/react-state-usereducer-usestate-usecontext/)
  - [React Context API Crash Course](https://www.youtube.com/watch?v=t9WmZFnE6Hg)

## 8. Component / Libraries

React component libraries are collections of pre-built, reusable components that can be used to speed up the development process. They can be styled using CSS in various ways, including traditional CSS files, CSS modules, and CSS-in-JS solutions like styled-c…

  - [MUI: React Component Library](https://mui.com/)
  - [NextUI.org](https://nextui.org/)

- **Material UI** *[Alternative Option (Pick this or purple)]*
  - Material UI, often called MUI, is a component library that implements Google's Material Design guidelines in React. It provides a wide range of components, from buttons to complex…
  - [Material UI website](https://mui.com/material-ui/getting-started/)
  - [React Material UI Course](https://www.youtube.com/watch?v=BHEPVdfBAqE&list=PLC3y8-rFHvwh-K9mDlrrcDywl7CeVL2rO)
  - [Material UI with React](https://www.youtube.com/watch?v=5cvg2qZwYrI)
- **Chakra UI** *[Alternative Option (Pick this or purple)]*
  - Chakra UI is a component library that provides accessible, ready-to-use React components along with a styling system based on style props. It focuses on accessibility and develope…
  - [Chakra UI Website](https://chakra-ui.com/)
  - [Chakra UI Official Getting Started](https://chakra-ui.com/docs)
  - [Official Getting Started Video](https://youtu.be/wI2vqXsjsIo)
  - +1 more
- **Shadcn UI** *[Personal Recommendation (Opinion)]*
  - Shadcn is an open-source framework providing pre-built, accessible, and customizable UI components for rapid web application development. It offers a streamlined approach to const…
  - [Official Website](https://ui.shadcn.com/)
  - [Documentation](https://ui.shadcn.com/docs)
  - [Shadcn Guide](https://blog.logrocket.com/shadcn-ui-adoption-guide/)
  - +1 more

## 9. Headless Component Libraries

Headless component libraries provide the logic and accessibility behavior of UI components, like managing open and closed states or keyboard navigation, without any built-in styling. Developers apply their own CSS or design system on top. This gives more desi…

  - [What are headless components?](https://dev.to/verthon/headless-ui-libraries-the-key-to-flexible-and-accessible-user-interfaces-546p)
  - [Headless Components: A Comprehensive Guide](https://blog.logrocket.com/the-complete-guide-to-building-headless-interface-components-in-react/)
  - [Rise of Headless Components](https://www.youtube.com/watch?v=_WtVG_pKsxM)

- **Base UI** *[Personal Recommendation (Opinion)]*
- **React Aria** *[Alternative Option (Pick this or purple)]*
  - React Aria is style-free out of the box, allowing you to build custom designs to fit your application or design system using any styling and animation solution. Each component is…
  - [Getting Started with React Aria](https://react-spectrum.adobe.com/react-aria/)
  - [Why You Should Use React Aria Components](https://www.youtube.com/watch?v=lTPh6NGLAmk)
- **Ark UI** *[Alternative Option (Pick this or purple)]* `(layout)`
  - Ark UI is a headless component library that provides the state and accessibility logic for common UI patterns, and works across multiple frameworks, not just React. It gives full…
  - [Official Website](https://ark-ui.com/)
  - [Official Website](https://ark-ui.com/docs/overview/about)
  - [What is ARK UI?](https://shaxadd.medium.com/enhance-your-user-interfaces-with-ark-ui-a-comprehensive-guide-7e87dd0a79cf)
  - +1 more

## 10. API Calls

APIs, short for Application Programming Interfaces, are software-to-software interfaces. Meaning, they allow different applications to talk to each other and exchange information or functionality. This allows businesses to access another business’s data, piec…

  - [AJAX and APIs](https://reactjs.org/docs/faq-ajax.html)
  - [How to fetch data in React](https://www.robinwieruch.de/react-hooks-fetch-data/)

*No subtopics.*

## 11. Testing

A key to building software that meets requirements without defects is testing. Software testing helps developers know they are building the right software. When tests are run as part of the development process (often with continuous integration tools), they b…

  - [What is Software Testing?](https://www.guru99.com/software-testing-introduction-importance.html)
  - [Testing Pyramid](https://www.browserstack.com/guide/testing-pyramid-for-test-automation)

- **Vitest** *[Personal Recommendation (Opinion)]*
  - Vitest is a testing framework built to work closely with Vite, sharing its configuration and fast startup time. It is designed as a drop-in alternative to Jest, with a similar API…
  - [Vitest Website](https://vitest.dev/)
  - [Testing with Vitest](https://www.youtube.com/watch?v=cM_AeQHzlGg)
- **React Testing Library** *[Personal Recommendation (Opinion)]*
  - The React Testing Library is a very lightweight solution for testing React components. It provides light utility functions on top of react-dom and react-dom/test-utils, in a way t…
  - [React Testing Library](https://testing-library.com/docs/react-testing-library/intro/)
  - [How to use React Testing Library](https://www.robinwieruch.de/react-testing-library/)
- **Jest** *[Alternative Option (Pick this or purple)]*
  - Jest is a JavaScript testing framework commonly used for unit and integration tests in React projects. It includes a test runner, assertion library, and mocking tools all in one p…
  - [Jest Website](https://jestjs.io/)
  - [Testing JavaScript with Jest on Vultr](https://developer.mozilla.org/en-US/blog/test-javascript-with-jest-on-vultr/)
- **Cypress** *[Alternative Option (Pick this or purple)]* `(layout)`
  - Cypress framework is a JavaScript-based end-to-end testing framework built on top of Mocha – a feature-rich JavaScript test framework running on and in the browser, making asynchr…
  - [Official Website](https://www.cypress.io/)
  - [Official Documentation](https://docs.cypress.io/guides/overview/why-cypress#Other)
  - [Cypress End-to-End Testing](https://www.youtube.com/watch?v=7N63cMKosIE)

## 12. Forms

Forms in React need extra handling compared to plain HTML, since input values are usually tied to component state to keep the UI in sync with user input. This includes tracking values, validating input, and showing error messages. Libraries exist to simplify…

  - [How to use Forms in React](https://www.robinwieruch.de/react-form/)
  - [React Forms: the SIMPLEST way](https://www.youtube.com/watch?v=CT-72lTXdPg)

- **React hook form** *[Personal Recommendation (Opinion)]*
  - React Hook Form is a library for managing form state and validation in React with minimal re-renders. It uses uncontrolled inputs by default, registering fields through refs inste…
  - [react-hook-form/react-hook-form](https://github.com/react-hook-form/react-hook-form)
  - [React Hook Form: Official Website](https://react-hook-form.com/)
- **Formik** *[Alternative Option (Pick this or purple)]* `(layout)`
  - Formik is a library for building forms in React, handling values, validation, and submission through a consistent API. It uses controlled inputs, meaning form state is tracked in…
  - [Official Website — Formik](https://formik.org/)
  - [formik/formik](https://github.com/formik/formik)
  - [Formik - Building React Forms easier](https://www.youtube.com/watch?v=khGypss-RJs)
  - +1 more
- **Formisch** *[Alternative Option (Pick this or purple)]*
  - Formisch is a lightweight library designed to simplify the process of handling forms in web applications by managing state, validation, and submission logic with minimal boilerpla…
  - [Formisch](https://formisch.dev/)
  - [formisch](https://github.com/open-circle/formisch)

## 13. SSR Frameworks

A framework built on top of React adds extra structure and features, such as routing, server-side rendering, or file-based page organization, that React itself does not provide. Choosing a framework can save time on setup and give a project a more opinionated…

  - [Next.js](https://nextjs.org/)
  - [Remix](https://remix.run/)
  - [Next.js 14 Full Course 2024](https://www.youtube.com/watch?v=wm5gMKuwSYk)
  - [Remix Crash Course](https://www.youtube.com/watch?v=RBYJTop1e-g)

- **react-router** *[Alternative Option (Pick this or purple)]*
  - As a framework, react-router extends beyond simple client-side navigation to include features like data loading, actions, and nested layouts, similar to what full frameworks like…
  - [Official Website](https://reactrouter.com/)
  - [remix-run react-router](https://github.com/remix-run/react-router)
- **Astro** *[Personal Recommendation (Opinion)]*
  - Astro is the web framework for building content-driven websites like blogs, marketing, and e-commerce. Astro is best-known for pioneering a new frontend architecture to reduce Jav…
  - [Astro Website](https://astro.build/)
  - [Astro Crash Course in 60 Minutes](https://www.youtube.com/watch?v=NniT0vKyn-E)
  - [How To: Add/Integrate React.js and TailwindCss into Astro framework](https://www.youtube.com/watch?v=d6CsWTVa42o)
- **Next.js** *[Personal Recommendation (Opinion)]*
  - Next.js is a React framework that adds features like server-side rendering, static site generation, and file-based routing on top of React. It handles a lot of the setup that woul…
  - [Visit the Dedicated Next.js Roadmap](https://roadmap.sh/nextjs)
  - [Official Docs for Getting Started](https://nextjs.org/docs/getting-started)
  - [Mastering Next.js](https://masteringnextjs.com/)
  - +1 more

## 14. Types & Validation

Types and validation in a React app help catch mistakes early and make sure data matches the expected shape, whether it comes from user input, an API, or props. Static typing checks this at compile time, while validation libraries check it at runtime, and the…

  - [What is TypeScript and why would I use it in place of JavaScript?](https://stackoverflow.com/questions/12694530/what-is-typescript-and-why-would-i-use-it-in-place-of-javascript)
  - [When Use Zod](https://www.totaltypescript.com/when-should-you-use-zod)

- **TypeScript** *[Personal Recommendation (Opinion)]*
  - TypeScript is a superset of JavaScript that adds static typing, letting you catch type-related errors before running the code. In React, it is used to type props, state, and funct…
  - [Visit the Dedicated TypeScript Roadmap](https://roadmap.sh/typescript)
  - [Official Website](https://www.typescriptlang.org/)
  - [The TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
  - +1 more
- **Zod** *[Personal Recommendation (Opinion)]*
  - Zod is a schema validation library for TypeScript that lets you define the shape of your data and validate it at runtime, while also inferring TypeScript types from that same sche…
  - [Zod Website](https://zod.dev/)
  - [Learn Zod In 30 Minutes](https://www.youtube.com/watch?v=L6BE-U3oy80)
- **Valibot** *[Alternative Option (Pick this or purple)]*
  - Valibot is a modular and type-safe schema validation library designed to be extremely lightweight and fast. It allows you to define schemas for your data and automatically infer T…
  - [Valibot - Alternative to Zod](https://valibot.dev/)
  - [valibot](https://github.com/open-circle/valibot)

## 15. Animation

React Animation allows you to change the visual state of elements over time, such as fading, sliding, or scaling them in response to user interaction or state changes. React does not include animation tools by default, so most projects rely on dedicated libra…

  - [Framer Motion Docs](https://www.framer.com/motion/)
  - [GSAP Docs](https://gsap.com/docs/v3/)
  - [React Spring Docs](https://www.react-spring.dev/docs/getting-started)

- **Framer Motion** *[Personal Recommendation (Opinion)]*
  - Framer Motion is an animation library for React that lets you animate components with simple props, such as defining an initial state, an animate state, and a transition. It suppo…
  - [Framer Motion Website](https://www.framer.com/motion/introduction/)
  - [Framer Motion Crash Course with React & TS](https://www.youtube.com/watch?v=hjbxaYTMhy0&list=PLA4qBVt61k3Phpwt7uqaptIg9NYZ5aNu_)
- **react spring** *[Alternative Option (Pick this or purple)]*
  - React Spring is a popular animation library for React that leverages the principles of spring physics to create smooth, natural-looking animations. Unlike traditional animation li…
  - [React Spring — Official Website](https://www.react-spring.dev/)
  - [How to Create Interactive Animations Using React Spring](https://www.sitepoint.com/react-spring-interactive-animations/)
  - [React Spring Crash Course](https://www.youtube.com/watch?v=f2vdduklY20&list=PLLnpHn493BHGrM7tAQL8qVtqwqzbuuE5_)
- **GSock** *[Alternative Option (Pick this or purple)]*
  - `GSAP` (GreenSock Animation Platform) is a framework-agnostic JavaScript animation library that turns developers into animation superheroes. Build high-performance animations that…
  - [GSAP: Homepage](https://gsap.com/docs/v3/)
  - [The Beginner's Guide to the GreenSock Animation Platform](https://www.freecodecamp.org/news/the-beginners-guide-to-the-greensock-animation-platform-7dc9fd9eb826/)
  - [Intro to Greensock Web Animation](https://www.youtube.com/watch?v=EOa7ccPWvXg)

## 16. Error Boundaries

An error boundary is a component that catches JavaScript errors thrown by its child components during rendering, preventing the whole app from crashing. Instead of showing a broken UI, it can display a fallback message. Error boundaries only catch errors in t…

  - [Error Boundaries in React](https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary)

*No subtopics.*

## 17. Server APIs

The react-dom/server APIs let you render React components to HTML on the server. These APIs are only used on the server at the top level of your app to generate the initial HTML. A [framework](https://react.dev/learn/start-a-new-react-project#production-grade…

  - [Documentation For API](https://react.dev/reference/react-dom/server)

*No subtopics.*

## 18. Suspense

Suspense is a React feature that lets a component "wait" for something, such as data or code, before rendering, showing a fallback UI in the meantime. It was originally built for code splitting with lazy loading, and has since been extended to support data fe…

  - [React Suspense](https://react.dev/reference/react/Suspense)
  - [React Suspense - A complete guide](https://hygraph.com/blog/react-suspense)

*No subtopics.*

## 19. Portals

A portal lets you render a component's children into a different part of the DOM, outside its parent's normal hierarchy. This is useful for things like modals or tooltips that need to visually sit above other content, even though logically they still belong t…

  - [Portals in React](https://react.dev/reference/react-dom/createPortal)
  - [React Portals](https://www.youtube.com/watch?v=HpHLa-5Wdys)

*No subtopics.*

## 20. Mobile Applications

React can be extended beyond the web to build mobile applications, reusing similar concepts like components, props, and state. This lets developers apply React knowledge to build apps that run on iOS and Android, instead of learning a completely separate nati…

  - [React Native Official website](https://reactnative.dev/)
  - [React Native Course for Beginners](https://www.youtube.com/watch?v=ZBCUegTZF7M)

- **React Native** *[Personal Recommendation (Opinion)]*
  - React Native is an open-source UI software framework created by Meta Platforms, Inc. It is used to develop applications for Android, Android TV, iOS, macOS, tvOS, Web, Windows and…
  - [Visit the Dedicated React Native Roadmap](https://roadmap.sh/react-native)
  - [React Native: Official Website](https://reactnative.dev/)
  - [Official Getting Started](https://reactnative.dev/docs/getting-started)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Component Basics

- **Functional Components**
  - Functional components are some of the more common components that will come across while working in React. These are simply JavaScript functions. We can create a functional compon…
- **JSX**
  - JSX is a syntax extension for JavaScript that lets you write HTML-like code inside your JavaScript files. React uses it to describe what the UI should look like, and it gets compi…
- **Props vs State**
  - Props (short for “properties”) and state are both plain JavaScript objects. While both hold information that influences the output of component render, they are different in one i…
- **Conditional Rendering**
  - Conditional rendering means showing different UI depending on a condition, such as whether a user is logged in or a list is empty. In React, this is often done with plain JavaScri…
- **Composition vs Inheritance**
  - Composition means building complex components by combining smaller, simpler ones. Instead of relying on inheritance, React encourages passing components as props or nesting them a…

### Basic Hooks

- **Lists and Keys**
  - Rendering a list in React usually means mapping over an array of data and returning a component for each item. React needs a unique key for each item in the list so it can track w…
- **Refs**
  - Refs provide a way to access DOM nodes or React elements created in the render method. In the typical React dataflow, props are the only way that parent components interact with t…
- **Events**
  - React wraps native browser events in its own system called synthetic events, so they behave consistently across different browsers. You attach event handlers directly in JSX, such…
- **High Order Components**
  - A higher order component, often shortened to HOC, is a function that takes a component and returns a new component with extra behavior or props added. It is a pattern for reusing…
- **useState Hook**
  - `useState` is a React Hook that lets you add state to functional components. When you call `useState`, you get back the current state value and a function to update it, allowing c…
- **useEffect Hook**
  - `useEffect` is a special hook that lets you run side effects in React. It is similar to componentDidMount and componentDidUpdate, but it only runs when the component (or some of i…
- **useCallback**
  - `useCallback` is a React hook that returns a memoized version of a callback function. It's used to optimize performance by preventing unnecessary re-renders. Specifically, it help…
- **useRef**
  - `useRef` is a React hook that provides a way to create a mutable reference that persists across component re-renders. It stores a value that doesn't cause re-renders when it chang…
- **useReducer**
  - `useReducer`: An alternative to useState. Accepts a reducer of type (state, action) => newState, and returns the current state paired with a dispatch method. (If you’re familiar w…
- **useMemo**
  - `useMemo` is a React hook that memoizes the result of a function. It is used to optimize performance by caching the result of a function and returning the cached result when the i…
- **useContext**
  - The `useContext` Hook lets us share data between components without having to pass props down through every level of the component tree. This is particularly useful when many comp…

### Common Hooks

- **Zustand**
  - Zustand is a small state management library that uses a single store defined with a simple function, without requiring reducers or actions like Redux. Components can read and upda…

### Other side boxes

- **Radix UI**
  - Radix UI is an open-source library designed to make it easier to create accessible and customizable User Interface (UI) components in React. It provides developers with a range of…
- **Playwright**
  - Playwright is an end-to-end testing tool built by Microsoft that can run tests across multiple browsers, including Chromium, Firefox, and WebKit. It supports features like automat…

### GraphQL

- **Apollo**
  - Apollo Client is a library for working with GraphQL APIs in React. It handles sending queries and mutations, caching the results, and keeping the UI in sync as data changes. It is…
- **Relay**
  - Relay is a JavaScript client used in the browser to fetch GraphQL data. It's a JavaScript framework developed by Facebook for managing and fetching data in React applications. It…

### REST

- **urql**
  - urql is a lightweight GraphQL client for React, built to be simpler and smaller than alternatives like Apollo or Relay. It supports caching, and its behavior can be extended throu…
- **TanStack Query**
  - TanStack Query, previously known as React Query, is a powerful library for fetching, caching, synchronizing, and updating server state in your React applications. It simplifies th…
- **Axios**
  - Axios is a promise-based HTTP client used to make requests from a React app to a server. It works similarly to the built-in fetch function but adds features like automatic JSON pa…
- **SWR**
  - SWR is a data fetching library for React whose name comes from "stale-while-revalidate", a caching strategy where old data is shown immediately while fresh data loads in the backg…
- **rtk-query**
  - [RTK Query](https://redux-toolkit.js.org/rtk-query/overview) is a data fetching and caching tool that is included in the Redux Toolkit package. It is designed to simplify common u…

## Needs a human look

- 1 archived items could not be placed

## Unplaced archived items

- useState (`YEpkbNzEMzS6wAKg85J_N`): no matching graph node
