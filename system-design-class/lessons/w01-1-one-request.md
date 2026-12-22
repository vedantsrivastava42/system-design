---
id: w01-1
title: What happens when you open a link
status: ready
---
You type `short.ly/abc` and a page appears in under a second. By the end of this class you can explain every stop on that trip. Almost every design you draw this year starts from this picture.

## The trip

```flow
title: Opening a page, one step at a time
nodes: Browser, DNS, Server, Database
Browser -> DNS: The browser knows a name, not an address. It asks DNS: "Where is short.ly?"
DNS -> Browser: DNS replies with an IP address, such as 203.0.113.10. The browser remembers it for a while.
Browser -> Server: The browser opens a connection and sends an HTTP request: `GET /abc`.
Server -> Database: The server runs your code. It asks the database for the row where the code is `abc`.
Database -> Server: The database finds the row and returns the long link.
Server -> Browser: The server sends an HTTP response. Here it's a redirect to the long link.
```

> [!key]
> Name to address (DNS), connect, request, look up data, respond. Say these five steps first in any design.

## The four parts

| Part | Its one job | If it fails |
| --- | --- | --- |
| Browser (client) | Sends requests and shows the result | One user is affected |
| DNS | Turns a name into an address | New visitors can't find you |
| Server | Runs your code and applies your rules | Requests fail, even if the data is safe |
| Database | Keeps data after a restart | The server is up but has nothing to show |

```quiz
Q: The site works for people who opened it a minute ago, but new visitors can't find it at all. What do you check first?
- The database
+ DNS
- The HTML of the page
Why: Recent visitors still have the address saved. New visitors must ask DNS, so a DNS problem reaches them first.
```

## HTTP: how they talk

HTTP is a simple question and answer. A request has a method, a path, headers and sometimes a body. A response has a status code, headers and usually a body.

```
GET /abc HTTP/1.1
Host: short.ly

HTTP/1.1 302 Found
Location: https://example.com/a-very-long-link
```

| Code | Meaning | Example |
| --- | --- | --- |
| 2xx | It worked | 200 OK, 201 Created |
| 3xx | Go somewhere else | 301 permanent, 302 temporary |
| 4xx | The caller made a mistake | 400 bad input, 404 not found |
| 5xx | The server failed | 500 error, 503 unavailable |

> [!key]
> HTTP is stateless: the server doesn't have to remember your last request. Whatever it needs, such as who you are, comes with each request, often in a cookie or a token.

```quiz
Q: A user sends a form with a missing email. Which code should the server return?
- 200, with an error message inside
+ 400
- 500
Why: The caller sent bad input, so it's a 4xx. A 5xx says your server broke, and a 200 hides the problem from other programs.
```

## TCP and UDP: how the data travels

HTTP sits on top of a lower layer that moves the data.

- **TCP** is like a phone call. It connects first, delivers everything in order, and sends lost pieces again.
- **UDP** is like posting leaflets. It just sends. It starts faster, but nothing is promised.

| Use | Choose | Why |
| --- | --- | --- |
| Web pages, APIs, payments | TCP | Every byte must arrive, in order |
| Live video calls, fast games | Usually UDP | A late piece is useless, so skip it |

> [!trap]
> "UDP is always faster, so use it for APIs." You would have to rebuild ordering and retries yourself. One extra fact: HTTP/3 does run on UDP, through a protocol called QUIC, which adds that reliability back.

```quiz
Q: In a video call, one small piece of audio gets lost. What is usually best?
- Stop the call until it's sent again
+ Skip it and keep going
- Restart the call
Why: Audio from two seconds ago doesn't help anyone. That's why calls usually prefer UDP.
```

## Try it

```try
Task: Without looking up, write what happens when you open Instagram and see your feed. Use at least six steps, and say where it could be slow.
Hint: Start with the name lookup. Photos usually don't come from the same place as the list of posts.
Answer: 1. The app asks DNS for the address. 2. It connects to a server. 3. It sends "get my feed" with your login token. 4. The server checks who you are. 5. It gets the list of posts from a cache or database. 6. It returns the list with links to photos. 7. The app downloads the photos from servers near you.
Likely slow parts are building the list and downloading photos. You'll learn caching in week 2 and CDNs in week 15.
```

## Remember these

```card
Q: What does DNS do?
A: It turns a name, like short.ly, into an IP address.
```

```card
Q: What does "HTTP is stateless" mean?
A: The server doesn't have to remember earlier requests. Each request carries what's needed, such as a token.
```

```card
Q: What is the difference between a 4xx and a 5xx code?
A: 4xx means the caller made a mistake. 5xx means the server failed.
```

```card
Q: When would you choose UDP over TCP?
A: When late data is useless, such as live calls or fast games.
```

```card
Q: What are the five steps when a page opens?
A: Find the address (DNS), connect, send the request, look up the data, send the response.
```
