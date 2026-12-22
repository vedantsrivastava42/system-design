# Roadmap: 26 weeks of system design

Generated from the Waypoint roadmap. 1 January to 30 June 2027, 10 hours a week. Weeks run Friday to Thursday. L numbers are playlist lectures.

## Rules

- One main design a week. Understanding it well matters more than finishing everything.
- Items are in day order: Friday 1h, Saturday 2.5h, Sunday 2.5h, then 1h a day. Take the next unticked one.
- HLD weeks: 1, 2, 5, 6, 10, 11, 14, 15, 19, 20, 23, 24, 25. LLD weeks: 3, 4, 7, 8, 12, 13, 16, 17, 21, 22. Mixed weeks: 9, 18, 26.
- A ref such as L14 is the playlist lecture. Watch it in that slot if you have not seen it. If it is not out, use any short article or video.
- Weeks 1, 2 and 6: read a worked design first, then redraw it. From week 10: try it yourself first, then compare.
- Where to find worked designs: the playlist design videos if they are out, the System Design Primer on GitHub, Hello Interview, or Alex Xu's System Design Interview. Pick one per design, not all of them.
- For LLD solutions: the awesome-low-level-design repository on GitHub. Look only after your own code runs, except in week 3.
- For the AI weeks: Anthropic's 'Building effective agents' for workflows and orchestrators, the OWASP Top 10 for LLM applications for guardrails, and one company engineering blog.
- Every LLD design follows the same 7 steps and folder structure from week 3.
- Small designs are an outline and one diagram in an hour. Stop when the hour ends.
- If a topic is not clear after its hour, write down the question and move on. Using it in the design usually helps, and catch-up weeks are for the rest.
- Behind? Skip in this order: optional items, the Wednesday exercise, then the closer look on Monday. Never skip the main design or the catch-up weeks.
- Even when behind, keep these small ones, because they are on your senior's lists or often asked: HashMap (week 3), REST API build and Bloom filter (5), sharding strategy and typeahead (11), Google Drive (15), file system (16), message queue (18), e-commerce (20), Stack Overflow (9).
- Timed rounds: a small version that runs beats a large one that does not. Not finishing the first few is normal.
- In a bad week, or when DSA is heavy, do only the topics and the Sunday block. That still counts as a good week.

## All weeks

- Week 1 (1 Jan to 7 Jan): HLD: How systems work → URL shortener
- Week 2 (8 Jan to 14 Jan): HLD: Scaling and caching → Rate limiter
- Week 3 (15 Jan to 21 Jan): LLD: OOP and class diagrams → Library Management
- Week 4 (22 Jan to 28 Jan): LLD: SOLID, Strategy, Factory → Tic Tac Toe
- Week 5 (29 Jan to 4 Feb): HLD: Databases → URL shortener REST API
- Week 6 (5 Feb to 11 Feb): HLD: Queues → Notification system
- Week 7 (12 Feb to 18 Feb): LLD: Singleton, Builder, Decorator → Parking Lot
- Week 8 (19 Feb to 25 Feb): LLD: State and Chain of Responsibility → ATM
- Week 9 (26 Feb to 4 Mar): Mixed: Catch-up 1 + first 2-hour coding round
- Week 10 (5 Mar to 11 Mar): HLD: Real-time → WhatsApp chat
- Week 11 (12 Mar to 18 Mar): HLD: Sharding and feeds → Instagram feed
- Week 12 (19 Mar to 25 Mar): LLD: Threads and locks → Logging System
- Week 13 (26 Mar to 1 Apr): LLD: Observer and seat locking → BookMyShow (code)
- Week 14 (2 Apr to 8 Apr): HLD: Consistency and locking → BookMyShow at scale
- Week 15 (9 Apr to 15 Apr): HLD: Files and video → YouTube
- Week 16 (16 Apr to 22 Apr): LLD: Composite, Adapter, Facade → Splitwise
- Week 17 (23 Apr to 29 Apr): LLD: LRU and Proxy → LRU cache
- Week 18 (30 Apr to 6 May): Mixed: Catch-up 2 + first mocks
- Week 19 (7 May to 13 May): HLD: Location and services → Uber
- Week 20 (14 May to 20 May): HLD: Payments → Payment system
- Week 21 (21 May to 27 May): LLD: Command and Memento → Elevator
- Week 22 (28 May to 3 Jun): LLD: Machine coding structure → Inventory Management
- Week 23 (4 Jun to 10 Jun): HLD: Startup systems → Multi-tenant SaaS
- Week 24 (11 Jun to 17 Jun): HLD: AI systems 1: RAG and agents → LLM chat app
- Week 25 (18 Jun to 24 Jun): HLD: AI systems 2: agentic workflows and governance → AI support agent
- Week 26 (25 Jun to 30 Jun): Mixed: Robust AI system, your work and final mocks (6 days)

## Week 1 (1 Jan to 7 Jan): HLD: How systems work → URL shortener

Start slowly. Learn how one request travels and how a design answer is built, then study one simple design and redraw it.

- **Fri** (1h, learn): L2 + L3 One request end to end: browser, DNS, server, database, HTTP, TCP vs UDP
- **Sat** (1h, learn): L1 + L22 Requirements and the design steps: what it does, how well it must work, then APIs, data, diagram
- **Sat** (1h, learn): L13 REST API basics: endpoints, GET and POST, status codes. Write the endpoints for a todo app and for your URL shortener
- **Sat** (0.5h, build): URL shortener: read one worked solution, close it, then write the requirements from memory. Create a short link, open it, optional expiry.
- **Sun** (2.5h, build): URL shortener: redraw it yourself, then add detail. APIs, tables, diagram, then how a short ID is made (a counter turned into base62)
- **Mon** (1h, build): URL shortener, one closer look: what happens step by step when someone opens a short link
- **Tue** (1h, build): URL shortener: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, learn): L4 Rough estimates: requests per second and storage in round numbers, for one app you use
- **Thu** (0.5h, revise): Explain URL shortener aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can draw the URL shortener from memory and explain each box in one sentence.

## Week 2 (8 Jan to 14 Jan): HLD: Scaling and caching → Rate limiter

Learn what to add when one server is not enough, then study and redraw a rate limiter.

- **Fri** (1h, learn): L5 + L6 Scaling: bigger server vs more servers, stateless servers, load balancer, health checks
- **Sat** (1h, learn): L11 Caching: cache-aside, expiry (TTL), what happens when data changes
- **Sat** (1h, learn): Redis basics: key-value, counters, expiry, sorted sets
- **Sat** (0.5h, build): Rate limiter: read one worked solution, close it, then write the requirements from memory. Limit each user to 100 requests a minute across several servers.
- **Sun** (2.5h, build): Rate limiter: redraw it yourself, then add detail. APIs, tables, diagram, then the token bucket idea with counters in Redis
- **Mon** (1h, build): Rate limiter, one closer look: what to do when Redis is down: allow or block?
- **Tue** (1h, build): Rate limiter: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Improve last week's URL shortener: add a load balancer and a cache, one line on what each fixes
- **Thu** (0.5h, revise): Explain Rate limiter aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain when a cache helps, how it goes stale, and how a token bucket works.

## Week 3 (15 Jan to 21 Jan): LLD: OOP and class diagrams → Library Management

Java OOP basics, then your first design, kept small.

- **Fri** (1h, learn): OOP: the four pillars, interface vs abstract class, composition over inheritance, private fields, enums
- **Sat** (1h, learn): Class diagrams, and the 7-step LLD template and folder structure in your short notes. Use them for every LLD design
- **Sat** (1.5h, build): Library Management: requirements and class diagram. Look at one finished class diagram first, close it, then draw your own. Books, copies, members, borrow, return.
- **Sun** (2.5h, build): Library Management: code the main flow in Java. Keep models, services and storage in separate classes
- **Mon** (1h, build): Library Management: finish the code. Add late fees and search by title
- **Tue** (1h, build): Library Management: test it and tidy up. Set up JUnit and write your first two tests: borrow limit reached, book already borrowed
- **Wed** (1h, learn): HashMap internals: equals and hashCode, buckets, collisions, resizing. Understand it, no need to code it
- **Thu** (0.5h, revise): Compare your Library Management with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** Library Management runs from a Main and matches your diagram.

## Week 4 (22 Jan to 28 Jan): LLD: SOLID, Strategy, Factory → Tic Tac Toe

Rules for clean classes and the two patterns you will use most.

- **Fri** (1h, learn): SOLID: the five principles, one small Java example each
- **Sat** (1h, learn): Strategy and Factory: swap behaviour, and create objects in one place
- **Sat** (1.5h, build): Tic Tac Toe: requirements and class diagram. N by N board, two players, win and draw.
- **Sun** (2.5h, build): Tic Tac Toe: code the main flow in Java. Strategy for the win rule, Factory for players
- **Mon** (1h, build): Tic Tac Toe: finish the code. Add a simple bot player as a new class
- **Tue** (1h, build): Tic Tac Toe: test it and tidy up. Row, column and diagonal wins, a draw, an invalid move
- **Wed** (1h, build): Take one messy class and fix two SOLID problems in it
- **Thu** (0.5h, revise): Compare your Tic Tac Toe with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** Adding a new player type means adding a class, not editing old ones.

## Week 5 (29 Jan to 4 Feb): HLD: Databases → URL shortener REST API

Learn how databases work, then use one for real by building the system you designed in week 1.

- **Fri** (1h, learn): L7 SQL vs NoSQL: tables, transactions, when to pick which
- **Sat** (1h, learn): L8 Indexes: why they make reads fast and writes slower
- **Sat** (1h, learn): L9 Replication: a leader, copies for reads, and why a copy can be behind
- **Sat** (0.5h, build): URL shortener API: write down the endpoints, the table and its index, and set up an empty project
- **Sun** (2.5h, build): Practical coding, 2h then 30 min review: URL shortener REST API in your daily stack with a real database. Create, redirect, expiry, input checks, clear error codes. Note your time, but don't worry about it yet
- **Mon** (1h, build): URL shortener API: finish it. Add a list endpoint with pagination, and 3 tests
- **Tue** (1h, build): Small design, Pastebin: outline and diagram only. What changes from the URL shortener when the text is large?
- **Wed** (1h, learn): Bloom filter: a quick 'definitely not / maybe' check; use it for custom aliases in your URL shortener
- **Thu** (0.5h, revise): Explain your API, its table and its index aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** Your API creates and opens short links from a real database, and you can say why the short code has an index.

## Week 6 (5 Feb to 11 Feb): HLD: Queues → Notification system

Learn to do slow work in the background, then design the classic example.

- **Fri** (1h, learn): L14 Queues and Kafka: producer, consumer, partitions, consumer groups
- **Sat** (1h, learn): L19 When things fail: timeouts, retries with a growing wait, dead letter queue, circuit breaker
- **Sat** (1h, learn): L13 APIs, part 2: webhooks, pagination, and idempotency (a repeat request is safe)
- **Sat** (0.5h, build): Notification system: read one worked solution, close it, then write the requirements from memory. Email, SMS and push, with user preferences.
- **Sun** (2.5h, build): Notification system: redraw it yourself, then add detail. APIs, tables, diagram, then one queue per channel, workers, and what happens when a provider is down
- **Mon** (1h, build): Notification system, one closer look: how you avoid sending the same message twice
- **Tue** (1h, build): Notification system: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, webhook delivery: outline and diagram only. What changes compared with notifications?
- **Thu** (0.5h, revise): Explain Notification system aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Extra:** Optional: web crawler
- **Goal for the week:** You can explain what happens to notifications if the email provider is down for an hour.

## Week 7 (12 Feb to 18 Feb): LLD: Singleton, Builder, Decorator → Parking Lot

Three small patterns and the most asked LLD question.

- **Fri** (1h, learn): Singleton and Builder: one safe Singleton version, and when Builder helps
- **Sat** (1h, learn): Decorator: add extras by wrapping an object
- **Sat** (1.5h, build): Parking Lot: requirements and class diagram. Floors, spot types, vehicles, tickets, fees.
- **Sun** (2.5h, build): Parking Lot: code the main flow in Java. Strategy for fees, Factory for vehicles
- **Mon** (1h, build): Parking Lot: finish the code. Add exit and payment, and create tickets with a Builder
- **Tue** (1h, build): Parking Lot: test it and tidy up. Lot full, wrong spot type, fee for several hours
- **Wed** (1h, build): Coffee pricing with Decorator: base drink plus add-ons
- **Thu** (0.5h, revise): Compare your Parking Lot with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** Parking Lot runs from a Main, and a new fee rule is a new class.

## Week 8 (19 Feb to 25 Feb): LLD: State and Chain of Responsibility → ATM

Designs where the allowed action depends on the current state.

- **Fri** (1h, learn): State: draw the states and arrows first; how it differs from Strategy
- **Sat** (1h, learn): Chain of Responsibility: pass a request along handlers
- **Sat** (1.5h, build): ATM: requirements and class diagram. Insert card, enter PIN, check balance, withdraw.
- **Sun** (2.5h, build): ATM: code the main flow in Java. State for the card and PIN flow
- **Mon** (1h, build): ATM: finish the code. Dispense 500, 200 and 100 notes with Chain of Responsibility
- **Tue** (1h, build): ATM: test it and tidy up. Wrong PIN, not enough balance, not enough cash
- **Wed** (1h, build): Vending Machine, on paper: state diagram and class diagram only
- **Thu** (0.5h, revise): Compare your ATM with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can draw the state diagram and explain State vs Strategy.

## Week 9 (26 Feb to 4 Mar): Mixed: Catch-up 1 + first 2-hour coding round

No new topics. Finish what is left, repeat what felt weak, and try your first timed round.

- **Fri** (1h, revise): List what is unfinished or still confusing from weeks 1 to 8, and pick the top three
- **Sat** (2.5h, revise): Finish or relearn your top three
- **Sun** (2.5h, build): Machine coding, 2h then 30 min review: Snake Game, as a text version. Moving, eating, growing, hitting a wall or itself. A small working version beats a big broken one
- **Mon** (1h, revise): OOD discussion, 45 min aloud: Stack Overflow, no code. Questions, answers, votes, reputation
- **Tue** (1h, revise): HLD redo from memory: Notification system
- **Wed** (1h, revise): Pattern sheet: the seven patterns so far, one line each with where you used it. Add new ones as you learn them
- **Thu** (1h, revise): Rest or catch-up
- **Goal for the week:** Weeks 1 to 8 are finished, or you have knowingly dropped what is left. Snake Game runs.

## Week 10 (5 Mar to 11 Mar): HLD: Real-time → WhatsApp chat

From now on, try each design yourself before reading a solution.

- **Fri** (1h, learn): L13 Real-time options: polling, server-sent events, WebSockets
- **Sat** (1h, learn): Chat basics: open connections, who is on which server, sent, delivered and read
- **Sat** (1h, learn): Storing messages: ordering, unique IDs (L17), loading old chats
- **Sat** (0.5h, build): WhatsApp chat: write the requirements and rough numbers yourself. 1:1 chat, small groups, offline users.
- **Sun** (2.5h, build): WhatsApp chat: design it yourself on paper. APIs, tables, diagram, then how a message reaches someone connected to another server
- **Mon** (1h, build): WhatsApp chat, one closer look: what happens when the receiver is offline
- **Tue** (1h, build): WhatsApp chat: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, live cricket comments: outline and diagram only. Why is this different from chat?
- **Thu** (0.5h, revise): Explain WhatsApp chat aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Extra:** Optional: video calls
- **Goal for the week:** You can trace one message from sender to an offline receiver.

## Week 11 (12 Mar to 18 Mar): HLD: Sharding and feeds → Instagram feed

Learn to split data and build feeds, plus the search basics behind a search box.

- **Fri** (1h, learn): L10 Sharding: splitting data, choosing a key, hot spots, the idea of consistent hashing
- **Sat** (1h, learn): Fan-out: build the feed when posting or when reading, and the celebrity problem
- **Sat** (1h, learn): L21 Search basics: inverted index, Elasticsearch, suggestions by prefix
- **Sat** (0.5h, build): Instagram feed: write the requirements and rough numbers yourself. Post a photo, follow people, see a home feed.
- **Sun** (2.5h, build): Instagram feed: design it yourself on paper. APIs, tables, diagram, then how the feed is built for normal users and for celebrities
- **Mon** (1h, build): Instagram feed, one closer look: your sharding strategy. Pick a shard key for posts and for followers, and say which one could become a hot spot
- **Tue** (1h, build): Instagram feed: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, typeahead search box: outline and diagram. Prepare suggestions ahead of time and cache them
- **Thu** (0.5h, revise): Explain Instagram feed aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain both ways to build a feed and when to mix them.

## Week 12 (19 Mar to 25 Mar): LLD: Threads and locks → Logging System

Concurrency is hard for everyone. This week only covers the basics.

- **Fri** (1h, learn): Threads: what a race condition is, synchronized, thread pools
- **Sat** (1h, learn): Locks and safe collections: ReentrantLock, ConcurrentHashMap, BlockingQueue, deadlock
- **Sat** (1.5h, build): Logging System: requirements and class diagram. Levels, console and file output.
- **Sun** (2.5h, build): Logging System: code the main flow in Java. One shared logger, Strategy for outputs
- **Mon** (1h, build): Logging System: finish the code. Write to the file from a background thread with a BlockingQueue
- **Tue** (1h, build): Logging System: test it and tidy up. Ten threads log at once and no line is lost
- **Wed** (1h, build): Write one race condition on purpose, then fix it
- **Thu** (0.5h, revise): Compare your Logging System with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can show a race condition and fix it.

## Week 13 (26 Mar to 1 Apr): LLD: Observer and seat locking → BookMyShow (code)

The most useful LLD question for your targets. Next week you design the same system at scale.

- **Fri** (1h, learn): Observer: notify many listeners when something changes
- **Sat** (1h, learn): Seat locking in code: hold, expire, confirm
- **Sat** (1.5h, build): BookMyShow: requirements and class diagram. Theatres, shows, seats, booking.
- **Sun** (2.5h, build): BookMyShow: code the main flow in Java. Seat hold with a timeout, one lock per show
- **Mon** (1h, build): BookMyShow: finish the code. Release expired holds
- **Tue** (1h, build): BookMyShow: test it and tidy up. Two threads book one seat and only one wins
- **Wed** (1h, build): API and tables for BookMyShow: endpoints, main tables, and the query that stops double booking
- **Thu** (0.5h, revise): Compare your BookMyShow with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** A test proves two people cannot book the same seat.

## Week 14 (2 Apr to 8 Apr): HLD: Consistency and locking → BookMyShow at scale

You coded this last week, so the problem is familiar. Now design the whole system.

- **Fri** (1h, learn): L16 Consistency: CAP in plain words, when old data is fine and when it is not
- **Sat** (1h, learn): Locking: database row lock, version check, Redis lock with expiry
- **Sat** (1h, learn): Handling a rush: waiting room, queue, atomic stock count
- **Sat** (0.5h, build): BookMyShow at scale: write the requirements and rough numbers yourself. Browse shows, hold a seat, pay.
- **Sun** (2.5h, build): BookMyShow at scale: design it yourself on paper. APIs, tables, diagram, then seat hold and payment without double booking
- **Mon** (1h, build): BookMyShow at scale, one closer look: what happens if payment succeeds after the hold expires
- **Tue** (1h, build): BookMyShow at scale: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, IRCTC Tatkal or a flash sale: outline and diagram only
- **Thu** (0.5h, revise): Explain BookMyShow at scale aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain three ways to lock a seat and pick one.

## Week 15 (9 Apr to 15 Apr): HLD: Files and video → YouTube

Learn how large files are stored and delivered.

- **Fri** (1h, learn): L12 Object storage and CDN: files vs their details, upload links, serving from nearby
- **Sat** (1h, learn): Video basics: upload, convert to several qualities, stream in small pieces
- **Sat** (1h, learn): Large uploads: chunks, resume after failure
- **Sat** (0.5h, build): YouTube: write the requirements and rough numbers yourself. Upload a video, watch a video.
- **Sun** (2.5h, build): YouTube: design it yourself on paper. APIs, tables, diagram, then the path from upload to playback
- **Mon** (1h, build): YouTube, one closer look: what changes when millions watch one live match
- **Tue** (1h, build): YouTube: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, Google Drive: outline and diagram only. Reuse the upload path
- **Thu** (0.5h, revise): Explain YouTube aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can draw the path of a video from upload to a viewer.

## Week 16 (16 Apr to 22 Apr): LLD: Composite, Adapter, Facade → Splitwise

Structural patterns in small examples, then a very common machine coding question, without a timer.

- **Fri** (1h, learn): Composite: folders and files treated the same way
- **Sat** (1h, learn): Adapter and Facade: wrap Razorpay and Stripe behind one simple interface
- **Sat** (1.5h, build): Splitwise: requirements and class diagram. Users, groups, expenses, balances.
- **Sun** (2.5h, build): Splitwise: code the main flow in Java. Strategy for equal, exact and percent splits
- **Mon** (1h, build): Splitwise: finish the code. Show who owes whom
- **Tue** (1h, build): Splitwise: test it and tidy up. Percent not adding to 100, rounding, one person paying for all
- **Wed** (1h, build): Tiny file system: folders, files and total size, using Composite
- **Thu** (0.5h, revise): Compare your Splitwise with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Extra:** Optional: simplify debts
- **Goal for the week:** Splitwise runs with three split types.

## Week 17 (23 Apr to 29 Apr): LLD: LRU and Proxy → LRU cache

One design that is common in both DSA and LLD rounds.

- **Fri** (1h, learn): How an LRU cache works: HashMap plus doubly linked list, on paper
- **Sat** (1h, learn): Proxy: a cache in front of a slow service, same interface
- **Sat** (1.5h, build): LRU cache: requirements and class diagram. Get, put, capacity.
- **Sun** (2.5h, build): LRU cache: code the main flow in Java. Build it by hand, without LinkedHashMap
- **Mon** (1h, build): LRU cache: finish the code. Make it thread-safe with one lock, then add the caching Proxy
- **Tue** (1h, build): LRU cache: test it and tidy up. Eviction order, updating an existing key, many threads
- **Wed** (1h, build): Token bucket rate limiter in Java: one class, one test. You designed it in week 2
- **Thu** (0.5h, revise): Compare your LRU cache with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can write an LRU cache from a blank file and explain why each operation is O(1).

## Week 18 (30 Apr to 6 May): Mixed: Catch-up 2 + first mocks

No new topics. Catch up, then find out what is weak while there is still time to fix it.

- **Fri** (1h, revise): List what is unfinished or still confusing from weeks 10 to 17, and pick the top three
- **Sat** (2.5h, revise): Finish or relearn your top three
- **Sun** (2.5h, build): Machine coding, 2h then 30 min review: Cab booking (Uber). Riders, drivers, trips, fare. Get one full trip running first
- **Mon** (1h, revise): HLD mock, 45 min aloud: any design you have already done
- **Tue** (1h, revise): Review the mock: write your two weakest steps and one fix for each
- **Wed** (1h, build): Small in-memory message queue: one topic, two consumers, each keeping its own position. Reuse your week 12 threads
- **Thu** (1h, revise): Rest or catch-up
- **Goal for the week:** You know your two weakest HLD steps, and one full trip runs in your cab booking code.

## Week 19 (7 May to 13 May): HLD: Location and services → Uber

Find what is near, and split a system into services sensibly.

- **Fri** (1h, learn): Finding nearby things: geohash, the idea only
- **Sat** (1h, learn): Live locations: drivers sending updates every few seconds
- **Sat** (1h, learn): L15 Microservices and API gateway, and when one app is enough
- **Sat** (0.5h, build): Uber: write the requirements and rough numbers yourself. Request a ride, find a driver, track the trip.
- **Sun** (2.5h, build): Uber: design it yourself on paper. APIs, tables, diagram, then matching a rider with a nearby driver
- **Mon** (1h, build): Uber, one closer look: how two riders are kept from getting the same driver
- **Tue** (1h, build): Uber: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, Swiggy: outline and diagram only. What can you reuse from Uber?
- **Thu** (0.5h, revise): Explain Uber aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain how a nearby driver is found without checking every driver.

## Week 20 (14 May to 20 May): HLD: Payments → Payment system

Money must never be lost or charged twice. This week is about how.

- **Fri** (1h, learn): Payments: idempotency keys, payment states, provider callbacks
- **Sat** (1h, learn): L18 Transactions across services: saga (undo steps) and outbox
- **Sat** (1h, learn): A simple ledger, and checking it daily against the provider
- **Sat** (0.5h, build): Payment system: write the requirements and rough numbers yourself. A customer pays a merchant by UPI or card.
- **Sun** (2.5h, build): Payment system: design it yourself on paper. APIs, tables, diagram, then retries without charging twice
- **Mon** (1h, build): Payment system, one closer look: what happens when the provider never replies
- **Tue** (1h, build): Payment system: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, e-commerce like Amazon: one rough diagram of product page, cart, stock and checkout. Go deeper only on checkout: list the undo for each step
- **Thu** (0.5h, revise): Explain Payment system aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain why a retried payment is charged only once.

## Week 21 (21 May to 27 May): LLD: Command and Memento → Elevator

The last two patterns you need in practice, then a classic design.

- **Fri** (1h, learn): Command and Memento: actions as objects, and undo
- **Sat** (1h, learn): Template Method, using Chess: sketch the piece classes, then write one turn as fixed steps
- **Sat** (1.5h, build): Elevator: requirements and class diagram. One lift first: requests, direction, doors.
- **Sun** (2.5h, build): Elevator: code the main flow in Java. State for the lift, Strategy for choosing the next floor
- **Mon** (1h, build): Elevator: finish the code. Add a second lift
- **Tue** (1h, build): Elevator: test it and tidy up. Requests above and below, same floor, no requests
- **Wed** (1h, build): Tiny text editor: type, delete, undo and redo with Command
- **Thu** (0.5h, revise): Compare your Elevator with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** Elevator works with two lifts, and undo works in the text editor.

## Week 22 (28 May to 3 Jun): LLD: Machine coding structure → Inventory Management

How to lay out code so that adding a requirement is easy.

- **Fri** (1h, learn): Repository, service layer, passing dependencies through constructors, Null Object
- **Sat** (1h, learn): Better tests: swap real storage for in-memory storage, and decide what is worth testing
- **Sat** (1.5h, build): Inventory Management: requirements and class diagram. Products, warehouses, stock in and out, reserve for an order.
- **Sun** (2.5h, build): Inventory Management: code the main flow in Java. Services with repositories behind interfaces
- **Mon** (1h, build): Inventory Management: finish the code. Strategy for choosing a warehouse, Observer for low-stock alerts
- **Tue** (1h, build): Inventory Management: test it and tidy up. Not enough stock, a cancelled reservation, two orders for the last item
- **Wed** (1h, build): Small LLM client in Java: one interface, two fake providers with Adapter, a retry, and a switch to the second when the first fails
- **Thu** (0.5h, revise): Compare your Inventory Management with one good solution, then say aloud the main thing you would change and why
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Extra:** Optional: code the full Chess game from your week 21 sketch
- **Goal for the week:** You can add a new warehouse rule without editing the stock service.

## Week 23 (4 Jun to 10 Jun): HLD: Startup systems → Multi-tenant SaaS

The kind of system funded startups ask about, at a modest size.

- **Fri** (1h, learn): L20 Security: login, roles, sessions vs JWT, OAuth, password hashing
- **Sat** (1h, learn): Many companies in one app: tenant_id on every table, and keeping data apart
- **Sat** (1h, learn): Knowing it works: logs, metrics, traces and alerts
- **Sat** (0.5h, build): Multi-tenant SaaS: write the requirements and rough numbers yourself. A helpdesk tool for 5,000 companies.
- **Sun** (2.5h, build): Multi-tenant SaaS: design it yourself on paper. APIs, tables, diagram, then roles, tenant isolation, per-company limits
- **Mon** (1h, build): Multi-tenant SaaS, one closer look: what happens when one huge company slows everyone down
- **Tue** (1h, build): Multi-tenant SaaS: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, background jobs for slow AI work such as writing a long report: queue, progress, retries, and no job run by two workers at once
- **Thu** (0.5h, revise): Explain Multi-tenant SaaS aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain how one company never sees another's data.

## Week 24 (11 Jun to 17 Jun): HLD: AI systems 1: RAG and agents → LLM chat app

The first of two AI weeks. What an AI feature needs around it, with no machine learning maths.

- **Fri** (1h, learn): LLMs in production: streaming, cost, caching, usage limits, switching provider
- **Sat** (1h, learn): Embeddings and RAG: find the right documents, then ask the model
- **Sat** (1h, learn): Agents and tool calling: the model picks a function, your code runs it, the result goes back
- **Sat** (0.5h, build): LLM chat app: write the requirements and rough numbers yourself. Chat with streaming replies and saved history.
- **Sun** (2.5h, build): LLM chat app: design it yourself on paper. APIs, tables, diagram, then the streaming path, history and per-user limits
- **Mon** (1h, build): LLM chat app, one closer look: what the user sees when the AI provider is down
- **Tue** (1h, build): LLM chat app: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Small design, Q&A over company documents: outline and diagram. How do you respect permissions? You build a small version next week
- **Thu** (0.5h, revise): Explain LLM chat app aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** You can explain RAG and tool calling in a few sentences each, and how you would control cost.

## Week 25 (18 Jun to 24 Jun): HLD: AI systems 2: agentic workflows and governance → AI support agent

The second AI week. Design an agentic workflow with an orchestrator, keep it safe, and build a small AI feature yourself.

- **Fri** (1h, learn): Agentic workflows: fixed steps vs a free agent, an orchestrator that hands work to other agents, saved progress, retries
- **Sat** (1h, learn): AI governance and guardrails: checks before and after the model, prompt injection, private data, tool permissions, human approval, audit log
- **Sat** (1.5h, build): AI support agent for your week 23 helpdesk: requirements and diagram. An orchestrator sends each request to the right part: help articles, order lookup, refunds, or a person
- **Sun** (2.5h, build): Build, 2h then 30 min review: an 'ask my documents' API in your daily stack. Split a few files, find the closest parts, answer with the source, say 'I don't know' when nothing fits
- **Mon** (1h, build): AI support agent, one closer look: guardrails. Which actions need approval, limits on steps and cost, what the audit log records, and how it resumes when a step fails
- **Tue** (1h, build): AI support agent: compare with a good write-up, fix your diagram, write a one-page summary
- **Wed** (1h, build): Test your documents API: 10 questions with expected answers, plus one that tries to trick it. Score it, change one thing, score it again
- **Thu** (0.5h, revise): Explain the AI support agent aloud in simple words, without notes
- **Thu** (0.5h, revise): Catch-up: finish anything left from this week. Nothing left? Rest
- **Goal for the week:** Your documents API answers with a source, and you can draw an orchestrator workflow and explain the guardrails around it.

## Week 26 (25 Jun to 30 Jun): Mixed: Robust AI system, your work and final mocks (6 days)

Bring everything together in one robust AI system, explain a real system from your job, and test yourself once in each format.

- **Fri** (1h, build): Robust AI system, outline and diagram: an AI code review tool for GitHub pull requests, used by 1,000 companies. Webhooks in, a queue, very large changes, wrong comments, a provider outage, cost per company, private code kept apart, an audit log
- **Sat** (1.5h, build): One system from your job: diagram, the problem, three decisions, what you would change
- **Sat** (1h, revise): HLD mock, 45 min aloud: a key-value store like Redis. Use what you know about caching, sharding and replication
- **Sun** (2.5h, build): Machine coding, 2h then 30 min review: Calendar. Events, invites, clash check
- **Mon** (1h, revise): Take the weaker of the two mocks and redo only the part that went wrong
- **Tue** (1h, revise): One-page revision sheet: HLD topics and the nine main patterns, each with the design you used it in
- **Wed** (1h, revise): Tell your work system aloud in 10 minutes, then write a light routine for July onwards
- **Goal for the week:** You can explain how the AI code review tool keeps working when a part fails, present one system from your job, and you have finished one unseen HLD mock and one unseen coding round.
