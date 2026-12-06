# Paste new rows / links here, then run:  ./hld
# Columns: lecture | module | title | topics | status | link
# Lecture numbers follow the YouTube release order ("Episode N" = LN), not the
# spreadsheet. Numbers of unreleased lectures are placeholders; use None when the
# number is not known yet (shown as "–" in the syllabus).
MODULES = {
    1: "Foundations", 2: "Scaling the Application", 3: "Storing Data",
    4: "Making It Fast", 5: "How Systems Communicate",
    6: "Distributed Systems Thinking", 7: "Running Systems in Production",
    8: "Interview Playbook", 9: "Case Studies",
}

Y = "https://youtu.be/"

LECTURES = [
    (1, 1, "What is System Design?", "Definition, HLD vs LLD, functional vs non-functional requirements, the nine qualities (scalability, performance, availability, reliability, consistency, durability, security, cost, maintainability), why trade-offs are unavoidable", "Done", Y + "RNa0Lx4nu80"),
    (2, 1, "How an App Works Behind the Scenes", "Client and server, request and response, data centers, IP addresses, DNS, latency, CPU/RAM/disk (desk vs almirah), databases, APIs, static vs dynamic content", "Done", Y + "gjwDm_zgj04"),
    (3, 1, "Measuring and Estimating a System", "Latency vs throughput, bandwidth, QPS, percentiles (p50/p99), latency numbers every engineer should know, back-of-the-envelope estimation with a worked example", "Done", Y + "Dhkli6PCAs4"),
    (4, 2, "The Story of an App Growing Up", "One server to full architecture: separate database, multiple servers, load balancer, cache, replicas, CDN, queue, sharding. A map of the course", "Done", Y + "Blzq5VqcsFI"),
    (5, 2, "Scaling Servers and Load Balancers", "Vertical vs horizontal scaling, stateless vs stateful, sessions, Single Point of Failure, redundancy, load balancers (L4 vs L7, algorithms, health checks, sticky sessions, failover)", "Done", Y + "6JjFSJK0Y_w"),
    (6, 3, "SQL vs NoSQL", "Tables, keys, joins, transactions, ACID, normalization vs denormalization, NoSQL types (key-value, document, wide-column, graph), BASE, how to choose", "Done", Y + "sgPK9u_Q9T4"),
    (7, 3, "Indexing", "Full scan vs index, B-tree and LSM-tree intuition, primary/secondary/composite indexes, why indexes slow down writes", "Done", Y + "w5rvdOsvPV8"),
    (8, 3, "Replication", "Leader-follower, sync vs async, replication lag, read-your-writes, failover, multi-leader and leaderless replication, quorums", "Done", Y + "sExuv_ZfNBA"),
    (9, 3, "Sharding and Consistent Hashing", "Vertical vs horizontal partitioning, shard keys, range vs hash sharding, hotspots and the celebrity problem, resharding, cross-shard queries, why hash % N breaks, hash ring, virtual nodes", "Done", Y + "yA7WcTHnv3I"),
    (10, 4, "Caching", "Cache hit/miss, where caches live, TTL, eviction (LRU, LFU), cache-aside, read-through, write-through, write-back, invalidation, thundering herd, cache penetration, hot keys, Redis vs Memcached", "Done", Y + "-rUAoWPYXLE"),
    (11, 4, "Object Storage and CDNs", "Why files don't belong in a database, blob storage (S3), metadata vs content, chunking, presigned URLs, how CDNs work, edge servers, push vs pull, edge invalidation, GeoDNS and Anycast", "Done", Y + "-7K7hHVNPMw"),
    (None, 1, "How Computers Talk: Protocols", "HTTP/HTTPS, methods, status codes, headers, cookies, TCP vs UDP, ports, TLS basics", "Not started", ""),
    (12, 5, "APIs and Real-Time Communication", "REST principles, idempotency, pagination, versioning, error handling, REST vs gRPC vs GraphQL, polling, long polling, WebSockets, Server-Sent Events, webhooks", "Not started", ""),
    (13, 5, "Message Queues and Kafka", "Producers and consumers, decoupling, absorbing spikes, delivery guarantees, dead letter queues, ordering, queue vs pub/sub, Kafka (topics, partitions, consumer groups, offsets), event-driven architecture", "Not started", ""),
    (14, 5, "Microservices, Proxies and API Gateways", "Monolith vs microservices, service boundaries, service discovery, forward vs reverse proxy, Nginx, API gateways, when microservices are a bad idea", "Not started", ""),
    (15, 6, "Why Distributed Systems Are Hard + CAP", "Unreliable networks, partial failures, slow vs dead machines, CAP theorem, PACELC, strong vs eventual vs causal consistency", "Not started", ""),
    (16, 6, "Consensus, Time and Unique IDs", "Leader election, Raft intuition, split brain, ZooKeeper/etcd, clock skew, logical clocks, ID generation (auto-increment, UUID, Snowflake)", "Not started", ""),
    (17, 6, "Distributed Transactions", "Why cross-service transactions are hard, Two-Phase Commit, Saga (choreography vs orchestration), outbox pattern, idempotency keys", "Not started", ""),
    (18, 7, "Reliability and Observability", "Timeouts, retries with backoff and jitter, circuit breakers, bulkheads, graceful degradation, multi-region setups, disaster recovery (RPO/RTO), logs/metrics/traces, SLA/SLO/SLI, error budgets", "Not started", ""),
    (19, 7, "Security", "Authentication vs authorization, sessions vs tokens, JWT, OAuth 2.0 and SSO, HTTPS/TLS, encryption at rest, password hashing, DDoS protection, secrets management, least privilege", "Not started", ""),
    (20, 7, "Search and Data Processing", "Inverted indexes, Elasticsearch basics, batch vs stream processing, MapReduce/Spark/Flink intuition, data warehouses vs data lakes, ETL", "Not started", ""),
    (21, 8, "How to Crack the System Design Interview", "Step-by-step framework, time management, communication, common mistakes, expectations at SDE-1 vs SDE-2 vs senior, mock interview done badly then well", "Not started", ""),
    (22, 9, "Design a URL Shortener", "ID generation, base62, caching, read-heavy design", "Not started", ""),
    (23, 9, "Design a Rate Limiter", "Token bucket, leaky bucket, fixed and sliding windows, distributed counters", "Not started", ""),
    (24, 9, "Design a Chat App", "WebSockets, delivery receipts, online status, group chat, push notifications", "Not started", ""),
    (25, 9, "Design a News Feed", "Fan-out on write vs read, celebrity problem, ranking, notifications", "Not started", ""),
    (26, 9, "Design a Video Streaming Platform", "Upload pipeline, transcoding, adaptive bitrate, CDN, live traffic spikes", "Not started", ""),
    (27, 9, "Design a Ticket Booking System", "Concurrency, seat locking, virtual waiting room", "Not started", ""),
    (28, 9, "Design a Ride-Sharing App", "Location updates, geohash, quadtree, driver matching", "Not started", ""),
    (29, 9, "Design a Payment System", "Idempotency, ledgers, reconciliation, consistency", "Not started", ""),
]
