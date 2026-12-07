# Redis Roadmap

**Track:** `redis`
**Type:** skill
**Source stats:** 162 content boxes, 16 content edges, 15 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. What is Redis?

Redis is an open-source, in-memory data structure store, primarily used as a database, cache, and message broker. It supports various data structures like strings, hashes, lists, sets, and sorted sets, making it highly versatile. Redis operates with extremely…

  - [What is Redis?](https://redis.io/docs/latest/get-started/)
  - [Introduction to Redis](https://redis.io/about/)
  - [Redis - Wikipedia](https://en.wikipedia.org/wiki/Redis)
  - [What is Redis Explained? - IBM](https://www.ibm.com/think/topics/redis)

*No subtopics.*

## 2. Strings

Strings in Redis are binary-safe, meaning they can contain any kind of data, including text, integers, floats, or even binary data like images and they can hold up to 512 MB of data per key. Redis strings support a wide range of operations, from basic CRUD (C…

  - [Redis Strings](https://redis.io/docs/latest/develop/data-types/strings/)

*No subtopics.*

## 3. Lists

Lists in Redis are ordered collections of string elements, allowing operations such as pushing, popping, and accessing elements by index. Lists support various commands, like `LPUSH` and `RPUSH` to add elements to the beginning or end, `LPOP` and `RPOP` to re…

  - [Redis Lists](https://redis.io/docs/latest/develop/data-types/lists/)

- **LPUSH** `(layout)`
  - `LPUSH` is a Redis command that inserts one or more elements at the beginning (left side) of a list. If the list does not exist, it creates a new list before performing the insert…
  - [LPUSH](https://redis.io/docs/latest/commands/lpush/)
- **RPUSH** `(layout)`
  - The RPUSH command will insert all the specified values at the tail end o the list that is stored at the defined key, if the key does not exist then it will be created as an empty…
  - [RPUSH](https://redis.io/docs/latest/commands/rpush/)
- **LPOP** `(layout)`
  - `LPOP` is a Redis command that removes and returns the first element from the left side of a list. If the list is empty or does not exist, it returns `nil`. This command is common…
  - [LPOP](https://redis.io/docs/latest/commands/lpop/)
- **RPOP** `(layout)`
  - The RPOP command removes and then returns the last elements of the list stored and the specified key, by default it will pop only a single element from the list.
  - [RPOP](https://redis.io/docs/latest/commands/rpop/)

## 4. Sets

A Redis set is an unordered collection of members which can be used to track unique items, represent relations and perform set operations.

  - [Redis Sets](https://redis.io/docs/latest/develop/data-types/sets/)

- **SADD** `(layout)`
  - The SADD command will add the specified members to the set which is stored and the defined key, any specified members that are already a member of the set will simply be ignored.
  - [SADD](https://redis.io/docs/latest/commands/sadd/)
- **SREM** `(layout)`
  - The SREM command will remove the specified members from the set stored at the defined key, specified members that are not a member of the set will be ignored.
  - [SREM](https://redis.io/docs/latest/commands/srem/)
- **SMEMBERS** `(layout)`
  - The SMEMBERS command returns all the members of the set that is defined at key.
  - [SMEMBERS](https://redis.io/docs/latest/commands/smembers/)

## 5. Hashes

Hashes in Redis are a data type that allows you to store a collection of key-value pairs under a single key, similar to a dictionary or a map. Each hash can hold multiple fields, and each field has its own value, making hashes ideal for representing objects o…

  - [Redis Hashes](https://redis.io/docs/latest/develop/data-types/hashes/)

*No subtopics.*

## 6. Sorted Sets

A sorted set in Redis is a collection of unique strings, or members, that are ordered by an associated score. When more than one string has the same score, the strings are ordered lexicographically.

  - [Sorted Sets](https://redis.io/docs/latest/develop/data-types/sorted-sets/)

*No subtopics.*

## 7. Atomicity in Redis

Atomicity in Redis refers to the property that ensures a set of operations is executed as a single, indivisible unit. This means that either all the operations are executed successfully or none of them are. Atomicity is crucial in Redis to maintain consistenc…

  - [Atomicity with Lua](https://redis.io/learn/develop/java/spring/rate-limiting/fixed-window/reactive-lua)
  - [Atomicity in Redis operations](https://lucaspin.medium.com/atomicity-in-redis-operations-a1d7bc9f4a90)

- **Usecases** `(layout)`
  - Sorted Sets are used for leaderboards, priority queues, and time-series indexes where entries are ordered by a timestamp score. They also support autocomplete features using lexic…

## 8. Pipelining

Pipelining in Redis is a technique that allows clients to send multiple commands to the server without waiting for individual responses after each command. Instead, the commands are sent in a batch, and responses are read together at the end. This reduces the…

  - [Redis Pipelining](https://redis.io/docs/latest/develop/use/pipelining/)

*No subtopics.*

## 9. Batch Operations

Batch operations in Redis allow you to execute multiple commands efficiently in a single network round-trip. While Redis does not have true batching like some databases (where a set of operations are sent together and processed atomically), it provides ways t…

  - [Batch Operations in Redis](https://www.compilenrun.com/docs/middleware/redis/redis-operations/redis-batch-operations/)
  - [Using Pipelining to Batch Issue Commands](https://www.alibabacloud.com/help/en/redis/use-cases/use-pipelining-to-batch-issue-commands#:~:text=You%20can%20use%20the%20Redis,network%20latency%20and%20improving%20performance.)

- **GEOADD** `(layout)`
  - The `GEOADD` command in Redis is used to add geospatial data to a sorted set, where each entry consists of a member (a unique identifier) and its corresponding longitude and latit…
  - [GEOADD](https://redis.io/docs/latest/commands/geoadd/)

## 10. Bitmaps

In Redis, Bitmaps are a data structure that allows you to manipulate individual bits within a string value. While Redis doesn't have a native "bitmap" data type, it uses strings to represent bitmaps. The power of bitmaps comes from their ability to perform op…

  - [Bitmap](https://redis.io/docs/latest/develop/data-types/bitmaps/)
  - [Redis Bitmap Explained](https://youtu.be/oj8LdJQjhJo?si=jem54LfPbZtrpnEP)

- **Usecases** `(layout)`
  - Sets are used to track unique visitors, manage tags or labels, implement friend lists, and enforce uniqueness constraints. Set operations like intersection and difference are part…

## 11. HyperLogLog

HyperLogLog is a probabilistic data structure that estimates the cardinality (count of unique items) of a set using a fixed amount of memory, regardless of how many items are added. Redis implements it using at most 12 KB per key. The estimate has a standard…

  - [HyperLogLog Documentation](https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/)
  - [Redis HyperLogLog Explained](https://www.youtube.com/watch?v=MunL8nnwscQ)

*No subtopics.*

## 12. Streams

A Redis stream is a data structure that acts like an append-only log but can also implement multiple operations to overcome limits seen in typical append-only logs. These include random access in O(1) time and complex consumption strategies, such as consumer…

  - [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)
  - [Transport Layer Security Documentation](https://redis.io/docs/latest/operate/rc/security/database-security/tls-ssl/)

- **Usecases** `(layout)`
  - Streams are used for event sourcing, activity logs, and inter-service messaging where message history and replay capability matter. Consumer groups allow workloads to be distribut…

## 13. Geospatial Indexes

Redis Geospatial Indexes store geographic coordinates (longitude and latitude) and support queries like finding all locations within a given radius. Internally, coordinates are encoded as Sorted Set scores using the Geohash algorithm. This allows spatial prox…

  - [Geospatial Indexing](https://redis.io/docs/latest/develop/interact/search-and-query/indexing/geoindex/)
  - [Geospatial Indexes in Redis](https://codesignal.com/learn/courses/redis-data-structures-beyond-basics/lessons/introduction-to-geospatial-indexes-in-redis-using-java)

*No subtopics.*

## 14. Pub/Sub

Redis Pub/Sub is a messaging pattern where publishers send messages to channels and subscribers receive them in real time. There is no message storage: if a subscriber is offline when a message is published, it will not receive it. This distinguishes Pub/Sub…

  - [Pub/Sub in Redis](https://redis.io/docs/latest/develop/interact/pubsub/)

- **SUBSCRIBE** `(layout)`
  - The SUBSCRIBE command subscribes the client to the channels specified, once subscribed the client enters a state where it is not supposed to issue any other commands, except from…
  - [SUBSCRIBE](https://redis.io/docs/latest/commands/subscribe/)

## 15. Transactions

Redis Transactions group a sequence of commands that execute atomically using `MULTI` and `EXEC`. All commands queued between these two are executed in order without interruption from other clients. If a client disconnects before calling `EXEC`, the queued co…

  - [Transactions](https://redis.io/docs/latest/develop/interact/transactions/)
  - [MULTI](https://redis.io/docs/latest/commands/multi/)
  - [EXEC](https://redis.io/docs/latest/commands/exec/)
  - [DISCARD](https://redis.io/docs/latest/commands/discard/)
  - +1 more

- **WATCH** `(layout)`
  - The WATCH command marks the given keys to be watched for conditional execution of a transaction. It's a critical component of Redis's approach to handling race conditions in multi…
  - [WATCH](https://redis.io/docs/latest/commands/watch/)

## 16. Lua Scripting

Lua scripting in Redis allows users to execute custom scripts atomically on the server side, enabling complex operations to be performed in a single step. Lua scripts are run using the `EVAL` or `EVALSHA` commands, and can manipulate multiple keys and values…

  - [Lua Programming Language](https://www.lua.org/)
  - [Lua in 100 Seconds](https://www.youtube.com/watch?v=jUuqBZwwkQw)
  - [Full Lua Programming Crash Course](https://www.youtube.com/watch?v=1srFmjt1Ib0)

- **EVAL** `(layout)`
  - The `EVAL` command in Redis allows the execution of Lua scripts directly on the server, enabling complex operations that can be atomically executed. This command takes a Lua scrip…
  - [EVAL](https://redis.io/docs/latest/commands/eval/)
  - [Redis EVAL Command](https://www.tutorialspoint.com/redis/scripting_eval.htm)

## 17. Persistence Options

Redis offers multiple strategies for persisting in-memory data to disk so it can be recovered after a restart. The two main mechanisms are RDB snapshots and the Append-Only File. Each has different trade-offs between performance, durability, and recovery spee…

  - [Data Persistence](https://redis.io/docs/latest/operate/rc/databases/configuration/data-persistence/)
  - [Redis Persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/)

- **No Persistence Option** `(layout)`
  - The **No Persistence** option in Redis disables all data persistence mechanisms, meaning that no data will be saved to disk. This can be configured by turning off both RDB snapsho…
  - [Redis Persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/)

## 18. Authentication

Authentication in Redis is a security feature used to restrict access to the server by requiring clients to authenticate themselves with a password before performing any commands. This helps prevent unauthorized users from connecting to your Redis instance an…

  - [AUTH](https://redis.io/docs/latest/commands/auth/)

*No subtopics.*

## 19. Network Security

Network security for Redis involves restricting access using firewalls, binding Redis to specific interfaces, and using private networks or VPNs. Redis should never be exposed directly to the public internet without authentication. The `bind` directive and fi…

  - [Redis Authentication](https://redis.io/docs/latest/operate/oss_and_stack/management/security/#authentication)
  - [Redis Network Security](https://redis.io/docs/latest/operate/rc/security/database-security/network-security/)

*No subtopics.*

## 20. Replication Basics

Redis replication allows one primary instance to replicate its data to one or more replica instances in real time. Replicas receive a stream of write commands from the primary and apply them to maintain an identical dataset. Replication is asynchronous by def…

  - [Redis Replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/)

*No subtopics.*

## 21. Redis Sentinel

Redis Sentinel serves as a robust high-availability solution for Redis deployments, offering a comprehensive suite of monitoring, notification, and automatic failover capabilities. By continuously overseeing master and replica Redis servers, Sentinel ensures…

  - [High Availability with Redis Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/)

*No subtopics.*

## 22. Clustering

Redis Cluster is a distributed implementation of Redis that provides automatic data partitioning across multiple nodes and ensures high availability through data replication. It uses a sharding mechanism to split data across nodes using a hash slot system, wh…

  - [Scale with Redis Cluster](https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/)
  - [How to Create a Cluster in Redis](https://www.youtube.com/watch?v=N8BkmdZzxDg)

- **Search** `(layout)`
  - Redis Search enhances the Redis experience by offering a robust set of search and query features, including a rich query language, incremental indexing for JSON and hash documents…
  - [Search and Query](https://redis.io/docs/latest/operate/oss_and_stack/stack-with-enterprise/search/)
  - [Querying, Indexing and Full-text Search in Redis](https://www.youtube.com/watch?v=infTV4ifNZY)
- **RedisTimeSeries** `(layout)`
  - RedisTimeSeries is a module for storing and querying time-series data. It supports automatic downsampling, retention policies, and aggregation functions like average, min, and max…
  - [RedisTimeSeries](https://redis.io/timeseries/)
  - [Time Series Documentation](https://redis.io/docs/latest/develop/data-types/timeseries/)
- **RedisBloom** `(layout)`
  - RedisBloom adds probabilistic data structures to Redis, including Bloom filters, Cuckoo filters, Count-Min Sketch, and Top-K. Bloom filters allow fast membership testing with a co…
  - [RedisBloom](https://redis.io/probabilistic/)
  - [RedisBloom/RedisBloom - GitHub](https://github.com/RedisBloom/RedisBloom)

## 23. SSL/TLS Encryption

SSL/TLS is supported by Redis starting with version 6 as an optional feature that needs to be enabled at compile time. TLS will add a layer to the communication stack with overheads due to the read and writes from an SSL connection and integrity checks, this…

  - [Redis TLS Support](https://redis.io/docs/latest/operate/oss_and_stack/management/security/encryption/#getting-started)
  - [Transport Layer Security Documentation](https://redis.io/docs/latest/operate/rc/security/database-security/tls-ssl/)

- **Max Memory Policy** `(layout)`
  - The `maxmemory-policy` setting controls how Redis selects keys to evict when the memory limit is reached. Options include evicting the least recently used key (`allkeys-lru`), evi…
  - [Database Memory Limits](https://redis.io/docs/latest/operate/rs/databases/memory-performance/memory-limit/)
  - [Eviction Policy](https://redis.io/docs/latest/operate/rs/databases/memory-performance/eviction-policy/)

## 24. Redis Modules

Redis Modules are extensions that add new data types and commands to Redis. They are loaded at startup via `redis.conf` or the `MODULE LOAD` command. Modules allow Redis to be extended for specialized use cases without modifying the core server.

- **RedisJSON**
  - RedisJSON is a Redis module that adds native JSON support. It allows storing, querying, and modifying JSON documents in place using a path-based syntax. Operations work on sub-doc…
  - [RedisJSON](https://redis.io/json/)
  - [RedisJSON/RedisJSON - GitHub](https://github.com/RedisJSON/RedisJSON)

## 25. redis.conf

`redis.conf` is the configuration file used by Redis to set up server parameters and customize its behavior. This file allows administrators to specify various settings, including memory limits, persistence options (like RDB and AOF), network configurations (…

  - [Redis Configuration Documentation](https://redis.io/docs/latest/operate/oss_and_stack/management/config/)
  - [Redis Configuration File Example](https://redis.io/docs/latest/operate/oss_and_stack/management/config-file/)

*No subtopics.*

## 26. Backup and Recovery

Backing up and recovering Redis data is crucial for ensuring data persistence and reliability. Redis, by default, stores its data in memory for fast access, but it provides mechanisms to persist data to disk to allow for recovery in case of failure or system…

  - [Backup and Recovery](https://redis.io/redis-enterprise/technology/backup-disaster-recovery/)
  - [Backup & Restore Redis Cluster with Stash](https://youtu.be/Py_Ivv-2dcQ?si=z8gAAmhlpUBce4jY)

*No subtopics.*

## 27. Upgrading Redis

Upgrading Redis typically involves careful planning and execution to ensure minimal downtime and data integrity. The process generally includes backing up your data, installing the new Redis version, updating configuration files to accommodate any new setting…

  - [Redis Administration](https://redis.io/docs/latest/operate/oss_and_stack/management/admin/)
  - [Upgrading or Restarting a Redis instance without downtime](https://redis.io/docs/latest/operate/oss_and_stack/management/admin/#upgrading-or-restarting-a-redis-instance-without-downtime)

*No subtopics.*

## 28. Disaster Recovery

Disaster recovery for Redis involves having off-site backups of RDB or AOF files and a documented process for restoring them. Replication across availability zones or data centers reduces the risk of losing data in a regional failure. Redis Sentinel and Clust…

  - [Backup Disaster Recovery](https://redis.io/redis-enterprise/technology/backup-disaster-recovery/)
  - [Disaster Recovery for Redis in the Cloud](https://www.alibabacloud.com/tech-news/a/redis/gtu8u2afbc-disaster-recovery-for-redis-in-the-cloud-strategies-and-best-practices)

*No subtopics.*

## 29. Redis Enterprise

Redis Enterprise is the commercial distribution of Redis provided by Redis Ltd. It extends open-source Redis with features designed for production deployments at scale: active-active geo-distribution, automatic sharding, enhanced security controls, and enterp…

  - [Redis Enterprise](https://redis.io/about/redis-enterprise/)
  - [Redis Enterprise Software](https://redis.io/docs/latest/operate/rs/)
  - [Redis Open Source vs. Enterprise](https://www.metricfire.com/blog/redis-open-source-vs-enterprise/)

- **Active-Active geo Distribution** `(layout)`
  - An Active-Active architecture is a data resiliency architecture that distributes the database information over multiple data centers via independent and geographically distributed…
  - [Active-Active geo-distribution](https://redis.io/active-active/)
  - [What is active active geo-distribution](https://youtu.be/x5iHPPZIlQg?si=ZZCwU-tDCIVDboXc)
- **Redis on Flash** `(layout)`
  - Redis Enterprise is the commercial distribution of Redis provided by Redis Ltd. It extends open-source Redis with features designed for production deployments at scale: active-act…
  - [Redis on Flash](https://redis.io/blog/redis-on-flash-now-3-7x-faster/)
  - [Redis on Flash Data Sheet](https://media.trustradius.com/product-downloadables/1V/DT/TCXS6PSOA64L.pdf)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Overview of Redis / What is it?

- **In-memory Data Structure Store**
  - An in-memory database is a purpose-built database that relies primarily on internal memory for data storage. It enables minimal response times by eliminating the need to access st…
- **Key-value Database**
  - Key-value Database is a non-relational (NoSQL) database that stores data as a collection of key-value pairs. In this model, each piece of data is associated with a unique identifi…
- **Message Broker**
  - Redis can act as a lightweight message broker using its Pub/Sub system or Streams. Producers publish messages to channels or streams, and consumers receive them either in real tim…

### Core Use Cases

- **Cache**
  - Redis cache is an in-memory key-value store used to cache frequently accessed data to improve application performance. By storing data in memory rather than on disk, Redis signifi…
- **Caching**
  - Redis cache is an in-memory key-value store used to cache frequently accessed data to improve application performance. By storing data in memory rather than on disk, Redis signifi…
- **Real-time Analytics**
  - Real-time analytics in Redis involves the immediate processing and analysis of data as it is generated or received, enabling businesses and applications to gain insights and make…
- **Session Management**
  - Redis session management leverages the database's speed and versatility for efficient web application user session handling by using key-value storage with session IDs as keys, al…
- **Pub/Sub Messaging**
  - Redis Pub/Sub allows publishers to send messages to named channels and subscribers to receive them in real time. It follows a fire-and-forget model: messages are delivered to acti…

### Running Redis

- **Redis vs SQL/NoSQL DBs**
  - Redis differs from relational databases by offering no query language, no joins, and no schema enforcement. Compared to document stores like MongoDB, Redis is faster but limited t…
- **When to choose Redis?**
  - Redis is a good choice when an application needs sub-millisecond response times for reads and writes. It fits use cases like caching, session storage, real-time leaderboards, and…
- **Starting the Server**
  - The Redis server is started with the `redis-server` command, optionally followed by a path to a configuration file. By default it listens on port 6379. The server runs in the fore…
- **Connecting using Redis CLI**
  - The Redis CLI (`redis-cli`) is a command-line interface used to interact with a Redis server. It allows users to run Redis commands, monitor the server, manage data, and perform a…
- **Basic Commands / SET, GET**
  - `SET` stores a value under a given key, and `GET` retrieves the value for that key. These are the most fundamental Redis commands and form the basis of all key-value operations. B…

### Key Features

- **Leaderboards and Counters**
  - Sorted Sets in Redis are commonly used to implement leaderboards, where members are ranked by score and rankings update in real time. Atomic increment commands like INCR make coun…
- **Data Persistence Options**
  - Redis offers two main data persistence options: **RDB (Redis Database)** snapshots and **AOF (Append-Only File)**. RDB creates point-in-time snapshots of the dataset at specified…
- **Rich Data Structures**
  - Redis goes beyond simple strings by supporting Lists, Sets, Sorted Sets, Hashes, Bitmaps, HyperLogLog, and Streams. Each structure comes with commands optimized for common operati…
- **High Performance and Scalability**
  - High performance and scalability in Redis are achieved through its in-memory data storage model, which allows for extremely fast read and write operations with minimal latency. Re…

### Installing Redis Locally

- **Using Package Managers**
  - On Linux, Redis can be installed through the system package manager using `apt` on Debian-based systems or `yum` on RHEL-based ones. On macOS, Homebrew provides a Redis formula th…
- **Pre-compiled Binaries**
  - Redis provides pre-compiled binaries for systems where a package manager is not available or where a specific version is needed. Binaries are downloaded from the official Redis we…
- **Using Docker**
  - Redis has an official image on Docker Hub that can be started with a single `docker run` command. Docker is useful for running Redis in an isolated environment or for testing spec…

### Basic Data Operations

- **Setting and Getting Keys**
  - In Redis, setting keys refers to the operation of storing keys by associating them with unique identifiers (keys), it's the process of writing or updating data in the systems. Get…
- **EXPIRE**
  - The EXPIRE command is used to set a time-to-live (TTL) for a key in seconds, after which the key will be automatically deleted. If you need to specify the expiration time in milli…
- **TTL**
  - The TTL command returns the remaining time left to live of a key that is specified, this capability allows a Redis client to check how many seconds a given key will continue to be…

### Common Commands

- **HSET**
  - `HSET` is a Redis command used to set the value of a specified field within a hash. If the field already exists, it updates the value; if not, it adds the field to the hash. This…
- **HGET**
  - `HGET` is a Redis command used to retrieve the value of a specified field within a hash. If the field exists, it returns the value; if not, it returns `nil`. This command is effic…
- **SET**
  - `SET` stores a string value at a key, replacing any existing value. It accepts options for setting expiration (`EX`, `PX`), and conditional flags (`NX` to set only if the key does…
- **GET**
  - The `GET` command in Redis is used to retrieve the value associated with a specified key. If the key exists, it returns the value as a string; if the key does not exist, it return…
- **HGETALL**
  - `HGETALL` is a Redis command that retrieves all the fields and their values from a specified hash. It returns the data as an array of field-value pairs, making it useful for obtai…
- **HDEL**
  - `HDEL` is a Redis command used to delete one or more specified fields from a hash. If the fields exist in the hash, they are removed, and the command returns the number of fields…
- **INCR**
  - `INCR` command used to increment the value of a string key by 1. If the key does not exist, it initializes the key with a value of 0 before performing the increment operation, res…
- **DECR**
  - The `DECR` command in Redis decreases the integer value of a key by 1. If the key does not exist, it is initialized to 0 before performing the decrement. If the key contains a val…
- **HEXISTS**
  - `HEXISTS` is a Redis command used to check if a specified field exists within a hash. It returns `1` if the field is present and `0` if it is not. This command is useful for verif…
- **APPEND**
  - Redis APPEND command is used to add some value in a key. If the key already exists and is a string, this command appends the value at the end of the string. If key does not exist…
- **STRLEN**
  - `STRLEN` returns the length of the string stored at a key in bytes. It returns 0 if the key does not exist. This is useful for validating string size before processing or truncati…
- **More Commands - Hashes**
  - Redis Hashes include operations like HMSET and HMGET to set or retrieve multiple fields and values at once, HINCRBY and HINCRBYFLOAT to increment the value of a field by a given i…
- **More Commands - Strings**
  - Redis strings include a variety of operations that go beyond basic SET and GET functionality. Examples include MSET and MGET for setting and getting multiple keys at once, GETSET…
- **Usecases**
  - Strings are used to store cached HTML fragments, serialized JSON objects, session tokens, and numeric counters. Their simplicity and the availability of atomic operations make the…
- **Usecases**
  - Hashes are well-suited for storing user profiles, product records, and configuration objects where each entity has multiple named attributes. They are more memory-efficient than s…
- **ZADD**
  - The ZADD command adds all of the specified members with the specified scores to the sorted set defined at `key`.
- **ZRANGE**
  - The ZRANGE command can perform multiple range queries including by rank, by score or by lexiographical order. The order of elements returned are always from lowest to highest and…
- **ZRANK**
  - ZRANK returns the rank of member in the sorted set stored at key, with the scores ordered from low to high. The rank is 0-based, which means that the member with the lowest score…
- **ZREM**
  - Removes the specified members from the sorted set stored at key. Non existing members are ignored. An error is returned when key exists and does not hold a sorted set.
- **ZRANGEBYSCORE**
  - This command retrieves elements from a sorted set stored at the specified key. It returns all elements with scores falling within the given min and max range, inclusive of both bo…
- **ZINCRBY**
  - ZINCRBY increments the score of a member in a sorted set by the defined increment. If the member targeted does not exists in the sorted set then it will be added and will be assig…
- **ZCOUNT**
  - ZCOUNT returns the number of elements in the sorted set at the targeted `key`, with a score between `min` and `max`.
- **SISMEMBER**
  - The SISMEMBER command will simply return a boolean value is the members is a part of the set stored at key.
- **LRANGE**
  - `LRANGE` is a Redis command that retrieves a specified range of elements from a list, defined by a start and stop index. The indices can be positive (starting from 0) or negative…
- **LINDEX**
  - `LINDEX` is a Redis command used to retrieve an element from a list by its index. The index can be positive (starting from 0 for the first element) or negative (e.g., -1 for the l…
- **More Commands - Sorted Sets**
  - Redis Sorted Sets include operations like ZREVRANGE to get elements in reverse order, ZRANGEBYLEX to retrieve elements within a specific lexicographical range, and ZINTERSTORE or…
- **SINTER**
  - The SINTER command will return members of the set which will result in the intersection of all the given sets, keys that do not exist are considered to be empty sets.
- **SCARD**
  - `SCARD` is a Redis command used to get the number of members in a set, it returns the cardinality of the specified set, which is the total count of unique elements it contains. If…
- **LLEN**
  - `LLEN` is a Redis command used to return the length of a list stored at a specified key. If the list does not exist, it returns `0`. This command is efficient for quickly checking…
- **LMOVE**
  - `LMOVE` is a Redis command used to atomically move an element from one list to another. It pops an element from the source list (either from the left or right end) and pushes it t…
- **SUNION**
  - `SUNION` returns the union of all specified sets: every member that appears in at least one of them. The result contains no duplicates. `SUNIONSTORE` stores the result at a destin…
- **SDIFF**
  - `SDIFF` returns the members in the first set that are not present in any of the subsequent sets. This computes the set difference. `SDIFFSTORE` saves the result to a destination k…
- **More Commands - Lists**
  - Redis Lists include operations like LTRIM to trim the list to a specified range, RPOPLPUSH to remove an element from one list and append it to another, and BLPOP or BRPOP for bloc…
- **More Commands**
- **More Commands - Sets**
  - Additional Set commands include `SPOP` for removing and returning a random member, `SRANDMEMBER` for returning random members without removal, and `SMOVE` for atomically moving a…
- **Usecases**
  - Lists are commonly used to implement task queues, activity feeds, and chat message histories. The ability to push and pop from both ends makes them flexible for FIFO queues and LI…
- **SETBIT**
  - The SETBIT command sets or clearts the bit at the specified offset in the string value that is stored at the specified key. When the key does not exist, a new string value will be…
- **GETBIT**
  - The `GETBIT` command in Redis retrieves the value of a specific bit at a given offset in a string key. It returns either 0 or 1, depending on the state of the bit at that position…
- **BITOP**
  - The `BITOP` command in Redis performs bitwise operations (AND, OR, XOR, and NOT) across one or more string keys, treating the strings as binary data. The result is stored in a des…
- **BITPOS**
  - The `BITPOS` command in Redis is used to find the position of the first bit set to 1 or 0 in a string key. You can specify a starting and ending byte range for the search. It’s co…
- **BITCOUNT**
  - The BITCOUNT command in Redis is used to count the number of bits set to 1 (i.e., the number of binary 1s) in the value stored at a specific key. Since Redis allows string values…
- **Usecases**
  - Bitmaps are used for feature flags, daily active user tracking, and attendance records where each bit represents one entity or time period. They offer extremely compact storage: t…
- **XADD**
  - The XADD command used to append new entries to a stream data structure. It allows you to add one or more field-value pairs as a single entry, automatically assigning a unique ID t…
- **XLEN**
  - The XLEN command used to get the length of a stream, returning the number of entries it contains. This simple yet powerful command provides a quick way to assess the size of a str…
- **XRANGE**
  - The XRANGE command used for retrieving messages from a stream. It allows you to query a range of messages based on their IDs, returning them in chronological order. This command i…
- **GEOSEARCH**
  - The `GEOSEARCH` command in Redis is used to query geospatial data by finding members within a specified geographic area. It allows you to search for entries based on a central poi…
- **PFMERGE**
  - `PFMERGE` is a Redis command used to combine multiple HyperLogLog data structures into a single HyperLogLog key, creating a new structure that represents the union of all unique e…
- **More Commands - Streams**
  - Streams include a variety of operations that enhance the core functionality provided by basic commands like XADD and XREAD. Examples include XDEL to remove specific entries from a…
- **More Commands - Geospatial Indexes**
  - Redis Geospatial indexes include operations like GEODIST to calculate the distance between two members of a geospatial set, GEOHASH to retrieve the Geohash representation of locat…
- **PFADD**
  - `PFADD` command used to add elements to a HyperLogLog data structure, which is designed for estimating the cardinality (number of unique elements) of a dataset. When elements are…
- **PFCOUNT**
  - `PFCOUNT` is a Redis command used to retrieve the estimated number of unique elements in one or more HyperLogLog structures. It provides an approximate cardinality count with a ty…
- **Usecases**
  - Geospatial indexes are used for store locators, delivery radius checks, nearby user features, and map-based searches. The ability to query by distance in a single Redis command av…
- **Usecases**
  - HyperLogLog is suited for counting unique visitors, search queries, or distinct events at scale where approximate counts are acceptable. It is far more memory-efficient than stori…
- **EXEC**
  - The `EXEC` command in Redis is used to execute a transaction that has been initiated with the `MULTI` command. When a transaction is started with `MULTI`, subsequent commands are…
- **UNSUBSCRIBE**
  - The UNSUBSCRIBE command unsubscribes the client for the given channels, or all channels if none are specifically stated.
- **EVALSHA**
  - The `EVALSHA` command in Redis is used to execute a Lua script that has already been loaded into the server with the `SCRIPT LOAD` command. Instead of sending the entire script ea…
- **MULTI**
  - `MULTI` is a Redis command used to start a transaction, allowing a group of commands to be executed sequentially and atomically. After initiating a `MULTI` block, commands are que…
- **PUBLISH**
  - `PUBLISH` is a Redis command used to send messages to a specified channel in the pub/sub messaging system. When a message is published, all clients that are subscribed to that cha…
- **Usecases**
  - Lua scripting is used when a sequence of reads and writes must happen atomically, such as conditional updates, rate limiting with exact semantics, or multi-step workflows. It avoi…
- **More Commands - Pub/Sub**
  - Redis Pub/Sub include operations like PSUBSCRIBE and PUNSUBSCRIBE for subscribing and unsubscribing to channels using pattern matching, allowing for flexible topic-based subscript…
- **Optimistic Locking**
  - Optimistic locking in Redis uses `WATCH` to detect concurrent modifications without holding a lock. The client reads a value, prepares a transaction, and calls `EXEC`: if the watc…
- **Usecases**
  - Pub/Sub is used for live notifications, chat rooms, real-time dashboards, and broadcasting configuration changes across services. It is effective when messages are transient and d…

### Strings, Lists, Sets, Hashes, Sorted Sets

- **DEL**
  - The `DEL` command in Redis is used to delete one or more keys from the database. If the specified key(s) exist, they are removed, and the command returns the number of keys that w…
- **Overview of Data Types**
  - Redis supports several native data types: Strings, Lists, Sets, Sorted Sets, Hashes, Bitmaps, HyperLogLog, and Streams. Each type is optimized for specific access patterns and com…

### Key Management

- **Naming Conventions**
  - Naming conventions in Redis are crucial for maintaining organized and understandable data structures, especially in large applications. Common practices include using colons (`:`)…
- **Retrieval by Pattern**
  - The SCAN command in Redis is a cursor-based iterator that does not guarantee to return all matching keys in one call, even if COUNT is specified. Instead, SCAN returns a small sub…
- **Expiration**
  - Key expiration in Redis is set using `EXPIRE`, `PEXPIRE`, `EXPIREAT`, or `PEXPIREAT`, depending on whether the timeout is in seconds, milliseconds, or as a Unix timestamp. Once a…
- **XREAD**
  - The XREAD command reads data from one or more streams, only returning entries with an ID greater than the last received ID.

### Snapshotting (RDB)

- **How RDB Works?**
  - The RDB (Redis Database Backup) mechanism in Redis creates snapshots of the dataset at specified intervals and saves them to disk as a compact binary file. This process is trigger…
- **Configuring Save Interval**
  - Configuring the save interval in Redis controls how often data is saved from memory to disk (RDB snapshots). This is done using the `save` directive in the `redis.conf` file. You…
- **Usecases / Best Practices**
- **Usecases / Best Practices**
  - RDB snapshots are best used when point-in-time backups are needed and some data loss on failure is acceptable. They result in compact files and fast restarts. Best practices inclu…
- **How AOF Works?**
  - The Append-Only File (AOF) in Redis is a persistence mechanism that logs every write operation to a file in sequential order, ensuring data durability. Each command is appended to…
- **AOF rewrite & compaction**
  - Persistence refers to the writing of data to durable storage, such as a solid-state disk (SSD). Redis provides a range of persistence options of which AOF (Append Only File) is on…

### Append-Only File (AOF)

- **Truncation / Corruption**
  - Truncation and corruption typically refer to scenarios where data is unexpectedly cut off or altered, compromising its integrity. This can occur due to various reasons, such as su…
- **Append-Only File (AOF) Usecases**
  - Append-Only File (AOF) is a persistence strategy that logs every write operation received by the server into a file, which can be replayed to reconstruct the original dataset duri…
- **RDB vs AOF Tradeoffs**
  - RDB produces smaller files, restarts faster, and has lower write overhead, but can lose minutes of data if Redis crashes between snapshots. AOF has higher durability with much sma…

### Performance Optimization

- **Memory Management**
  - Redis provides several tools for managing memory usage. The `maxmemory` directive caps the amount of RAM Redis can use, and `maxmemory-policy` determines what happens when the lim…
- **Slow Log Analysis**
  - The Redis Slow Log in a system to log any queries that take longer than a specified time. The execution time does not include any I/O operations such as talking with the client, j…
- **redis-benchmark**
  - `redis-benchmark` is a built-in tool that measures Redis throughput by running a configurable number of commands against a live instance. It reports requests per second for each c…
- **Monitoring**
  - Performance monitoring involves tracking metrics like command latency, memory usage, hit/miss ratios, and connection counts over time. Tools like `INFO`, `MONITOR`, and external m…

### Built-in Tools

- **INFO**
  - `INFO` command that provides detailed information and statistics about the server, including memory usage, CPU load, connected clients, replication status, and more. It can be cal…
- **MONITOR**
  - `MONITOR` is a Redis command that provides a real-time feed of all commands executed on the server, displaying each command along with its arguments as they are processed. It is p…
- **RedisInsight**
  - RedisInsight is a graphical management tool for Redis provided by Redis Ltd. It allows browsing keys, running commands, viewing memory usage, and analyzing slow logs through a web…

### 3rd Party Tools

- **RedisCommander**
  - Redis Commander is an open-source, web-based GUI for managing Redis instances. It provides a key browser, command console, and basic server information. It is lightweight and easy…

### Choosing Right Strategy

- **Hybrid Persistence**
  - Hybrid persistence in Redis combines both RDB (Redis Database Backup) and AOF (Append-Only File) mechanisms to leverage the benefits of each. RDB provides efficient snapshot-based…

### Enterprise Features

- **Security and Compliance**
  - Redis Enterprise provides role-based access control, audit logging, and encryption at rest to meet enterprise compliance requirements. It integrates with LDAP and SAML for central…
- **When to consider enterprise?**
  - Redis Enterprise is typically considered when an organization requires enhanced scalability, high availability, and advanced features beyond what open-source Redis provides. It's…
