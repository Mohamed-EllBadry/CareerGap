# API Design

**Track:** `api-design`
**Type:** skill
**Source stats:** 97 content boxes, 49 content edges, 13 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Learn the Basics of API Design

Application Programming Interfaces (APIs) are an integral part of modern development, allowing software applications to communicate and use functions from other software applications or services. API design, therefore, becomes a key part of any software devel…

- **What are APIs**
  - APIs, or Application Programming Interfaces, provide a manner in which software applications communicate with each other. They abstract the complexity of applications to allow dev…
  - [Getting Started with APIs - Postman](https://www.postman.com/what-is-an-api/)
  - [API - IBM](https://www.ibm.com/topics/api)
  - [What is an API? - AWS](https://aws.amazon.com/what-is/api/)
  - +1 more
- **URL, Query & Path Parameters**
  - When designing APIs, an integral part involves dealing with uniform resource locators (URLs), query parameters, and path parameters. These components play crucial parts in how the…
  - [Understanding Path Variables and Query Parameters](https://medium.com/@averydcs/understanding-path-variables-and-query-parameters-in-http-requests-232248b71a8)
  - [Describing parameters](https://swagger.io/docs/specification/describing-parameters/)
  - [How API Parameters Work: Query, Path, Header, and Body](https://treblle.com/blog/api-parameters-query-path-header-body)
- **HTTP Methods** `(layout)`
  - HTTP (Hypertext Transfer Protocol) Methods play a significant role in API design. They define the type of request a client can make to a server, providing the framework for intera…
  - [HTTP Methods - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)
  - [What are HTTP Methods? - Postman](https://blog.postman.com/what-are-http-methods/)
- **Content Negotiation in API Design**
  - In the context of API design, Content Negotiation refers to the process where the client and the server communicate about the data representation which is acceptable for both of t…
  - [Content Negotiation](https://developer.mozilla.org/en-US/docs/Web/HTTP/Content_negotiation)
  - [Content Negotiation in Practice](https://softwaremill.com/content-negotiation-in-practice/)
- **HTTP Status Codes** `(layout)`
  - HTTP Status Codes are an essential part of API Design, providing important information about the result of a request made to a server. They are 3-digit numbers where the first dig…
  - [HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
  - [What are HTTP status codes?](https://umbraco.com/knowledge-base/http-status-codes/)
  - [List of HTTP status codes](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes)
  - +1 more
- **Understand TCP / IP**
  - When designing APIs, an essential building block is the understanding of TCP/IP. TCP/IP, standing for Transmission Control Protocol/Internet Protocol, is the suite of communicatio…
  - [What is Transmission Control Protocol TCP/IP?](https://www.fortinet.com/resources/cyberglossary/tcp-ip)
  - [What is TCP/IP?](https://www.cloudflare.com/en-gb/learning/ddos/glossary/tcp-ip/)
  - [what is TCP/IP and OSI?](https://www.youtube.com/watch?v=CRdL1PcherM)
- **HTTP Headers in API Design** `(layout)`
  - HTTP Headers play a crucial role in API Design as they provide essential information between the client and server regarding the data to be exchanged. Headers are part of the HTTP…
  - [HTTP Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers)
  - [What are HTTP Headers?](https://blog.postman.com/what-are-http-headers/)
  - [What are HTTP Headers & Types of HTTP headers](https://requestly.com/blog/what-are-http-headers-understand-different-types-of-http-headers/)
- **Basics of DNS**
  - When discussing the foundational elements of API Design, the Basics of DNS (Domain Name System) can't be overlooked. DNS plays a fundamental role in the way APIs function, acting…
  - [What is DNS?](https://www.cloudflare.com/en-gb/learning/dns/what-is-dns/)
  - [Introduction to DNS](https://aws.amazon.com/route53/what-is-dns/)
  - [DNS Record Crash Course for Web Developers](https://dev.to/chrisachard/dns-record-crash-course-for-web-developers-35hn)
  - +1 more
- **CORS under API Design** `(layout)`
  - Cross-Origin Resource Sharing (CORS) is a critical concept in API Design. It is a mechanism that uses HTTP headers to tell browsers to give a web application running at one origin…
  - [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)
  - [What is CORS?](https://aws.amazon.com/what-is/cross-origin-resource-sharing/)
  - [CORS in 100 seconds](https://www.youtube.com/watch?v=4KHiSt0oLJ0)

## 2. Building JSON / RESTful APIs

Building JSON/RESTful APIs involves designing and implementing APIs that adhere to the architectural constraints of Representational State Transfer (REST). These APIs use JSON (JavaScript Object Notation) as a format for information interchange, due to its li…

  - [Specification for Building APIs in JSON](https://jsonapi.org/)
  - [How to Make a RESTful API](https://www.integrate.io/blog/how-to-make-a-rest-api/)
  - [What is a REST API?](https://www.youtube.com/watch?v=lsMQRaeKNDk&t=170s)

*No subtopics.*

## 3. Different API Styles

Application Programming Interface (API) design isn't a one-size-fits-all endeavor. APIs can be structured in various styles, each with its own unique characteristics, advantages, and use cases. Early identification of the appropriate API style is crucial in e…

  - [API Styles](https://www.redhat.com/architect/api-styles)
  - [Top API Styles](https://www.youtube.com/watch?v=4vLxWqE94l4)

- **RESTful APIs**
  - RESTful APIs, or Representational State Transfer APIs, are a set of conventions for designing networked applications. They utilize HTTP methods to read, update and delete data. Th…
  - [What is REST?](https://restfulapi.net/)
  - [What is a RESTul API?](https://aws.amazon.com/what-is/restful-api/)
  - [Understanding RESTful APIs](https://www.youtube.com/watch?v=lsMQRaeKNDk)
- **Simple JSON APIs**
  - Simple JSON (JavaScript Object Notation) APIs are a popular form of API or "Application Programming Interface" which utilise JSON to exchange data between servers and web applicat…
  - [Specification for Building JSON APIs](https://github.com/json-api/json-api)
  - [JSON API: Explained in 4 Minutes](https://www.youtube.com/watch?v=N-4prIh7t38)
- **SOAP APIs**
  - SOAP (Simple Object Access Protocol) APIs are a standard communication protocol system that permits programs that run on different operating systems (like Linux and Windows) to co…
  - [What are SOAP APIs?](https://www.indeed.com/career-advice/career-development/what-is-soap-api)
  - [SOAP vs REST 101: Understand The Differences](https://www.soapui.org/learn/api/soap-vs-rest-api/)
- **gRPC**
  - gRPC is a platform agnostic serialization protocol that is used to communicate between services. Designed by Google in 2015, it is a modern alternative to REST APIs. It is a binar…
  - [gRPC Introduction](https://grpc.io/docs/what-is-grpc/introduction/)
  - [gRPC Core Concepts](https://grpc.io/docs/what-is-grpc/core-concepts/)
  - [Stephane Maarek - gRPC Introduction](https://youtu.be/XRXTsQwyZSU)
- **GraphQL APIs**
  - GraphQL is an open-source data query and manipulation language for APIs, and a runtime for executing those queries with your existing data. Unlike REST, where you have predefined…
  - [Visit Dedicated GraphQL Roadmap](https://roadmap.sh/graphql)
  - [GraphQL Website](https://graphql.org/)
  - [Public GraphQL APIs](https://github.com/graphql-kit/graphql-apis)
  - +1 more

## 4. Real-time APIs

In the realm of API Design, Real-time APIs hold significant value as they provide immediate access to the latest data as soon as they become available. Rather than relying on periodic polling for updates, Real-time APIs maintain an open connection between the…

  - [What are Realtime APIs?](https://www.pubnub.com/guides/realtime-api/)
  - [What are realtime APIs and when to use them?](https://ably.com/topic/what-is-a-realtime-api)

- **Web Sockets in API Design**
  - Web Sockets provide a long-lived connection between a client and a server over which messages can be sent bi-directionally, in real-time. They play a crucial role in creating real…
  - [WebSocket vs. HTTP: Which protocol should you use?](https://roadmap.sh/network-engineer/websocket-vs-http)
  - [WebSocket vs. SSE: Full Comparison for Real-Time Apps](https://roadmap.sh/network-engineer/websocket-vs-sse)
  - [The WebSocket API (WebSockets)](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
  - +1 more
- **Server Sent Events under Real-time APIs**
  - Server-Sent Events (SSE) represent an explicit concept in the design of Real-time APIs. Unlike traditional approaches where a client sends a request and awaits a response from the…
  - [Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
  - [Server-Sent Events | Postman Level Up](https://www.youtube.com/watch?v=KrE044J8jEQ)
- **Streaming Responses**
  - Streaming responses allow a server to send data to the client incrementally as it becomes available, rather than buffering the entire response and sending it at once. This is usef…
  - [Streaming Data with REST APIs](https://apisyouwonthate.com/blog/streaming-data-with-rest-apis/)
  - [https://www.youtube.com/watch?v=xTTtqwGWemw](https://www.youtube.com/watch?v=xTTtqwGWemw&t=210s)

## 5. Authentication Methods in API Design

Application Programming Interfaces (APIs) are critical components in software development that allow different software systems to communicate and share functionality. To ensure secure communication, it's essential to authenticate the parties involved in the…

  - [API Authentication](https://www.postman.com/api-platform/api-authentication/)

- **JSON Web Token (JWT) in API Design**
  - JSON Web Tokens, or JWT, are a popular and secure method of transferring information between two parties in the domain of API design. As a compact, URL-safe means of representing…
  - [JWT Authentication](https://roadmap.sh/guides/jwt-authentication)
  - [Introduction to JSON Web Tokens](https://jwt.io/introduction)
  - [JSON Web Tokens](https://auth0.com/docs/secure/tokens/json-web-tokens)
  - +1 more
- **Token Based Auth in API Design**
  - Token-based authentication is a crucial aspect of API design. It involves providing the user with a token that validates their identity after they have successfully logged in. Onc…
  - [Token Based Authentication](https://roadmap.sh/guides/token-authentication)
  - [What Is Token-Based Authentication?](https://www.okta.com/uk/identity-101/what-is-token-based-authentication/)
  - [Session vs Token Authentication in 100 Seconds](https://www.youtube.com/watch?v=UBUNrFtufWo)
- **OAuth 2.0** `(layout)`
  - OAuth 2.0 is an authorization framework that allows applications to obtain limited access to user accounts on an HTTP service, such as Facebook, GitHub, DigitalOcean, and others.…
  - [OAuth](https://roadmap.sh/guides/oauth)
  - [OAuth Website](https://oauth.net/2/)
  - [What is OAuth 2.0?](https://auth0.com/intro-to-iam/what-is-oauth-2)
  - +1 more
- **undefined**
  - OIDC OpenID Connect (OIDC) is an identity layer built on top of OAuth 2.0. While OAuth 2.0 handles authorization (what you can do), OIDC handles authentication (who you are). It i…
  - [OIDC: Simplifying Secure Authentication With OpenID Connect](https://www.fortinet.com/resources/cyberglossary/oidc)
  - [OAuth 2.0 and OpenID Connect (in plain English)](https://www.youtube.com/watch?v=996OiexHze0)
- **Discretionary Access Control (DAC)** `(layout)`
  - Discretionary Access Control (DAC) is an access control model where access to resources is determined by the owner of the resource. The owner has the discretion to grant or deny a…
  - [Guide to Discretionary Access Control (DAC) With Examples](https://builtin.com/articles/discretionary-access-control)
  - [Discretionary Access Control (DAC)](https://www.caldersecurity.co.uk/discretionary-access-control-dac/)
  - [Discretionary Access Control](https://www.youtube.com/watch?v=KyCamjQd0Mk)
- **Policy-Based Access Control (PBAC)** `(layout)`
  - Policy-Based Access Control (PBAC) is an authorization method that determines access rights based on a set of policies. Instead of directly assigning permissions to users or roles…
  - [Policy-Based Access Control (PBAC) – The Complete Know How for Organizations](https://heimdalsecurity.com/blog/policy-based-access-control/)
  - [Policy Based Access Control (PBAC) Explained](https://www.pingidentity.com/en/resources/blog/post/policy-based-access-control.html)
  - [What is PBAC? Policy Based Access Control Explainer by PlainID](https://www.youtube.com/watch?v=b7Nc5LzByuc)
- **Session Based Authentication in API Design**
  - Application Programming Interfaces (APIs) are critical for building software applications. Among several key considerations during API design, one is deciding how to implement aut…
  - [Session Based Authentication](https://roadmap.sh/guides/session-based-authentication)
  - [Session vs Token Authentication](https://www.authgear.com/post/session-vs-token-authentication)
  - [Session Based Authentication - Roadmap.sh](https://www.youtube.com/watch?v=gKkBEOq_shs)

## 6. Authorization Methods in API Design

In API design, authorization methods play a crucial role in ensuring the security and integrity of data transactions. They are the mechanisms through which an API identifies and validates a user, system, or application before granting them access to specific…

  - [API Authorization Methods](https://www.pingidentity.com/en/resources/identity-fundamentals/authorization/authorization-methods.html)

- **Attribute Based Access Control (ABAC) - An Authorization Method in API Design**
  - Attribute Based Access Control (ABAC) is a flexible and powerful authorization method in the realm of API Design. Distinct from Role-Based Access Control (RBAC), which relies on p…
  - [What is Attribute Based Access Control?](https://www.okta.com/uk/blog/2020/09/attribute-based-access-control-abac/)
  - [Attribute Based Access Control](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html)
- **Role Based Access Control (RBAC) in API Design**
  - Role-Based Access Control (RBAC) is a method of managing authorization in API design that assigns system access to users based on their role within an organization. RBAC is crucia…
  - [Role-Based Access Control](https://auth0.com/docs/manage-users/access-control/rbac)
  - [What is Role-based Access Control (RBAC)?](https://www.redhat.com/en/topics/security/what-is-role-based-access-control)
  - [Role-based Access Control (RBAC) vs. Attribute-based Access Control (ABAC)](https://www.youtube.com/watch?v=rvZ35YW4t5k)
- **Mandatory Access Control (MAC)** `(layout)`
  - Mandatory Access Control (MAC) is a security model where the operating system or security kernel controls access to resources based on a fixed set of rules and security clearances…
  - [mandatory access control (MAC)](https://www.techtarget.com/searchsecurity/definition/mandatory-access-control-MAC)
  - [Mandatory access control defined](https://nordlayer.com/learn/access-control/mandatory-access-control/)
  - [Mandatory Access Control](https://www.youtube.com/watch?v=E4CsEDEyauY)
- **ReBAC** `(layout)`
  - Relationship-Based Access Control (ReBAC) is an authorization model that determines access rights based on the relationships between users and resources. Instead of relying solely…
  - [How to Implement Relationship Based Access Control (ReBAC)](https://www.freecodecamp.org/news/implement-relationship-based-access-control/)
  - [Relationship-based Access Control (ReBAC)](https://docs.aserto.com/docs/authorization-basics/authorization-models/rebac)
  - [Understanding Relationship Based Access Control (ReBAC)](https://www.youtube.com/watch?v=xCqpxiPXnCk)

## 7. API Keys & Management

API keys and management are an integral part of API design. An API key is a unique identifier used to authenticate a user, developer, or calling program to an API. This ensures security and control over API endpoints, as only those with a valid API key can ma…

  - [What is API Key Management?](https://www.akeyless.io/secrets-management-glossary/api-key-management/)
  - [API Key Management - Definition and Best Practices](https://infisical.com/blog/api-key-management)

- **Key Generation & Rotation**
  - Key generation and rotation covers the practices around creating, distributing, and periodically replacing API keys. Generation involves producing keys that are sufficiently rando…
  - [Introduction And Lesson Overview](https://codesignal.com/learn/courses/api-key-authentication-security/lessons/api-key-generation-basics)
  - [What Are API Keys, And Why Are They So Important?](https://www.youtube.com/watch?v=sNn23dPRUS8&t=103s)
- **Scopes & Permissions**
  - Scopes are labels attached to an API key or access token that declare what actions it is allowed to perform. Rather than a single all-or-nothing key, scopes let you issue credenti…
  - [What are REST API Scopes?](https://auth0.com/blog/permissions-privileges-and-scopes/)

## 8. API Security

API Security refers to the practices and products that are used to secure application programming interfaces (APIs). In the context of design, it is an essential component that helps ensure that a deployed API achieves its objectives in a safe and secure mann…

  - [OWASP Project API Security](https://owasp.org/API-Security/editions/2023/en/0x00-toc/)

- **Best Practices in API Design**
  - API design has rapidly emerged as a vital component of software development. When designing an API, it is crucial to follow best practices to ensure optimization, scalability, and…
  - [API Security Best Practices](https://roadmap.sh/api-security-best-practices)
  - [Best Practices for REST API Design](https://stackoverflow.blog/2020/03/02/best-practices-for-rest-api-design/)
  - [Best Practices in API Design](https://swagger.io/resources/articles/best-practices-in-api-design/)
- **Common Vulnerabilities in API Design**
  - API design is a critical component of modern software development, enabling various applications to communicate and share data. However, as the use of APIs expands, so does the po…
  - [Top 10 API Security Vulnerabilities](https://curity.io/resources/learn/owasp-top-ten/)
  - [Top API Vulnerabilities and 6 Ways to Mitigate Them](https://brightsec.com/blog/top-api-vulnerabilities-and-6-ways-to-mitigate-them/)
- **Performance Metrics in API Design** `(layout)`
  - API Design performance metrics play a critical role in ensuring APIs are efficient, effective, and absolutely fit for their intended purpose. The performance of an API can profoun…
  - [API Performance Monitoring](https://www.catchpoint.com/api-monitoring-tools/api-performance-monitoring)
  - [How does API Monitoring Improves API Performance?](https://tyk.io/blog/api-product-metrics-what-you-need-to-know/)

## 9. API Documentation Tools

API Documentation Tools are instrumental in conveying the intricacies of API design to both technical developers and non-technical stakeholders. These tools help in creating comprehensive, easy-to-understand, and searchable documentation encompassing all the…

  - [Swagger's Official Website](https://swagger.io/)
  - [DapperDox's Official Website](http://dapperdox.io/)
  - [ReDoc Documentation](https://github.com/Redocly/redoc)

- **Swagger / Open API**
  - Swagger, also known as OpenAPI (not to be confused with OpenAI), is a set of tools specifically used for designing, building, and documenting RESTful Web services. API developers…
  - [Swagger Website](https://swagger.io/)
  - [OpenAPI Initiative](https://www.openapis.org/)
  - [What is Swagger?](https://blog.hubspot.com/website/what-is-swagger)
- **Readme.com in the Context of API Design**
  - [Readme.com](http://Readme.com) is an invaluable tool in the realm of API Design, renowned for providing a collaborative platform for creating beautiful, dynamic and intuitive doc…
  - [ReadMe Website](https://readme.com)
  - [ReadMe](https://github.com/orgs/readmeio/repositories?type=source)
- **Stoplight API Design**
  - Stoplight is an advanced tool that offers a comprehensive platform for technical teams to handle all aspects of API design. Leveraging Stoplight, teams can design, document and de…
  - [Stoplight Website](https://stoplight.io/)
  - [stoplightio](https://github.com/stoplightio)
- **Postman in API Design**
  - Postman is a popular tool in web development for designing, testing, and managing APIs. As a collaborative platform, it simplifies each step of the API lifecycle and streamlines c…
  - [Postman Website](https://www.postman.com/)
  - [Postman Docs](https://www.postman.com/api-documentation-tool/)
  - [Postman Tutorial for Beginners](https://www.youtube.com/watch?v=MFxk5BZulVU)

## 10. API Performance

When we talk about API design, one crucial aspect that demands our attention is API Performance. API Performance refers to the efficiency and speed at which a developed API can execute tasks and communicate with other programs or software components. This fun…

  - [10 Tips for Improving API Performance](https://nordicapis.com/10-tips-for-improving-api-performance/)
  - [Top 7 Ways to 10x Your API Performance](https://www.youtube.com/watch?v=zvWKqUiovAM)

- **Rate Limiting / Throttling in API Design** `(layout)`
  - Rate Limiting, often referred to as Throttling, is a fundamental aspect of API Design aimed at controlling the number of requests a client can make to an API within a specified ti…
  - [API Management 101: Rate Limiting](https://tyk.io/learning-center/api-rate-limiting/)
  - [API Rate Limiting vs. Throttling](https://blog.stoplight.io/best-practices-api-rate-limiting-vs-throttling)
  - [What is Rate Limiting / API Throttling? | System Design Concepts](https://www.youtube.com/watch?v=9CIjoWPwAhU)

## 11. API Integration Patterns

API Integration Patterns, in the context of API Design, refers to the common paradigms and approaches used to enable communication between services. These patterns dictate how different APIs interact and exchange data, allowing software applications to work c…

  - [API Integration Patterns - Dzone](https://dzone.com/refcardz/api-integration-patterns)

- **Microservices Architecture** `(layout)`
  - When it comes to API Design, Microservices Architecture plays a crucial role. It represents a unique method of developing software systems that focuses on building single-function…
  - [What is Microservices Architecture?](https://cloud.google.com/learn/what-is-microservices-architecture)
  - [Microservice Architecture Style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices)
  - [Microservices Explained in 5 Minutes](https://www.youtube.com/watch?v=lL_j7ilk7rc)

## 12. API Testing

API Testing refers to the process of checking the functionality, reliability, performance, and security of Application Programming Interfaces (APIs). It plays a crucial role in API design as it ensures that the APIs work correctly and as expected. This kind o…

  - [What is API Testing?](https://www.postman.com/api-platform/api-testing/)
  - [API Testing : What It is, How to Test & Best Practices](https://testsigma.com/guides/api-testing/)

- **Unit Testing in API Design**
  - Unit Testing, in the context of API design, refers to the process of testing the individual components or functions of an API independently to ensure that each part is working cor…
  - [How to write unit tests for your REST API](https://medium.com/@oyetoketoby80/how-to-write-unit-test-for-your-rest-api-f8f71376273f)
  - [Unit test a REST API](https://www.testim.io/blog/unit-test-rest-api/)
- **Integration Testing in API Design**
  - Integration testing is a critical aspect of API design. It is a level of software testing where individual units or components are combined and tested as a group. The main purpose…
  - [How to run API integration tests](https://www.merge.dev/blog/api-integration-testing)
  - [Integration testing template](https://www.postman.com/templates/fe506090-ca91-4340-bea9-82d2c3d2bb9a/Integration-testing/)
- **Functional Testing in API Design**
  - Functional testing in the context of API design involves validating the endpoints and key-value pairs of an API. It ensures the server response works as expected and assesses the…
  - [API Functional Testing – Why Is It Important And How to Test](https://testsigma.com/blog/api-functional-testing/)
  - [What Is API Functional Testing?](https://www.youtube.com/watch?v=CvJHDKMWofk)
- **Batch Processing in API Design** `(layout)`
  - Batch Processing refers to the method of handling bulk data requests in API design. Here, multiple API requests are packed and processed as a single group or 'batch'. Instead of m…
  - [API Design Guidance: Bulk vs Batch Import](https://tyk.io/blog/api-design-guidance-bulk-and-batch-import/)
  - [Stream vs Batch Processing Explained with Examples](https://www.youtube.com/watch?v=1xgBQTF24mU)
- **Load Testing in API Design** `(layout)`
  - Load testing is a crucial aspect of API design that ensures reliability, efficiency and performance under varying loads. It primarily focuses on identifying the maximum capacity o…
  - [API Load Testing - Beginners Guide](https://grafana.com/blog/2024/01/30/api-load-testing/)
  - [Test Your API’s Performance by Simulating Real-world Traffic](https://blog.postman.com/postman-api-performance-testing/)
  - [Load Testing API's](https://www.youtube.com/watch?v=a5hWE4hMOoY)
- **Messaging Queues in API Design** `(layout)`
  - Messaging Queues play a fundamental role in API design, particularly in creating robust, decoupled, and efficient systems. These queues act like a buffer, storing messages or data…
  - [What is a Message Queue?](https://aws.amazon.com/message-queue/)
  - [REST API Message Queues Explained](https://www.youtube.com/watch?v=2idPgA6IN_Q)

## 13. Observability

Observability is the ability to understand what is happening inside a running API by examining the data it produces, such as logs, metrics, and traces. A highly observable API lets you answer questions like "why did this request fail", "where is the latency c…

  - [Understanding API Observability](https://medium.com/@shubhadeepchat/understanding-api-observability-cd0c61392dec)
  - [Observability for APIs | Postman Intergalactic](https://www.youtube.com/watch?v=Wkng1VXQAaU&list=PLM-7VG-sgbtB5XIrXIWWaLPqPpjn7IoVC)

- **Contract Testing in API Design** `(layout)`
  - Contract Testing is a critical aspect of maintaining a robust and reliable API infrastructure. In the realm of API design, Contract Testing refers to the method of ensuring that A…
  - [Complete Guide to Contract Testing](https://testsigma.com/blog/api-contract-testing/)
  - [Getting Started with API Contract Testing](https://saucelabs.com/resources/blog/getting-started-with-api-contract-testing)
  - [Contract Testing](https://www.postman.com/templates/42247877-8529-429d-acba-4de20c3b5b3b/Contract-testing/)
- **Kafka in API Design** `(layout)`
  - Apache Kafka is a real-time, fault-tolerant, and highly reliable messaging system that's integral to API design. It's primarily used to build real-time data streaming applications…
  - [Kafka Website](https://kafka.apache.org/)
  - [apache/kafka](https://github.com/apache/kafka)
  - [Kafka in 100 seconds](https://www.youtube.com/watch?v=uvb00oaa3k8)
- **RabbitMQ in API Design** `(layout)`
  - RabbitMQ is an open-source message-broker software/system that plays a crucial role in API design, specifically in facilitating effective and efficient inter-process communication…
  - [RabbitMQ Website](https://www.rabbitmq.com/)
  - [Intro to RabbitMQ](https://www.youtube.com/watch?v=bfVddTJNiAw)

## 14. Standards and Compliance in API Design

When designing APIs, it's crucial to consider the concept of standards and compliance. Standards represent the set of rules and best practices that guide developers to create well-structured and easily maintainable APIs. They can range from the proper structu…

  - [What is API Compliance and Why is it important?](https://www.traceable.ai/blog-post/achieve-api-compliance)
  - [What is API compliance? A cloud security perspective](https://www.wiz.io/academy/api-security/api-compliance)
  - [REST API Standards](https://www.integrate.io/blog/rest-api-standards/)

- **PII under Standards and Compliance**
  - Personal Identifiable Information (PII) under Standards and Compliance is a crucial aspect of API Design. It refers to the secure handling and transmission of personal data such a…
  - [Personally Identifiable Information (PII): Definition, Types, and Examples](https://www.investopedia.com/terms/p/personally-identifiable-information-pii.asp)
  - [What is Personally Identifiable Information?](https://www.ibm.com/topics/pii)
- **PCI DSS in API Design** `(layout)`
  - Payment Card Industry Data Security Standard (PCI DSS) is a widely accepted set of policies and procedures intended to optimize the security of credit, debit and cash card transac…
  - [What is PCI DSS and how to comply?](https://www.itgovernance.co.uk/pci_dss)
  - [Payment Card Industry Data Security Standard](https://en.wikipedia.org/wiki/Payment_Card_Industry_Data_Security_Standard)
- **HIPAA in API Design**
  - HIPAA (Health Insurance Portability and Accountability Act) is a critical standard when it comes to API design in the healthcare industry. In essence, it provides the mandate for…
  - [HIPAA](https://www.hhs.gov/hipaa/index.html)
  - [The 11 MOST Common HIPAA Violations](https://www.youtube.com/watch?v=sN-zLAqYoTo)

## 15. API Lifecycle Management

API Lifecycle Management is a crucial aspect in API design that oversees the process of creating, managing, and retiring APIs. This involves various stages from initial planning, designing, testing, deployment, to eventual retirement of the API. Proper lifecy…

  - [What is the API Lifecycle?](https://www.postman.com/api-platform/api-lifecycle/)
  - [What is API Lifecycle Management?](https://swagger.io/blog/api-strategy/what-is-api-lifecycle-management/)
  - [Day in the Lifecycle of an API](https://www.youtube.com/watch?v=VxY_cz0VQXE)

- **GDPR in API Design** `(layout)`
  - The General Data Protection Regulation (GDPR) is an essential standard in API Design that addresses the storage, transfer, and processing of personal data of individuals within th…
  - [GDPR](https://gdpr-info.eu/)
  - [What is GDPR Compliance in Web Application and API Security?](https://probely.com/blog/what-is-gdpr-compliance-in-web-application-and-api-security/)
- **CCPA Under Standards and Compliance in API Design** `(layout)`
  - The California Consumer Privacy Act (CCPA) is a pivotal state statute meant to enhance privacy rights and consumer protection for individuals within California, United States. API…
  - [California Consumer Privacy Act (CCPA)](https://oag.ca.gov/privacy/ccpa)
  - [What is the CCPA?](https://www.cloudflare.com/en-gb/learning/privacy/what-is-the-ccpa/)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **HTTP in API Design**
  - HTTP, or Hypertext Transfer Protocol, is a fundamental piece of any API design. It is the protocol used for transmitting hypermedia data on the web, such as HTML webpages or JSON…
- **HTTP Versions in API Design**
  - HTTP or Hypertext Transfer Protocol is pivotal in the world of API design. HTTP versions specify how data should be packaged and transported, as well as how web servers and browse…
- **Cookies in API Design**
  - Cookies play an instrumental role in the field of API (Application Programming Interface) design. Essentially, cookies are small bits of data stored on a user's browser that enabl…
- **HTTP Caching in API Design**
  - HTTP caching is a key aspect of API design which involves storing copies of responses to HTTP requests to speed up future requests. When an API receives the same request multiple…
- **Caching Strategies in API Design**
  - Caching in API design serves as a technique that allows you to store copies of data temporarily in places where you can access it more readily. By obtaining this data from high-sp…
- **Load Balancing in API Design**
  - Load Balancing plays a crucial role in the domain of API Design. It primarily revolves around evenly and efficiently distributing network traffic across a group of backend servers…
- **Synchronous vs Asynchronous APIs**
  - When designing APIs, one critical decision is whether to create a synchronous or asynchronous API. Synchronous APIs are those that hold a connection open and wait for a response b…
- **Profiling and Monitoring in API Design**
  - Profiling and monitoring are critical aspects of API design and implementation. Profiling, in this context, refers to the process of analyzing the behavior of your API in order to…
- **Performance Testing in API Design**
  - Performance Testing in API design refers to the practice of evaluating and ensuring that an API operates reliably and efficiently under varying workloads. Properly conducted perfo…
- **Event Driven Architecture in API Design**
  - Event-driven architecture (EDA) is a software design concept that revolves around the production, interpretation, and consumption of events. With regards to API design, EDA grants…
- **Error Handling / Retries**
  - Error handling and retries decide how an API and its clients behave when something goes wrong. On the server, good error handling means validating input early, returning the corre…
- **API Gateways**
  - API Gateways act as the main point of entry in a microservices architecture, often responsible for request routing, composition, and protocol translation. They play a significant…
- **Webhooks vs Polling in API Design**
  - Webhooks and polling are two ways for a client to learn about changes on a server. With polling, the client repeatedly asks the server whether anything has changed, so it controls…
- **BFF Pattern**
  - The Backend for Frontend (BFF) pattern involves creating a dedicated API layer for each type of client, typically one BFF for web, one for mobile, and possibly one for third-party…
- **Mocking APIs under API Testing**
  - API mocking is a crucial aspect of API design and testing. It involves simulating the behaviors of real APIs to test various aspects of the system without the need of the real API…

### Design First

- **REST Principles in API Design**
  - REST (Representational State Transfer) is an important architectural style used in API design. It defines a set of rules and conventions through which systems communicate over a n…
- **URI Design in API**
  - URI (Uniform Resource Identifier) is a string of characters used to identify a name or a resource on the Internet. Designing URIs carefully is a crucial part of creating a smooth…

### Handling data & requests

- **Resource Modeling**
  - Resource modeling is the process of deciding what "things" your API exposes and how they map to URLs. A resource is any noun your API manages, like a user, an order, or a product.…
- **Naming Conventions**
  - Naming conventions are the rules you follow to keep your API's URLs, parameters, and field names consistent and predictable. This includes decisions like using plural nouns for co…
- **Versioning Strategies in API Design**
  - API Versioning is a critical component of API Design and Management. As the APIs evolve over time to meet the new business requirements and functionality enhancements, it is cruci…
- **HATEOAS in API Design**
  - Hypertext As The Engine Of Application State (HATEOAS) is a key concept in the design of RESTful APIs (Application Programming Interfaces). It implies that the API delivers data a…
- **Handling CRUD Operations in API Design**
  - When designing APIs, one needs to account for various types of interactions with data - these typically revolve around the CRUD operations; Create, Read, Update, and Delete. Wheth…

### Traffic control & Error handling

- **Filtering, Sorting & Search**
  - Filtering, sorting, and search are query capabilities that let API consumers retrieve exactly the data they need rather than fetching everything and processing it client-side. Fil…
- **Pagination in API Design**
  - Pagination is a crucial aspect of API design, providing a systematic approach to handling large amounts of data in a manageable way. Instead of returning all data in a single resp…
- **Idempotency in API Design**
  - Idempotency in API design means that making the same request several times has the same effect on the server as making it once. This is what makes retries safe: if a network error…
- **Rate Limiting in API Design**
  - Rate Limiting is a critical aspect of API Design that dictates the number of API calls a client can make within a specified timeframe. This helps in managing resource allocation,…
- **Error Handling in API Design**
  - Error Handling is a crucial aspect of API design that ensures the stability, usability, and reliability of the API in production. APIs are designed to help systems communicate wit…
- **RFC 7807 - Problem Details for HTTP APIs in Error Handling**
  - The practice of API Design includes a significant focus on handling errors effectively and transparently. Among the widespread standards being adopted, the RFC 7807 or Problem Det…

### API Authentication and Authorization

- **Basic Auth in API Design**
  - Basic Auth, short for Basic Authentication, is a simple method often used in API design for handling user authentication. In this method, client credentials, consisting of a usern…
