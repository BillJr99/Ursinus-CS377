<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqlindexing.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Indexing a Denormalized NoSQL Datastore

A denormalized store duplicates data on purpose so that reads need no joins. That makes queries simple, but without an index each query still scans every document.

**By the end of today you can:**

- Create an index in MongoDB
- Measure how an index changes query time
- Choose which fields to index for the queries you intend to run

<details><summary>Speaker notes</summary>

You saw indexes in the relational part of the course. Today is the same idea in a document store.

</details>

## Creating an Index

An index on a field lets the database jump to matching documents. You can have more than one index, depending on the values you intend to query together.

```python
# TODO: obtain the collection as usual
# ... in a variable called collection

collection.ensureIndex({"airport": 1})

# you can have more than one index
# ... depending on the values you intend to query together!
collection.ensureIndex({"student": 1, "grade": -1})
```

**Discuss:** Look up which sort order is specified by `1` and which by `-1`.

**Do:** Insert many records with a loop into a MongoDB database, and query it with and without an index. What speedup do you observe for varying numbers of `N` documents in your collection? You can use the `.explain()` method on the cursor returned by your call to `find()` to obtain information about the time required to execute the query, as well as whether an index (`BtreeCursor`) was used or not (`BasicCursor`).

<details><summary>Speaker notes</summary>

Try a few sizes of N so you can see where the index starts to matter. Record the numbers as you go.

</details>

## Index Types

- **B-tree:** efficient for exact matches, range queries and sorting. It works for primary and secondary lookups.
- **Hash:** fast for exact matches, but it cannot answer range queries or sort.
- **Bitmap:** suits fields with few distinct values, and supports filtering and aggregation.

## Strategies for Denormalized Data

- **Composite index:** one index over several fields, for queries that filter on them together.
- **Covering index:** holds every field the query needs, so the database never reads the documents.
- **Partial index:** indexes only a subset of the documents, which keeps the index small.

**Discuss:** For the collection you just built, which of the three would you add first, and why?

**Do:** Write the index you would create for a query that filters on `course` and sorts by `grade` from highest to lowest.

<details><summary>Speaker notes</summary>

Order matters in a composite index. Compare the version from the first slide with the ones your teams wrote.

</details>

## Indexes in Python

In PyMongo, `create_index` takes a field or a list of fields:

```python
import pymongo

# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017")

# Get reference to database and collection
db = client["mydatabase"]
collection = db["mycollection"]

# Create index on "name" attribute
collection.create_index("name")

# Create compound index on "name" and "age" attributes
collection.create_index([("name", pymongo.ASCENDING), ("age", pymongo.ASCENDING)])
```

Cassandra uses `CREATE INDEX`:

```python
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement

# Connect to Cassandra
cluster = Cluster(['127.0.0.1'])
session = cluster.connect()

# Create index on "name" attribute
create_index_query = "CREATE INDEX ON mykeyspace.mytable (name)"
session.execute(create_index_query)

# Create compound index on "name" and "age" attributes
create_compound_index_query = "CREATE INDEX ON mykeyspace.mytable (name, age)"
session.execute(create_compound_index_query)
```

## Further Reading

- [Global Secondary Indices in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html)
- [Database Consistency](https://shopify.engineering/read-consistency-database-replicas)
