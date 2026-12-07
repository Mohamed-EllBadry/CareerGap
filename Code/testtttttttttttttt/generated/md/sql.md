# SQL Roadmap

**Track:** `sql`
**Type:** skill
**Source stats:** 113 content boxes, 29 content edges, 10 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Learn the Basics

SQL (Structured Query Language) is a programming language used to manage and manipulate data stored in relational database management systems (RDBMS). It allows you to retrieve, insert, update, and delete data, as well as define database schemas and control a…

  - [SQL Tutorial - Mode](https://mode.com/sql-tutorial/)
  - [SQL Tutorial](https://www.sqltutorial.org/)

- **Relational Databases**
  - Relational databases organize data into tables, where each table represents a specific type of entity (like customers or products). These tables are linked together based on relat…
  - [What is a relational database - AWS](https://aws.amazon.com/relational-database/)
  - [What is a relational database?](https://www.youtube.com/watch?v=OqjJjpjDRLc)
- **RDBMS Benefits and Limitations**
  - Relational Database Management Systems (RDBMS) organize data into tables with rows and columns, establishing relationships between these tables using keys. This structured approac…
  - [Advantages and Disadvantages of DBMS](https://cloud.google.com/learn/what-is-a-relational-database)
- **SQL vs NoSQL**
  - SQL (relational) and NoSQL (non-relational) databases represent two different approaches to data storage and retrieval. SQL databases use structured schemas and tables, emphasizin…
  - [Understanding SQL vs NoSQL Databases](https://www.mongodb.com/resources/basics/databases/nosql-explained/nosql-vs-sql)
  - [SQL vs NoSQL Databases in 4 mins](https://www.youtube.com/watch?v=_Ss42Vb1SU4)

## 2. Basic SQL Syntax

Basic SQL syntax consists of straightforward commands that allow users to interact with a relational database. The core commands include `SELECT` for querying data, `INSERT INTO` for adding new records, `UPDATE` for modifying existing data, and `DELETE` for r…

  - [SQL Tutorial - Mode](https://mode.com/sql-tutorial/)
  - [SQL Tutorial](https://www.sqltutorial.org/)

- **SQL keywords**
  - SQL keywords are reserved words that have special meanings within SQL statements. These include commands (like `SELECT`, `INSERT`, `UPDATE`), clauses (such as `WHERE`, `GROUP BY`,…
  - [SQL Keywords, Operators and Statements](https://blog.hubspot.com/website/sql-keywords-operators-statements)
- **Data Types**
  - SQL data types define the kind of values that can be stored in a column and determine how the data is stored, processed, and retrieved. Common data types include numeric types (`I…
  - [SQL Data Types](https://www.digitalocean.com/community/tutorials/sql-data-types)
  - [MySQL 101 - Data Types](https://www.youtube.com/watch?v=vAiBa69YCnk)
- **Operators**
  - SQL operators are symbols or keywords used to perform operations on data within a database. They are essential for constructing queries that filter, compare, and manipulate data.…
  - [SQL Operators: 6 Different Types](https://dataengineeracademy.com/blog/sql-operators-6-different-types-code-examples/)

## 3. Data Definition Language (DDL)

Data Definition Language (DDL) is a subset of SQL used to define and manage the structure of database objects. DDL commands include `CREATE`, `ALTER`, `DROP`, and `TRUNCATE`, which are used to create, modify, delete, and empty database structures such as tabl…

  - [Data Definition Language (DDL)](https://docs.getdbt.com/terms/ddl)
  - [The Definitive Guide on Data Definition Language](https://www.dbvis.com/thetable/sql-ddl-the-definitive-guide-on-data-definition-language/)

- **Truncate Table** `(layout)`
  - Truncate Table is a command in SQL used to remove all rows from a table. It's like resetting the table to its initial, empty state. The table structure itself (columns, data types…
  - [TRUNCATE TABLE](https://www.tutorialspoint.com/sql/sql-truncate-table.htm)
  - [SQL Tutorial - TRUNCATE TABLE](https://www.youtube.com/watch?v=zJidbjOQlJM)
- **Alter Table** `(layout)`
  - The `ALTER TABLE` statement in SQL is used to modify the structure of an existing table. This includes adding, dropping, or modifying columns, changing the data type of a column,…
  - [ALTER TABLE Statement](https://www.techonthenet.com/sql/tables/alter_table.php)
  - [ALTER TABLE - PostgreSQL](https://www.postgresqltutorial.com/postgresql-tutorial/postgresql-alter-table/)
- **Create Table** `(layout)`
  - `CREATE TABLE` is an SQL statement used to define and create a new table in a database. It specifies the table name, column names, data types, and optional constraints such as pri…
  - [CREATE TABLE](https://www.tutorialspoint.com/sql/sql-create-table.htm)
  - [SQL CREATE TABLE](https://www.programiz.com/sql/create-table)
- **Drop Table** `(layout)`
  - The `DROP TABLE` statement removes a table and its data entirely from a database. It's a permanent operation; once a table is dropped, its structure and all the data it contained…
  - [Drop a Table](https://www.coginiti.co/tutorials/beginner/drop-a-table/)
- **JOINs** `(layout)`
  - SQL JOINs let you combine data from two or more tables based on a related column between them. Think of it as linking information together to get a more complete view. The four mo…
  - [SQL JOINs Tutorial for beginners](https://www.youtube.com/watch?v=0OQJDd3QqQM)
- **Primary Key** `(layout)`
  - A primary key in SQL is a unique identifier for each record in a database table. It ensures that each row in the table is uniquely identifiable, meaning no two rows can have the s…
  - [SQL Primary Key](https://www.tutorialspoint.com/sql/sql-primary-key.htm)
- **HAVING** `(layout)`
  - HAVING is a clause in SQL that filters the results of a `GROUP BY` query. It's like a `WHERE` clause, but it operates on groups rather than individual rows. You use `HAVING` to sp…
  - [SQL HAVING Clause](https://www.programiz.com/sql/having)
  - [HAVING Clause](https://www.youtube.com/watch?v=tYBOMw7Ob8E)

## 4. Data Manipulation Language (DML)

Data Manipulation Language (DML) is a subset of SQL used to manage data within database objects. It includes commands like `SELECT`, `INSERT`, `UPDATE`, and `DELETE`, which allow users to retrieve, add, modify, and remove data from tables. DML statements oper…

  - [What is DML?](https://satoricyber.com/glossary/dml-data-manipulation-language)
  - [What is DML?(Wiki)](https://en.wikipedia.org/wiki/Data_manipulation_language)
  - [Difference Between DDL & DML](https://appmaster.io/blog/difference-between-ddl-and-dml)

- **Select Statement** `(layout)`
  - The `SELECT` statement in SQL is used to retrieve data from one or more tables. It allows you to specify which columns you want to see and apply conditions to filter the rows retu…
- **FROM Clause in SELECT Statements** `(layout)`
  - The `FROM` clause in SQL specifies the table or tables from which you're retrieving data. It tells the database which dataset to look at when executing your query. Without a `FROM…
  - [How to write basic SQL](https://www.youtube.com/watch?v=YfTDBA45PHk)
- **WHERE Clause in SELECT Statements** `(layout)`
  - The WHERE clause is a fundamental part of the SELECT statement in SQL. It filters the rows returned by a query based on a specified condition. Essentially, it allows you to retrie…
  - [WHERE Clause](https://www.w3schools.com/sql/sql_where.asp)
  - [How to filter with the WHERE clause in SQL](https://www.youtube.com/watch?v=4Uv0o8IBqw0)

## 5. Aggregate Queries

Aggregate queries in SQL are used to calculate summary values from multiple rows of a table, reducing the data to a single row based on a specific calculation. These calculations provide insights like totals, averages, and counts. Commonly used aggregate func…

- **COUNT**
  - `COUNT` is an SQL aggregate function that returns the number of rows that match the specified criteria. It can be used to count all rows in a table, non-null values in a specific…
  - [The SQL COUNT() Function](https://www.w3schools.com/sql/sql_count.asp)
- **MIN**
  - `MIN` is an aggregate function in SQL that returns the lowest value in a set of values. It works with numeric, date, or string data types, selecting the minimum value from a speci…
  - [SQL MAX & MIN](https://www.programiz.com/sql/min-and-max)
  - [COUNT, SUM, AVG, MIN, MAX (SQL) - Aggregating Data](https://www.youtube.com/watch?v=muwEdPsx534)
- **MAX**
  - `MAX` is an aggregate function in SQL that returns the highest value in a set of values. It can be used with numeric, date, or string data types, selecting the maximum value from…
  - [MAX](https://www.techonthenet.com/sql/max.php)
  - [Basic Aggregate Functions](https://www.youtube.com/watch?v=jcoJuc5e3RE)
- **GROUP BY**
  - `GROUP BY` is an SQL clause used in `SELECT` statements to arrange identical data into groups. It's typically used with aggregate functions (like `COUNT`, `SUM`, `AVG`) to perform…
  - [SQL GROUP BY](https://www.programiz.com/sql/group-by)
  - [Advanced Aggregate Functions in SQL](https://www.youtube.com/watch?v=nNrgRVIzeHg)
- **HAVING**
  - The `HAVING` clause in SQL is used to filter the results of aggregate functions. It's similar to the `WHERE` clause, but operates on grouped rows produced by the `GROUP BY` clause…
  - [SQL HAVING Clause](https://www.programiz.com/sql/having)
  - [HAVING Clause](https://www.youtube.com/watch?v=tYBOMw7Ob8E)
- **Scalar** `(layout)`
  - A scalar value is a single data item, as opposed to a set or array of values. Scalar subqueries are queries that return exactly one column and one row, often used in `SELECT` stat…
  - [Creating SQL Scalar Functions](https://www.ibm.com/docs/en/db2/12.1.x?topic=functions-creating-sql-scalar)
  - [Using Scalar SQL to boost performance](https://www.youtube.com/watch?v=v8X5FGzzc9A)
- **Column** `(layout)`
  - In SQL, columns are used to categorize the data in a table. A column serves as a structure that stores a specific type of data (ints, str, bool, etc.) in a table. Each column in a…
  - [Column Types - PostgreSQL](https://www.postgresqltutorial.com/postgresql-tutorial/postgresql-data-types/)

## 6. Data Constraints

Data constraints in SQL are rules applied to columns or tables to enforce data integrity and consistency. They include primary key, foreign key, unique, check, and not null constraints. These constraints define limitations on the data that can be inserted, up…

  - [SQL Constraints](https://www.programiz.com/sql/constraints)

- **DELETE Statement in SQL** `(layout)`
  - The `DELETE` statement in SQL removes existing records from a table. You specify which table to affect and can optionally include a `WHERE` clause to specify conditions for which…
  - [DELETE](https://www.w3schools.com/sql/sql_delete.asp)
- **Unique Constraint** `(layout)`
  - A unique constraint ensures that all values in a column (or a group of columns) are different. It prevents duplicate entries, maintaining data integrity by enforcing uniqueness fo…
  - [SQL UNIQUE Constraint](https://www.w3schools.com/sql/sql_unique.asp)
- **NOT NULL Constraint** `(layout)`
  - The NOT NULL constraint in SQL ensures that a column does not accept null values. When a column is defined with this constraint, every row in the table must have a value for that…
  - [SQL IS NULL and IS NOT NULL](https://www.programiz.com/sql/is-null-not-null)
  - [NOT NULL Constraint](https://www.youtube.com/watch?v=unzHhq82mKU)
- **CHECK** `(layout)`
  - A `CHECK` constraint in SQL is used to enforce data integrity by specifying a condition that must be true for each row in a table. It allows you to define custom rules or restrict…
  - [CHECK Constraint](https://www.youtube.com/watch?v=EeG2boJCXbc)

## 7. JOIN Queries

JOIN queries are used to combine rows from two or more tables based on a related column between them. This allows you to retrieve data from multiple tables in a single query, forming a more comprehensive dataset than you could get from a single table alone. D…

  - [7 SQL JOIN Examples With Detailed Explanations](https://learnsql.com/blog/sql-join-examples-with-explanations/)
  - [Joins are easy](https://www.youtube.com/watch?v=G3lJAxg1cy8)

- **INNER JOIN** `(layout)`
  - INNER JOINs combine rows from two or more tables based on a related column. They return only the rows where there is a match in the specified columns of all tables involved in the…
  - [SQL INNER JOIN Clause](https://www.programiz.com/sql/inner-join)
- **LEFT JOIN** `(layout)`
  - A LEFT JOIN returns all rows from the left table (the table listed before the `LEFT JOIN` keyword) and the matching rows from the right table (the table listed after the `LEFT JOI…
  - [SQL LEFT JOIN - SQL Tutorial](https://www.youtube.com/watch?v=giKwmtsz1U8)
- **RIGHT JOIN** `(layout)`
  - A RIGHT JOIN combines rows from two tables based on a related column. It returns all rows from the right table (the table specified after the `RIGHT JOIN` keyword), and the matchi…
  - [SQL RIGHT JOIN With Examples](https://www.programiz.com/sql/right-join)
- **FLOOR** `(layout)`
  - FLOOR is a numeric function that returns the largest integer value that is less than or equal to a given number. Effectively, it rounds a number _down_ to the nearest whole number…
  - [How to Round in SQL](https://www.youtube.com/watch?v=AUXw2JRwCFY)
- **ABS** `(layout)`
  - The `ABS()` function in SQL returns the absolute value of a given numeric expression, meaning it converts any negative number to its positive equivalent while leaving positive num…
  - [How to compute an absolute value in SQL](https://www.airops.com/sql-guide/how-to-compute-an-absolute-value-in-sql)
  - [ABS](https://www.w3schools.com/sql/func_sqlserver_abs.asp)
- **MOD** `(layout)`
  - The `MOD` function in SQL calculates the remainder when one number is divided by another. It takes two arguments: the dividend and the divisor. `MOD` returns the remainder of the…
  - [MOD Function in SQL](https://www.youtube.com/watch?v=f1Rqf7CwjE0)

## 8. Sub Queries

Subqueries, also known as nested queries or inner queries, are SQL queries embedded within another query. They can be used in various parts of SQL statements, such as SELECT, FROM, WHERE, and HAVING clauses. Subqueries allow for complex data retrieval and man…

  - [SQL Sub Queries](https://www.tutorialspoint.com/sql/sql-sub-queries.htm)
  - [Advanced SQL Tutorial | Subqueries](https://www.youtube.com/watch?v=m1KcNV-Zhmc)

- **Nested Subqueries**
  - Nested subqueries are queries embedded within another SQL query. Think of it as a query inside a query, where the inner query's result is used by the outer query. This allows you…
  - [Nested Subqueries](https://www.studysmarter.co.uk/explanations/computer-science/databases/nested-subqueries-in-sql/)
  - [MySQL Subqueries](https://www.youtube.com/watch?v=i5acg3Hvu6g)
- **Correlated Subqueries**
  - In SQL, a correlated subquery is a subquery that uses values from the outer query in its `WHERE` clause. The correlated subquery is evaluated once for each row processed by the ou…
  - [Correlated Subqueries](https://dev.mysql.com/doc/refman/8.4/en/correlated-subqueries.html)
  - [Intro To Subqueries](https://www.youtube.com/watch?v=TUxadt94L0M)

## 9. Advanced Functions

Advanced functions in SQL go beyond the basic operations like selecting and filtering data. These functions allow you to perform complex calculations, manipulate strings, work with dates, and analyze data in more sophisticated ways. They help you derive insig…

*No subtopics.*

## 10. Views

Views are like virtual tables. Instead of physically storing data, a view's definition is based on a query against one or more tables. When you query a view, the database executes the underlying query defined in the view, and the results are presented as if t…

  - [SQL Views Tutorial](https://www.youtube.com/watch?v=cLSxasHg9WY)

- **Creating Views** `(layout)`
  - Creating views in SQL involves using the `CREATE VIEW` statement to define a virtual table based on the result of a `SELECT` query. Views don't store data themselves but provide a…
  - [How to create a view in SQL](https://www.sqlshack.com/how-to-create-a-view-in-sql-server/)
  - [SQL Views in 4 minutes](https://www.youtube.com/watch?v=vLLkNI-vkV8)
- **Modifying Views** `(layout)`
  - Modifying views in SQL allows you to alter the structure or definition of an existing view without having to drop and recreate it. This can involve changing the columns included i…
  - [Modify Views in SQL Server](https://www.sqlshack.com/create-view-sql-modifying-views-in-sql-server/)
  - [SQL VIEWs in 4 Minutes](https://www.youtube.com/watch?v=vLLkNI-vkV8)
- **Dropping Views** `(layout)`
  - Dropping views in SQL involves using the `DROP VIEW` statement to remove an existing view from the database. This operation permanently deletes the view definition, but it doesn't…
  - [DROP VIEW](https://study.com/academy/lesson/sql-drop-view-tutorial-overview.html)
  - [DROP or DELETE a View](https://www.tutorialspoint.com/sql/sql-drop-view.htm)
- **Data Integrity Constraints** `(layout)`
  - Data integrity constraints are rules you set up in a database to make sure the data is accurate and reliable. These rules prevent bad data from being entered into tables. Think of…
  - [Integrity Constraints in DBMS: Key to Database Quality](https://www.theknowledgeacademy.com/blog/integrity-constraints-in-dbms/)

## 11. Indexes

Indexes in SQL are database objects that improve the speed of data retrieval operations on database tables. They work similarly to book indexes, providing a quick lookup mechanism for finding rows with specific column values. Indexes create a separate data st…

  - [SQL Indexing Best Practices](https://www.youtube.com/watch?v=BIlFTFrEFOI)

- **Managing Indexes** `(layout)`
  - Managing indexes in SQL involves creating, modifying, and dropping indexes to optimize database performance. This process includes identifying columns that benefit from indexing (…
  - [SQL Server Indexes](https://www.sqlservercentral.com/articles/introduction-to-indexes)
  - [Optimize index maintenance](https://learn.microsoft.com/en-us/sql/relational-databases/indexes/reorganize-and-rebuild-indexes?view=sql-server-ver16)
- **Query Optimization** `(layout)`
  - Query optimization is the process of selecting the most efficient way to execute a SQL query. It involves the database management system (DBMS) analyzing different possible execut…
  - [12 Ways to Optimize SQL Queries](https://www.developernation.net/blog/12-ways-to-optimize-sql-queries-in-database-management/)
  - [SQL Query Optimization](https://www.youtube.com/watch?v=GA8SaXDLdsY)

## 12. Transactions

Transactions in SQL are units of work that group one or more database operations into a single, atomic unit. They ensure data integrity by following the ACID properties: Atomicity (all or nothing), Consistency (database remains in a valid state), Isolation (t…

  - [Transactions](https://www.tutorialspoint.com/sql/sql-transactions.htm)
  - [A Guide to ACID Properties in Database Management Systems](https://www.mongodb.com/resources/basics/databases/acid-transactions)

- **ACID** `(layout)`
  - ACID are the four properties of relational database systems that help in making sure that we are able to perform the transactions in a reliable manner. It's an acronym which refer…
  - [What is ACID Compliant Database?](https://retool.com/blog/whats-an-acid-compliant-database/)
  - [ACID Explained: Atomic, Consistent, Isolated & Durable](https://www.youtube.com/watch?v=yaQ5YMWkxq4)
- **BEGIN** `(layout)`
  - `BEGIN` is used in SQL to start a transaction, which is a sequence of one or more SQL operations that are executed as a single unit. A transaction ensures that all operations with…
  - [BEGIN...END Statement](https://infocenter.sybase.com/help/index.jsp?topic=/com.sybase.infocenter.dc00801.1510/html/iqrefso/BABFBJAB.htm)
  - [SQL 'BEGIN' & 'END' Statements](https://reintech.io/blog/understanding-sql-begin-end-statements-guide)
- **COMMIT** `(layout)`
  - COMMIT is an SQL command that saves all changes made during a transaction to the database. Until a COMMIT command is issued, all modifications within a transaction are only tempor…
  - [SQL COMMIT and ROLLBACK](https://www.digitalocean.com/community/tutorials/sql-commit-sql-rollback)
- **rank** `(layout)`
  - The `RANK` function in SQL is a window function that assigns a rank to each row within a partition of a result set, based on the order specified by the `ORDER BY` clause. Unlike t…
  - [Overview of SQL RANK Functions](https://www.sqlshack.com/overview-of-sql-rank-functions/)
  - [RANK, DENSE_RANK, ROW_NUMBER SQL Analytical Functions Simplified](https://www.youtube.com/watch?v=xMWEVFC4FOk)
- **ROLLBACK** `(layout)`
  - `ROLLBACK` is a SQL command used to undo transactions that have not yet been committed to the database. It reverses all changes made within the current transaction, restoring the…
  - [Difference between COMMIT and ROLLBACK in SQL](https://byjus.com/gate/difference-between-commit-and-rollback-in-sql/)
  - [How to undo a mistake a in SQL: Rollback and Commit](https://www.youtube.com/watch?v=jomsdMLiIZM)
- **dense_rank** `(layout)`
  - `dense_rank` is a window function that assigns a rank to each row within a partition of a result set, based on the order of rows. Unlike the `rank` function, `dense_rank` assigns…
  - [SQL DENSE_RANK](https://www.sqltutorial.org/sql-window-functions/sql-dense_rank/)
  - [Breaking Down DENSE_RANK](https://www.kdnuggets.com/breaking-down-denserank-a-step-by-step-guide-for-sql-enthusiasts)
- **SAVEPOINT** `(layout)`
  - A `SAVEPOINT` in SQL is a point within a transaction that can be referenced later. It allows for more granular control over transactions by creating intermediate points to which y…
  - [SQL SAVEPOINT](https://www.ibm.com/docs/pl/informix-servers/12.10?topic=statements-savepoint-statement)
  - [DBMS - Save Point](https://www.youtube.com/watch?v=30ldSUkswGM)
- **lead** `(layout)`
  - `LEAD` is a window function in SQL that provides access to a row at a specified offset after the current row within a partition. It's the counterpart to the `LAG` function, allowi…
  - [SQL LEAD](https://www.codecademy.com/resources/docs/sql/window-functions/lead)
  - [LAG and LEAD Window Functions in SQL](https://www.youtube.com/watch?v=nHEEyX_yDvo)
- **lag** `(layout)`
  - `LAG` is a window function in SQL that provides access to a row at a specified offset prior to the current row within a partition. It allows you to compare the current row's value…
  - [LAG and LEAD functions](https://www.youtube.com/watch?v=j2u52RQ0qlw)
- **Row_number** `(layout)`
  - ROW\_NUMBER() is a SQL window function that assigns a unique, sequential integer to each row within a partition of a result set. It's useful for creating row identifiers, implemen…
  - [SQL ROW_NUMBER](https://www.sqltutorial.org/sql-window-functions/sql-row_number/)
  - [How to Use ROW_NUMBER OVER() in SQL to Rank Data](https://learnsql.com/blog/row-number-over-in-sql/)

## 13. Data Integrity & Security

Data integrity ensures that the information stored in a database is accurate, consistent, and reliable over its entire lifecycle. Data security involves protecting the database from unauthorized access, modification, or deletion. These two concepts are essent…

- **GRANT and REVOKE** `(layout)`
  - `GRANT` and `REVOKE` are SQL commands used to manage user permissions in a database. `GRANT` is used to give specific privileges (such as `SELECT`, `INSERT`, `UPDATE`, `DELETE`) o…
  - [GRANT](https://www.ibm.com/docs/en/qmf/13.1.3?topic=SS9UMF_13.1.3/igm/igm/tpc/dsq_priv_sql_grant.htm)
  - [REVOKE](https://www.ibm.com/docs/en/qmf/13.1.3?topic=SS9UMF_13.1.3/igm/igm/tpc/dsq_priv_sql_revoke.htm)
- **DB Security Best Practices** `(layout)`
  - Database security best practices are a collection of methods used to protect sensitive data from unauthorized access, modification, or deletion. They involve implementing access c…
  - [What is database security?](https://www.ibm.com/think/topics/database-security)

## 14. Stored Procedures and Functions

Stored procedures and functions are precompiled database objects that encapsulate a set of SQL statements and logic. Stored procedures can perform complex operations and are typically used for data manipulation, while functions are designed to compute and ret…

  - [Stored Procedure vs Functions](https://www.shiksha.com/online-courses/articles/stored-procedure-vs-function-what-are-the-differences/)

*No subtopics.*

## 15. Performance Optimization

Performance optimization in SQL focuses on making your queries run faster and more efficiently. This involves techniques like using indexes to speed up data retrieval, rewriting queries for better performance, and understanding how the database engine execute…

  - [Performance Tuning SQL Queries](https://mode.com/sql-tutorial/sql-performance-tuning)
  - [SQL performance tuning](https://stackify.com/performance-tuning-in-sql-server-find-slow-queries/)

- **Query Analysis Techniques**
  - Understanding how SQL queries are executed is essential for performance tuning. Tools like `EXPLAIN` or `EXPLAIN PLAN` allow you to dissect the execution plan the database uses fo…
  - [EXPLAIN](https://docs.snowflake.com/en/sql-reference/sql/explain)
  - [EXPLAIN PLAN](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/EXPLAIN-PLAN.html)

## 16. Advanced SQL Concepts

Advanced SQL concepts encompass a wide range of sophisticated techniques and features that go beyond basic querying and data manipulation. These include complex joins, subqueries, window functions, stored procedures, triggers, and advanced indexing strategies…

- **Window Functions**
  - Window functions perform calculations across a set of rows that are related to the current row. Unlike standard aggregate functions that group rows into a single result row, windo…
  - [SQL Window Functions](https://mode.com/sql-tutorial/sql-window-functions)
  - [SQL Window Functions in 10 Minutes](https://www.youtube.com/watch?v=y1KCM8vbYe4)
- **Recursive Queries**
  - Recursive queries are SQL queries that refer to themselves within their own definition. They're used to process hierarchical or tree-structured data, where relationships exist bet…
  - [Recursive Queries in SQL](https://codedamn.com/news/sql/recursive-queries-in-sql)
  - [Recursive SQL Expression Visually Explained](https://builtin.com/data-science/recursive-sql)
- **Pivot / Unpivot Operations**
  - Pivot and unpivot operations transform the structure of data within a table. Pivoting rotates rows into columns, aggregating data based on common values. Conversely, unpivoting tr…
  - [SQL PIVOT](https://builtin.com/articles/sql-pivot)
  - [SQL UNPIVOT](https://duckdb.org/docs/sql/statements/unpivot.html)
- **CTEs (Common Table Expressions)**
  - Common Table Expressions (CTEs) in SQL are named temporary result sets that exist within the scope of a single `SELECT`, `INSERT`, `UPDATE`, `DELETE`, or `MERGE` statement. Define…
  - [Common Table Expressions (CTEs)](https://hightouch.com/sql-dictionary/sql-common-table-expression-cte)
  - [What is a Common Table Expression?](https://learnsql.com/blog/what-is-common-table-expression/)
- **Dynamic SQL**
  - Dynamic SQL refers to the ability to construct and execute SQL statements programmatically during runtime. Instead of writing static SQL queries directly into your code, you can b…
  - [Dynamic SQL in SQL Server](https://www.sqlshack.com/dynamic-sql-in-sql-server/)
  - [Dynamic SQL](https://www.youtube.com/watch?v=01LZMCotcpY)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Statements

- **SELECT statement**
  - SELECT is one of the most fundamental SQL commands, used to retrieve data from one or more tables in a database. It allows you to specify which columns to fetch, apply filtering c…
- **INSERT Statement**
  - The INSERT statement in SQL is used to add new rows of data into a table. It specifies the table to which you want to add data, and the values you want to insert into each column…
- **DELETE Statement**
  - The DELETE statement removes rows from a table. You specify which table to remove data from and can use a WHERE clause to filter which rows should be deleted based on specific con…
- **UPDATE Statement**
  - The UPDATE statement modifies existing data within a table. It allows you to change the values of one or more columns for specific rows based on a specified condition. You use the…
- **SUM**
  - SUM is an aggregate function in SQL used to calculate the total of a set of values. It's commonly used with numeric columns in combination with GROUP BY clauses to compute totals…
- **AVG**
  - The `AVG()` function in SQL is an aggregate function that calculates the average value of a numeric column. It returns the sum of all the values in the column, divided by the coun…

### Different Types

- **GROUP BY**
  - `GROUP BY` is an SQL clause used in `SELECT` statements to arrange identical data into groups. It's typically used with aggregate functions (like `COUNT`, `SUM`, `AVG`) to perform…
- **ORDER BY**
  - The `ORDER BY` clause in SQL is used to sort the result set of a query by one or more columns. By default, the sorting is in ascending order, but you can specify descending order…
- **INSERT**
  - INSERT is a SQL command used to add new rows of data into a table. It specifies which table to add the data to and provides the values for each column in the new row. You can inse…
- **UPDATE Statement**
  - The UPDATE statement modifies existing data within a table. It allows you to change the values of one or more columns in a table, based on specified conditions. You can update a s…
- **Row**
  - In SQL, a row (also called a record or tuple) represents a single, implicitly structured data item in a table. Each row contains a set of related data elements corresponding to th…
- **Table**
  - A table is a fundamental structure for organizing data in a relational database. It consists of rows (records) and columns (fields), representing a collection of related data entr…

### Other side boxes

- **Foreign Key**
  - A foreign key in SQL is a column or group of columns in one table that refers to the primary key of another table. It establishes a link between two tables, enforcing referential…
- **first_value**

### String Functions

- **CONCAT**
  - `CONCAT` is an SQL function used to combine two or more strings into a single string. It takes multiple input strings as arguments and returns a new string that is the concatenati…
- **LENGTH**
  - The `LENGTH` function in SQL returns the number of characters in a string. It's used to measure the size of text data, which can be helpful for data validation, formatting, or ana…
- **SUBSTRING**
  - SUBSTRING is a SQL function used to extract a portion of a string. It allows you to specify the starting position and length of the substring you want to extract. This function is…
- **REPLACE**
  - The `REPLACE` function in SQL is used to substitute all occurrences of a specified substring within a string with a new substring. It takes three arguments: the original string, t…
- **UPPER**
  - UPPER is a string function that transforms all characters in a given string to uppercase. It accepts a single string or character-based column as an argument and returns a new str…
- **LOWER**
  - The `LOWER` function in SQL converts all characters in a specified string to lowercase. It's a string manipulation function that takes a single argument (the input string) and ret…
- **DATE**
  - The DATE data type in SQL is used to store calendar dates (typically in the format YYYY-MM-DD). It represents a specific day without any time information. DATE columns are commonl…
- **TIME**
  - The TIME data type in SQL is used to store time values, typically in the format of hours, minutes, and seconds. It's useful for recording specific times of day without date inform…
- **TIMESTAMP**
  - A TIMESTAMP is a data type used to store a specific point in time, typically including both date and time components. It often includes fractions of a second (milliseconds or micr…

### Numeric Functions

- **FULL OUTER JOIN**
  - A `FULL OUTER JOIN` in SQL combines the results of both `LEFT` and `RIGHT OUTER JOIN`s. It returns all rows from both tables, matching records where the join condition is met and…
- **CEILING**
  - The `CEILING()` function in SQL returns the smallest integer greater than or equal to a given numeric value. It's useful when you need to round up a number to the nearest whole nu…
- **ROUND**
  - The `ROUND` function in SQL is used to round a numeric value to a specified number of decimal places. It takes two arguments: the number to be rounded and the number of decimal pl…
- **Self Join**
  - A self join is a query in SQL that joins a table to itself. This is useful when you want to compare rows within the same table, often based on a hierarchical relationship or other…
- **CASE**
  - The CASE statement in SQL is used to create conditional logic within a query, allowing you to perform different actions based on specific conditions. It operates like an if-else s…
- **COALESCE**
  - `COALESCE` is an SQL function that returns the first non-null value in a list of expressions. It's commonly used to handle null values or provide default values in queries. `COALE…

### Conditional

- **Cross Join**
  - A Cross Join produces a result set that is the number of rows in the first table multiplied by the number of rows in the second table. If a WHERE clause is used in conjunction wit…
- **NULLIF**
  - `NULLIF` is an SQL function that compares two expressions and returns NULL if they are equal, otherwise it returns the first expression. It's particularly useful for avoiding divi…
- **Transaction Isolation Levels**
  - Transaction isolation levels in SQL define the degree to which the operations in one transaction are visible to other concurrent transactions. There are typically four standard le…

### Date and Time

- **DATEPART**
  - `DATEPART` is a useful function in SQL that allows you to extract a specific part of a date or time field. You can use it to get the year, quarter, month, day of the year, day, we…
- **DATEADD**
  - `DATEADD` is an SQL function used to add or subtract a specified time interval to a date or datetime value. It typically takes three arguments: the interval type (e.g., day, month…

### Query Optimization Techniques

- **Using Indexes**
  - Indexes in SQL are database objects that improve the speed of data retrieval operations on database tables. They work similarly to an index in a book, allowing the database engine…
- **Optimizing Joins**
  - Optimizing joins in SQL involves techniques to improve the performance of queries that combine data from multiple tables. Key strategies include using appropriate join types (e.g.…
- **Reducing Subqueries**
  - Reducing subqueries is a common SQL optimization technique, especially when dealing with complex logic or large datasets. Correlated subqueries, which are evaluated once for each…
- **Selective Projection**
  - Selective projection in SQL refers to the practice of choosing only specific columns (attributes) from a table or query result, rather than selecting all available columns. This t…
