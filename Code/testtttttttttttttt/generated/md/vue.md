# Vue Developer

**Track:** `vue`
**Type:** skill
**Source stats:** 84 content boxes, 31 content edges, 10 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Components

Components allow us to split the UI into independent and reusable pieces, and think about each piece in isolation.

  - [Components Basics](https://vuejs.org/guide/essentials/component-basics.html)
  - [Components in Depth](https://vuejs.org/guide/components/registration.html)

- **create-vue** `(layout)`
  - create-vue is a CLI tool that helps you create a new Vue project with a single command. It is a simple and easy-to-use tool that saves you time and effort when setting up a new Vu…
  - [Quick Start | Vue.js](https://vuejs.org/guide/quick-start.html)
  - [vuejs/create-vue](https://github.com/vuejs/create-vue)
- **Component Registration**
  - A Vue component needs to be "registered" so that Vue knows where to locate its implementation when it is encountered in a template. There are two ways to register components: glob…
  - [Component Registration](https://vuejs.org/guide/components/registration.html)
- **Single File Components**
  - Vue Single-File Components (a.k.a. `*.vue` files, abbreviated as SFC) is a special file format that allows us to encapsulate the template, logic, and styling of a Vue component in…
  - [Single File Components](https://vuejs.org/guide/scaling-up/sfc.html)
- **Events** `(layout)`
  - As we develop our applications we may need to communicate with the parent component in order to notify of some actions e.g. when a user clicks on a button. In order to do this we…
  - [Listening to Events](https://vuejs.org/guide/essentials/component-basics.html#listening-to-events)
  - [Events in Detail](https://vuejs.org/guide/components/events.html)
- **v-model**
  - v-model is a directive that allows you to create two-way data bindings on form input, textarea, and select elements. It automatically picks the correct way to update the element b…
  - [Vue.js Guide](https://vuejs.org/guide/components/v-model.html#component-v-model)
- **Attribute Inheritance**
  - Attribute inheritance aka "fallthrough attributes" is a feature of Vue.js that allows you to inherit attributes from a parent component.
  - [Fallthrough Attributes](https://vuejs.org/guide/components/attrs.html)

## 2. Templates

Vue uses an HTML-based template syntax that allows you to declaratively bind the rendered DOM to the underlying component instance's data. All Vue templates are syntactically valid HTML that can be parsed by spec-compliant browsers and HTML parsers.

  - [Template Syntax](https://vuejs.org/guide/essentials/template-syntax.html)

*No subtopics.*

## 3. API Styles

API styles refer to the two different ways you can write Vue components: Options API and Composition API. The Options API uses a structured object with predefined properties like `data`, `methods`, and `mounted` to organize component logic. The Composition AP…

  - [The Difference Between the Composition API and Options API in Vue](https://fjolt.com/article/vue-composition-api-vs-options-api)

- **Options API**
  - Vue offers many approaches for how to write components, including the Options API. It is the only API that is available in all versions of Vue. Its primary focus is on providing a…
  - [TypeScript with Options API](https://vuejs.org/guide/typescript/options-api.html)
  - [Options API Documentation](https://vuejs.org/api/#options-api)
- **Composition API**
  - Vue offers many approaches for how to write components, including the "Composition API", which is most commonly used via "Script Setup". This approach is based around pulling in l…
  - [TypeScript with Composition API](https://vuejs.org/guide/typescript/composition-api.html)
  - [Composition API FAQ](https://vuejs.org/guide/extras/composition-api-faq.html)
  - [Composition API](https://vuejs.org/api/#composition-api)
  - +1 more

## 4. Directives

Directives are special attributes with the `v-` prefix. Vue provides a number of built-in directives.

  - [Directives Documentation](https://vuejs.org/guide/essentials/template-syntax.html#directives)
  - [Built-in Directives](https://vuejs.org/api/built-in-directives.html)

- **v-text** `(layout)`
  - The `v-text` directive is used to set the textContent property of an element. It's important to note that when using this directive it will overwrite the HTML content inside the e…
  - [v-text Documentation](https://vuejs.org/api/built-in-directives.html#v-text)
- **v-html** `(layout)`
  - The `v-html` directive is similar to the `v-text` directive, but the difference is that `v-html` renders its content as HTML. This means that if you pass an HTML element it will b…
  - [v-html Documentation](https://vuejs.org/api/built-in-directives.html#v-html)

## 5. App Configurations

Every application instance exposes a `config` object that contains the configuration settings for that application. You can modify its properties before mounting your application.

  - [Vue.js Documentation](https://vuejs.org/api/application.html#app-config)

- **Error / Warn Handler**
  - Debugging in Vue.js involves identifying and fixing issues in your Vue applications. It’s an essential part of the development process, and there are several tools and techniques…
  - [Debugging Documentation](https://vuejs.org/v2/cookbook/debugging-in-vscode.html)
- **Global Properties**
  - Global properties allows you to add properties or methods that can be accessed throughout your application. This is particularly useful for sharing functionality or data across co…
  - [Application API - globalProperties](https://vuejs.org/api/application.html#app-config-globalproperties)
  - [Vue.js Global Properties](https://blog.logrocket.com/vue-js-globalproperties/)
- **Vue.js Performance Optimization Overview**
  - Key areas to improve Vue.js performance include lazy loading components to minimize initial load times, optimizing rendering to prevent unnecessary re-renders, implementing effici…
  - [How to Optimize Performance in Vue.js Applications: Beginner to Advanced Guide](https://dev.to/delia_code/how-to-optimize-performance-in-vuejs-applications-beginner-to-advanced-guide-53db)
  - [Vue Directives Basics](https://vuejs.org/guide/best-practices/performance.html)
  - [Pinia Documentation](https://pinia.vuejs.org/)
  - +1 more
- **Props** `(layout)`
  - If we are building a blog, we will likely need a component representing a blog post. We want all the blog posts to share the same visual layout, but with different content. Such a…
  - [Props Basics](https://vuejs.org/guide/essentials/component-basics.html#passing-props)
  - [Props in Depth](https://vuejs.org/guide/components/props.html)

## 6. Lifecycle Hooks

Each Vue component instance goes through a series of initialization steps when it's created - for example, it needs to set up data observation, compile the template, mount the instance to the DOM, and update the DOM when data changes. Along the way, it also r…

  - [Life Cycle Hooks](https://vuejs.org/guide/essentials/lifecycle.html)
  - [The Lifecycles of Vue.js](https://dev.to/amolikvivian/the-lifecycles-of-vue-js-lhh)

*No subtopics.*

## 7. Forms Handling

You can use the `v-model` directive to create two-way data bindings on form input elements. It automatically picks the correct way to update the element based on the input type.

  - [Form Input Bindings](https://vuejs.org/guide/essentials/forms.html)
  - [A complete guide to forms in Vue.js](https://blog.logrocket.com/an-imperative-guide-to-forms-in-vue-js-2/)
  - [Vue JS 3 Tutorial - Form Handling](https://www.youtube.com/watch?v=T-AE-GtSlN4)

- **Input Bindings**
  - Input bindings are a way to bind user input to a component's data. This allows the component to react to user input and update its state accordingly. Input bindings are typically…
  - [Input Bindings](https://vuejs.org/guide/essentials/forms)
- **v-model**
  - v-model is a directive that creates a two-way data binding between a form input element and a component's state. It automatically synchronizes the value shown in the input field w…
  - [Form Input Bindings](https://vuejs.org/guide/essentials/forms.html)
- **Modifiers**
  - Modifiers are special suffixes that can be added to directives (such as v-model and v-bind) to alter their behavior. Modifiers allow you to specify additional functionality or con…
  - [Modifiers](https://vuejs.org/guide/essentials/forms.html#modifiers)

## 8. Events Handling

When you build a dynamic website with Vue you'll most likely want it to be able to respond to events. For example, if a user clicks a button, submits a form, or even just moves their mouse, you may want your Vue site to respond somehow.

  - [Event Handling in Vue.js](https://vuejs.org/guide/essentials/event-handling.html)

- **Async Components** `(layout)`
  - In large applications, we may need to divide the app into smaller chunks and only load a component from the server when it's needed. To make that possible, Vue has a `defineAsyncC…
  - [Async Components](https://vuejs.org/guide/components/async.html)
- **Binding Events**
  - Vue.js is an open-source Model–View–ViewModel front-end JavaScript framework for building user interfaces and single-page applications. Vue.js has many own directives for DOM mani…
  - [Binding Events](https://vuejs.org/guide/essentials/event-handling)
- **Teleport Components** `(layout)`
  - Sometimes we may run into the following scenario: a part of a component's template belongs to it logically, but from a visual standpoint, it should be displayed somewhere else in…
  - [Teleport Components](https://vuejs.org/guide/built-ins/teleport.html)
- **Inline / Method Handlers** `(layout)`
  - In Vue.js, **inline handlers** are defined directly in the template using expressions, making them suitable for simple tasks. For example, you might use an inline handler to incre…
  - [Inline Handlers](https://vuejs.org/guide/essentials/event-handling#inline-handlers)
  - [Method Handlers](https://vuejs.org/guide/essentials/event-handling#method-handlers)
- **Provide / Inject** `(layout)`
  - Usually, when we need to pass data from the parent to a child component, we use props. However, imagine the case where we have a large component tree, and a deeply nested componen…
  - [Provide / Inject in Vue.js](https://vuejs.org/guide/components/provide-inject.html)
- **Event Modifiers** `(layout)`
  - In Vue.js, event modifiers are special postfixes that you can add to event handlers to control the behavior of events more easily. They help simplify common tasks such as stopping…
  - [Event Modifiers](https://vuejs.org/guide/essentials/event-handling#event-modifiers)
  - [Event Modifiers in Vue.js](https://www.freecodecamp.org/news/how-event-handling-works-in-vue-3-guide-for-devs/)

## 9. Computed Properties

In-template expressions are very convenient, but they are meant for simple operations. Putting too much logic in your templates can make them bloated and hard to maintain. Computed properties allow us to simplify the complex logic that includes reactive data.

  - [Computed Properties](https://vuejs.org/guide/essentials/computed.html#computed-properties)

- **Conditional Rendering** `(layout)`
  - The directive `v-if` is used to conditionally render a block. The block will only be rendered if the directive's expression returns a truthy value.
  - [Conditional Rendering](https://vuejs.org/guide/essentials/conditional.html)
- **Rendering Lists** `(layout)`
  - We can use the `v-for` directive to render a list of items based on an array. The `v-for` directive requires a special syntax in the form of `item in items`, where `items` is the…
  - [Rendering Lists in Vue.js](https://vuejs.org/guide/essentials/list.html)
- **Optimizing Renders** `(layout)`
  - Optimizing rendering is crucial for ensuring a smooth and efficient user experience across all your frontend projects. Sluggish webpages can lead to frustration for users, and pot…
  - [Optimizing Rendering in Vue](https://blog.logrocket.com/optimizing-rendering-vue/)
- **Debugging** `(layout)`
  - Debugging in Vue.js involves identifying and fixing issues in your Vue applications. It’s an essential part of the development process, and there are several tools and techniques…
  - [Debugging Documentation](https://vuejs.org/v2/cookbook/debugging-in-vscode.html)

## 10. Routing

Routing is an essential concept in Single Page Applications (SPA). When your application is divided into separated logical sections, and all of them are under their own URL, your users can easily share links among each other.

  - [Routing in Vue.js](https://vuejs.org/guide/scaling-up/routing.html)
  - [The Vue Router](https://router.vuejs.org/)

- **Vue Router**
  - Vue Router is the official router for Vue.js which allows creating static/dynamic routes, has support for navigation interception, allows for component based configuration and muc…
  - [The Vue Router](https://router.vuejs.org/)
  - [The Vue Router](https://www.youtube.com/watch?v=juocv4AtrHo)
- **Tailwind CSS** `(layout)`
  - CSS Framework that provides atomic CSS classes to help you style components e.g. `flex`, `pt-4`, `text-center` and `rotate-90` that can be composed to build any design, directly i…
  - [Tailwind Website](https://tailwindcss.com)
  - [Tailwind CSS Full Course for Beginners](https://www.youtube.com/watch?v=lCxcTsOHrjo)
  - [Tailwind CSS Crash Course](https://www.youtube.com/watch?v=UBOj6rqRUME)
  - +1 more

## 11. Forms

Apart from the built-in form-binding support, there are several options available that allow for handling forms and data in much convenient manner.

  - [Form Input Bindings](https://vuejs.org/guide/essentials/forms.html)
  - [User Inputs in Vue 3](https://vueschool.io/lessons/user-inputs-vue-devtools-in-vue-3?friend=vuejs)

- **Formkit**
  - FormKit helps build forms faster by simplifying form structure, generation, validation, theming, submission, error handling, and more.
  - [Formkit Documentation](https://formkit.com/)
- **VeeValidate** `(layout)`
  - VeeValidate is a form validation library for Vue that allows you to handle input validation, error messages, and form state management with ease. It provides a set of components a…
  - [Vee Website: Vee Validate](https://vee-validate.logaretm.com/v4/)
  - [logarem/vee-validate](https://github.com/logaretm/vee-validate)

## 12. Server-side rendering

Server-side rendering refers to the process that the service side completes the HTML structure splicing of the page, sends it to the browser, and then binds the status and events for it to become a fully interactive page.

  - [What is Server Side Rendering (SSR)?](https://www.educative.io/answers/what-is-server-side-rendering)
  - [When should I Server-Side Render?](https://medium.com/@mbleigh/when-should-i-server-side-render-c2a383ff2d0f)
  - [Server-Side Rendering (SSR)](https://vuejs.org/guide/scaling-up/ssr.html)
  - [What is Server Side Rendering (SSR) for Web Development?](https://www.youtube.com/watch?v=okvg3MRAPs0)

- **Transition Group** `(layout)`
  - `<TransitionGroup>` is a built-in component designed for animating the insertion, removal, and order change of elements or components that are rendered in a list.
  - [TransitionGroup Component](https://vuejs.org/guide/built-ins/transition-group.html)
- **Vitest** `(layout)`
  - Vitest is a fast Vite-native unit test framework with out-of-box ESM and TypeScript support. It Works on React, Vue, Svelte and more projects created with Vite.
  - [Vitest Website](https://vitest.dev/)
  - [Testing with Vitest](https://www.youtube.com/watch?v=cM_AeQHzlGg)

## 13. Static Site Generators

A static site generator is a tool that generates a full static HTML website based on raw data and a set of templates. Essentially, a static site generator automates the task of coding individual HTML pages and gets those pages ready to serve to users ahead of…

  - [What is a Static Site Generator?](https://www.cloudflare.com/learning/performance/static-site-generator/)
  - [Next.js SSG](https://nextjs.org/docs/advanced-features/static-html-export)
  - [Gatsby SSG](https://www.gatsbyjs.com/docs/glossary/static-site-generator/)
  - [SSG — An 11ty, Vite And JAM Sandwich](https://www.smashingmagazine.com/2021/10/building-ssg-11ty-vite-jam-sandwich/)

- **Key Modifiers** `(layout)`
  - Input bindings are a way to bind user input to a component's data. This allows the component to react to user input and update its state accordingly. Input bindings are typically…
  - [Key Modifiers](https://vuejs.org/guide/essentials/event-handling#key-modifiers)
- **Mouse Button Modifiers** `(layout)`
  - Mouse button modifiers are a type of modifier that can be used with event handlers to specify which mouse button or buttons should trigger the event. These modifiers allow you to…
  - [Mouse Button Modifiers](https://vuejs.org/guide/essentials/event-handling#mouse-button-modifiers)
  - [Button Modifiers](https://medium.com/evolve-you/vue-3-keyboard-and-mouse-a4866d7d0e8)
- **Vitepress**
  - Vitepress is a static site generator that is built on top of Vite. It is a lightweight and fast static site generator that is designed to work with Vue 3. Vitepress is a great cho…
  - [Vitepress Website](https://vitepress.dev/)
- **Nuxt.js**
  - Nuxt.js is a free and open source JavaScript library based on Vue.js, Node.js, Webpack and Babel.js. Nuxt is inspired by Next.js, which is a framework of similar purpose, based on…
  - [Nuxt Docs](https://nuxt.com/docs/getting-started/introduction)
  - [Nuxt Examples](https://nuxt.com/docs/examples/essentials/hello-world)
  - [Get Started with Nuxt](https://explorers.netlify.com/learn/get-started-with-nuxt)
  - +1 more

## 14. State Management

Application state management is the process of maintaining knowledge of an application's inputs across multiple related data flows that form a complete business transaction -- or a session -- to understand the condition of the app at any given moment. In comp…

  - [State Management](https://vuejs.org/guide/scaling-up/state-management.html)
  - [What is State Management?](https://www.techtarget.com/searchapparchitecture/definition/state-management)

- **Pinia**
  - Pinia is a store library for Vue.js, and can be used in Vue 2 and Vue 3, with the same API, except in SSR and its installation. It allows state sharing between pages and component…
  - [Pinia Documentation](https://pinia.vuejs.org/)
  - [Learn Pinia in 30Minutes](https://www.youtube.com/watch?v=JGC7aAC-3y8)

## 15. API Calls

Vue doesn't ship its own HTTP client, so API calls are made with the browser's Fetch API or a library such as Axios. In a component, requests are typically started in the `onMounted` lifecycle hook (or `mounted` in the Options API) or in response to user acti…

  - [How To Make API calls in Vue.JS Applications](https://medium.com/bb-tutorials-and-thoughts/how-to-make-api-calls-in-vue-js-applications-43e017d4dc86)
  - [How to Use RapidAPI Client with Vue.js](https://rapidapi.com/guides/fetch-api-with-vue)

- **Apollo**
  - Apollo is a platform for building a unified graph, a communication layer that helps you manage the flow of data between your application clients (such as web and native apps) and…
  - [Apollo Website](https://www.apollographql.com)
  - [Apollo Docs](https://www.apollographql.com/docs/)
  - [Apollo's YouTube Channel](https://www.youtube.com/c/ApolloGraphQL/)
  - +1 more

## 16. Mobile Apps

Building a mobile application with Vue.js is not impossible. In fact, you can build production-ready apps that look and feel like native mobile apps with Vue.js.

  - [Comparing Vue.js mobile app development frameworks](https://blog.logrocket.com/comparing-vue-js-mobile-app-development-frameworks/#whyusevuejstobuildmobileapps)
  - [Native Script + Vue](https://nativescript-vue.org/)

- **Capacitor**
  - Since Vue.js is a web framework, it does not natively support mobile app development. So how do we get access to native mobile features such as the camera and geolocation? Ionic h…
  - [Building Cross-Platform Apps with Capacitor and Vue.js](https://blog.logrocket.com/building-cross-platform-apps-with-capacitor-and-vue-js/)
  - [Building Mobile Apps With Capacitor And Vue.js](https://www.smashingmagazine.com/2018/07/mobile-apps-capacitor-vue-js/)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Interpolation

- **v-bind**
  - The `v-bind` directive dynamically binds an HTML attribute to data. The shorthand for this directive is `:`
- **v-model**
  - v-model is a directive that creates a two-way data binding between a form input element and a piece of reactive state. It automatically syncs the value of the input with the corre…

### Conditionals

- **v-once**
  - v-once is a built-in directive used to render an element or component only once and skip future updates during subsequent re-renders. Once the initial content is rendered, the dat…
- **v-pre**
  - `v-pre` is a directive used to tell Vue to skip the compilation process for a specific element and all of its children. By using this directive, any mustache-style syntax or Vue-s…
- **v-show**
  - `v-show` is similar to `v-if` in that it allows you to conditionally render components. However, it does not remove the component from the DOM and merely toggles its `display` CSS…
- **v-if**
  - v-if is a directive used to conditionally render an element or a block based on the truthiness of an expression. When the expression evaluates to true, the element is added to the…

### Iterative

- **v-else**
  - The `v-else` conditionally renders an element or a template fragment as a function in case the `v-if` does not fulfil the condition.
- **v-else-if**
  - The `v-else-if` directive denotes an "else if" block for `v-if`. It must immediately follow an element with `v-if` or another `v-else-if`, and it can be chained multiple times. Vu…

### Event Binding

- **v-for**
  - The `v-for` directive is used to render an HTML element, a block of elements, or even a component based on an array, an object, or a set number of times. When using this directive…
- **v-on**
  - The v-on directive is placed on an element to attach an event listener. To attach an event listener with v-on we need to provide the event type, and any modifier, and a method or…

### Animations

- **Custom Directives**
  - So far you may have covered two forms of code reuse in Vue: components and composables. Components are the main building blocks, while composables are focused on reusing stateful…
- **Plugins**
  - Plugins are self-contained pieces of code that add app-level functionality to Vue. A plugin is either an object with an `install()` method or a function that acts as the install f…
- **Watchers**
  - Computed properties allow us to declaratively compute derived values. However, there are cases where we need to perform "side effects" in reaction to state changes - for example,…
- **Slots**
  - In some cases, we may want to pass a template fragment to a child component, and let the child component render the fragment within its own template. The `<slot>` element is a slo…
- **Transition**
  - Transitions are a built-in mechanism that automatically applies CSS classes to elements or components when they enter or leave the DOM. By wrapping content in a special transition…
- **Vuelidate**
  - Vuelidate is a lightweight, model-based validation library for Vue applications that uses a decoupled approach to handle form validation. It allows you to define validation rules…

### Templates

- **v-slot**
  - The v-slot directive to define slots in components, allowing you to pass and render content dynamically inside a component. For named slots, you use v-slot with a specific slot na…
- **v-cloak**
  - The v-cloak directive is used to prevent the uncompiled Vue template from being visible while the Vue instance is still loading. It temporarily hides the content until Vue has fin…
- **VueUse**
  - VueUse is a collection of utility functions based on Composition API. It has over 200+ functions, is tree-shakable, has first-class TypeScript support, and has a small bundle size…

### Testing

- **Quasar**
  - Quasar Framework is an open-source Vue.js based framework for building apps, with a single codebase, and deploy it on the Web as a SPA, PWA, SSR, to a Mobile App, using Cordova fo…
- **Vue Testing Library**
  - The Vue Testing Library is a very lightweight solution for testing Vue components. Its primary guiding principle is: The more your tests resemble the way your software is used, th…
- **Cypress**
  - Cypress framework is a JavaScript-based end-to-end testing framework built on top of Mocha – a feature-rich JavaScript test framework running on and in the browser, making asynchr…
- **Playwright**
  - Playwright Test was created specifically to accommodate the needs of end-to-end testing. Playwright supports all modern rendering engines including Chromium, WebKit, and Firefox.…

### Styling

- **Vuetify**
  - Vuetify is a Vue UI Library with beautifully handcrafted Material Components. No design skills required — everything you need to create amazing applications is at your fingertips.
- **Element UI**
  - Element UI is another Vue.js component library with several built-in components to style your Vue.js applications.

### GraphQL

- **Axios**
  - Axios is a client HTTP API based on the XMLHttpRequest interface provided by browsers. The most common way for frontend programs to communicate with servers is through the HTTP pr…
- **Fetch**
  - The `fetch()` method in JavaScript is used to request to the server and load the information on the webpages. The request can be of any APIs that return the data of the format JSO…

### HTTP

- **TanStack Query**
  - TanStack Query is a data fetching and caching library for Vue.js and React. It is a part of the TanStack ecosystem.
