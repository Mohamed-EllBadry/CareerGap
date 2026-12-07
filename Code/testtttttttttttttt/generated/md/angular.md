# Angular Developer

**Track:** `angular`
**Type:** skill
**Source stats:** 158 content boxes, 30 content edges, 15 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to Angular

Angular is a popular open-source front-end web application framework developed by Google. It is written in TypeScript and allows developers to build dynamic, single-page web applications with ease. Angular provides a comprehensive set of features for creating…

  - [Angular](https://angular.dev/)
  - [Angular Documentation](https://angular.dev/overview)
  - [Angular Playground](https://angular.dev/playground)
  - [Angular API Reference](https://angular.dev/api)

- **Creating Components** `(layout)`
  - A component is the fundamental building block of a user interface that consists of an HTML template, a TypeScript class to handle logic, and CSS styles to define the appearance. T…
  - [Build your first Angular App](https://angular.dev/tutorials/first-app)
  - [Components](https://angular.dev/essentials/components)
  - [Angular CLI - ng generate components](https://angular.dev/guide/components)
- **Angular and History**
  - Angular is a TypeScript-based open-source front-end web framework developed and maintained by Google. It is used for building dynamic, single-page web applications (SPAs). Angular…
  - [What is Angular?](https://angular.dev/overview)
  - [Understanding Angular](https://angular.io/guide/understanding-angular-overview)
  - [Getting Started with Angular](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries/Angular_getting_started)
- **Metadata** `(layout)`
  - Metadata in Angular components refers to the configuration information that is used to define and configure the behavior of a component. It is specified using decorators, which ar…
  - [Component API](https://angular.dev/api/core/Component)
- **Angular Architecture**
  - Angular architecture describes the structure of an application through a collection of interconnected building blocks, including modules, components, services, and directives. Com…
  - [Angular Coding Style Guide](https://angular.dev/style-guide)
  - [The Ultimate Guide to Angular Architecture](https://angulardive.com/blog/the-ultimate-guide-to-angular-architecture-best-practices-for-efficient-coding-with-angular-framework/)
  - [Modern Architectures with Angular Part 1: Strategic design with Sheriff and Standalone Components](https://www.angulararchitects.io/en/blog/modern-architectures-with-angular-part-1-strategic-design-with-sheriff-and-standalone-components/)
  - +1 more
- **Template** `(layout)`
  - `template` metadata is a property defined within the `@Component` decorator that specifies the HTML template for the component. It allows you to define the structure and layout of…
  - [Template Syntax](https://angular.dev/guide/templates)
  - [Component Template API](https://angular.dev/api/core/Component#template)
- **Setting up a New Project**
  - The Angular CLI provides a command-line interface to initialize, develop, and scaffold Angular applications. By running the `ng new` command, the tool generates a workspace with a…
  - [Installation](https://angular.dev/installation)
  - [Setting up the local environment and workspace](https://angular.dev/tools/cli/setup-local)
  - [Build your first Angular app](https://angular.dev/tutorials/first-app)

## 2. Components

Components are the fundamental building blocks of an application that define how a specific part of the user interface looks and behaves. Each one consists of a TypeScript class that manages data and logic, an HTML template that defines the structure, and CSS…

  - [Anatomy of a Component](https://angular.dev/guide/components)
  - [Composing with Components in Angular](https://angular.dev/essentials/components)
  - [Standalone Components in Angular](https://www.youtube.com/watch?v=x5PZwb4XurU)

- **Interpolation** `(layout)`
  - Interpolation refers to embedding expressions into marked up text. By default, interpolation uses the double curly braces {{ and }} as delimiters. Angular replaces currentCustomer…
  - [Interpolation](https://angular.dev/guide/templates/interpolation)
- **Template statements** `(layout)`
  - Template statements are methods or properties that you can use in your HTML to respond to user events. With template statements, your application can engage users through actions…
  - [Template Statements](https://angular.dev/guide/templates/template-statements)
  - [Understanding Template Statements](https://angular.dev/guide/templates/template-statements#)

## 3. Component Communication

Component communication is the process of sharing data between different parts of an application's user interface. It involves passing information from a parent component to a child using input properties, or sending data from a child back to a parent through…

  - [Inputs](https://angular.dev/guide/components/inputs)
  - [Outputs](https://angular.dev/guide/components/outputs)
  - [Model Inputs](https://angular.dev/guide/signals/model)

- **Selector** `(layout)`
  - In Angular, the `selector` metadata is a crucial property defined within the `@Component` decorator that specifies how the component can be identified and used in HTML templates.…
  - [Component Selectors](https://angular.dev/guide/components/selectors)
  - [Component - API](https://angular.dev/api/core/Component#selector)
- **Styles** `(layout)`
  - This metadata allows developers to apply CSS styles directly to a component, enhancing its appearance and ensuring that styles are scoped to that particular component.
  - [Styling Components](https://angular.dev/guide/components/styling)
  - [Component Style - API](https://angular.dev/api/core/Component#styles)
- **Imports** `(layout)`
  - The `imports` property specifies the `standalone` component's template dependencies — those directives, components, and pipes that can be used within its template.
  - [Importing and Using Components](https://angular.dev/guide/components/importing)
  - [Component - API](https://angular.dev/api/core/Component#imports)
- **viewProviders** `(layout)`
  - viewProviders is a configuration property used within a component's decorator to define a set of injectable dependencies that are available only to that component and its child co…
  - [Using the viewProviders array](https://angular.dev/guide/di/hierarchical-dependency-injection#using-the-viewproviders-array)
  - [Component - API](https://angular.dev/api/core/Component#viewProviders)
- **Encapsulation** `(layout)`
  - Encapsulation determines how the styles defined in a component are applied to the rest of the application. It offers three distinct strategies: Emulated, which uses shadow-piercin…
  - [Style Scoping](https://angular.dev/guide/components/styling#style-scoping)
  - [Component Encapsulation](https://angular.dev/api/core/Component#encapsulation)
- **Change Detection** `(layout)`
  - Change detection is the mechanism that keeps the user interface in sync with the underlying application state. It automatically monitors the component's data and updates the Docum…
  - [Advanced Component Configuration](https://angular.dev/guide/components/advanced-configuration#changedetectionstrategy)
  - [Component - API](https://angular.dev/api/core/Component#changeDetection)
- **Parent-Child Interaction** `(layout)`
  - Parent-child interaction refers to the mechanism of data flow between a parent component and its nested child component. A parent component passes data down to a child using the `…
  - [Component Interaction](https://angular.io/guide/component-interaction)
  - [Medium - Parent-Child Communication](https://jaspritk.medium.com/parent-child-communication-in-angular-888373e0b69e)
- **ViewChild** `(layout)`
  - ViewChild is a decorator that allows a component to gain direct access to a child component, directive, or a DOM element within its own template. By using this tool, you can refer…
  - [View queries](https://angular.dev/guide/components/queries#view-queries)
  - [viewChild - signal](https://angular.dev/guide/signals/queries#viewchild)
  - [viewChildren - signal](https://angular.dev/guide/signals/queries#viewchildren)
  - +1 more
- **ContentChild** `(layout)`
  - ContentChild is a decorator used to access the first element or directive that matches a specific selector from the content projected into a component. It allows a parent componen…
  - [Content Queries - Signal](https://angular.dev/guide/signals/queries#content-queries)
  - [Content Queries](https://angular.dev/guide/components/queries#content-queries)
  - [contentChild - API](https://angular.dev/api/core/contentChild)
- **Lifecycle hooks** `(layout)`
  - A component instance has a lifecycle that starts when Angular instantiates the component class and renders the component view along with its child views. The lifecycle continues w…
  - [Component Lifecycle](https://angular.dev/guide/components/lifecycle)
  - [The Life Cycle Hooks of Angular](https://blog.logrocket.com/angular-lifecycle-hooks/)
  - [Angular Lifecycle Hooks — Everything you need to know](https://medium.com/@sinanozturk/angular-component-lifecycle-hooks-2f600c48dff3)
- **Dynamic Components** `(layout)`
  - In addition to using a component directly in a template, you can also dynamically render components. There are two main ways to dynamically render a component: in a template with…
  - [Programmatically Rendering Components](https://angular.dev/guide/components/programmatic-rendering)
  - [New Input Binding for NgComponentOutlet](https://medium.com/ngconf/new-input-binding-for-ngcomponentoutlet-cb18a86a739d)
  - [Render dynamic components in Angular using ViewContainerRef](https://dev.to/railsstudent/render-dynamic-components-in-angular-using-viewcontainerref-160h)
  - +1 more

## 4. Modules

Modules are containers that group related components, directives, pipes, and services together to define a cohesive block of functionality. They act as a central organizing mechanism that helps structure an application into distinct features, allowing for con…

  - [Importing and Using Components](https://angular.dev/guide/components/importing)
  - [Introduction to Modules](https://angular.dev/guide/ngmodules)

- **Module Architecture** `(layout)`
  - Angular's **module architecture** uses **NgModules** to organize applications into cohesive units. These modules group related components, directives, pipes, and services, promoti…
  - [Angular Architecture](https://dev.to/digitaldino/angular-architecture-39no)
  - [Mastering Modular Architecture in Angular - Medium](https://medium.com/@sehban.alam/mastering-modular-architecture-in-angular-4cc2632fc964)
- **Creating Modules** `(layout)`
  - Creating modules in Angular helps organize your application into manageable, cohesive units. Each module can encapsulate related components, directives, pipes, and services. Here'…
  - [NgModules](https://angular.dev/guide/ngmodules/overview)
- **Feature Modules** `(layout)`
  - Feature modules are `NgModules` for the purpose of organizing code. With feature modules, you can keep code related to a specific functionality or feature separate from other code…
  - [NgModules](https://angular.dev/guide/ngmodules/overview)
  - [Feature module with lazy loading in Angular 15](https://medium.com/@jaydeepvpatil225/feature-module-with-lazy-loading-in-angular-15-53bb8e15d193)
  - [Creating a Feature Module | Understanding Angular Modules](https://www.youtube.com/watch?v=VaPhaexVa1U)
- **Lazy Loading Modules** `(layout)`
  - By default, NgModules are eagerly loaded. This means that as soon as the application loads, so do all the NgModules, whether they are immediately necessary or not. For large appli…
  - [Lazy Loading](https://angular.dev/guide/ngmodules/lazy-loading)
  - [Angular Lazy Loading](https://www.bairesdev.com/blog/angular-lazy-loading/)
  - [Lazy Loading in Angular: Improving Performance and User Experience](https://www.youtube.com/watch?v=mjhi27YfV8Y)
- **Dependencies** `(layout)`
  - Dependencies are external pieces of code or services that a module needs to function correctly. When a module requires specific functionality provided by another part of the appli…
  - [Providing Dependencies in Modules](https://angular.dev/guide/ngmodules/providers)
  - [Providers in Angular](https://www.scaler.com/topics/angular/providers-in-angular/)
  - [Working with providers in Angular](https://sergeygultyayev.medium.com/working-with-providers-in-angular-eeb493151446)

## 5. Binding

Binding is a mechanism that creates a live connection between the application logic in a component and the user interface displayed in the DOM. It allows data to flow between the TypeScript code and the HTML template, ensuring that the view automatically upda…

  - [Binding](https://angular.dev/guide/templates/binding)

- **Data Binding** `(layout)`
  - In an Angular template, a binding creates a live connection between a part of the UI created from a template (a DOM element, directive, or component) and the model (the component…
  - [Understand Binding](https://angular.dev/guide/templates/binding)
  - [Data Binding in Angular](https://www.angularminds.com/blog/data-binding-in-angular)
- **Property binding** `(layout)`
  - Property binding helps you set values for properties of HTML elements or directives. To bind to an element's property, enclose it in square brackets `[]` which causes Angular to e…
  - [Property Binding](https://angular.dev/guide/templates/property-binding)
- **Attribute Binding** `(layout)`
  - Attribute binding in Angular helps you set values for attributes directly. With attribute binding, you can improve accessibility, style your application dynamically, and manage mu…
  - [Attribute Binding](https://angular.dev/guide/templates/attribute-binding)
  - [What is difference between binding to attribute and binding to property in Angular?](https://stackoverflow.com/questions/76967327/what-is-difference-between-binding-to-attribute-and-binding-to-property-in-angul)
- **Event Binding** `(layout)`
  - Event binding lets you listen for and respond to user actions such as keystrokes, mouse movements, clicks, and touches.
  - [Event Binding](https://angular.dev/guide/templates/event-binding)
  - [Event Handling in Angular](https://medium.com/@theriyasharma24/event-handling-in-angular-a5854a61b4a5)
- **Two-way Binding** `(layout)`
  - Two-way binding gives components in your application a way to share data. Use two-way binding to listen for events and update values simultaneously between parent and child compon…
  - [Two-way binding](https://angular.dev/guide/templates/two-way-binding)
  - [How to implement two-way data binding in Angular](https://www.angularminds.com/blog/how-to-implement-two-way-data-binding-in-angular)
- **Control Flow** `(layout)`
  - Control flow is a syntax mechanism that allows developers to define conditional logic and list rendering directly within HTML templates. It provides built-in directives like `@if`…
  - [Built-in Control Flow](https://angular.dev/guide/templates/control-flow)

## 6. Angular Templates

A Template is a form of HTML which tells Angular to go towards another component. To create many Angular features, special syntax within the templates is used.

  - [Template Syntax](https://angular.dev/guide/templates)

- **Structural Directives** `(layout)`
  - Structural directives are instructions used to modify the layout of the DOM by adding, removing, or manipulating elements. These directives are identified by an asterisk (\*) pref…
  - [Structural Directives](https://angular.dev/guide/directives/structural-directives)
  - [Structural Directives in Angular](https://medium.com/@eugeniyoz/structural-directives-in-angular-61fe522f3427)
  - [Angular Structural Directive Patterns: What they are and how to use them](https://www.freecodecamp.org/news/angular-structural-directive-patterns-what-they-are-and-how-to-use-them/)
- **Attribute Directives** `(layout)`
  - Attribute directives are classes that modify the appearance or behavior of an existing DOM element. They are applied to elements as attributes, allowing you to change styles, togg…
  - [Attribute Directives](https://angular.dev/guide/directives/attribute-directives)
  - [Angular Attribute Directive](https://www.scaler.com/topics/angular/angular-attribute-directive/)
- **Custom Directives** `(layout)`
  - Custom Directives are user-defined classes that allow you to extend the functionality of HTML elements by attaching custom behavior or transforming the appearance of the Document…
  - [Built-in directives](https://angular.dev/guide/directives#)
  - [@articleDirectives in Angular: A Beginner's Guide](https://medium.com/@drissi.dalanda8/demystifying-directives-in-angular-a-beginners-guide-fdb6e199b80a)
  - [Create a custom directive video for Beginners](https://www.youtube.com/watch?v=AoN56g6UAsE)

## 7. Template Syntax

In Angular, a _template_ is a chunk of HTML. Use special syntax within a template to build on many of Angular's features. Extend the HTML vocabulary of your applications with special Angular syntax in your templates. For example, Angular helps you get and set…

  - [Template Syntax](https://angular.dev/guide/templates)
  - [An Introduction to Angular Template Syntax](https://angularstart.com/modules/basic-angular-concepts/3/)
  - [Craft Dynamic Templates with Angular's Template Syntax](https://www.youtube.com/watch?v=uSnUTcf8adI)

- **@else** `(layout)`
  - While the `@if` block can be helpful in many situations, it's common to also show fallback UI when the condition is not met. When you need a fallback, similar to JavaScript's else…
  - [Angular Official Docs - @else block](https://angular.dev/guide/templates/control-flow#conditionally-display-content-with-if-else-if-and-else)
  - [Angular If Else Control Flow Blocks Explained](https://ultimatecourses.com/blog/angular-if-else-control-flow-blocks-explained)
- **@if** `(layout)`
  - The @if block conditionally displays its content when its condition expression is truthy. Content is added and removed from the DOM based on the evaluation of conditional expressi…
  - [@if](https://angular.dev/api/core/@if)
  - [Narrow Down signal value type within an if statement](https://egghead.io/lessons/angular-narrow-down-angular-s-signal-value-type-within-an-if-statement)
- **@else if** `(layout)`
  - With the new control flow syntax, you gain `@else if` conditional blocks, something that is not possible with `@ngIf`. This addition makes the control flow syntax close to what we…
  - [@if](https://angular.dev/api/core/@if)
  - [Angular @if: Complete Guide](https://blog.angular-university.io/angular-if/)
- **@for** `(layout)`
  - The `@for` block is a built-in control flow syntax used to render a list of items within a template. It allows you to iterate over collections by specifying a tracking expression…
  - [@for](https://angular.dev/api/core/@for)
- **@switch** `(layout)`
  - The `@switch` blocks displays content selected by one of the cases matching against the conditional expression. The value of the conditional expression is compared to the case exp…
  - [@switch](https://angular.dev/guide/templates/control-flow#switch-block---selection)
  - [Angular @switch: Complete Guide](https://blog.angular-university.io/angular-switch/)
- **@case** `(layout)`
  - The `@case` block is a control flow directive used within template expressions to match a specific value against an expression defined in a preceding `@switch` statement. When the…
  - [@switch](https://angular.dev/guide/templates/control-flow#switch-block---selection)
  - [Angular @switch: Complete Guide](https://blog.angular-university.io/angular-switch/)
- **@default** `(layout)`
  - The `@default` clause is used to render a template when none of the `@case` blocks matches the value of the `@switch` conditional. `@default` is optional and can be omitted.
  - [@switch](https://angular.dev/api/core/@switch#description)
  - [Angular @switch: Complete Guide](https://blog.angular-university.io/angular-switch/)
- **@let** `(layout)`
  - The `@let` declaration is a template syntax feature that allows you to define local variables directly within an Angular template. It enables you to assign values to a variable na…
  - [@let](https://angular.dev/api/core/@let)
  - [Angular's next feature let syntax](https://nhannguyendevjs.medium.com/angulars-next-feature-let-syntax-afba6354112b)
- **@defer** `(layout)`
  - The @defer block is a mechanism that allows you to delay the loading of specific parts of your template until a defined condition is met. It works by postponing the initialization…
  - [@defer](https://angular.dev/api/core/@defer)
  - [Angular Defer Complete Guide](https://blog.angular-university.io/angular-defer/)
  - [How to use Angular's defer block to improve performance](https://angular.love/en/how-to-use-angulars-defer-block-to-improve-performance)

## 8. Builtin pipes

Use pipes to transform strings, currency amounts, dates, and other data for display. Pipes are simple functions to use in template expressions to accept an input value and return a transformed value. Pipes are useful because you can use them throughout your a…

  - [Understanding Pipes](https://angular.dev/tutorials/learn-angular/22-pipes)
  - [BuiltIn Pipes - examples](https://codecraft.tv/courses/angular/pipes/built-in-pipes/)

- **Pipes Precedence** `(layout)`
  - Pipes precedence refers to the specific order in which multiple pipes are executed when chained together in a template expression. When you apply several pipes to a single data va…
  - [Pipe operator precedence](https://angular.dev/guide/templates/pipes#pipe-operator-precedence)
  - [What is the precedence between pipe and ternary operators?](https://iq.js.org/questions/angular/what-is-the-precedence-between-pipe-and-ternary-operators)
- **Change detection** `(layout)`
  - Change detection is the process through which Angular checks to see whether your application state has changed, and if any DOM needs to be updated. At a high level, Angular walks…
  - [Runtime Performance Optimization](https://angular.dev/best-practices/runtime-performance)
  - [ChangeDetectionStrategy](https://angular.dev/guide/components/advanced-configuration#changedetectionstrategy)
  - [4 Runtime Performance Optimizations ( Change detection )](https://www.youtube.com/watch?v=f8sA-i6gkGQ)
- **Common Pipes** `(layout)`
  - Common pipes are built-in transformation tools that allow you to format data directly within your templates for display. They handle tasks such as converting dates into readable s…
  - [Pipes](https://angular.dev/guide/pipes)
  - [Pipes in Angular](https://medium.com/@aqeelabbas3972/pipes-in-angular-6a871589299d)
- **Impure Pipes** `(layout)`
  - Pipes to transform strings, currency amounts, dates, and other data for display. Pipes are simple functions in template expressions to accept an input value and return a transform…
  - [Creating custom pipes](https://angular.dev/guide/templates/pipes#creating-custom-pipes)
  - [Create a custom pipe video for Beginners](https://www.youtube.com/watch?v=P2587FN4Y0w)

## 9. Directives

Directives are classes that allow you to extend the functionality of HTML elements by attaching custom behavior or transforming the appearance of the DOM. They act as markers that tell the framework to perform specific actions on an element, such as adding, r…

  - [Built-in directives](https://angular.dev/guide/directives/)
  - [BuiltIn Directives Types](https://thinkster.io/tutorials/angular-2-directives)

- **Configuration** `(layout)`
  - The configuration of routes in an Angular application involves defining route mappings in an array and providing these routes to the Angular router.
  - [Router Reference - Configuration](https://angular.dev/guide/routing/router-reference#configuration)
  - [Routing Overview](https://angular.dev/guide/routing)
- **Lazy loading** `(layout)`
  - Lazy loading is a technique in Angular that allows you to load JavaScript components asynchronously when a specific route is activated. It improves the application load time speed…
  - [Lazy-loading Feature Modules](https://angular.dev/guide/ngmodules/lazy-loading)
  - [Angular Tutorial - Lazy Loading](https://www.youtube.com/watch?v=JjIQq9lh-Bw)
- **Router Outlets** `(layout)`
  - A router outlet is a placeholder component that marks the specific area on a page where the Angular router displays the content associated with the current URL. It acts as a dynam…
  - [Router Reference - Router Outlet](https://angular.dev/guide/routing/router-reference#router-outlet)
  - [Router Outlet - API](https://angular.dev/api/router/RouterOutlet)

## 10. Routing

Routing is a mechanism that enables navigation between different views or components within a single-page application based on the URL. It maps specific web addresses to defined component states, allowing users to move through an application without triggerin…

  - [Angular Routing](https://angular.dev/guide/routing)
  - [Common Routing Tasks](https://angular.dev/guide/routing/common-router-tasks)

- **Router links** `(layout)`
  - In Angular, routerLink when applied to an element in a template, makes that element a link that initiates navigation to a route. Navigation opens one or more routed components in…
  - [Router Reference - Router links](https://angular.dev/guide/routing/router-reference#router-links)
  - [Router Link - API](https://angular.dev/api/router/RouterLink)
  - [Angular Router: Navigation Using RouterLink, Navigate, or NavigateByUrl](https://www.digitalocean.com/community/tutorials/angular-navigation-routerlink-navigate-navigatebyurl)
- **Router Events** `(layout)`
  - The Angular Router raises events when it navigates from one route to another route. It raises several events such as `NavigationStart`, `NavigationEnd`, `NavigationCancel`, `Navig…
  - [Router Reference - Router events](https://angular.dev/guide/routing/router-reference#router-events)
  - [Router Event - API](https://angular.dev/api/router/RouterEvent)
  - [Router events in Angular](https://medium.com/@gurunadhpukkalla/router-events-in-angular-3112a3968660)
- **Guards** `(layout)`
  - Guards are interfaces that tell the router whether it should allow a user to navigate to or away from a requested route. They function by executing a piece of logic that returns a…
  - [Preventing Unauthorized Access](https://angular.dev/guide/routing/common-router-tasks#preventing-unauthorized-access)
  - [Resolve](https://angular.dev/api/router/Resolve)

## 11. Services

Services let you define code or functionalities that are then accessible and reusable in many other components in the Angular project. It also helps you with the abstraction of logic and data that is hosted independently but can be shared across other compone…

  - [Creating an Injectable Service](https://angular.dev/guide/di/creating-injectable-service)
  - [Service for API Calls](https://www.knowledgehut.com/blog/web-development/make-api-calls-angular)

- **Reference vars** `(layout)`
  - Template reference variables help you use data from one part of a template in another part of the template. A template variable can refer to a DOM element within a template, compo…
  - [Reference Variables](https://angular.dev/guide/templates/reference-variables)
- **Input output** `(layout)`
  - `@Input()` and `@Output()` give a child component a way to communicate with its parent component. `@Input()` lets a parent component update data in the child component. Conversely…
  - [inputs](https://angular.dev/guide/components/inputs)
  - [outputs](https://angular.dev/guide/components/outputs)
- **Dependency Injection**
  - Dependency Injection is one of the fundamental concepts in Angular. DI is wired into the Angular framework and allows classes with Angular decorators, such as Components, Directiv…
  - [Understanding Dependency Injection](https://angular.dev/guide/di/dependency-injection)
  - [DI in Action](https://angular.dev/guide/di/di-in-action)

## 12. Forms

Forms are structures used to collect, validate, and manage user input within a web application. They provide a way for users to interact with data by filling out fields, selecting options, or uploading files. In this framework, they offer tools to track chang…

  - [Forms in Angular](https://angular.dev/guide/forms)
  - [Angular Forms Tutorial](https://www.youtube.com/watch?v=-bGgjgx3fGs)
  - [Building Forms in Angular Apps](https://www.youtube.com/watch?v=hAaoPOx_oIw)

- **Reactive Forms** `(layout)`
  - Reactive Forms provide a model-driven approach to handling form inputs whose values change over time. This system uses explicit, immutable data structures to manage the state of a…
  - [Reactive Forms - Angular](https://angular.dev/guide/forms/reactive-forms)
  - [How To Use Reactive Forms in Angular](https://www.digitalocean.com/community/tutorials/angular-reactive-forms-introduction)
  - [Reactive Form in Angular](https://www.youtube.com/watch?v=8k4ctDmVn7w)
- **Typed Forms** `(layout)`
  - Since Angular 14, reactive forms are strictly typed by default. You don't have to define extra custom types or add a ton of type annotations to your form declarations to benefit f…
  - [Typed Forms](https://angular.dev/guide/forms/typed-forms)
  - [Angular Strictly Typed Forms (Complete Guide)](https://blog.angular-university.io/angular-typed-forms/)
  - [Getting started with Typed Reactive Forms in Angular](https://www.youtube.com/watch?v=mT3UR0TdDnU)
  - +1 more
- **Template-driven Forms** `(layout)`
  - Template-driven forms use directives within the HTML template to manage form data and validation. They rely on the `ngModel` directive to create and bind a control to a data model…
  - [Building a Template-driven Form](https://angular.dev/guide/forms/template-driven-forms)
  - [Template-Driven Forms](https://codecraft.tv/courses/angular/forms/template-driven/)
  - [Template driven form](https://www.youtube.com/watch?v=whr14XxB8-M)
  - +1 more
- **Dynamic Forms** `(layout)`
  - Dynamic forms in Angular are a flexible way to create forms where the structure (such as form fields and validation rules) is generated at runtime, rather than being hardcoded. By…
  - [Dynamic Forms Documentation](https://angular.dev/guide/forms/dynamic-forms)
  - [Create a Dynamic Reactive Angular Form with JSON](https://www.youtube.com/watch?v=ByHw_RMjkKM)
- **Custom Validators** `(layout)`
  - Custom validators in Angular are functions that allow you to define your own validation logic for form controls. They are used when the built-in validators (like `required`, `minL…
  - [Defining custom validators](https://angular.dev/guide/forms/form-validation#defining-custom-validators)
  - [How to create custom validator in Angular 17](https://youtu.be/3TwmS0Gdg9I?si=1w4EX-HifJ70-CxT)
- **Control Value Accessor** `(layout)`
  - Defines an interface that acts as a bridge between the Angular forms API and a native element in the DOM. Implement this interface to create a custom form control directive that i…
  - [ControlValueAccessor](https://angular.dev/api/forms/ControlValueAccessor)
  - [Mastering Angular Control Value Accessor: A guide for Angular Developer](https://hackernoon.com/mastering-angular-control-value-accessor-a-guide-for-angular-developer)
  - [Angular Custom Form Controls](https://blog.angular-university.io/angular-custom-form-controls/)
- **Zoneless Applications** `(layout)`
  - Angular 18 introduced an experimental feature called zoneless change detection. This technology removes the need for `Zone.js`, a library that was previously used for change detec…
  - [Zoneless](https://angular.dev/guide/experimental/zoneless)
  - [Zoneless Change Detection Angular 18](https://blog.logrocket.com/zoneless-change-detection-angular-18/)
  - [From Zone JS to Zoneless Angular and back: How it all works](https://angularindepth.com/posts/1513/from-zone-js-to-zoneless-angular-and-back-how-it-all-works)
  - +1 more

## 13. HTTP Client

Most front-end applications need to communicate with a server over the HTTP protocol, to download or upload data and access other back-end services. Angular provides a client HTTP API for Angular applications, the `HttpClient` service class in `@angular/commo…

  - [HTTP Client](https://angular.dev/guide/http)
  - [Angular HTTP Client - Quickstart Guide](https://blog.angular-university.io/angular-http/)
  - [Using HTTP Client in modern Angular applications](https://www.thisdot.co/blog/using-httpclient-in-modern-angular-applications)

- **Setting Up the Client**
  - Before you can use `HttpClient` in your app, you must configure it using dependency injection. `HttpClient` is provided using the `provideHttpClient` helper function, which most a…
  - [Setting up HttpClient](https://angular.dev/guide/http/setup)
  - [Setting up HttpClient in Angular (NgModule)](https://www.youtube.com/watch?v=hBFtim1vO3M)
- **Making Requests** `(layout)`
  - `HttpClient` has methods corresponding to the different HTTP verbs used to make requests, both to load data and to apply mutations on the server. Each method returns an RxJS `Obse…
  - [Making Requests](https://angular.dev/guide/http/making-requests)
  - [How to make HTTP request in Angular 18](https://www.youtube.com/watch?v=3vQpYKlHmS0)
- **Writing Interceptors** `(layout)`
  - Interceptors are middleware that allows common patterns around retrying, caching, logging, and authentication to be abstracted away from individual requests.
  - [Interceptors](https://angular.dev/guide/http/interceptors)
  - [Angular Interceptor](https://www.scaler.com/topics/angular/angular-interceptor/)
  - [Interceptors in Angular](https://www.youtube.com/watch?v=w1_AmHv2LmA)

## 14. RxJS Basics

RxJS is a library for reactive programming that uses Observables to make it easier to compose asynchronous or callback-based code. It provides a vast collection of operators that allow developers to transform, filter, and combine streams of data over time. By…

  - [Learn RxJS](https://www.learnrxjs.io/)
  - [RxJs and Observables for Beginners: A Beginner Friendly Introduction](https://blog.angular-university.io/functional-reactive-programming-for-angular-2-developers-rxjs-and-observables/)
  - [Beginner's RxJS Tutorial: Dive Deep with RxJS Crash Course!](https://www.youtube.com/watch?v=yJdh1_FbtjU)

- **Observable Pattern**
  - The observable pattern is a software design pattern where an object, known as the subject, maintains a list of dependents called observers and notifies them automatically of any s…
  - [Angular and Observable](https://medium.com/fuzzycloud/angular-and-observable-4bf890b2a282)
- **Observable Lifecycle** `(layout)`
  - An Observable lifecycle defines the stages a stream goes through from its initial creation to its eventual termination. It begins when an observer subscribes to the stream, trigge…
  - [Understanding Observable LifeCycle](https://medium.com/analytics-vidhya/understanding-rxjs-observables-ad5b34d9607f)

## 15. Signals

Angular Signals is a system that granularly tracks how and where your state is used throughout an application, allowing the framework to optimize rendering updates.

  - [Signals](https://angular.dev/guide/signals)
  - [Angular Signals Complete Guide](https://blog.angular-university.io/angular-signals/)
  - [Signals Unleashed: The Full Guide](https://www.youtube.com/watch?v=6W6gycuhiN0&t=169s)

- **RxJS vs Promises** `(layout)`
  - RxJS Observables and JavaScript Promises are both patterns used to handle asynchronous operations, but they differ significantly in their capabilities and execution models. A Prom…
  - [Why RxJS? RxJS vs Promises](https://javascript.plainenglish.io/why-rxjs-rxjs-vs-promises-b28962771d68)
- **RxJS Operators** `(layout)`
  - RxJS operators are crucial functions that enable the declarative composition of complex asynchronous code. There are two primary types: **Pipeable Operators**, such as `filter()`…
  - [List of Creation Operators](https://www.learnrxjs.io/learn-rxjs/operators/creation)
  - [Full RxJS Operators Documentation](https://www.learnrxjs.io/learn-rxjs/operators/)
- **RxJS Interop** `(layout)`
  - Angular's `@angular/core/rxjs-interop` package provides useful utilities to integrate Angular Signals with RxJS Observables. Use a `toSignal` function to create a signal that trac…
  - [RxJS Interop](https://angular.dev/guide/signals/rxjs-interop)
  - [Angular Signals RxJS Interop from a Practical example](https://angular.love/en/angular-signals-rxjs-interop-from-a-practical-example)
  - [Angular Signals RxJs Interoperability: toObservable() (Guess the Behavior)](https://www.youtube.com/watch?v=cam39UyVbpI)
- **Filtering** `(layout)`
  - RxJS provides a variety of filtering operators that you can use to filter and transform the data in a stream. You can use these operators in combination with other RxJS operators…
  - [RxJS Operators](https://www.learnrxjs.io/learn-rxjs/operators)
  - [Understanding RxJS Operators](https://medium.com/@madhavi792002/understanding-rxjs-operators-a-friendly-guide-to-reactive-programming-part-1-305dbc0c6e72)
- **Inputs as Signals** `(layout)`
  - Signal inputs allow values to be bound from parent components. Those values are exposed using a Signal and can change during the lifecycle of your component. Angular supports two…
  - [Inputs as Signals](https://angular.dev/guide/signals/inputs)
  - [Angular Signal Inputs: Complete Guide to input()](https://blog.angular-university.io/angular-signal-inputs/)
  - [Angular's New Signal Inputs](https://www.youtube.com/watch?v=yjCeaiWXC0U)
- **Rate Limiting Operators** `(layout)`
  - Rate limiting operators control the frequency of event emissions within an observable stream by managing how often values are passed through. These operators allow developers to h…
  - [throttleTime](https://www.learnrxjs.io/learn-rxjs/operators/filtering/throttletime)
  - [auditTime](https://www.learnrxjs.io/learn-rxjs/operators/filtering/audittime)
  - [Blogs and Tutorials on RxJS](https://blog.angular-university.io/functional-reactive-programming-for-angular-2-developers-rxjs-and-observables/)
- **Queries as Signals** `(layout)`
  - A component or directive can define queries that find child elements and read values from their injectors. Developers most commonly use queries to retrieve references to component…
  - [Queries as Signals](https://angular.dev/guide/signals/queries)
  - [Querying made easy: exploring Angular's query signals](https://netbasal.com/querying-made-easy-exploring-angulars-query-signals-ca850b5db892)
  - [Angular Signal Queries with the viewChild() and contentChild() functions](https://www.youtube.com/watch?v=b35ts9OinBc)
- **Transformation Operators** `(layout)`
  - Transformation operators are functions that take the data emitted by an observable, change its form or content, and then output the modified values to the next part of the stream.…
  - [The RxJS Library](https://v17.angular.io/guide/rx-library)
  - [Merge](https://www.learnrxjs.io/learn-rxjs/operators/combination/merge)
  - [Concat](https://www.learnrxjs.io/learn-rxjs/operators/combination/concat)
  - +1 more
- **Model Inputs** `(layout)`
  - Model inputs are a special type of input that enable a component to propagate new values back to another component. Use model inputs in components that exist to modify a value bas…
  - [Model Inputs](https://angular.dev/guide/signals/model)
  - [Angular Model Inputs: Two-way binding inputs with signals](https://www.codemotion.com/magazine/frontend/angular-model-inputs-two-way-binding-inputs-with-signals/)
  - [Model Inputs: Reactive two-way binding](https://dev.to/this-is-angular/model-inputs-reactive-two-way-binding-2538)
  - +1 more
- **Combination** `(layout)`
  - RxJS combination operators merge multiple observables into a single one using various strategies. Key operators include: `Merge` (emits items from all sources as they arrive), `Co…
  - [The RxJS Library](https://v17.angular.io/guide/rx-library)
  - [Merge](https://www.learnrxjs.io/learn-rxjs/operators/combination/merge)
  - [Concat](https://www.learnrxjs.io/learn-rxjs/operators/combination/concat)
  - +1 more

## 16. State Management

Application state management is the process of maintaining knowledge of an application's inputs across multiple related data flows that form a complete business transaction -- or a session -- to understand the condition of the app at any given moment. In comp…

  - [What is State Management?](https://www.techtarget.com/searchapparchitecture/definition/state-management)
  - [Angular state management made simple with NgRx](https://blog.logrocket.com/angular-state-management-made-simple-with-ngrx/)
  - [Angular State Management with NgRx](https://www.syncfusion.com/blogs/post/angular-state-management-with-ngrx.aspx)
  - [State Management and the Facade pattern in Angular](https://thefullstack.engineer/full-stack-development-series-part-10-state-management-and-the-facade-pattern-in-angular)

- **Ngxs** `(layout)`
  - Ngxs is a state management pattern for the Angular framework. It acts as a single source of truth for our application. Ngxs is very simple and easily implementable. It reduce lots…
  - [What is NGXS?](https://www.ngxs.io/)
  - [Details about NGXS](https://medium.com/@knoldus/introduction-to-ngxs-state-management-pattern-library-for-angular-ec76f681ceba)
  - [Practice of NGXS](https://www.youtube.com/watch?v=SGj11j4hxmg)
- **NgRx** `(layout)`
  - NgRx is a framework for building reactive applications in Angular. NgRx simplifies managing application state by enforcing unidirectional data flow and providing tools like NgRx S…
  - [What is NGRX?](https://ngrx.io/docs)
  - [Angular NgRx Store and Effects Crash Course](https://blog.angular-university.io/angular-ngrx-store-and-effects-crash-course/)
  - [Angular State Management with NgRx](https://www.youtube.com/watch?v=a3_GW3RBqn0)
  - +1 more

## 17. Zones

Zone.js is a signaling mechanism that Angular uses to detect when an application state might have changed. It captures asynchronous operations like setTimeout, network requests, and event listeners. Angular schedules change detection based on signals from Zon…

  - [Resolving Zone Pollution](https://angular.dev/best-practices/zone-pollution)
  - [Angular without ZoneJS (Zoneless)](https://angular.dev/guide/experimental/zoneless)
  - [NgZone - API](https://angular.dev/api/core/NgZone)
  - [WTF is "Zone.js" and is it making your app slow?](https://www.youtube.com/watch?v=lmrf_gPIOZU)

- **Language Service** `(layout)`
  - The Angular Language Service provides code editors with a way to get completions, errors, hints, and navigation inside Angular templates (external and in-line). Anytime you open a…
  - [Language Service Docs](https://angular.dev/tools/language-service)
  - [VS Code NG Language Service](https://github.com/angular/vscode-ng-language-service)

## 18. Developer Tools

Angular offers a suite of powerful developer tools designed to streamline and enhance the development process. These include the Angular CLI for efficient project setup and management, the Angular DevTools extension for advanced debugging and profiling, and t…

  - [Angular Devtools](https://angular.dev/tools/devtools)
  - [Angular CLI](https://angular.dev/tools/cli)
  - [Language Service Docs](https://angular.dev/tools/language-service)
  - [VS Code NG Language Service](https://github.com/angular/vscode-ng-language-service)

- **Angular CLI** `(layout)`
  - The Angular CLI is a command-line interface tool that you use to initialize, develop, scaffold, and maintain Angular applications directly from a command shell. we can install ang…
  - [CLI Reference](https://angular.dev/cli)
  - [The Angular CLI](https://angular.dev/tools/cli)
  - [Angular CLI - Setup](https://www.youtube.com/watch?v=mZnzX3J5XKI)
- **DevTools**
  - Angular DevTools is a browser extension that provides debugging and profiling capabilities for Angular applications. You can view component trees and change detection cycles.
  - [Angular Devtools](https://angular.dev/tools/devtools)
  - [Chrome Web Store](https://chromewebstore.google.com/detail/angular-devtools/ienfalfjdbdpebioblfackkekamfmbnh)
  - [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/angular-devtools/)
  - +1 more
- **Local Setup** `(layout)`
  - To install Angular CLI on your local system, you need to install `Node.js`. Angular requires an active LTS or maintenance LTS version of Node. Angular CLI uses Node and its associ…
  - [Local set-up](https://angular.dev/tools/cli/setup-local)
  - [Version Compatibility Guide](https://angular.dev/reference/versions)
  - [How To Install Angular CLI In Windows 10 | In Under 2 Minutes!](https://www.youtube.com/watch?v=vjgACKkPENg)
  - +1 more
- **Library** `(layout)`
  - Use the Angular CLI and the npm package manager to build and publish your library as an npm package.
  - [Libraries](https://angular.dev/tools/libraries/creating-libraries)
  - [Angular CLI](https://angular.dev/tools/cli)
- **Deployment** `(layout)`
  - The Angular CLI command `ng deploy` executes the deploy CLI builder associated with your project. A number of third-party builders implement deployment capabilities to different p…
  - [Deployment](https://angular.dev/tools/cli/deployment)
  - [Firebase Hosting](https://firebase.google.com/docs/hosting)
  - [Vercel: Angular Solutions](https://vercel.com/solutions/angular)
  - +1 more
- **End-to-End Testing** `(layout)`
  - End-to-end or (E2E) testing is a form of testing used to assert your entire application works as expected from start to finish or "end-to-end". E2E testing differs from unit testi…
  - [End to End Testing](https://angular.dev/tools/cli/end-to-end)
  - [Your First Test with Cypress](https://docs.cypress.io/guides/end-to-end-testing/writing-your-first-end-to-end-test)
  - [Writing Tests: Introduction](https://nightwatchjs.org/guide/writing-tests/introduction.html)
  - +1 more
- **Using Libraries** `(layout)`
  - Libraries are collections of pre-written code, functions, or modules that developers integrate into their projects to perform specific tasks without having to build the functional…
  - [Using Libraries](https://angular.dev/tools/libraries/using-libraries)
  - [npm](https://www.npmjs.com/)
- **Schematics** `(layout)`
  - A schematic is a template-based code generator that supports complex logic. It is a set of instructions for transforming a software project by generating or modifying code.
  - [Generating Code using Schematics](https://angular.dev/tools/cli/schematics)
  - [Angular Blog](https://blog.angular.io/schematics-an-introduction-dc1dfbc2a2b2?gi=ad9571373944)
- **Creating Libraries** `(layout)`
  - If you have developed features that are suitable for reuse, you can create your own libraries. These libraries can be used locally in your workspace, or you can publish them as np…
  - [Creating Libraries](https://angular.dev/tools/libraries/creating-libraries)
  - [File Structure: Library project files](https://angular.dev/reference/configs/file-structure#library-project-files)
  - [NG Packagr](https://github.com/ng-packagr/ng-packagr)

## 19. SSR in Angular

A normal Angular application executes in the browser, rendering pages in the DOM in response to user actions. Angular Universal executes on the server, generating static application pages that later get bootstrapped on the client. This means that the applicat…

  - [Server-side Rendering](https://angular.dev/guide/ssr)
  - [Rendering on the Web](https://web.dev/rendering-on-the-web/)

*No subtopics.*

## 20. Angular SSG

SSG (Static Site Generator) helps in building the HTML full website during the process of building and serving that HTML page. This method helps to generate the HTML website on the client side before it's served on the server side. Therefore, whenever a user…

  - [Angular Air with Alyssa Nicoll - SSR, SSG, ISR, & SOS](https://www.youtube.com/watch?v=b0pUU7RJbBQ)
  - [Prerendering (SSG)](https://angular.dev/guide/prerendering)
  - [Angular 16 Pre Rendering Static Pages - Static Site Generation SSG](https://www.youtube.com/watch?v=vmOWJvm3apA)

- **AnalogJS**
  - AnalogJS is a full-stack meta-framework powered by Vite and Nitro for Angular. Analog supports both Server-Side Rendering (SSR) and Static Site Generation (SSG). Analog uses file-…
  - [AnalogJS](https://analogjs.org/)
  - [AnalogJS Documentation](https://analogjs.org/docs)
  - [analogjs/analog](https://github.com/analogjs/analog)
  - +1 more

## 21. Security

This topic describes Angular's built-in protections against common web-application vulnerabilities and attacks such as cross-site scripting attacks. It doesn't cover application-level security, such as authentication and authorization.

  - [Security](https://angular.dev/best-practices/security)
  - [Open Web Application Security Project (OWASP)](https://owasp.org/)

- **Build Environments** `(layout)`
  - You can define different named build configurations for your project, such as `development` and `production`, with different defaults. Each named configuration can have defaults f…
  - [Build Environments](https://angular.dev/tools/cli/environments#using-environment-specific-variables-in-your-app)
  - [Building an Angular application in various environments using Angular CLI and server](https://medium.com/yavar/building-an-angular-application-in-various-environments-using-angular-cli-and-server-18f94067154b)
- **HTTP Vulnerabilities** `(layout)`
  - Angular has built-in support to help prevent two common HTTP vulnerabilities, cross-site request forgery (CSRF or XSRF) and cross-site script inclusion (XSSI). Both of these must…
  - [Angular Security](https://angular.dev/best-practices/security)
  - [Angular | HackTricks](https://book.hacktricks.xyz/network-services-pentesting/pentesting-web/angular)
- **Sanitization** `(layout)`
  - Sanitization is the process of inspecting and cleaning untrusted data to prevent malicious code from being executed in a web browser. It ensures that values injected into the DOM…
  - [Sanitization and Security Contexts](https://angular.dev/best-practices/security#sanitization-and-security-contexts)
- **Cross-site Request Forgery** `(layout)`
  - Cross-site Request Forgery is a security vulnerability that tricks a user's web browser into performing unwanted actions on a different website where the user is currently authent…
  - [Cross Site Request Forgery](https://angular.dev/best-practices/security#cross-site-request-forgery)
  - [HttpClientXsrfModule](https://angular.dev/api/common/http/HttpClientXsrfModule)
  - [Prevent Cross-Site Request Forgery (XSRF/CSRF) Attack](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery?view=aspnetcore-9.0)
  - +1 more
- **Trusting Safe Values** `(layout)`
  - Sometimes applications genuinely need to include executable code, display an `<iframe>` from some URL, or construct potentially dangerous URLs. To prevent automatic sanitization i…
  - [Trusting Safe Values](https://angular.dev/best-practices/security#trusting-safe-values)
- **HttpClient CSRF** `(layout)`
  - HttpClient CSRF protection is a built-in mechanism that helps prevent Cross-Site Request Forgery attacks by validating requests against a security token. When this feature is enab…
  - [Angular Security](https://angular.dev/best-practices/security#httpclient-xsrf-csrf-security)
  - [How can you protect Angular Web app from cross site request forgery?](https://www.linkedin.com/advice/3/how-can-you-protect-angular-web-app-from-cross-site-pyqwc)
  - [Cross Site Request Forgery: XSRF protection in Angular](https://borstch.com/blog/development/cross-site-request-forgery-xsrf-protection-in-angular)
- **Enforce Trusted Types** `(layout)`
  - It is recommended that you use Trusted Types as a way to help secure your applications from cross-site scripting attacks. Trusted Types is a web platform feature that can help you…
  - [Enforcing Trusted Types](https://angular.dev/best-practices/security#enforcing-trusted-types)
  - [W3C - Trusted Types](https://w3c.github.io/trusted-types/dist/spec/)
  - [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)
  - +1 more
- **XSRF Protection** `(layout)`
  - Cross-Site Request Forgery (XSRF or CSRF) protection is a critical security measure designed to prevent a type of malicious exploit where an attacker tricks a web browser into sen…
  - [Prevent Cross-Site Request Forgery (XSRF/CSRF) Attack](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery?view=aspnetcore-9.0)
  - [Configure the CSRF Protection With Spring Security 6 and Angular](https://www.youtube.com/watch?v=tgjLsEmxcuY)
  - [Angular Security - CSRF prevention using Double Submit Cookie](https://www.youtube.com/watch?v=lZfF4MOTeNM)
- **Cross-site Script Inclusion** `(layout)`
  - Cross-site script inclusion, also known as JSON vulnerability, can allow an attacker's website to read data from a JSON API. The attack works on older browsers by overriding built…
  - [Cross Site Script Inclusion](https://angular.dev/best-practices/security#cross-site-script-inclusion-xssi)
  - [XSSI Cross Site Script Inclusion](https://book.hacktricks.xyz/pentesting-web/xssi-cross-site-script-inclusion)
  - [Testing for Cross Site Script Inclusion](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/11-Client_Side_Testing/13-Testing_for_Cross_Site_Script_Inclusion)

## 22. Accessibility

The web is used by a wide variety of people, including those who have visual or motor impairments. A variety of assistive technologies are available that make it much easier for these groups to interact with web-based software applications. Also, designing an…

  - [Accessibility](https://angular.dev/best-practices/a11y)
  - [Learn Accessibility](https://web.dev/learn/accessibility/)
  - [Angular a11y: 11 tips on how to make your apps more accessible](https://angularindepth.com/posts/1152/angular-a11y-11-tips-on-how-to-make-your-apps-more-accessible)

- **Attributes**
  - Building accessible web experience often involves setting Accessible Rich Internet Applications (ARIA) attributes to provide semantic meaning where it might otherwise be missing.…
  - [Accessibility Attributes](https://angular.dev/best-practices/a11y#accessibility-attributes)
  - [ARIA HTML](https://web.dev/learn/accessibility/aria-html/)
  - [Comprehensive accessibility strategies for Angular apps leveraging aria-label for dynamic content](https://yasikahivin.medium.com/comprehensive-accessibility-strategies-for-angular-apps-leveraging-aria-label-for-dynamic-content-fdf114834317)
- **UI Components**
  - The Angular Material library, which is maintained by the Angular team, is a suite of reusable UI components that aims to be fully accessible. The Component Development Kit (CDK) i…
  - [UI Components](https://angular.dev/best-practices/a11y#angular-ui-components)
  - [Angular a11y overview](https://material.angular.io/cdk/a11y/overview)
- **Containers**
  - Some Angular Material UI components cannot take children, such as an input, so you need to use container elements to customize the UI component.
  - [Using Containers for Native Elements](https://angular.dev/best-practices/a11y#using-containers-for-native-elements)
- **Routing**
  - Tracking and controlling focus in a UI is an important consideration in designing for accessibility. When using Angular routing, you should decide where page focus goes upon navig…
  - [a11y routing](https://angular.dev/best-practices/a11y#routing)
  - [Accessibility - Focus](https://web.dev/learn/accessibility/focus/)
  - [Router events in Angular](https://medium.com/@gurunadhpukkalla/router-events-in-angular-3112a3968660)
- **Link Identification**
  - CSS classes applied to active `RouterLink` elements, such as `RouterLinkActive`, provide a visual cue to identify the active link. Unfortunately, a visual cue doesn't help blind o…
  - [Accessibility - Active links identification](https://angular.dev/best-practices/a11y#active-links-identification)
  - [ARIA Current](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Attributes/aria-current)

## 23. Performance

Angular’s performance is enhanced through key strategies such as Deferable Views for improved initial load times, Image Optimization techniques to reduce loading overhead, and mitigation of Zone Pollution to streamline change detection. Additionally, addressi…

  - [Performance Overview](https://angular.dev/best-practices/runtime-performance)
  - [The Complete Angular Performance Guide](https://danielk.tech/home/complete-angular-performance-guide)
  - [From Good to Great: Optimizing Angular Performance](https://www.youtube.com/watch?v=tMxrY7IL-Ac)

- **Deferrable Views** `(layout)`
  - Deferrable views can be used in component template to defer the loading of select dependencies within that template. Those dependencies include components, directives, and pipes,…
  - [Deferrable Views](https://angular.dev/guide/defer)
  - [Unlocking Performance with Deferrable views](https://medium.com/@kashif_khan/exploring-angular-17-unlocking-performance-with-deferrable-views-580b1977f430)
  - [Learn how to unit test deferrable views](https://angular.love/en/learn-how-to-unit-test-the-deferrable-views)
  - +1 more
- **Image Optimization** `(layout)`
  - Angular's `NgOptimizedImage` directive makes it easy to follow performance best practices when loading images. You enable it by importing `NgOptimizedImage` and replacing the `src…
  - [Image Optimization](https://angular.dev/guide/image-optimization)
  - [Automatic Adjustments in Angular's optimized images](https://medium.com/ngconf/automatic-adjustments-in-angulars-optimized-images-0034335e0374)
  - [Boost your application's performance with NgOptimizedImage](https://angular.love/en/boost-your-applications-performance-with-ngoptimizedimage)
- **Zone Pollution** `(layout)`
  - `Zone.js` is a signaling mechanism that Angular uses to detect when an application state might have changed. In some cases, scheduled tasks or microtasks don’t make any changes in…
  - [Zone Pollution](https://angular.dev/best-practices/zone-pollution)
  - [Angular DevTools](https://angular.dev/tools/devtools)
  - [NgZone in Angular - Improve Performance by Running Code Outside Angular](https://www.youtube.com/watch?v=7duYY9IFIuw)
  - +1 more
- **Slow Computations** `(layout)`
  - On every change detection cycle, Angular synchronously evaluates all template expressions in components based on their detection strategy and executes the `ngDoCheck`, `ngAfterCon…
  - [Slow Computations](https://angular.dev/best-practices/slow-computations)
  - [Angular Performance Optimization](https://davembush.medium.com/angular-performance-optimization-5ec630d2b8f1)
- **Hydration** `(layout)`
  - Hydration is the process that restores the server-side rendered application on the client. This includes things like reusing the server rendered DOM structures, persisting the app…
  - [Hydration](https://angular.dev/guide/hydration)
  - [provideClientHydration](https://angular.dev/api/platform-browser/provideClientHydration)
  - [Angular Hydration](https://www.bacancytechnology.com/blog/angular-hydration)
  - +1 more

## 24. Testing

Testing involves the systematic process of executing code to verify that individual units, components, and complete user flows function as expected. It includes writing automated scripts to validate logic, simulate user interactions, and ensure that changes d…

  - [Testing Angular Apps](https://angular.dev/guide/testing)
  - [Jasmine Docs](https://jasmine.github.io/)
  - [Karma Docs](https://karma-runner.github.io/latest/index.html)
  - [Testing Angular - A Guide to Robust Angular Applications](https://testing-angular.com/)

- **Testing pipes** `(layout)`
  - An Angular Pipe is a special function that is called from a Component template. Its purpose is to transform a value: You pass a value to the Pipe, the Pipe computes a new value an…
  - [Testing Pipes](https://angular.dev/guide/testing/pipes)
  - [Testing Pipes Examples](https://testing-angular.com/testing-pipes/)
- **Testing Requests** `(layout)`
  - As for any external dependency, you must mock the HTTP backend so your tests can simulate interaction with a remote server. The `@angular/common/http/testing` library provides too…
  - [Testing Requests](https://angular.dev/guide/http/testing)
  - [Import Http Client Testing Module and make Test call with the HttpClient](https://www.youtube.com/watch?v=Sgy_RRXC9As)
  - [HTTP | Angular Unit Testing Made Easy: Comprehensive Guide to HTTP Testing](https://www.youtube.com/watch?v=7rlwryYhGzs)
- **Testing directives** `(layout)`
  - Directives are classes that add new behavior or modify the existing behavior to the elements in the template. Basically directives are used to manipulate the DOM, for example addi…
  - [Attribute Directives](https://angular.dev/guide/testing/attribute-directives)
  - [Testing Directives](https://testing-angular.com/testing-directives/)
- **Testing services with dependencies** `(layout)`
  - When you add a dependency to your service, you must also include it in your tests. For isolated tests, pass an instance of the injectable dependency class into the service’s const…
  - [Testing Services](https://angular.dev/guide/testing/services)
  - [Testing-Angular.com](https://testing-angular.com/testing-services/)
  - [Testing the Service which has another service injected through Dependency Injection](https://www.youtube.com/watch?v=ACb8wqwgOV4)
  - +2 more
- **Testing component bindings** `(layout)`
  - Angular processes all data bindings once for each JavaScript event cycle, from the root of the application component tree through all child components. Data binding plays an impor…
  - [Component](https://angular.dev/guide/components)
  - [Basics of Testing Components](https://angular.io/guide/testing-components-basics)
  - [Component Testing Scenarios • Angular](https://angular.dev/guide/testing/components-scenarios)
- **Debugging Tests** `(layout)`
  - If your tests aren't working as you expect them to, you can inspect and debug them in the browser. Be sure to set breakpoints to track your application's execution.
  - [Debugging Tests](https://angular.dev/guide/testing/debugging)
  - [Devtools](https://angular.dev/tools/devtools)
  - [Debug Like a Pro: Essential Breakpoint Techniques in Angular](https://www.youtube.com/watch?v=Be9Q1cchurQ)
  - +1 more
- **Testing component templates** `(layout)`
  - With a component template , you can save and reuse component processes and properties and create components from them; template-based components inherit the template's properties…
  - [Component Testing Scenarios](https://angular.dev/guide/testing/components-scenarios)
- **Code Coverage** `(layout)`
  - The Angular CLI can run unit tests and create code coverage reports. Code coverage reports show you any parts of your code base that might not be properly tested by your unit test…
  - [Code Coverage](https://angular.dev/guide/testing/code-coverage)
  - [Measuring Code Coverage](https://testing-angular.com/measuring-code-coverage/)

## 25. Internationalization

Internationalization, sometimes referenced as i18n, is the process of designing and preparing your project for use in different locales around the world. Localization is the process of building versions of your project for different locales.

  - [Internationalization](https://angular.dev/guide/i18n)
  - [Transloco](https://github.com/jsverse/transloco)
  - [Ngx Translate](https://github.com/ngx-translate/core)
  - [Angular i18n](https://lokalise.com/blog/angular-i18n/)

- **Localize Package** `(layout)`
  - To take advantage of the localization features of Angular, use the Angular CLI to add the `@angular/localize` package to your project. If `@angular/localize` is not installed and…
  - [Add the localize package](https://angular.dev/guide/i18n/add-package)
  - [Learn to Internationalize Your Angular Apps with @angular/localize](https://www.youtube.com/watch?v=5h7HPY1OMfU)
  - [Multi-Language Support in Angular: A Guide to Localization and Internationalization](https://www.youtube.com/watch?v=ouI21AyJ9tE)
- **Locales by ID** `(layout)`
  - Angular uses the Unicode locale identifier (Unicode locale ID) to find the correct locale data for internationalization of text strings. A locale ID specifies the language, countr…
  - [Refer to Locales by ID](https://angular.dev/guide/i18n/locale-id)
  - [Angular locales](https://github.com/angular/angular/tree/main/packages/common/locales)
  - [Codes arranged alphabetically by alpha-3/ISO 639-2 Code](https://www.loc.gov/standards/iso639-2/php/code_list.php)
  - +1 more
- **Translation Files** `(layout)`
  - After you prepare a component for translation, use the `extract-i18n` Angular CLI command to extract the marked text in the component into a source language file. The marked text…
  - [Translation Files](https://angular.dev/guide/i18n/translation-files)
  - [Extract i18n](https://angular.dev/cli/extract-i18n)
  - [Angular i18n: internationalization & localization with examples](https://lokalise.com/blog/angular-i18n/)
- **Multiple Locales**
  - Multiple locales represent the configuration and management of various language and regional settings within an application to support a global user base. This approach involves d…
  - [Deploy Multiple Locales](https://angular.dev/guide/i18n/deploy)
  - [How Make Multi-Language Angular Websites - Full Guidance On Angular Localization](https://www.youtube.com/watch?v=vSwYuyH4kMA)
- **Transitions & Triggers** `(layout)`
  - In Angular, transition states can be defined explicitly through the `state()` function, or using the predefined `*` wildcard and `void` states. An asterisk `*` or wildcard matches…
  - [Transition and Triggers](https://angular.dev/guide/legacy-animations/transition-and-triggers)
  - [Angular Animations: Learn the basics](https://www.youtube.com/watch?v=CGBcIz1tYec)
  - [How to use trigger function in Angular Animations](https://www.youtube.com/watch?v=3_B4OV5M_Ag)
- **Complex Sequences** `(layout)`
  - Complex sequences involve orchestrating multiple animation steps or staggered effects to occur in a specific order. This process uses the `query` and `stagger` functions to contro…
  - [Complex Sequences](https://angular.dev/guide/animations/complex-sequences)
  - [Angular Animations: Animating multiple items in parallel](https://www.youtube.com/watch?v=RPdR7HzNQIw)
- **Reusable Animations** `(layout)`
  - To create a reusable animation, use the `animation()` function to define an animation in a separate .ts file and declare this animation definition as a const export variable. You…
  - [Reusable Animations](https://angular.dev/guide/animations/reusable-animations)
  - [Reusable Animations with Angular](https://catalincodes.com/posts/reusable-animations-with-angular)
  - [Angular Animations: Creating reusable animations!](https://www.youtube.com/watch?v=ObYCutiBOTo)

## 26. Animation

Angular's animation system is built on CSS functionality, which means you can animate any property that the browser considers animatable. This includes positions, sizes, transforms, colors, borders, and more.

  - [Animation](https://angular.dev/guide/animations)
  - [Angular Animations Explorer](https://github.com/williamjuan027/angular-animations-explorer)
  - [Angular Animations - A Beginner's Guide](https://www.angularminds.com/blog/angular-animations-a-beginners-guide)
  - [In-Depth guide into animations in Angular](https://angularindepth.com/posts/1285/in-depth-guide-into-animations-in-angular)

- **Route Transitions**
  - When a user navigates from one route to another, the Angular router maps the URL path to a relevant component and displays its view. Animating this route transition can greatly en…
  - [Route transition animations](https://angular.dev/guide/animations/route-animations)
  - [Add Router Animation Transitions for navigation in Angular 17](https://dev.to/this-is-angular/add-router-animation-transitions-for-navigation-in-angular-17-2m5a)
  - [Angular Animations: Router transitions](https://www.youtube.com/watch?v=7d8UDEKT1pU)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Component Anatomy**
  - A component in Angular consists of three main parts: a TypeScript class that handles the logic and data, an HTML template that defines the visual structure, and CSS styles that co…
- **Standalone**
  - A standalone component is a component that sets `standalone: true` in its component metadata. Standalone components directly import other components, directives, and pipes used in…
- **Providers**
  - Providers are objects that tell the Angular dependency injection system how to obtain a value or an instance of a dependency. When a component or service needs a specific dependen…
- **Cross-site Scripting**
  - Cross-site scripting (XSS) enables attackers to inject malicious code into web pages. Such code can then, for example, steal user and login data, or perform actions that impersona…
- **CLI Builders**
  - A number of Angular CLI commands run a complex process on your code, such as building, testing, or serving your application. The commands use an internal tool called `Architect` t…
- **AoT Compilation**
  - Angular applications require a compilation process before they can run in a browser. The Angular ahead-of-time (AOT) compiler converts your Angular HTML and TypeScript code into e…
- **Testing Services**
  - To ensure your services function as expected, you can write dedicated tests for them. Services are typically the easiest files to unit test. You can instantiate the service within…

## Needs a human look

- 1 archived items could not be placed

## Unplaced archived items

- Elf (`rgPUcSKxG9DvXicLfC2Ay`): no matching graph node
