# Data Engineer Roadmap

**Track:** `data-engineer`
**Type:** role
**Source stats:** 184 content boxes, 51 content edges, 13 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Data engineering is the discipline of designing, building, and maintaining systems that collect, store, and process data at scale. It sits between raw data sources and the analysts, scientists, and applications that consume that data. The work involves buildi…

  - [What Does a Data Engineer ACTUALLY Do?](https://www.youtube.com/watch?v=hTjo-QVWcK0)

- **What is Data Engineering?**
  - Data engineering is the practice of designing and building systems for the aggregation, storage and analysis of data at scale. Data engineers excel at creating and deploying algor…
  - [What is data engineering?](https://www.ibm.com/think/topics/data-engineering)
  - [How Data Engineering Works?](https://www.youtube.com/watch?v=qWru-b6m030)
- **Data Engineering vs Data Science**
  - Data engineering and data science are distinct but complementary roles within the field of data. Data engineering focuses on building and maintaining the infrastructure for data c…
  - [Should You Be a Data Scientist, Analyst or Engineer?](https://www.youtube.com/watch?v=dUnKYhripIE)
- **Skills and Responsibilities**
  - A data engineer works across a broad set of tools and systems: programming languages, databases, cloud platforms, pipeline orchestration, and distributed computing. Core responsib…
  - [Top Data Engineer Skills and Responsibilities](https://www.simplilearn.com/data-engineer-role-article)
  - [What skills do you need as a Data Engineer?](https://www.youtube.com/watch?v=sF04UxNAvmg)
- **Data Engineering Lifecycle**
  - The data engineering lifecycle describes the stages data moves through from creation to consumption. These stages typically include generation, ingestion, storage, transformation,…
  - [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/)
  - [Data Engineering Lifecycle](https://medium.com/towards-data-engineering/data-engineering-lifecycle-d1e7ee81632e)
  - [Getting Into Data Engineering](https://www.youtube.com/watch?v=hZu_87l62J4)
- **Choosing the Right Technologies**
  - Selecting the right technology stack depends on data volume, team size, latency requirements, and budget. There is no universal best choice; a small startup may do well with a sim…
  - [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/)
  - [Build hybrid and multicloud architectures using Google Cloud](https://cloud.google.com/architecture/hybrid-multicloud-patterns)
  - [The Unfulfilled Promise of Serverless](https://www.lastweekinaws.com/blog/the-unfulfilled-promise-of-serverless/)

## 2. Data Engineering Lifecycle

The data engineering lifecycle describes the stages data moves through from creation to consumption. These stages typically include generation, ingestion, storage, transformation, and serving. Each stage has its own tools, failure modes, and design considerat…

  - [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/)
  - [Data Engineering Lifecycle](https://medium.com/towards-data-engineering/data-engineering-lifecycle-d1e7ee81632e)
  - [Getting Into Data Engineering](https://www.youtube.com/watch?v=hZu_87l62J4)

- **Data Generation**
  - Data generation refers to how raw data is produced and originates in a system. Data can come from user interactions, application logs, IoT sensors, databases, APIs, and many other…
  - [The Concept of Data Generation](https://www.marktechpost.com/2023/02/27/the-concept-of-data-generation/)
  - [Analog vs. Digital](https://www.youtube.com/watch?v=zzvglgC5ut0)
- **Data Storage**
  - Data storage in the engineering lifecycle refers to where and how data is persisted after it is generated or ingested. The choice of storage system depends on access patterns, dat…
  - [What is data storage?](https://www.ibm.com/think/topics/data-storage)
- **Data Ingestion**
  - Data ingestion is the third step in the data engineering lifecycle. It entails the process of collecting and importing data files from various sources into a database for storage,…
  - [What is Data Ingestion?](https://www.ibm.com/think/topics/data-ingestion)
  - [Data Ingestion](https://www.qlik.com/us/data-ingestion)
- **Data Serving**
  - Data serving is the last step in the data engineering process. Once the data is stored in your data architectures and transformed into coherent and useful format, it's time for ge…

## 3. Programming Skills

To be successful as a data engineer, you need to be proficient in coding. This involves knowing basic concepts and principles that form the foundation of any computer programming language. These include understanding variables, which store data for processing…

- **Python**
  - Python’s inherent characteristics and the wealth of resources that have grown around it have made it the data engineer’s language of choice. Python is a high-level, interpreted, g…
  - [Visit the Dedicated Python Roadmap](https://roadmap.sh/python)
  - [Tutorial Series: How to Code in Python](https://www.digitalocean.com/community/tutorials/how-to-write-your-first-python-3-program)
  - [Google's Python Class](https://developers.google.com/edu/python)
  - +1 more
- **Scala**
  - Scala is a programming language that combines the strengths of object-oriented and functional programming, and it runs on the Java Virtual Machine (JVM). In data engineering, Scal…
  - [Visit the Dedicated Scala Roadmap](https://roadmap.sh/scala)
  - [The Scala Programming Language](https://www.scala-lang.org/)
  - [Scala for Beginners: An Introduction](https://daily.dev/blog/scala-for-beginners-an-introduction)
  - +1 more

## 4. Data Structures and Algorithms

Data structures and algorithms form the foundation for writing efficient code. This knowledge is relevant for data engineers when optimizing queries, designing storage schemas, and building processing logic that scales. Common topics include arrays, hash maps…

  - [Visit the Dedicated DSA Roadmap](https://roadmap.sh/datastructures-and-algorithms)
  - [Data Structures Illustrated](https://www.youtube.com/watch?v=9rhT3P1MDHk&list=PLkZYeFmDuaN2-KUIv-mvbjfKszIGJ4FaY)
  - [Intro to Algorithms](https://www.youtube.com/watch?v=rL8X2mlNHPM)

*No subtopics.*

## 5. Git and GitHub

Git is a distributed version control system that tracks changes to code over time. GitHub is a platform built on top of Git that adds collaboration features like pull requests, code review, and CI/CD integrations. Data engineers use Git to manage pipeline cod…

  - [Visit Dedicated Git & GitHub Roadmap](https://roadmap.sh/git-github)
  - [Why use Git? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [Git by Example - Learn Version Control with Bite-sized Lessons](https://antonz.org/git-by-example/)
  - [Git & GitHub Crash Course For Beginners](https://www.youtube.com/watch?v=SWYqp7iY_Tc)

*No subtopics.*

## 6. Linux Basics

Knowledge of UNIX is a must for almost all kind of development as most of the code that you write is most likely going to be finally deployed on a UNIX/Linux machine. Linux has been the backbone of the free and open source software movement, providing a simpl…

  - [Visit Dedicated Linux Roadmap](https://roadmap.sh/linux)
  - [Coursera - Unix Courses](https://www.coursera.org/courses?query=unix)
  - [Linux Basics](https://dev.to/rudrakshi99/linux-basics-2onj)
  - [Linux Operating System - Crash Course](https://www.youtube.com/watch?v=ROjZy1WbCIA)

*No subtopics.*

## 7. undefined

Networking Fundamentals Networking fundamentals cover how data moves between systems: IP addressing, DNS, HTTP, TCP/UDP, and firewalls. Data engineers encounter networking when configuring cloud resources, troubleshooting pipeline failures, or setting up secu…

  - [Visit the Dedicated Network Engineer Roadmap](https://roadmap.sh/network-engineer)
  - [Khan Academy - Networking](https://www.khanacademy.org/computing/code-org/computers-and-the-internet)
  - [Computer Networking Course - Network Engineering](https://www.youtube.com/watch?v=qiQR5rTSshw)
  - [Networking Video Series (21 videos)](https://www.youtube.com/playlist?list=PLEbnTDJUr_IegfoqO4iPnPYQui46QqT0j)

*No subtopics.*

## 8. Distributed Systems

A distributed system is a collection of independent computers that communicate and coordinate to appear as a single unified system. They are widely used for scalability, fault tolerance, and high availability in modern applications. However, they bring challe…

  - [Introduction to Distributed Systems](https://www.freecodecamp.org/news/a-thorough-introduction-to-distributed-systems-3b91562c9b3c/)
  - [Distributed Systems Guide](https://www.baeldung.com/cs/distributed-systems-guide)
  - [Distributed Systems Explained](https://www.youtube.com/watch?v=IJWwfMyPu1c)

*No subtopics.*

## 9. Sources of Data

Sources of data are origins or locations from which data is collected, categorized as primary (direct, firsthand information) or secondary (collected by others). Common primary sources include surveys, interviews, experiments, and sensor data. Secondary sourc…

- **Database**
  - A database is an organized, structured collection of electronic data that is stored, managed, and accessed via a computer system, usually controlled by a Database Management Syste…
- **Logs**
  - Logs are files that record events, activities, and system operations over time. They provide a detailed historical record of what has happened within a system, including timestamp…
- **Mobile apps** `(layout)`
  - Mobile apps are programs for phones and tablets, usually from app stores. They can be native (for one OS like iOS or Android), hybrid (web tech in a native shell), or cross-platfo…
- **IoT**
  - IoT, or Internet of Things, refers to a network of connected devices that interact with their environment. IoT devices extend beyond standard devices such as PCs, laptops, and sma…
  - [What is the Internet of Things (IoT)?](https://www.ibm.com/think/topics/internet-of-things)
  - [Internet of Things](https://en.wikipedia.org/wiki/Internet_of_things)
  - [What is IoT (Internet of Things)? An Introduction](https://www.youtube.com/watch?v=4FxU-xpuCww)

## 10. Data Collection Considerations

When collecting data, engineers must account for reliability, latency, volume, and schema consistency. Other considerations include data privacy regulations, deduplication, and handling of missing or malformed records. Good collection design reduces problems…

  - [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/)

*No subtopics.*

## 11. Database Fundamentals

Database fundamentals cover the core concepts that apply across most relational database systems: how data is organized into tables, how queries are executed, and how the database ensures consistency and durability. Topics include normalization, indexing, tra…

  - [Oracle: What is a Database?](https://www.oracle.com/database/what-is-database/)
  - [NoSQL Explained](https://www.mongodb.com/nosql-explained)
  - [What is Relational Database](https://youtu.be/OqjJjpjDRLc)
  - [How do NoSQL Databases work](https://www.youtube.com/watch?v=0buKQHokLK8)

*No subtopics.*

## 12. Relational Databases

Relational databases store data in tables with rows and columns, and use SQL for querying. Relationships between tables are defined through foreign keys. They are the most widely used type of database for transactional applications and form the backbone of mo…

  - [Databases and SQL](https://www.edx.org/course/databases-5-sql)
  - [Relational Databases](https://www.ibm.com/cloud/learn/relational-databases)
  - [Intro To Relational Databases](https://www.udacity.com/course/intro-to-relational-databases--ud197)
  - [What is Relational Database](https://youtu.be/OqjJjpjDRLc)

*No subtopics.*

## 13. Document

\*\*Document Databases are a type of No-SQL databases that store data in JSON, BSON, or XML formats, allowing for flexible, semi-structured and hierarchical data structures. These databases are characterized by their dynamic schema, scalability through distri…

  - [What is a Document Database?](https://www.mongodb.com/resources/basics/databases/document-databases)
  - [Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database)

- **CAP Theorem** `(layout)`
  - The CAP theorem states that a distributed system can provide at most two of three guarantees: Consistency, Availability, and Partition Tolerance. In practice, network partitions a…
  - [What is CAP Theorem?](https://www.bmc.com/blogs/cap-theorem/)
  - [An Illustrated Proof of the CAP Theorem](https://mwhittaker.github.io/blog/an_illustrated_proof_of_the_cap_theorem/)
  - [CAP Theorem and its applications in NoSQL Databases](https://www.ibm.com/uk-en/cloud/learn/cap-theorem)
  - +1 more
- **OLTP vs OLAP** `(layout)`
  - OLTP (Online Transaction Processing) systems are optimized for fast, frequent read and write operations, typically backing operational applications. OLAP (Online Analytical Proces…
  - [What is OLTP?](https://www.oracle.com/uk/database/what-is-oltp/)
  - [What is OLAP? - Online Analytical Processing Explained](https://aws.amazon.com/what-is/olap/)
  - [OLTP vs OLAP](https://www.youtube.com/watch?v=iw-5kFzIdgY)
- **Slowly Changing Dimension - SCD** `(layout)`
  - Slowly Changing Dimensions (SCDs) are a data warehousing technique used to track changes in dimension data over time. Instead of simply overwriting old data with new data, SCDs al…
  - [Implementing Slowly Changing Dimensions (SCDs) in Data Warehouses](https://www.sqlshack.com/implementing-slowly-changing-dimensions-scds-in-data-warehouses/)
- **Horizontal vs Vertical Scaling** `(layout)`
  - Horizontal scaling is the process of adding more machines or nodes to an existing pool in a system to distribute the workload and address increased load. By contrast, vertical sca…
  - [Horizontal Vs. Vertical Scaling: Which Should You Choose?](https://www.cloudzero.com/blog/horizontal-vs-vertical-scaling/)
  - [Vertical Vs Horizontal Scaling: Key Differences You Should Know](https://www.youtube.com/watch?v=dvRFHG2-uYs)
- **Star vs Snowflake Schema** `(layout)`
  - Star and snowflake schemas are two approaches to organizing data in a data warehouse. A star schema has a central fact table connected directly to dimension tables, making queries…
- **MongoDB** `(layout)`
  - MongoDB is a NoSQL, open-source database designed for storing and managing large volumes of unstructured or semi-structured data. It uses a document-oriented data model where data…
  - [Visit Dedicated MongoDB Roadmap](https://roadmap.sh/mongodb)
  - [MongoDB Website](https://www.mongodb.com/)
  - [Learning Path for MongoDB Developers](https://learn.mongodb.com/catalog)
  - +1 more
- **Elasticsearch** `(layout)`
  - Elasticsearch is a distributed search and analytics engine built on Apache Lucene. It is designed for full-text search, log analysis, and real-time data exploration. Elasticsearch…
  - [Visit the Dedicated Elasticsearch Roadmap](https://roadmap.sh/elasticsearch)
  - [Elasticsearch Website](https://www.elastic.co/elasticsearch/)
  - [Elasticsearch Documentation](https://www.elastic.co/guide/index.html)
  - +1 more
- **CosmosDB** `(layout)`
  - Azure Cosmos DB is a native No-SQL database service and vector database for working with the document data model. It can arbitrarily store native JSON documents with flexible sche…
  - [What are Containers?](https://azure.microsoft.com/en-us/products/cosmos-db#FAQ)
  - [CAzure Cosmos DB - Database for the AI Era](https://learn.microsoft.com/en-us/azure/cosmos-db/introduction)
  - [What is Azure Cosmos DB?](https://www.youtube.com/watch?v=hBY2YcaIOQM&)
- **CouchDB** `(layout)`
  - Apache CouchDB is an open-source document database that uses JSON for documents and HTTP as its API. It is designed for reliability and offline-first use cases, with a built-in re…
  - [CouchDB Documentation](https://docs.couchdb.org/en/stable/intro/overview.html)
  - [What is CouchDB?](https://www.ibm.com/think/topics/couchdb)

## 14. Column

Column-family databases (also called wide-column stores) organize data into rows and dynamic columns grouped into column families. They are optimized for read and write operations on large datasets spread across many machines. This model is well suited for ti…

  - [What are columnar databases? Here are 35 examples.](https://www.tinybird.co/blog-posts/what-is-a-columnar-database)
  - [Columnar Databases](https://www.techtarget.com/searchdatamanagement/definition/columnar-database)
  - [WWhat is a Columnar Database? (vs. Row-oriented Database)](https://www.youtube.com/watch?v=1MnvuNg33pA)

- **Cassandra** `(layout)`
  - Apache Cassandra is an open-source distributed wide-column database designed for high availability and linear scalability. It has no single point of failure and is optimized for f…
  - [Apache Cassandra](https://cassandra.apache.org/_/index.html)
  - [Cassandra - Quick Guide](https://www.tutorialspoint.com/cassandra/cassandra_quick_guide.htm)
  - [Apache Cassandra - Course for Beginners](https://www.youtube.com/watch?v=J-cSy5MeMOA)
- **BigTable** `(layout)`
  - Bigtable is a high-performance, scalable database that excels at capturing, processing, and analyzing data in real-time. It aggregates data as it's written, providing immediate in…
  - [Bigtable: Fast, Flexible NoSQL](https://cloud.google.com/bigtable?hl=en#scale-your-latency-sensitive-applications-with-the-nosql-pioneer)
  - [Google Bigtable](https://www.techtarget.com/searchdatamanagement/definition/Google-BigTable)

## 15. NoSQL databases

NoSQL databases are a category of database management systems designed for handling unstructured, semi-structured, or rapidly changing data. Unlike traditional relational databases, which use fixed schemas and SQL for querying, NoSQL databases offer flexible…

  - [NoSQL Explained](https://www.mongodb.com/nosql-explained)
  - [How do NoSQL Databases work](https://www.youtube.com/watch?v=0buKQHokLK8)
  - [SQL vs NoSQL Explained](https://www.youtube.com/watch?v=ruz-vK8IesE)

*No subtopics.*

## 16. Graph

Graph databases store data as nodes and edges, representing entities and the relationships between them. They are optimized for queries that traverse relationships, such as finding connections between users or mapping dependencies. Graph databases are used in…

  - [What is a Graph database?](https://aws.amazon.com/nosql/graph/)
  - [Graph database](https://en.wikipedia.org/wiki/Graph_database)
  - [Introduction to NoSQL](https://www.youtube.com/watch?v=qI_g07C_Q5I)

- **Neo4j** `(layout)`
  - Neo4j is the most widely used graph database. It stores data natively as nodes and relationships and uses Cypher, a declarative query language designed for graph traversal. Neo4j…
  - [Neo4j Website](https://neo4j.com)
  - [Neo4j in 100 Seconds](https://www.youtube.com/watch?v=T6L9EoBy8Zk)
  - [Neo4j Course for Beginners](https://www.youtube.com/watch?v=_IgbB24scLI)
- **Neptune** `(layout)`
  - Amazon Neptune is a managed graph database service on AWS that supports both the Property Graph model (with Gremlin) and RDF (with SPARQL). It is designed for highly connected dat…
  - [AWS Neptune](https://aws.amazon.com/neptune/)
  - [Setting Up Amazon Neptune Graph Database](https://cliffordedsouza.medium.com/setting-up-amazon-neptune-graph-database-2b73512a7388)
  - [Getting Started with Neptune Serverless](https://www.youtube.com/watch?v=b04-jjM9t4g)

## 17. Key-Value

Key value databases, also known as key value stores, are NoSQL database types where data is stored as key value pairs and optimized for reading and writing that data. The data is fetched by a unique key or a number of unique keys to retrieve the associated va…

  - [What is a Key Value Database? - AWS](https://aws.amazon.com/nosql/key-value/)
  - [What Is A Key-Value Database? - MongoDB](https://www.mongodb.com/resources/basics/databases/key-value-database)

- **Redis** `(layout)`
  - Redis is an in-memory key-value store known for its extremely low latency. It supports a variety of data structures including strings, lists, sets, sorted sets, and hashes. Redis…
  - [Visit Dedicated Redis Roadmap](https://roadmap.sh/redis)
  - [Redis Crash Course](https://www.youtube.com/watch?v=XCsS_NVAa1g)
  - [Redis Documentation](https://redis.io/docs/latest/)
  - +1 more
- **Memcached** `(layout)`
  - Memcached is a high-performance, distributed in-memory caching system. It is simpler than Redis, supporting only key-value string storage, but is very fast and horizontally scalab…
  - [memcached](https://github.com/memcached/memcached#readme)
  - [Memcached Tutorial](https://www.tutorialspoint.com/memcached/index.htm)
  - [Redis vs Memcached](https://www.youtube.com/watch?v=Gyy1SiE8avE)

## 18. Data Mesh

A data mesh is a modern approach to data architecture that shifts data management from a centralized model to a decentralized one. It emphasizes domain-oriented ownership, where data management aligns with specific business areas. This alignment makes data op…

  - [What Is a Data Mesh? - AWS](https://aws.amazon.com/what-is/data-mesh)
  - [Data Mesh Architecture](https://www.datamesh-architecture.com/)

- **Data Fabric** `(layout)`
  - Data fabric is an architectural concept that aims to provide a unified layer for accessing and managing data across heterogeneous environments, including on-premises and multiple…
  - [What is a data fabric?](http://ibm.com/think/topics/data-fabric)
  - [Data Fabric defined](https://www.jamesserra.com/archive/2021/06/data-fabric-defined/)
  - [How Data Fabric Can Optimize Data Delivery](https://www.gartner.com/en/data-analytics/topics/data-fabric)
- **Data Hub** `(layout)`
  - A data hub is a centralized platform that acts as an integration point for data flowing between multiple systems. Unlike a data warehouse, a data hub focuses on data movement and…
  - [Data hub](https://en.wikipedia.org/wiki/Data_hub)
  - [What is a Data Hub? Definition, 7 Key Benefits & Why You Might Need One](https://www.cdata.com/blog/what-is-a-data-hub)
- **Cloud Architectures** `(layout)`
  - Cloud architectures describe how systems are designed to run on cloud infrastructure. Common patterns include multi-tier architectures, microservices, event-driven designs, and se…
  - [What is cloud architecture? - Google](https://cloud.google.com/learn/what-is-cloud-architecture)
  - [WWhat is Cloud Architecture and Common Models?](https://www.youtube.com/watch?v=zTP-bx495hU)

## 19. Data Warehouse

A data warehouse stores structured, processed data from operational systems, optimized for analytical queries. It typically uses columnar storage and is populated through ETL or ELT processes. Common cloud data warehouses include Google BigQuery, Snowflake, a…

  - [What Is a Data Warehouse?](https://www.oracle.com/database/what-is-a-data-warehouse/)
  - [What is a Data Warehouse?](https://www.youtube.com/watch?v=k4tK2ttdSDg)

- **Google BigQuery** `(layout)`
  - BigQuery is a managed, serverless data warehouse product by Google, offering scalable analysis over large quantities of data. It is a Platform as a Service (PaaS) that supports qu…
  - [BigQuery overview](https://cloud.google.com/bigquery/docs/introduction)
  - [From data warehouse to autonomous data and AI platform](https://cloud.google.com/bigquery)
  - [What is BigQuery?](https://www.youtube.com/watch?v=d3MDxC_iuaw)
- **Snowflake** `(layout)`
  - Snowflake is a cloud-based data platform that provides a data warehouse as a service. It allows organizations to store, analyze, and share data, offering features like data engine…
  - [Snowflake Docs](https://docs.snowflake.com/)
  - [Snowflake in 20 minutes](https://docs.snowflake.com/en/user-guide/tutorials/snowflake-in-20minutes)
  - [Learn Snowflake in 2 Hours](https://www.youtube.com/watch?v=mP3QbYURT9k)
- **Amazon Redshift** `(layout)`
  - Amazon Redshift is a cloud-based data warehouse service from Amazon that lets you store and analyze large amounts of data quickly. It’s designed for running complex queries on hug…
  - [Amazon Redshift](https://aws.amazon.com/redshift/)
  - [Getting Started with Amazon Redshift - AWS Online Tech Talks](https://www.youtube.com/watch?v=dfo4J5ZhlKI)

## 20. What is Data Warehouse?

A data warehouse is a centralized repository for storing large volumes of structured, historical data from multiple sources. It is optimized for analytical queries rather than transactional operations. Data warehouses power business intelligence, reporting, a…

  - [What Is a Data Warehouse?](https://www.oracle.com/database/what-is-a-data-warehouse/)
  - [What is a Data Warehouse?](https://www.youtube.com/watch?v=k4tK2ttdSDg)

*No subtopics.*

## 21. Data Warehousing Architectures

Data warehousing architectures describe how data is organized, stored, and accessed across a warehouse system. Common patterns include traditional ETL-based warehouses, cloud-native warehouses, data lakehouse architectures, and federated query systems. The ch…

*No subtopics.*

## 22. Data Lake

A data lake is a centralized storage repository that holds large amounts of raw data in its native format, including structured, semi-structured, and unstructured data. Unlike a data warehouse, a data lake does not enforce a schema on ingestion. Data is store…

  - [Data Lake Definition](https://azure.microsoft.com/en-gb/resources/cloud-computing-dictionary/what-is-a-data-lake)
  - [What is a Data Lake?](https://www.youtube.com/watch?v=LxcH6z8TFpI)

- **Databricks Delta Lake** `(layout)`
  - Delta Lake is the optimized storage layer that provides the foundation for tables in a lakehouse on Databricks. Delta Lake is open source software that extends Parquet data files…
  - [The Delta Lake Series — Fundamentals and Performance](https://www.databricks.com/resources/ebook/the-delta-lake-series-fundamentals-performance)
  - [What is Delta Lake in Databricks?](https://docs.databricks.com/aws/en/delta)
  - [Delta Lake](https://www.databricks.com/resources/demos/videos/lakehouse-platform/delta-lake)
- **Snowflake** `(layout)`
  - Snowflake is a cloud-based data platform that provides a data warehouse as a service. It allows organizations to store, analyze, and share data, offering features like data engine…
  - [Snowflake Docs](https://docs.snowflake.com/)
  - [Snowflake in 20 minutes](https://docs.snowflake.com/en/user-guide/tutorials/snowflake-in-20minutes)
  - [Learn Snowflake in 2 Hours](https://www.youtube.com/watch?v=mP3QbYURT9k)
- **Onehouse** `(layout)`
  - Onehouse Managed Lakehouse is a cloud-native SaaS product built on top of Apache Hudi. It replaces painful, inefficient do-iy-yourseld data lake management around file sizing, mas…
  - [Onehouse](https://www.onehouse.ai/)

## 23. Cloud Computing

Cloud computing refers to the delivery of computing resources, including servers, storage, databases, networking, and software, over the internet. Major cloud providers offer on-demand infrastructure that scales with usage and is billed per consumption. Cloud…

  - [Cloud Computing - IBM](https://www.ibm.com/think/topics/cloud-computing)
  - [What is Cloud Computing? - Azure](https://azure.microsoft.com/en-gb/resources/cloud-computing-dictionary/what-is-cloud-computing)
  - [What is Cloud Computing? - Amazon Web Services](https://www.youtube.com/watch?v=mxT233EdY5c)

*No subtopics.*

## 24. Types of Data Ingestion

The primary types of data ingestion are Batch, Streaming, and Hybrid. Batch ingestion processes data in large, scheduled chunks, suitable for non-time-sensitive tasks like monthly reports. Streaming (or Real-time) ingestion handles data as it arrives, ideal f…

- **Batch**
  - Batch processing is a method in which large volumes of collected data are processed in chunks or batches. This approach is especially effective for resource-intensive jobs, repeti…
  - [What is Batch Processing?](https://aws.amazon.com/what-is/batch-processing/)
  - [Batch And Streaming Demystified For Unification](https://towardsdatascience.com/batch-and-streaming-demystified-for-unification-dee0b48f921d/)
- **Hybrid**
  - Hybrid data ingestion combines aspects of both real-time and batch ingestion. This approach gives you the flexibility to adapt your data ingestion strategy as your needs evolve. F…
  - [What is Data Ingestion: Types, Tools, and Real-Life Use Cases](https://estuary.dev/blog/data-ingestion/)
  - [Lambda Architecture](https://www.databricks.com/glossary/lambda-architecture)
  - [What is Micro Batching: A Comprehensive Guide 101](https://hevodata.com/learn/micro-batching/)
- **Realtime**
  - Real-time processing, also known as streaming processing, involves the immediate ingestion, as well as analysis, of data as it is generated, providing instantaneous insights and e…

## 25. Data Pipelines

Data pipelines are a series of automated processes that transport and transform data from various sources to a destination for analysis or storage. They typically involve steps like data extraction, cleaning, transformation, and loading (ETL) into databases,…

  - [What is a Data Pipeline? - IBM](https://www.ibm.com/topics/data-pipeline)
  - [What are Data Pipelines?](https://www.youtube.com/watch?v=oKixNpz6jNo)

*No subtopics.*

## 26. Cluster Computing Basics

Cluster computing refers to using a group of connected machines that work together as a single system to process data. It enables workloads that are too large or slow for a single machine by distributing computation across multiple nodes. Concepts like job sc…

- **Distributed File Systems** `(layout)`
  - A Distributed File System (DFS) allows multiple computers to access and share files across a network as if they were stored on a single local machine. It distributes data across m…
  - [What is a Distributed File System (DFS)? A Complete Guide](http://starwindsoftware.com/blog/what-is-a-distributed-file-system-dfs-a-complete-guide/)

## 27. Big Data Tools

Big data tools are designed to process and analyze datasets too large to handle with traditional single-machine tools. They distribute computation across clusters and are optimized for throughput at scale. The most widely used big data processing framework is…

  - [What is Big Data?](https://cloud.google.com/learn/what-is-big-data?hl=en)
  - [Introduction to Big Data with Spark and Hadoop](http://youtube.com/watch?v=vHlwg4ciCsI&t=80s&ab_channel=freeCodeAcademy)

- **Apache Spark**
  - Apache Spark is a distributed data processing engine for large-scale batch and streaming workloads. It processes data in memory across a cluster, making it significantly faster th…
  - [ApacheSpark](https://spark.apache.org/documentation.html)
  - [Spark By Examples](https://sparkbyexamples.com)
- **Cluster Management Tools** `(layout)`
  - Cluster management software maximizes the work that a cluster of computers can perform. A cluster manager balances workload to reduce bottlenecks, monitors the health of the eleme…

## 28. Containers & Orchestration

Containers package an application and its dependencies into a portable, isolated unit that runs consistently across environments. Container orchestration automates the deployment, scaling, and management of these containers across a cluster. Together, contain…

  - [What are Containers?](https://cloud.google.com/learn/what-are-containers)
  - [Containers - The New Stack](https://thenewstack.io/category/containers/)
  - [What are Containers?](https://www.youtube.com/playlist?list=PLawsLZMfND4nz-WDBZIj8-nbzGFD4S9oz)
  - [Why You Need Data Orchestration](https://www.youtube.com/watch?v=ZtlS5-G-gng)

- **Docker** `(layout)`
  - Docker is the most widely used platform for building, shipping, and running containers. It packages code and its dependencies into a lightweight, portable image that runs the same…
  - [Visit Dedicated Docker Roadmap](https://roadmap.sh/docker)
  - [Docker Documentation](https://docs.docker.com/)
  - [Docker Tutorial](https://www.youtube.com/watch?v=RqTEHSBrYFw)
  - +1 more
- **Kubernetes**
  - Kubernetes is an open-source system for automating the deployment, scaling, and operation of containerized applications. It manages clusters of containers across multiple nodes an…
  - [Visit the Dedicated Kubernetes Roadmap](https://roadmap.sh/kubernetes)
  - [Kubernetes Documentation](https://kubernetes.io/docs/home/)
  - [Kubernetes: An Overview](https://thenewstack.io/kubernetes-an-overview/)
  - +1 more
- **CircleCI** `(layout)`
  - CircleCI is a CI/CD service that can be integrated with GitHub, BitBucket and GitLab repositories. The service that can be used as a SaaS offering or self-managed using your own r…
  - [CircleCI](https://circleci.com/)
  - [CircleCI Documentation](https://circleci.com/docs)
  - [Configuration Tutorial](https://circleci.com/docs/config-intro)
- **Google Cloud GKE**
  - Google Kubernetes Engine (GKE) is Google Cloud's managed Kubernetes service. It handles cluster provisioning, upgrades, and scaling automatically, reducing the operational burden…
  - [GKE](https://cloud.google.com/kubernetes-engine)
  - [What is Google Kubernetes Engine (GKE)?](https://www.youtube.com/watch?v=Rl5M1CzgEH4)
- **AWS EKS**
  - Amazon EKS (Elastic Kubernetes Service) is AWS's managed Kubernetes service. It runs the Kubernetes control plane across multiple availability zones and integrates with AWS servic…
  - [Amazon Elastic Kubernetes Service (EKS)](https://aws.amazon.com/eks/)
  - [Concepts of Amazon EKS](https://docs.aws.amazon.com/eks/)

## 29. CI/CD

CI/CD (Continuous Integration and Continuous Delivery) is a set of practices and tools for automating the testing and deployment of code changes. In data engineering, CI/CD pipelines validate pipeline code, run tests, and deploy updates to production automati…

  - [What is CI/CD? Continuous Integration and Continuous Delivery](https://www.guru99.com/continuous-integration.html)
  - [Continuous Integration vs Delivery vs Deployment](https://www.guru99.com/continuous-integration-vs-delivery-vs-deployment.html)
  - [CI/CD Pipeline: Learn with Example](https://www.guru99.com/ci-cd-pipeline.html)

- **GitHub Actions**
  - GitHub Actions is a CI/CD platform built into GitHub. It allows developers to define automated workflows as YAML files that trigger on code events like pushes and pull requests. G…
  - [GitHub Actions Documentation](https://docs.github.com/en/actions)
- **GitLab CI**
  - GitLab offers a CI/CD service that can be used as a SaaS offering or self-managed using your own resources. You can use GitLab CI with any GitLab hosted repository, or any BitBuck…
  - [GitLab Documentation](https://docs.gitlab.com/)
  - [Get Started with GitLab CI](https://docs.gitlab.com/ee/ci/quick_start/)
  - [Learn GitLab Tutorials](https://docs.gitlab.com/ee/tutorials/)
  - +1 more
- **ArgoCD** `(layout)`
  - Argo CD is a declarative GitOps continuous delivery tool for Kubernetes. It continuously monitors a Git repository and ensures that the state of the Kubernetes cluster matches the…
  - [Argo CD - Argo Project](https://argo-cd.readthedocs.io/en/stable/)
  - [ArgoCD Tutorial for Beginners](https://www.youtube.com/watch?v=MeU5_k9ssrs)
  - [What is ArgoCD](https://www.youtube.com/watch?v=p-kAqxuJNik)

## 30. Monitoring

Monitoring is the practice of collecting and analyzing metrics, logs, and events from running systems to track their health and performance. For data pipelines, monitoring covers job success rates, data freshness, latency, and resource usage. Good monitoring…

  - [12 Best Data Observability Tools: Pros, Cons and Pricing](https://roadmap.sh/data-engineer/observability-tools)

- **Prometheus**
  - Prometheus is a free software application used for event monitoring and alerting. It records real-time metrics in a time series database built using a HTTP pull model, with flexib…
  - [Prometheus Documentation](https://prometheus.io/docs/introduction/overview/)
  - [Getting Started with Prometheus](https://prometheus.io/docs/tutorials/getting_started/)
- **Datadog** `(layout)`
  - Datadog is a monitoring and analytics platform for large-scale applications. It encompasses infrastructure monitoring, application performance monitoring, log management, and user…
  - [Datadog Documentation](https://docs.datadoghq.com/)
- **Sentry**
  - Sentry tracks your software performance, measuring metrics like throughput and latency, and displaying the impact of errors across multiple systems. Sentry captures distributed tr…
  - [Sentry Documentation](https://docs.sentry.io/)
- **Integration Testing** `(layout)`
  - Integration Testing is a type of testing where software modules are integrated logically and tested as a group. A typical software project consists of multiple software modules co…
  - [Integration Testing Tutorial](https://www.guru99.com/integration-testing.html)
- **New Relic**
  - New Relic is an observability platform that helps you build better software. You can bring in data from any digital source so that you can fully understand your system and how to…
  - [Learn New Relic](https://learn.newrelic.com/)
- **End-to-End Testing** `(layout)`
  - End-to-end or (E2E) testing is a form of testing used to assert your entire application works as expected from start to finish or "end-to-end". E2E testing differs from unit testi…
  - [End to End Testing](https://microsoft.github.io/code-with-engineering-playbook/automated-testing/e2e-testing/)
  - [End to End Testing: Importance, Process, Best Practices & Frameworks](https://testgrid.io/blog/end-to-end-testing-a-detailed-guide/)

## 31. Testing

Testing in data engineering involves verifying that pipelines, transformations, and data outputs behave correctly. This includes unit tests for individual functions, integration tests for pipeline components, and data quality tests that validate the output da…

  - [What is Software Testing?](https://www.guru99.com/software-testing-introduction-importance.html)
  - [Testing Pyramid](https://www.browserstack.com/guide/testing-pyramid-for-test-automation)

- **A/B Testing** `(layout)`
  - A/B testing is a way to compare two versions of something to see which one works better. You split your audience into two groups, one sees version A, the other sees version B — an…
  - [A software engineer's guide to A/B testing](https://posthog.com/product-engineers/ab-testing-guide-for-engineers)
  - [A/B Testing for Beginners](https://www.youtube.com/watch?v=VpTlNRUcIDo)

## 32. Messaging Systems

Messaging systems, commonly known as messaging queues, make it possible for applications to communicate asynchronously, by sending messages to each other via a queue. A message queue provides temporary storage between the sender and the receiver so that the s…

  - [Messaging Queues](https://aws.amazon.com/message-queue/)
  - [Messaging Queues Tutorial](https://www.tutorialspoint.com/inter_process_communication/inter_process_communication_message_queues.htm)

- **What and why use them?**
  - Messaging systems solve the problem of tight coupling between systems. Instead of one service directly calling another, it sends a message to a broker, and the consumer reads it w…
- **Async vs Sync Communication**
  - Synchronous communication means the sender waits for a response before continuing. Asynchronous communication means the sender sends a message and continues without waiting. Messa…
  - [Synchronous And Asynchronous Data Transmission: The Differences And How to Use Them](https://www.computer.org/publications/tech-news/trends/synchronous-asynchronous-data-transmission)
  - [Synchronous vs Asynchronous Communication: What’s the Difference?](https://www.getguru.com/reference/synchronous-vs-asynchronous-communication)
- **Messages vs Streams**
  - Messages are discrete, individual units of data sent from a producer to a consumer. Streams are continuous, ordered sequences of data that consumers process in real time or replay…
- **Smoke Testing** `(layout)`
  - Smoke Testing is a software testing process that determines whether the deployed software build is stable or not. Smoke testing is a confirmation for QA team to proceed with furth…
  - [Smoke Testing | Software Testing](https://www.guru99.com/smoke-testing.html)
- **Best Practices**
  - Best practices for messaging systems include designing idempotent consumers to handle duplicate delivery, setting appropriate retention and replication policies, monitoring consum…
  - [Best Practices for Message Queue Architecture](https://abhishek-patel.medium.com/best-practices-for-message-queue-architecture-f69d47e3565)

## 33. Infrastructure as Code - IaC

Infrastructure as Code (IaC) is the practice of managing and provisioning infrastructure through machine-readable configuration files rather than manual processes. Tools like Terraform, AWS CloudFormation, and Pulumi allow teams to define infrastructure decla…

  - [What is Infrastructure as Code?](https://aws.amazon.com/what-is/iac/)
  - [Infrastructure as Code](https://en.wikipedia.org/wiki/Infrastructure_as_code)
  - [What is Infrastructure as Code?](https://www.youtube.com/watch?v=zWw2wuiKd5o)

- **Declarative vs Imperative**
  - When it comes to Infrastructure as Code (IaC), there are two fundamental styles: imperative and declarative. In **imperative IaC**, you specify a list of steps the IaC tool should…
  - [Infrastructure as Code: From Imperative to Declarative and Back Again](https://thenewstack.io/infrastructure-as-code-from-imperative-to-declarative-and-back-again/)
  - [Declarative vs Imperative Programming for Infrastructure as Code (IaC)](https://www.copado.com/resources/blog/declarative-vs-imperative-programming-for-infrastructure-as-code-iac)
- **Idempotency**
  - Idempotency is a crucial concept in IaC. An idempotent operation produces the same result regardless of how many times it’s executed. In the context of IaC, this means that applyi…
  - [Why idempotence was important to DevOps](https://dev.to/startpher/why-idempotence-was-important-to-devops-2jn3)
  - [Idempotency: The Secret to Seamless DevOps and Infrastructure](https://medium.com/@tiwari.sushil/idempotency-the-secret-to-seamless-devops-and-infrastructure-bf22e63e1be5)
- **Reusability**
  - One of the goals of Infrastructure as Code (IaC) is to create modular, standardized units of code—like modules or templates that can be used across multiple projects, environments…
  - [What is Infrastructure as Code (IaC)?](https://www.redhat.com/en/topics/automation/what-is-infrastructure-as-code-iac)
- **Environmental Management**
  - Environmental management, or Environment as Code (EaC) takes the concept of Infrastructure as Code (IaC) one step further. EaC applies DevOps principles to manage and automate ent…
  - [EWhat Is Environment as Code (EaaC)?](https://www.bunnyshell.com/blog/what-is-environment-as-code-eaac/)

## 34. Data Analytics

Data analytics is the process of examining datasets to draw conclusions and support decision-making. It covers a spectrum from descriptive analytics (what happened) to diagnostic (why it happened), predictive (what might happen), and prescriptive (what to do)…

  - [Introduction to Data Analytics](https://www.coursera.org/learn/introduction-to-data-analytics)
  - [The 4 Types of Data Analysis: Ultimate Guide](https://careerfoundry.com/en/blog/data-analytics/different-types-of-data-analysis/)
  - [Descriptive vs Diagnostic vs Predictive vs Prescriptive Analytics: What's the Difference?](https://www.youtube.com/watch?v=QoEpC7jUb9k)
  - [Types of Data Analytics](https://www.youtube.com/watch?v=lsZnSgxMwBA)

*No subtopics.*

## 35. Business Intelligence

Business intelligence (BI) refers to the tools and processes used to collect, analyze, and visualize business data to support decisions. BI platforms connect to data warehouses and allow business users to build reports and dashboards without writing code. Com…

  - [Visit the Dedicated BI Analyst Roadmap](https://roadmap.sh/bi-analyst)
  - [What is business intelligence (BI)?](https://www.ibm.com/think/topics/business-intelligence)
  - [Business intelligence: A complete overview](https://www.tableau.com/business-intelligence/what-is-business-intelligence)
  - [What is business intelligence?](https://www.youtube.com/watch?v=l98-BcB3UIE)

*No subtopics.*

## 36. Reverse ETL

Reverse ETL is the process of extracting data from a data warehouse, transforming it to fit the requirements of operational systems, and then loading it into those other systems. This approach contrasts with traditional ETL, where data is extracted from opera…

  - [What is Reverse ETL?](https://www.youtube.com/watch?v=DRAGfc5or2Y)

- **ETL vs Reverse ETL**
  - ETL (Extract, Transform, Load) moves data from operational systems into a data warehouse for analysis. Reverse ETL goes in the opposite direction, syncing processed data from the…
  - [What is ETL?](https://www.snowflake.com/guides/what-etl)
  - [ETL vs Reverse ETL vs Data Activation](https://airbyte.com/data-engineering-resources/etl-vs-reverse-etl-vs-data-activation)
  - [ETL vs Reverse ETL: An Overview, Key Differences, & Use Cases](https://portable.io/learn/etl-vs-reverse-etl)
- **Reverse ETL Usecases**
  - Common use cases for reverse ETL include syncing customer health scores to a CRM, pushing segmented user lists to a marketing automation platform, and sending product usage data t…

## 37. Authentication vs Authorization

Authentication and authorization are popular terms in modern computer systems that often confuse people. **Authentication** is the process of confirming the identity of a user or a device (i.e., an entity). During the authentication process, an entity usually…

  - [Basic Authentication](https://roadmap.sh/guides/basic-authentication)
  - [What is Authentication vs Authorization?](https://auth0.com/intro-to-iam/authentication-vs-authorization)

*No subtopics.*

## 38. Encryption

Encryption is used to protect data from being stolen, changed, or compromised and works by scrambling data into a secret code that can only be unlocked with a unique digital key. Encrypted data can be protected while at rest on computers or in transit between…

  - [What is Encryption?](https://cloud.google.com/learn/what-is-encryption)
  - [What is Encryption?](https://www.youtube.com/watch?v=9chKCUQ8_VQ)

- **Data Quality** `(layout)`
  - Data quality refers to how well data meets the requirements for its intended use in terms of accuracy, completeness, consistency, timeliness, and validity. Poor data quality leads…

## 39. Tokenization

Tokenization replaces sensitive data values with non-sensitive placeholders called tokens. The original value is stored securely in a token vault, and the token can be used in systems that do not need the actual data. Tokenization is used to protect payment c…

  - [Explaining Tokens — the Language and Currency of AI](https://blogs.nvidia.com/blog/ai-tokens-explained/)

- **Data Lineage** `(layout)`
  - **Data Lineage** refers to the life-cycle of data, including its origins, movements, characteristics and quality. It's a critical component in Data Engineering for tracking the jo…
  - [What is Data Lineage? - IBM](https://www.ibm.com/topics/data-lineage)

## 40. Data Masking

Data masking is a process that creates a copy of real data but replaces sensitive information with false but realistic-looking data, preserving the format and structure of the original data for non-production uses like software testing, training, and developm…

  - [Data masking](https://en.wikipedia.org/wiki/Data_masking)
  - [What is data masking?](https://aws.amazon.com/what-is/data-masking/)

- **Metadata Management** `(layout)`
  - Metadata management involves capturing, storing, and governing information about data assets, including their structure, origin, ownership, and usage. A metadata catalog makes dat…

## 41. Data Obfuscation

Statistical data obfuscation involves altering the values of sensitive data in a way that preserves the statistical properties and relationships within the data. It ensures that the masked data maintains the overall distribution, patterns, and correlations of…

- **Data Interoperability** `(layout)`
  - Data interoperability is the ability of diverse systems and applications to access, exchange, and cooperatively use data in a coordinated and meaningful way, even across organizat…
  - [Data Interoperability](https://www.sciencedirect.com/topics/computer-science/data-interoperability)
  - [What is Data Interoperability? – Exploring the Process and Benefits](https://www.codelessplatforms.com/blog/what-is-data-interoperability/)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Python is recommended

- **Java**
  - Java has had a big influence on data engineering because many core big data tools and frameworks, like Hadoop, Spark (originally in Scala, which runs on the JVM), and Kafka, are b…
- **Go**
  - Go is a compiled language developed by Google, known for its simplicity, fast execution, and strong concurrency model. In data engineering, it is used to build lightweight, high-t…

### Understand Different Steps

- **APIs**
  - APIs (Application Programming Interfaces) expose data from external services in a structured format, typically JSON or XML over HTTP. Many data pipelines pull data from third-part…
- **Data Normalization**
  - Data normalization is the process of organizing a relational database to reduce redundancy and improve data integrity. It involves decomposing tables into smaller, related ones ac…

### Relational Databases

- **Learn SQL Concepts**
  - SQL stands for Structured Query Language. It is a standardized programming language designed to manage and interact with relational database management systems (RDBMS). SQL allows…
- **Indexing**
  - Indexes are data structures that speed up query performance by allowing the database to find rows without scanning the entire table. They are created on one or more columns and co…
- **Transactions**
  - Transactions in SQL are units of work that group one or more database operations into a single, atomic unit. They ensure data integrity by following the ACID properties: Atomicity…
- **MySQL**
  - MySQL is an open-source relational database management system (RDBMS) known for its speed, reliability, and ease of use. It uses SQL (Structured Query Language) for database inter…
- **PostgreSQL**
  - PostgreSQL is an open-source relational database known for its standards compliance, extensibility, and advanced feature set. It supports complex queries, JSON storage, full-text…
- **MariaDB**
  - MariaDB server is a community developed fork of MySQL server. Started by core members of the original MySQL team, MariaDB actively works with outside developers to deliver the mos…
- **Aurora DB**
  - Amazon Aurora (Aurora) is a fully managed relational database engine that's compatible with MySQL and PostgreSQL. Aurora includes a high-performance storage subsystem. Its MySQL-…
- **Oracle**
  - Oracle Database is a commercial relational database system widely used in enterprise environments. It is known for its robustness, advanced features, and support for very large-sc…
- **MS SQL**
  - Microsoft SQL Server (MS SQL) is a relational database developed by Microsoft, commonly used in enterprise and Windows-based environments. It integrates tightly with the Microsoft…

### Other side boxes

- **Data Modelling Techniques**
  - Data modelling is the process of defining how data is structured and related within a storage system. Common techniques include entity-relationship (ER) modelling for transactiona…
- **Kubernetes**
  - Kubernetes is an open-source container orchestration system that automates the deployment, scaling, and management of containerized applications. In data engineering, it is used t…
- **Apache Hadoop YARN**
  - Apache Hadoop YARN (Yet Another Resource Negotiator) is the part of Hadoop that manages resources and runs jobs on a cluster. It has a ResourceManager that controls all cluster re…
- **Unit Testing**
  - Unit testing is where individual **units** (modules, functions/methods, routines, etc.) of software are tested to ensure their correctness. This low-level testing ensures smaller…

### Data Warehousing

- **HBase**
  - HBase is a column-oriented No-SQL database management system that runs on top of Hadoop Distributed File System (HDFS), a main component of Apache Hadoop. HBase provides a fault-t…

### Other Data Architectures

- **DynamoDB**
  - Amazon DynamoDB is a fully managed key-value and document database service on AWS. It provides single-digit millisecond performance at any scale and handles replication and scalin…
- **Data Mart**
  - A data mart is a subset of a data warehouse, focused on a specific business function or department. A data mart is streamlined for quicker querying and a more straightforward setu…
- **Metadata-first Architecture**
  - A metadata-first architecture treats metadata as a first-class citizen in data system design. Rather than just documenting data after the fact, metadata is captured and used activ…
- **Serverless Options**
  - Serverless data storage involves using cloud provider services for databases and object storage that automatically scale infrastructure and implement a consumption-based, pay-as-y…
- **Amazon EC2 (Compute)**
  - Amazon EC2 (Elastic Compute Cloud) provides virtual servers in the AWS cloud. Users can choose instance types optimized for compute, memory, or storage, and pay only for what they…
- **S3**
  - Amazon S3 (Simple Storage Service) is an object storage service offered by Amazon Web Services (AWS). It provides scalable, secure and durable storage on the internet. Designed fo…

### AWS

- **Amazon RDS (Database)**
  - Amazon RDS (Relational Database Service) is a managed relational database service from AWS that supports MySQL, PostgreSQL, MariaDB, Oracle, and MS SQL Server. It handles provisio…
- **Glue (ETL)**
  - AWS Glue is a fully managed ETL service that automates the discovery, cataloging, and transformation of data. It includes a data catalog for storing metadata, a job scheduler, and…
- **Azure Virtual Machines**
  - Azure Virtual Machines (VMs) enable virtualization without requiring hardware investments. They provide customizable environments for development, testing, and cloud applications…
- **Azure Blob Storage**
  - Azure Blob Storage is Microsoft's object storage solution for the cloud. “Blob” stands for Binary Large Object, a term used to describe storage for unstructured data like text, im…

### ETL Process

- **Extract Data**
  - The first step in ETL processes involves extract data from data sources to a staging area. Data can come in various types and formats, from SQL or NoSQL databases and plan text to…

### Azure

- **Azure SQL Database**
  - Azure SQL Database is a fully managed Platform as a Service (PaaS) offering. It abstracts the underlying infrastructure, enabling developers to focus on building and deploying app…
- **Data Factory (ETL)**
  - Data Factory, most commonly referring to Microsoft's Azure Data Factory, is a cloud-based data integration service that allows you to create, schedule, and orchestrate workflows t…
- **Compute Engine (Compute)**
  - Google Cloud Compute Engine provides virtual machine instances on Google's infrastructure. It supports custom machine types, preemptible VMs for cost savings, and integration with…

### Data Pipeline Tools

- **Transform Data**
  - In the second step, ETL tools transform and consolidate the raw data in the staging area to prepare it for the target data warehouse. The data transformation phase is normally the…
- **Load Data**
  - In the third step, the transformed data is moved from the staging area into the targe data storage solution, such as a data warehouse or data lake. For most organizations, the dat…
- **Apache Airflow**
  - Apache Airflow is an open-source tool that helps you schedule, organize, and monitor workflows. Think of it like a to-do list for your data tasks, but smarter — you can set tasks…
- **dbt**
  - dbt, also known as the data build tool, is designed to simplify the management of data warehouses and transform the data within. This is primarily the T, or transformation, within…
- **Luigi**
  - Luigi is a powerful, easy-to-use open-source framework for building data pipelines with Python. It handles dependency resolution, workflow management, visualization etc. Luigi hel…
- **Prefect**
  - Prefect is an open-source orchestration engine that turns your Python functions into production-grade data pipelines with minimal friction. You can build and schedule workflows in…
- **What is Cluster Computing**
  - Cluster computing is a model where multiple computers are networked together to act as a unified processing system. Tasks are split across nodes in the cluster and executed in par…
- **HDFS**
  - HDFS (Hadoop Distributed File System) is Hadoop’s primary storage system. It is designed to reliably store data across a cluster of machines. Its architecture is set up for this t…
- **Job Scheduling**
  - A scheduling system manages and distributes computational jobs across multiple interconnected computers (a cluster) to optimize resource utilization and job completion. The goal i…

### Google Cloud

- **Google Cloud Storage**
  - Google Cloud Storage (GCS) is a scalable, secure, and durable object storage service within Google Cloud Platform (GCP) designed for storing and retrieving unstructured data of an…
- **Cloud SQL (Database)**
  - Google Cloud SQL is a fully-managed, cost-effective and scalable database service that makes it easy to set-up, maintain, manage and administer MySQL, PostgreSQL, and SQL Server d…
- **Dataflow**
  - Dataflow is a Google Cloud service that provides unified stream and batch data processing at scale. Typical use cases for Dataflow include Data movement,ETL processes, BI dashboar…

### Hadoop Ecosystem

- **HDFS**
  - HDFS (Hadoop Distributed File System) is Hadoop’s primary storage system. It is designed to reliably store data across a cluster of machines. Its architecture is set up for this t…
- **Apache Hadoop YARN**
  - Apache Hadoop YARN (Yet Another Resource Negotiator) is the part of Hadoop that manages resources and runs jobs on a cluster. It has a ResourceManager that controls all cluster re…
- **MapReduce**
  - MapReduce is a prominent data processing technique used by Data Analysts around the world. It allows them to handle large data sets with complex, unstructured data efficiently. Ma…

### Data Serving

- **Functional Testing**
  - Functional testing is a type of software testing that validates the software system against the functional requirements/specifications. The purpose of functional tests is to test…

### Common Tools

- **Load Testing**
  - Load Testing is a type of Performance Testing that determines the performance of a system, software product, or software application under real-life-based load conditions. Load te…
- **Apache Kafka**
  - Apache Kafka is an open-source stream-processing software platform developed by LinkedIn and donated to the Apache Software Foundation. It is written in Scala and Java and operate…
- **RabbitMQ**
  - RabbitMQ is an open-source message broker that implements the AMQP protocol. It routes messages between producers and consumers using exchanges and queues, supporting patterns lik…
- **AWS SQS**
  - Amazon Simple Queue Service (Amazon SQS) offers a secure, durable, and available hosted queue that lets you integrate and decouple distributed software systems and components. Ama…
- **AWS SNS**
  - Amazon SNS (Simple Notification Service) is a fully managed pub/sub messaging service from AWS. It allows a single message to be sent to multiple subscribers simultaneously throug…
- **Terraform**
  - Terraform is an open-source infrastructure as code (IaC) tool developed by HashiCorp, used to define, provision, and manage cloud and on-premises infrastructure using declarative…
- **OpenTofu**
  - OpenTofu is an infrastructure as code tool that lets you define both cloud and on-prem resources in human-readable configuration files that you can version, reuse, and share. You…
- **AWS CDK**
  - The AWS Cloud Development Kit (AWS CDK) is an open-source software development framework used to provision cloud infrastructure resources in a safe, repeatable manner through AWS…
- **Google Deployment Mgr.**
  - Google Cloud Deployment Manager is an infrastructure deployment service that automates the creation and management of Google Cloud resources. It provides users with flexible templ…

### BI Tools

- **Microsoft Power BI**
  - Microsoft Power BI is a business intelligence and data visualization platform from Microsoft. It connects to a wide range of data sources and allows users to build interactive das…
- **Streamlit**
  - Streamlit is a free and open-source framework to rapidly build and share machine learning and data science web apps. It is a Python-based library specifically designed for data an…
- **Tableau**
  - Tableau is a powerful data visualization tool utilized extensively by data analysts worldwide. Its primary role is to transform raw, unprocessed data into an understandable format…
- **Looker**
  - Looker is a Google cloud-based business intelligence and data analytics platform. It allows users to explore, analyze, and visualize data to gain insights and make data-driven dec…

### Data and AI Regulations

- **Hightouch**
  - Hightouch is a reverse ETL and AI platform crafted for marketing and personalization, allowing companies to uncover insights, execute campaigns, and develop AI agents using their…
- **Census**
  - Census is a reverse ETL platform that synchronizes data from a data warehouse to various business applications and SaaS apps like Salesforce and Hubspot. It's a crucial part of th…
- **Segment**
  - Segment is an analytics platform that provides a single API for collecting, storing, and routing customer data from various sources. With Segment, data engineers can easily add an…
- **GDPR**
  - GDPR (General Data Protection Regulation) is a data privacy law enacted by the European Union that governs how personal data of EU residents is collected, stored, processed, and s…
- **ECPA**
  - The Electronic Communications Privacy Act (ECPA) is a US federal law that regulates government access to electronic communications and stored data. It sets rules for when law enfo…
- **EU AI Act**
  - The Artificial Intelligence Act of the European Union, also known as the EU AI Act, is a comprehensive regulatory framework that is established to ensure safety and that fundament…

### Data Governance & Privacy

- **Data Quality**
  - Data quality refers to the degree to which a dataset is accurate, complete, consistent, relevant, and timely, making it fit for its intended use. High-quality data is reliable and…

## Needs a human look

- 3 archived items could not be placed

## Unplaced archived items

- Machine Learning - A Key Concept for Data Analysts (`S8XMtFKWlnUqADElFp0Zw`): no matching graph node
- MLOps (`VQv-c7buU2l-IDzRZBMRo`): no matching graph node
- Streaming (`wwPO5Uc6qnwYgibrbPn7y`): no matching graph node
