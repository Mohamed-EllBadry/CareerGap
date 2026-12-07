# Next.js

**Track:** `nextjs`
**Type:** skill
**Source stats:** 94 content boxes, 27 content edges, 11 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Next.js is a React framework that enables functionalities like server-side rendering and static site generation for web applications. It provides a structure for organizing React components, handling routing, and optimizing performance. Next.js simplifies the…

  - [Next.js](https://nextjs.org/)
  - [Next.js Docs](https://nextjs.org/docs)
  - [Next.js Course](https://nextjs.org/learn)
  - [Next.js](https://github.com/vercel/next.js)

- **JavaScript Basics**
  - JavaScript is a programming language that adds interactivity to websites. It allows you to create dynamic content, control multimedia, animate images, and much more. Think of HTML…
  - [Visit Dedicated JavaScript Roadmap](https://roadmap.sh/javascript)
  - [The Modern JavaScript Tutorial](https://javascript.info/)
  - [JavaScript Crash Course for Beginners](https://youtu.be/hdI2bqOjy3c)
- **Why Frontend Frameworks?**
  - Building modern web applications often involves managing complex user interfaces, handling data efficiently, and ensuring a smooth user experience. Frontend frameworks like React,…
  - [Web3 Frontend – Everything You Need to Learn About Building Dapp Frontends](https://moralis.io/web3-frontend-everything-you-need-to-learn-about-building-dapp-frontends/)
  - [What is the difference between a framework and a library?](https://www.youtube.com/watch?v=D_MO9vIRBcA)
  - [Which JS Framework is best?](https://www.youtube.com/watch?v=cuHDQhDhvPE)
- **Why React?**
  - React is a JavaScript library designed for building user interfaces in a declarative and component-based way. It simplifies the process of creating dynamic and interactive web app…
  - [Visit Dedicated React Roadmap](https://roadmap.sh/react)
  - [React Website](https://react.dev)
  - [Full Stack React Developer Course](https://www.youtube.com/watch?v=Bvwq_S0n2pk)
- **SPA vs SSR**
  - Single-Page Applications (SPAs) load a single HTML page and dynamically update the content using JavaScript, providing a fluid user experience without full page reloads. Server-Si…
  - [How to build single-page applications with Next.js](https://nextjs.org/docs/app/guides/single-page-applications)
  - [Server-side Rendering (SSR)](https://nextjs.org/docs/pages/building-your-application/rendering/server-side-rendering)
  - [https://dev.to/santhanam87/ssr-vs-spa-showdown-choosing-the-right-rendering-approach-for-your-web-app-4439](https://dev.to/santhanam87/ssr-vs-spa-showdown-choosing-the-right-rendering-approach-for-your-web-app-4439)

## 2. React Frameworks

React frameworks provide structure and tools to streamline the development of React applications. They offer solutions for common challenges like routing, data fetching, state management, and build processes, allowing developers to focus on building features…

  - [Comparing The Top React Frameworks](https://dev.to/surajondev/comparing-the-top-cra-alternatives-9cg)

- **Why Next.js?** `(layout)`
  - Next.js is a React framework that provides extra features and optimizations beyond what React offers on its own. When choosing a framework built on React, Next.js stands out becau…
  - [10 Must-Know Benefits of Next.js for Modern Web Apps](https://www.designrush.com/agency/web-development-companies/nextjs/trends/benefits-of-next-js)
  - [Next.js 15 Tutorial - Introduction](https://www.youtube.com/watch?v=b4ba60j_4o8)
- **Next.js** `(layout)`
  - Next.js is a React framework that provides extra features and optimizations on top of React for building web applications. It simplifies development by offering solutions for rout…
  - [Next.js](https://nextjs.org/)
  - [Mastering Next.js](https://masteringnextjs.com)
  - [Next.js Full course](https://www.youtube.com/watch?v=9P8mASSREYM)
  - +1 more
- **Remix** `(layout)`
  - Remix is a full-stack web framework that focuses on web standards and modern web development patterns. It emphasizes server-side rendering and progressive enhancement to deliver f…
  - [Remix](https://remix.run/)
  - [Remix Docs](https://v2.remix.run/docs/)
  - [Remix Crash Course 2023](https://www.youtube.com/watch?v=RBYJTop1e-g)
- **Server-Side Rendering (SSR)** `(layout)`
  - Server-Side Rendering (SSR) is a technique where a web application's HTML is generated on the server in response to each user request. The server then sends the fully rendered HTM…
  - [Server-side Rendering (SSR)](https://nextjs.org/docs/pages/building-your-application/rendering/server-side-rendering)
  - [What is Server-Side Rendering: Definition, Benefits and Risks](https://solutionshub.epam.com/blog/post/what-is-server-side-rendering)
- **Single-Page Application (SPA) Rendering** `(layout)`
  - A Single-Page Application (SPA) is a web application that loads a single HTML page and dynamically updates that page as the user interacts with the application. This is achieved b…
  - [https://nextjs.org/docs/app/guides/single-page-applications](https://nextjs.org/docs/app/guides/single-page-applications)
  - [Single-page application](https://en.wikipedia.org/wiki/Single-page_application)
  - [Building Single-Page Applications (SPAs) with React and Next.js](https://medium.com/@blog.iroidsolutions/building-single-page-applications-spas-with-react-and-next-js-c8e02d806145)
- **Client-Side Rendering (CSR)** `(layout)`
  - In Client-Side Rendering (CSR) with React, the browser downloads a minimal HTML page and the JavaScript needed for the page. The JavaScript is then used to update the DOM and rend…
  - [Client-side Rendering (CSR)](https://nextjs.org/docs/pages/building-your-application/rendering/client-side-rendering)
  - [What is Client-side Rendering (CSR)?](https://prismic.io/blog/client-side-rendering)
- **Static Site Generation (SSG)** `(layout)`
  - Static Site Generation (SSG) is a rendering method that generates HTML pages at build time. This means that when a user requests a page, the server sends a pre-rendered HTML file,…
  - [Static Site Generation (SSG)](https://nextjs.org/docs/pages/building-your-application/rendering/static-site-generation)

## 3. create-next-app

The create-next-app CLI allow you to create a new Next.js application using the default template or an example from a public GitHub repository. It is the easiest way to get started with Next.js.

  - [create-next-app](https://nextjs.org/docs/app/api-reference/cli/create-next-app)
  - [Create Next App | Create Next Js Project](https://www.youtube.com/watch?v=o1cRvsrHbfo)

*No subtopics.*

## 4. Next.js Routing Basics

Routing is the process of defining how an application responds to client requests to specific endpoints (URIs). In Next.js, routing is primarily file-system based. This means that the structure of your `pages` directory directly corresponds to the routes of y…

  - [https://nextjs.org/docs/pages/building-your-application/routing](https://nextjs.org/docs/pages/building-your-application/routing)
  - [Defining Routes](https://nextjs.org/docs/14/app/building-your-application/routing/defining-routes)
  - [Next.js 15 Routing Explained For Beginners](https://www.youtube.com/watch?v=qivq_vDYFGk)

*No subtopics.*

## 5. Rendering Strategies

Rendering strategies determine how your application's user interface is generated and delivered to the user's browser. Different strategies offer varying trade-offs between performance, SEO, and data freshness. Choosing the right rendering strategy is crucial…

  - [Rendering Strategies](https://nextjs.org/learn/seo/rendering-strategies)
  - [How to build single-page applications with Next.js](https://nextjs.org/docs/app/guides/single-page-applications)
  - [Next.js Rendering Strategies: SSR, SSG, and ISR Compared](https://hybridheroes.de/blog/2023-05-31-next-js-rendering-strategies/)

- **Parallel Routes** `(layout)`
  - Parallel Routes allows you to simultaneously or conditionally render one or more pages within the same layout. They are useful for highly dynamic sections of an app, such as dashb…
  - [Parallel Routes](https://nextjs.org/docs/app/api-reference/file-conventions/parallel-routes)
  - [Next.js 15 Tutorial - Parallel Routes](https://www.youtube.com/watch?v=697kNwfU-4M)
- **Intercepting Routes** `(layout)`
  - Intercepting routes allows you to load a route from another part of your application within the current layout. This routing paradigm can be useful when you want to display the co…
  - [Intercepting Routes](https://nextjs.org/docs/app/api-reference/file-conventions/intercepting-routes)
  - [Next.js 15 Tutorial - Intercepting Routes](https://www.youtube.com/watch?v=FTiwIVxWC00)

## 6. Types of Routers

Next.js has two different routers: * **App Router**: The newer router that supports new React features like Server Components. * **Pages Router**: The original router, still supported and being improved. Before Next.js 13, the Pages Router was the main way to…

  - [Next.js Docs](https://nextjs.org/docs#app-router-and-pages-router)
  - [Next.js App vs. Pages Router - Which One is Better?](https://www.youtube.com/watch?v=EYDOXzpTRvw)

- **Pages Router** `(layout)`
  - The Pages Router in Next.js is a file-system based router built around the `pages` directory. Each file in the `pages` directory becomes a route based on its file name. For exampl…
  - [Pages Router](https://nextjs.org/docs/pages)
  - [Pages Router Tutorial](https://nextjs.org/learn/pages-router)
- **App Router** `(layout)`
  - The App Router is a file-system based router that uses React's latest features, such as [Server Components](https://react.dev/reference/rsc/server-components), [Suspense](https://…
  - [App Router Tutorial](https://nextjs.org/learn/dashboard-app)
  - [Next js Tutorial for Beginners | Nextjs 13 (App Router) with TypeScript](https://www.youtube.com/watch?v=ZVnjOPwW4ZA)
- **App Router** `(layout)`
  - The App Router in Next.js is a new routing system built on React Server Components, offering enhanced flexibility and performance compared to the traditional Pages Router. Before…
  - [Next.js: App Router vs Pages Router](https://dev.to/dcs-ink/nextjs-app-router-vs-pages-router-3p57)

## 7. Routing Terminology in Next.js

In Next.js, routing is primarily handled through the `app` directory (introduced in Next.js 13) and the older `pages` directory. Key terms include: * **Route:** A specific URL path that maps to a particular component or page. For example, `/blog/my-first-post…

  - [Project structure and organization](https://nextjs.org/docs/app/getting-started/project-structure)
  - [Next.js 15 Tutorial - Routing](https://www.youtube.com/watch?v=9602Yzvd7i)
  - [Next.js 15 Tutorial - Nested Routes](https://www.youtube.com/watch?v=H7JjKjkC33c)
  - [Next.js 15 Tutorial - Dynamic Routes](https://www.youtube.com/watch?v=k9g6aVLH3p4)
  - +1 more

*No subtopics.*

## 8. Rendering Pages in Next.js

Rendering refers to the process of converting your code into HTML that can be displayed in a web browser. Next.js offers different strategies for this, including server-side rendering (SSR), static site generation (SSG), incremental static regeneration (ISR),…

  - [Rendering Strategies](https://nextjs.org/learn/seo/rendering-strategies)
  - [Partial Prerendering](https://nextjs.org/docs/app/getting-started/partial-prerendering)
  - [Rendering User Interfaces (UI)](https://nextjs.org/learn/react-foundations/rendering-ui)

*No subtopics.*

## 9. Layouts and Templates

Layouts and templates provide a way to share UI elements across multiple pages, maintaining state and avoiding unnecessary re-renders. Layouts wrap around pages, persisting across route changes to preserve things like navigation bars or sidebars. Templates ar…

  - [Layouts for App Router](https://nextjs.org/docs/app/api-reference/file-conventions/layout#root-layouts)
  - [Layouts for Pages Router](https://nextjs.org/docs/pages/building-your-application/routing/pages-and-layouts)
  - [A guide to Next.js layouts and nested layouts](https://blog.logrocket.com/guide-next-js-layouts-nested-layouts/)
  - [Next.js 15 Tutorial - Layouts](https://www.youtube.com/watch?v=NK-8a8EzWrU)

*No subtopics.*

## 10. Loading and Streaming

The special file `loading.js` helps you create meaningful Loading UI with React Suspense. With this convention, you can show an instant loading state from the server while the content of a route segment loads. The new content is automatically swapped in once…

  - [Loading UI and Streaming](https://nextjs.org/docs/14/app/building-your-application/routing/loading-ui-and-streaming)
  - [Instant Loading States](https://nextjs.org/docs/14/app/building-your-application/routing/loading-ui-and-streaming#instant-loading-states)
  - [Suspense](https://react.dev/reference/react/Suspense)
  - [Next.js 15 Tutorial - Loading UI](https://www.youtube.com/watch?v=0OVg4ikUaz0)

*No subtopics.*

## 11. Error States

Error states in Next.js routing refer to how your application handles situations where a route cannot be successfully loaded or rendered. Errors can be divided into two categories: expected errors and uncaught exceptions. Expected errors are those that can oc…

  - [Error Handling](https://nextjs.org/docs/app/getting-started/error-handling#handling-expected-errors)
  - [Next.js 15 Tutorial - Error Handling](https://www.youtube.com/watch?v=fWV5WPSbgdg)

*No subtopics.*

## 12. Routing Patterns

The App Router provides a set of conventions to help you implement more advanced routing patterns. These include: * Parallel Routes: Allow you to simultaneously show two or more pages in the same view that can be navigated independently. * Intercepting Routes…

  - [Advanced Routing Patterns](https://nextjs.org/docs/13/app/building-your-application/routing#advanced-routing-patterns)

*No subtopics.*

## 13. API Endpoints

API Routes let you create an API endpoint inside a Next.js app. API endpoints work differently in Pages routers and App Routers: * Pages Router: Historically, Next.js used pages/api/\* for APIs. This approach relied on Node.js request/response objects and an…

  - [Route Handlers and Middleware](https://nextjs.org/docs/app/getting-started/route-handlers-and-middleware)
  - [API Routes for Pages Router](https://nextjs.org/docs/pages/building-your-application/routing/api-routes)
  - [Building APIs with Next.js](https://nextjs.org/blog/building-apis-with-nextjs)
  - [Next.js 15 Tutorial - Route Handlers](https://www.youtube.com/watch?v=27Uj6BeIDV0)

- **Static vs Dynamic API Endpoints**
  - API endpoints in Next.js allow you to create serverless functions that handle requests. These endpoints can be either static or dynamic, depending on how their routes are defined…
  - [Route Handlers and Middleware](https://nextjs.org/docs/app/getting-started/route-handlers-and-middleware)
  - [Dynamic API Routes for Pages Routers](https://nextjs.org/docs/pages/building-your-application/routing/api-routes#dynamic-api-routes)
  - [Building APIs with Next.js](https://nextjs.org/blog/building-apis-with-nextjs#12-app-router-vs-pages-router)
- **Caching API Endpoints in Next.js** `(layout)`
  - When you don't know the exact route segment names ahead of time and want to create routes from dynamic data, you can use Dynamic Segments that are filled in at request time or pre…
  - [Catch-all Segments for App Router](https://nextjs.org/docs/app/api-reference/file-conventions/dynamic-routes#catch-all-segments)
  - [Catch all API routes for Page Router](https://nextjs.org/docs/pages/building-your-application/routing/api-routes#catch-all-api-routes)
  - [Next.js 15 Tutorial - Catch all Segments](https://www.youtube.com/watch?v=d46hLIg1B3Q)
- **Streaming in Next.js API Endpoints** `(layout)`
  - Streaming in Next.js API endpoints allows you to send data to the client in chunks, rather than waiting for the entire response to be generated on the server before sending anythi…
  - [Streaming](https://nextjs.org/docs/app/api-reference/file-conventions/route#streaming)
  - [Streaming responses](https://nextjs.org/docs/pages/building-your-application/routing/api-routes#streaming-responses)
  - [Next.js 15 Tutorial - Streaming](https://www.youtube.com/watch?v=oSf1gUDGJOA)
- **Redirects in Next.js API Endpoints** `(layout)`
  - Redirects in Next.js API endpoints allow you to send a user from one URL to another. This is useful for various scenarios, such as moving or renaming pages, handling temporary con…
  - [How to handle redirects in Next.js for App Router](https://nextjs.org/docs/app/guides/redirecting)
  - [redirectHow to handle redirects in Next.js for Pages Router](https://nextjs.org/docs/pages/guides/redirecting)

## 14. Structuring Routes

Structuring routes in Next.js involves organizing your project's file system to define the different URLs (or routes) of your application. Each file within the `app` directory (or `pages` directory in older versions) corresponds to a specific route. The file'…

  - [Project structure and organization for App Router](https://nextjs.org/docs/app/getting-started/project-structure)
  - [Project Structure and Organization for Pages Router](https://nextjs.org/docs/pages/getting-started/project-structure)
  - [Next.js 15 Tutorial - Project Structure](https://www.youtube.com/watch?v=L0g87N0piT0)

*No subtopics.*

## 15. Proxy

Proxy is a function that runs before a request completes, letting you inspect and modify the request or response. It replaces Middleware, which served the same purpose in earlier versions of Next.js. It runs on Vercel's Edge Runtime, so you can rewrite URLs,…

  - [Proxy for App Router](https://nextjs.org/docs/app/getting-started/proxy)
  - [Proxy for Pages Router](https://nextjs.org/docs/pages/api-reference/file-conventions/proxy)
  - [Why Next.js Renamed Middleware to Proxy (And Why It Matters)](https://medium.com/skillstuff/why-next-js-renamed-middleware-to-proxy-and-why-it-matters-2d6697ca3fe1)
  - [Next.js 16 Middleware DEPRECATED - Authentication In Proxy Or Data Access Layer?](https://www.youtube.com/watch?v=zNgCFXZLoRk)

- **Middleware Use Cases**
  - Middleware in Next.js allows you to run code before a request is completed. This provides a flexible way to modify the response by rewriting, redirecting, adding headers, or even…
  - [Middleware for App Router](https://nextjs.org/docs/app/api-reference/file-conventions/middleware)
- **Route Matcher**
  - A route matcher in Next.js middleware allows you to conditionally execute middleware based on the incoming request's path. It defines specific patterns or conditions that the requ…
  - [Matcher for App Router](https://nextjs.org/docs/app/api-reference/file-conventions/proxy#matcher)
  - [Matcher for Pages Router](https://nextjs.org/docs/pages/api-reference/file-conventions/middleware#matcher)
- **Using Cookies in Next.js Middleware**
  - Cookies are small pieces of data that websites store on a user's computer to remember information about them, such as login details, preferences, or shopping cart items. In Next.j…
  - [Using Cookies for App Router](https://nextjs.org/docs/app/api-reference/file-conventions/middleware#using-cookies)
- **Setting Headers in Next.js Middleware**
  - Middleware in Next.js allows you to run code before a request is completed. Setting headers within middleware enables you to modify the HTTP response headers, controlling aspects…
  - [Setting Headers for App Router](https://nextjs.org/docs/app/api-reference/file-conventions/middleware#setting-headers)
  - [Setting Headers for Pages Router](https://nextjs.org/docs/pages/api-reference/config/next-config-js/headers)

## 16. Internationalization

Internationalization is the process of designing and developing applications that can be adapted to various languages and regions without engineering changes. Next.js enables you to configure the routing and rendering of content to support multiple languages.…

  - [How to implement internationalization in Next.js for App Router](https://nextjs.org/docs/app/guides/internationalization)
  - [How to implement internationalization in Next.js for Pages Router](https://nextjs.org/docs/pages/guides/internationalization)

*No subtopics.*

## 17. Fetching Location

Data fetching in Next.js allows you to render your content in different ways, depending on your application's use case. By default, layouts and pages are Server Components, which lets you fetch data and render parts of your UI on the server, optionally cache…

  - [Fetching Data](https://nextjs.org/docs/app/getting-started/fetching-data)
  - [Next.js 15 Tutorial - Data Fetching](https://www.youtube.com/watch?v=DRsU93Lde2)

- **Client-Side Data Fetching** `(layout)`
  - Client-side data fetching involves retrieving data directly in the user's browser using JavaScript. This happens after the initial HTML content is loaded. When a user interacts wi…
  - [Client-side Fetching for App Router](https://nextjs.org/docs/app/getting-started/fetching-data#client-components)
  - [Client-side Fetching for Pages Router](https://nextjs.org/docs/pages/building-your-application/data-fetching/client-side)
  - [Next.js 15 Tutorial - Fetching Data in Client Components](https://www.youtube.com/watch?v=7Kz4--kCBP0)
- **Server-Side Data Fetching for Locations** `(layout)`
  - Fetching data on the server in Next.js allows you to retrieve location information before the page is rendered. This approach improves performance by reducing the amount of work t…
  - [Client-side Fetching](https://nextjs.org/docs/app/getting-started/fetching-data#server-components)
  - [Next.js 15 Tutorial - Fetching Data in Server Components](https://www.youtube.com/watch?v=WKfPctdIDek)

## 18. Caching Data

Caching data in Next.js involves storing the results of data fetches so that subsequent requests for the same data can be served faster. Instead of repeatedly fetching data from a database or API, Next.js can retrieve it from the cache. This improves performa…

  - [Caching and Revalidating](https://nextjs.org/docs/app/getting-started/caching-and-revalidating)

- **Memoization in Fetch**
  - Memoization is an optimization technique that speeds up subsequent function calls by caching the results of previous calls with the same input parameters. This approach allows for…
  - [Request Memoization](https://nextjs.org/docs/app/guides/caching#request-memoization)
  - [Next.js 14 Tutorial - vRequest Memoization](https://www.youtube.com/watch?v=tcLe3Xi0fJE)
- **React Cache function** `(layout)`
  - The React `cache` function allows you to memoize the return value of a function, allowing you to call the same function multiple times while only executing it once. `fetch` reques…
  - [React cache function](https://nextjs.org/docs/app/guides/caching#react-cache-function)
- **Revalidating Cached Data** `(layout)`
  - Revalidation is the process of updating cached data. When you cache data, it's stored for a certain period. After that period, or based on specific events, you might want to refre…
  - [Revalidating](https://nextjs.org/docs/app/guides/caching#revalidating-1)
  - [Caching and Revalidating](https://nextjs.org/docs/app/getting-started/caching-and-revalidating#revalidatetag)

## 19. Data Fetching Patterns in Next.js

There are a few recommended patterns and best practices for fetching data in React and Next.js, including: * Fetching data on the server. * Fetching data only where it's necessary. * Using React's streaming and Suspense features to progressively render and in…

  - [Patterns and Best Practices](https://nextjs.org/docs/14/app/building-your-application/data-fetching/patterns#fetching-data-on-the-server)

- **Parallel vs Sequential**
  - When fetching data inside React components, you need to understand parallel and sequential data fetching. Parallel fetching starts independent requests at the same time, while seq…
- **Preloading data** `(layout)`
  - Another way to optimize data fetching is to use the preload pattern. You can optionally create a preload function to further optimize parallel data fetching. With this approach, y…
  - [Preloading data](https://nextjs.org/docs/14/app/building-your-application/data-fetching/patterns#preloading-data)
- **Node.js** `(layout)`
  - Node.js is a JavaScript runtime environment that executes JavaScript code outside of a web browser. It allows developers to use JavaScript for server-side scripting and to build s…
  - [Visit de Dedicated Node.js Roadmap](https://roadmap.sh/nodejs)
  - [Node.js](https://nodejs.org/en/about/)
  - [Edge Runtime](https://nextjs.org/docs/app/api-reference/edge)
- **Edge Runtime** `(layout)`
  - The Edge Runtime is a lightweight JavaScript runtime environment based on V8, designed to execute code closer to the user. It allows you to run server-side logic, like API routes…
  - [What is Edge Runtime?](https://edge-runtime.vercel.app/)
  - [Edge Runtime](https://nextjs.org/docs/app/api-reference/edge)

## 20. Handling Sensitive Data

Sensitive data, like API keys or user credentials, requires careful management to prevent exposure. In Next.js, you should avoid directly embedding such data in client-side code or committing it to your repository. Instead, leverage environment variables and…

  - [How to think about data security in Next.js](https://nextjs.org/docs/app/guides/data-security#data-fetching-approaches)
  - [How to Think About Security in Next.js](https://nextjs.org/blog/security-nextjs-server-components-actions)

*No subtopics.*

## 21. Server Functions

Server Functions are asynchronous functions that are executed on the server. They can be used in Server and Client Components to handle form submissions and data mutations in Next.js applications. In an `action` or mutation context, they are also called Serve…

  - [ServerActions](https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions)
  - [Next.js Server Actions](https://www.youtube.com/watch?v=gQ2bVQPFS4U)

*No subtopics.*

## 22. Runtimes and Types

In the context of Next.js, runtime refers to the set of libraries, APIs, and general functionality available to your code during execution. On the server, there are two runtimes where parts of your application code can be rendered: * The Node.js Runtime (defa…

  - [https://nextjs.org/docs/app/api-reference/edge](https://nextjs.org/docs/app/api-reference/edge)

*No subtopics.*

## 23. Client-Side Rendering in Next.js

Client-Side Rendering (CSR) means the browser receives a minimal HTML page from the server. The browser then downloads the JavaScript code, which is responsible for rendering the entire user interface. The JavaScript code fetches the data and dynamically gene…

  - [Server and Client Components for App Router](https://nextjs.org/docs/app/getting-started/server-and-client-components)
  - [Client-side Rendering for Pages Router](https://nextjs.org/docs/pages/building-your-application/rendering/client-side-rendering)
  - [Client Components](https://nextjs.org/docs/14/app/building-your-application/rendering/client-components)
  - [Next.js 15 Tutorial - Server and Client Components](https://www.youtube.com/watch?v=dMCSiA5gzkU)

*No subtopics.*

## 24. Server-Side Rendering (SSR)

Server-Side Rendering (SSR) is a technique where a web application's initial HTML is generated on the server in response to a user's request. This pre-rendered HTML is then sent to the client's browser, allowing the user to see the content immediately, even b…

  - [Server and Client Components for App Router](https://nextjs.org/docs/app/getting-started/server-and-client-components#when-to-use-server-and-client-components)
  - [Server-side Rendering (SSR) for App Router](https://nextjs.org/docs/pages/building-your-application/rendering/server-side-rendering)
  - [Server Components](https://nextjs.org/docs/14/app/building-your-application/rendering/server-components)
  - [Next.js 15 Tutorial - Server and Client Components](https://www.youtube.com/watch?v=dMCSiA5gzkU)

*No subtopics.*

## 25. Global CSS

Next.js provides several ways to style your application using CSS. One example is Global CSS, which refers to CSS styles that are applied across your entire application. This means that the styles defined in a global CSS file will affect all elements on every…

  - [Global CSS](https://nextjs.org/docs/app/getting-started/css#global-css)

- **CSS Modules** `(layout)`
  - CSS Modules locally scope CSS by generating unique class names. This allows you to use the same class in different files without worrying about naming collisions.
  - [CSS Modules](https://nextjs.org/docs/app/getting-started/css#css-modules)

## 26. Rendering Composition

Rendering composition is the practice of building complex user interfaces by combining smaller, reusable components. In Next.js, this is important because it allows you to strategically decide which parts of your application should be pre-rendered on the serv…

  - [Server and Client Composition Patterns](https://nextjs.org/docs/14/app/building-your-application/rendering/composition-patterns)
  - [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components#how-do-server-and-client-components-work-in-nextjs)
  - [Next.js 15 Tutorial - Server and Client Components](https://www.youtube.com/watch?v=dMCSiA5gzkU)

- **Images** `(layout)`
  - images account for a huge portion of the typical website’s page weight and can have a sizable impact on your website's LCP performance. The Next.js Image component extends the HTM…
  - [Image Optimization](https://nextjs.org/docs/app/getting-started/images)
- **Videos in Next.js** `(layout)`
  - Next.js provides various approaches and techniques to store and display video files without affecting performance. Videos can be embedded on the page using the HTML `<video>` tag…
  - [How to use and optimize videos](https://nextjs.org/docs/app/guides/videos)
  - [Add high-performance video to your Nextjs app](https://next-video.dev/docs)
- **Font Optimization** `(layout)`
  - The `next/font` module automatically optimizes your fonts and removes external network requests for improved privacy and performance. It includes built-in self-hosting for any fon…
  - [Font Optimization](https://nextjs.org/docs/app/getting-started/fonts)
- **Metadata** `(layout)`
  - The Metadata APIs can be used to define your application metadata for improved SEO and web shareability and include: * The static `metadata` object * The dynamic `generateMetadata…
  - [Metadata and OG images](https://nextjs.org/docs/app/getting-started/metadata-and-og-images#static-open-graph-images)
- **Package Bundling** `(layout)`
  - Bundling external packages can significantly improve the performance of your application. By default, packages imported inside Server Components and Route Handlers are automatical…
  - [How to optimize package bundling](https://nextjs.org/docs/app/guides/package-bundling)

## 27. Setting Things Up

Next.js allows you to customize your project to meet specific requirements. This includes integrations with TypeScript, ESlint, and more, as well as internal configuration options such as Absolute Imports and Environment Variables.

  - [Configuration](https://nextjs.org/docs/app/api-reference/config)

- **TypeScript** `(layout)`
  - TypeScript is a syntactic superset of JavaScript which adds static typing. This means that TypeScript adds syntax on top of JavaScript, allowing developers to add types. Next.js c…
  - [TypeScript](https://nextjs.org/docs/app/api-reference/config/typescript)
- **ESLint** `(layout)`
  - ESLint is an open-source static code analysis tool for JavaScript that identifies problematic patterns and style issues in your code, helping to enforce coding standards and preve…
  - [ESLint Plugin](https://nextjs.org/docs/app/api-reference/config/eslint)
- **Prettier** `(layout)`
  - Prettier is an opinionated code formatter that supports many languages, including JavaScript, TypeScript, and CSS. It automatically formats your code to adhere to a consistent sty…
  - [ESLint Plugin with Prettier](https://nextjs.org/docs/app/api-reference/config/eslint#with-prettier)
  - [eslint-config-prettier](https://github.com/prettier/eslint-config-prettier)

## 28. Environment Variables

Environment variables are dynamic values that can affect the behavior of programs on a computer. They are typically used to store configuration settings, API keys, and other sensitive information that should not be hardcoded directly into the application's so…

  - [How to use environment variables in Next.js](https://nextjs.org/docs/app/guides/environment-variables)

*No subtopics.*

## 29. Markdown and MDX

Markdown is a lightweight markup language used to format text. It allows you to write using plain text syntax and convert it to structurally valid HTML. It's commonly used for writing content on websites and blogs. MDX is a superset of markdown that lets you…

  - [How to use markdown and MDX in Next.js](https://nextjs.org/docs/app/guides/mdx)

*No subtopics.*

## 30. Preparing for Production

Before taking Next.js application to production, there are some optimizations and patterns you should consider implementing for the best user experience, performance, and security. Next.js provides a list of best practices when building your application and b…

  - [How to optimize your Next.js application for production](https://nextjs.org/docs/app/guides/production-checklist)

- **OpenTelemetry** `(layout)`
  - Observability is crucial for understanding and optimizing the behavior and performance of your Next.js app. With observability, developers can proactively address issues before th…
  - [How to set up instrumentation with OpenTelemetry](https://nextjs.org/docs/app/guides/open-telemetry)
  - [OpenTelemetry Docs](https://opentelemetry.io/docs/)
- **Static Assets** `(layout)`
  - Static content is any file that is stored in a server and is the same every time it is delivered to users. HTML files and images are examples of this kind of content. Next.js can…
  - [public Folder](https://nextjs.org/docs/app/api-reference/file-conventions/public-folder)
- **Third-Party Scripts** `(layout)`
  - Third-party scripts are code snippets from external sources that add functionality to your website, such as analytics, advertising, or social media widgets. Next.js allows you to…
  - [How to load and optimize scripts](https://nextjs.org/docs/app/guides/scripts)

## 31. How to set up a custom server in Next.js

Next.js includes its own server with `next start` by default. If you have an existing backend, you can still use it with Next.js (this is not a custom server). A custom Next.js server allows you to programmatically start a server for custom patterns. The majo…

  - [How to set up a custom server in Next.js](https://nextjs.org/docs/app/guides/custom-server)

*No subtopics.*

## 32. Deployment Options

Next.js can be deployed in multiple ways, including as a : * Node.js server, * Docker container, * static export, * adapted to run on different platforms.

  - [Deploying in Next.js](https://nextjs.org/docs/app/getting-started/deploying)

- **Node.js Server**
  - Next.js can be deployed to any provider that supports Node.js. You just have to build your application and start a Node.js server using simple commands. This server supports all N…
  - [Node.js Server](https://nextjs.org/docs/app/getting-started/deploying#nodejs-server)
- **Docker Container**
  - Next.js can be deployed to any provider that supports Docker containers. This includes container orchestrators like Kubernetes or a cloud provider that runs Docker. Docker deploym…
  - [Visit the Dedicated Docker Roadmap](https://roadmap.sh/docker)
  - [Deployment with Docker](https://nextjs.org/docs/app/getting-started/deploying#nodejs-server)
- **Static Export**
  - Next.js enables starting as a static site or Single-Page Application (SPA), then later optionally upgrading to use features that require a server. Since Next.js supports static ex…
  - [Static Export Deployment](https://nextjs.org/docs/app/getting-started/deploying#static-export)
- **Adapter**
  - Next.js can be adapted to run on different platforms to support their infrastructure capabilities, including AWS Amplify Hosting, Cloudflare, Deno Deploy, Netlify, and Vercel.
  - [Deployment with Adapters](https://nextjs.org/docs/app/getting-started/deploying#adapters)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Ways to Write CSS

- **Revalidation Errors**
  - When revalidation fails, it means the attempt to refresh the cached data encountered an issue, preventing the application from displaying the most up-to-date information. These er…
- **Tailwind CSS**
  - Next.js support Tailwind CSS to style your apps. Tailwind CSS is a utility-first CSS framework that provides a set of pre-defined CSS classes that you can use to style your HTML e…
- **Sass in Next.js**
  - Sass (Syntactically Awesome Style Sheets) is a CSS preprocessor that extends the capabilities of standard CSS. It allows you to use features like variables, nesting, mixins, and f…
- **CSS in JS**
  - It's possible to use any existing CSS-in-JS solution in your existing Next.js Apps and Pages. CSS-in-JS is a technique where CSS styles are written in JavaScript files instead of…

### Other side boxes

- **Lazy Loading**
  - Lazy loading in Next.js helps improve the initial loading performance of an application by decreasing the amount of JavaScript needed to render a route. It allows you to defer loa…
- **Analytics**
  - Next.js has built-in support for measuring and reporting performance metrics. You can either use the `useReportWebVitals` hook to manage reporting yourself, or alternatively, Verc…
- **instrumentation**
  - Instrumentation is the process of using code to integrate monitoring and logging tools into your application. This allows you to track the performance and behavior of your applica…
- **Third Party Libraries**
  - `@next/third-parties` is a library that provides a collection of components and utilities that improve the performance and developer experience of loading popular third-party libr…
- **Memory Usage**
  - As applications grow and become more feature rich, they can demand more resources when developing locally or creating production builds. Next.js provides several strategies and te…

### Testing Frameworks

- **Vitest**
  - Next.js allows you to use Vitest for unit testing. Vitest is a fast unit test framework powered by Vite. It offers a development experience similar to Vite, making it easy to set…
- **Jest**
  - Next.js allows you to use Jest for unit testing and snapshot testing. Jest is a JavaScript testing framework created by Facebook, designed for ensuring the correctness of JavaScri…
- **Playwright**
  - Next.js supports Playwright for End-to-End (E2E) testing. Playwright is a testing framework that lets you automate Chromium, Firefox, and WebKit with a single API. You can use it…
- **Cypress**
  - Next.js supports Cypress for End-to-End (E2E) and Component Testing. With Cypress, you can easily create tests for your modern web applications, debug them visually, and automatic…
