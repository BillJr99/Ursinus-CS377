<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqldatamodels.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# NoSQL Data Models

Relational tables are one way to organize data. NoSQL stores trade the fixed schema for other shapes, and each shape fits a different kind of problem.

**By the end of today you can:**

- Name the four NoSQL data models: key-value, document, columnar and graph
- Describe what each model stores and how you look data up in it
- Match a kind of application to the model that suits it

<details><summary>Speaker notes</summary>

We saw tables and joins for weeks. Today we ask what else a database could look like. Keep the SQL model in mind as the thing to compare against on every slide.

</details>

## Key-Value

Data is a collection of key-value pairs. The key is unique, and you use it to get the value back. Reads and writes are fast and simple, so this model suits caching, session management and user profiles.

[Redis](https://redis.io) is a popular open-source, in-memory key-value store, and it can be hosted for free (see [Setting up Redis](https://dev.to/ramko9999/host-and-use-redis-for-free-51if)).

```python
import redis

# Connect to Redis
r = redis.Redis(host='localhost', port=6379, db=0)

# Set a key-value pair
r.set('myKey', 'myValue')

# Get the value associated with a key
value = r.get('myKey')
print(value)  # Output: b'myValue'

# Delete a key-value pair
r.delete('myKey')
```

![Key-value model](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/KeyValue.PNG)

Image: Clescop, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:KeyValue.PNG).

**Text version:** every entry is one pair; the key names the value, and asking for the key returns the value.

**Discuss:** How does this model relate to a normalized relational database?

**Discuss:** How is this model similar to a document model? How is it different?

**Discuss:** What types of applications are best suited to this model?

**Do:** Write the key and value you would store for one student's session in a web app.

<details><summary>Speaker notes</summary>

Have teams compare their keys. A good key says what kind of thing it names.

</details>

## Document

Data is stored as self-contained documents, usually JSON or BSON (Binary JSON). Each document can have its own structure. Documents are grouped into collections, which play the role tables played before. Content management, user profiles and real-time analytics are common uses.

[MongoDB](https://www.mongodb.com) is a prominent document database. It has rich queries, scales out with automatic sharding and has a friendly API. This example inserts and queries documents with PyMongo:

```python
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')

# Get the database and collection
db = client['mydb']
collection = db['mycollection']

# Insert a document
doc1 = {"name": "John", "age": 25}
result = collection.insert_one(doc1)

# Find documents matching a query
query = {"age": {"$gt": 20}}
docs = collection.find(query)
for doc in docs:
    print(doc)
```

![Document model](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Database-document.png)

Image: JuliaL0313, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Database-document.png).

**Text version:** each document carries its own fields, so two documents in the same collection do not have to match.

**Discuss:** What does this model remind you of, that you have seen before?

**Discuss:** What types of applications are best suited to this model?

**Do:** Write a second document for the same collection that has a field the first one lacks.

<details><summary>Speaker notes</summary>

Point at the query document with `$gt` and ask what it would be in SQL.

</details>

## Columnar

A columnar store keeps data by column instead of by row. That makes it efficient for analytics, where a query touches a few columns across a huge number of rows.

[Apache Cassandra](https://cassandra.apache.org) is a popular columnar database. This example creates a table and inserts a row:

```python
from cassandra.cluster import Cluster

# Connect to Cassandra
cluster = Cluster(['127.0.0.1'])
session = cluster.connect()

# Create a keyspace and table
session.execute("CREATE KEYSPACE mykeyspace WITH REPLICATION = {'class' : 'SimpleStrategy', 'replication_factor' : 1}")
session.execute("CREATE TABLE mytable (id UUID PRIMARY KEY, name TEXT)")

# Insert data
session.execute("INSERT INTO mykeyspace.mytable (id, name) VALUES (uuid(), 'John')")
```

![Columnar model](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Oracle_Table_in_a_Tablespace.jpg)

Image: Scifipete, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Oracle_Table_in_a_Tablespace.jpg).

**Text version:** the rows are stored by column, so a query reads only the columns it names.

**Discuss:** What does this model remind you of, that you have seen before?

**Discuss:** What types of applications are best suited to this model?

**Do:** Name two columns you would read together in a report over millions of rows.

<details><summary>Speaker notes</summary>

Ask which of the SQL queries from earlier in the term only needed a couple of columns.

</details>

## Graph

A graph database stores nodes and the relationships (edges) between them. It fits data where the connections matter most, such as social networks, recommendations and fraud detection, and it can traverse those connections efficiently.

[Neo4j](https://neo4j.com) is a widely used graph database built on the property graph model, where nodes, relationships and properties can all be represented. This example creates two nodes and a relationship, then queries it:

```python
from neo4j import GraphDatabase

# Connect to Neo4j
driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))

# Create a session
with driver.session() as session:
    # Create nodes
    session.run("CREATE (p:Person {name: 'John'}), (c:City {name: 'London'})")

    # Create a relationship
    session.run("MATCH (p:Person), (c:City) WHERE p.name = 'John' AND c.name = 'London' CREATE (p)-[:LIVES_IN]->(c)")

    # Query relationships
    result = session.run("MATCH (p:Person)-[:LIVES_IN]->(c:City) RETURN p, c")
    for record in result:
        print(record)
```

![Property graph model](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/GraphDatabase_PropertyGraph.png)

Image: Ahzf (transferred by Obersachse), CC0, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:GraphDatabase_PropertyGraph.png).

![RDF graph](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Rdf-graph3.png)

Image: [Rdf-graph3.png](https://commons.wikimedia.org/wiki/File:Rdf-graph3.png#/media/File:Rdf-graph3.png), public domain, via Wikimedia Commons ([link](https://commons.wikimedia.org/w/index.php?curid=17096)).

**Text version:** nodes are the entities, edges are the relationships between them, and properties sit on both.

**Discuss:** What types of applications are best suited to this model?

**Do:** Using [redis](https://www.redislabs.com), set up a graph database of the groups in class, and print out each group. Here is the [Redis for Python API documentation](https://github.com/RedisGraph/redisgraph-py) for reference. You can start from the [Python Redis example](https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonRedisExample.zip&title=Python%20Redis%20Example).

<details><summary>Speaker notes</summary>

Each group is a node, and so is each member. Decide as a team what the edges are before you write any code.

</details>

## Further Reading

- [Types of NoSQL Databases](https://www.mongodb.com/scale/types-of-nosql-databases)
- [Setting up Redis](https://dev.to/ramko9999/host-and-use-redis-for-free-51if)
