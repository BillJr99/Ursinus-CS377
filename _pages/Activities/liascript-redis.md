<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-redis.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Redis: In-Memory Data Structures and Caching

A relational database keeps data safe and richly queryable, but every query pays for that power. Redis is a key-value store that keeps everything in memory, and it answers simple lookups in well under a millisecond.

**By the end of today you can:**

- Describe the Redis key-value data model and its core data structures: strings, hashes, lists, sets and sorted sets
- Apply caching patterns (cache-aside, expiration with TTL) with Redis next to a relational database
- Decide when an in-memory key-value store fits better than a relational database, and when it does not

<details><summary>Speaker notes</summary>

Many real workloads ask the same simple question thousands of times a second, such as "what is user 1001's profile?". That is the case Redis is built for. Think of it as a shared, network-accessible Python dictionary.

</details>

## The Redis Data Model

[Redis](https://redis.io/) (REmote DIctionary Server) is one of the key-value stores from the [NoSQL Data Models deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqldatamodels.md), with graph extensions used in the [Redis lab](https://www.billmongan.com/Ursinus-CS377/Labs/Redis). Every value is one of these structures, looked up by a single string key:

| Structure | Looks like (Python) | Example key | Example value | Typical use |
|---|---|---|---|---|
| String | `str` / `int` | `page:home:hits` | `"5821"` | counters, cached HTML/JSON |
| Hash | `dict` | `user:1001` | `{name: "Ada", role: "admin"}` | one record's fields |
| List | `list` (deque) | `queue:emails` | `[job3, job2, job1]` | queues, recent-items feeds |
| Set | `set` | `post:42:likers` | `{1001, 1002, 1017}` | uniqueness, membership tests |
| Sorted set | `dict` of member to score, kept ordered | `leaderboard` | `{ada: 980, alan: 870}` | rankings, priority queues |

**Discuss:** Redis has no tables, no columns, and no joins: just keys mapped to values. Colons in key names (like `user:1001`) are only a naming convention. How would you store the *employees and departments* data from our join activity in Redis? What operation replaces the join?

**Discuss:** Which Redis structure would you choose for each of the following, and why: a view counter for each page of a site; the set of students enrolled in a course; a game's top-10 high score list; a work queue of thumbnails to generate?

**Discuss:** Each structure supports operations that are atomic on the server (e.g., `INCR`, `SADD`, `ZINCRBY`). Why does it matter that `INCR` is a single atomic operation rather than a `GET` followed by a `SET` from your program?

<details><summary>Speaker notes</summary>

Have teams commit to a structure for each of the four cases before comparing. A different pick with a good reason is fine.

</details>

## Redis as a Data-Structure Server

A Redis value is not just a blob. Each structure has its own atomic server-side operations. Here is a quick tour with [redis-py](https://redis-py.readthedocs.io/en/stable/) (`pip install redis`):

```python
import redis
r = redis.Redis(host="localhost", port=6379, decode_responses=True)

# Strings: values and counters
r.set("page:home:hits", 0)
r.incr("page:home:hits")            # atomic increment -> 1

# Hashes: a record's fields under one key (like a small dict)
r.hset("user:1001", mapping={"name": "Ada", "role": "admin"})
r.hget("user:1001", "name")         # -> "Ada"

# Lists: push/pop from either end (queues and feeds)
r.lpush("queue:emails", "job1", "job2")
r.rpop("queue:emails")              # -> "job1"  (FIFO with LPUSH+RPOP)

# Sets: uniqueness for free
r.sadd("post:42:likers", 1001, 1002, 1001)
r.scard("post:42:likers")           # -> 2 (the duplicate was ignored)

# Sorted sets: members ordered by a numeric score
r.zincrby("leaderboard", 100, "ada")
r.zrevrange("leaderboard", 0, 9, withscores=True)   # top ten
```

The expected output of the annotated lines, run in order:

| Call | Result |
|------|--------|
| `r.incr("page:home:hits")` | `1` |
| `r.hget("user:1001", "name")` | `"Ada"` |
| `r.rpop("queue:emails")` | `"job1"` |
| `r.scard("post:42:likers")` | `2` |
| `r.zrevrange("leaderboard", 0, 9, withscores=True)` | `[("ada", 100.0)]` |

Notice what is missing: no schema, no types, no relationships. Structure lives in your key-naming conventions and in your program's discipline. That is both the flexibility and the danger of the key-value model.

**Do:** Run the tour against a Redis instance (see [Setting up Redis](https://dev.to/ramko9999/host-and-use-redis-for-free-51if)), and check each result against the table.

<details><summary>Speaker notes</summary>

Pay attention to the set. We added 1001 twice, and the count is 2.

</details>

## The Cache-Aside Pattern and TTL

The most common production use of Redis is as a cache in front of a slower system of record. The recipe is called **cache-aside**: try the cache; on a hit, return it; on a miss, query the database, fill the cache, and set a TTL.

```python
def get_user(user_id):
    key = "user:" + str(user_id)
    cached = r.hgetall(key)          # 1. try the cache
    if cached:
        return cached                # 2. hit: microseconds, no DB touched
    row = query_relational_db(user_id)   # 3. miss: ask the database
    r.hset(key, mapping=row)         # 4. fill the cache for next time
    r.expire(key, 300)               # 5. ...but only for 300 seconds (TTL)
    return row
```

```
             hit (fast path, ~0.1 ms)
  client ---> Redis ------------------------------.
                |  miss                            \
                v                                   v
          relational DB --(row)--> store in Redis --> client
             (system of record, ~10-100 ms)
```

Open the [Python Redis example](https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonRedisExample.zip&title=Python%20Redis%20Example) to try it.

**Discuss:** Trace two consecutive calls to `get_user(1001)`: which steps run on the first call, and which on the second? Where did the second call's answer come from?

**Discuss:** Step 5 sets a **time-to-live (TTL)**: Redis deletes the key automatically after 300 seconds. What could go wrong if we cached forever (no TTL) and someone updated the user's name in the relational database? This is the classic **stale cache** problem.

**Discuss:** Suppose the user is updated *through our own application*. Besides waiting for the TTL to expire, what could the update code do to the cache to keep readers consistent? (Hint: `DEL user:1001`. This is called **cache invalidation**.)

**Discuss:** Redis keeps data in memory, so a crash can lose recent writes (unless persistence is configured). Why is that an acceptable risk for a *cache*, but not for the *system of record*?

<details><summary>Speaker notes</summary>

Walk the five numbered steps with a finger. Say which system answers at each step.

</details>

## Expiration (TTL) in Practice

```python
r.set("weather:collegeville", '{"tempF": 71}', ex=600)  # expire in 10 minutes
r.ttl("weather:collegeville")   # -> 600 (seconds remaining)
# ...ten minutes later...
r.get("weather:collegeville")   # -> None: Redis deleted it for us
```

The TTL is your freshness dial. Shorter TTLs mean fresher data but more database traffic. Longer TTLs mean faster responses but staler reads. When your own application performs the update, it can invalidate (`r.delete("user:1001")`) or overwrite the cached entry as part of the write path.

**Do:** Pick a TTL for each of these and say why: a weather forecast, a user's profile, a stock price.

<details><summary>Speaker notes</summary>

The saying is that cache invalidation is one of the two hard problems in computer science. Always ask who deletes the key when the truth changes.

</details>

## When Redis, and When a Relational Database?

**Discuss:** For each of these, would you reach for Redis, a relational database, or both: session data, grades, a shopping cart, an order history?

<details><summary>Check your thinking</summary>

| Question to ask | Points to Redis | Points to relational |
|-----------------|-----------------|----------------------|
| Is losing recent writes tolerable? | Yes (cache, session data, counters) | No (orders, grades, money) |
| Access pattern? | Lookup by known key | Ad-hoc queries, joins, aggregation |
| Consistency needs? | Eventual freshness is fine | Transactions and constraints required |
| Data size vs. memory? | Hot subset fits in RAM | Full dataset, disk-sized |
| Latency budget? | Sub-millisecond | Milliseconds acceptable |

It is rarely either/or. The standard architecture keeps the relational database as the durable system of record and uses Redis for the hot, simple, high-frequency reads. The price is managing staleness.

Common pitfalls:

- **Treating the cache as the source of truth.** If a key might have been evicted, expired, or lost in a restart, your code must be able to rebuild it from the database.
- **Caching without a TTL.** A key with no expiration and no invalidation path serves stale data forever.
- **Unbounded keys.** A list or set that only ever grows (e.g., `LPUSH` with no trim) eventually exhausts memory. Pair feeds with `LTRIM` and let TTLs reap idle keys.
- **Storing secrets in code.** A hosted Redis instance has a hostname, port, and password. Keep them in a `.env` file, not in your source (see [Keeping Credentials Out of Your Code with dotenv](https://www.billmongan.com/Ursinus-CS377/Activities/SQL#keeping-credentials-out-of-your-code-with-dotenv)).

</details>

## Further Reading

- [Redis Data Types Documentation](https://redis.io/docs/latest/develop/data-types/)
- [redis-py Client Library](https://redis-py.readthedocs.io/en/stable/)
- [Setting up Redis](https://dev.to/ramko9999/host-and-use-redis-for-free-51if)
