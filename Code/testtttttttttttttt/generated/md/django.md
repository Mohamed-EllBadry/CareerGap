# Django

**Track:** `django`
**Type:** skill
**Source stats:** 113 content boxes, 31 content edges, 6 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Virtual Environments

Virtual environments are isolated spaces on your computer that contain specific versions of Python and its packages. This allows you to manage dependencies for different projects separately, preventing conflicts that can arise when projects require different…

  - [How to Activate Your Django Virtual Environment](https://www.freecodecamp.org/news/how-to-activate-your-django-virtual-environment/)
  - [Django - Create Virtual Environment](https://www.w3schools.com/django/django_create_virtual_environment.php)
  - [Setting up a Django development environment](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/development_environment)
  - [How to Install Django in Virtual Environment in VSCode (2024)](https://www.youtube.com/watch?v=EjIoERmeVE8)

*No subtopics.*

## 2. Installing Django

Installing Django involves setting up the Django package on your system so you can start developing web applications. This typically involves using a package installer like pip to download and install the necessary files and dependencies. Once installed, you…

  - [How to install Django](https://docs.djangoproject.com/en/6.0/topics/install/)
  - [How to get Django](https://www.djangoproject.com/download/)
  - [Django Getting Started](https://www.w3schools.com/django/django_getstarted.php)
  - [How To Install Django For Python 3.11.3 | PIP and Django on Windows 10/11 | Django Tutorials](https://www.youtube.com/watch?v=Uq7TkegTXRU)

*No subtopics.*

## 3. Introduction

Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It takes care of much of the hassle of web development, so you can focus on writing your app without needing to reinvent the wheel. Django follows the m…

  - [Python Django 101](https://www.simplilearn.com/free-python-django-course-skillup)
  - [Django Docs](https://docs.djangoproject.com/en/)
  - [Django Introduction](https://www.w3schools.com/django/django_intro.php)
  - [Django Crash Course – Python Web Framework](https://www.youtube.com/watch?v=0roB7wZMLqI)

- **How the Web Works**
  - The web operates through a client-server model where a client (like a web browser) sends a request to a server, and the server processes that request and sends back a response. Th…
  - [Introduction to the Internet](https://roadmap.sh/guides/what-is-internet)
  - [How does the Internet Work?](https://cs.fyi/guide/how-does-internet-work)
  - [How does the Internet work? | MDN Dcos](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/How_does_the_Internet_work)
  - +1 more
- **Web Frameworks**
  - Web frameworks provide a structure and set of tools to streamline the development of web applications. They handle common tasks like routing URLs, managing sessions, interacting w…
  - [Web Frameworks: All You Should Know About](https://www.browserstack.com/guide/web-development-frameworks)
  - [What is a web development framework (WDF)?](https://www.techtarget.com/searchcontentmanagement/definition/web-development-framework-WDF)
  - [hat Is a Framework in Programming? | Why Is It Useful?](https://www.youtube.com/watch?v=BfhSoFARn6w)
- **The MCV Model**
  - The Model-View-Controller (MVC) architectural pattern separates an application into three interconnected parts. The Model manages data and business logic, the View displays data t…

## 4. Projects & Apps

In Django, a project is a collection of settings and configurations for a particular website or web application. An app, on the other hand, is a modular, reusable component that performs a specific function within that project, like handling user authenticati…

  - [Writing your first Django app, part 1](https://docs.djangoproject.com/en/6.0/intro/tutorial01/)
  - [Django Create Project](https://www.w3schools.com/django/django_create_project.php)
  - [How to Create First Django Project in Visual Studio Code (2024)](https://www.youtube.com/watch?v=fxcOtcYYqA0)

*No subtopics.*

## 5. Running Your Django Project

Running a Django project involves starting a local development server that allows you to view and interact with your web application in a browser. This server listens for incoming requests and serves the appropriate content, enabling you to test and debug you…

  - [Writing your first Django app, part 1](https://docs.djangoproject.com/en/6.0/intro/tutorial01/)
  - [Django Create Project](https://www.w3schools.com/django/django_create_project.php)
  - [How to Start a Django Project and Run the Development Server](https://www.youtube.com/watch?v=PBh6XkFobes)
  - [How to Create First Django Project in Visual Studio Code (2024)](https://www.youtube.com/watch?v=fxcOtcYYqA0)

*No subtopics.*

## 6. Request-Response Flow in Django

The request-response flow describes how a web application handles incoming requests from users and generates appropriate responses. When a user interacts with a website (e.g., clicks a link or submits a form), their browser sends a request to the server. The…

  - [Request and response objects](https://docs.djangoproject.com/en/6.0/ref/request-response/)
  - [Django Request-Response Cycle?](https://medium.com/@developerstacks/django-request-response-cycle-7165167f54c5)
  - [Django Request Life Cycle Explained](https://dev.to/nilebits/django-request-life-cycle-explained-ci6)
  - [Python Django Course | Understanding the Django Request Response Cycle](https://www.youtube.com/watch?v=9X83BZ1cF7o)

- **Reverse URL** `(layout)`
  - Reverse URL resolution is the process of generating URLs from their names and arguments, instead of hardcoding them directly into your templates or views. This allows you to make…
  - [Reverse resolution of URLs](https://docs.djangoproject.com/en/6.0/topics/http/urls/#reverse-resolution-of-urls)
  - [Django Reverse](https://www.scaler.com/topics/django/django-reverse/)
  - [45 - Django URLs Reverse - Python & Django 3.2 Tutorial Series](https://www.youtube.com/watch?v=rm2YTMc2s10)

## 7. Views

Views are functions or classes in Django that take a web request and return a web response. They act as the intermediary between the model (data) and the template (presentation), processing user requests, retrieving data from the database, and rendering the a…

  - [Views](https://docs.djangoproject.com/en/6.0/topics/http/views/)
  - [Django Views](https://www.w3schools.com/django/django_views.php)
  - [Django Views — The Right Way¶](https://spookylukey.github.io/django-views-the-right-way/)
  - [Django Tutorial #3 - URLs and Views](https://www.youtube.com/watch?v=TblSa29DX6I)

- **Function-Based Views**
  - Function-based views in Django are Python functions that take a web request and return a web response. They are a simple and direct way to handle HTTP requests and generate the ap…
  - [Writing views](https://docs.djangoproject.com/en/6.0/topics/http/views/#a-simple-view)
  - [Django Functional Based Views](https://medium.com/@rkiptoo5244/django-functional-based-views-37c1d560d154)
  - [Class-based vs Function-based Views in Django](https://testdriven.io/blog/django-class-based-vs-function-based-views/)
  - +1 more
- **Class-Based Views**
  - Class-based views (CBVs) in Django are an alternative way to implement views using Python classes instead of functions. They provide a structured and reusable approach to handling…
  - [Class-based views](https://docs.djangoproject.com/en/6.0/topics/class-based-views/)
  - [What Are Django Class-Based Views (CBVs) & its Advantages in 2024](https://www.horilla.com/blogs/what-are-django-class-based-views-cbvs-and-its-advantages/)
  - [Python super() and init: Multiple Inheritance Guide](https://roadmap.sh/python/super-init)
  - +1 more
- **Generic Views**
  - Generic views in Django are pre-built views that handle common web development tasks, like displaying a list of objects, creating new objects, or updating existing ones. They redu…
  - [Built-in class-based generic views](https://docs.djangoproject.com/en/6.0/topics/class-based-views/generic-display/)
  - [Django Class-Based Views vs Generic Class-Based Views](https://medium.com/@ashishpandey2062/django-class-based-views-vs-generic-class-based-views-2ce548c073db)
  - [Class-Based Generic Views in Django](https://thoughtbot.com/blog/class-based-generic-views-in-django)
  - +1 more

## 8. Customizing Views

Customizing views in Django involves modifying the default behavior of view functions or classes to suit specific application needs. This can include adding extra context data, altering the template used for rendering, or overriding methods in class-based vie…

  - [View decorators](https://docs.djangoproject.com/en/6.0/topics/http/decorators/)
  - [An Introduction to Django Views](https://blog.jetbrains.com/pycharm/2025/01/django-views/)
  - [Customising Django’s Class-based view.](https://medium.com/@krystianmaccs_66962/customising-djangos-class-based-view-e2ed0312a037)
  - [How to Create Custom Views in Python Django | Step-by-Step Tutorial](https://www.youtube.com/watch?v=ZigbVn5gKZA)

*No subtopics.*

## 9. Templates

Templates are text files that separate the presentation of your application from its Python code. They contain placeholders (variables) and logic (template tags) that are evaluated when the template is rendered, dynamically generating HTML or other text-based…

  - [Templates](https://docs.djangoproject.com/en/6.0/topics/templates/)
  - [The Ultimate Guide to Django Templates](https://blog.jetbrains.com/pycharm/2025/02/the-ultimate-guide-to-django-templates/)
  - [Django Templates](https://www.w3schools.com/django/django_templates.php)
  - [Django Tutorial - Templates & Custom HTML](https://www.youtube.com/watch?v=b0CgA_Ap_Mc)

*No subtopics.*

## 10. DTL Syntax

The Django Template Language (DTL) syntax defines how dynamic content and logic are embedded within HTML templates. It uses tags, variables, and filters to render data from the Django backend into the final HTML output displayed to the user. These elements al…

  - [The Django template language](https://docs.djangoproject.com/en/6.0/ref/templates/language/)
  - [Django - Template System](https://www.tutorialspoint.com/django/django_template_system.htm)
  - [#5 Django tutorials | Django Template Language | DTL](https://www.youtube.com/watch?v=GNlIe5zvBeQ)

- **Templates** `(layout)`
  - The `templates` folder in a Django project is where you store your HTML files. These HTML files define the structure and content of your web pages. Django uses a template engine t…
  - [Templates](https://docs.djangoproject.com/en/6.0/topics/templates/)
  - [The Ultimate Guide to Django Templates](https://blog.jetbrains.com/pycharm/2025/02/the-ultimate-guide-to-django-templates/)
- **Variables in Django Templates** `(layout)`
  - Variables in Django templates are placeholders that get replaced with actual values when the template is rendered. They allow you to dynamically display data from your Django view…
  - [Variables](https://docs.djangoproject.com/en/6.0/ref/templates/language/#variables)
  - [Django Template Variables](https://www.w3schools.com/django/django_template_variables.php)
  - [Passing Variables to a Template with Django](https://www.youtube.com/watch?v=wkTE2QvzSmc)
- **Filters & Custom Filters** `(layout)`
  - Filters in Django Template Language (DTL) are used to modify the output of variables. They are applied using a pipe `|` symbol and can perform various transformations like changin…
  - [Filters](https://docs.djangoproject.com/en/6.0/ref/templates/language/#filters)
  - [Built-in template tags and filters](https://docs.djangoproject.com/en/6.0/ref/templates/builtins/)
  - [filter Template Tag](https://www.w3schools.com/django/ref_tags_filter.php)
  - +1 more

## 11. Template Inheritance

Template inheritance in Django allows you to build a base "skeleton" template that contains all the common elements of your site (like the header, footer, and navigation). Child templates can then extend this base template and override specific blocks of cont…

  - [Template Inheritance](https://docs.djangoproject.com/en/6.0/ref/templates/language/#id1)
  - [Understanding Django template inheritance](https://dev.to/doridoro/understanding-django-template-inheritance-d8c)
  - [extends Template Tag](https://www.w3schools.com/django/ref_tags_extends.php)
  - [Django Template Inheritance Explained](https://www.youtube.com/watch?v=mxbzt7wodAs)

*No subtopics.*

## 12. Models

Models are Python classes that represent database tables. Each model attribute represents a database field. Django uses these models to interact with the database, allowing you to create, read, update, and delete data without writing raw SQL queries. They def…

  - [Models](https://docs.djangoproject.com/en/6.0/topics/db/models/)
  - [Django Models](https://www.w3schools.com/django/django_models.php)
  - [Django Tutorial Part 3: Using models](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Models)
  - [Django Models | Crash Course | Field Types, Connections, and Model Functions](https://www.youtube.com/watch?v=RbJOmgTX63M)

- **Custom Fields**
  - Custom fields in Django allow you to define your own field types beyond the standard ones provided by Django, such as CharField, IntegerField, and DateTimeField. This is useful wh…
  - [How to create custom model fields](https://docs.djangoproject.com/en/6.0/howto/custom-model-fields/)
  - [Django: using custom classes for model fields](https://medium.com/@luccascorrea/django-using-custom-classes-for-model-fields-38e58914ba5c)
  - [How to Create Custom Model Fields in Django \[2024\]](https://www.horilla.com/blogs/how-to-create-custom-model-fields-in-django/)
  - +1 more

## 13. Model Relationships

Model relationships in Django define how different models (database tables) are connected. These relationships allow you to link related data, such as a blog post belonging to a specific author or a customer having multiple orders. Django provides different t…

  - [Relationships](https://docs.djangoproject.com/en/6.0/topics/db/models/#relationships)
  - [Examples of model relationship API usage](https://docs.djangoproject.com/en/6.0/topics/db/examples/)
  - [How to Define Relationships Between Django Models](https://www.freecodecamp.org/news/django-model-relationships/)
  - [Understanding Django Model Relationships](http://youtube.com/watch?v=2KqhBkMv7aM)

*No subtopics.*

## 14. Model Methods

Model methods are functions you define within a Django model class to add custom behavior to individual model instances. These methods allow you to encapsulate logic related to a specific object, such as calculating derived values, performing data manipulatio…

  - [Model methods](https://docs.djangoproject.com/en/6.0/topics/db/models/#model-methods)
  - [An Overview of Django Model Methods in 2023](https://www.horilla.com/blogs/an-overview-of-django-model-methods-in-2023/)
  - [Django Model Properties & Methods | @property decorator | get_absolute_url() method](https://www.youtube.com/watch?v=PgHaH8tGdWw)
  - [Django Tutorial #11 - Model Methods](https://www.youtube.com/watch?v=ERCt6HUcaFw)

*No subtopics.*

## 15. Model Inheritance

Model inheritance in Django allows you to create new models that inherit fields and behaviors from existing models. This promotes code reuse and helps establish relationships between different data entities in your application. By inheriting from a base model…

  - [Model inheritance](https://docs.djangoproject.com/fr/2.2/topics/db/models/#model-inheritance)
  - [Understanding Django-Advanced Model Inheritance.](https://foysalff.medium.com/understanding-django-model-inheritance-b0c38588ebb4)
  - [Django Model Inheritance](https://dev.to/highcenburg/django-model-inheritance-4f3p)
  - [Django Model Inheritance Options Introduction - ORM Part-9](https://www.youtube.com/watch?v=4Xag2FzmN60)

- **Querying Data with Django ORM** `(layout)`
  - The Django ORM (Object-Relational Mapper) provides a powerful and convenient way to interact with your database. Instead of writing raw SQL queries, you use Python code to retriev…
  - [Making Queries](https://docs.djangoproject.com/en/6.0/topics/db/queries/#retrieving-objects)
  - [An introduction to the Django ORM](https://opensource.com/article/17/11/django-orm)
  - [Django ORM Mastery Series](https://www.youtube.com/playlist?list=PLOLrQ9Pn6cazjoDEnwzcdWWf4SNS0QZml)
- **Create, Update, Delete Operations in Django ORM** `(layout)`
  - The Django ORM (Object-Relational Mapper) provides a high-level interface for interacting with databases. It allows you to perform CRUD (Create, Read, Update, Delete) operations o…
  - [Making Queries](https://docs.djangoproject.com/en/6.0/topics/db/queries/#retrieving-objects)
  - [Django Insert Data](https://www.w3schools.com/django/django_insert_data.php)
  - [Django Update Data](https://www.w3schools.com/django/django_update_data.php)
  - +1 more
- **Aggregations** `(layout)`
  - Aggregations in Django allow you to summarize data from multiple objects in your database. They compute a single summary value (like average, sum, or count) for a group of objects…
  - [Aggregation](https://docs.djangoproject.com/en/6.0/topics/db/aggregation/)
  - [QuerySets and aggregations in Django](https://blog.logrocket.com/querysets-and-aggregations-in-django/)
  - [Django Annotate and aggregate explained](https://coffeebytes.dev/en/django/django-annotate-and-aggregate-explained/)
  - +1 more
- **Filtering and Lookups in Django ORM** `(layout)`
  - Filtering and lookups are fundamental mechanisms within Django's Object-Relational Mapper (ORM) that allow you to precisely query your database. They enable you to retrieve specif…
  - [Field lookups](https://docs.djangoproject.com/en/6.0/topics/db/queries/#field-lookups)
  - [How to write custom lookups](https://docs.djangoproject.com/en/6.0/howto/custom-lookups/)
  - [filter()](https://docs.djangoproject.com/en/6.0/ref/models/querysets/#django.db.models.query.QuerySet.filter)
  - +1 more
- **Raw SQL Queries** `(layout)`
  - Raw SQL queries in Django allow you to bypass the Django ORM and write SQL statements directly. This is useful when you need to optimize performance, access database-specific feat…
  - [Performing raw SQL queries](https://docs.djangoproject.com/en/6.0/topics/db/sql/)
  - [Django Running Raw Queries](https://www.scaler.com/topics/django/django-running-raw-queries/)
  - [Django ORM - Performing raw SQL queries](https://www.youtube.com/watch?v=iWDvsMOngxk)

## 16. Database Setup in Django

Setting up the database in Django involves configuring your project to connect to and interact with a specific database management system (DBMS). This process includes specifying the database type (e.g., PostgreSQL, MySQL, SQLite), providing connection detail…

  - [Visit the Dedicated SQL Roadmap](https://roadmap.sh/sql)
  - [Databases](https://docs.djangoproject.com/en/6.0/ref/databases/)
  - [Writing your first Django app, part 2](https://docs.djangoproject.com/en/6.0/intro/tutorial02/)
  - [Django Tutorial #4 - Database Setup](https://www.youtube.com/watch?v=DZVFgMSyRXI)

*No subtopics.*

## 17. Migrations

Migrations are Django's way of propagating changes you make to your models (like adding a field, deleting a model, etc.) into your database schema. They are essentially files that contain instructions on how to modify your database to match your model definit…

  - [Migrations](https://docs.djangoproject.com/en/6.0/topics/migrations/)
  - [Migration Operations](https://docs.djangoproject.com/en/6.0/ref/migration-operations/)
  - [Mastering Django Migrations: A Complete Beginner’s Guide](https://medium.com/simform-engineering/mastering-django-migrations-a-complete-beginners-guide-a50d29924c7c)
  - [Django - What are migrations - actually? Introduction to migrations and the Django database](https://www.youtube.com/watch?v=N4gjiJumTZg)

*No subtopics.*

## 18. Django ORM

The Django ORM (Object-Relational Mapper) is a powerful tool that enables developers to interact with databases using Python code, eliminating the need to write raw SQL queries. It acts as an abstraction layer, translating Python objects into database queries…

  - [Making queries](https://docs.djangoproject.com/en/6.0/topics/db/queries/)
  - [An introduction to the Django ORM](https://opensource.com/article/17/11/django-orm)
  - [Understanding Django ORM (Object-Relational Mapping)](https://medium.com/django-unleashed/understanding-django-orm-object-relational-mapping-16f3c29db7d7)
  - [Django ORM Deep Dive](https://www.youtube.com/watch?v=EsBqIZmR2Uc&list=PL-2EBeDYMIbQXKsyNweppuFptuogJe2L-)

*No subtopics.*

## 19. Static Files

Static files in web development refer to the unchanging assets that make up the user interface of a website, such as images, CSS stylesheets, JavaScript files, and fonts. These files are served directly to the user's browser without requiring any server-side…

  - [How to manage static files (e.g. images, JavaScript, CSS)](https://docs.djangoproject.com/en/6.0/howto/static-files/)
  - [Working with Static and Media Files in Django](https://testdriven.io/blog/django-static-files/)
  - [Django - Add Static File](https://www.w3schools.com/django/django_add_static_files.php)
  - [Django Tutorial #8 - Static Assets](https://www.youtube.com/watch?v=kJJx77PYMFA)

- **Whitenoise**
  - Whitenoise is a library that allows your web application to serve static files directly from its own WSGI server. This means you don't need to rely on a separate web server like N…
  - [WhiteNoise Docs](https://whitenoise.readthedocs.io/en/stable/index.html)
  - [whitenoise](https://pypi.org/project/whitenoise/)
  - [Django - Installing WhiteNoise](https://www.w3schools.com/django/django_static_whitenoise.php)
  - +1 more

## 20. Pagination

Pagination divides large datasets into smaller, discrete pages, improving user experience and server performance. In Django, this is typically used when displaying a large number of objects, such as blog posts or product listings. Instead of loading all items…

  - [Pagination](https://docs.djangoproject.com/en/6.0/topics/pagination/)
  - [Paginator](https://docs.djangoproject.com/en/6.0/ref/paginator/)
  - [Pagination in Django](https://testdriven.io/blog/django-pagination/)
  - [Pagination For Django - Django Wednesdays #18](https://www.youtube.com/watch?v=N-PB-HMFmdo)

*No subtopics.*

## 21. Message Framework

The message framework in Django provides a way to deliver one-time notification messages, also known as "flash messages," to users. These messages are typically used to provide feedback about the outcome of an action, such as a successful form submission or a…

  - [The messages framework](https://docs.djangoproject.com/en/6.0/ref/contrib/messages/)
  - [Messages Framework](https://django-advanced-training.readthedocs.io/en/latest/features/contrib.messages/)
  - [Basics of Django Messages Framework](https://micropyramid.com/blog/basics-of-django-message-framework/)
  - [#23 Django tutorials | Passing Messages](https://www.youtube.com/watch?v=Mf_97YaUKag)

*No subtopics.*

## 22. Django Shell

The Django Shell is an interactive Python interpreter that provides direct access to your Django project's models, database, and settings. It allows you to test code snippets, query data, and perform administrative tasks without needing to run your entire app…

  - [django-admin and manage.py](https://docs.djangoproject.com/en/6.0/ref/django-admin/)
  - [Useful Features of the Django Shell](https://www.nickmccullum.com/useful-features-django-shell/)
  - [Django Models and Shell](https://medium.com/@ksarthak4ever/django-models-and-shell-8c48963d83a3)

*No subtopics.*

## 23. Middleware

Middleware is a framework of hooks into Django's request/response processing. It's a way to modify the incoming request or outgoing response at different stages of the process. Each middleware component is a class that performs a specific function, like modif…

  - [Middleware](https://docs.djangoproject.com/en/6.0/topics/http/middleware/)
  - [Middleware Componetns](https://docs.djangoproject.com/en/6.0/ref/middleware/)
  - [What is Django Middleware & Its Role in Request Processing](https://www.horilla.com/blogs/what-is-django-middleware-and-its-role-in-request-processing/)
  - [Writing Django Middleware (with tests!) | HTMX middleware | IP Blacklist middleware](https://www.youtube.com/watch?v=--ddZc39wVQ)

- **Custom Middleware**
  - Middleware in Django is a framework of hooks into Django's request/response processing. It's a way to modify the incoming request or outgoing response at various points in the pro…
  - [Understanding Django Middleware: How to Create Custom Middleware](https://medium.com/@farad.dev/understanding-django-middleware-how-to-create-custom-middleware-789744722df3)
  - [Django Custom Middleware - Tutorial With Examples](https://www.youtube.com/watch?v=ELOgWKQpxB8)
  - [Writing Django Middleware (with tests!) | HTMX middleware | IP Blacklist middleware](https://www.youtube.com/watch?v=--ddZc39wVQ)

## 24. Django Admin

Django Admin is a built-in interface in Django that allows you to easily manage your application's data. It provides a user-friendly way to create, read, update, and delete (CRUD) records in your database tables through an automatically generated web interfac…

  - [The Django admin site](https://docs.djangoproject.com/en/6.0/ref/contrib/admin/)
  - [django-admin and manage.py](https://docs.djangoproject.com/en/6.0/ref/django-admin/)
  - [Django Tutorial Part 4: Django admin site](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Admin_site)
  - [Learn Django - Admin](https://www.youtube.com/playlist?list=PLOLrQ9Pn6cazhaxNDhcOIPYXt2zZhAXKO)

- **Admin Customization**
  - Admin customization in Django refers to modifying the default appearance and functionality of the Django admin interface. This involves tailoring the admin site to better suit the…
  - [The Django admin site](https://docs.djangoproject.com/en/6.0/ref/contrib/admin/#custom-template-options)
  - [Customizing the Django Admin](https://testdriven.io/blog/customize-django-admin/)
  - [Customizing the Django Admin](https://earthly.dev/blog/customize-django-admin-site/)
  - +1 more
- **Views & ViewSets** `(layout)`
  - Views in Django REST Framework handle the logic for processing incoming web requests and returning responses, similar to regular Django views. ViewSets provide a way to group rela…
  - [Viewsets](https://www.django-rest-framework.org/api-guide/viewsets/)
  - [Tutorial 6: ViewSets & Routers](https://www.django-rest-framework.org/tutorial/6-viewsets-and-routers/)
  - [Django REST Framework Views - ViewSets](https://testdriven.io/blog/drf-views-part-3/)
  - +1 more

## 25. Authentication

Authentication is the process of verifying the identity of a user, device, or other entity attempting to access a system or resource. It confirms that someone or something is who or what they claim to be, typically by checking credentials like usernames and p…

  - [User authentication in Django](https://docs.djangoproject.com/en/6.0/topics/auth/)
  - [Django Tutorial Part 8: User authentication and permissions](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Authentication)
  - [Django Authentication Made Easy: A Complete Guide to Registration, Login, and User Management](https://dev.to/ebereplenty/django-authentication-made-easy-a-complete-guide-to-registration-login-and-user-management-2jih)
  - [Login With User Authentication - Django Wednesdays #21](https://www.youtube.com/watch?v=CTrVDi3tt8o)

- **Built-in User Model**
  - Django provides a default user model that handles common authentication tasks like user registration, login, and permission management. This model includes fields like username, p…
  - [User model](https://docs.djangoproject.com/en/6.0/ref/contrib/auth/)
  - [How to Get the User Model in Django – A Simple Guide With Examples](https://www.freecodecamp.org/news/how-to-get-user-model-in-django/)
  - [User Models](https://d-libro.com/topic/user-models/)
- **Custom User Model**
  - A custom user model in Django allows developers to define their own user model instead of using the default Django user model. This provides flexibility to include additional fiel…
  - [Customizing authentication in Django¶](https://docs.djangoproject.com/en/6.0/topics/auth/customizing/)
  - [Creating a Custom User Model in Django](https://testdriven.io/blog/django-custom-user-model/)
  - [Learn Django - Build a Custom User Model with Extended Fields](https://www.youtube.com/watch?v=Ae7nc1EGv-A)
- **Django-allauth**
  - Django-allauth is a reusable Django app that provides comprehensive social authentication, registration, account management, as well as local username/password authentication. It…
  - [django-allauth](https://allauth.org/)
  - [django-allauth Docs](https://docs.allauth.org/en/latest/)
  - [Django-allauth Tutorial](https://learndjango.com/tutorials/django-allauth-tutorial)
  - +1 more

## 26. Authorization

Authorization is the process of determining whether a user has permission to access a specific resource or perform a particular action. It focuses on verifying what an authenticated user is allowed to do within a system, ensuring that they only have access to…

  - [Permissions and Authorization¶](https://docs.djangoproject.com/en/6.0/topics/auth/default/#topic-authorization)
  - [Django Tutorial Part 8: User authentication and permissions](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Authentication)
  - [Python Django User Authorization tutorial](https://www.youtube.com/watch?v=4Ba8AtSwJwg)

- **Users & Permissions**
  - User authentication and authorization are fundamental aspects of web application security. Django provides a built-in system for managing users, groups, and permissions, allowing…
  - [Using the Django authentication system](https://docs.djangoproject.com/en/6.0/topics/auth/default/#auth-admin)
  - [Django Tutorial Part 8: User authentication and permissions](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Authentication)
  - [Django Permissions system - deep dive with Users, Groups and Permissions](https://www.youtube.com/watch?v=IF_ZpCiZKkw)

## 27. Django REST Framework

Django REST Framework is a powerful and flexible toolkit for building Web APIs. It provides a set of tools and libraries that simplify the process of creating RESTful APIs with Django, handling tasks like request parsing, serialization, authentication, and pe…

  - [Django REST framework](https://www.django-rest-framework.org/)
  - [django-rest-framework](https://github.com/encode/django-rest-framework)
  - [Django REST Framework Basics](https://testdriven.io/blog/drf-basics/)
  - [Django REST Framework - API Development with Django](https://www.youtube.com/playlist?list=PL-2EBeDYMIbTLulc9FSoAXhbmXpLq2l5t)

- **Serializers**
  - Serializers in Django REST Framework transform complex data, like querysets and model instances, into Python datatypes that can be easily rendered into JSON, XML, or other content…
  - [Serializers](https://www.django-rest-framework.org/api-guide/serializers/)
  - [Tutorial 1: Serialization](https://www.django-rest-framework.org/tutorial/1-serialization/)
  - [Serializer relations](https://www.django-rest-framework.org/api-guide/relations/)
  - +1 more
- **Routers in Django REST Framework** `(layout)`
  - Routers in Django REST Framework (DRF) provide an automated way to generate URL patterns for your API views. Instead of manually defining URLs for common API actions like listing,…
  - [Routers](https://www.django-rest-framework.org/api-guide/routers/)
  - [Django REST Framework: ViewSets and Routers Explained (Part 2)](https://medium.com/@michal.drozdze/django-rest-framework-viewsets-and-routers-explained-part-2-4d866a0ab5e1)
  - [Viewsets & Routers in Django REST Framework](https://www.youtube.com/watch?v=4MrB4IvW6Ow)

## 28. Django Ninja

Django Ninja is a web framework for building APIs with Django and Python 3.7+ with type hints. It focuses on providing a fast and efficient way to create REST APIs using standard Python type annotations for request validation, serialization, and documentation…

  - [First Steps](https://django-ninja.dev/tutorial/)
  - [django-ninja](https://github.com/vitalik/django-ninja)
  - [Django-Ninja APIs - Modern API Development in Django](https://www.youtube.com/watch?v=XqkqbsdtoMI)
  - [Django Ninja - The new DRF killer?! 🥷](https://www.youtube.com/watch?v=J44FpJ2CYnU)

*No subtopics.*

## 29. Logging

Logging in Django provides a way to record events that occur while your application is running. It allows you to track errors, warnings, and other important information, which is crucial for debugging and monitoring your application's behavior in different en…

  - [Logging](https://docs.djangoproject.com/en/6.0/topics/logging/)
  - [How to configure and use logging¶](https://docs.djangoproject.com/en/6.0/howto/logging/)
  - [The Complete Guide to Logging in Django](https://dev.to/pragativerma18/the-complete-guide-to-logging-in-django-5fde)
  - [Logging in Django and Python Applications - Handlers / Formatters / Better Stack aggregation](https://www.youtube.com/watch?v=XSwIUnGXrwY)

*No subtopics.*

## 30. Debugging

Debugging in Django involves identifying and fixing errors in your code. When your Django application isn't working as expected, debugging helps you understand why. This process typically involves using tools and techniques to inspect your code's behavior, ex…

  - [DEBUG Mode](https://docs.djangoproject.com/en/6.0/ref/settings/#std-setting-DEBUG)
  - [Writing your first Django app, part 8¶](https://docs.djangoproject.com/en/6.0/intro/tutorial08/)
  - [Mastering Django debugging: a complete guide](https://www.aubergine.co/insights/mastering-django-debugging-a-complete-guide)
  - [How To Debug a Django Application in VS CODE (Visual Studio Code)](https://www.youtube.com/watch?v=spmFjhQIKOo)

- **Error Pages**
  - Error pages in Django are what users see when something goes wrong with your website. Instead of a confusing or blank screen, Django can display informative pages that explain the…
  - [Error Views](https://docs.djangoproject.com/en/6.0/ref/views/#error-views)
  - [Django 404 (page not found)](https://www.w3schools.com/django/django_404.php)
  - [Python Django Handling Custom Error Page](https://medium.com/@yildirimabdrhm/python-django-handling-custom-error-page-807087352bea)
  - +1 more
- **Django Debug Toolbar**
  - The Django Debug Toolbar is a powerful set of panels that display various debugging information about the current request and response. It appears as a collapsible toolbar in your…
  - [Django Debug Toolbar](https://django-debug-toolbar.readthedocs.io/en/latest/)
  - [debug_toolbar](https://github.com/django-commons/django-debug-toolbar)
  - [Django Debug Toolbar: Configuration and Overview](https://medium.com/@hmbarotov/django-debug-toolbar-configuration-and-overview-97dbe8279279)
  - +1 more
- **PDB and IPDB**
  - PDB (Python Debugger) is an interactive source code debugger for Python programs. It allows you to pause your program during execution, inspect variables, step through code line b…
  - [pdb](https://docs.python.org/3/library/pdb.html)
  - [ipdb](https://pypi.org/project/ipdb/)
  - [Python Debugging With Pdb](https://realpython.com/python-debugging-pdb/)
  - +1 more
- **django-silk**
  - django-silk is a powerful profiling and inspection tool designed for the Django framework. It intercepts and stores HTTP requests and database query data, providing a real-time vi…
  - [Django Silk Docs](https://silk.readthedocs.io/en/latest/)
  - [django-silk](https://github.com/jazzband/django-silk)
  - [Profiling Django application using django-silk.](https://medium.com/@sharif-42/profiling-django-application-using-django-silk-62cdea83fb83)
  - +1 more

## 31. Django Test Framework

The Django test framework provides a structured environment for writing and running tests for Django applications. It includes tools for creating test cases, running tests, and asserting expected outcomes, ensuring that your code functions as intended and rem…

  - [Testing in Django](https://docs.djangoproject.com/en/6.0/topics/testing/)
  - [Writing and running tests](https://docs.djangoproject.com/en/6.0/topics/testing/overview/)
  - [Django Tutorial Part 10: Testing a Django web application](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Testing)
  - [Django Testing Tutorial - How To Test Your Django Applications](https://www.youtube.com/watch?v=qwypH3YvMKc&list=PLbpAWbHbi5rMF2j5n6imm0enrSD9eQUaM)

- **pytest**
  - pytest is a popular Python testing framework that simplifies writing and running tests. It offers features like auto-discovery of test functions, simple assertion syntax, extensiv…
  - [pytest-django Documentation](https://pytest-django.readthedocs.io/en/latest/)
  - [pytest](https://github.com/pytest-dev/pytest)
  - [How to Use Pytest for Unit Testing](https://www.datacamp.com/tutorial/pytest-tutorial-a-hands-on-guide-to-unit-testing)
  - +1 more
- **Celery** `(layout)`
  - Celery is a distributed task queue that allows you to run tasks asynchronously, outside of the typical request-response cycle. It's often used to handle time-consuming or resource…
  - [Celery Docs](https://docs.celeryq.dev/en/v5.5.3/index.html)
  - [Using Celery with Django](https://docs.celeryq.dev/en/v5.5.3/django/first-steps-with-django.html)
  - [The Definitive Guide to Celery and Django](http://testdriven.io/courses/django-celery/getting-started/)
  - +1 more
- **unittest & TestCase**
  - `unittest` is Python's built-in testing framework, providing a standard way to write and run tests. `TestCase` is a class within `unittest` that's used as a base class for creatin…
  - [Writing and running tests](https://docs.djangoproject.com/en/6.0/topics/testing/overview/)
  - [Django Testing with unittest](https://medium.com/@hmbarotov/django-testing-with-unittest-f797c746bfe0)
  - [Testing in Django Tutorial #3 - The Python unittest Module](https://www.youtube.com/watch?v=Ob25drPBgu0)
  - +1 more

## 32. Deployment

Deployment is the process of making your Django project accessible to users on the internet. This involves transferring your code, database, and other assets to a server, configuring the server to run your application, and ensuring that it can handle incoming…

  - [How to deploy Django](https://docs.djangoproject.com/en/6.0/howto/deployment/)
  - [Django Tutorial Part 11: Deploying Django to production](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Deployment)
  - [Python Django Tutorial: Deploying Your Application (Option #1) - Deploy to a Linux Server](https://www.youtube.com/watch?v=Sa_kQheCnds)
  - [The 4 best ways to deploy a Django application](https://www.youtube.com/watch?v=IoxHUrbiqUo)

- **Production Checklist**
  - A production checklist is a structured list of tasks and configurations that need to be verified and completed before deploying a Django application to a live, production environm…
  - [Deployment checklist](https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/)
  - [The Django Deployment Checklist: Zero to Production in 30 Minutes](https://medium.com/@anas-issath/the-django-deployment-checklist-zero-to-production-in-30-minutes-50d176a96560)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Routing Fundamentals

- **URL patterns**
  - URL patterns in Django define how URLs (web addresses) are mapped to specific views (functions that handle requests). They act like a directory, telling Django which view to execu…
- **Path Converters**
  - Path converters in Django are special strings within URL patterns that capture specific parts of the URL and pass them as arguments to your view functions. They define the type of…
- **Regex Paths**
  - Regular expression paths in Django provide a powerful and flexible way to define URL patterns. Instead of using simple string matching, you can use regular expressions to capture…
- **Named URLs**
  - Named URLs in Django provide a way to refer to your URL patterns by name instead of hardcoding the URL strings in your templates and views. This allows you to change your URL stru…
- **Routing Middleware**
  - Middleware in Django is a framework of hooks into Django's request/response processing. It's a layer of code that sits between the web server and your Django views, processing eve…

### Project Structure

- **manage.py**
  - `manage.py` is a command-line utility that's automatically created when you start a new Django project. It acts as a central point for running administrative tasks related to your…
- **settings.py**
  - `settings.py` is a crucial Python module in a Django project that contains global configurations and settings for the entire application. It defines things like database connectio…

### App Structure

- **URL Configuration in Django**
  - In a Django project, `urls.py` files are responsible for mapping URL patterns to specific views. They act as a table of contents for your website, telling Django which view functi…
- **Models.py**
  - `models.py` is a Python file within a Django app that defines the structure of your application's data. It contains classes that represent database tables, with each class attribu…
- **Views**
  - `views.py` is a Python file in a Django app that contains the logic for handling web requests and returning responses. It defines functions or classes, known as "views," that rece…
- **tests.py**
  - `tests.py` is a Python file within a Django app's directory that is dedicated to containing tests for that specific app. It allows developers to write and execute automated tests…

### Other Files

- **Django's admin.py**
  - `admin.py` is a Python file within a Django app that's responsible for configuring how your models are displayed and managed in Django's automatically generated admin interface. I…
- **Migrations**
  - Migrations in Django are a way to propagate changes you make to your models (like adding a field, deleting a model, etc.) into your database schema. They are essentially Python fi…
- **urls.py in Django Apps**
  - In Django, the `urls.py` file within an app is responsible for defining the URL patterns for that specific app. It acts as a table of contents, mapping URL paths to specific views…
- **Static Files**
  - Within a Django project, the `static` folder is where you store static files like CSS stylesheets, JavaScript files, images, and fonts. These files are essential for styling and a…
- **Media Folder**
  - The media folder in a Django project is where you store user-uploaded files like images, videos, and documents. Django doesn't automatically create this folder; you typically crea…

### Model Fields

- **ListView**
  - ListView is a type of generic view in Django that simplifies the process of displaying a list of objects from a database. It automates tasks like fetching data, paginating results…
- **DetailView**
  - DetailView is a pre-built class-based view in Django that simplifies the process of displaying the details of a single object. It automatically fetches an object from the database…
- **CreateView**
  - `CreateView` is a powerful generic class-based view in Django that simplifies the process of creating new objects in your database. It handles displaying a form for creating the o…
- **UpdateView**
  - UpdateView is a class-based view in Django that simplifies the process of creating a view to handle updating an existing model instance. It provides a pre-built structure for disp…
- **DeleteView**
  - `DeleteView` in Django is a pre-built class-based view designed to handle the deletion of a specific object from your database. It provides a structured way to present a confirmat…
- **Model Field Types**
  - Model field types define the kind of data a field in your Django model can hold, such as text, numbers, dates, or relationships to other models. Each field type corresponds to a s…
- **Field Options in Django Models**
  - Field options are attributes you can define within a Django model's field to control its behavior and characteristics. These options allow you to specify constraints, default valu…

### Supported DBs

- **Tags & Custom Tags**
  - Tags are control structures that Django's template engine uses to perform actions like looping, variable assignment, or conditional logic within templates. Custom tags allow devel…
- **For Loop in Django Templates**
  - The `for` tag in Django Template Language (DTL) provides a way to iterate over items in a list or other iterable object within your templates. It allows you to display data dynami…
- **Conditional Logic in Django Templates**
  - The `if` tag in Django Template Language (DTL) allows you to control which parts of your template are rendered based on the truthiness of a variable or expression. It evaluates a…
- **Comments in Django Templates**
  - Comments in Django Template Language (DTL) allow developers to embed explanatory notes or temporarily disable sections of template code without affecting the rendered output. Thes…
- **SQLite in Django**
  - SQLite is a self-contained, serverless, zero-configuration, transactional SQL database engine. It's embedded directly into the application, meaning it doesn't require a separate s…
- **PostgreSQL in Django**
  - PostgreSQL is an open-source, advanced relational database management system (RDBMS) known for its reliability, data integrity, and adherence to standards. It offers a wide range…
- **MySQL in Django**
  - MySQL is a popular open-source relational database management system. Django supports MySQL as one of its database backends, allowing you to store and manage your application's da…
- **MariaDB in Django**
  - MariaDB is an open-source relational database management system that is often used as a drop-in replacement for MySQL. It's known for its performance, stability, and rich feature…

### Validation

- **Django Forms Validation**
  - Form validation in Django involves verifying that the data submitted by a user through a form meets specific requirements before it's processed and saved. This ensures data integr…
- **Model Form Validation**
  - ModelForm validation in Django involves ensuring that the data entered into a form, which is directly tied to a Django model, meets specific criteria before it's saved to the data…
- **Transactions**
  - Transactions are a way to group a series of database operations into a single unit of work. This means that either all the operations within the transaction succeed, or none of th…
- **Form Validation**
  - Form validation in Django is the process of ensuring that the data submitted by a user through a form meets specific requirements before it's saved to the database. This involves…
- **Fixtures**
  - Fixtures in Django provide a way to populate your database with initial data, useful for testing, development, or providing a default dataset for your application. They are typica…
- **CSRF**
  - CSRF (Cross-Site Request Forgery) is a web security vulnerability where a malicious website tricks a user's browser into performing actions on a trusted site without the user's kn…
- **Query Optimization**
  - Query optimization is the process of improving the efficiency of database queries to reduce execution time and resource consumption. It involves analyzing queries, identifying bot…

### Logging Framework

- **Loggers**
  - Loggers are the entry points in Django's logging system that your code uses to record events. They capture messages, optionally filter them based on severity levels (like DEBUG, I…
- **Handlers**
  - Handlers in Django's logging framework determine _where_ log messages go. They act as the delivery mechanism, taking log records created by loggers and sending them to specific de…
- **Logging Filters**
  - Filters in Django's logging framework provide a way to add extra control over which log records are processed by a handler. They determine whether a specific log record should be…
- **Formatters**
  - Formatters in Django's logging framework structure log records into human-readable or machine-parseable strings. They define the layout of log messages, specifying which pieces of…

### Logging, Debugging & Testing

- **Asynchronous Django**
  - Asynchronous programming allows a program to execute multiple tasks seemingly at the same time without waiting for each task to complete before starting the next. Instead of block…
- **Caching**
  - Caching is a technique to store frequently accessed data in a temporary storage location (the cache) to speed up retrieval in the future. When data is requested, the system first…
- **Background Tasks**
  - Background tasks in Django are processes that run independently of the main web application, without blocking user requests. They are useful for handling time-consuming or resourc…

### Other side boxes

- **Localization**
  - Localization is the process of adapting a product or content to a specific target market. This involves translating text, but also adapting other elements like date formats, curre…
- **Signals**
  - Signals in Django allow certain actions to be triggered when specific events occur in your application. Think of them as a way to let different parts of your code communicate with…
