# System Design Roadmap

**Track:** `system-design`
**Type:** skill
**Source stats:** 147 content boxes, 40 content edges, 11 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

This section covers the basics of system design: what it means to design a system, and how to think through the process before diving into specific components and patterns.

- **What is System Design?**
  - System design is the process of defining the architecture, components, modules, and data flow of a system to satisfy a set of requirements. It covers how different parts of an app…
  - [System Design: Complete Guide with Patterns, Examples, and Techniques](https://swimm.io/learn/system-design/system-design-complete-guide-with-patterns-examples-and-techniques)
  - [A comprehensive guide to system design](https://www.crio.do/blog/a-comprehensive-guide-to-system-design/)
- **How to approach System Design?**
  - Approaching a system design problem starts with clarifying requirements: what the system needs to do, how many users it serves, and what scale it must handle. From there, the desi…
  - [How to approach System Design?](https://github.com/donnemartin/system-design-primer#how-to-approach-a-system-design-interview-question)
  - [What are system design questions?](https://www.hiredintech.com/system-design)
  - [My System Design Template](https://leetcode.com/discuss/career/229177/My-System-Design-Template)
  - +1 more

## 2. Performance vs Scalability

Performance and scalability describe different problems in a system. A performance problem shows up when a system is slow for a single user, while a scalability problem shows up when the system is fast for one user but slows down under heavy load. A system ca…

  - [Scalability, Availability & Stability Patterns](https://www.slideshare.net/jboner/scalability-availability-stability-patterns/)
  - [A Word on Scalability](https://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html)
  - [Performance vs Scalability](https://blog.professorbeekums.com/performance-vs-scalability/)

*No subtopics.*

## 3. Latency vs Throughput

Latency is the time it takes to complete a single operation, such as the time between a request and its response. Throughput is the number of operations a system can process in a given time period. The two are related but not interchangeable: a system can hav…

  - [System Design: Latency vs Throughput](https://cs.fyi/guide/latency-vs-throughput/)
  - [Understanding Latency versus Throughput](https://community.cadence.com/cadence_blogs_8/b/fv/posts/understanding-latency-vs-throughput)
  - [Latency and Throughput - MIT](https://www.youtube.com/watch?v=3HIV4MnLGCw)

*No subtopics.*

## 4. Availability vs Consistency

In a distributed system, availability and consistency often pull in opposite directions when a network partition happens. A system can either keep serving requests using potentially stale data, favoring availability, or refuse to respond until all nodes agree…

  - [CAP FAQ](https://github.com/henryr/cap-faq)
  - [CAP Theorem Revisited](https://robertgreiner.com/cap-theorem-revisited/)
  - [A plain english introduction to CAP Theorem](http://ksat.me/a-plain-english-introduction-to-cap-theorem)
  - [CAP Theorem](https://www.youtube.com/watch?v=_RbsFXWRZ10&t=1s)

*No subtopics.*

## 5. Consistency Patterns

Consistency patterns describe how a distributed system keeps multiple copies of the same data in sync across nodes. Different patterns trade off how quickly all replicas reflect a write against how available the system stays during network issues. The common…

  - [Consistency Patterns in Distributed Systems](https://cs.fyi/guide/consistency-patterns-week-strong-eventual/)

- **Weak Consistency**
  - Weak consistency means that after a write, reads are not guaranteed to see that write immediately, or at all. This model works for use cases where occasional data loss or stalenes…
  - [Consistency Patterns in Distributed Systems](https://cs.fyi/guide/consistency-patterns-week-strong-eventual/)
- **Eventual Consistency**
  - Eventual consistency guarantees that, given enough time without new writes, all replicas of the data will converge to the same value. Reads immediately after a write might return…
  - [Consistency Patterns in Distributed Systems](https://cs.fyi/guide/consistency-patterns-week-strong-eventual/)
- **Strong Consistency**
  - After an update is made to the data, it will be immediately visible to any subsequent read operations. The data is replicated in a synchronous manner, ensuring that all copies of…
  - [Consistency Patterns in Distributed Systems](https://cs.fyi/guide/consistency-patterns-week-strong-eventual/)

## 6. Availability Patterns

Availability patterns are established architectural approaches used to ensure a system remains operational and accessible to users, even in the face of failures or unexpected events. These patterns focus on minimizing downtime and maintaining a consistent lev…

  - [High Availability in System Design – 15 Strategies for Always-On Systems](https://www.designgurus.io/blog/high-availability-system-design-basics)
  - [System Design: Availability Patterns](https://dev.to/decoders_lord/system-design-availability-patterns-104i)
  - [Design Patterns for High Availability: What gets you 99.999% uptime?](https://www.youtube.com/watch?v=LdvduBxZRLs)

*No subtopics.*

## 7. Background Jobs

Background jobs are tasks that run outside the main request-response cycle of an application, so users are not stuck waiting for slow operations like sending emails or processing files. They can be triggered by events as they happen or run on a fixed schedule…

  - [Background Jobs - Best Practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs)

- **Event-Driven**
  - An event-driven background job runs in response to something happening in the system, such as a new file upload or a user signing up. A message or event triggers the job asynchron…
  - [Background Jobs - Event Driven Triggers](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs#event-driven-triggers)
- **Schedule Driven**
  - A schedule driven background job runs at fixed times or intervals, regardless of whether a specific event has occurred. Cron jobs are a common example, running tasks like nightly…
  - [Schedule Driven - Background Jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs#schedule-driven-triggers)
- **Returning Results**
  - Background jobs execute asynchronously in a separate process, or even in a separate location, from the UI or the process that invoked the background task. Ideally, background task…
  - [Returning Results - Background Jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs#returning-results)

## 8. Domain Name System

The Domain Name System, or DNS, translates human-readable domain names into the IP addresses computers use to route traffic. When a browser requests a website, it queries a DNS resolver that looks up the corresponding IP address before the connection can be m…

  - [Getting started with Domain Name System](https://github.com/donnemartin/system-design-primer#domain-name-system)
  - [What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/)
  - [Latency Based](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html#routing-policy-latency)
  - [Weighted Round Robin](https://www.jscape.com/blog/load-balancing-algorithms)

- **Microservices** `(layout)`
  - Microservices is an architectural style where an application is built as a collection of small, independently deployable services, each responsible for a specific piece of functio…
  - [Introduction to Microservices](https://aws.amazon.com/microservices/)
  - [Microservices - Wikipedia](https://en.wikipedia.org/wiki/Microservices)
  - [Microservices](https://martinfowler.com/articles/microservices.html)

## 9. Content Delivery Networks

A Content Delivery Network, or CDN, is a network of geographically distributed servers that cache and serve content closer to users. By serving static assets like images, videos, and scripts from a nearby edge server, a CDN reduces latency and offloads traffi…

  - [Introduction to CDNs](https://github.com/donnemartin/system-design-primer#content-delivery-network)
  - [The Differences Between Push And Pull CDNs](http://www.travelblogadvice.com/technical/the-differences-between-push-and-pull-cdns/)
  - [Brief about Content delivery network](https://en.wikipedia.org/wiki/Content_delivery_network)

- **Pull CDNs**
  - A pull CDN fetches content from the origin server the first time a user requests it, then caches that content for subsequent requests until it expires. This keeps the CDN in sync…
  - [Introduction to CDNs](https://github.com/donnemartin/system-design-primer#content-delivery-network)
  - [The Differences Between Push And Pull CDNs](http://www.travelblogadvice.com/technical/the-differences-between-push-and-pull-cdns/)
- **Push CDNs**
  - A push CDN requires the origin server to actively upload content to the CDN ahead of time, rather than waiting for a request. This suits sites with relatively small amounts of con…
  - [Introduction to CDNs](https://github.com/donnemartin/system-design-primer#content-delivery-network)

## 10. Load Balancers

A load balancer distributes incoming traffic across multiple servers so no single server becomes overwhelmed. It also improves availability, since traffic can be rerouted away from a failed server automatically. Load balancers can operate at different layers…

  - [Scalability](https://cs.fyi/guide/scalability-for-dummies)
  - [NGINX Architecture](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale)
  - [HAProxy Architecture Guide](http://www.haproxy.org/download/1.2/doc/architecture.txt)

- **LB vs Reverse Proxy**
  - A load balancer and a reverse proxy both sit in front of backend servers, but they serve different primary purposes. A load balancer's main job is distributing traffic across mult…
  - [Reverse Proxy vs Load Balancer](https://www.nginx.com/resources/glossary/reverse-proxy-vs-load-balancer/)
  - [NGINX Architecture](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale)
  - [HAProxy Architecture Guide](http://www.haproxy.org/download/1.2/doc/architecture.txt)
  - +1 more
- **Load Balancing Algorithms**
  - Load balancing algorithms determine how a load balancer picks which server handles the next request. Common approaches include round robin, which cycles through servers in order,…
  - [Types of Load Balancing Algorithms](https://www.cloudflare.com/learning/performance/types-of-load-balancing-algorithms/)
- **Layer 7 Load Balancing**
  - Layer 7 load balancing operates at the application layer of the network stack, meaning it can inspect the actual content of a request, such as the URL, headers, or cookies. This a…
- **Layer 4 Load Balancing**
  - Layer 4 load balancers look at info at the transport layer to decide how to distribute requests. Generally, this involves the source, destination IP addresses, and ports in the he…
  - [Layer 4 Load Balancing](https://www.f5.com/glossary/layer-4-load-balancing)
- **Horizontal Scaling**
  - Horizontal scaling means adding more machines to a system to handle increased load, as opposed to vertical scaling, which adds more resources to an existing machine. It generally…

## 11. Application Layer

The application layer is where the core business logic of a system runs, separate from the data storage layer and the presentation layer. Keeping this layer independent allows it to scale horizontally by running multiple instances behind a load balancer. It o…

  - [Intro to architecting systems for scale](http://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer)

- **Service Discovery**
  - Service discovery is the mechanism that lets services in a distributed system find each other's network locations without hardcoding IP addresses. As services scale up, down, or m…
  - [Intro to Service Discovery](https://github.com/donnemartin/system-design-primer#Service-Discovery)
  - [What is Service-oriented architecture?](https://en.wikipedia.org/wiki/Service-oriented_architecture)

## 12. Databases

A database is a structured way to store, retrieve, and manage data for an application. Choosing a database involves deciding between relational and non-relational models, and understanding how it will scale, replicate, and stay consistent as the application g…

  - [Scaling up to your first 10 million users](https://www.youtube.com/watch?v=kKjm4ehYiMs)

- **SQL vs NoSQL**
  - SQL databases store data in structured tables with predefined schemas and relationships, and they support complex queries through SQL. NoSQL databases store data in more flexible…
  - [Types of NoSQL Databases: How to Choose the Right One](https://roadmap.sh/backend/types-of-nosql-databases)
  - [SQL vs NoSQL: The Differences](https://www.sitepoint.com/sql-vs-nosql-differences/)
  - [SQL vs. NoSQL Databases: What’s the Difference?](https://www.ibm.com/blog/sql-vs-nosql/)
  - +1 more

## 13. Caching

Caching stores frequently accessed data in a fast-access layer, like memory, so subsequent requests can be served without repeating expensive computations or database queries. It reduces latency and load on backend systems, but introduces the challenge of kee…

  - [Caching Strategies](https://medium.com/@mmoshikoo/cache-strategies-996e91c80303)

*No subtopics.*

## 14. Asynchronism

Asynchronism refers to designing a system so that operations do not have to complete in a strict sequence before moving on. Instead of waiting for a slow task to finish, the system can queue it up and continue handling other work. This approach improves respo…

  - [Patterns for microservices - Sync vs Async](https://medium.com/inspiredbrilliance/patterns-for-microservices-e57a2d71ff9e)
  - [Applying back pressure when overloaded](http://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html)
  - [Little's law](https://en.wikipedia.org/wiki/Little%27s_law)
  - [It's all a numbers game](https://www.youtube.com/watch?v=1KRYH75wgy4)

- **Back Pressure**
  - Back pressure is a mechanism for controlling the flow of data or requests when a system component cannot keep up with incoming volume. Instead of letting a queue or buffer grow un…
- **Task Queues**
  - A task queue holds units of work, called tasks, that are processed asynchronously by one or more worker processes. Producers add tasks to the queue, and workers pull tasks off and…
  - [Celery - Distributed Task Queue](https://docs.celeryq.dev/en/stable/)
- **Message Queues**
  - A message queue is a component that receives, holds, and delivers messages between different parts of a system, allowing producers and consumers to operate independently of each o…
  - [What is Redis?](https://redis.io/)
  - [RabbitMQ in Message Queues](https://www.rabbitmq.com/)
  - [Overview of Amazon SQS](https://aws.amazon.com/sqs/)
  - +1 more

## 15. Idempotent Operations

An idempotent operation produces the same result no matter how many times it is performed with the same input. This property matters in distributed systems because network failures often lead to retries, and an operation that is not idempotent could cause dup…

  - [What is an idempotent operation?](https://stackoverflow.com/questions/1077412/what-is-an-idempotent-operation)
  - [Overview of Idempotent Operation](https://www.baeldung.com/cs/idempotent-operations)

*No subtopics.*

## 16. Communication

Communication in a distributed system covers the protocols and methods that different components use to exchange data with each other. The choice of communication method affects latency, reliability, and how tightly or loosely coupled the components are. Comm…

- **UDP**
  - UDP, or User Datagram Protocol, is a connectionless protocol that sends data without guaranteeing delivery, order, or error checking. This makes it faster and lighter than TCP, at…
  - [Networking for game programming](https://gafferongames.com/post/udp_vs_tcp/)
  - [Key differences between TCP and UDP protocols](http://www.cyberciti.biz/faq/key-differences-between-tcp-and-udp-protocols/)
  - [Difference between TCP and UDP](http://stackoverflow.com/questions/5970383/difference-between-tcp-and-udp)
- **Busy Database** `(layout)`
  - The busy database antipattern occurs when too much processing logic, such as complex computations or business rules, runs inside the database instead of the application layer. Thi…
  - [Busy Database antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/busy-database/)
- **Busy Frontend** `(layout)`
  - The busy frontend antipattern happens when resource-intensive tasks that could run in the background are instead performed directly within a user-facing request, making the fronte…
  - [Busy Front End antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/busy-front-end/)
- **Chatty I/O** `(layout)`
  - Chatty I/O refers to a pattern where an application makes many small, frequent calls to a resource, like a database or another service, instead of batching them into fewer, larger…
  - [Chatty I/O antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/chatty-io/)

## 17. Performance Antipatterns

Performance antipatterns are common design mistakes that lead to poor performance or scalability in a system, even when the code appears to work correctly. Recognizing these patterns, such as unnecessary synchronous calls or repeated database queries, helps e…

  - [Performance antipatterns for cloud applications](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/)

- **Improper Instantiation** `(layout)`
  - Improper instantiation in system design refers to the practice of creating unnecessary instances of an object, class or service, which can lead to performance and scalability issu…
  - [Improper Instantiation antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/improper-instantiation/)
- **Monolithic Persistence** `(layout)`
  - Monolithic Persistence refers to the use of a single, monolithic database to store all of the data for an application or system. This approach can be used for simple, small-scale…
  - [Monolithic Persistence antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/monolithic-persistence/)
- **Noisy Neighbor** `(layout)`
  - The noisy neighbor problem occurs when one tenant or workload on a shared resource consumes a disproportionate amount of capacity, degrading performance for other tenants sharing…
  - [Noisy Neighbor antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor/noisy-neighbor)
- **Retry Storm** `(layout)`
  - A retry storm happens when many clients or services retry failed requests at the same time, often after a shared dependency recovers from an outage, overwhelming that dependency a…
  - [Retry Storm antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/retry-storm/)
  - [How To Avoid Retry Storms In Distributed Systems](https://faun.pub/how-to-avoid-retry-storms-in-distributed-systems-91bf34f43c7f)
- **Synchronous I/O** `(layout)`
  - Synchronous I/O blocks the calling thread until an input or output operation, like a network call or disk read, completes. Under high load, this ties up threads waiting on slow op…
  - [What is Synchronous I/O antipattern?](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/synchronous-io/)
- **No Caching** `(layout)`
  - The no caching antipattern refers to an application that repeatedly performs expensive operations, like database queries or external API calls, without caching results that could…
  - [No Caching antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/no-caching/)
- **Extraneous Fetching** `(layout)`
  - Extraneous fetching happens when an application retrieves more data than it actually needs for a given operation, wasting bandwidth and processing time. This often occurs from ove…
  - [Extraneous Fetching antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/extraneous-fetching/)

## 18. Monitoring

Monitoring is the practice of collecting and analyzing data about a system's behavior to understand its health, performance, and usage over time. It covers everything from checking whether services are up to tracking detailed performance metrics and security…

  - [Monitoring and Diagnostics Guidance](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring)

- **Health Monitoring**
  - Health monitoring tracks whether individual components of a system are running and responding correctly, typically through periodic health check requests. A failing health check c…
  - [Health Monitoring of a System](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#health-monitoring)
- **Availability Monitoring**
  - Availability monitoring tracks whether a system or service is reachable and responding to requests from the perspective of its users. It often involves synthetic checks that simul…
  - [Availability Monitoring](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#availability-monitoring)
- **Performance Monitoring**
  - Performance monitoring tracks metrics like response time, throughput, and resource usage to understand how well a system is performing under real conditions. It helps identify bot…
  - [Performance Monitoring](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#performance-monitoring)
- **Security Monitoring**
  - Security monitoring tracks events related to the security of a system, such as failed login attempts, unusual access patterns, or potential intrusions. It helps detect and respond…
  - [Security Monitoring](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#security-monitoring)
- **Usage Monitoring**
  - Usage monitoring tracks how a system's resources and features are being used, such as request volume, active users, or feature adoption. This data helps with capacity planning and…
  - [Usage Monitoring](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#usage-monitoring)
- **Instrumentation**
  - Instrumentation is the process of adding code to a system that emits data about its internal behavior, such as logs, metrics, and traces. Without instrumentation, there is no data…
  - [Instrumenting an application](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#instrumenting-an-application)
  - [Instrumenting using Open Telemetry](https://opentelemetry.io/docs/concepts/what-is-opentelemetry)
- **Visualization & Alerts**
  - Visualization and alerts turn raw monitoring data into dashboards and notifications that people can act on. Dashboards give a real-time or historical view of system health, while…
  - [Visualize Data and Raise Alerts](https://learn.microsoft.com/en-us/azure/architecture/best-practices/monitoring#visualizing-data-and-raising-alerts)

## 19. Cloud Design Patterns

Cloud design patterns are reusable solutions to common problems encountered when building applications for cloud environments, covering areas like messaging, data management, and resiliency. These patterns address challenges specific to distributed, cloud-hos…

  - [Cloud Design Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)

*No subtopics.*

## 20. Design and Implementation

Good design encompasses factors such as consistency and coherence in component design and deployment, maintainability to simplify administration and development, and reusability to allow components and subsystems to be used in other applications and in other…

  - [Design and implementation patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/category/design-implementation)

- **Strangler fig** `(layout)`
  - Incrementally migrate a legacy system by gradually replacing specific pieces of functionality with new applications and services. As features from the legacy system are replaced,…
  - [What is Strangler fig?](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)
- **Sidecar** `(layout)`
  - The sidecar pattern deploys supporting components, like logging, monitoring, or networking logic, as a separate process alongside the main application, rather than building that l…
  - [Sidecar pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar)
- **Static Content Hosting** `(layout)`
  - Static content hosting involves storing fixed files—such as HTML documents, CSS stylesheets, JavaScript files, and images—on a cloud-based storage service rather than serving them…
  - [Static Content Hosting pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/static-content-hosting)
- **Leader Election** `(layout)`
  - Coordinate the actions performed by a collection of collaborating instances in a distributed application by electing one instance as the leader that assumes responsibility for man…
  - [Leader Election Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/leader-election)
- **Pipes and Filters** `(layout)`
  - Decompose a task that performs complex processing into a series of separate elements that can be reused. This can improve performance, scalability, and reusability by allowing tas…
  - [Pipe and Filter Architectural Style](https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters)
- **Gateway Routing** `(layout)`
  - Gateway routing uses a single entry point to route incoming requests to different backend services based on the request's path, headers, or other attributes. This lets a system pr…
  - [Gateway Routing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing)
- **Gateway Offloading** `(layout)`
  - Offload shared or specialized service functionality to a gateway proxy. This pattern can simplify application development by moving shared service functionality, such as the use o…
  - [Gateway Offloading pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading)

## 21. Data Management

Data management patterns address how distributed systems store, access, and keep data consistent across multiple services or databases. This includes patterns for splitting data, keeping read-optimized views, and tracking changes over time. These patterns bec…

  - [Data management patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/category/data-management)

- **Valet Key** `(layout)`
  - The valet key pattern grants a client temporary, limited access directly to a specific resource, like a file in cloud storage, without routing all the data through the application…
  - [Valet Key pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key)
- **CQRS** `(layout)`
  - CQRS stands for Command and Query Responsibility Segregation, a pattern that separates read and update operations for a data store. Implementing CQRS in your application can maxim…
  - [CQRS pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)
- **Static Content Hosting** `(layout)`
  - Static content hosting serves fixed assets, such as images, stylesheets, and scripts, directly from a storage service or CDN instead of through the application server. Since this…
  - [Static Content Hosting pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/static-content-hosting)
- **Ambassador** `(layout)`
  - The ambassador pattern places a helper service in front of a client to handle networking concerns, like retries, monitoring, or protocol translation, on the client's behalf. This…
  - [Ambassador pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/ambassador)
- **Sharding** `(layout)`
  - Sharding splits a database horizontally, distributing rows of the same table across multiple database servers based on a shard key, such as user ID. Each shard holds a subset of t…
  - [Sharding pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding)
- **Materialized View** `(layout)`
  - Generate prepopulated views over the data in one or more data stores when the data isn't ideally formatted for required query operations. This can help support efficient querying…
  - [Materialized View pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/materialized-view)
- **Index Table** `(layout)`
  - Create indexes over the fields in data stores that are frequently referenced by queries. This pattern can improve query performance by allowing applications to more quickly locate…
  - [Index Table pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/index-table)
- **Event Sourcing** `(layout)`
  - Event sourcing stores every change to an application's state as a sequence of immutable events, rather than storing just the current state. The current state can always be reconst…
  - [Event Sourcing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)
  - [Event Sourcing Explained Using Football](https://www.youtube.com/watch?v=xPmQxYIi5fA&list=PLCl5BUbK0jXt5l18S5UNAoUc4eQ2PJDye)

## 22. Messaging

Messaging patterns describe ways for components in a distributed system to communicate asynchronously through messages rather than direct calls. This includes patterns for sequencing messages, coordinating multiple consumers, and handling large payloads. Mess…

  - [Messaging Cloud Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/category/messaging)

- **Sequential Convoy** `(layout)`
  - Sequential Convoy is a pattern that allows for the execution of a series of tasks, or convoy, in a specific order. This pattern can be used to ensure that a set of dependent tasks…
  - [What is Sequential Convoy?](https://learn.microsoft.com/en-us/biztalk/core/sequential-convoys)
  - [Overview - Sequential Convoy pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/sequential-convoy)
- **Scheduling Agent Supervisor** `(layout)`
  - Coordinate a set of distributed actions as a single operation. If any of the actions fail, try to handle the failures transparently, or else undo the work that was performed, so t…
  - [Scheduler Agent Supervisor pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/scheduler-agent-supervisor)
- **Queue-Based Load Leveling** `(layout)`
  - Use a queue that acts as a buffer between a task and a service it invokes in order to smooth intermittent heavy loads that can cause the service to fail or the task to time out. T…
  - [Queue-Based Load Leveling pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling)
- **Publisher/Subscriber** `(layout)`
  - The publisher/subscriber pattern lets a component, the publisher, broadcast messages to multiple subscribers without knowing who or how many are listening. Subscribers register in…
  - [Publisher-Subscriber pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/publisher-subscriber)
- **Priority Queue** `(layout)`
  - Prioritize requests sent to services so that requests with a higher priority are received and processed more quickly than those with a lower priority. This pattern is useful in ap…
  - [Priority Queue pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/priority-queue)
- **Pipes and Filters** `(layout)`
  - Decompose a task that performs complex processing into a series of separate elements that can be reused. This can improve performance, scalability, and reusability by allowing tas…
  - [Pipes and Filters pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters)

## 23. Reliability Patterns

These patterns provide a way to design and implement systems that can withstand failures, maintain high levels of performance, and recover quickly from disruptions. Some common reliability patterns include Failover, Circuit Breaker, Retry, Bulkhead, Backpress…

  - [Reliability Patterns](https://learn.microsoft.com/en-us/azure/architecture/framework/resiliency/reliability-patterns)

*No subtopics.*

## 24. Availability

Availability is measured as a percentage of uptime, and defines the proportion of time that a system is functional and working. Availability is affected by system errors, infrastructure problems, malicious attacks, and system load. Cloud applications typicall…

  - [Availability Patterns](https://learn.microsoft.com/en-us/azure/architecture/framework/resiliency/reliability-patterns#availability)

- **External Configuration Store** `(layout)`
  - Move configuration information out of the application deployment package to a centralized location. This can provide opportunities for easier management and control of configurati…
  - [External Configuration Store pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/external-configuration-store)
- **Compute Resource Consolidation** `(layout)`
  - Consolidate multiple tasks or operations into a single computational unit. This can increase compute resource utilization, and reduce the costs and management overhead associated…
  - [Compute Resource Consolidation pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/compute-resource-consolidation)
- **Backends for Frontend** `(layout)`
  - The backends for frontend pattern creates separate backend services tailored to the specific needs of different client types, such as mobile apps versus web browsers, rather than…
  - [Backends for Frontends pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends)
- **Anti-Corruption Layer** `(layout)`
  - An anti-corruption layer sits between two systems with different data models or logic, translating requests and responses so that one system's design does not leak into and pollut…
  - [Anti-corruption Layer pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer)
- **Deployment Stamps** `(layout)`
  - The deployment stamp pattern involves provisioning, managing, and monitoring a heterogeneous group of resources to host and operate multiple workloads or tenants. Each individual…
  - [Deployment Stamps pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/deployment-stamp)
  - [Deployment Stamps 101](https://blog.devgenius.io/deployment-stamps-101-7c04a6f704a2)
- **Throttling** `(layout)`
  - Control the consumption of resources used by an instance of an application, an individual tenant, or an entire service. This can allow the system to continue to function and meet…
  - [Throttling pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling)
- **Geodes** `(layout)`
  - The Geode pattern involves deploying a collection of backend services into a set of geographical nodes, each of which can service any request for any client in any region. This pa…
  - [Geode pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/geodes)
  - [Geode Formation, Types & Appearance | What is a Geode?](https://study.com/academy/lesson/geode-formation-types-appearance.html)
- **Health Endpoint Monitoring** `(layout)`
  - Implement functional checks in an application that external tools can access through exposed endpoints at regular intervals. This can help to verify that applications and services…
  - [Health Endpoint Monitoring pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring)
  - [Explaining the health endpoint monitoring pattern](https://www.oreilly.com/library/view/java-ee-8/9781788830621/5012c01e-90ca-4809-a210-d3736574f5b3.xhtml)
- **Queue-Based load leveling** `(layout)`
  - Use a queue that acts as a buffer between a task and a service it invokes in order to smooth intermittent heavy loads that can cause the service to fail or the task to time out. T…
  - [Queue-Based Load Leveling pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling)

## 25. High availability

Azure infrastructure is composed of geographies, regions, and Availability Zones, which limit the blast radius of a failure and therefore limit potential impact to customer applications and data. The Azure Availability Zones construct was developed to provide…

  - [High availability Patterns](https://learn.microsoft.com/en-us/azure/architecture/framework/resiliency/reliability-patterns#high-availability)

- **CQRS** `(layout)`
  - CQRS stands for Command and Query Responsibility Segregation, a pattern that separates read and update operations for a data store. Implementing CQRS in your application can maxim…
  - [CQRS pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)
- **Cache Aside** `(layout)`
  - Load data on demand into a cache from a data store. This can improve performance and also helps to maintain consistency between data held in the cache and data in the underlying d…
  - [Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside)
- **Deployment Stamps** `(layout)`
  - The deployment stamps pattern deploys multiple independent copies, or stamps, of an application's infrastructure, each serving a subset of users or tenants. This limits the blast…
  - [Deployment Stamps pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/deployment-stamp)
  - [Deployment Stamps 101](https://blog.devgenius.io/deployment-stamps-101-7c04a6f704a2)
- **Geodes** `(layout)`
  - The Geode pattern involves deploying a collection of backend services into a set of geographical nodes, each of which can service any request for any client in any region. This pa…
  - [Geode pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/geodes)
- **Health Endpoint Monitoring** `(layout)`
  - Implement functional checks in an application that external tools can access through exposed endpoints at regular intervals. This can help to verify that applications and services…
  - [Health Endpoint Monitoring pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring)
  - [Explaining the health endpoint monitoring pattern](https://www.oreilly.com/library/view/java-ee-8/9781788830621/5012c01e-90ca-4809-a210-d3736574f5b3.xhtml)
- **Circuit Breaker** `(layout)`
  - Handle faults that might take a variable amount of time to recover from, when connecting to a remote service or resource. This can improve the stability and resiliency of an appli…
  - [Circuit breaker design pattern](https://en.wikipedia.org/wiki/Circuit_breaker_design_pattern)
  - [Overview of Circuit Breaker](https://medium.com/geekculture/design-patterns-for-microservices-circuit-breaker-pattern-276249ffab33)

## 26. Resiliency

Resiliency is a system's ability to recover from failures and continue operating, rather than failing completely when something goes wrong. It involves designing components to detect failures quickly, contain their impact, and recover automatically where poss…

  - [Resiliency Patterns](https://learn.microsoft.com/en-us/azure/architecture/framework/resiliency/reliability-patterns#resiliency)

- **Competing Consumers** `(layout)`
  - Enable multiple concurrent consumers to process messages received on the same messaging channel. With multiple concurrent consumers, a system can process multiple messages concurr…
  - [Competing Consumers pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers)
- **Choreography** `(layout)`
  - Choreography is an approach to coordinating a distributed workflow where each service reacts to events and decides its own next action, rather than a central controller directing…
  - [Choreography pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/choreography)
- **Claim Check** `(layout)`
  - Split a large message into a claim check and a payload. Send the claim check to the messaging platform and store the payload to an external service. This pattern allows large mess…
  - [Claim Check - Cloud Design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/claim-check)
- **Async Request Reply** `(layout)`
  - The async request-reply pattern decouples a client's request from the actual processing time of a backend operation, useful when that operation takes longer than a typical HTTP re…
  - [Asynchronous Request-Reply pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/async-request-reply)
- **Bulkhead** `(layout)`
  - The bulkhead pattern isolates parts of a system into separate pools of resources, so that a failure or overload in one part does not consume the resources needed by other parts. I…
  - [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead)
  - [Get started with Bulkhead](https://dzone.com/articles/resilient-microservices-pattern-bulkhead-pattern)
- **Bulkhead** `(layout)`
  - The Bulkhead pattern is a type of application design that is tolerant of failure. In a bulkhead architecture, elements of an application are isolated into pools so that if one fai…
  - [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead)
  - [Get started with Bulkhead](https://dzone.com/articles/resilient-microservices-pattern-bulkhead-pattern)
- **Circuit Breaker** `(layout)`
  - The circuit breaker pattern monitors calls to a remote service or resource and stops sending requests once failures cross a certain threshold, similar to an electrical circuit bre…
  - [Circuit breaker design pattern](https://en.wikipedia.org/wiki/Circuit_breaker_design_pattern)
  - [Overview of Circuit Breaker](https://medium.com/geekculture/design-patterns-for-microservices-circuit-breaker-pattern-276249ffab33)
- **Compensating Transaction** `(layout)`
  - A compensating transaction undoes the effects of a previous operation when a later step in a multi-step process fails, since distributed transactions cannot always be rolled back…
  - [Compensating Transaction pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction)
  - [Intro to Compensation Transaction](https://en.wikipedia.org/wiki/Compensating_transaction)
- **Health Endpoint Monitoring** `(layout)`
  - Health endpoint monitoring exposes a dedicated endpoint on a service that reports whether it is functioning correctly, often checking its own dependencies as part of the response.…
  - [Health Endpoint Monitoring pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring)
  - [Explaining the health endpoint monitoring pattern](https://www.oreilly.com/library/view/java-ee-8/9781788830621/5012c01e-90ca-4809-a210-d3736574f5b3.xhtml)
- **Leader Election** `(layout)`
  - Coordinate the actions performed by a collection of collaborating instances in a distributed application by electing one instance as the leader that assumes responsibility for man…
  - [Leader Election Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/leader-election)
- **Queue-Based load leveling** `(layout)`
  - Use a queue that acts as a buffer between a task and a service it invokes in order to smooth intermittent heavy loads that can cause the service to fail or the task to time out. T…
  - [Queue-Based Load Leveling pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling)

## 27. Security

Security provides confidentiality, integrity, and availability assurances against malicious attacks on information systems (and safety assurances for attacks on operational technology systems). Losing these assurances can negatively impact your business opera…

  - [Security patterns](https://learn.microsoft.com/en-us/azure/architecture/framework/security/security-patterns)

- **Federated Identity pattern** `(layout)`
  - Delegate authentication to an external identity provider. This can simplify development, minimize the requirement for user administration, and improve the user experience of the a…
  - [Federated Identity pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/federated-identity)
- **Gatekeeper** `(layout)`
  - Protect applications and services using a dedicated host instance that acts as a broker between clients and the application or service, validates and sanitizes requests, and passe…
  - [Gatekeeper pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gatekeeper)
- **Valet Key** `(layout)`
  - Use a token that provides clients with restricted direct access to a specific resource, in order to offload data transfer from the application. This is particularly useful in appl…
  - [Valet Key pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### CP - Consistency + Partition Tolerance

- **CAP Theorem**
  - The CAP theorem states that a distributed system can only guarantee two out of three properties at the same time: consistency, availability, and partition tolerance. Since network…

### Active - Passive

- **Fail-Over**
  - Fail-over is the process of automatically switching to a standby system or component when the active one fails. It can be active-passive, where the standby stays idle until needed…

### Master - Master

- **Replication**
  - Replication means keeping copies of the same data or service on multiple servers. It improves availability, since a failure on one node does not take down the whole system, and it…

### Availability in Parallel vs Sequence

- **Availability in Numbers**
  - Availability is often expressed as a percentage of uptime over a year, commonly referred to by the number of nines, such as 99.9% or 99.99%. Each additional nine represents signif…

### NoSQL

- **Key-Value Store**
  - A key-value store organizes data as a simple collection of keys, each mapped to a value, with no fixed schema for the value's contents. This simplicity makes lookups by key very f…
- **Document Store**
  - A document store saves data as documents, typically in formats like JSON or BSON, where each document can have a different structure. This flexibility suits applications with evol…
- **Wide Column Store**
  - A wide column store organizes data into rows and columns, but unlike a relational table, different rows can have different columns, and columns can be grouped for efficient reads…
- **Graph Databases**
  - A graph database stores data as nodes and edges, representing entities and the relationships between them. This structure is efficient for queries that involve traversing connecti…
- **Replication**
  - Replication means keeping copies of the same data or service on multiple servers. It improves availability, since a failure on one node does not take down the whole system, and it…
- **Sharding**
  - Sharding splits a database horizontally, distributing rows of the same table across multiple database servers based on a shard key, such as user ID. Each shard holds a subset of t…

### Strategies

- **Refresh Ahead**
  - Refresh-ahead is a caching strategy where the system automatically refreshes a cached item before it expires, based on predicted access patterns. This can reduce latency for frequ…
- **Write-behind**
  - In the write-behind, or write-back, caching strategy, data is written to the cache first and then asynchronously written to the database after some delay. This makes writes very f…
- **Write-through**
  - In the write-through caching strategy, data is written to the cache and the database at the same time, as part of the same operation. This keeps the cache always consistent with t…
- **Cache-Aside**
  - Cache-aside, also called lazy loading, is a caching strategy where the application checks the cache first, and on a miss, fetches the data from the database and writes it into the…
- **Client Caching**
  - Client caching stores data directly on the user's device, such as in a browser cache or local storage, so repeated requests for the same resource do not need to reach the server a…
- **CDN Caching**
  - CDN caching stores static content, like images, stylesheets, and scripts, on distributed edge servers close to end users. This reduces the distance data has to travel and offloads…

### RDBMS

- **Federation**
  - Federation (or functional partitioning) splits up databases by function. For example, instead of a single, monolithic database, you could have three databases: forums, users, and…
- **Denormalization**
  - Denormalization is the practice of adding redundant data to a database schema to reduce the number of joins needed for common queries. This trades some storage space and write com…
- **SQL Tuning**
  - SQL tuning is the process of optimizing database queries and schema design to improve performance. It includes techniques like adding appropriate indexes, rewriting slow queries,…
- **HTTP**
  - HTTP, or Hypertext Transfer Protocol, is the foundational protocol for communication on the web, defining how clients and servers exchange requests and responses. It is stateless,…
- **TCP**
  - TCP, or Transmission Control Protocol, is a connection-oriented protocol that guarantees reliable, ordered delivery of data between two systems. It establishes a connection before…
- **RPC**
  - Remote Procedure Call, or RPC, lets a program call a function on a remote server as if it were a local function call, hiding the details of the network communication involved. The…
- **gRPC**
  - gRPC is a modern RPC framework developed by Google that uses HTTP/2 for transport and Protocol Buffers for serializing data. It supports features like streaming and bi-directional…
- **REST**
  - REST, or Representational State Transfer, is an architectural style for designing APIs around resources, identified by URLs, that clients interact with using standard HTTP methods…
- **GraphQL**
  - GraphQL is a query language for APIs that lets clients specify exactly which fields of data they need, rather than receiving a fixed structure from a fixed endpoint. This avoids t…

### Types of Caching

- **Web Server Caching**
  - Web server caching stores responses at the web server level, such as full HTML pages or static resources, so the server can serve them directly without regenerating them for each…
- **Database Caching**
  - Database caching stores the results of frequent or expensive database queries so they do not need to be recalculated on every request. Many databases include a built-in caching la…
- **Application Caching**
  - Application caching stores computed results or frequently used data directly within the application layer, often in memory, to avoid repeating expensive operations. It can cache a…

### Other side boxes

- **Gateway Aggregation**
  - Gateway aggregation combines multiple backend requests into a single request from the client's perspective, with the gateway making the individual calls to different services and…
- **Retry**
  - The retry pattern automatically re-attempts a failed operation, under the assumption that many failures in distributed systems are transient and will succeed if tried again shortl…
- **Scheduling Agent Supervisor**
  - Coordinate a set of distributed actions as a single operation. If any of the actions fail, try to handle the failures transparently, or else undo the work that was performed, so t…
