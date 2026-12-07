# Software Design and Architecture

**Track:** `software-design-architecture`
**Type:** skill
**Source stats:** 94 content boxes, 29 content edges, 6 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Clean Code Principles

Clean code principles are guidelines for writing code that is easy to understand, maintain, and modify. These principles emphasize readability, simplicity, and reducing complexity to improve collaboration and reduce the likelihood of errors. Ultimately, the g…

  - [Introduction to Clean Code & Software Design Principles](https://workat.tech/machine-coding/tutorial/introduction-clean-code-software-design-principles-nwu4qqc63e09)

- **Meaningful Names** `(layout)`
  - You should follow the practice of giving clear and descriptive names to different components of a system, such as variables, functions, and classes. This can help to make the syst…
  - [A Guide for Naming Things in Programming](https://levelup.gitconnected.com/a-guide-for-naming-things-in-programming-2dc2d74879f8)
- **Architectural Patterns** `(layout)`
  - Architectural patterns are reusable solutions to common problems encountered during the high-level design of software systems. They provide a structural template that defines how…
  - [Overview - Architectural Pattern](https://en.wikipedia.org/wiki/Architectural_pattern)
  - [Architecture Patterns Used In Enterprise Software Development](https://www.youtube.com/watch?v=BrT3AO8bVQY)
- **Indentation and Code Style** `(layout)`
  - Indentation and code style refer to the visual layout and formatting rules applied to source code to improve its readability and consistency. This involves standardizing the use o…
  - [Clean Code – Formatting](https://www.baeldung.com/cs/clean-code-formatting)
- **Enterprise Patterns** `(layout)`
  - Enterprise Patterns are well-documented, reusable solutions to commonly occurring problems in enterprise software development. These patterns provide a vocabulary and a set of bes…
  - [Enterprise Software Architecture Patterns: An Ultimate Guide](https://www.rishabhsoft.com/blog/enterprise-software-architecture-patterns)
  - [What are Enterprise Integration Patterns?](https://www.youtube.com/watch?v=WNm3QmJadNs)
- **Keep it Small** `(layout)`
  - You should design and implement small, focused components that serve a specific purpose, rather than large, monolithic components that try to do everything. This can help to impro…

## 2. Programming Paradigms

Programming paradigms are fundamental styles or approaches used to structure and organize computer programs. Each paradigm represents a distinct way of thinking about the execution of code, dictating how developers model problems and manage the state of an ap…

  - [Overview of Programming paradigm](https://en.wikipedia.org/wiki/Programming_paradigm)

- **Structured Programming**
  - Structured programming is a programming paradigm that emphasizes the use of well-structured control flow constructs such as loops, conditionals, and subroutines. It was developed…
  - [Structured Programming Wikipedia](https://en.wikipedia.org/wiki/Structured_programming)
- **Minimize Cyclomatic Complexity** `(layout)`
  - Cyclomatic complexity measures the number of linearly independent paths through a program's source code. It's calculated based on the number of decision points (like `if`, `for`,…
  - [How to reduce cyclomatic complexity?](https://kasp9023.medium.com/how-to-make-your-code-more-readable-focus-on-the-happy-path-and-reduce-cyclomatic-complexity-66802b8897b5)
- **Functional Programming**
  - Functional programming is a programming paradigm that treats computation as the evaluation of mathematical functions and avoids changing-state and mutable data. It emphasizes the…
  - [What is Functional Programming?](https://medium.com/javascript-scene/master-the-javascript-interview-what-is-functional-programming-7f218c68b3a0)
- **Object Oriented Programming**
  - Object-oriented programming (OOP) is a programming paradigm that uses objects and classes to structure and organize code. In OOP, an object is an instance of a class, which is a t…
  - [What is Object Oriented Programming?](https://www.freecodecamp.org/news/what-is-object-oriented-programming/)

## 3. Object Oriented Programming

Object-oriented programming (OOP) is a programming paradigm that is based on the concept of "objects," which are instances of a class. In OOP, a class is a blueprint for creating objects, which have both data (attributes) and behavior (methods). The main idea…

  - [Discover Object Oriented Programming](https://opendsa.cs.vt.edu/ODSA/Books/Everything/html/IntroOO.html)
  - [Software Development Tutorial - What is object-oriented language?s](https://www.youtube.com/watch?app=desktop&v=SS-9y0H3Si8)

- **Law of Demeter** `(layout)`
  - The Law of Demeter is a design principle that restricts how objects interact with one another to reduce system coupling. It suggests that a given method should only call methods b…
  - [@Article: Law of Demeter Explained](https://en.wikipedia.org/wiki/Law_of_Demeter)
- **SOLID Principles** `(layout)`
  - SOLID is a set of five design guidelines intended to make software designs more understandable, flexible, and maintainable. These principles include the Single Responsibility Prin…
  - [Get Started with SOLID](https://www.bmc.com/blogs/solid-design-principles/)
  - [SOLID Principles](https://khalilstemmler.com/articles/tags/solid/)
  - [Tutorial - What are SOLID principle?](https://www.youtube.com/watch?v=aUCo5cy32kE)
- **Tell, Don't Ask** `(layout)`
  - Tell, don't ask is a principle that encourages object-oriented design where you tell an object to perform an action rather than asking for its internal state to make decisions you…
  - [Tell, Don't Ask](https://martinfowler.com/bliki/TellDontAsk.html)
- **DRY (Don't Repeat Yourself)** `(layout)`
  - DRY is a software development principle aimed at reducing the repetition of information and logic within a system. It suggests that every piece of knowledge or functionality shoul…
  - [Overview of Don't repeat yourself (DRY)](https://en.wikipedia.org/wiki/Don%27t_repeat_yourself)
  - [What is DRY in programming?](https://www.youtube.com/watch?v=Rv3RIc_ziOY)
- **Hollywood Principle** `(layout)`
  - The Hollywood Principle is a design strategy that dictates that high-level components should control the flow of an application while low-level components are only called upon whe…
  - [Tutorial - Hollywood Principle](https://www.youtube.com/watch?v=lRuygpsXE5s)
- **YAGNI** `(layout)`
  - YAGNI, which stands for "You Ain't Gonna Need It," is a principle in software development that suggests programmers should not add functionality until it is actually necessary. It…
  - [YAGNI (You Aren't Gonna Need It) Principle Helps in Efficiency](https://builtin.com/software-engineering-perspectives/yagni)
  - [What is YAGNI coding rule, and Why it helps?](https://www.youtube.com/watch?v=2vys1q1dKc4)

## 4. Design Principles

Design principles are guidelines for writing clean, maintainable code — with SOLID, DRY, YAGNI, and composition over inheritance among the most well-known. Applied at the module and class level, they reduce coupling, improve readability, and make the codebase…

- **Composition over Inheritance** `(layout)`
  - Composition over inheritance is a design principle that suggests achieving code reuse by assembling complex objects from simpler ones rather than inheriting behavior from a parent…
  - [Overview of Composition over Inheritance](https://en.wikipedia.org/wiki/Composition_over_inheritance)
  - [Tutorial - Composition over Inheritance](https://www.youtube.com/watch?v=wfMtDGfHWpA)
  - [Composition over Inheritance Explained by Games](https://www.youtube.com/watch?v=HNzP1aLAffM&list=PLCl5BUbK0jXt5l18S5UNAoUc4eQ2PJDye)
- **Encapsulate what varies** `(layout)`
  - Encapsulate what varies is a fundamental design principle that suggests identifying the parts of an application that are likely to change and separating them from the parts that r…
  - [What does it mean when one says “Encapsulate what varies”?](https://softwareengineering.stackexchange.com/questions/337413/what-does-it-mean-when-one-says-encapsulate-what-varies)
  - [Overview of Encapsulate What Varies](https://bootcamp.uxdesign.cc/software-design-principles-every-developers-should-know-23d24735518e)
- **Program against abstractions** `(layout)`
  - Programming against abstractions involves interacting with interfaces or abstract base classes rather than concrete implementations. This approach allows a system to remain decoup…
  - [Overview of Abstraction principle](https://en.wikipedia.org/wiki/Abstraction_principle_%28computer_programming%29)
- **Event Driven** `(layout)`
  - Event-driven architecture structures a system around the production, detection, and consumption of events, which are records of something that happened. Components react to events…
  - [Overview of Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming)
  - [What is event-driven architecture?](https://www.redhat.com/en/topics/integration/what-is-event-driven-architecture)

## 5. Design Patterns

Design patterns are reusable solutions to commonly occurring problems in software design. They represent best practices evolved over time by experienced software developers to address recurring challenges in structuring code. By providing a standardized vocab…

  - [Overview - Software Design Pattern](https://en.wikipedia.org/wiki/Software_design_pattern)
  - [Explaining, imaging and simplifying design patterns](https://refactoring.guru/design-patterns/what-is-pattern)
  - [What Are Design Patterns?](https://www.youtube.com/watch?v=BWprw8UHIzA)

- **Tests should be fast and independent** `(layout)`
  - Tests should be fast and independent refers to the practice of ensuring that a test suite executes quickly and that each individual test can run in any order without relying on th…
  - [Unit Testing Best Practices](https://martinfowler.com/articles/practical-test-pyramid.html)
  - [Test Pyramid Explained](https://martinfowler.com/bliki/TestPyramid.html)
  - [Writing Reliable Tests](https://testing.googleblog.com/2014/05/testing-on-toilet-how-much.html)
- **Organize code by actor it belongs to** `(layout)`
  - Organizing code by the actor it belongs to involves grouping components, classes, or modules based on the specific business entities or users they serve. This approach aligns the…
  - [Package by Feature vs Package by Layer](https://www.baeldung.com/java-packaging-structures)
  - [Screaming Architecture](https://blog.cleancoder.com/uncle-bob/2011/09/30/Screaming-Architecture.html)
- **Command Query Separation** `(layout)`
  - Command-Query Separation (CQS) is a software design principle that separates the responsibilities of a method or function into two categories: commands and queries. Commands are m…
  - [CQS Pattern](https://martinfowler.com/bliki/CommandQuerySeparation.html)
- **Keep it simple and refactor often** `(layout)`
  - "Keep it simple and refactor often" is a development philosophy that encourages writing straightforward, readable code and frequently improving its internal structure without chan…
  - [AHA Programming](https://kentcdodds.com/blog/aha-programming)
- **GoF Design Patterns** `(layout)`
  - GoF Design Patterns are a set of reusable solutions to common problems encountered during software design. Originally documented by the "Gang of Four" (Erich Gamma, Richard Helm,…
  - [Gangs of Four (GoF) Design Patterns](https://www.digitalocean.com/community/tutorials/gangs-of-four-gof-design-patterns)
  - [Tutorial - Builder Pattern (Gang of Four Design Patterns Series)](https://www.youtube.com/watch?v=_sa2WlAFWQos)
- **PoSA Patterns** `(layout)`
  - Pattern-Oriented Software Architecture (PoSA) patterns provide a standardized way to describe and organize recurring architectural structures and design solutions within complex s…
  - [Overview of Pattern-Oriented Software Architecture](https://en.wikipedia.org/wiki/Pattern-Oriented_Software_Architecture)
  - [POSA Pattern Examples](https://www.youtube.com/watch?v=iYNa_KcWxCU)
- **Component Principles** `(layout)`
  - Component principles are a set of guidelines used to organize software into cohesive, reusable, and decoupled modules. These principles address how to group classes and modules to…
  - [Component-Based Architecture](https://www.tutorialspoint.com/software_architecture_design/component_based_architecture.htm)
- **Policy vs Detail** `(layout)`
  - Policy and detail represent a fundamental separation between the core logic of an application and the specific implementation mechanisms that support it. Policies define the high-…

## 6. Model-Driven Design

Model-Driven Design is a software development approach that emphasizes creating rigorous, conceptual models to represent the problem domain before writing any code. By focusing on these models, developers ensure that the software structure directly reflects t…

  - [Model Driven Design – theory to practice](https://www.todaysoftmag.com/article/1529/model-driven-design-theory-to-practice)

- **Scope and Visibility** `(layout)`
  - Scope and visibility define the accessibility of variables, methods, and classes within a codebase. Scope refers to the specific region of the program where a particular identifie…
- **Interfaces** `(layout)`
  - An interface is a programming contract that defines a set of methods or properties that a class must implement without specifying how those members should function. It serves as a…
  - [Fundamental concepts: What's an Interface?](https://www.youtube.com/watch?v=o1jBgdhQsGo)
- **Domain Models** `(layout)`
  - A domain model is a conceptual representation of the real-world objects, entities, and processes that exist within a specific area of business or subject matter. It acts as a brid…
  - [Overview of Domain model](https://en.wikipedia.org/wiki/Domain_model)
  - [Domain Driven Design](https://khalilstemmler.com/articles/categories/domain-driven-design/)
- **Anemic Models** `(layout)`
  - Anemic models are domain objects that contain little or no business logic, acting primarily as simple data holders with public getters and setters. In this design, the actual beha…
  - [Overview of Anemic Domain Model](https://en.wikipedia.org/wiki/Anemic_domain_model)
- **Domain Language** `(layout)`
  - Domain language refers to a specialized vocabulary and set of terms used by developers and domain experts to describe the specific concepts, processes, and rules of a business are…
  - [Overview of Domain-specific language](https://en.wikipedia.org/wiki/Domain-specific_language)
  - [What are Domain Languages (DSLs)?](https://www.jetbrains.com/mps/concepts/domain-specific-languages/)
- **Class Variants** `(layout)`
  - Class variants are a conceptual approach within object-oriented design used to represent different forms or specialized versions of an entity while maintaining a shared core ident…
  - [Overview of Class invariant](https://en.wikipedia.org/wiki/Class_invariant)
  - [The concept of class invariant in object-oriented programming](https://arxiv.org/abs/2109.06557)
- **Layered Architectures** `(layout)`
  - Layered architecture is a design pattern that organizes a software system into distinct horizontal segments or tiers, each with a specific responsibility. In this approach, compon…
  - [Software Architecture Patterns — Layered Architecture](https://priyalwalpita.medium.com/software-architecture-patterns-layered-architecture-a3b89b71a057)
  - [5 Primary Layers in Software Architecture?](https://www.indeed.com/career-advice/career-development/what-are-the-layers-in-software-architecture)

## 7. Messaging

Messaging is a way for different parts of a distributed system to communicate by sending and receiving discrete pieces of data called messages, instead of calling each other directly. It decouples the sender from the receiver, since the sender does not need t…

  - [Architectural Styles in Software Engineering](https://shapingsoftware.com/2009/02/09/architectural-styles/)
  - [Architectural Messaging Patterns](https://www.redhat.com/architect/architectural-messaging-patterns)

- **Publish Subscribe** `(layout)`
  - Publish-subscribe is a messaging pattern where senders, called publishers, send messages to a channel or topic without knowing who will receive them. Receivers, called subscribers…
  - [Tutorial - Publish–subscribe pattern](https://en.wikipedia.org/wiki/Publish%E2%80%93subscribe_pattern)
  - [Publish-Subscribe Architecture (Explained by Example)](https://www.youtube.com/watch?v=O1PgqUqZKTA)
- **Layered** `(layout)`
  - A layered architecture organizes a system into horizontal layers, such as presentation, business logic, and data access, where each layer only communicates with the layer directly…
  - [Get started with Layered Architecture](https://cs.uwaterloo.ca/~m2nagapp/courses/CS446/1195/Arch_Design_Activity/Layered.pdf)
  - [Layered Architectures](https://www.youtube.com/watch?v=0kpTKLTx8f4)

## 8. Distributed

A distributed architecture spreads a system's components across multiple machines or networks that communicate to work as a single system. This approach improves scalability and fault tolerance, since the failure of one machine does not necessarily bring down…

  - [Overview of Distributed Architecture](https://www.tutorialspoint.com/software_architecture_design/distributed_architecture.htm)

- **Client Server** `(layout)`
  - Client-server is a distributed architecture where clients request services or resources and servers provide them over a network. The client handles the user interface and user int…
  - [Intro to Client-server Architecture](https://cs.uwaterloo.ca/~m2nagapp/courses/CS446/1195/Arch_Design_Activity/ClientServer.pdf)
- **Peer to Peer** `(layout)`
  - Peer-to-peer is a distributed architecture where each node, called a peer, acts as both a client and a server, sharing resources directly with other peers instead of relying on a…
  - [Peer to Peer Architecture](https://student.cs.uwaterloo.ca/~cs446/1171/Arch_Design_Activity/Peer2Peer.pdf)

## 9. Architectural Styles

Architectural styles are established approaches to organizing the high level structure of a software system, such as how components are distributed, how they communicate, and how they are deployed. Each style, like layered, client-server, or microservices, co…

  - [Types of Architectural Styles in Software Engineering](https://www.youtube.com/watch?v=2Pp0BcXN9YY)
  - [10 Architecture Patterns Used In Enterprise Software Development Today](https://www.youtube.com/watch?v=brt3ao8bvqy)

*No subtopics.*

## 10. Architectural Principles

Architectural principles are a set of fundamental guidelines and best practices used to inform the structural design of a software system. These rules provide a foundation for making consistent decisions regarding the organization of code, the interaction bet…

- **Coupling and Cohesion** `(layout)`
  - Coupling measures how much one module depends on another, while cohesion measures how closely the responsibilities within a single module relate to each other. Low coupling and hi…
  - [Cohesion and Coupling in Software Engineering](https://www.youtube.com/watch?v=NweTzHYBgYU)
- **Boundaries** `(layout)`
  - Boundaries define the separation between different parts of a system, marking where one component's responsibility ends and another's begins. They control how data and control flo…
  - [Boundaries in Software Architecture](https://www.open.edu/openlearn/science-maths-technology/approaches-software-development/content-section-1.1.4)

## 11. Structural

Structural architectural styles focus on how a system's components are organized internally, such as how code is divided into layers, modules, or units. They determine how responsibilities are separated within a single application, as opposed to how the appli…

- **Component Based** `(layout)`
  - Component-based architecture divides a system into independent, reusable components, each encapsulating a specific piece of functionality behind a well-defined interface. Componen…
  - [Component Based Software architecture](https://www.tutorialspoint.com/software_architecture_design/component_based_architecture.htm)
- **Monolithic** `(layout)`
  - A monolithic architecture builds an application as a single, unified codebase where all components, such as the user interface, business logic, and data access, run as one deploya…
  - [Overview of Monolithic Architecture](https://www.atlassian.com/microservices/microservices-architecture/microservices-vs-monolith)
  - [What is Monolithic architecture?](https://www.techtarget.com/whatis/definition/monolithic-architecture)
  - [What is Software Architecture? (Monolithic vs. Layered vs. Microservice)s](https://www.youtube.com/watch?v=_07NtoK-Kns)

## 12. Architectural Patterns

Architectural patterns are high-level structural templates that shape the overall organization of a system, such as layered architecture, microservices, event-driven, and serverless. They define how major components communicate and scale, and are chosen based…

- **Domain Driven Design**
  - Domain-Driven Design is an approach to software design that models the software's structure and language around the business domain it serves. It encourages close collaboration be…
  - [Modern Software Architecture (#1): Domain Driven Design](https://medium.com/modern-software-architecture/modern-software-architecture-1-domain-driven-design-f06fad8695f9)
  - [The Concept of Domain-Driven Design Explained](https://medium.com/microtica/the-concept-of-domain-driven-design-explained-3184c0fd7c3f)
  - [What is DDD (Domain-Driven Design) ?](https://www.youtube.com/watch?v=Tnecs_7OT74)
  - +1 more
- **Model View Controller**
  - Model-View-Controller (MVC) is an architectural pattern that separates the concerns of a software system into three distinct components: the model, the view, and the controller, w…
  - [MVC Framework - Introduction](https://www.tutorialspoint.com/mvc_framework/mvc_framework_introduction.htm)
  - [Tutorial - MVC Architectural Pattern](https://www.youtube.com/watch?v=e9S90R-Y24Q)
- **Microservices**
  - Microservices is an architectural pattern that is used to design software systems as a collection of small, independent, and loosely-coupled services. Each service is responsible…
  - [Brief of Microservices](https://microservices.io/patterns/microservices.html)
  - [Tutorial - Microservices Architectural Pattern](https://www.youtube.com/watch?v=8BPDv038oMI)
  - [Get started with Microservices Design Patterns](https://www.youtube.com/watch?v=xuH81XGWeGQ)
- **Blackboard Pattern**
  - The Blackboard architectural pattern is a software design pattern that allows for the creation of a centralized repository of information that can be accessed and modified by mult…
  - [Overview of Blackboard (design pattern)](https://en.wikipedia.org/wiki/Blackboard_%28design_pattern%29)
  - [Architectural Patterns: Blackboard](http://www.openloop.com/softwareEngineering/patterns/architecturePattern/arch_Blackboard.htm)
- **Microkernel**
  - A microkernel is an architectural pattern in operating system design that aims to minimize the amount of code running in kernel mode (i.e., privileged mode with direct access to h…
  - [Overview of Microkernel Architecture](https://www.oreilly.com/library/view/software-architecture-patterns/9781491971437/ch03.html)
  - [Microkernel Architectural Pattern | Software Architecture](https://www.youtube.com/watch?v=h3icQDMRLd8)
- **Serverless Architecture**
  - Serverless architecture lets developers build and run applications without managing the underlying servers, since a cloud provider automatically provisions, scales, and manages th…
  - [Serverless Architecture Patterns in AWS](https://waswani.medium.com/serverless-architecture-patterns-in-aws-edeab0e46a32)
- **Message Queues Streams**
  - Message queues and streams are infrastructure components that store and pass messages between producers and consumers, allowing them to operate independently and at different spee…
  - [System Design — Message Queues](https://medium.com/must-know-computer-science/system-design-message-queues-245612428a22)
  - [Overview of Message Queue pattern](https://badia-kharroubi.gitbooks.io/microservices-architecture/content/patterns/communication-patterns/message-queue-pattern.html)
- **Event Sourcing**
  - Event sourcing stores the state of an application as a sequence of events rather than storing only the current state. Each change to the system is captured as an immutable event,…
  - [Event Sourcing Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)
  - [Event Sourcing Example & Explained](https://www.youtube.com/watch?v=AUj4M-st3ic&list=PLThyvG1mlMzkRKJnhzvxtSAbY8oxENLUQ&ab_channel=CodeOpinion)
  - [Event Sourcing Explained Using Football](https://www.youtube.com/watch?v=xPmQxYIi5fA&list=PLCl5BUbK0jXt5l18S5UNAoUc4eQ2PJDye)
- **CQRS**
  - Command Query Responsibility Segregation, or CQRS, separates the operations that change data, called commands, from the operations that read data, called queries, often using diff…
  - [Get Started with CQRS Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)
  - [CQRS Software Architecture Pattern: The Good, Bad, and the Ugly](https://betterprogramming.pub/cqrs-software-architecture-pattern-the-good-the-bad-and-the-ugly-e9d6e7a34daf)

## 13. Enterprise Patterns

Enterprise patterns are reusable solutions to common problems found in business applications, particularly around organizing business logic and managing data access. They cover concerns such as how to represent business objects, how to move data between layer…

  - [Software Architecture Patterns in Enterprise Software](https://blog.devgenius.io/10-software-architecture-patterns-in-enterprise-software-development-fabacb5ed0c8)
  - [What are Enterprise Integration Patterns?](https://www.youtube.com/watch?v=WNm3QmJadNs)

- **DTOs**
  - The Data Transfer Object Design Pattern is one of the enterprise application architecture patterns that calls for the use of objects that aggregate and encapsulate data for transf…
  - [Data Transfer Object pattern and Mappers](https://medium.com/@abdalrhmanalkraien/data-transfer-object-pattern-and-mapper-116508bc9df0)
- **Identity Maps**
  - An identity map is a pattern that keeps track of every object loaded from a database during a single unit of work, mapping each object to its unique identifier. When the same obje…
  - [Overview of Identity map pattern](https://en.wikipedia.org/wiki/Identity_map_pattern)
  - [Tutorial - Identity Map Design Pattern](https://youtube.com/watch?v=erDxkIyNudY)
- **Use Cases**
  - A use case describes a specific interaction or process that a system supports to fulfill a user's goal, often expressed as a single class or function that orchestrates the steps n…
  - [Use Case Patterns](https://caminao.blog/how-to-implement-symbolic-representations/patterns/functional-patterns/use-case-patterns/)
- **Repositories**
  - A repository is a pattern that provides an abstraction over data storage, exposing methods to retrieve, add, update, or remove objects without exposing the details of how that dat…
  - [Introduction to Repository Design Patterns](https://cubettech.com/resources/blog/introduction-to-repository-design-pattern/)
  - [Tutorial - Repository Design Pattern](https://www.youtube.com/watch?v=mb6bwnEaZ3U)
- **Mappers**
  - A mapper converts data between two different representations, such as translating a database row into a domain object or converting a domain object into a format suitable for an A…
  - [Overview of Data Mapper Pattern](https://en.wikipedia.org/wiki/Data_mapper_pattern)
  - [Tutorial - Mappers](https://www.youtube.com/watch?v=7noMLStHcTE)
- **Transaction Script**
  - Transaction Script is a pattern used in enterprise application development that organizes business logic into a single procedural script. It is often used for simple CRUD (create,…
  - [Transaction Script Pattern](https://martinfowler.com/eaaCatalog/transactionScript.html)
  - [Tutorial - Transaction Script Design Pattern](https://www.youtube.com/watch?v=fnsU9cqcY3I)
- **Commands Queries**
  - The Command and Query Responsibility Segregation (CQRS) pattern separates operations that change a system's state, called commands, from operations that read data, called queries.…
  - [Get Started with CQRS Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)
- **Value Objects**
  - A value object is an object defined entirely by its attributes rather than by a unique identity, meaning two value objects with the same attributes are considered equal. Examples…
  - [Overview - Implement Value Objects](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/implement-value-objects)
  - [Intro to Value object](https://en.wikipedia.org/wiki/Value_object)
- **Domain Models**
  - A domain model represents the concepts, rules, and relationships of a business domain within the software, combining data and behavior into objects like entities and value objects…
  - [Overview - Domain Models](https://sparxsystems.com/enterprise_architect_user_guide/14.0/model_domains/specialized_models.html)
  - [Tutorial - Domain Model Pattern](https://www.youtube.com/watch?v=75EGANiqADw)
- **Entities**
  - An entity is an object defined by a unique identity that persists over time, even as its attributes change. Two entities with identical attributes are still considered different i…
- **ORMs**
  - An Object-Relational Mapper, or ORM, translates data between a relational database and objects in an application's code, letting developers work with database records as regular o…
  - [Why do you need an ORM?](https://enterprisecraftsmanship.com/posts/do-you-need-an-orm/)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Minimap of Topics

- **Clean Code Principles**
  - Clean code refers to code that is easy to read, understand, and modify, following practices like meaningful naming, small functions, and clear structure. It prioritizes clarity ov…
- **Programming Paradigms**
  - A programming paradigm is a fundamental style or approach to structuring and writing code, such as object-oriented, functional, or procedural programming. Each paradigm offers dif…
- **Object Oriented Programming**
  - Object-oriented programming (OOP) is a programming paradigm that is based on the concept of "objects," which are instances of a class. In OOP, a class is a blueprint for creating…
- **Design Principles**
  - Design principles are fundamental guidelines that help software engineers create systems that are maintainable, scalable, robust, and easy to understand. They represent best pract…
- **Design Patterns**
  - Design patterns are general, reusable solutions to common problems that occur when designing software at the level of individual classes and objects. They describe proven approach…
- **Architectural Principles**
  - Architectural principles refer to a set of guidelines or rules that are used to guide the design and development of a software architecture. These principles are intended to ensur…
- **Architectural Styles**
  - Architectural styles are high-level patterns that define the fundamental structure and organization of a software system. They provide a standardized way to arrange components, de…

### Other side boxes

- **Be Consistent**
  - Being consistent refers to maintaining a consistent pattern. This can include using consistent naming conventions, data structures, and interfaces throughout the system, as well a…
- **Pure Functions**
  - Pure functions are a type of function in programming where the output is solely determined by its input values, without any side effects. This means that for the same input, a pur…
- **Avoiding Nulls and Booleans as Arguments**
  - Passing null values or boolean flags into functions often leads to code that is difficult to understand and prone to errors. When a function accepts a boolean, it frequently signa…
- **Keep framework code distant**
  - Keeping framework code distant is a design practice that aims to decouple core business logic from the specific libraries or frameworks being used. It involves wrapping third-part…
- **Use Correct Constructs**
  - Using correct constructs involves selecting the most appropriate programming language features, data structures, and syntax to express a specific logic clearly and efficiently. Th…
- **SOA**
  - Service-Oriented Architecture, or SOA, structures an application as a collection of loosely coupled services that communicate over a network, typically through standardized protoc…

### Primary Principles

- **Polymorphism**
  - Polymorphism is a core principle in object-oriented programming that allows objects of different classes to be treated as instances of a common base class. It enables a single int…
- **Inheritance**
  - Inheritance is a fundamental concept in object-oriented programming (OOP) that allows a new class to inherit the properties and methods of an existing class. The class that is inh…
- **Encapsulation**
  - Encapsulation is a fundamental principle of object-oriented programming that bundles data and the methods that operate on that data into a single unit, known as a class. It restri…

### Paradigm Features

- **Abstraction**
  - Abstraction is the process of hiding complex implementation details and showing only the essential features of an object to the user. It allows developers to interact with a simpl…
- **Abstract Classes**
  - An abstract class is a restricted base class that cannot be used to create objects. It serves as a blueprint for other classes, providing a common structure by defining methods th…
- **Concrete Classes**
  - A concrete class is a blueprint in object-oriented programming that provides a complete implementation for all of its defined methods and properties. It serves as a tangible templ…
