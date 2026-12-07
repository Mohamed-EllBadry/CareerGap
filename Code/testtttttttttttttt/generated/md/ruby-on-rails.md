# Ruby on Rails

**Track:** `ruby-on-rails`
**Type:** skill
**Source stats:** 98 content boxes, 31 content edges, 3 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to Ruby on Rails

Ruby on Rails, often shortened to Rails, is a server-side web application framework written in the Ruby programming language. It provides a structure for databases, web services, and web pages, emphasizing the use of convention over configuration (CoC) and th…

- **How the Web Works**
  - The web operates through a client-server model where a client (like a web browser) sends a request to a server, and the server processes that request and sends back a response. Th…
- **Why Web Frameworks?**
  - Web frameworks provide a structured and efficient way to build web applications by offering pre-built components, tools, and conventions. They handle common tasks like routing, da…
- **MVC Architecture**
  - MVC, or Model-View-Controller, is a software design pattern commonly used for developing user interfaces that divides an application into three interconnected parts. The Model man…
- **Rails & Frontend**
  - Rails, while primarily a backend framework, works seamlessly with various frontend technologies to build complete web applications. You can use Rails to handle the server-side log…
- **Hotwire**
  - Hotwire is an alternative approach to building modern web applications by sending HTML over the wire, instead of complex JSON APIs. It allows you to build rich, dynamic user inter…
  - [Hotwire](https://hotwired.dev/)
  - [Turbo Rails Tutorial](https://www.hotrails.dev/turbo-rails)
  - [From Zero to Hotwire — Rails 8](https://medium.com/jungletronics/from-zero-to-hotwire-rails-8-e6cd16216165)
  - +3 more

## 2. Setting up Ruby on Rails

Setting up Ruby on Rails involves installing the necessary software and configuring your environment to develop and run Rails applications. This typically includes installing Ruby, the Rails gem, a database system (like PostgreSQL or MySQL), and any other dep…

*No subtopics.*

## 3. Request-Response Flow in Rails Routing

The request-response flow in Rails describes how a web application handles incoming requests from users and generates appropriate responses. When a user interacts with a Rails application (e.g., clicks a link or submits a form), the request is first received…

*No subtopics.*

## 4. Routing Fundamentals

Routing in a web application is the process of mapping incoming HTTP requests (like GET or POST requests) to specific controller actions. It acts as a traffic director, examining the URL and other request parameters to determine which part of the application…

*No subtopics.*

## 5. Controllers

Controllers are the intermediary between the user, the view, and the model. They receive requests from the user (often through routes), process the request by interacting with the model to retrieve or manipulate data, and then determine which view to render t…

  - [Action Controller Overview](https://guides.rubyonrails.org/action_controller_overview.html)
  - [Controllers](https://www.theodinproject.com/lessons/ruby-on-rails-controllers)
  - [Ruby on Rails Controller Patterns and Anti-patterns](https://blog.appsignal.com/2021/04/14/ruby-on-rails-controller-patterns-and-anti-patterns.html)
  - [How I keep my Rails controllers organized](https://www.codewithjason.com/keep-rails-controllers-organized/)
  - +2 more

- **Creating Controllers**
  - Controllers are the logical center of your application, responsible for receiving specific requests from the user, interacting with the model to retrieve or save data, and then re…
  - [Creating a Controller](https://guides.rubyonrails.org/action_controller_overview.html#creating-a-controller)
  - [Introduction to Controllers in Rails](https://codesignal.com/learn/courses/ruby-on-rails-basics/lessons/controllers-in-rails)
  - [Controllers - Ruby on Rails - The Odin Project](https://www.youtube.com/watch?v=2isr-7DdoYE)
- **Controller Actions**
  - Controller actions are methods within a Rails controller that handle specific requests from users or other parts of the application. Each action typically corresponds to a specifi…
  - [Action Controller Overview](https://guides.rubyonrails.org/action_controller_overview.html)
  - [Introduction to Controllers in Rails](https://codesignal.com/learn/courses/ruby-on-rails-basics/lessons/controllers-in-rails)
- **Strong Parameters**
  - Controller parameters are the data sent from a client (like a web browser) to your Rails application, typically through forms or API requests. These parameters are accessible with…
  - [Parameters](https://guides.rubyonrails.org/action_controller_overview.html#parameters)
  - [Strong Parameters](https://guides.rubyonrails.org/action_controller_overview.html#strong-parameters)
  - [Rails Params: Where do they come from?](https://medium.com/launch-school/params-in-rails-where-do-they-come-from-b172cdb46eb4)
  - +3 more
- **Controller Callbacks**
  - Controller callbacks, often referred to as filters, are methods that are executed at specific points in the lifecycle of a controller action. They allow you to run code before, af…
  - [Controller Callbacks](https://guides.rubyonrails.org/action_controller_overview.html#controller-callbacks)
  - [A Simple Guide to before_action Callbacks in Ruby on Rails](https://medium.com/@havanurkara55/a-simple-guide-to-before-action-callbacks-in-ruby-on-rails-fb068fb533d7)
  - [Rails "around_action" : a less used callback](https://dev.to/moltenhead/rails-aroundaction-a-less-used-callback-10cf)
  - +1 more
- **Cookies in Rails Controllers** `(layout)`
  - Cookies are small pieces of data that a server sends to a user's web browser. The browser may store it and send it back with later requests to the same server. Rails controllers p…
  - [Cookies](https://guides.rubyonrails.org/action_controller_overview.html)
  - [The Complete Guide to Working With Cookies in Rails](https://www.writesoftwarewell.com/how-http-cookies-work-rails/)
  - [Mastering Sessions and Cookies in Rails: A Comprehensive Guide](https://medium.com/@carriekarft/mastering-sessions-and-cookies-in-rails-a-comprehensive-guide-0446422d7b22)
  - +3 more
- **Sessions in Rails Controllers**
  - Beyond processing requests and rendering views, controllers also provide a mechanism for maintaining user sessions. Sessions allow you to store data related to a specific user acr…
  - [Session](https://guides.rubyonrails.org/action_controller_overview.html#session)
  - [Mastering Sessions and Cookies in Rails: A Comprehensive Guide](https://medium.com/@carriekarft/mastering-sessions-and-cookies-in-rails-a-comprehensive-guide-0446422d7b22)
  - [Cookies & Sessions in Rails](https://dev.to/matthewkohn/cookies-sessions-in-rails-54b8)
  - +1 more

## 6. Models

Models are Ruby classes that represent data and business logic. They interact with the database to perform CRUD (Create, Read, Update, Delete) operations on the data. Models provide a structured way to manage data, enforce validations, and define relationship…

  - [Active Record Basics](https://guides.rubyonrails.org/active_record_basics.html#creating-active-record-models)
  - [Rails models](https://www.theodinproject.com/lessons/ruby-on-rails-active-record-basics#rails-models)
  - [Ruby on Rails - Models](https://www.tutorialspoint.com/ruby-on-rails/rails-models.htm)
  - [The Rails Model Introduction I Wish I Had](https://www.maxwellantonucci.com/posts/2020/04/07/rails-model-intro-wish-i-had/)
  - +2 more

- **Non-RESTful Routes** `(layout)`
  - Non-RESTful routes are custom routes that deviate from the standard RESTful conventions (like `index`, `show`, `create`, `update`, `destroy`). They are used when an action doesn't…
- **Redirects** `(layout)`
  - Redirects in web applications are mechanisms to automatically forward a user from one URL to another. This is commonly used for various reasons, such as moving content to a new lo…
- **Routing Constraints** `(layout)`
  - Routing constraints allow you to restrict which routes are matched based on specific criteria. These criteria can include the request's subdomain, IP address, HTTP headers, or any…
  - [Constraints](https://guides.rubyonrails.org/routing.html#http-verb-constraints)
  - [Advanced Constrains](https://guides.rubyonrails.org/routing.html#advanced-constraints)
  - [How to Use Rails Routing Constraints: Two Use Cases with Code](https://8thlight.com/insights/how-to-use-rails-routing-constraints-2-use-cases-with-code)
  - +2 more
- **Named Routes** `(layout)`
  - Named routes provide a convenient way to refer to specific routes within your application's code. Instead of hardcoding URLs, you can use a symbolic name that represents the route…
  - [Naming Routes](https://guides.rubyonrails.org/routing.html)
  - [Understanding Named Routes in Rails](https://www.writesoftwarewell.com/understanding-named-routes-in-rails/)
- **Customizing Routes** `(layout)`
  - Customizing routes allows developers to define specific URL patterns and map them to particular controller actions. This provides flexibility in designing user-friendly and SEO-op…
  - [Customizing Resourceful Routes](https://guides.rubyonrails.org/routing.html#customizing-resourceful-routes)
  - [How to Write Custom Routes in Rails](https://levelup.gitconnected.com/how-to-write-custom-routes-in-rails-872df2ca4d39)
  - [Custom routes in rails](https://medium.com/@leviyitzchokdeutsch/custom-routes-in-rails-f790e5940e22)
- **Inspecting Routes** `(layout)`
  - Rails comes with functionalities that allow developers to view all defined routes, their corresponding HTTP methods (GET, POST, PUT, DELETE, etc.), the controller and action they…
  - [Inspecting Routes](https://guides.rubyonrails.org/routing.html#inspecting-routes)
  - [How to Inspect Rails Routes from the Terminal](https://dpericich.medium.com/how-to-inspect-rails-routes-from-the-terminal-860b1aab1df4)
- **Creating Models** `(layout)`
  - Models in Ruby on Rails represent the data and business logic of your application. They are Ruby classes that inherit from `ApplicationRecord` and typically correspond to tables i…
  - [Creating Active Record Models](https://guides.rubyonrails.org/active_record_basics.html#creating-active-record-models)
  - [Rails Models](https://www.theodinproject.com/lessons/ruby-on-rails-active-record-basics#rails-models)
  - [Ruby on Rails - Models](https://www.tutorialspoint.com/ruby-on-rails/rails-models.htm)
  - +1 more
- **Data Types in Rails Models** `(layout)`
  - Data types define the kind of information a database column can store. When creating Rails models, you specify data types for each attribute, which then translates into the corres…
  - [ActiveRecord::Type](https://api.rubyonrails.org/classes/ActiveRecord/Type.html)
  - [Rails ActiveRecord Data Types](https://dev.to/asyraf/rails-activerecord-data-types-32ip)
  - [List of Rails data types for ActiveRecord migrations](https://www.jdeen.com/blog/list-of-rails-data-types-for-activerecord-migrations)
- **Model Methods** `(layout)`
  - Model methods in Ruby on Rails are custom functions defined within a model class that encapsulate specific business logic related to that model. These methods allow you to perform…
  - [CRUD: Reading and Writing Data](https://guides.rubyonrails.org/active_record_basics.html#validations)
  - [💎 Ruby on Rails Cheat Sheet](https://pagertree.com/blog/ruby-on-rails-cheat-sheet#migration-data-types)
- **Model Relationships** `(layout)`
  - Model relationships in Rails define how different models in your application are connected to each other. These relationships allow you to easily access related data and maintain…
  - [Active Record Associations](https://guides.rubyonrails.org/association_basics.html)
  - [Active Record Associations](https://www.theodinproject.com/lessons/ruby-on-rails-active-record-associations)
  - [Active Record Associations For Dummies](https://jontzavala.medium.com/active-record-associations-for-dummies-82af58050da4)
  - +3 more
- **Validations** `(layout)`
  - Validations are rules that you define for your models to ensure that only valid data is saved into your database. They help maintain data integrity by checking if attributes meet…
  - [Active Record Validations](https://guides.rubyonrails.org/active_record_validations.html)
  - [Ruby on Rails - Validation](https://www.tutorialspoint.com/ruby-on-rails/rails-validation.htm)
  - [A Deep Dive into Active Record Validations](https://www.honeybadger.io/blog/active-record-validations/)
  - +2 more
- **Callbacks** `(layout)`
  - Callbacks are methods that get called at certain moments in the lifecycle of an Active Record object. These moments can include creation, updating, deletion, validation, or saving…
  - [Active Record Callbacks](https://guides.rubyonrails.org/active_record_callbacks.html)
  - [Active Record Callbacks | The Odin Project](https://www.theodinproject.com/lessons/ruby-on-rails-active-record-callbacks)
  - [Rails ActiveRecord Callbacks — cheatsheet & best practices](https://medium.com/@jaysadiq/rails-activerecord-callbacks-cheatsheet-55fdb37f76ef)
  - +3 more

## 7. Active Record

Active Record is the ORM (Object-Relational Mapping) layer within Ruby on Rails. It acts as an interface between your Ruby code and the database. Instead of writing raw SQL queries, you use Active Record's methods to interact with your database tables as if t…

  - [Active Record Query Interface](https://guides.rubyonrails.org/active_record_querying.html#what-is-the-active-record-query-interface-questionmark)
  - [Active Record Queries](https://www.theodinproject.com/lessons/ruby-on-rails-active-record-queries)
  - [Advanced Queries in ActiveRecord for Ruby on Rails](https://blog.appsignal.com/2025/02/26/advanced-queries-in-activerecord-for-ruby-on-rails.html)
  - [Ep 4. Active Record explained | Rails New Tutorial with Typecraft](https://www.youtube.com/watch?v=n0TPEsKE9v0)

*No subtopics.*

## 8. Database

Databases are structured collections of data, organized for efficient storage, retrieval, and management. Active Record is Rails' ORM (Object-Relational Mapping) layer, providing an interface between your Ruby code and the database. It allows you to interact…

  - [Configuring a Database](https://guides.rubyonrails.org/configuring.html#configuring-a-database)
  - [Multiple Databases with Active Record](https://guides.rubyonrails.org/active_record_multiple_databases.html)
  - [Setting Up and Managing Databases in Ruby on Rails](https://bhartee-tech-ror.medium.com/setting-up-and-managing-databases-in-ruby-on-rails-72885f9f1164)
  - [The Rails database.yml File](https://dev.to/andreimaxim/the-rails-databaseyml-file-4dm9)
  - +1 more

- **PostgreSQL in Rails**
  - PostgreSQL is an open-source, object-relational database system known for its reliability, feature robustness, and adherence to standards. It's a popular choice for Rails applicat…
  - [Visit the Dedicated PostgreSQL Roadmap](https://roadmap.sh/postgresql-dba)
  - [Configuring a PostgreSQL Database](https://guides.rubyonrails.org/configuring.html#configuring-a-postgresql-database)
  - [How To Set Up Ruby on Rails with Postgres](https://www.digitalocean.com/community/tutorials/how-to-set-up-ruby-on-rails-with-postgres)
  - +2 more
- **Migrations**
  - Migrations are a way to evolve your database schema over time in a consistent and manageable way. They are Ruby files that define changes to your database structure, such as creat…
  - [Active Record Migrations](https://guides.rubyonrails.org/active_record_migrations.html)
  - [Migrations](https://www.theodinproject.com/lessons/ruby-on-rails-migrations)
  - [How to create Active Record migrations in Ruby on Rails](https://learnetto.com/tutorials/how-to-create-active-record-migrations-in-ruby-on-rails)
  - +2 more
- **MariaDB Support in Rails**
  - MariaDB is an open-source relational database management system (RDBMS) that is a popular fork of MySQL. Rails applications can connect to and interact with MariaDB databases usin…
  - [Configuring a MySQL or MariaDB Database](https://guides.rubyonrails.org/configuring.html#configuring-a-mysql-or-mariadb-database)
  - [Connector/Ruby Guide](https://mariadb.com/docs/connectors/connectors-quickstart-guides/connector-ruby-guide)
  - [Howto Set Up MariaDB For Rails Development](https://myrtana.sk/articles/howto-set-up-mariadb-for-rails-development)
- **Transactions**
  - Transactions are a sequence of operations performed as a single logical unit of work. They ensure data integrity by treating a series of database operations as an "all or nothing"…
  - [Active Record Transactions](https://api.rubyonrails.org/classes/ActiveRecord/Transactions/ClassMethods.html)
  - [What Is A Transaction?](https://www.honeybadger.io/blog/database-transactions-rails-activerecord/)
  - [Rails transactions: The Complete Guide](https://medium.com/@kristenrogers.kr75/rails-transactions-the-complete-guide-7b5c00c604fc)
  - +2 more

## 9. Action Views

Action View is the view component of the Ruby on Rails framework. It's responsible for rendering the user interface, typically in HTML, but also in other formats like XML or JSON. It handles tasks such as template rendering, layout management, and helper meth…

  - [Action View Overview](https://guides.rubyonrails.org/action_view_overview.html)
  - [Views](https://www.theodinproject.com/lessons/ruby-on-rails-views#introduction)
  - [Rails Views — The V in MVC](https://medium.com/@tafby88/rails-views-the-v-in-mvc-71e04d017791)
  - [Action View in Rails](https://www.youtube.com/watch?v=n2X_75Jja1A)

- **Rendering Views**
  - Rendering views in Ruby on Rails involves generating HTML (or other formats) to be displayed to the user. This process typically uses templates written in ERB or other templating…
  - [Layouts and Rendering in Rails](https://guides.rubyonrails.org/layouts_and_rendering.html)
- **Layouts and Yield in Rails Views** `(layout)`
  - Layouts provide a consistent structure for your application's views. They are templates that define the overall look and feel of a page, including elements like headers, footers,…
  - [Structuring Layouts](https://guides.rubyonrails.org/layouts_and_rendering.html#structuring-layouts)
  - [Ruby on Rails - Layouts](https://www.tutorialspoint.com/ruby-on-rails/rails-layouts.htm)
  - [How Layouts Work in Rails](https://railsdesigner.com/rails-layouts/)
  - +1 more
- **ViewComponent** `(layout)`
  - ViewComponent is a framework for building reusable, testable & encapsulated UI components in Ruby on Rails. It encourages a component-based architecture within your Rails applicat…
  - [ViewComponent](https://viewcomponent.org/)
  - [view_component](https://github.com/ViewComponent/view_component)
  - [Building reusable UI components in Rails with ViewComponent](https://www.honeybadger.io/blog/rails-viewcomponent/)
  - +2 more

## 10. Pagination

Pagination is the process of dividing content into discrete pages, allowing users to navigate through large sets of data in a more manageable way. This technique enhances user experience by preventing overwhelming amounts of information from being displayed o…

  - [Pagination in Rails from scratch (no gems)](https://dev.to/anakbns/pagination-in-rails-from-scratch-no-gems-206f)

- **Pagy**
  - Pagy is a gem in Ruby on Rails that simplifies the implementation of pagination in your web applications. It provides a fast and flexible way to divide large datasets into smaller…
  - [Pagy](https://ddnexus.github.io/pagy/)
  - [pagy](https://github.com/ddnexus/pagy)
  - [A step-by-step guide to paginate your Rails app with Pagy gem](https://medium.com/@barrosgiovanni1/a-step-by-step-guide-to-paginate-your-rails-app-with-pagy-gem-d177c42a43a6)
  - +1 more
- **Kaminari** `(layout)`
  - Kaminari is a Ruby on Rails gem that simplifies the process of adding pagination to your application. It provides an easy-to-use interface for displaying large datasets in managea…
  - [kaminari](https://github.com/kaminari/kaminari)
  - [Ruby On Rails Pagination With Kaminari](https://www.dennisokeeffe.com/blog/2022-03-02-ruby-on-rails-pagination-with-kaminari)
  - [Implementing Pagination in Rails with Kaminari](https://devcamp.com/trails/2/campsites/37/guides/implementing-pagination-rails-kaminari)
  - +1 more

## 11. Caching

Caching is a technique used to store copies of frequently accessed data in a temporary storage location, like memory, to reduce the need to retrieve the data from its source, such as a database or external API, every time it's requested. This results in faste…

  - [Caching with Rails: An Overview](https://guides.rubyonrails.org/caching_with_rails.html)
  - [An Introduction to HTTP Caching in Ruby On Rails](https://blog.appsignal.com/2024/08/14/an-introduction-to-http-caching-in-ruby-on-rails.html)
  - [Mastering Low Level Caching in Rails](https://www.honeybadger.io/blog/rails-low-level-caching/)
  - [Types of Caching in Rails](https://tadhao.medium.com/types-of-caching-in-rails-cba708aae679)
  - +2 more

*No subtopics.*

## 12. Assets Pipeline

The Assets Pipeline in Rails provides a structured way to manage and pre-process assets like stylesheets, JavaScript files, and images. It bundles, minifies, and compresses these assets to improve website performance by reducing the number of requests and the…

  - [The Asset Pipeline](https://guides.rubyonrails.org/asset_pipeline.html)
  - [The Asset Pipeline](https://www.theodinproject.com/lessons/ruby-on-rails-the-asset-pipeline)
  - [Rails Asset Pipeline](https://medium.com/@tali.scheer/rails-asset-pipeline-ab441688616a)
  - [Understanding the Asset Pipeline in Ruby on Rails](https://webcrunch.com/posts/understanding-asset-pipeline-ruby-on-rails)
  - +2 more

- **Advanced Asset Management**
  - You can use advanced asset management techniques to optimize and organize your application's assets (images, stylesheets, JavaScript files) beyond the basic functionality provided…
  - [Advanced Asset Management](https://guides.rubyonrails.org/asset_pipeline.html#advanced-asset-management)

## 13. Authentication

Authentication in Rails verifies the identity of users, ensuring they are who they claim to be before granting access to protected resources. It typically involves checking user credentials, like a username and password, against stored data to confirm their v…

  - [Authentication](https://guides.rubyonrails.org/security.html#authentication)
  - [Rails Authentication: Gems vs. Recipes vs. Generators](https://masilotti.com/rails-authentication/)
  - [Authentication and Authorization in Ruby on Rails](https://medium.com/@zachlandis91/authentication-and-authorization-in-ruby-on-rails-c44c1ccea94d)
  - [Securing your app with the default Authentication Generator | Rails 8 Unpacked](https://www.youtube.com/watch?v=4q1RWZABhKE)
  - +1 more

- **Devise**
  - Devise is a flexible authentication solution for Rails applications. It provides a complete MVC solution based on Warden that handles user registration, login, password recovery,…
  - [devise](https://github.com/heartcombo/devise)
  - [An Introduction to Devise for Ruby on Rails](https://blog.appsignal.com/2023/07/12/an-introduction-to-devise-for-ruby-on-rails.html)
  - [How To Set Up User Authentication with Devise in a Rails 7 Application](https://www.digitalocean.com/community/tutorials/how-to-set-up-user-authentication-with-devise-in-a-rails-7-application)
  - +2 more

## 14. Authorization

Authorization determines what a user is allowed to do within an application. It focuses on verifying if a user has the necessary permissions to access specific resources or perform certain actions. This process happens after authentication, which confirms the…

  - [Complete Guide To Managing User Permissions In Rails Apps](https://www.honeybadger.io/blog/complete-guide-to-managing-user-permissions-in-rails-apps/)
  - [Implementing Role-Based Access Control (RBAC) in Rails: A Comprehensive Guide](https://medium.com/@er.sumitsah/implementing-role-based-access-control-rbac-in-rails-a-comprehensive-guide-752194c8bffe)
  - [Authentication and Authorization in Ruby on Rails](https://www.shakacode.com/blog/mastering-authorization-in-rails-with-pundit/)

- **Pundit**
  - Pundit is a Ruby gem that provides a straightforward way to implement authorization in your Ruby on Rails applications. It focuses on defining authorization rules using plain Ruby…
  - [pundit](https://github.com/varvet/pundit)
  - [Mastering Authorization in Rails with Pundit](https://www.shakacode.com/blog/mastering-authorization-in-rails-with-pundit/)
  - [Pundit Gem For Authorization In Ruby On Rails 7](https://www.youtube.com/watch?v=SodfIjgcaW8)
  - +1 more
- **CanCanCan** `(layout)`
  - CanCanCan is an authorization library for Ruby on Rails applications that restricts what resources a given user is allowed to access. It provides a simple and flexible way to defi…
  - [cancancan](https://github.com/CanCanCommunity/cancancan)
  - [Rails 7 Authorization with Cancancan Gem](https://medium.com/@learnwithalfred/rails-7-authorization-with-cancancan-gem-f3a29c01b3bd)
  - [Authorization Gems in Ruby: Pundit and CanCanCan](https://blog.appsignal.com/2023/03/22/authorization-gems-in-ruby-pundit-and-cancancan.html)
  - +2 more

## 15. Logging

Logging involves recording events that occur within an application, such as user actions, errors, and system information. This recorded data is typically stored in log files, providing a valuable resource for monitoring application behavior, diagnosing issues…

  - [How to Start Logging With Ruby on Rails](https://betterstack.com/community/guides/logging/how-to-start-logging-with-ruby-on-rails/)
  - [Making the Most of Your Logs in Rails](https://blog.appsignal.com/2023/03/01/making-the-most-of-your-logs-in-rails.html)
  - [The Rails Logging Setup That Saved Me From Debugging Hell](https://bhavyansh001.medium.com/the-rails-logging-setup-that-saved-me-from-debugging-hell-97904592eceb)
  - [Debugging And Logging | Intro To Ruby On Rails 7 Part 24](https://www.youtube.com/watch?v=9rDK2rbm6DI)
  - +1 more

- **Rails Logger** `(layout)`
  - The Rails Logger is a built-in component within Ruby on Rails that provides a standardized way to record events and messages during the execution of an application. It allows deve…
  - [The Logger](https://guides.rubyonrails.org/debugging_rails_applications.html#the-logger)
  - [How to Start Logging With Ruby on Rails](https://betterstack.com/community/guides/logging/how-to-start-logging-with-ruby-on-rails/#step-6-configuring-logger)
  - [Debugging And Logging | Intro To Ruby On Rails 7 Part 24](https://www.youtube.com/watch?v=9rDK2rbm6DI)

## 16. Testing

Testing in software development involves verifying that individual units of code (unit tests) and the application as a whole (integration and system tests) function as expected. It helps ensure code quality, prevents regressions, and facilitates easier refact…

  - [Testing Rails Applications](https://guides.rubyonrails.org/testing.html)
  - [A journey towards better Ruby on Rails testing practices](https://thoughtbot.com/blog/a-journey-towards-better-testing-practices)
  - [What are all the Rails testing tools and how do I use them?](https://www.codewithjason.com/rails-testing-tools/)
  - [Testing in Ruby on Rails Applications (Unit, Integration, & Functional Tests)](https://www.youtube.com/watch?v=eXmA1vWGDfs)
  - +1 more

*No subtopics.*

## 17. Debugging

Debugging is the process of identifying and removing errors (bugs) from software. It involves systematically finding the source of a problem, understanding why it's happening, and then implementing a solution to fix it. Effective debugging relies on using too…

  - [Debugging Rails Applications](https://guides.rubyonrails.org/debugging_rails_applications.html#view-helpers-for-debugging)

- **debug** `(layout)`
  - The `debug` helper in Ruby on Rails provides a way to display the contents of a variable or object directly within your views. It's primarily used for debugging purposes, allowing…
  - [debug](https://guides.rubyonrails.org/debugging_rails_applications.html#debug)
- **Pry** `(layout)`
  - Pry is a powerful Ruby runtime developer console and alternative to `irb`. It allows you to pause your code's execution at any point, inspect variables, step through code line by…
  - [pry](https://github.com/pry/pry)
  - [How to use Pry to debug Ruby apps](https://www.honeybadger.io/blog/debugging-ruby-with-pry/)
  - [Debugging Ruby Code with Pry](https://laflamablanc.medium.com/debugging-ruby-code-with-pry-a0bf1f5e97ca)
  - +2 more

## 18. Plugins & Engines

Plugins and engines in Rails are both ways to package and reuse code, but they serve slightly different purposes. Plugins are typically smaller and used to add specific functionalities or modify existing behavior within a Rails application. Engines, on the ot…

  - [The Basics of Creating Rails Plugins](https://guides.rubyonrails.org/plugins.html)
  - [Getting Started with Engines](https://guides.rubyonrails.org/engines.html)
  - [Building Ruby on Rails engines](https://www.honeybadger.io/blog/rails-engines/)
  - [A Guide to Rails Engines in the Wild: Real World Examples of Rails Engines in Action](https://www.toptal.com/developers/ruby-on-rails/rails-engines-in-the-wild-real-world-examples-of-rails-engines-in-action)
  - +2 more

- **Minitest** `(layout)`
  - Minitest is a complete testing suite for Ruby, providing support for test-driven development (TDD), behavior-driven development (BDD), mocking, and benchmarking. It's a lightweigh…
  - [minirtest](https://github.com/minitest/minitest)
  - [Getting Started With Testing In Rails (Using Minitest and RSpec)](https://medium.com/@ethanryan/getting-started-with-testing-in-rails-using-minitest-and-rspec-113fe1f866a)
  - [Minitest vs. RSpec in Rails](https://www.honeybadger.io/blog/minitest-rspec-rails/)
  - +2 more
- **RSpec** `(layout)`
  - RSpec is a testing framework for Ruby. It provides a domain-specific language (DSL) for writing tests that are easy to read and understand. RSpec focuses on behavior-driven develo…
  - [RSpec](https://rspec.info/)
  - [rspec-rails](https://github.com/rspec/rspec-rails)
  - [Ruby on Rails Testing with RSpec: Writing your First Tests](https://medium.com/nerd-for-tech/ruby-on-rails-testing-with-rspec-writing-your-first-tests-6330920928fd)
  - +4 more
- **Factory Bot** `(layout)`
  - Factory Bot is a library for creating Ruby objects for testing purposes. It provides a simple and clean syntax for defining factories, which are blueprints for creating instances…
  - [factory_bot_rails](https://github.com/thoughtbot/factory_bot_rails)
  - [FactoryBot for Rails testing](https://www.honeybadger.io/blog/factorybot-for-rails-testing-md/)
  - [How I set up Factory Bot on a fresh Rails project](http://codewithjason.com/set-factory-bot-fresh-rails-project/)
  - +4 more
- **Capybara** `(layout)`
  - Capybara is a Ruby gem that simplifies acceptance testing for web applications. It simulates how a user interacts with your application through a browser, allowing you to write te…
  - [capybara](https://github.com/teamcapybara/capybara)
  - [Integration Testing Ruby on Rails with Minitest and Capybara](https://semaphore.io/community/tutorials/integration-testing-ruby-on-rails-with-minitest-and-capybara)
  - [A Rails testing “hello world” using RSpec and Capybara](https://www.codewithjason.com/rails-testing-hello-world-using-rspec-capybara/)
  - +2 more

## 19. Mailbox and Mailer

The Rails Mailbox and Mailer provide a structured way to handle incoming and outgoing emails. Mailers are used to compose and send emails from your application, defining email content, recipients, and headers. Mailboxes, introduced more recently, route incomi…

  - [Action Mailbox Basics](https://guides.rubyonrails.org/action_mailbox_basics.html)
  - [Action Mailer Basics](https://guides.rubyonrails.org/action_mailer_basics.html)
  - [In Depth Look At Action Mailbox](https://www.codynorman.com/ruby/action_mailbox/)
  - [Rails Mailer Tutorial](https://medium.com/@ericschwartz7/rails-mailer-tutorial-82700f6737d9)
  - +4 more

*No subtopics.*

## 20. Background Jobs in Rails

Background jobs allow you to perform time-consuming tasks outside of the main request-response cycle. This means your web application can remain responsive and quickly handle user requests, while the longer tasks are processed in the background. Rails achieve…

  - [Active Job Basics](https://guides.rubyonrails.org/active_job_basics.html)
  - [Rails Background Jobs — Reconstruct Your Application](https://medium.com/@hasnatraza.dev/rails-background-jobs-reconstruct-your-application-ccaef2860552)
  - [A Simple Guide to Background Jobs in Ruby on Rails](https://www.bluebash.co/blog/simple-guide-to-background-jobs-in-ruby-on-rails/)
  - [Manage asynchronous tasks with Solid Queue | Rails 8 Unpacked](https://www.youtube.com/watch?v=ReyKfb12EVU)
  - +1 more

*No subtopics.*

## 21. Security

Security in web applications involves protecting data and functionality from unauthorized access, use, disclosure, disruption, modification, or destruction. It encompasses various practices and techniques to ensure confidentiality, integrity, and availability…

  - [Securing Rails Applications](https://guides.rubyonrails.org/security.html)
  - [A Complete Guide to Ruby on Rails Security Measures 🛡️](https://railsdrop.com/2025/05/11/a-complete-guide-to-ruby-on-rails-security-measures/)
  - [The inadequate guide to Rails security](https://www.honeybadger.io/blog/ruby-security-tutorial-and-rails-security-guide/)
  - [Essential Security Best Practices for Ruby on Rails](https://dev.to/harsh_u115/essential-security-best-practices-for-ruby-on-rails-4d68)
  - +1 more

*No subtopics.*

## 22. Storage in Ruby on Rails

Rails itself doesn't directly manage file storage; instead, it relies on external services or libraries to handle the actual saving and retrieval of these files. This allows you to store files locally on your server, or more commonly, in cloud storage service…

  - [Active Storage Overview](https://guides.rubyonrails.org/active_storage_overview.html)
  - [Using Active Storage for Ruby on Rails](https://medium.com/@bwrosen20/using-active-storage-for-ruby-on-rails-a84991e45d93)
  - [Active Storage For File Uploads | Ruby on Rails 7 Tutorial](https://www.youtube.com/watch?v=jjjAJeWJ2xE)
  - [Active Storage in Ruby on Rails 5.2](https://www.youtube.com/playlist?list=PL3mtAHT_eRexVRWcjcqgfTvYQD2scoTlk)

*No subtopics.*

## 23. Deployment

Deployment is the process of making your Ruby on Rails application accessible to users on a live server. It involves configuring the server environment, transferring your application code, setting up databases, and ensuring the application runs smoothly and r…

  - [Deploying to Production](https://guides.rubyonrails.org/getting_started.html)
  - [Deploying with Kamal 2.0 | Rails 8 Unpacked](https://www.youhttps://www.youtube.com/watch?v=sPUk9-1WVXItube.com/watch?v=sPUk9-1WVXI)

- **Kamal**
  - Kamal is a deployment tool created by 37signals (the creators of Ruby on Rails) designed to simplify the process of deploying web applications to one or more servers. It focuses o…
  - [Kamal](https://kamal-deploy.org/)
  - [kamal](https://github.com/basecamp/kamal)
  - [Deploying a Rails 8 app with Kamal](https://community.hetzner.com/tutorials/deploy-rails-8-app-on-hetzner-with-kamal)
  - +3 more

## 24. Rails Internationalization

Internationalization (I18n) is the process of designing and developing applications that can be adapted to various languages and regions without engineering changes. It involves extracting text and other locale-specific data from the application's code and st…

  - [Rails Internationalization (I18n) API](https://guides.rubyonrails.org/i18n.html)
  - [Rails internationalization (I18n): Tutorial on Rails locales & more](https://lokalise.com/blog/rails-i18n/)
  - [A Comprehensive Guide to Rails Internationalization (i18n)](https://www.honeybadger.io/blog/rails-i18n/)
  - [7 Key Best Practices for Rails Internationalization](https://phrase.com/blog/posts/rails-i18n-best-practices/)
  - +1 more

*No subtopics.*

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Your First Project

- **Creating a New Rails Application**
  - Creating a new Rails application is the initial step in starting any Rails project. It involves using the `rails new` command, which sets up the basic directory structure, configu…
- **Rails Command Line**
  - The Rails command line interface (CLI), often accessed via the `rails` command, is a powerful tool for creating, managing, and interacting with Rails applications. It provides a s…

### Directory structure

- **Rails Generators**
  - Rails Generators are powerful tools built into the Rails framework that automate the creation of files and directories needed for various parts of your application. They streamlin…
- **App Directory**
  - The `app` directory in a Rails application is the heart of your project, containing the core logic and components that define its behavior. It's where you'll find the code respons…
- **bin Directory**
  - The `bin` directory in a Rails application contains executable scripts that are specific to your application. These scripts are typically used for tasks like starting the server,…
- **Config Directory**
  - The `config` directory in a Rails application houses configuration files that control various aspects of the application's behavior. These files define database connections, routi…
- **db**
  - The `db` directory in a Rails application houses everything related to your database. It contains files for database schema definition, migrations, and seed data. This directory i…
- **Gemfile**
  - The Gemfile is a file in the root directory of a Ruby on Rails application that specifies the gem dependencies required for the project. It uses Ruby's syntax to list the gems and…
- **Public Directory**
  - The `public` directory in a Ruby on Rails application serves as the root directory for all static assets that are directly accessible by web browsers. It holds files like HTML, CS…

### Routing

- **RESTful Routes**
  - RESTful routes provide a standardized way to map HTTP verbs (GET, POST, PUT, DELETE) to controller actions, representing Create, Read, Update, and Delete (CRUD) operations on reso…
- **Nested Routes**
  - Nested routes allow you to define hierarchical relationships between resources in your application's URLs. This means you can represent parent-child relationships, such as comment…

### Supported DBs

- **Basic Queries in Active Record**
  - Active Record provides a powerful and intuitive interface for interacting with databases in Rails applications. Basic queries allow you to retrieve data from your database tables…
- **Active Record Conditions**
  - Active Record conditions are used to specify criteria for retrieving data from a database table. They allow you to filter records based on specific attributes and values, enabling…
- **Ordering**
  - Ordering in Active Record allows you to specify the sequence in which records are retrieved from the database. This is achieved by using the `order` method, which accepts either a…
- **Joins in Active Record**
  - Joins in Active Record allow you to combine data from multiple database tables based on related columns. This is essential for retrieving information that spans across different t…
- **Aggregations**
  - Aggregations in Active Record allow you to derive summary information from your database records. This involves performing calculations like finding the average, minimum, maximum,…
- **Scopes**
  - Scopes in Rails models are pre-defined database queries that you can reuse throughout your application. They allow you to encapsulate common query logic, making your code cleaner,…
- **Raw SQL in Active Record**
  - Active Record typically provides an abstraction layer for database interactions, allowing you to work with objects and methods instead of writing SQL queries directly. However, so…
- **Query Optimization**
  - Query optimization focuses on improving the efficiency of database queries to reduce execution time and resource consumption. This involves techniques like eager loading to minimi…
- **SQLite in Rails**
  - SQLite is a lightweight, file-based database engine. It requires no separate server process and stores the entire database in a single file on disk. This makes it a convenient cho…
- **MySQL in Rails**
  - MySQL is a popular open-source relational database management system (RDBMS). In a Ruby on Rails application, MySQL serves as a persistent data store for your application's inform…

### Views

- **ERB Templates**
  - ERB (Embedded Ruby) templates are a core component of Rails views, allowing you to embed Ruby code directly within your HTML markup. This enables dynamic content generation, where…
- **Phlex**
  - Phlex is a Ruby library for building HTML views with a Ruby syntax. It offers a component-based approach, allowing developers to define reusable UI elements as Ruby classes. This…
- **Partials**
  - Partials are reusable snippets of view code that can be rendered within other views. They help to keep your views organized and DRY (Don't Repeat Yourself) by extracting common UI…

### Forms

- **form_with**
  - `form_with` is a helper method used to create HTML forms. It simplifies the process of generating the necessary HTML tags for form elements, handling attributes like the form's ac…
- **form_for**
  - `form_for` is a helper method in Ruby on Rails that simplifies the creation of HTML forms. It automatically generates the necessary HTML tags and attributes for creating forms tha…
- **Form Elements**
  - Form elements are the individual components within an HTML form that allow users to input data. These elements include text fields, text areas, checkboxes, radio buttons, select b…
- **Nested Forms**
  - Nested forms allow you to manage associated models directly within a parent form. This means you can create, update, and delete records of related models on the same page as the p…
- **Form Validation**
  - Form validation is the process of ensuring that the data submitted through a form meets specific requirements before it's saved to the database. This helps prevent errors, maintai…

### Other side boxes

- **Helpers**
  - Helpers in Rails are methods that you can use in your views to encapsulate complex logic, format data, or generate HTML. They promote code reusability and keep your views clean an…

## Needs a human look

- only 90% of content items matched to graph nodes
- 9 archived items could not be placed

## Unplaced archived items

- CanCanCan (`0dPBO4cZFWvE3rSHEW1OJ`): no matching graph node
- Log Levels (`1KGuLLxZ-2ghim7ge2ACN`): no matching graph node
- Engines (`D_LyvlDwKSzvnSWCpR00D`): no matching graph node
- CSRF Protection (`VlQis-Wkahd1E1aM1ZP2E`): no matching graph node
- Accessibility (`dvL7HRXMqs2NOuTtfHeXM`): no matching graph node
- OmniAuth (`mRdKPWMxzEacPOA8j-SoH`): no matching graph node
- Dynamic Finders (`p8bkCtZkgdkh3G_d7fvmt`): no matching graph node
- Pagination (`txrWW1OlBZP-uiUKSMupo`): no matching graph node
- Better Errors (`yUwMPqnV5ZqV7eCL0bkfs`): no matching graph node
