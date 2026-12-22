# System design short notes

Snapshot from 22 December 2026. The live Claude Doc is the main copy.

## How to use this doc

These are the short notes for the 26-week system design plan (1 Jan to 30 Jun 2027). Read the week’s topic notes before you start its design, and come back here in the catch-up weeks (9 and 18).

- **Templates**: the same steps for every HLD and every LLD question. Learn these two first.
- **Signals**: words in a question and the idea they point to. Skim them weekly.
- **Topic notes and designs**: the idea, when to use it, the trap. Add your own one-liners as you go.
- **Mistakes log**: one row per thing you missed in a design or coding round. Redo it a week later.
- Keep every note to one line. If it takes a paragraph, you don’t understand it yet.

## HLD: how to approach any design

Follow the same order every time, and say each step aloud. The times add up to a 45-minute round.

| Step | What you do | Minutes |
| --- | --- | --- |
| 1. Requirements | 3 or 4 things it must do; then scale, speed, and whether old data is acceptable | 5 |
| 2. Rough numbers | Requests per second and storage, in round numbers | 4 |
| 3. APIs | The 3 or 4 main endpoints, with input and output | 5 |
| 4. Data | Main tables, the key you look up by, which database and why | 6 |
| 5. Diagram | The simplest version that works, then walk one request through it | 10 |
| 6. Closer look | The one or two hardest parts of this system | 12 |
| 7. Wrap-up | What breaks first, what you would monitor, one trade-off you made | 3 |

### The usual parts

```
Client -> CDN (images, video, static files)
Client -> Load balancer -> App servers
App servers -> Cache (Redis)
App servers -> Database -> Read replicas
App servers -> Object storage
App servers -> Queue -> Workers
```

Most designs are this picture with one part made bigger: the queue for notifications, the CDN for YouTube, the cache for a feed.

### Numbers worth remembering

- One day is about 100,000 seconds, so 1 million requests a day is about 12 per second. Peak is often 2 to 5 times the average.
- Storage = items per day × size × days kept. 1 million items of 1 KB is about 1 GB.
- Memory is far faster than disk, and both are far faster than a call to another continent (100 ms or more).
- 7 characters of base62 give about 3.5 trillion short IDs.

### HLD traps

- Don’t start with Kafka and sharding. Start simple, then add a part only when you can name the problem it fixes.
- Every choice needs a reason: “I picked X because Y, and the cost is Z.”
- Always say what happens when a part fails.

## HLD signals

When a question says this, think of that idea first.

| The question says | Think |
| --- | --- |
| Many more reads than writes | Cache, then read replicas |
| One server can’t handle the traffic | Load balancer + stateless servers |
| Slow work the user needn’t wait for (email, video) | Queue + workers |
| Many systems react to one event | Pub/sub (Kafka) |
| Data no longer fits one database | Sharding; choose the key carefully |
| Money, bookings, stock | SQL transactions, strong consistency |
| Two people want the same seat or item | Lock, version check, or a hold that expires |
| Everyone arrives at the same minute | Waiting room, queue, atomic counter |
| A request may be sent twice | Idempotency key |
| One action across several services | Saga (an undo for each step) + outbox |
| Messages both ways, instantly | WebSocket |
| Live updates from server to user only | Server-sent events (SSE) |
| Images, video, large files | Object storage + CDN, upload links |
| Show posts from people I follow | Fan-out on write, on read, or both |
| Search inside text | Inverted index (Elasticsearch) |
| Suggestions while typing | Prefixes prepared ahead of time + cache |
| Find what is near me | Geohash |
| “Have we seen this before?” at huge scale | Bloom filter |
| Top players, live ranking | Redis sorted set |
| Limit how often someone calls | Token bucket in Redis |
| Many companies in one app | tenant_id on every table and query |
| Answer questions from our documents | RAG |

## HLD topic notes

### Basics and scaling (weeks 1 and 2)

- One request: browser → DNS → load balancer → server → cache or database → back.
- TCP makes sure data arrives, in order. UDP doesn’t, but it’s faster, so it suits live calls.
- A bigger server is simple but has a limit. More servers need a load balancer, and no user data kept on any one server.
- Trap: a single load balancer or database can still take the whole system down.

### Caching and Redis (week 2)

- Cache-aside: look in the cache; on a miss, read the database and save the result with an expiry time.
- When data changes, update the database, then delete the cached copy.
- Trap: a popular key expires and thousands of requests hit the database together. Let one request refill it.

### Databases (week 5)

- Start with SQL. Choose NoSQL for very high writes, a simple lookup by key, or data with no fixed shape.
- An index makes reads fast, but every write must update it too. Index what you filter and sort by.
- Replication: writes go to the leader, reads can go to copies. A copy can be slightly behind, so read your own fresh write from the leader.
- Bloom filter: “definitely not there” or “maybe there”. About 10 bits per item gives 1% false alarms. A “maybe” still needs a database check.

### Building a REST API (week 5)

- Order of work: endpoints → table and index → create and read working → input checks → errors → tests.
- Name things, not actions: `POST /links`, `GET /links/{code}`. The method says what you’re doing.
- Status codes: 200 fine, 201 created, 400 bad input, 401 not logged in, 403 not allowed, 404 not found, 409 conflict, 429 too many requests, 500 our fault.
- Layers: the controller handles the request, the service has the logic, the repository talks to the database.
- Pagination: page numbers are simple. For long or fast-changing lists, ask for “items after this ID”.
- Trap: checking that a code is free and then inserting it can still clash. Let a unique index decide, and return 409.

### Queues and failures (week 6)

- Kafka keeps order only inside one partition. Use the user or order ID as the key when order matters.
- Most queues can deliver a message twice, so the worker must be safe to repeat: store the message ID and skip repeats.
- Retry with a growing, slightly random wait. After a few tries, move the message to a dead letter queue.
- Circuit breaker: stop calling a service that keeps failing, and try again after a pause.

### Real-time (week 10)

- Polling is the simplest, SSE goes one way, WebSocket goes both ways.
- With many connection servers, keep a map of user → server, and pass messages between servers with pub/sub.

### Sharding, feeds and search (week 11)

- A good shard key spreads load evenly and keeps data you read together in one place.
- Consistent hashing: adding a server moves only a small part of the data.
- Fan-out on write: fast reads, costly for celebrities. On read: cheap posts, slow feeds. Mix them: write for most users, read for celebrities.
- Inverted index: a map from each word to the documents that contain it.

### Consistency and locking (week 14)

- CAP: when servers can’t reach each other, either refuse some requests (bank balance) or allow old data (like count).
- Row lock: safe, but others wait. Version check: no waiting, but retry on a conflict. Redis lock: needs an expiry.
- Trap: for bookings, let the database have the final say, even when you use a Redis lock.

### Files and video (week 15)

- The file goes to object storage; its name, owner and link go in the database.
- Let the browser upload straight to storage with a temporary link, so your servers don’t carry the file.
- Video is converted to several qualities and cut into short pieces. The player picks the quality for the network.

### Location and services (week 19)

- Geohash turns a location into a short text. Nearby places usually share a prefix, but also check the neighbouring cells.
- Start with one app. Split out a service when a part needs its own team, scale or release cycle.

### Payments (week 20)

- Idempotency key: the client sends the same key on a retry, and the server returns the first result.
- Saga: each step has an undo. If payment fails, release the stock and cancel the order.
- Outbox: save the data and the event in one transaction, then publish the event from that table.
- Ledger: add rows, never edit them. Compare with the provider’s records daily.

### Startup systems (week 23)

- Authentication is who you are; authorisation is what you may do. Hash passwords with bcrypt or Argon2.
- A JWT needs no session lookup but is hard to cancel, so keep its life short and use a refresh token.
- Logs say what happened, metrics say how much, traces say where the time went.

### AI systems (weeks 24 and 25)

- A model reads and writes tokens, and you pay for both. Stream the reply so the user isn’t left waiting.
- RAG: split documents into chunks, store an embedding of each, find the closest chunks, and send them with the question.
- Trap: filter by the user’s permissions when you search, not after the model has answered.

- Tool calling: the model only asks for a function by name. Your code checks the request, runs it, and sends the result back.
- Agent: the same thing in a loop until the task is done. Always set a limit on steps and cost.
- Quality: keep a set of test questions with expected answers, and run it after every prompt or model change.
- Made-up answers: answer only from the documents found, show the source, and allow “I don’t know”.
- Prompt injection: text in a document or message can try to give the model orders. Treat it as data, give tools only the rights they need, and ask a person before risky actions.
- Cost and speed: use a smaller model for easy work, cache repeated answers, and run slow work in the background.
- Provider down: retry, then switch to a second model, then show a clear message.

### Agentic workflows (week 25)

- Fixed workflow: your code decides the steps, and the model does the work inside each one. Easier to test, so start here.
- Agent: the model decides the next step. Use it only when you can’t list the steps in advance.
- Orchestrator: one part splits the task, hands pieces to workers, and joins the results.
- Router: a simpler version that sends each request to the one right worker.
- Save progress after every step, so a crash resumes from there and doesn’t start again.
- Steps can repeat after a retry, so give actions such as refunds an idempotency key.
- Trap: more agents means more cost, more delay and harder debugging. Use one until it clearly isn’t enough.

### AI governance and guardrails (week 25)

Governance is the rules for using AI safely. Guardrails are the checks in the system that enforce them.

| Where | Guardrail |
| --- | --- |
| Before the model | Check who is asking, remove private data, block harmful requests, limit usage |
| Around tools | Only the tools it needs, with that user’s rights; a person approves risky actions |
| After the model | Check the format, facts and sources; hide private data; fall back to “I don’t know” |
| Always | Audit log of who asked, which model and prompt version, tools used, and who approved |

- Enforce permissions in your code. An instruction in the prompt is a request, not a lock.
- Know where data goes: which provider sees it, how long it’s kept, and whether it’s used for training.
- Have an off switch for each AI feature, and test again before changing a model or prompt.

## HLD designs

Each design has one hard part. If you remember that, you can rebuild the rest.

### The 12 full designs

| Week | Design | The hard part | Key idea |
| --- | --- | --- | --- |
| 1 | URL shortener | A short, unique ID | Counter turned into base62; cache the popular links |
| 2 | Rate limiter | One count shared by many servers | Token bucket in Redis, updated in one atomic step |
| 6 | Notification system | Slow or failing providers | A queue per channel, retries, dead letter queue, skip repeats |
| 10 | WhatsApp chat | Reaching a user on another server, or offline | Map of user → server; store first, deliver later |
| 11 | Instagram feed | Celebrities with millions of followers | Fan-out on write for most, on read for celebrities |
| 14 | BookMyShow | Two people, one seat | A hold that expires; the database confirms the booking |
| 15 | YouTube | Converting and delivering video | Background conversion jobs, short pieces, CDN |
| 19 | Uber | Finding a near, free driver | Live locations in memory by geohash; reserve one driver per offer |
| 20 | Payment system | Never charge twice | Idempotency key, payment states, ledger, daily check |
| 23 | Multi-tenant SaaS | Keeping companies’ data apart | tenant_id in every query, roles, limits per company |
| 24 | LLM chat app | Slow, costly, sometimes down | Stream replies, limit usage per user, have a fallback model |
| 25 | AI support agent | Letting a model act safely | An orchestrator, few tools with limited rights, a step limit, a person approves risky actions |

### The 11 one-hour outlines

| Week | Outline | Close to | What is new |
| --- | --- | --- | --- |
| 5 | Pastebin | URL shortener | Large text goes in object storage, its details in the database; clean up expired ones later |
| 6 | Webhook delivery | Notifications | Customers’ servers fail; sign, retry, pause dead ones |
| 10 | Live comments | Chat | One stream, huge audience; drop some comments when flooded |
| 11 | Typeahead | Search | Prepare the top results for each prefix ahead of time |
| 14 | Flash sale | BookMyShow | Waiting room and an atomic stock count |
| 15 | Google Drive | YouTube upload | Syncing devices, versions, sharing rights |
| 19 | Swiggy | Uber | Restaurants, menus and order states |
| 20 | E-commerce (Amazon) | Payments | Cached product pages, cart, stock; checkout is a saga across order, stock and payment |
| 23 | Background jobs | Queues | A worker holds a job for a set time; if it dies, the job returns |
| 24 | Q&A over documents | LLM chat | RAG with permissions and sources |
| 26 | AI code review tool | Webhooks, queues, AI support agent | Split large changes, drop low-confidence comments, skip repeat events, limit cost per company |

### If you’re asked to design a building block

These are usually parts of a design, but some interviewers ask for one on its own. Know the main parts and the hard bit.

| Building block | Main parts | The hard part |
| --- | --- | --- |
| Load balancer | List of servers, health checks, a rule for picking one (round robin, least connections) | It can fail too, so keep a second one ready |
| Key-value store | Hash map in memory, a log on disk, copies, consistent hashing | What to give up when copies can’t talk: fresh data or staying up |
| Message queue (Kafka) | Topics split into partitions, messages added to a log, consumers track their position | Order inside a partition, and copies so nothing is lost |
| API gateway | Routing, login check, rate limits, logging | Keep it thin; business logic stays in the services |
| CDN | Servers near users, a cache with expiry, your main storage behind it | Removing old files; put a version in the file name |
| Search engine | Collect pages, build an inverted index, split it, rank results | Keeping the index fresh, and ranking well |
| Sharding strategy | Shard key, hash or range, a way to find the right shard | Hot spots, and moving data when you add shards |

## LLD: how to approach any design

Use the same steps and the same folders for every question. The times are for a 2-hour machine coding round.

| Step | What you do | Minutes |
| --- | --- | --- |
| 1. Clarify | What is in and out; write 5 or 6 requirements | 10 |
| 2. Find the classes | Nouns become classes, verbs become methods | 10 |
| 3. Relationships | Who owns whom, and what is an interface | 10 |
| 4. What may change | Put changing rules behind an interface | 5 |
| 5. Main flow | One full path running from Main | 45 |
| 6. The rest | Bad input, edge cases, two users at once | 20 |
| 7. Demo | Run it, explain your choices, say what comes next | 20 |

### Code structure

```
models/         data classes and enums
repositories/   storage, in memory
services/       the main logic
strategies/     rules that can change
Main.java       the demo
```

### The shape to remember

```java
interface FeeStrategy { int fee(long hours); }

class HourlyFee implements FeeStrategy {
    public int fee(long hours) { return (int) Math.max(1, hours) * 20; }
}

class ParkingService {
    private final TicketRepository tickets;   // passed in, so easy to test
    private final FeeStrategy feeStrategy;    // a new rule = a new class

    ParkingService(TicketRepository tickets, FeeStrategy feeStrategy) {
        this.tickets = tickets;
        this.feeStrategy = feeStrategy;
    }
}
```

### How to explain a choice

- “I put fees behind an interface because the rules may change, so a new rule is just a new class.”
- “The service gets its storage through the constructor, so I can swap or test it easily.”

### LLD traps

- Coding before you have agreed the requirements.
- One huge class that does everything.
- Adding patterns nobody needs. A small version that runs beats a big one that doesn’t.

## LLD signals and pattern notes

### Pattern signals

| The question says | Think | Used in |
| --- | --- | --- |
| The rule or algorithm may change | Strategy | Parking fees, Splitwise splits |
| Create the right object from a type | Factory | Vehicles, players |
| Exactly one shared object | Singleton | Logger |
| Many optional fields when creating | Builder | Ticket, order |
| Add extras on top, in any mix | Decorator | Coffee pricing |
| Allowed actions depend on the current stage | State | ATM, Vending Machine, lift |
| Try handlers one after another | Chain of Responsibility | ATM notes |
| Tell many others when something changes | Observer | Low-stock alerts |
| Undo, redo, or queue up actions | Command | Text editor |
| Restore an earlier version | Memento | Editor snapshots |
| A tree where part and whole act the same | Composite | Files and folders |
| Make an outside library fit your interface | Adapter | Razorpay, Stripe |
| One simple entry to many classes | Facade | Checkout |
| Same interface, with caching or access checks added | Proxy | Cache before a slow service |
| Fixed steps, some of them replaceable | Template Method | A chess turn |

### Easy to mix up

- **Strategy or State**: with Strategy, the caller picks the behaviour. With State, the object changes its own behaviour as it moves along.
- **Adapter, Proxy or Decorator**: Adapter changes the interface. Proxy keeps it and controls access. Decorator keeps it and adds behaviour.
- **Strategy or Template Method**: Strategy swaps the whole algorithm using an object. Template Method changes some steps using a subclass.

### Just recognise the name

Abstract Factory, Iterator, Mediator, Prototype, Flyweight, Bridge, Visitor, Interpreter.

### SOLID in one line each

- **S**: one class, one reason to change.
- **O**: add new behaviour with a new class, not by editing old ones.
- **L**: a child class must work anywhere its parent does.
- **I**: several small interfaces beat one big one.
- **D**: depend on interfaces, not on concrete classes.

### Concurrency

- Race condition: two threads read, then both write, and one update is lost.
- Do the check and the update inside the same lock. Checking first and locking later is the usual bug.
- `ConcurrentHashMap` for shared maps, `BlockingQueue` between producers and consumers, `ExecutorService` instead of creating threads yourself.
- Deadlock: two threads each hold a lock the other needs. Always take locks in the same order.

### HashMap internals

- `hashCode` picks the bucket; `equals` finds the right key inside it. If you override one, override both.
- Collision: two keys land in the same bucket, so they’re kept in a small list there. Java turns a long list into a tree.
- It starts with 16 buckets and doubles when it’s 75% full, and the entries are spread out again.
- Get and put are O(1) on average. Trap: changing a key after you put it in means you can’t find it again.

## LLD designs

For each one, remember the main classes and the case that usually breaks.

### The 10 full designs

| Week | Design | Main classes | Patterns | Test this |
| --- | --- | --- | --- | --- |
| 3 | Library Management | Book, BookCopy, Member, Loan | None needed | Copy already borrowed, limit reached |
| 4 | Tic Tac Toe | Board, Player, Game, WinRule | Strategy, Factory | Diagonal win, draw, invalid move |
| 7 | Parking Lot | Lot, Floor, Spot, Vehicle, Ticket | Strategy, Factory | Lot full, wrong spot type |
| 8 | ATM | ATM, Card, Account, CashDispenser, State | State, Chain of Responsibility | Wrong PIN, not enough balance or cash |
| 12 | Logging System | Logger, LogMessage, Output | Singleton, Strategy | Ten threads, no lost lines |
| 13 | BookMyShow | Show, Seat, SeatHold, Booking | Observer | Two threads, one seat |
| 16 | Splitwise | User, Group, Expense, Split | Strategy | Rounding, percent not 100 |
| 17 | LRU cache | Node, LRUCache | Proxy | Eviction order, updating a key |
| 21 | Elevator | Lift, Request, Controller | State, Strategy | Requests above and below |
| 22 | Inventory Management | Product, Warehouse, Stock, Reservation | Strategy, Observer | Two orders for the last item |

### Small builds and timed rounds

| Week | Practice | Remember |
| --- | --- | --- |
| 7 | Coffee pricing | Each add-on wraps the drink and adds its price |
| 8 | Vending Machine (on paper) | Draw the states and arrows before any class |
| 9 | Snake Game (2h) | The body is a queue: add a new head, remove the tail unless it ate |
| 9 | Stack Overflow (aloud) | Questions and answers are both posts that can be voted on |
| 16 | File system | A folder’s size is the sum of its children |
| 17 | Rate limiter | Work out the refill from the time passed; no timer needed |
| 18 | Cab booking (2h) | Mark the driver busy in the same lock as the check |
| 18 | Message queue | Keep the messages; each consumer remembers its own position |
| 21 | Chess (sketch) | Each piece class knows its own moves; one turn is fixed steps |
| 21 | Text editor | A new edit clears the redo stack |
| 22 | LLM client | One interface, an Adapter per provider, switch when one fails |
| 25 | Ask my documents API (2h) | Split, find the closest parts, answer with the source, allow “I don’t know” |
| 26 | Calendar (2h) | Two events clash if each starts before the other ends |

## Mistakes log

One row per thing you missed, forgot or couldn’t explain. Redo it from a blank page a week later, and mark it Solid only when you can explain it without notes.

| Date | Design or topic | Type | What I missed | Redo by | Status |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
