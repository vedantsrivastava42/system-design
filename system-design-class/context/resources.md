# Resources by week

Every link opened successfully on 22 December 2026. The contents were not reviewed in depth, and some pages may ask for a login or payment.

## How to use this

- One source per topic is enough. Start with the video if there is one, and use the others only when something is unclear.
- Open the "compare" links only after your own attempt. Weeks 1, 2 and 6 are the exception, because they start from a worked design.
- Sources differ. Before copying a part from a worked design, ask whether you need it at your scale.

## The playlist

- [Complete System Design Course, by Padho with Pratyush](https://www.youtube.com/playlist?list=PLCy4-Mb2upaQ)
- On 22 December 2026 it had 14 videos. No video was listed for L3 or L15 to L22, so other sources are given in their place.
- The roadmap uses L13 for both APIs and real-time. These are two separate videos, linked in weeks 1 and 10.
- Check the playlist at the start of each month. If a missing lecture is out, use it.

## Week 1: HLD: How systems work → URL shortener

Learn:

- [L1 course introduction (video)](https://www.youtube.com/watch?v=RNa0Lx4nu80)
- [L2 how a system works (video)](https://www.youtube.com/watch?v=gjwDm_zgj04)
- [HTTP overview, in place of L3](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [Design steps, in place of L22](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery)
- [APIs (video; watch the REST part)](https://www.youtube.com/watch?v=U1GsxUvm9tQ)
- [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
- [L4 measuring a system (video)](https://www.youtube.com/watch?v=Dhkli6PCAs4)

Compare:

- [URL shortener (read this one first)](https://www.hellointerview.com/learn/system-design/problem-breakdowns/bitly)

## Week 2: HLD: Scaling and caching → Rate limiter

Learn:

- [L5 an app growing up (video)](https://www.youtube.com/watch?v=Blzq5VqcsFI)
- [L6 scaling (video)](https://www.youtube.com/watch?v=6JjFSJK0Y_w)
- [L11 caching (video)](https://www.youtube.com/watch?v=-rUAoWPYXLE)
- [Redis data types](https://redis.io/docs/latest/develop/data-types/)

Compare:

- [Rate limiter (read this one first)](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter)

## Week 3: LLD: OOP and class diagrams → Library Management

Learn:

- [OOP concepts in Java](https://docs.oracle.com/javase/tutorial/java/concepts/)
- [UML class diagrams](https://www.visual-paradigm.com/guide/uml-unified-modeling-language/uml-class-diagram-tutorial/)
- [HashMap reference](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html)
- [JUnit guide](https://docs.junit.org/current/user-guide/)

Compare:

- [Library Management in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/librarymanagementsystem)

## Week 4: LLD: SOLID, Strategy, Factory → Tic Tac Toe

Learn:

- [SOLID](https://www.digitalocean.com/community/conceptual-articles/s-o-l-i-d-the-first-five-principles-of-object-oriented-design)
- [Strategy](https://refactoring.guru/design-patterns/strategy)
- [Factory Method](https://refactoring.guru/design-patterns/factory-method)

Compare:

- [Tic Tac Toe in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/tictactoe)

## Week 5: HLD: Databases → URL shortener REST API

Learn:

- [L7 SQL vs NoSQL (video)](https://www.youtube.com/watch?v=sgPK9u_Q9T4)
- [L8 indexing (video)](https://www.youtube.com/watch?v=w5rvdOsvPV8)
- [L9 replication (video)](https://www.youtube.com/watch?v=sExuv_ZfNBA)
- [Bloom filter](https://redis.io/docs/latest/develop/data-types/probabilistic/bloom-filter/)
- [API design](https://www.hellointerview.com/learn/system-design/core-concepts/api-design)

Compare:

- [Pastebin](https://github.com/donnemartin/system-design-primer/tree/master/solutions/system_design/pastebin)

## Week 6: HLD: Queues → Notification system

Learn:

- [L14 queues (video)](https://www.youtube.com/watch?v=Dqe6xkr_3-w)
- [Kafka introduction](https://kafka.apache.org/intro)
- [Timeouts and retries, in place of L19](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [Circuit breaker](https://martinfowler.com/bliki/CircuitBreaker.html)
- [Webhooks in practice](https://docs.stripe.com/webhooks)

Compare:

- [Web crawler (optional exercise)](https://www.hellointerview.com/learn/system-design/problem-breakdowns/web-crawler)

No worked notification design is linked, although the roadmap says to read one first. Ask Claude for a small worked example, or find one you like.

## Week 7: LLD: Singleton, Builder, Decorator → Parking Lot

Learn:

- [Singleton](https://refactoring.guru/design-patterns/singleton)
- [Builder](https://refactoring.guru/design-patterns/builder)
- [Decorator](https://refactoring.guru/design-patterns/decorator)

Compare:

- [Parking Lot in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/parkinglot)
- [Parking Lot walkthrough](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/parking-lot)

## Week 8: LLD: State and Chain of Responsibility → ATM

Learn:

- [State](https://refactoring.guru/design-patterns/state)
- [Chain of Responsibility](https://refactoring.guru/design-patterns/chain-of-responsibility)

Compare:

- [ATM in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/atm)
- [Vending Machine in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/vendingmachine)

## Week 9: Mixed: Catch-up 1 + first 2-hour coding round

Compare:

- [Stack Overflow in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/stackoverflow)

No linked solution for Snake Game (the repository only has Snake and Ladder, a different game). Ask Claude to review yours.

## Week 10: HLD: Real-time → WhatsApp chat

Learn:

- [Real-time communication (video)](https://www.youtube.com/watch?v=7tQGKuqrpTc)
- [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [Real-time updates](https://www.hellointerview.com/learn/system-design/patterns/realtime-updates)

Compare:

- [WhatsApp](https://www.hellointerview.com/learn/system-design/problem-breakdowns/whatsapp)
- [Live comments](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-live-comments)

## Week 11: HLD: Sharding and feeds → Instagram feed

Learn:

- [L10 sharding and consistent hashing (video)](https://www.youtube.com/watch?v=yA7WcTHnv3I)
- [Sharding](https://www.hellointerview.com/learn/system-design/core-concepts/sharding)
- [Elasticsearch, in place of L21](https://www.hellointerview.com/learn/system-design/deep-dives/elasticsearch)

Compare:

- [Instagram](https://www.hellointerview.com/learn/system-design/problem-breakdowns/instagram)
- [News feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed)

## Week 12: LLD: Threads and locks → Logging System

Learn:

- [Java concurrency lessons](https://docs.oracle.com/javase/tutorial/essential/concurrency/)
- [java.util.concurrent reference](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/package-summary.html)

Compare:

- [Logging framework in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/loggingframework)

## Week 13: LLD: Observer and seat locking → BookMyShow (code)

Learn:

- [Observer](https://refactoring.guru/design-patterns/observer)

Compare:

- [Movie ticket booking in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/movieticketbookingsystem)

## Week 14: HLD: Consistency and locking → BookMyShow at scale

Learn:

- [CAP theorem, in place of L16](https://www.hellointerview.com/learn/system-design/core-concepts/cap-theorem)
- [Dealing with contention](https://www.hellointerview.com/learn/system-design/patterns/dealing-with-contention)
- [PostgreSQL row locks](https://www.postgresql.org/docs/current/explicit-locking.html)
- [Redis locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/)

Compare:

- [Ticketmaster](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ticketmaster)

## Week 15: HLD: Files and video → YouTube

Learn:

- [L12 object storage and CDN (video)](https://www.youtube.com/watch?v=-7K7hHVNPMw)
- [Handling large files](https://www.hellointerview.com/learn/system-design/patterns/large-blobs)
- [S3 multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html)
- [Upload links (presigned URLs)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)
- [HTTP Live Streaming](https://developer.apple.com/streaming/)

Compare:

- [YouTube](https://www.hellointerview.com/learn/system-design/problem-breakdowns/youtube)
- [Dropbox, for Google Drive](https://www.hellointerview.com/learn/system-design/problem-breakdowns/dropbox)

## Week 16: LLD: Composite, Adapter, Facade → Splitwise

Learn:

- [Composite](https://refactoring.guru/design-patterns/composite)
- [Adapter](https://refactoring.guru/design-patterns/adapter)
- [Facade](https://refactoring.guru/design-patterns/facade)

Compare:

- [Splitwise in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/splitwise)
- [File system walkthrough](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/file-system)

## Week 17: LLD: LRU and Proxy → LRU cache

Learn:

- [LinkedHashMap reference (see access order)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/LinkedHashMap.html)
- [Proxy](https://refactoring.guru/design-patterns/proxy)

Compare:

- [LRU cache in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/lrucache)

## Week 18: Mixed: Catch-up 2 + first mocks

Compare:

- [Ride sharing in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/ridesharingservice)
- [Pub/sub in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/pubsubsystem)

## Week 19: HLD: Location and services → Uber

Learn:

- [Redis geospatial](https://redis.io/docs/latest/develop/data-types/geospatial/)
- [Microservices, in place of L15](https://microservices.io/patterns/microservices.html)
- [When one app is enough](https://microservices.io/patterns/monolithic.html)
- [API gateway](https://microservices.io/patterns/apigateway.html)

Compare:

- [Uber](https://www.hellointerview.com/learn/system-design/problem-breakdowns/uber)
- [Local delivery, for Swiggy](https://www.hellointerview.com/learn/system-design/problem-breakdowns/gopuff)

## Week 20: HLD: Payments → Payment system

Learn:

- [Safe retries with idempotency](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
- [Payment states at Stripe](https://docs.stripe.com/payments/paymentintents/lifecycle)
- [Saga, in place of L18](https://microservices.io/patterns/data/saga.html)
- [Outbox](https://microservices.io/patterns/data/transactional-outbox.html)
- [Ledger ideas](https://martinfowler.com/eaaDev/AccountingNarrative.html)

Compare:

- [Payment system](https://www.hellointerview.com/learn/system-design/problem-breakdowns/payment-system)

## Week 21: LLD: Command and Memento → Elevator

Learn:

- [Command](https://refactoring.guru/design-patterns/command)
- [Memento](https://refactoring.guru/design-patterns/memento)
- [Template Method](https://refactoring.guru/design-patterns/template-method)

Compare:

- [Elevator in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/elevatorsystem)
- [Elevator walkthrough](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/elevator)
- [Chess in Java](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/java/src/chessgame)

## Week 22: LLD: Machine coding structure → Inventory Management

Learn:

- [Repository](https://martinfowler.com/eaaCatalog/repository.html)
- [Service layer](https://martinfowler.com/eaaCatalog/serviceLayer.html)
- [Dependency injection](https://martinfowler.com/articles/injection.html)
- [Special Case, the idea behind Null Object](https://martinfowler.com/eaaCatalog/specialCase.html)

Compare:

- [Inventory Management walkthrough](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/inventory-management)

## Week 23: HLD: Startup systems → Multi-tenant SaaS

Learn:

- [Authentication, in place of L20](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [JWT](https://jwt.io/introduction)
- [OAuth 2.0](https://oauth.net/2/)
- [Multi-tenant design](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/overview)
- [Logs, metrics and traces](https://opentelemetry.io/docs/concepts/observability-primer/)

Compare:

- [Long-running tasks, for the background jobs exercise](https://www.hellointerview.com/learn/system-design/patterns/long-running-tasks)

No worked helpdesk design is linked. Compare with the multi-tenant guide and Claude's review.

## Week 24: HLD: AI systems 1: RAG and agents → LLM chat app

Learn:

- [Streaming replies](https://platform.claude.com/docs/en/build-with-claude/streaming)
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [Retrieval for AI systems](https://www.anthropic.com/engineering/contextual-retrieval)
- [Vector databases](https://www.hellointerview.com/learn/system-design/deep-dives/vector-databases)
- [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

No worked chat app design is linked. Compare with the streaming and tool use pages and Claude's review.

## Week 25: HLD: AI systems 2: agentic workflows and governance → AI support agent

Learn:

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [A real orchestrator system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)
- [NIST AI risk framework (skim only)](https://www.nist.gov/itl/ai-risk-management-framework)
- [Testing AI answers](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [pgvector, for your documents API](https://github.com/pgvector/pgvector)

No worked support agent design is linked. Compare with the two Anthropic articles and Claude's review.

## Week 26: Mixed: Robust AI system, your work and final mocks (6 days)

Learn:

- [GitHub webhooks](https://docs.github.com/en/webhooks/about-webhooks)

Compare:

- [Distributed cache, for the key-value store mock](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-cache)

No linked solution for Calendar or the AI code review tool. Ask Claude to review yours.
