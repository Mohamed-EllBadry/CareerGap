# Laravel

**Track:** `laravel`
**Type:** skill
**Source stats:** 104 content boxes, 17 content edges, 7 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Installing Laravel

Installing Laravel involves setting up a new project environment where you can begin building your web application. This process typically includes downloading the Laravel framework, configuring your server environment to meet its requirements, and setting up…

  - [Installation](https://laravel.com/docs/installation)
  - [How To Install Laravel on Windows, macOS, and Linux](https://kinsta.com/blog/install-laravel/)
  - [How to Easily Install Laravel | Laravel for Complete Beginners | Laravel Tutorial](https://www.youtube.com/watch?v=iBaM5LYgyPk)

- **Laravel Herd**
  - Laravel Herd is a fast, native Laravel and PHP development environment for macOS. It eliminates the need for Docker or virtual machines, offering a streamlined experience for sett…
  - [Laravel herd](https://herd.laravel.com/)
  - [Installation Using Herd](https://laravel.com/docs/installation#installation-using-herd)
  - [Laravel Development using Herd](https://medium.com/@Ashleecooper/laravel-development-using-herd-1da0932b9888)
  - +1 more

## 2. Laravel

Laravel is a PHP web application framework that provides tools and structure for building web applications using the Model-View-Controller (MVC) architectural pattern. It aims to simplify common tasks used in web development, such as routing, templating, auth…

  - [Learn Laravel - Free Video Courses](https://laravel.com/learn)
  - [[FREE] Laravel 11 For Beginners: Your First Project](https://laraveldaily.com/course/laravel-beginners)
  - [Laravel](https://laravel.com/)
  - [Laravel Docs](https://laravel.com/docs/master)
  - +3 more

- **Web Frameworks**
  - Web frameworks provide a structured way to develop web applications by offering pre-built components, tools, and conventions. They streamline common tasks like routing, templating…
  - [Why Laravel](https://laravel.com/docs/master#why-laravel)
  - [Web Frameworks: All You Should Know About](https://www.browserstack.com/guide/web-development-frameworks)
  - [What Is a Framework in Programming? | Why Is It Useful?](https://www.youtube.com/watch?v=BfhSoFARn6w)
- **Laravel for Full Stack**
  - Full-stack development involves building both the front-end (what users see and interact with) and the back-end (the server-side logic, database interactions, and APIs) of a web a…
  - [Livewire](https://laravel-livewire.com/)
  - [Vue + Laravel API Full Stack App - Build and Deploy](https://www.youtube.com/watch?v=qVi3vv9K8Fk)
- **Laravel for Frontend**
  - Laravel, primarily known as a backend framework, can also be effectively utilized for building the frontend of web applications. While Laravel excels at handling server-side logic…
  - [Laravel for Frontend](https://laravel.com/docs/frontend)
  - [Integrating Laravel with Popular Frontend Frameworks: A Developer's Guide](https://dev.to/elisaray/integrating-laravel-with-popular-frontend-frameworks-a-developers-guide-4625)

## 3. Creating a New Laravel Project

To start a new Laravel project, you'll typically use Composer, a dependency management tool for PHP. Open your terminal or command prompt, navigate to the directory where you want to create your project, and then run the command `composer create-project larav…

  - [Creating a Laravel Application](https://laravel.com/docs/installation#creating-a-laravel-project)
  - [Setting up your Laravel project](https://laravel.com/learn/getting-started-with-laravel/setting-up-your-laravel-project)
  - [A Beginner’s Guide to Setting Up a Project in Laravel](https://www.sitepoint.com/laravel-project-setup-beginners-guide/)
  - [Laravel Project Setup & Getting Started | Laravel for Complete Beginners | Laravel Tutorial](https://www.youtube.com/watch?v=52WpfAQfgXs)

*No subtopics.*

## 4. Starter Kits

Starter kits provide a pre-built scaffolding for new Laravel applications, offering a foundation with common features like authentication, user interface components, and basic styling already configured. This allows developers to quickly begin building applic…

  - [Starter Kits](https://laravel.com/docs/starter-kits#main-content)
  - [Laravel Starter Kits List: Official and Community](https://nabilhassen.com/laravel-starter-kits-list-official-and-community)
  - [10 Best Laravel Starter Kits for 2025](https://saasykit.com/blog/10-best-laravel-starter-kits-for-2025)

- **Inertia** `(layout)`
  - Inertia.js allows you to build single-page applications (SPAs) using server-side routing and controllers. Instead of building an API and a separate frontend, Inertia lets you use…
  - [Inertia](https://inertiajs.com/)
  - [Inertia - Laravel Docs](https://laravel.com/docs/frontend#inertia)
  - [Inertia](https://github.com/inertiajs/inertia-laravel)
  - +2 more
- **Livewire Starter Kits** `(layout)`
  - Livewire starter kits in Laravel provide a pre-configured foundation for building dynamic, reactive user interfaces using Livewire components. These kits typically include basic l…
  - [Laravel Livewire](https://livewire.laravel.com/)
  - [Livewire - Laravel Docs](https://laravel.com/docs/frontend#livewire)
  - [Livewire](https://github.com/livewire/livewire)
  - +1 more
- **Breeze** `(layout)`
  - Breeze is a minimal, simple implementation of all of Laravel's authentication features, including login, registration, password reset, email verification, and password confirmatio…
  - [Laravel Breeze](https://laravel.com/docs/10.x/starter-kits)
  - [Laravel Breeze](https://github.com/laravel/breeze)
  - [Kickstart Your Laravel Project with Breeze: The Minimal Starter Kit](https://www.youtube.com/watch?v=iZWprN9RYDo)
- **Jetstream** `(layout)`
  - Jetstream is a scaffolding package for Laravel applications. It provides a robust starting point for your next Laravel project, featuring key functionalities such as user registra…
  - [Laravel jetstream](https://jetstream.laravel.com/introduction.html)
  - [Jetstream](https://github.com/laravel/jetstream)
  - [Laravel Jetstream: The Most Powerful Way to Kickstart Your Application](https://www.youtube.com/watch?v=Z1Bt8LHaDmE)

## 5. Request–Response Flow

In Laravel, the request-response flow begins when a user sends a request to the application. This request first hits the `public/index.php` file, which bootstraps the Laravel framework. The request is then passed to the HTTP kernel, which identifies the appro…

  - [Request Lifecycle](https://laravel.com/docs/lifecycle)
  - [Understanding the Laravel Request/Response Lifecycle: A Simple Guide for Developers](https://chandankshaw.medium.com/understanding-the-laravel-request-response-lifecycle-a-simple-guide-for-developers-e6afdf887a6d)
  - [Requests and Responses](https://www.fastcomet.com/tutorials/laravel/requests-and-responses)

- **Vendor Directory** `(layout)`
  - The `vendor` directory in a Laravel project houses all the Composer-installed dependencies. These dependencies are third-party packages and libraries that your project relies on f…
  - [The Vendor Directory](https://laravel.com/docs/structure#the-vendor-directory)

## 6. Basic Routes

Routing in Laravel determines how your application responds to client requests. It essentially maps URLs (like `/about` or `/contact`) to specific functions or controllers within your application. When a user visits a particular URL, Laravel's router identifi…

  - [Basic Routes](https://laravel.com/docs/routing#basic-routing)
  - [Laravel Routing Guide – How to Create Route to Call a View](http://cloudways.com/blog/routing-in-laravel/)
  - [Laravel - Routing](https://www.tutorialspoint.com/laravel/laravel_routing.htm)
  - [The Basics of Routing in Laravel | Learn Laravel The Right Way](https://www.youtube.com/watch?v=pP4g0xPq0TQ)

*No subtopics.*

## 7. View Routes

View routes provide a simple way to return a view directly from a route without needing a full controller. Instead of defining a controller method to load and return a view, you can use the `Route::view` method. This is particularly useful for simple routes t…

  - [View Routes](https://laravel.com/docs/routing#view-routes)
  - [Basic routing & views](https://itf-laravel-11.netlify.app/laravel/basicRouting)
  - [Laravel Tutorial for Beginners #2 - Routes & Views](https://www.youtube.com/watch?v=RT0DZYYE3wc)

*No subtopics.*

## 8. Redirect Routes

Redirect routes provide a simple way to create HTTP redirects within your application. Instead of defining a full route with a controller action, you can directly instruct the application to redirect the user to another URL or route. This is useful for creati…

  - [Redirect Routes](https://laravel.com/docs/routing#redirect-routes)
  - [Route Redirect in Laravel: The Complete Guide](https://larafast.com/blog/route-redirect-in-laravel-the-complete-guide)

*No subtopics.*

## 9. Route Parameters

Route parameters allow you to capture segments of the URI within your route definitions. These captured segments can then be passed as arguments to your route's controller or closure, enabling you to create dynamic routes that respond to different data. You d…

  - [Route parameters](https://laravel.com/docs/routing#route-parameters)
  - [Route Parameters and Route Model Binding](https://laraveldaily.com/lesson/laravel-beginners/route-parameters-route-model-binding)
  - [Get Laravel Route Parameters in Middleware](https://www.digitalocean.com/community/tutorials/get-laravel-route-parameters-in-middleware)
  - [Working with Route Parameters in Laravel | Learn Laravel The Right Way](https://www.youtube.com/watch?v=DgQEDXBcyZw)

*No subtopics.*

## 10. Named Routes

Named routes provide a convenient way to refer to routes throughout your application. Instead of hardcoding route URIs, you can assign a name to a route and then use that name to generate URLs or redirects. This makes your code more maintainable because if th…

  - [Names Routes](https://laravel.com/docs/routing#named-routes)
  - [What are Named Routes in Laravel?](https://www.tutorialspoint.com/what-are-named-routes-in-laravel)
  - [Laravel Tutorial for Beginners #14 - Named Routes](https://www.youtube.com/watch?v=awStsyqYcbc)

*No subtopics.*

## 11. Basic Controllers

Controllers are fundamental building blocks in web applications that handle incoming requests and orchestrate the application's response. They act as intermediaries between the user interface (or API endpoint) and the application's data and logic. A controlle…

  - [Basic Controllers](https://laravel.com/docs/controllers#basic-controllers)
  - [Controllers](https://www.tutorialspoint.com/laravel/laravel_controllers.htm)
  - [How to Use Controllers in Laravel](https://www.inmotionhosting.com/support/edu/laravel/how-to-use-controllers-in-laravel/)
  - [Controllers in Laravel: Detailed explanation for beginners](https://www.youtube.com/watch?v=DZmkzV9SJEI)

- **Tests** `(layout)`
  - The `tests` directory in Laravel projects houses all the automated tests for your application. These tests are designed to verify that your code functions as expected, covering va…
  - [The Tests Directory](https://laravel.com/docs/structure#the-tests-directory)

## 12. Route Groups

Route groups provide a way to share route attributes, such as middleware, namespaces, prefixes, and subdomain restrictions, across a large number of routes without needing to define them individually for each route. This allows for cleaner and more organized…

  - [Route Groups](https://laravel.com/docs/routing#route-groups)
  - [How Laravel Route Groups Can Simplify and Organize Your Code](https://redberry.international/laravel-route-group-organize-your-code/)
  - [6 Tips To Organize Your Routes](https://laravel-news.com/laravel-route-organization-tips)
  - [Laravel 12 Route Grouping & Naming – Organize Your Routes Like a Pro](https://www.youtube.com/watch?v=qXulJqduM4I)

*No subtopics.*

## 13. Resource Controllers

Resource controllers provide a standardized way to manage CRUD (Create, Read, Update, Delete) operations for a specific model. They group related request handling logic into a single class, making your code more organized and easier to maintain by mapping con…

  - [Resource controllers](https://laravel.com/docs/controllers#resource-controllers)
  - [What is a Resource Controller in Laravel, and what are its Actions?](http://webdew.com/blog/what-is-a-resource-controller-in-laravel?srsltid=AfmBOor4QIQckQzQ4o6EeD_bsn-wsRR87DetunjF-bB6j4rt7QLJaida)
  - [Simple Laravel CRUD with Resource Controllers](https://www.digitalocean.com/community/tutorials/simple-laravel-crud-with-resource-controllers)
  - [11 | Laravel Controller Resource Methods Step-by-Step (CRUD Example)](https://www.youtube.com/watch?v=XAwQUUr1obM)

*No subtopics.*

## 14. Single-Action Controllers

Single-action controllers are controllers that contain only one method, typically named `__invoke`. This approach simplifies controller logic when a controller is responsible for performing a single, specific task. Instead of defining multiple methods for dif…

  - [Single Action Controllers](https://laravel.com/docs/controllers#single-action-controllers)
  - [Single Action Controllers: One Job, Done Right](https://laracasts.com/series/jeremys-larabits/episodes/22)
  - [The Beauty of Single Action Controllers](http://driesvints.com/blog/the-beauty-of-single-action-controllers/)
  - [Using single action controllers in Laravel](https://www.youtube.com/watch?v=lLj8UYrqLuU)

*No subtopics.*

## 15. Dependency Injection

Dependency Injection is a design pattern where a component receives its dependencies from external sources rather than creating them itself. This promotes loose coupling, making code more modular, testable, and reusable. Instead of a class being responsible f…

  - [Dependency Injection](https://laravel.com/docs/routing#dependency-injection)
  - [Learn all about Laravel's dependency injection container](https://laravel-news.com/leaning-on-the-container)
  - [Dependency Injection and Service Container in Laravel](https://www.codemag.com/Article/2212041/Dependency-Injection-and-Service-Container-in-Laravel)
  - [The Power of Dependency Injection in Laravel: Best Practices for Developers💻](https://www.youtube.com/watch?v=xOxTdXicWd0)
  - +1 more

- **CRUD Operations in Eloquent ORM** `(layout)`
  - CRUD operations stand for Create, Read, Update, and Delete. These are the four basic functions of persistent storage, and they represent the fundamental operations performed on da…
  - [Eloquent: Getting Started](https://laravel.com/docs/eloquent)
  - [How To CRUD (Create, Read, Update, and Delete) With Laravel](https://kinsta.com/blog/laravel-crud/)
  - [Eloquent Queries - From beginner to advanced techniques](https://laravel-news.com/effective-eloquent)
  - +1 more
- **Eloquent Relationships** `(layout)`
  - Eloquent relationships define how different database tables are connected. They allow you to easily retrieve related data from multiple tables using intuitive methods. For example…
  - [Eloquent: Relationships](https://laravel.com/docs/eloquent-relationships)
  - [Laravel Eloquent Relationships: An Advanced Guide](https://kinsta.com/blog/laravel-relationships/)
  - [Mastering Laravel Eloquent Relationships: A Complete Guide to Using “with()”](https://medium.com/@zulfikarditya/mastering-laravel-eloquent-relationships-a-complete-guide-to-using-with-b2258c857e44)
  - +1 more
- **Eloquent Casts and Accessors** `(layout)`
  - Eloquent models in Laravel provide a way to interact with your database tables in an object-oriented manner. Casts allow you to modify the data type of an attribute when it's retr…
  - [Eloquent: Mutators & Casting](https://laravel.com/docs/eloquent-mutators#main-content)
  - [Eloquent Attribute Casting](https://laravel-news.com/eloquent-attribute-casting)
  - [A Beginner’s Guide to use Laravel Casting with Examples](https://bagisto.com/en/a-beginners-guide-to-use-laravel-casting-with-examples/)
  - +2 more
- **Query Scopes** `(layout)`
  - Query scopes in Eloquent provide a way to add constraints to all queries of a given model. They allow you to define common sets of query conditions as reusable methods within your…
  - [https://laravel.com/docs/12.x/eloquent#query-scopes](https://laravel.com/docs/eloquent#query-scopes)
  - [Learn to master Query Scopes in Laravel](https://laravel-news.com/query-scopes)
  - [Mastering Laravel Scope — A Comprehensive Guide with Code Examples](https://arjunamrutiya.medium.com/mastering-laravel-scope-a-comprehensive-guide-with-code-examples-daa54a4ee633)
  - +1 more

## 16. Middleware

Middleware provides a convenient mechanism for filtering HTTP requests entering your application. Think of it as a series of checkpoints that a request must pass through before reaching your application's core logic. These checkpoints can perform various task…

  - [Middleware](https://laravel.com/docs/middleware#main-content)
  - [Configuring Middleware in Laravel](https://laravel-news.com/configuring-middleware-in-laravel)
  - [Laravel Middleware](https://www.tutorialspoint.com/laravel/laravel_middleware.htm)
  - [Middleware in Laravel: Main Things to Know](https://laraveldaily.com/post/middleware-laravel-main-things-to-know)
  - +2 more

- **Global vs. Route Middleware**
  - Global middleware runs on every HTTP request entering your application. Route middleware, on the other hand, is only applied to specific routes or groups of routes that you define…
  - [Global Middelware](https://laravel.com/docs/middleware#global-middleware)
  - [How to define global middleware in Laravel 11](https://codecourse.com/articles/how-to-define-global-middleware-in-laravel-11)
  - [Configuring Middleware in Laravel](https://laravel-news.com/configuring-middleware-in-laravel)
  - +1 more
- **Conditional Statements in Blade Templates** `(layout)`
  - Conditional statements, like `if` and `else`, allow you to control the rendering of content in your Blade templates based on certain conditions. This means you can display differe…
  - [If Statements](https://laravel.com/docsblade#if-statements)
  - [Conditional statements in Laravel for Beginners](https://medium.com/@studylearnandfun/conditional-statements-in-laravel-for-beginners-3dbb3f8e9ad4)
  - [Custom conditionals with Laravel's Blade Directives](https://mattstauffer.com/blog/custom-conditionals-with-laravels-blade-directives/)
  - +1 more

## 17. Blade Templating

Blade is a simple yet powerful templating engine provided with Laravel. It allows you to use plain PHP in your views, but also offers convenient shortcuts and directives for common tasks like displaying data, looping through arrays, and conditional statements…

  - [Blade Templating](https://laravel.com/docs/blade#main-content)
  - [Laravel - Blade Templates](https://www.tutorialspoint.com/laravel/laravel_blade_templates.htm)
  - [Laravel Blade Template Engine: A Beginner's Guide](https://dev.to/icornea/laravel-blade-template-engine-a-beginners-guide-54bi)
  - [Laravel Blade Basics](https://www.inmotionhosting.com/support/edu/laravel/laravel-blade-basics/)
  - +2 more

*No subtopics.*

## 18. Displaying Data in Laravel Views

Displaying data in Laravel views involves passing information from your application's logic (controllers) to the view templates, which are then rendered into HTML and presented to the user. This process allows you to dynamically generate web pages with conten…

  - [Displaying data](https://laravel.com/docs/blade#displaying-data)
  - [Laravel | Working with Blade Template Engine](https://magecomp.com/blog/laravel-working-with-blade-template-engine/)

*No subtopics.*

## 19. Blade Directives

Blade directives are shortcuts to common PHP control structures, like `if` statements and loops, within Laravel's Blade templating engine. They provide a cleaner and more readable syntax for embedding PHP logic directly into your HTML views. Instead of writin…

  - [Blade Directives](https://laravel.com/docs/blade#blade-directives)
  - [What are blade directives?](https://www.educative.io/answers/what-are-blade-directives)
  - [Useful Blade Directives](https://laracasts.com/discuss/channels/laravel/useful-blade-directives)
  - [Laravel Tutorial for Beginners #4 - Blade Directives](https://www.youtube.com/watch?v=cNE0HIRpeiU)

- **Blade Loops**
  - Blade directives offer a concise way to work with loops directly within your Laravel views. Instead of using standard PHP loop syntax, Blade provides directives like `@for`, `@for…
  - [Loops](https://laravel.com/docs/blade#loops)
  - [Laravel Advanced: Know the sneaky $loop.](https://backpackforlaravel.com/articles/tips-and-tricks/laravel-advanced-know-the-sneaky-loop)
  - [Using the $loop variable in Laravel](https://medium.com/afrivelle-engineering/using-the-loop-variable-in-laravel-9d22f07eb00b)
  - +2 more

## 20. Components in Laravel

Components are reusable pieces of code that encapsulate HTML, CSS, and logic to create modular and maintainable user interface elements. They allow developers to define custom HTML tags that can be used throughout their application's views, promoting code reu…

  - [Components](https://laravel.com/docs/blade#components)
  - [Laravel Fundamentals: Components](https://medium.com/@darshitabaldha2001/laravel-fundamentals-components-f03e8c2874b7)
  - [Laravel: Blade Components 101](http://dev.to/ericchapman/laravel-blade-components-5c9c)
  - [Become a PRO at Using Components in Laravel](https://www.youtube.com/watch?v=7E76PPoIVW4)
  - +1 more

*No subtopics.*

## 21. Layouts in Blade

Layouts provide a consistent structure for your application's pages. They define the common elements like headers, footers, sidebars, and overall page structure, allowing you to avoid repeating the same HTML code across multiple views. By using layouts, you c…

  - [Building Layouts](https://laravel.com/docs/blade#building-layouts)
  - [Create Layouts Using Laravel Blade Templating Engine (Step-by-Step for Beginners)](https://www.cloudways.com/blog/create-laravel-blade-layout/)
  - [https://www.youtube.com/watch?v=3UhgEsLxmG8](https://www.youtube.com/watch?v=mI7GW7xuO-I)
  - [Blade templates & Layouts | Laravel 10 Tutorial #7](https://www.youtube.com/watch?v=3UhgEsLxmG8)

*No subtopics.*

## 22. Blade and Livewire Integration

Blade is Laravel's templating engine, allowing developers to use simple syntax to create dynamic web pages. Livewire is a full-stack framework for Laravel that enables you to build dynamic interfaces using Laravel and PHP, without writing JavaScript. Combinin…

  - [Supercharging Blade With Livewire](https://laravel.com/docs/blade#supercharging-blade-with-livewire)
  - [Livewire](https://livewire.laravel.com/)

*No subtopics.*

## 23. Database Configuration

Laravel simplifies database interaction by allowing you to configure database connections within the `.env` file and the `config/database.php` file. The `.env` file stores sensitive information like database credentials, while `config/database.php` defines th…

  - [Configuration](https://laravel.com/docs/configuration#main-content)

*No subtopics.*

## 24. Eloquent ORM

Eloquent is an Object-Relational Mapper (ORM) that provides a simple and enjoyable way to interact with your database. It allows you to define models that represent database tables, and then use those models to query, insert, update, and delete data without w…

  - [Eloquent: Getting Started](https://laravel.com/docs/eloquent)
  - [Mastering Eloquent ORM: A Beginner's Guide to Laravel's Magic 🚀](https://dev.to/icornea/mastering-eloquent-orm-a-beginners-guide-to-laravels-magic-2pj3)
  - [Eloquent Queries - From beginner to advanced techniques](https://laravel-news.com/effective-eloquent)
  - [Laravel Tutorial for Beginners #9 - Eloquent Models](https://www.youtube.com/watch?v=0LCAS5WXnL4)

*No subtopics.*

## 25. Query Builder

The Query Builder provides a convenient, fluent interface for creating and running database queries. It allows you to interact with your database without writing raw SQL, offering a more readable and maintainable way to perform common database operations like…

  - [Database: Query Builder](https://laravel.com/docs/queries#main-content)
  - [Laravel Query Builder: Detailed Guide with Code Examples + Screenshots](https://www.cloudways.com/blog/laravel-query-builder/)
  - [Laravel Query Builder](https://www.youtube.com/watch?v=5R0tVpkuQ1M&list=PLkyrdyGDWthC-yd9n8R3CEauJC4sFl-kj)

*No subtopics.*

## 26. Database Migrations and Seeders

Database migrations are like version control for your database schema, allowing you to modify and share the database structure in a structured and organized way. Seeders, on the other hand, are used to populate your database with initial data, such as default…

  - [Migrations](https://laravel.com/docs/migrations#main-content)
  - [Seeding](https://laravel.com/docs/seeding#main-content)
  - [Laravel Tutorial for Beginners #8 - Database Migrations](https://www.youtube.com/watch?v=PgeP3vsWbTc)
  - [Laravel Tutorial for Beginners #11 - Seeders](https://www.youtube.com/watch?v=tV9Hb0A-lzc)
  - +2 more

*No subtopics.*

## 27. Pagination

Pagination is the process of dividing content into discrete pages, allowing users to navigate through large datasets in a manageable way. Instead of displaying all the data at once, which can be overwhelming and slow down performance, pagination presents the…

  - [Pagination](https://laravel.com/docs/pagination#main-content)
  - [A Guide to Pagination in Laravel](https://laravel-news.com/laravel-pagination)
  - [How to use Pagination in Laravel?](https://bagisto.com/en/how-to-use-pagination-in-laravel/)
  - [Laravel Tutorial for Beginners #15 - Pagination](https://www.youtube.com/watch?v=tPhp3PunmuU)

- **Authorization Gates** `(layout)`
  - Authorization gates provide a way to control access to specific resources or actions within your application. They are essentially closures that determine if a user is authorized…
  - [Gates](https://laravel.com/docs/authorization#gates)
  - [Laravel Gates: A Rapid Introduction.](https://www.twilio.com/en-us/blog/developers/community/rapid-introduction-laravel-gates)
  - [Laravel 11 Full Course 2025: Authorization with Policies & Gates [Lesson #8]](https://www.youtube.com/watch?v=tJANVX2IhkM)
- **Authorization Policies** `(layout)`
  - Authorization Policies provide a structured way to define authorization logic for your application. They allow you to encapsulate the rules that determine whether a user is author…
  - [Creating Policies](https://laravel.com/docs/authorization#creating-policies)
  - [Mastering Laravel Policies: A Complete Guide to Authorization in Laravel](https://medium.com/@zulfikarditya/mastering-laravel-policies-a-complete-guide-to-authorization-in-laravel-991bbdcc6756)
  - [What Are Laravel Policies and How to Use Them to Control Access](https://www.twilio.com/en-us/blog/developers/community/what-are-laravel-policies-and-how-to-use-them-to-control-access)
  - +2 more

## 28. Retrieving Data and Files

When a user interacts with a web application, they often send data to the server through forms or file uploads. Retrieving data involves accessing and using the information submitted by the user, such as form inputs or query parameters. Similarly, retrieving…

  - [Retrieving Files](https://laravel.com/docs/filesystem#retrieving-files)
  - [HTTP Requests](https://laravel.com/docs/requests)
  - [Laravel and External APIs: Get Data with HTTP Client](https://www.youtube.com/watch?v=oEDDZsmMLc0)
  - [File Upload in Laravel: Main Things You Need To Know](https://www.youtube.com/watch?v=xN-CF7dzeyM)

*No subtopics.*

## 29. Creating Responses

Creating responses in web applications involves generating and sending data back to the client in response to a request. This data can be in various formats, such as HTML, JSON, or XML, and often includes information requested by the client or the result of a…

  - [HTTP Responses](https://laravel.com/docs/responses)
  - [Laravel Response Classes](https://laravel-news.com/laravel-response-classes)
  - [Laravel Response](https://www.w3schools.in/laravel/response)
  - [Laravel Return Types in API Controller: Five Options?](https://www.youtube.com/watch?v=xC2QzRzefVg)

- **Views in Laravel**
  - Laravel, beyond processing data and logic, can also present information to the user. One common way to do this is by sending a "view" as a response. A view is essentially an HTML…
  - [View Responses](https://laravel.com/docs/12.x/responses#view-responses)
  - [Laravel Response](https://www.w3schools.in/laravel/response)
- **Redirects**
  - Redirects are a way to send a user from one URL to another. They are commonly used after a form submission to prevent resubmitting data, or to guide users to a different part of a…
  - [Redirects Response](https://laravel.com/docs/responses#redirects)
- **Streamed Responses**
  - Streamed responses allow you to send large files or data streams to the user's browser in chunks, rather than loading the entire content into memory at once. This is particularly…
  - [Streamed Responses](https://laravel.com/docs/responses#streamed-responses)
  - [Optimizing Large Data Delivery with Laravel Streaming Responses](https://laravel-news.com/streaming-responses)
  - [Streaming Responses in Laravel: A Guide to Efficient Data Delivery](https://medium.com/@harrisrafto/streaming-responses-in-laravel-a-guide-to-efficient-data-delivery-bac37aa76c03)
  - +1 more
- **Form Validation** `(layout)`
  - Form validation is the process of ensuring that user-submitted data in a form meets specific criteria before it's processed or stored. This involves checking for required fields,…
  - [Form Request Validation](https://laravel.com/docs/validation#form-request-validation)
  - [Laravel Form Request Validation: A Complete Guide on Data handling](https://medium.com/@prevailexcellent/laravel-form-request-validation-a-complete-guide-on-data-handling-1f181a74123f)
  - [Data Validation in Laravel: Convenient and Powerful](https://kinsta.com/blog/laravel-validation/)
  - +2 more

## 30. Authentication in Laravel

Authentication is the process of verifying the identity of a user. It involves confirming that a user is who they claim to be, typically by checking their credentials (like a username and password) against stored records. Laravel provides built-in tools and f…

  - [Authentication](https://laravel.com/docs//authentication#main-content)
  - [Laravel Authentication: Getting Started and HTTP Auth Tutorial](https://frontegg.com/blog/laravel-authentication)
  - [Understanding Laravel Authentication: Best Practices and Tips](http://medium.com/@aiman.asfia/understanding-laravel-authentication-best-practices-and-tips-cf00bcb894a4)
  - [Laravel Authentication Tutorial #1 - Intro & Setup](https://www.youtube.com/watch?v=3JBmbQsR0ag)
  - +1 more

- **File Responses in Laravel** `(layout)`
  - File responses in Laravel provide a way to send files, such as images, PDFs, or documents, directly to the user's browser for download or display. This functionality allows you to…
  - [Files](https://laravel.com/docs/requests#files)
  - [File Responses](https://laravel.com/docs/12.x/responses#file-responses)
- **JSON Responses in Laravel** `(layout)`
  - JSON (JavaScript Object Notation) is a lightweight data-interchange format that is easy for humans to read and write, and easy for machines to parse and generate. In Laravel, you…
  - [Json Responses](https://laravel.com/docs/responses#json-responses)
  - [Streamed JSON Responses](https://laravel.com/docs/responses#streamed-json-responses)
  - [Laravel Response](https://www.w3schools.in/laravel/response)
  - +1 more
- **Authentication with Starter Kits**
  - Authentication is the process of verifying a user's identity. Laravel starter kits provide pre-built scaffolding for authentication features like registration, login, password res…
  - [Authentication with Starter Kits](https://laravel.com/docs/authentication#starter-kits)
  - [Starter Kits and Using Laravel Breeze](https://laraveldaily.com/lesson/laravel-from-scratch/starter-kits-breeze)
  - [Laravel 12 Starter Kits: THREE Layouts for Auth](https://www.youtube.com/watch?v=hSzSMrRFvtk)
  - +1 more
- **Manual Authentication** `(layout)`
  - Manual authentication involves directly handling user login and logout processes within your application, giving you complete control over how users are identified and authorized.…
  - [Manually Authenticating Users](https://laravel.com/docs/authentication#authenticating-users)
  - [A Comprehensive Guide to Laravel Authentication](https://kinsta.com/blog/laravel-authentication/)
  - [Manual auth in Laravel: signing in and out](https://dev.to/jeroenvanrensen/manual-auth-in-laravel-signing-in-and-out-30gf)
  - +1 more
- **Sanctum** `(layout)`
  - Sanctum is a lightweight authentication system primarily designed for single-page applications (SPAs), mobile applications, and simple APIs. It provides a straightforward method f…
  - [Laravel Sanctum](https://laravel.com/docs/sanctum)
  - [sanctum](https://github.com/laravel/sanctum)
  - [Laravel Sanctum Installation: A Quick 5-Minute Guide for Secure REST API](https://medium.com/@sarfaraz.muhammad.sajib/laravel-sanctum-installation-a-quick-5-minute-guide-for-secure-rest-api-00e0eb27a8c1)
  - +1 more
- **OAuth 2.0 API Authentication with Laravel Passport** `(layout)`
  - Passport is a full OAuth 2.0 server implementation for your Laravel application, providing a secure and standardized way to authenticate users and grant access to your API. It all…
  - [Laravel Passport](https://laravel.com/docs/passport#main-content)
  - [passport](https://github.com/laravel/passport)
  - [Laravel Authentication Using Passport](https://dev.to/anashussain284/laravel-authentication-using-passport-1gkk)
  - +1 more
- **Telescope** `(layout)`
  - Telescope is an elegant debug assistant for the Laravel framework. It provides insights into the requests coming into your application, exceptions, log entries, database queries,…
  - [Telescope](https://laravel.com/docs/telescope#main-content)
  - [telescope](https://github.com/laravel/telescope)
  - [What is Laravel Telescope?](https://dev.to/ethanleetech/what-is-laravel-telescope-2iaf)
  - +2 more
- **Debugbar** `(layout)`
  - Debugbar is a package that provides a convenient toolbar displayed in the browser, offering insights into your application's performance and debugging information. It allows you t…
  - [Debugbar](https://laraveldebugbar.com/)
  - [laravel-debugbar](https://github.com/barryvdh/laravel-debugbar)
  - [Debugging Laravel Applications with Laravel Debugbar](https://www.inmotionhosting.com/support/edu/laravel/debugging-laravel-applications-with-laravel-debugbar/)
  - +1 more

## 31. Authorization

Authorization is the process of determining whether a user has permission to access a specific resource or perform a particular action. It verifies if an authenticated user is allowed to do what they are attempting to do within an application. This involves c…

  - [Authorization](https://laravel.com/docs/authorization#main-content)
  - [Mastering Laravel Policies: A Complete Guide to Authorization in Laravel](https://medium.com/@zulfikarditya/mastering-laravel-policies-a-complete-guide-to-authorization-in-laravel-991bbdcc6756)
  - [Authorization in Laravel: Can You Do That?](https://www.youtube.com/watch?v=NXt5XqyaaNE)
  - [06 - User Authorization in Laravel](https://www.youtube.com/watch?v=v7TgKS8BobI)

*No subtopics.*

## 32. Encryption & Hashing

Encryption and hashing are fundamental security techniques used to protect sensitive data. Encryption transforms data into an unreadable format using an algorithm and a key, making it unintelligible to unauthorized parties; decryption reverses this process to…

  - [Encryption](https://laravel.com/docs/encryption)
  - [Hashing](https://laravel.com/docs/hashing)
  - [How to Encrypt and Decrypt Messages in Laravel](https://www.twilio.com/en-us/blog/developers/community/encrypt-decrypt-messages-laravel)
  - [Laravel - Encryption](https://www.tutorialspoint.com/laravel/laravel_encryption.htm)
  - +3 more

*No subtopics.*

## 33. Logging Basics

Logging is the process of recording events that occur during the execution of a software application. These events, often called logs, provide valuable insights into the application's behavior, helping developers track errors, monitor performance, and underst…

  - [Logging](https://laravel.com/docs/logging#main-content)
  - [How Logging Works in Laravel Applications](https://www.freecodecamp.org/news/laravel-logging/)
  - [Laravel Logging: Everything You Need To Know](https://kinsta.com/blog/laravel-logging/)
  - [Configuring (and viewing!) logs in Laravel](https://www.youtube.com/watch?v=MGASWCQ6TJ0)
  - +1 more

*No subtopics.*

## 34. Log Stacks and Messages

Log stacks allow you to send log messages to multiple handlers simultaneously. This provides flexibility in how you manage and store your application's logs, enabling you to route different types of messages to different destinations, such as files, databases…

  - [Building Log Stacks](https://laravel.com/docs/logging#building-log-stacks)
  - [Laravel Logging: Channels and Stacks Explained](https://inspector.dev/laravel-logging-channels-and-stacks-explained/)
  - [How to Get Started with Logging in Laravel](https://betterstack.com/community/guides/logging/how-to-start-logging-with-laravel/)
  - [Configuring (and viewing!) logs in Laravel](https://www.youtube.com/watch?v=MGASWCQ6TJ0)

*No subtopics.*

## 35. Debugging Basics

Debugging is the process of identifying and removing errors or defects from software code. It involves systematically testing the code, locating the source of problems, and then correcting them to ensure the software functions as intended. Effective debugging…

  - [How to debug Laravel apps](https://madewithlaravel.com/blog/debugging-in-laravel)
  - [Laravel 11 Debugging: The Ultimate Guide to Using the Dumpable Trait](https://www.youtube.com/watch?v=4y40zvSifQg)

- **Pest Testing Framework** `(layout)`
  - Pest is an elegant PHP testing framework with a focus on simplicity and developer experience. It provides a clean and expressive syntax for writing tests, aiming to make testing m…
  - [Pest](https://pestphp.com/)
  - [Mastering Testing in Laravel with Pest PHP: A Comprehensive Guide](https://medium.com/@zulfikarditya/mastering-testing-in-laravel-with-pest-php-a-comprehensive-guide-0d1a599f79f5)
  - [How to Unit Test a Laravel API with the Pest Framework](https://www.twilio.com/en-us/blog/developers/community/unit-test-laravel-api-pest-framework)
  - +2 more
- **PHPUnit in Laravel Testing** `(layout)`
  - PHPUnit is a popular testing framework for PHP that allows developers to write and run automated tests for their code. It provides a structured way to define test cases, assertion…
  - [PHPUnit](https://phpunit.de/)
  - [phpunit](https://github.com/sebastianbergmann/phpunit)
  - [A Beginner’s Guide to PHPUnit](https://www.browserstack.com/guide/unit-testing-php)
  - +1 more

## 36. Unit and Feature Tests

Unit and feature tests are automated ways to verify that your code works as expected. Unit tests focus on testing individual components or functions in isolation, ensuring each part performs its specific task correctly. Feature tests, on the other hand, test…

  - [Testing: Getting Started](https://laravel.com/docs/12.x/testing)
  - [Unit TestHow to Get Started with Unit Testing in Laravel](https://betterstack.com/community/guides/testing/laravel-unit-testing/)
  - [Unit Testing in Laravel: A Practical Approach for Developers](https://dev.to/arafatweb/unit-testing-in-laravel-a-practical-approach-for-developers-7oa)
  - [Laravel Testing 01/24: Why Test Your Code Automatically?](https://www.youtube.com/watch?v=BuDger5Ytbc&list=PLdXLsjL7A9k0esh2qNCtUMsGPLUWdLjHp&index=1)
  - +1 more

*No subtopics.*

## 37. Queues & Jobs

Queues and jobs provide a mechanism to defer the processing of time-consuming tasks, such as sending emails, processing large datasets, or performing complex calculations, to a later time. Instead of executing these tasks immediately within a web request, the…

  - [Queues](https://laravel.com/docs/queues)
  - [Creating Jobs](https://laravel.com/docs/queues#creating-jobs)
  - [How to Use Queueing in Laravel](https://www.twilio.com/en-us/blog/queueing-in-laravel)
  - [Laravel Queue Jobs](https://medium.com/@hossamsoliuman/laravel-queue-jobs-4dec9ccf0ae7)
  - +1 more

*No subtopics.*

## 38. Events and Listeners

Events and listeners provide a simple observer pattern implementation, allowing you to subscribe to and react to events that occur in your application. An event signifies that something has happened, while listeners are classes that execute specific actions i…

  - [Events](https://laravel.com/docs/events)
  - [Laravel Events, Listeners and Observers Complete Guide](https://muwangaxyz.medium.com/laravel-events-listeners-and-observers-complete-guide-06196203b2a8)
  - [Getting Started with Laravel Events and Listeners](https://neon.com/guides/laravel-events-and-listeners)
  - [Let's talk about Events and Listeners](https://www.youtube.com/watch?v=_8Rrq_RtaB0)
  - +1 more

*No subtopics.*

## 39. Notifications

Notifications provide a way to alert users about events that occur in your application, such as when a task is completed, a comment is posted, or a new follower is gained. These alerts can be delivered through various channels, including email, SMS, database…

  - [Notifications](https://laravel.com/docs/notifications)
  - [Laravel Notifications: dynamic channels, priority, and delayed sending](https://crnkovic.me/laravel-notifications-on-steroids)
  - [How to create notifications in Laravel](https://www.honeybadger.io/blog/php-laravel-notifications/)
  - [Should You Use a Notification or a Mailable?](https://www.youtube.com/watch?v=GGZF9E9mM_E)
  - +1 more

*No subtopics.*

## 40. Task Scheduling

Task scheduling involves automating the execution of specific commands or tasks at predefined intervals. This allows developers to automate repetitive processes, such as sending emails, cleaning up data, or generating reports, without manual intervention. By…

  - [Task Scheduling](https://laravel.com/docs/12.x/scheduling)
  - [Streamlining Application Automation with Laravel's Task Scheduler](https://laravel-news.com/task-scheduler)
  - [A Complete Guide to Task Scheduling in Laravel](http://betterstack.com/community/guides/scaling-php/laravel-task-scheduling/)
  - [Laravel Task Scheduling: Run Artisan Command Hourly](https://www.youtube.com/watch?v=r-KrsQ0dN80)
  - +1 more

*No subtopics.*

## 41. File Storage

File storage provides a convenient way to store and retrieve files, whether they are stored locally on the server or in cloud storage services like Amazon S3 or Google Cloud Storage. It offers a unified API for working with different storage systems, allowing…

  - [File Storage](https://laravel.com/docs/12.x/filesystem)
  - [Master Laravel File Storage Retrieval in Minutes](https://dev.to/dosenngoding/master-laravel-file-storage-retrieval-in-minutes-4n3g)
  - [Laravel 12 File Storage](https://kritimyantra.com/blogs/laravel-12-file-storage)
  - [File Upload in Laravel: Main Things You Need To Know](https://www.youtube.com/watch?v=xN-CF7dzeyM)
  - +1 more

*No subtopics.*

## 42. Localization

Localization is the process of adapting a product or content to a specific target market. This involves translating text, but also adapting other elements like date formats, currency symbols, and cultural references to suit the local audience. The goal is to…

  - [Localization](https://laravel.com/docs/localization#main-content)
  - [Laravel localization: A step-by-step guide with examples](https://lokalise.com/blog/laravel-localization-step-by-step/)
  - [Laravel Localization Tutorial: Step-by-Step Guide for Multi-Language Apps | Laravel i18n & l10n](https://www.youtube.com/watch?v=SOvHYMN-rw8)
  - [Intro - Laravel Multi-Language Tutorial ep-01](https://www.youtube.com/watch?v=zhkvXc7wJZE&list=PL6tf8fRbavl0RUNYSOMfl09lXCs5EPmj5&index=1)

*No subtopics.*

## 43. Facades

Facades provide a "static" interface to classes that are available in the application's service container. Laravel facades allow you to access the underlying object instance of a class registered in the service container as if you were calling static methods…

  - [Facades](http://laravel.com/docs/facades#main-content)
  - [Learn how to create custom Facades in Laravel](https://laravel-news.com/laravel-facades)
  - [Laravel - Facades](https://www.tutorialspoint.com/laravel/laravel_facades.htm)
  - [What in the world is a Facade?](https://www.youtube.com/watch?v=gpn_4tWz1w8)
  - +1 more

*No subtopics.*

## 44. Package Management

Package management involves using tools to automate the process of installing, updating, configuring, and removing software packages. In Laravel, this is primarily handled by Composer, a dependency manager for PHP. Composer allows you to declare the libraries…

  - [Package Development](https://laravel.com/docs/packages)
  - [Step by Step Guide to Custom Laravel Package Development](https://www.monocubed.com/blog/laravel-package-development/)
  - [Laravel Package Management: Bundling & Distribution Simplified](https://homeville.tech/laravel-package-management-bundling-distribution-simplified-b2326fa24d39)
  - [How To Build a Laravel Package 📦](https://www.youtube.com/watch?v=QsA5mdzKXLA)
  - +1 more

*No subtopics.*

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Project Structure

- **App Directory**
  - The `app` directory in a Laravel project houses the core logic of your application. It contains the code that defines your application's behavior, including models, controllers, m…
- **Bootstrap**
  - Bootstrap in a Laravel project is the initial point where the framework starts its execution process. It involves setting up the environment, loading configurations, registering s…
- **Configuration in Laravel**
  - Configuration files in Laravel allow you to manage settings for your application in a centralized and organized manner. These files store key-value pairs that define various aspec…
- **Database Directory in Laravel Projects**
  - The `database` directory in a Laravel project houses all files related to your application's database interactions. This includes migrations, which define the structure of your da…
- **Public Directory**
  - The `public` directory serves as the document root for your Laravel application. It's the only directory that should be directly accessible from the web. This directory contains t…
- **Resources Directory**
  - The `resources` directory in a Laravel project is where you store your application's raw, uncompiled assets. This includes things like your views (HTML templates), language files,…
- **Routes**
  - The `routes` directory in Laravel houses all the route definitions for your application. These files tell Laravel how to respond to different HTTP requests (like GET, POST, PUT, D…
- **Storage Directory in Laravel**
  - The `storage` directory in Laravel is where the framework stores files generated during the application's runtime. This includes compiled Blade templates, file-based sessions, cac…

### Advanced Routing

- **Route Model Binding**
  - Route model binding is a way to automatically inject model instances into your route handlers based on the route parameters. Instead of manually querying the database for a model…
- **Rate Limiting**
  - Rate limiting is a technique used to control the number of requests a user or client can make to a server within a specific time period. This helps to prevent abuse, protect resou…
- **Cross-Origin Resource Sharing (CORS)**
  - Cross-Origin Resource Sharing (CORS) is a browser security feature that restricts web pages from making requests to a different domain than the one that served the web page. This…
- **Route Caching**
  - Route caching in Laravel involves storing the compiled routes in a cache file to significantly reduce the time it takes to register all of your application's routes on each reques…

### Validation

- **Manual Validation**
  - Manual validation in Laravel involves directly interacting with the validator class to validate data. Instead of relying on request objects or form requests, you create a validato…
- **Error Messages in Validation**
  - Error messages in validation are the feedback provided to users when the data they submit doesn't meet the defined validation rules. These messages inform users about the specific…

### Error Handling

- **Handling Exceptions**
  - Exceptions are unexpected events that disrupt the normal flow of a program's execution. Handling exceptions involves anticipating these potential problems, catching them when they…
- **Customizing Error Messages**
  - Error message customization involves tailoring the default error messages displayed to users when validation or other exceptions occur. This allows developers to provide more user…
- **HTTP Exceptions**
  - HTTP Exceptions are a specific type of exception used to represent HTTP error responses. They allow you to easily return standard HTTP error codes (like 404 Not Found or 500 Inter…

### Code Style

- **Artisan Console**
  - Artisan is the command-line interface (CLI) included with Laravel. It provides a number of helpful commands that can assist you while building your application. These commands can…

### CLIs

- **Sail**
  - Sail is a light-weight command-line interface (CLI) for interacting with Laravel's default Docker development environment. It provides a simple way to manage and run your Laravel…

### Deployment Options

- **Deployment Configuration**
  - Deployment configuration involves setting up the necessary environment variables and settings for your Laravel application to run correctly in a production environment. This inclu…
- **Optimization**
  - Optimization, in the context of deployment, refers to the process of refining and improving a deployed application's performance, efficiency, and resource utilization. This involv…
- **Health Route**
  - A health route is a specific endpoint in an application that provides information about its operational status. It's designed to be easily accessible and quickly indicate whether…
- **Laravel Cloud**
  - Laravel Cloud provides a streamlined platform for deploying and managing Laravel applications. It simplifies the process of setting up servers, configuring databases, and handling…
- **Laravel Forge**
  - Laravel Forge is a web-based platform designed to simplify the deployment and management of PHP applications, particularly those built with Laravel. It automates server provisioni…

### Performance

- **Pint**
  - Pint is an opinionated PHP code style fixer. It automatically corrects coding style issues in your PHP code, ensuring consistency and adherence to defined coding standards. It sim…
- **Octane**
  - Octane supercharges your Laravel application's performance by serving it using high-powered application servers like Swoole or RoadRunner. Instead of creating a fresh application…

### Monitoring

- **Pulse**
  - Pulse is a real-time monitoring tool designed to provide insights into your application's performance and health. It collects and displays key metrics like slow queries, cache int…
