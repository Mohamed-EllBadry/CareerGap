# PostgreSQL DBA

**Track:** `postgresql-dba`
**Type:** role
**Source stats:** 170 content boxes, 26 content edges, 9 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction to PostgreSQL

PostgreSQL is a powerful, open-source Object-Relational Database Management System (ORDBMS) that is known for its robustness, extensibility, and SQL compliance. It was initially developed at the University of California, Berkeley, in the 1980s and has since b…

  - [PostgreSQL](https://www.postgresql.org/)
  - [PostgreSQL Documentation](https://www.postgresql.org/docs/)
  - [History of POSTGRES to PostgreSQL](https://www.postgresql.org/docs/current/history.html)

- **What are Relational Databases?**
  - Relational databases are a type of database management system (DBMS) that stores and organizes data in a structured format called tables. These tables are made up of rows, also kn…
  - [Databases and SQL](https://www.edx.org/course/databases-5-sql)
  - [Relational Databases](https://www.ibm.com/cloud/learn/relational-databases)
  - [Intro To Relational Databases](https://www.udacity.com/course/intro-to-relational-databases--ud197)
  - +1 more
- **RDBMS Benefits and Limitations**
  - Relational Database Management Systems (RDBMS) offer several benefits, including robust data integrity through ACID (Atomicity, Consistency, Isolation, Durability) compliance, pow…
  - [15 Advantages and Disadvantages of RDBMS](https://trainings.internshala.com/blog/advantages-and-disadvantages-of-rdbms/)
  - [Top 11 Advantages and Disadvantages of RDBMS You Should Know](https://webandcrafts.com/blog/advantages-disadvantages-rdbms)
- **Columns in PostgreSQL** `(layout)`
  - Columns are a fundamental component of PostgreSQL's object model. They are used to store the actual data within a table and define their attributes such as data type, constraints,…
  - [Columns](https://www.postgresql.org/docs/current/ddl-alter.html)
  - [PostgreSQL ADD COLUMN](https://www.w3schools.com/postgresql/postgresql_add_column.php)
- **PostgreSQL vs NoSQL**
  - PostgreSQL, a powerful open-source relational database system, excels in handling complex queries, ensuring data integrity, and supporting ACID transactions, making it ideal for a…
  - [What’s the Difference Between MongoDB and PostgreSQL?](https://aws.amazon.com/compare/the-difference-between-mongodb-and-postgresql/)
  - [MongoDB vs. PostgreSQL: Key differences and when to use each](https://roadmap.sh/mongodb/vs-postgresql)
- **Schemas** `(layout)`
  - Schemas are an essential part of PostgreSQL's object model, and they help provide structure, organization, and namespacing for your database objects. A schema is a collection of d…
  - [Schemas](https://www.postgresql.org/docs/current/ddl-schemas.html)
  - [Schema in PostgreSQL](https://hasura.io/learn/database/postgresql/core-concepts/1-postgresql-schema/)
- **PostgreSQL vs. Other Databases**
  - PostgreSQL stands out among other RDBMS options due to its open-source nature, advanced features, and robust performance. Unlike proprietary systems like Oracle or Microsoft SQL S…
  - [PostgreSQL vs MySQL: The Critical Differences](https://www.integrate.io/blog/postgresql-vs-mysql-which-one-is-better-for-your-use-case/)
  - [What's the difference between PostgreSQL and MySQL?](https://aws.amazon.com/compare/the-difference-between-mysql-vs-postgresql/)

## 2. RDBMS Concepts

Relational Database Management Systems (RDBMS) are a type of database management system which stores and organizes data in tables, making it easy to manipulate, query, and manage the information. They follow the relational model defined by E.F. Codd in 1970,…

  - [Understanding Relational Database Management Systems](https://www.essentialsql.com/understanding-relational-databases-a-beginners-guide/)

*No subtopics.*

## 3. Object Model in PostgreSQL

PostgreSQL is an object-relational database management system (ORDBMS). That means it combines features of both relational (RDBMS) and object-oriented databases (OODBMS). The object model in PostgreSQL provides features like user-defined data types, inheritan…

  - [Object Model](https://www.postgresql.org/docs/current/tutorial-concepts.html)
  - [Understanding PostgreSQL: The Power of an Object-Relational](https://medium.com/@asadbukhari886/understanding-of-postgresql-the-power-of-an-object-relational-database-b6ae349c3f40)
  - [PostgreSQL Server and Database Objects](https://neon.com/postgresql/postgresql-tutorial/postgresql-server-and-database-objects)

- **Queries in PostgreSQL** `(layout)`
  - Queries are the primary way to interact with a PostgreSQL database and retrieve or manipulate data stored within its tables. In this section, we will cover the fundamentals of que…
  - [Querying a Table](https://www.postgresql.org/docs/current/tutorial-select.html)
- **Data Types in PostgreSQL** `(layout)`
  - PostgreSQL offers a rich and diverse set of data types, catering to a wide range of applications and ensuring data integrity and performance. These include standard numeric types…
  - [Data Types](https://www.postgresql.org/docs/current/datatype.html)
  - [Introduction to PostgreSQL DataTypes](https://www.prisma.io/dataguide/postgresql/introduction-to-data-types)
  - [PostgreSQL® Data Types: Mappings to SQL, JDBC, and Java Data Types](https://www.instaclustr.com/blog/postgresql-data-types-mappings-to-sql-jdbc-and-java-data-types/)
- **Rows in PostgreSQL** `(layout)`
  - A row in PostgreSQL represents a single, uniquely identifiable record with a specific set of fields in a table. Each row in a table is made up of one or more columns, where each c…
  - [PostgreSQL - Rows](https://www.postgresql.org/docs/current/functions-comparisons.html)
- **Tables in PostgreSQL** `(layout)`
  - A table is one of the primary data storage objects in PostgreSQL. In simple terms, a table is a collection of rows or records, organized into columns. Each column has a unique nam…
  - [Table Basics](https://www.postgresql.org/docs/current/ddl-basics.html)
- **Databases in PostgreSQL** `(layout)`
  - In PostgreSQL, a database is a named collection of tables, indexes, views, stored procedures, and other database objects. Each PostgreSQL server can manage multiple databases, ena…
  - [Managing Databases](https://www.postgresql.org/docs/current/managing-databases.html)

## 4. High Level Database Concepts

High-level database concepts encompass fundamental principles that underpin the design, implementation, and management of database systems. These concepts form the foundation of effective database management, enabling the design of robust, efficient, and scal…

  - [Demystifying PostgreSQL: 10 Crucial Concepts and Files](https://medium.com/@RohitAjaygupta/demystifying-postgresql-10-crucial-concepts-and-files-explained-with-practical-examples-a5a70cd2b848)

- **ACID** `(layout)`
  - ACID are the four properties of relational database systems that help in making sure that we are able to perform the transactions in a reliable manner. It's an acronym which refer…
  - [What is ACID Compliant Database?](https://retool.com/blog/whats-an-acid-compliant-database/)
  - [What is ACID Compliance?: Atomicity, Consistency, Isolation](https://fauna.com/blog/what-is-acid-compliance-atomicity-consistency-isolation)
  - [ACID Explained: Atomic, Consistent, Isolated & Durable](https://www.youtube.com/watch?v=yaQ5YMWkxq4)
- **Multi-Version Concurrency Control (MVCC)** `(layout)`
  - Multi-Version Concurrency Control (MVCC) is a technique used by PostgreSQL to allow multiple transactions to access the same data concurrently without conflicts or delays. It ensu…
  - [Intro to MVCC](https://www.postgresql.org/docs/current/mvcc-intro.html)
  - [Multi-Version Concurrency Control - Wikipedia](https://en.wikipedia.org/wiki/Multiversion_concurrency_control)
  - [What is MVVC?](https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/What-is-MVCC-How-does-Multiversion-Concurrencty-Control-work)
- **Write Ahead Log (WAL)** `(layout)`
  - The Write Ahead Log, also known as the WAL, is a crucial part of PostgreSQL's data consistency strategy. The WAL records all changes made to the database in a sequential log befor…
  - [Write Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html)
  - [Working With Postgres WAL Made Easy 101](https://hevodata.com/learn/working-with-postgres-wal/)
  - [Write Ahead Logging](https://www.youtube.com/watch?v=yV_Zp0Mi3xs)

## 5. Relational Model

The relational model is an approach to organizing and structuring data using tables, also referred to as "relations". It was first introduced by Edgar F. Codd in 1970 and has since become the foundation for most database management systems (DBMS), including P…

  - [What is the Relational Model?](https://www.postgresql.org/docs/7.1/relmodel-oper.html)

- **Domains in PostgreSQL** `(layout)`
  - Domains in PostgreSQL are essentially user-defined data types that can be created using the `CREATE DOMAIN` command. These custom data types allow you to apply constraints and val…
  - [CREATE DOMAIN](https://www.postgresql.org/docs/current/sql-createdomain.html)
  - [Domain Types](https://www.postgresql.org/docs/current/domains.html)
- **Attributes in the Relational Model** `(layout)`
  - Attributes in the relational model are the columns of a table, representing the properties or characteristics of the entity described by the table. Each attribute has a domain, de…
  - [What is a Relational Model?](https://www.guru99.com/relational-data-model-dbms.html)
  - [Relational Model in DBMS](https://www.scaler.com/topics/dbms/relational-model-in-dbms/)
- **Tuples** `(layout)`
  - In the relational model, a **tuple** is a fundamental concept that represents a single record or row in a table. In PostgreSQL, a tuple is composed of a set of attribute values, e…
  - [How PostgreSQL Freezes Tuples](https://medium.com/@hnasr/how-postgres-freezes-tuples-4a9931261fc)
  - [What's the difference between and tuple and a row?](https://stackoverflow.com/questions/19799282/whats-the-difference-between-a-tuple-and-a-row-in-postgres)
- **Relations in the Relational Model** `(layout)`
  - In the relational model, a relation is essentially a table composed of rows and columns, where each row represents a unique record (or tuple) and each column represents an attribu…
  - [Domain Constraints](https://www.postgresql.org/docs/current/infoschema-domain-constraints.html)
  - [Relationships](https://hasura.io/learn/database/postgresql/core-concepts/6-postgresql-relationships/)
- **Constraints in PostgreSQL** `(layout)`
  - Constraints are an essential part of the relational model, as they define rules that the data within the database must follow. They ensure that the data is consistent, accurate, a…
  - [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
  - [PostgreSQL - Constraints](https://www.tutorialspoint.com/postgresql/postgresql_constraints.htm)

## 6. Installation and Setup of PostgreSQL

To install and set up PostgreSQL, begin by downloading the installer from the official PostgreSQL website for your operating system (Windows, macOS, or Linux). For Windows, run the installer and follow the prompts to configure components, set a password for t…

  - [Installing PostgreSQL](https://www.postgresql.org/download/)
  - [PostgreSQL - Installation](https://www.postgresql.org/docs/current/tutorial-install.html)

- **Using systemd** `(layout)`
  - Using systemd to manage PostgreSQL involves utilizing the system and service manager to control the PostgreSQL service. This allows you to start, stop, and manage PostgreSQL autom…
  - [What is systemd?](https://www.digitalocean.com/community/tutorials/what-is-systemd)
  - [Systemd postgresql start script](https://unix.stackexchange.com/questions/220362/systemd-postgresql-start-script)
  - [systemd on Linux](https://www.youtube.com/watch?v=N1vgvhiyq0E)

## 7. Learn SQL Concepts

SQL stands for Structured Query Language. It is a standardized programming language designed to manage and interact with relational database management systems (RDBMS). SQL allows you to create, read, edit, and delete data stored in database tables by writing…

  - [Visit Dedicated SQL Roadmap](https://roadmap.sh/sql)
  - [SQL Tutorial - Essential SQL For The Beginners](https://www.sqltutorial.org/)

- **Default Privileges in PostgreSQL** `(layout)`
  - PostgreSQL allows you to define object privileges for various types of database objects. These privileges determine if a user can access and manipulate objects like tables, views,…
  - [ALTER DEFAULT PRIVILEGES](https://www.postgresql.org/docs/current/sql-alterdefaultprivileges.html)
  - [Privileges](https://www.postgresql.org/docs/current/ddl-priv.html)

## 8. Configuring PostgreSQL

Configuring PostgreSQL involves modifying several key configuration files to optimize performance, security, and functionality. The primary configuration files are postgresql.conf, pg\_hba.conf, and pg\_ident.conf, typically located in the PostgreSQL data dir…

  - [Configuring PostgreSQL](https://www.postgresql.org/docs/current/runtime-config.html)
  - [Install and Configure PostgreSQL](https://ubuntu.com/server/docs/install-and-configure-postgresql)

- **Reporting Logging Statistics**
  - When working with PostgreSQL, it is often useful to analyze the performance of your queries and system as a whole. This can help you optimize your database and spot potential bott…
  - [Error Reporting and Logging](https://www.postgresql.org/docs/current/runtime-config-logging.html)
  - [PostgreSQL Logging: Everything You Need to Know](https://betterstack.com/community/guides/logging/how-to-start-logging-with-postgresql/)
- **Adding Extensions** `(layout)`
  - PostgreSQL provides various extensions to enhance its features and functionalities. Extensions are optional packages that can be loaded into your PostgreSQL database to provide ad…
  - [PostgreSQL Extensions](https://www.postgresql.org/download/products/6-postgresql-extensions/)
  - [Create Extension](https://www.postgresql.org/docs/current/sql-createextension.html)
- **Grant and Revoke Privileges in PostgreSQL** `(layout)`
  - One of the most important aspects of database management is providing appropriate access permissions to users. In PostgreSQL, this can be achieved with the `GRANT` and `REVOKE` co…
  - [GRANT](https://www.postgresql.org/docs/current/sql-grant.html)
  - [REVOKE](https://www.postgresql.org/docs/current/sql-revoke.html)
  - [PostgreSQL GRANT statement](https://www.postgresqltutorial.com/postgresql-administration/postgresql-grant/)
  - +1 more
- **Object Privileges** `(layout)`
  - Object privileges in PostgreSQL are the permissions given to different user roles to access or modify database objects like tables, views, sequences, and functions. Ensuring prope…
  - [PostgreSQL Roles and Privileges Explained](https://www.aviator.co/blog/postgresql-roles-and-privileges-explained/)
  - [What are Object Privileges?](https://www.prisma.io/dataguide/postgresql/authentication-and-authorization/managing-privileges#what-are-postgresql-object-privileges)
- **Replication in PostgreSQL** `(layout)`
  - Replication, in simple terms, is the process of copying data from one database server to another. It helps in maintaining a level of redundancy and improving the performance of da…
  - [Replication](https://www.postgresql.org/docs/current/runtime-config-replication.html)
  - [PostgreSQL Replication](https://kinsta.com/blog/postgresql-replication/)

## 9. PostgreSQL Security Concepts

Securing PostgreSQL involves multiple layers of considerations to protect data and ensure only authorized access.

  - [PostgreSQL Database Security Best Practices](https://www.percona.com/blog/postgresql-database-security-best-practices/)
  - [Security - Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-security)

- **Authentication Models**
  - PostgreSQL supports various authentication models to control access, including trust (no password, for secure environments), password-based (md5 and scram-sha-256 for hashed passw…
  - [Authentication Methods](https://www.postgresql.org/docs/current/auth-methods.html)
  - [An Introduction to Authorization and Authentication in PostgreSQL](https://www.prisma.io/dataguide/postgresql/authentication-and-authorization/intro-to-authn-and-authz)
- **Checkpoints and Background Writer** `(layout)`
  - In PostgreSQL, checkpoints and the background writer are essential for maintaining data integrity and optimizing performance. Checkpoints periodically write all modified data (dir…
  - [Checkpoints](https://www.postgresql.org/docs/current/sql-checkpoint.html)
  - [What is a checkpoint?](https://www.cybertec-postgresql.com/en/postgresql-what-is-a-checkpoint/)
  - [What are the difference between background writer and checkpoint in postgresql?](https://stackoverflow.com/questions/71534378/what-are-the-difference-between-background-writer-and-checkpoint-in-postgresql)
- **Row Level Security (RLS)** `(layout)`
  - Row Level Security (RLS) is a feature introduced in PostgreSQL 9.5 that allows you to control access to rows in a table based on a user or role's permissions. This level of granul…
  - [Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
  - [How to Setup Row Level Security (RLS) in PostgreSQL](https://www.youtube.com/watch?v=j53NoW9cPtY)
- **PostgreSQL Roles**
  - In PostgreSQL, roles are entities that manage database access permissions, combining user and group functionalities. Roles can own database objects and have privileges, such as th…
  - [Database Roles](https://www.postgresql.org/docs/current/user-manag.html)
  - [Predefined Roles](https://www.postgresql.org/docs/current/predefined-roles.html)
  - [For Your Eyes Only: Roles, Privileges, and Security in PostgreSQL](https://www.youtube.com/watch?v=mtPM3iZFE04)
- **PostgreSQL Security: pg_hba.conf** `(layout)`
  - When securing your PostgreSQL database, one of the most important components to configure is the `pg_hba.conf` (short for PostgreSQL Host-Based Authentication Configuration) file.…
  - [The pg_hba.conf file](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html)
- **SSL Settings in PostgreSQL**
  - Securing the communication channels is a crucial aspect of protecting your PostgreSQL database from different types of attacks. One way to achieve this security is by using SSL (S…
  - [SSL Support](https://www.postgresql.org/docs/current/libpq-ssl.html)
  - [How to Configure SSL on PostgreSQL](https://www.cherryservers.com/blog/how-to-configure-ssl-on-postgresql)
  - [How to use SSL in PostgreSQL The Right Way](https://www.youtube.com/watch?v=Y1lsbF9NWW0)

## 10. PostgreSQL Infrastructure Skills

PostgreSQL is an advanced, enterprise-class open-source relational database system that offers excellent performance and reliability. As a database administrator (DBA) or a developer working with PostgreSQL, it is essential to have a strong understanding of t…

- **PostgreSQL Anonymizer** `(layout)`
  - PostgreSQL Anonymizer is an extension that masks or replaces personally identifiable information and other sensitive data inside a PostgreSQL database. Masking rules are declared…
  - [PostgreSQL Anonymizer Website](https://postgresql-anonymizer.readthedocs.io/en/stable/)
  - [dalibo/postgresql_anonymizer](https://github.com/dalibo/postgresql_anonymizer)

## 11. Learn Automation in PostgreSQL

When working with PostgreSQL, automating repetitive and time-consuming tasks is crucial for increasing efficiency and reliability in your database operations.

  - [PostgreSQL - Automation](https://www.postgresql.org/docs/current/maintenance.html)
  - [Autoscaling Azure PostgreSQL Server with Automation Tasks](https://techcommunity.microsoft.com/blog/adforpostgresql/autoscaling-azure-postgresql-server-with-automation-tasks/3911718)

- **Shell Scripts** `(layout)`
  - Shell scripts are a powerful tool used to automate repetitive tasks and perform complex operations. They are essentially text files containing a sequence of commands to be execute…
  - [Shell Script Cheatsheet](https://cheatsheets.zip/bash)
  - [Shell Scripting Tutorial](https://www.tutorialspoint.com/unix/shell_scripting.htm)
  - [Shell Scripting for Beginners](https://www.youtube.com/watch?v=cQepf9fY6cE&list=PLS1QulWo1RIYmaxcEqw5JhK3b-6rgdWO_)
- **Programming Languages and PostgreSQL Automation** `(layout)`
  - PostgreSQL supports various languages for providing server-side scripting and developing custom functions, triggers, and stored procedures. When choosing a language, consider fact…
  - [Procedural Languages](https://www.postgresql.org/docs/current/external-pl.html)

## 12. SQL Query Patterns in PostgreSQL

Schema query patterns in PostgreSQL optimize data retrieval and manipulation by using indexes on frequently queried columns to speed up SELECT queries, optimizing joins with indexed foreign keys and appropriate join types, and leveraging table partitioning to…

  - [PostgreSQL - Query Patterns](https://www.postgresql.org/docs/current/functions-matching.html)

- **pgcenter** `(layout)`
  - `pgcenter` is a command-line tool that provides real-time monitoring and management for PostgreSQL databases. It offers a convenient interface for tracking various aspects of data…
  - [lesovsky/pgcenter](https://github.com/lesovsky/pgcenter)

## 13. Schema Design Patterns in PostgreSQL

Schema design patterns in PostgreSQL ensure efficient and scalable databases by using normalization to reduce redundancy and maintain data integrity, while denormalization improves read performance for read-heavy applications. Employing star and snowflake sch…

  - [How to Design Your PostgreSQL Database: Two Schema Examples](https://www.timescale.com/learn/how-to-design-postgresql-database-two-schema-examples)
  - [What is STAR schema | Star vs Snowflake Schema](https://www.youtube.com/watch?v=hQvCOBv_-LE)

- **BRIN (Block Range INdex)** `(layout)`
  - BRIN is an abbreviation for Block Range INdex which is an indexing technique introduced in PostgreSQL 9.5. This indexing strategy is best suited for large tables containing sorted…
  - [BRIN Indexes](https://www.postgresql.org/docs/17/brin.html)
  - [Block Range INdexes](https://en.wikipedia.org/wiki/Block_Range_Index)

## 14. Indexes Use Cases

Indexes in PostgreSQL improve query performance by allowing faster data retrieval. Common use cases include: * Primary and Unique Keys: Ensure fast access to rows based on unique identifiers. * Foreign Keys: Speed up joins between related tables. * Search Que…

- **B-Tree Indexes**
  - B-Tree (short for Balanced Tree) is the default index type in PostgreSQL, and it's designed to work efficiently with a broad range of queries. A B-Tree is a data structure that en…
  - [B-Tree](https://www.postgresql.org/docs/current/indexes-types.html#INDEXES-TYPES-BTREE)
  - [B-Tree Indexes](https://www.youtube.com/watch?v=NI9wYuVIYcA&t=109s)
- **GIST Indexes**
  - The Generalized Search Tree (GiST) is a powerful and flexible index type in PostgreSQL that serves as a framework to implement different indexing strategies. GiST provides a gener…
  - [GIST Indexes](https://www.postgresql.org/docs/8.1/gist.html)
  - [Generalized Search Trees for Database Systems](https://www.vldb.org/conf/1995/P562.PDF)
- **Hash Indexes** `(layout)`
  - Hash Indexes are a type of database index that uses a hash function to map each row's key value into a fixed-length hashed key. The purpose of using a hash index is to enable quic…
  - [Hash](https://www.postgresql.org/docs/current/indexes-types.html#INDEXES-TYPES-HASH)
  - [Re-Introducing Hash Indexes in PostgreSQL](https://hakibenita.com/postgresql-hash-index)
- **Using SP-GiST Indexes in PostgreSQL**
  - The Spatial Generalized Search Tree (SP-GiST) is an advanced indexing structure in PostgreSQL designed to efficiently manage spatial and multidimensional data. Unlike traditional…
  - [PostgreSQL SP-GiST](https://www.slingacademy.com/article/postgresql-sp-gist-space-partitioned-generalized-search-tree/)
  - [(The Many) Spatial Indexes of PostGIS](https://www.crunchydata.com/blog/the-many-spatial-indexes-of-postgis)
- **GIN (Generalized Inverted Index)** `(layout)`
  - Generalized Inverted Index (GIN) is a powerful indexing method in PostgreSQL that can be used for complex data types such as arrays, text search, and more. GIN provides better sea…
  - [GIN Introduction](https://www.postgresql.org/docs/current/gin.html#GIN-INTRO)
  - [Generalized Inverted Indexes](https://www.cockroachlabs.com/docs/stable/inverted-indexes)

## 15. Get Involved in Development

PostgreSQL is an open-source database system developed by a large and active community. By getting involved in the development process, you can help contribute to its growth, learn new skills, and collaborate with other developers around the world. In this se…

- **Mailing Lists**
  - Mailing lists are an essential part of PostgreSQL's development community. They provide a platform for collaboration, discussion, and problem-solving. By participating in these li…
  - [Mailing List Etiquette](https://wiki.postgresql.org/wiki/Mailing_Lists#Email_etiquette_mechanics)
  - [pgsql-hackers Subscription](https://www.postgresql.org/list/pgsql-hackers/)
  - [pgsql-announce Subscription](https://www.postgresql.org/list/pgsql-announce/)
  - +4 more
- **Reviewing Patches**
  - Reviewing patches is a vital contribution to PostgreSQL, ensuring quality control, maintaining project standards, and helping new contributors understand the system's internals. B…
  - [pgsql-hackers Mailing List](https://www.postgresql.org/list/pgsql-hackers/)
  - [Commitfest Schedule](https://commitfest.postgresql.org/)
- **Writing Patches**
  - If you are an experienced developer or willing to learn, you can contribute to PostgreSQL by writing patches. Patches are important to fix bugs, optimize performance, and implemen…

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### DML Queries

- **Transactions**
  - Transactions are a fundamental concept in database management systems, allowing multiple statements to be executed within a single transaction context. In PostgreSQL, transactions…
- **Querying Data**
  - Querying data with Data Manipulation Language (DML) in PostgreSQL involves using SQL statements to retrieve and manipulate data within the database. The primary DML statements for…
- **Filtering Data in PostgreSQL**
  - Filtering data is an essential feature in any database management system, and PostgreSQL is no exception. When we refer to filtering data, we're talking about selecting a particul…
- **Modifying Data in PostgreSQL**
  - Modifying data in PostgreSQL is an essential skill when working with databases. The primary DML queries used to modify data are `INSERT`, `UPDATE`, and `DELETE`.
- **Joining Tables**
  - Joining tables is a fundamental operation in the world of databases. It allows you to combine information from multiple tables based on common columns. PostgreSQL provides various…

### DDL Queries

- **Query Processing in PostgreSQL**
  - Query processing is an important aspect of a database system, as it is responsible for managing data retrieval and modification using Structured Query Language (SQL) queries. Effi…
- **Schemas in PostgreSQL**
  - A schema is a logical collection of database objects within a PostgreSQL database. It behaves like a namespace that allows you to group and isolate your database objects separatel…
- **For Tables in PostgreSQL**
  - The primary DDL statements for creating and managing tables in PostgreSQL include `CREATE TABLE`, `ALTER TABLE`, and `DROP TABLE`, these DDL commands allow you to create, modify,…
- **Data Types in PostgreSQL**
  - PostgreSQL offers a comprehensive set of data types to cater to diverse data needs, including numeric types like `INTEGER`, `FLOAT`, and `SERIAL` for auto-incrementing fields; cha…
- **Import and Export using COPY**
  - In PostgreSQL, one of the fastest and most efficient ways to import and export data is by using the `COPY` command. The `COPY` command allows you to import data from a file, or to…

### Managing Postgres

- **The Relational Model: Null Values**
  - In the relational model used by PostgreSQL, null values represent missing or unknown information within a database. Unlike zero, empty strings, or other default values, null signi…
- **Using Docker for PostgreSQL Installation and Setup**
  - Docker is an excellent tool for simplifying the installation and management of applications, including PostgreSQL. By using Docker, you can effectively isolate PostgreSQL from you…
- **Package Managers**
  - Package managers are essential tools that help you install, update, and manage software packages on your system. They keep track of dependencies, handle configuration files and en…
- **Using pg_ctl**
  - `pg_ctl` is a command-line utility that enables you to manage a PostgreSQL database server. With `pg_ctl`, you can start, stop, and restart the PostgreSQL service, among other tas…
- **Connect Using psql**
  - `psql` is an interactive command-line utility that enables you to interact with a PostgreSQL database server. Using `psql`, you can perform various SQL operations on your database.
- **Using pg_ctlcluster**
  - `pg_ctlcluster` is a command-line utility provided by PostgreSQL to manage database clusters. It is especially helpful for users who have multiple PostgreSQL clusters running on t…
- **Deployment in Cloud**
  - In this section, we will discuss deploying PostgreSQL in the cloud. Deploying your PostgreSQL database in the cloud offers significant advantages such as scalability, flexibility,…
- **Resources Usage**
  - Configuring PostgreSQL for optimal resource usage involves adjusting settings in the `postgresql.conf` file to balance memory, CPU, and disk usage. Key parameters include `shared_…

### Advanced Topics

- **Common Table Expressions (CTEs)**
  - A Common Table Expression, also known as CTE, is a named temporary result set that can be referenced within a `SELECT`, `INSERT`, `UPDATE`, or `DELETE` statement. CTEs are particu…
- **Transactions**
  - Transactions are a fundamental concept in database management systems, allowing multiple statements to be executed within a single transaction context. In PostgreSQL, transactions…
- **Lateral Join in PostgreSQL**
  - Lateral join allows you to reference columns from preceding tables in a query, making it possible to perform complex operations that involve correlated subqueries and the applicat…
- **Subqueries**
  - A subquery is a query nested inside another query, often referred to as the outer query. Subqueries are invaluable tools for retrieving information from multiple tables, performin…
- **Set Operations in PostgreSQL**
  - Set operations are useful when you need to perform actions on whole sets of data, such as merging or comparing them. Set operations include UNION, INTERSECT, and EXCEPT, and they…
- **Grouping**
  - Grouping is a powerful technique in SQL that allows you to organize and aggregate data based on common values in one or more columns. The `GROUP BY` clause is used to create group…

### Anonymization

- **Write Ahead Log (WAL)**
  - The Write Ahead Log, also known as the WAL, is a crucial part of PostgreSQL's data consistency strategy. The WAL records all changes made to the database in a sequential log befor…
- **Vacuuming in PostgreSQL**
  - Vacuuming is an essential component in PostgreSQL maintenance tasks. By reclaiming storage, optimizing performance, and keeping the database lean, vacuuming helps maintain the hea…
- **Query Planner in PostgreSQL**
  - The PostgreSQL query planner is an essential component of the system that's responsible for optimizing the execution of SQL queries. It finds the most efficient way to join tables…

### Builtin Tools

- **Advanced Topics in PostgreSQL Security**
  - In addition to basic PostgreSQL security concepts, such as user authentication, privilege management, and encryption, there are several advanced topics that you should be aware of…
- **SELinux**
  - SELinux, or Security-Enhanced Linux, is a Linux kernel security module that brings heightened access control and security policies to your system. It is specifically designed to p…
- **pg_dump: A PostgreSQL Backup Tool**
  - `pg_dump` is a utility for backing up a PostgreSQL database by exporting its data and schema. Unlike `pg_basebackup`, which takes a physical backup of the entire cluster, `pg_dump…
- **pg_dumpall: Backing Up Entire PostgreSQL Clusters**
  - `pg_dumpall` is a utility for backing up all databases in a PostgreSQL cluster, including cluster-wide data such as roles and tablespaces. It creates a plain text SQL script file…

### 3rd Party

- **Barman (Backup and Recovery Manager)**
  - Barman (Backup and Recovery Manager) is a robust tool designed for managing PostgreSQL backups and disaster recovery. It supports various backup types, including full and incremen…
- **WAL-G - An Advanced Backup Recovery Tool for PostgreSQL**
  - WAL-G is an open-source archival and restoration tool for PostgreSQL and MySQL/MariaDB, designed for managing Write-Ahead Logs (WAL) and performing continuous archiving. It extend…

### Upgrade Procedures

- **Using pg_upgrade**
  - `pg_upgrade` is a PostgreSQL utility that facilitates the in-place upgrade of a PostgreSQL database cluster to a new major version. It allows users to upgrade their database witho…

### Connection Pooling

- **pg_restore**
  - `pg_restore` is the PostgreSQL utility for restoring a database from an archive created by `pg_dump` in one of the non-plain formats (custom, directory, or tar). Plain SQL dumps a…
- **Backup Recovery Tools: pg_basebackup**
  - `pg_basebackup` is a utility for creating a physical backup of a PostgreSQL database cluster. It generates a consistent backup of the entire database cluster by copying data files…
- **PgBouncer**
  - PgBouncer is a lightweight connection pooler for PostgreSQL. Every PostgreSQL connection is a separate server process that uses memory, so applications that open many short-lived…
- **Connection Pooling: Alternatives to PgBouncer**
  - Pgpool-II, HAProxy, and Odyssey are prominent tools for enhancing PostgreSQL performance and availability. **Pgpool-II** is a versatile connection pooler offering load balancing,…

### Replication

- **pgBackRest: A Comprehensive Backup and Recovery Solution**
  - pgBackRest is an open-source backup and restore tool for PostgreSQL designed to work reliably with large databases. It supports full, differential, and incremental backups, and it…
- **Pg_probackup**
  - `pg_probackup` is a backup and recovery manager for PostgreSQL, designed to handle periodic backups of PostgreSQL clusters. It supports incremental backups, merge strategies to av…
- **Backup Validation Procedures**
  - It's not enough to just take backups; you must also ensure that your backups are valid and restorable. A corrupt or incomplete backup can lead to data loss or downtime during a cr…
- **Logical Replication**
  - Logical replication in PostgreSQL allows the selective replication of data between databases, providing flexibility in synchronizing data across different systems. Unlike physical…
- **Streaming Replication in PostgreSQL**
  - Streaming Replication is a powerful feature in PostgreSQL that allows efficient real-time replication of data across multiple servers. It is a type of asynchronous replication, me…
- **Prometheus: An Effective Monitoring Tool**
  - Prometheus is an open-source systems monitoring and alerting toolkit designed for reliability and scalability. Originally developed at SoundCloud, it is now a part of the Cloud Na…
- **check_pgactivity**
  - `check_pgactivity` is a monitoring plugin for PostgreSQL that is compatible with Nagios and other monitoring systems that use the Nagios plugin format, such as Icinga. Each check,…
- **Resource Usage, Provisioning, and Capacity Planning**
  - Capacity planning and resource management are essential skills for professionals working with PostgreSQL. A well-designed infrastructure balances resource usage among the server,…

### Cluster Management

- **4.2 Using Logical Replication**
  - Logical replication is an asynchronous feature that allows data modification to be transferred from a source (publisher) to a target system (subscriber) across different PostgreSQ…
- **Patroni**
  - Patroni is an open-source tool that automates the setup, management, and failover of PostgreSQL clusters, ensuring high availability. It leverages distributed configuration stores…

### Kubernetes Deployment

- **Alternatives to Patroni for PostgreSQL Cluster Management**
  - While Patroni is a popular choice for managing PostgreSQL clusters, there are several other tools and frameworks available that you might consider as alternatives to Patroni. Each…
- **Simple Stateful Setup**
  - Here are the key components and steps involved in setting up a simple stateful `PostgreSQL` deployment on `Kubernetes`: * **Create a Storage Class**: Define a `StorageClass` resou…

### Configuration Management

- **Salt - Configuration Management for PostgreSQL**
  - Salt (SaltStack) is an open-source configuration management, remote execution, and automation tool that helps you manage, automate, and orchestrate your PostgreSQL infrastructure.…
- **Ansible for PostgreSQL Configuration Management**
  - Ansible is a widely used open-source configuration management and provisioning tool that helps automate many tasks for managing servers, databases, and applications. It uses a sim…
- **Chef for PostgreSQL Configuration Management**
  - Chef is a powerful and widely-used configuration management tool that provides a simple yet customizable way to manage your infrastructure, including PostgreSQL installations. Che…
- **Puppet: Configuration Management for PostgreSQL**
  - Puppet is an open-source software configuration management tool that enables system administrators to automate the provisioning, configuration, and management of a server infrastr…

### Load Balancing / Discovery

- **Helm - Package Manager for Kubernetes**
  - Helm is a popular package manager for Kubernetes that allows you to easily deploy, manage, and upgrade applications on your Kubernetes cluster. In the Kubernetes world, Helm plays…
- **Operators in Kubernetes Deployment**
  - A Kubernetes operator is a controller that encodes the operational knowledge of running a specific application, so Kubernetes can manage it automatically. For PostgreSQL, operator…
- **HAProxy**
  - HAProxy, short for High Availability Proxy, is a popular open-source software used to provide high availability, load balancing, and proxying features for TCP and HTTP-based appli…
- **Keepalived**
  - Keepalived is a robust and widely-used open-source solution for load balancing and high availability. It helps to maintain a stable and perfect working environment even in the pre…

### Monitoring

- **Zabbix: An Introduction**
  - Zabbix is an open-source monitoring software for networks, servers, virtual machines, and cloud services. It provides real-time monitoring, alerting, and visualization of metrics…
- **temBoard**
  - temBoard is an open-source monitoring and management tool for PostgreSQL databases developed by Dalibo. It provides a web-based interface that helps database administrators (DBAs)…

### Data and Processing

- **check_pgbackrest**
  - Monitoring `pgBackRest` helps ensure that your PostgreSQL backups are consistent, up-to-date, and free from any potential issues. By regularly checking your backups, you'll be abl…
- **Bulk Load Process Data**
  - Bulk load process data involves transferring large volumes of data from external files into the PostgreSQL database. This is an efficient way to insert massive amounts of data int…
- **Data Partitioning**
  - Data partitioning is a technique that divides a large table into smaller, more manageable pieces called partitions. Each partition is a smaller table that stores a subset of the d…
- **Sharding Patterns**
  - Sharding is a technique that splits a large dataset across multiple database instances or servers, called shards. Each shard is an independent and self-contained unit that holds a…
- **Data Normalization: Normal Forms**
  - Data normalization in PostgreSQL involves organizing tables to minimize redundancy and ensure data integrity through a series of normal forms: First Normal Form (1NF) ensures each…

### Migrations

- **Consul - an introduction in the context of load balancing**
  - Consul is a distributed, highly-available, and multi-datacenter aware service discovery and configuration tool developed by HashiCorp. It can be used to implement load balancing i…
- **Etcd**
  - Etcd is a distributed key-value store that provides an efficient and reliable means for storing crucial data across clustered environments. It has become popular as a fundamental…
- **Practical Patterns for Migrations**
  - Practical patterns for PostgreSQL migrations include using version control tools like Liquibase or Flyway to manage schema changes, applying incremental updates to minimize risk,…

### Queues

- **liquibase, sqitch, Bytebase, ora2pg etc**
  - Migrations are crucial in the lifecycle of database applications. As the application evolves, changes to the database schema and sometimes data itself become necessary.
- **Skytools PGQ**
  - Skytools is a set of tools developed by Skype to assist with using PostgreSQL databases. One of the key components of Skytools is PGQ, a queuing system built on top of PostgreSQL…

### Workload-Dependant Tuning

- **Practical Patterns and Antipatterns for Queues in PostgreSQL**
  - Practical patterns for implementing queues in PostgreSQL include using a dedicated table to store queue items, leveraging the `FOR` `UPDATE` `SKIP` `LOCKED` clause to safely deque…
- **Per-User Per-Database Settings in PostgreSQL**
  - In PostgreSQL, per-user and per-database settings allow administrators to customize configurations for specific users or databases, enhancing performance and management. These set…
- **Storage Parameters in PostgreSQL**
  - Storage parameters help optimize the database's performance by allowing you to configure settings related to memory usage, storage behavior, and buffer management for specific tab…
- **Workload Dependent Tuning**
  - Online Transaction Processing (OLTP) in PostgreSQL refers to a class of systems designed to manage transaction-oriented applications, typically for data entry and retrieval transa…
- **OLAP**
  - Online Analytical Processing (OLAP) in PostgreSQL refers to a class of systems designed for query-intensive tasks, typically used for data analysis and business intelligence. OLAP…

### Low Level Internals

- **Process Memory Architecture in PostgreSQL**
  - PostgreSQL’s process memory architecture is designed to efficiently manage resources and ensure performance. It consists of several key components: * Shared Memory: This is used f…
- **Vacuum Processing**
  - Vacuum processing is an essential aspect of maintaining the performance and stability of a PostgreSQL database. PostgreSQL uses a storage technique called Multi-Version Concurrenc…
- **Buffer Management**
  - PostgreSQL uses a buffer pool to efficiently cache frequently accessed data pages in memory. The buffer pool is a fixed-size, shared memory area where database blocks are stored w…
- **Lock Management**
  - Lock management in PostgreSQL is implemented using a lightweight mechanism that allows database objects, such as tables, rows, and transactions, to be locked in certain modes. The…
- **Physical Storage and File Layout**
  - PostgreSQL's physical storage and file layout optimize data management and performance through a structured organization within the data directory, which includes subdirectories l…

### Operating System Tools

- **PL/pgSQL - Procedural Language for PostgreSQL**
  - `PL/pgSQL` is a procedural language for the PostgreSQL database system that enables you to create stored procedures and functions using conditionals, loops, and other control stru…
- **Procedures and Functions in PostgreSQL**
  - In PostgreSQL, functions and procedures encapsulate reusable logic within the database to enhance performance and maintain organization. Functions return a value or a table, take…
- **Advanced SQL: Triggers**
  - Triggers are special user-defined functions that get invoked automatically when an event (like `INSERT`, `UPDATE`, `DELETE`, or `TRUNCATE`) occurs on a specified table or view. Th…
- **Recursive CTE (Common Table Expressions)**
  - Recursive CTEs are a powerful feature in SQL that allow you to build complex hierarchical queries, retrieve data stored in hierarchical structures or even perform graph traversal.…
- **Aggregate and Window Functions**
  - Aggregate functions in PostgreSQL perform calculations on a set of rows and return a single value, such as `SUM()`, `AVG()`, `COUNT()`, `MAX()`, and `MIN()`. Window functions, on…
- **Top Command in PostgreSQL**
  - `top` is a command-line utility that comes pre-installed on most Unix-based operating systems such as Linux, macOS, and BSD. It provides a dynamic, real-time view of the processes…

### Profiling Tools

- **HTAP**
  - Hybrid Transactional/Analytical Processing (HTAP) in PostgreSQL refers to a database system's ability to efficiently handle both Online Transaction Processing (OLTP) and Online An…
- **Profiling with Perf Tools**
  - Perf tools is a suite of performance analysis tools that comes as part of the Linux kernel. It enables you to monitor various performance-related events happening in your system,…
- **GDB (GNU Debugger)**
  - GDB, the GNU Debugger, is a powerful debugging tool that provides inspection and modification features for applications written in various programming languages, including C, C++,…
- **Strace**
  - `strace` is a powerful command-line tool used to diagnose and debug programs on Linux systems. It allows you to trace the system calls made by the process you're analyzing, allowi…
- **Core Dumps**
  - A core dump is a file that contains the memory image of a running process and its process status. It's typically generated when a program crashes or encounters an unrecoverable er…
- **eBPF (Extended Berkeley Packet Filter)**
  - eBPF is a powerful Linux kernel technology used for tracing and profiling various system components such as processes, filesystems, network connections, and more. It has gained en…

### Posgres System Views

- **System Catalog**
  - The PostgreSQL system catalog is a set of tables and views that store metadata about the database objects, providing critical information for database management and querying. Key…
- **Pg Stat Activity**
  - `pg_stat_activity` is a crucial system view in PostgreSQL that provides real-time information on current database connections and queries being executed. This view is immensely he…
- **Pg Stat Statements**
  - **Pg Stat Statements** is a system view in PostgreSQL that provides detailed statistics on the execution of SQL queries. It is particularly useful for developers and database admi…

### Query Analysis

- **Query Analysis: EXPLAIN in PostgreSQL**
  - Understanding the performance and efficiency of your queries is crucial when working with databases. In PostgreSQL, the `EXPLAIN` command helps to analyze and optimize your querie…
- **Depesz: A Tool for Query Analysis**
  - "Depesz" is a popular, online query analysis tool for PostgreSQL, named after Hubert "depesz" Lubaczewski, the creator of the tool. It helps you understand and analyze the output…
- **PEV2**
  - `pev2`, or _Postgres Explain Visualizer v2_, is an open-source tool designed to make query analysis with PostgreSQL easier and more understandable. By providing a visual represent…
- **Tensor Query Language**
  - Tensor Query Language (TQL) is a specialized SQL-like language designed for querying and managing datasets stored as tensors, primarily used within the Deep Lake platform. TQL ext…

### Log Analysis

- **Sysstat**
  - Sysstat is a collection of performance monitoring tools for Linux. It collects various system statistics, such as CPU usage, memory usage, disk activity, network traffic, and more…
- **iotop**
  - `iotop` is an essential command-line utility that provides real-time insights into the input/output (I/O) activities of processes running on your system. This tool is particularly…
- **pgCluu**
  - PgCluu is a powerful and easy-to-use PostgreSQL performance monitoring and tuning tool. This open-source program collects statistics and provides various metrics in order to analy…
- **PgBadger**
  - PgBadger is a fast, efficient PostgreSQL log analyzer and report generator. It parses PostgreSQL log files to generate detailed reports on database performance, query statistics,…
- **Awk**
  - Awk is a versatile text processing tool that is widely used for various data manipulation, log analysis, and text reporting tasks. It is especially suitable for working with struc…
- **Grep Command in Log Analysis**
  - Grep is a powerful command-line tool used for searching plain-text data sets against specific patterns. It was originally developed for the Unix operating system and has since bec…
- **Sed: The Stream Editor**
  - Sed is a powerful command-line utility for text processing and manipulation in Unix-based systems, including Linux operating systems. It operates on a text stream – reading from a…

### Posgres Tools

- **explain.dalibo.com**
  - [explain.dalibo.com](http://explain.dalibo.com) is a free service that allows you to analyze the execution plan of your queries. It is based on the [explain.depesz.com](http://exp…

### Techniques

- **Troubleshooting Methods - Use**
  - The Utilization Saturation and Errors (USE) Method is a methodology for analyzing the performance of any system. It directs the construction of a checklist, which for server analy…
- **Troubleshooting Methods: Analyzing 'red' Situations**
  - The acronym stands for Rate, Errors, and Duration. These are request-scoped, not resource-scoped as the USE method is. Duration is explicitly taken to mean distributions, not aver…
- **Golden Signals**
  - Golden Signals are a set of metrics that help monitor application performance and health, particularly in distributed systems. These metrics are derived from Google's Site Reliabi…
