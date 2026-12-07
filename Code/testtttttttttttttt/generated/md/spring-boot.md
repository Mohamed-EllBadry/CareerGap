# Spring Boot Developer

**Track:** `spring-boot`
**Type:** skill
**Source stats:** 46 content boxes, 32 content edges, 6 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Spring Boot is an extension of the Spring Framework that simplifies the creation of production-ready Java applications. It removes the need for manual configuration by providing sensible defaults, embedded servers, and auto-configuration based on the librarie…

  - [Spring Boot Course](https://spring.academy/courses/spring-boot)
  - [Spring Boot](https://spring.io/projects/spring-boot)
  - [Spring Boot - Introduction](https://www.tutorialspoint.com/spring_boot/spring_boot_introduction.htm)
  - [Introduction to Spring Boot](https://medium.com/adessoturkey/introduction-to-spring-boot-458cb814ec14)
  - +1 more

- **Terminology**
  - Spring Boot terminology includes core concepts such as beans, application context, dependency injection, and auto-configuration. A bean is an object managed by the Spring containe…
  - [Spring Boot](https://spring.io/projects/spring-boot)
  - [Spring Boot - Starter Guide](https://spring.io/quickstart)
- **Architecture**
  - Spring's architecture is built around a container that manages application objects, called beans, and wires their dependencies together. It follows a modular design, split into co…
  - [Spring Boot Architecture – Detailed Explanation](https://www.interviewbit.com/blog/spring-boot-architecture)
- **Why Spring**
  - Spring reduces the complexity of building Java applications by handling object creation, dependency wiring, and configuration through its container. It offers a consistent program…
  - [Why Spring?](https://spring.io/why-spring)
  - [Spring vs Spring Boot: Know The Difference](https://www.interviewbit.com/blog/spring-vs-spring-boot)
  - [A Comparison Between Spring and Spring Boot](https://www.baeldung.com/spring-vs-spring-boot)
  - +1 more
- **Configuration**
  - Spring Core Configuration is the process of configuring the Spring Framework, which involves specifying the various configuration details required for an application to function p…
  - [Spring Framework Documentation](https://docs.spring.io/spring/docs/current/spring-framework-reference/)
  - ["Spring Configuration" tutorial](https://www.baeldung.com/project-configuration-with-spring)
  - ["Spring Framework" tutorial](https://www.tutorialspoint.com/spring/index.htm)
  - +1 more
- **Dependency Injection**
  - Spring Boot uses the Spring Framework's Inversion of Control (IoC) container to manage objects and their dependencies. The IoC container is responsible for creating objects, wirin…
  - [Spring Dependency Injection](https://www.baeldung.com/spring-dependency-injection)
  - [Dependency Injection Using Spring Boot](https://medium.com/edureka/what-is-dependency-injection-5006b53af782)
  - [Understanding Dependency Injection](https://www.youtube.com/watch?v=GB8k2-Egfv0)
- **Spring IOC**
  - Spring IOC (Inversion of Control) is the principle behind Spring's container, where the framework, not the application code, controls the creation and lifecycle of objects. The co…
  - [Spring IoC, Spring Bean Example Tutorial](https://www.digitalocean.com/community/tutorials/spring-ioc-bean-example-tutorial)
  - [Intro to Inversion of Control with Spring](https://www.baeldung.com/inversion-control-and-dependency-injection-in-spring)
- **Spring AOP**
  - Spring AOP (Aspect-Oriented Programming) lets developers add behavior to existing code without changing it directly, by defining cross-cutting concerns like logging, security, or…
  - [Spring AOP Tutorial](https://www.simplilearn.com/tutorials/spring-tutorial/spring-aop-aspect-oriented-programming)
  - [AOP with Spring Framework](https://www.tutorialspoint.com/spring/aop_with_spring.htm)
  - [Spring AOP Tutorial](https://howtodoinjava.com/spring-aop-tutorial/)
- **Spring MVC**
  - Spring MVC is a web framework within Spring that follows the Model-View-Controller pattern to build web applications and REST APIs. A central component called `DispatcherServlet`…
  - [Web MVC framework](https://docs.spring.io/spring-framework/docs/3.2.x/spring-framework-reference/html/mvc.html)
  - [Spring - MVC Framework](https://www.tutorialspoint.com/spring/spring_web_mvc_framework.htm)
- **Annotations**
  - OAnnotations are metadata markers placed on classes, methods, or fields that tell Spring how to treat a piece of code, such as `@Component` to register a bean or `@Autowired` to i…
  - [Spring Annotations](https://www.digitalocean.com/community/tutorials/spring-annotations)
  - [Annotations in Spring](https://www.techferry.com/articles/spring-annotations.html)
- **Spring Bean Scope**
  - In the Spring Framework, a bean is an object that is instantiated, assembled, and managed by the Spring IoC container. One of the key features of the Spring container is its abili…
  - [Spring - Bean Scopes](https://www.tutorialspoint.com/spring/spring_bean_scopes.htm)
  - [Quick Guide to Spring Bean Scopes](https://www.baeldung.com/spring-bean-scopes)
  - [Spring Bean Scopes](https://www.digitalocean.com/community/tutorials/spring-bean-scopes)

## 2. Spring security

Spring Security is a framework for securing Java-based applications. It is a powerful and highly customizable authentication and access-control framework that can be easily integrated with a wide variety of applications, including web applications and RESTful…

  - [Spring Security](https://spring.io/projects/spring-security)
  - [Spring Security: Authentication and Authorization In-Depth](https://www.marcobehler.com/guides/spring-security)

- **Authentication**
  - Spring Security is a framework for securing Java-based applications. One of its core features is authentication, which is the process of verifying that a user is who they claim to…
  - [Spring Authentication](https://docs.spring.io/spring-security/reference/features/authentication/index.html)
  - [Spring Security Authentication](https://spring.io/projects/spring-security)
  - [Spring Security Basic Authentication](https://www.baeldung.com/spring-security-basic-authentication)
- **Authorization**
  - Spring Security supports a variety of authentication mechanisms, such as username and password authentication, OAuth2, and more. Once a user is authenticated, Spring Security can…
  - [Spring Authorization](https://docs.spring.io/spring-security/reference/servlet/authorization/index.html)
  - [Advanced authorization in Spring](https://docs.spring.io/spring-security/site/docs/5.2.11.RELEASE/reference/html/authorization.html)
  - [Spring Security: Authentication and Authorization In-Depth](https://www.marcobehler.com/guides/spring-security)
- **OAuth2**
  - Spring Security OAuth2 library provides support for both the authorization code grant type (for web apps) and the implicit grant type (for single-page apps). You can also use Spri…
  - [Securing a REST API with OAuth 2.0](https://spring.academy/courses/spring-academy-secure-rest-api-oauth2)
  - [OAuth 2 using Spring Boot](https://medium.com/@bubu.tripathy/oauth-2-using-spring-boot-99c17292f228)
  - [Spring Boot - OAuth2 with JWT](https://www.tutorialspoint.com/spring_boot/spring_boot_oauth2_with_jwt.htm)
  - +2 more
- **JWT Authentication**
  - Spring Security can be used to implement JWT Authentication and Authorization to your APIs. The library provides a JWT-based authentication filter that you can add to your API end…
  - [JWT Token Authentication in Spring](https://springframework.guru/jwt-authentication-in-spring-microservices-jwt-token/)
  - [Spring Security with JWT for REST API](https://www.toptal.com/spring/spring-security-tutorial)
  - [Spring Security - JWT](https://www.tutorialspoint.com/spring_security/spring_security_with_jwt.htm)

## 3. Spring Boot Starters

Spring Boot starters are a set of convenient dependency descriptors that you can include in your application. They provide a variety of functionality, such as security, data access, and web services, and help to minimize the amount of boilerplate code and con…

  - [Intro to Spring Boot Starters](https://www.baeldung.com/spring-boot-starters)

- **Spring Cloud Gateway** `(layout)`
  - Spring Cloud Gateway is a Spring Framework library for building API gateways. An API gateway is a service that acts as an intermediary between an application and a set of microser…
  - [Spring Cloud Gateway](https://spring.io/projects/spring-cloud-gateway)
  - [What is Spring Cloud Gateway?](https://tanzu.vmware.com/developer/guides/scg-what-is/)
  - [Exploring the New Spring Cloud Gateway](https://www.baeldung.com/spring-cloud-gateway)

## 4. Autoconfiguration

Spring Boot's Autoconfiguration is a powerful and convenient feature that makes it easy to configure beans and other components in your application based on the presence of certain dependencies and properties. It saves developer's time by reducing the need fo…

  - [Auto-configuration using Spring Boot](https://docs.spring.io/spring-boot/docs/2.0.x/reference/html/using-boot-auto-configuration.html)

- **Cloud Config** `(layout)`
  - Spring Cloud Config is a library for managing configuration properties for distributed applications. It allows developers to externalize configuration properties for an applicatio…
  - [Spring Cloud Config](https://spring.io/projects/spring-cloud-config)
  - [Quick Intro to Spring Cloud Configuration](https://www.baeldung.com/spring-cloud-configuration)
  - [Spring Boot - Cloud Configuration Server](https://www.tutorialspoint.com/spring_boot/spring_boot_cloud_configuration_server.htm)

## 5. Actuators

Actuators are a set of built-in endpoints in Spring Boot that expose information about a running application, such as health status, metrics, environment properties, and active beans. They work as HTTP or JMX endpoints, like `/actuator/health` or `/actuator/m…

  - [Building a RESTful Web Service with Spring Boot Actuator](https://spring.io/guides/gs/actuator-service/)
  - [What is Spring Boot Actuator](https://www.baeldung.com/spring-boot-actuators)

*No subtopics.*

## 6. Embedded Server

Spring Boot's Embedded Server feature is a convenient and powerful feature that allows you to run a web server directly within your application, without the need to deploy it to a separate standalone web server. This makes it easy to develop, test, and deploy…

  - [Embedded Web Servers ‘How-to’ guides](https://docs.spring.io/spring-boot/docs/2.1.9.RELEASE/reference/html/howto-embedded-web-servers.html)
  - [Embedded Servers in Spring](https://subscription.packtpub.com/book/application-development/9781789132588/3/ch03lvl1sec24/embedded-servers)
  - [What is an Embedded Server? (Spring Boot)](https://www.springboottutorial.com/java-programmer-essentials-what-is-an-embedded-server)

*No subtopics.*

## 7. Hibernate

Hibernate is a Java framework that provides an object-relational mapping to an object-oriented model to the relational database. It means hibernate provides from Java classes to database tables and also provides data querying and retrieval facility.

  - [Difference Between Spring vs Hibernate](https://www.educba.com/spring-vs-hibernate/)
  - [Spring Hibernate Integration Example](https://www.digitalocean.com/community/tutorials/spring-hibernate-integration-example-tutorial)

- **Transactions** `(layout)`
  - A transaction is a group of database operations that are executed as a single unit, so that either all of them succeed or none of them take effect. Spring manages transactions dec…
  - [Hibernate Transactions](https://docs.hibernate.org/orm/current/userguide/html_single/#transactions)
  - [Hibernate Transaction Management](https://www.javaguides.net/2018/12/hibernate-transaction-management-tutorial.html)
- **Relationships** `(layout)`
  - Using hibernate, if we want to have relationship between two entities, there must exist a foreign key relationship between the tables, we call it as Referential integrity. The mai…
  - [Hibernate Relationships In Depth](https://www.java4s.com/hibernate/hibernate-relationships-in-depth/)
  - [Guide to JPA with Hibernate - Relationship Mapping](https://stackabuse.com/a-guide-to-jpa-with-hibernate-relationship-mapping/)
  - [Hibernate Mapping](https://dzone.com/articles/hibernate-mapping)
- **Entity lifecycle**
  - Entity lifecycle describes the different states an object managed by Hibernate can go through: transient, persistent, detached, and removed. A transient entity exists only in memo…
  - [Hibernate Entity Lifecycle & and its state](https://www.baeldung.com/hibernate-entity-lifecycle)

## 8. Spring Data

Spring Data is a collection of projects for data access in Spring-based applications. It provides a common interface for working with various types of data stores, including relational databases, NoSQL data stores, and cloud-based data services. The goal of S…

  - [Spring Data](https://spring.io/projects/spring-data)
  - [Spring Data – One API To Rule Them All?](https://www.infoq.com/articles/spring-data-intro/)
  - [What is JPA, Spring Data and Spring Data JPA](https://www.amitph.com/jpa-and-spring-data-jpa/)

- **Spring Data JPA**
  - Spring Data JPA is a library that makes it easy to implement Java Persistence API (JPA) based repositories (a fancy word for "DAO") for Spring applications. It's an abstraction on…
  - [Spring Data JPA](https://spring.io/projects/spring-data-jpa)
  - [Introduction to Spring Data JPA](https://www.baeldung.com/the-persistence-layer-with-spring-data-jpa)
- **Spring Data Mongodb** `(layout)`
  - Spring Data MongoDB is a module that provides an abstraction for working with MongoDB, a document-oriented NoSQL database, using the same repository pattern as other Spring Data m…
  - [Visit the Dedicated MongoDB Roadmap](https://roadmap.sh/mongodb)
  - [Spring Data MongoDB](https://spring.io/projects/spring-data-mongodb)
  - [Spring Boot Integration with MongoDB Tutorial](https://www.mongodb.com/compatibility/spring-boot)
  - +1 more
- **Spring Data JDBC** `(layout)`
  - Spring Data JDBC is a lightweight alternative to Spring Data JPA that maps Java objects to database tables using plain JDBC instead of a full ORM like Hibernate. It follows a simp…
  - [Spring Data JDBC](https://spring.io/projects/spring-data-jdbc)
  - [Spring Data JDBC - Reference Documentation](https://docs.spring.io/spring-data/jdbc/docs/current/reference/html/)
  - [Introduction to Spring Data JDBC](https://www.baeldung.com/spring-data-jdbc-intro)
- **JPA Test** `(layout)`
  - Spring JPA (Java Persistence API) is a library that makes it easy to work with databases and other data stores in a Spring application. Spring JPA uses the Java Persistence API (J…
  - [Testing JPA Queries with Spring Boot and @DataJpaTest](https://reflectoring.io/spring-boot-data-jpa-test/)
  - [@DataJpaTest example for Spring Data Repository Unit Test](https://www.bezkoder.com/spring-boot-unit-test-jpa-repo-datajpatest/)
  - [Testing in Spring Boot](https://www.baeldung.com/spring-boot-testing)

## 9. Microservices

Spring Microservices is a framework that makes it easier to build and manage microservices-based applications using the Spring Framework. Microservices is an architectural style in which a large application is built as a collection of small, independently dep…

  - [Microservices with Spring](https://spring.io/microservices)
  - [Microservices with Spring Boot](https://medium.com/omarelgabrys-blog/microservices-with-spring-boot-intro-to-microservices-part-1-c0d24cd422c3)

- **Circuit Breaker**
  - Spring Cloud Circuit Breaker is a library for managing the fault tolerance of microservices-based applications using the Circuit Breaker pattern. The Circuit Breaker pattern is a…
  - [Spring Cloud Circuit Breaker](https://spring.io/projects/spring-cloud-circuitbreaker)
  - [Quick Guide to Spring Cloud Circuit Breaker](https://www.baeldung.com/spring-cloud-circuit-breaker)
  - [Spring Cloud - Circuit Breaker using Hystrix](https://www.tutorialspoint.com/spring_cloud/spring_cloud_circuit_breaker_using_hystrix.htm)
- **Spring Cloud**
  - Spring Cloud is a collection of libraries and tools for building cloud-native applications using the Spring Framework. It provides a set of abstractions and implementations for co…
  - [Spring Cloud](https://spring.io/projects/spring-cloud)
  - [Spring Cloud – Bootstrapping](https://www.baeldung.com/spring-cloud-bootstrapping)
- **Spring Cloud OpenFeign**
  - Spring Cloud OpenFeign is a library for creating declarative REST clients in Spring applications. It allows developers to easily make HTTP requests to other microservices or remot…
  - [Spring Cloud OpenFeign](https://spring.io/projects/spring-cloud-openfeign)
  - [Introduction to Spring Cloud OpenFeign](https://www.baeldung.com/spring-cloud-openfeign)
  - [Simple Implementation of Spring Cloud OpenFeign](https://medium.com/javarevisited/simple-implementation-of-spring-cloud-openfeign-7f022630d01d)

## 10. Spring MVC

Spring MVC is a web framework built on the Servlet API that implements the Model-View-Controller design pattern to help developers build flexible and loosely coupled web applications. It provides a structured way to handle HTTP requests by using a central Dis…

  - [Spring - MVC Framework](https://www.tutorialspoint.com/spring/spring_web_mvc_framework.htm)
  - [Spring MVC Tutorial – Everything You Need To Know](https://www.edureka.co/blog/spring-mvc-tutorial/)

- **Servlet**
  - A servlet is a Java class that handles requests and generates responses within a web server, following the Java Servlet API. It works by receiving an HTTP request from a servlet c…
  - [The DispatcherServlet](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet.html)
  - [DispatcherServlet and web.xml in Spring Boot](https://www.baeldung.com/spring-boot-dispatcherservlet-web-xml)
- **JSP Files**
  - JSP (JavaServer Pages) files are templates that mix HTML with Java code to generate dynamic web pages on the server before sending them to the browser. A JSP file is compiled into…
  - [Spring MVC: from JSP and Tiles to Thymeleaf](https://spring.io/blog/2012/10/30/spring-mvc-from-jsp-and-tiles-to-thymeleaf/)
  - [Spring Boot With JavaServer Pages (JSP)](https://www.baeldung.com/spring-boot-jsp)
- **Architecture**
  - The Spring MVC (Model-View-Controller) is a web application framework that is part of the Spring Framework. It is designed to make it easy to build web applications using the MVC…
  - [Overview of Spring MVC Architecture](https://terasolunaorg.github.io/guideline/1.0.1.RELEASE/en/Overview/SpringMVCOverview.html)
- **Components**
  - The Spring MVC (Model-View-Controller) framework has several key components that work together to handle the requests and generate the appropriate responses in a web application.…
  - [Web MVC Framework](https://docs.spring.io/spring-framework/docs/3.2.x/spring-framework-reference/html/mvc.html)

## 11. Testing

Spring provides a set of testing utilities that make it easy to test the various components of a Spring application, including controllers, services, repositories, and other components. It has a rich set of testing annotations, utility classes and other featu…

  - [Complete Guide To Spring Testing](https://www.lambdatest.com/blog/spring-testing/)

- **Mock MVC**
  - Spring's MockMvc is a class that allows you to test Spring MVC controllers without the need for an actual web server. It is part of the Spring Test module, which provides a set of…
  - [Spring MockMVC tutorial](https://zetcode.com/spring/mockmvc/)
  - [Spring Boot MockMVC Example](https://howtodoinjava.com/spring-boot2/testing/spring-boot-mockmvc-example/)
  - [Integration Testing in Spring](https://baeldung.com/integration-testing-in-spring)
- **@SpringBootTest annotation**
  - `@SpringBootTest` This annotation is used to create a fully-configured instance of the Spring ApplicationContext for testing. It can be used to test the application's components,…
  - [Annotation Interface SpringBootTest](https://docs.spring.io/spring-boot/docs/current/api/org/springframework/boot/test/context/SpringBootTest.html)
  - [Testing with Spring Boot and @SpringBootTest](https://reflectoring.io/spring-boot-test/)
  - [Testing in Spring Boot](https://www.baeldung.com/spring-boot-testing)
- **@MockBean Annotation**
  - In Spring Boot 3.x, `@MockBean` lets tests register a Mockito mock in the Spring `ApplicationContext`, replacing an existing bean when one matches. It was deprecated in Spring Boo…
  - [Spring Boot 3.4 `@MockBean` API](https://docs.spring.io/spring-boot/3.4/api/java/org/springframework/boot/test/mock/mockito/MockBean.html)
  - [Spring Boot 4.0 Migration Guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide)
  - [Spring Framework `@MockitoBean` Documentation](https://docs.spring.io/spring-framework/reference/testing/annotations/integration-spring/annotation-mockitobean.html)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Micrometer**
  - Micrometer is a vendor-neutral metrics facade for Java and the default metrics library in Spring Boot. It exposes application metrics — timers, gauges, counters, and histograms —…
- **Eureka**
  - Eureka is a service discovery tool from Netflix, integrated into Spring Cloud, that lets microservices register themselves and find other services by name instead of hardcoded add…
