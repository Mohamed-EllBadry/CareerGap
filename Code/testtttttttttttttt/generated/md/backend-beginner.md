# Backend Beginner

**Track:** `backend-beginner`
**Type:** skill
**Variant of:** `backend`
**Source stats:** 26 content boxes, 23 content edges, 6 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Learn a Language

Web development divides into Frontend (HTML, CSS, JavaScript) and Backend Development. Backend uses server-side languages like Python, Java, or Node.js, complemented by databases, frameworks, and web servers for website functionality. Choose a language based…

- **JavaScript** *[Personal Recommendation / Opinion]*
  - JavaScript is a versatile, high-level language for web interactivity and dynamic features. Runs client-side in browsers and server-side with Node.js for full-stack development. Su…
  - [Visit Dedicated JavaScript Roadmap](https://roadmap.sh/javascript)
  - [JavaScript from Beginner to Professional](https://www.gurukultti.org/admin/notice/javascript.pdf)
  - [The Modern JavaScript Tutorial](https://javascript.info/)
  - +2 more
- **Go** *[Alternative Option / Pick this or purple]*
  - Go (Golang) is Google's statically typed, compiled language combining efficiency with ease of use. Features built-in concurrency via goroutines and channels, simple syntax, fast c…
  - [Visit Dedicated Go Roadmap](https://roadmap.sh/golang)
  - [Go Reference Documentation](https://go.dev/doc/)
  - [Go by Example - annotated example programs](https://gobyexample.com/)
  - +2 more
- **Python** *[Alternative Option / Pick this or purple]*
  - Python is a popular programming language that is easy to learn and read. It is used for building web applications, analyzing data, automating tasks, and creating intelligent syste…
  - [Visit Dedicated Python Roadmap](https://roadmap.sh/python)
  - [Python](https://www.python.org/)
  - [Real Python](https://realpython.com/)
  - +1 more

## 2. Version Control Systems

Version control systems (VCS) are tools that track changes to code and files over time, enabling multiple users to collaborate on projects, maintain history, and manage different versions of codebases. They help in tracking modifications, merging changes, and…

  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [Git](https://git-scm.com/)
  - [Mercurial](https://www.mercurial-scm.org/)
  - [Subversion](https://subversion.apache.org/)
  - +2 more

- **Git** *[Personal Recommendation / Opinion]*
  - Git is a distributed version control system used to track changes in source code during software development. It enables multiple developers to collaborate on a project by managin…
  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [Learn Git with Tutorials, News and Tips - Atlassian](https://www.atlassian.com/git)
  - [Getting Started with Git and GitHub: A Complete Tutorial for Beginner](https://towardsdatascience.com/learn-basic-git-commands-for-your-data-science-works-2a75396d530d/?utm_source=roadmap&utm_medium=Referral&utm_campaign=TDS+roadmap+integration)
  - +2 more

## 3. Repo Hosting Services

Repo hosting services provide storage, management, and collaboration tools for version-controlled code repositories. Support Git, Mercurial, Subversion with features like branching, pull requests, issue tracking, code review, and CI/CD integration. Popular se…

  - [GitHub](https://github.com)
  - [GitLab](https://about.gitlab.com/)
  - [BitBucket](https://bitbucket.org/product/guides/getting-started/overview)

- **GitHub** *[Personal Recommendation / Opinion]*
  - GitHub is a web-based platform built on top of Git that provides version control, collaboration tools, and project management features for software development. It enables develop…
  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [GitHub](https://github.com)
  - [GitHub Docs](https://docs.github.com/en/get-started/quickstart)
  - +2 more

## 4. Relational Databases

Relational databases organize data into structured tables with rows and columns, using SQL for querying. Enforce data integrity through keys and constraints, handle complex queries and transactions efficiently. Examples: MySQL, PostgreSQL, Oracle. Used for st…

  - [Visit the Dedicated SQL Roadmap](https://roadmap.sh/sql)
  - [Visit the Dedicated SQL Master Course](https://roadmap.sh/courses/sql)
  - [Databases and SQL](https://www.edx.org/course/databases-5-sql)
  - [Relational Databases](https://www.ibm.com/cloud/learn/relational-databases)
  - +2 more

- **PostgreSQL** *[Personal Recommendation / Opinion]*
  - PostgreSQL is an advanced, open-source RDBMS known for robustness, extensibility, and standards compliance. Supports complex queries, custom data types, full-text search, and ACID…
  - [Visit Dedicated PostgreSQL DBA Roadmap](https://roadmap.sh/postgresql-dba)
  - [Official Website](https://www.postgresql.org/)
  - [Learn PostgreSQL - Full Tutorial for Beginners](https://www.postgresqltutorial.com/)
  - +2 more

## 5. APIs

API (Application Programming Interface) defines rules and protocols for software applications to communicate. Provides standardized access to functionalities without understanding internal workings. Includes endpoints, request methods (GET, POST, PUT), and da…

  - [Visit the Dedicated API Design Roadmap](https://roadmap.sh/api-design)
  - [Visit the Dedicated API Security Best Practices](https://roadmap.sh/api-security-best-practices)
  - [What is an API?](https://aws.amazon.com/what-is/api/)
  - [What is an API (in 5 minutes)](https://www.youtube.com/watch?v=ByGJQzlzxQg)

- **REST** *[Personal Recommendation / Opinion]*
  - REST API is an architectural style using standard HTTP methods (GET, POST, PUT, DELETE) to interact with URI-represented resources. It's stateless, requiring complete request info…
  - [What is a REST API?](https://www.redhat.com/en/topics/api/what-is-a-rest-api)
  - [Best practices for RESTful web API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
  - [Roy Fieldings dissertation chapter, Representational State Transfer (REST)](https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
  - +2 more
- **JSON APIs** *[Personal Recommendation / Opinion]*
  - JSON (JavaScript Object Notation) is an encoding scheme eliminating ad-hoc code for server communication. JSON API provides a standardized implementation for data stores and struc…
  - [JSON API](https://jsonapi.org/)
  - [JSON API Recommendations and Best Practices](https://jsonapi.org/recommendations/)
  - [JSON.org - Introducing JSON](https://www.json.org/json-en.html)
  - +2 more
- **Authentication**
  - API authentication verifies client identity to ensure only authorized access to resources. Common methods include API keys, OAuth 2.0, JWT, and basic auth. It protects data, preve…
  - [Basic Authentication](https://roadmap.sh/guides/basic-authentication)
  - [Session Based Authentication](https://roadmap.sh/guides/session-based-authentication)
  - [Token Based Authentication](https://roadmap.sh/guides/token-authentication)
  - +3 more

## 6. Caching

Caching stores frequently accessed data in faster locations to improve performance by reducing latency and server load. It operates at the browser, application, and database levels using strategies like LRU and time-based expiration. Balances speed gains with…

  - [What is Caching - AWS](https://aws.amazon.com/caching/)
  - [Caching - Cloudflare](https://www.cloudflare.com/learning/cdn/what-is-caching/)
  - [Caching Strategies and How to Choose the Right One](https://codeahoy.com/2017/08/11/caching-strategies-and-how-to-choose-the-right-one/)
  - [Top Caching Strategies Explained](https://blog.bytebytego.com/p/top-caching-strategies)
  - +2 more

- **Redis**
  - Redis is an open-source, in-memory data structure store supporting strings, lists, sets, hashes, and sorted sets. Used for caching, session management, real-time analytics, and me…
  - [Visit Dedicated Redis Roadmap](https://roadmap.sh/redis)
  - [Redis Crash Course](https://www.youtube.com/watch?v=XCsS_NVAa1g)
  - [Redis](https://redis.io/)
  - +2 more
- **JWT** `(layout)`
  - JWT (JSON Web Token) securely transmits information as JSON objects with three parts: header (token type/algorithm), payload (claims/data), and signature (integrity verification).…
  - [jwt.io Website](https://jwt.io/)
  - [What is JWT?](https://www.akana.com/blog/what-is-jwt)
  - [JWT Security Best Practices](https://curity.io/resources/learn/jwt-best-practices/)
  - +1 more

## 7. Databases

A database is a structured collection of useful data that serves as an organizational asset. A database management system (DBMS) is software designed to maintain and extract large data collections efficiently and timely.

  - [Oracle: What is a Database?](https://www.oracle.com/database/what-is-database/)
  - [Prisma.io: What are Databases?](https://www.prisma.io/dataguide/intro/what-are-databases)

- **ORMs**
  - ORM (Object-Relational Mapping) allows developers to interact with databases using object-oriented concepts. Maps database tables to classes and rows to objects, eliminating raw S…
  - [What is an ORM, how does it work, and how should I use one?](https://stackoverflow.com/a/1279678)
  - [What is an ORM](https://www.freecodecamp.org/news/what-is-an-orm-the-meaning-of-object-relational-mapping-database-tools/)
  - [Why Use an ORM?](https://www.youtube.com/watch?v=vHt2LC1EM3Q)
- **ACID**
  - ACID represents four database transaction properties: Atomicity (all-or-nothing execution), Consistency (valid state maintenance), Isolation (concurrent transaction separation), a…
  - [What is ACID Compliant Database?](https://retool.com/blog/whats-an-acid-compliant-database/)
  - [What is ACID Compliance?: Atomicity, Consistency, Isolation](https://fauna.com/blog/what-is-acid-compliance-atomicity-consistency-isolation)
  - [A Beginner's Guide to ACID and Database Transactions](https://vladmihalcea.com/a-beginners-guide-to-acid-and-database-transactions/)
  - +2 more
- **Transactions**
  - Database transactions are a series of operations executed as atomic units to ensure data integrity. Follow ACID properties: Atomicity (all-or-nothing), Consistency (valid state),…
  - [What are Transactions?](https://fauna.com/blog/database-transaction)
  - [What is a Database transaction?](https://www.youtube.com/watch?v=wHUOeXbZCYA)
  - [ACID Properties in Databases With Examples](https://www.youtube.com/watch?v=GAe5oB742dw)
- **N plus one problem**
  - The N+1 problem occurs when an application retrieves a list then performs additional queries for each item's related data. Results in inefficient query multiplication (1 + N queri…
  - [In Detail Explanation of N+1 Problem](https://medium.com/doctolib/understanding-and-fixing-n-1-query-30623109fe89)
  - [What is the N+1 Problem](https://planetscale.com/blog/what-is-n-1-query-problem-and-how-to-solve-it)
  - [Solving N+1 Problem: For Java Backend Developers](https://dev.to/jackynote/solving-the-notorious-n1-problem-optimizing-database-queries-for-java-backend-developers-2o0p)
  - +1 more

## 8. Testing

Testing systematically evaluates software functionality, performance, and quality against requirements. Includes unit, integration, system, and acceptance testing levels. Can be manual or automated to identify defects, validate features, and ensure reliable p…

  - [What is Software Testing?](https://www.guru99.com/software-testing-introduction-importance.html)
  - [Testing Pyramid](https://www.browserstack.com/guide/testing-pyramid-for-test-automation)

- **Integration Testing**
  - Integration testing verifies interactions between software components to ensure they work together correctly. Tests module communication via APIs, databases, and third-party servi…
  - [Integration Testing](https://www.guru99.com/integration-testing.html)
  - [How to Integrate and Test Your Tech Stack](https://thenewstack.io/how-to-integrate-and-test-your-tech-stack/)
  - [What is Integration Testing?](https://www.youtube.com/watch?v=kRD6PA6uxiY)
- **Unit Testing**
  - Unit testing tests individual components or units in isolation to ensure correct functionality. Focuses on the smallest testable parts like functions with predefined inputs and ex…
  - [Unit Testing](https://en.wikipedia.org/wiki/Unit_testing)
  - [What is Unit Testing?](https://www.guru99.com/unit-testing-guide.html)
  - [What is Unit Testing?](https://youtu.be/x95ez7_V7rA?si=JhCVhcEN7zZOkxdp)
- **Functional Testing**
  - Functional testing ensures software meets functional requirements through black box testing. Testers provide input and compare expected vs actual output without understanding the…
  - [What is Functional Testing?](https://www.guru99.com/functional-testing.html)
  - [Functional Testing vs Non-Functional Testing](https://www.youtube.com/watch?v=NgQT7miTP9M)
  - [Software Testing Tutorial for Beginners](https://www.youtube.com/watch?v=u6QfIXgjwGQ)
