<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqlmongodb.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# NoSQL and MongoDB

NoSQL means "not only SQL". Instead of tables with a fixed schema, a document store keeps flexible records, and that changes how we model and query data.

**By the end of today you can:**

- Explain the difference between a relational table and a NoSQL collection
- Use MongoDB to store unstructured records

<details><summary>Speaker notes</summary>

Today is hands-on. Get your cluster working in the first ten minutes, because everything else builds on it.

</details>

## Collections and Documents

![MongoDB collections](https://www.mongodb.com/docs/docs_static_manual/_next/static/images/manual/manual/images/crud-annotated-collection.bakedsvg.svg)

Image: MongoDB collections, from mongodb.com.

**Do:** Create a Cluster at [MongoDB.com](http://mongodb.com), and a user to access it. Allow network access, and click the `Connect` button to obtain a database connection string. The example code comments contain instructions on how to pass the database parameters (like the password) as environment variables, so that you do not have to embed them in your program code. Run the [Python MongoDB example](https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonMongoDBExample.zip&title=Python%20MongoDB%20Example) against your collection.

**Discuss:** What is the format of the data being stored in a NoSQL collection?

**Discuss:** How might a **collection** compare to a table, and what is a **document** in this model?

**Discuss:** In the code example, what is the collection and what is the document?

**Discuss:** Which **field** do you think is indexed in the collection?

<details><summary>Speaker notes</summary>

Read the example code line by line as a team before you change anything. Name each object as you meet it.

</details>

## Schemas and Normalization

**Do:** Try inserting an additional document in the code example above, but with a different set of fields. Does it work? Based on this, do NoSQL collections have schemas?

**Discuss:** Are collections typically normalized? How can you tell?

**Discuss:** What are the implications of denormalized, unstructured data stores?

**Discuss:** Do you think you could lookup relational data in a NoSQL collection? Why or why not?

**Discuss:** How might a NoSQL collection make things easier when dealing with a web service that communicates JSON between the browser and the server?

<details><summary>Speaker notes</summary>

Come back to your own answers on the next slide and check them against the list there.

</details>

## Characteristics of NoSQL Databases

<details><summary>Check your answers</summary>

1. **Flexible and dynamic schema:** data is stored without a predefined schema, so the structure can evolve and the design can change quickly.
2. **Scalability:** they scale horizontally, by adding servers to a distributed system, which suits big data.
3. **High availability:** built-in replication and fault tolerance keep data available through hardware failures.
4. **Performance:** in-memory caching, parallel processing and optimized storage formats speed up reads and writes.
5. **Many kinds of data:** unstructured data such as documents, semi-structured data such as JSON, and structured data.

</details>

## Types of NoSQL Databases

- **Key-value stores** keep key-value pairs with simple, fast lookups by key.
- **Document databases** keep semi-structured or unstructured documents, usually JSON or XML, with nested structures and dynamic updates.
- **Column-family stores** keep data in columns rather than rows, flexibly and at scale.
- **Graph databases** keep highly connected data as nodes and edges, so relationships are easy to traverse.

The [NoSQL Data Models deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqldatamodels.md) compares them in more detail.

## Examples in Python

**Key-value: Redis** provides fast, in-memory storage with persistence and structures like lists, sets and sorted sets.

```python
import redis

# Connect to Redis server
r = redis.Redis(host='localhost', port=6379, db=0)

# Set a key-value pair
r.set('my_key', 'my_value')

# Get the value for a key
value = r.get('my_key')
print(value)
```

**Document: MongoDB** stores BSON (Binary JSON) and supports rich queries and flexible schemas.

```python
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient()

# Access a database
db = client['my_database']

# Access a collection (similar to a table in relational databases)
collection = db['my_collection']

# Insert a document
document = {'name': 'John', 'age': 30}
result = collection.insert_one(document)

# Find documents matching a query
query = {'age': {'$gt': 25}}
results = collection.find(query)

# Print the matching documents
for result in results:
    print(result)
```

**Column-family: Apache Cassandra** is built for scalable, fault-tolerant, highly available distributed databases.

```python
from cassandra.cluster import Cluster

# Connect to Cassandra cluster
cluster = Cluster(['127.0.0.1'])
session = cluster.connect()

# Create a keyspace
session.execute("CREATE KEYSPACE my_keyspace WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};")

# Use the keyspace
session.set_keyspace('my_keyspace')

# Create a table
session.execute("CREATE TABLE my_table (id UUID PRIMARY KEY, name TEXT);")

# Insert data into the table
session.execute("INSERT INTO my_table (id, name) VALUES (uuid(), 'John');")

# Select data from the table
results = session.execute("SELECT * FROM my_table;")
for result in results:
    print(result)
```

**Graph: Neo4j** stores and queries interconnected data, as in social networking, recommendation systems and fraud detection.

```python
from neo4j import GraphDatabase

# Connect to Neo4j database
driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))

# Create a session
session = driver.session()

# Create a node
session.run("CREATE (p:Person {name: 'John'})")

# Create a relationship between two nodes
session.run("MATCH (p:Person {name: 'John'}) "
            "CREATE (p)-[:FRIEND_OF]->(friend:Person {name: 'Jane'})")

# Query the graph
result = session.run("MATCH (p:Person)-[:FRIEND_OF]->(friend:Person) "
                     "RETURN p.name AS person, friend.name AS friend")
for record in result:
    print(record)
```

**Discuss:** Which of these four programs would be hardest to write with a relational database?

**Do:** Pick one program and describe each line in plain words.

<details><summary>Speaker notes</summary>

Each example connects, writes something, then reads it back. Look for that pattern in all four.

</details>

## Using MongoDB Offline

You can use the `pymongo` library offline using the `tinymongo` library, by running `pip install tinymongo` to install the library. On some versions of Python, you'll need to override one of the classes to explicitly use a JSON backend store to write your data locally, but otherwise, the library can be used as a drop-in replacement to a MongoDB cloud instance.

```python
import tinymongo as tm
import tinydb

# per https://github.com/schapman1974/tinymongo/issues/58
class TinyMongoClient(tm.TinyMongoClient):
  @property
  def _storage(self):
      return tinydb.storages.JSONStorage
    
# you can include a folder name or absolute path
# as a parameter if not it will default to "tinydb"
client = TinyMongoClient()

# create your db and collection as before...
```
