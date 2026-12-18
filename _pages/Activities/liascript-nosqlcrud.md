<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqlcrud.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# CRUD with NoSQL

Every data store has to support four operations: create, read, update and delete. Today we do all four against a MongoDB collection from Python.

**By the end of today you can:**

- Explain the four CRUD operations on an unstructured data store
- Insert, query, update and delete documents in MongoDB with PyMongo

<details><summary>Speaker notes</summary>

You need a MongoDB connection for this. Use the cluster you made last time, or the offline `tinymongo` setup from the NoSQL deck.

</details>

## Create

We add a document with `insert_one`, or several at once with `insert_many`. Each call returns the id of what it inserted. Fill in the client, then run it.

```python
# TODO: create the MongoDB pymongo client
# ... with a variable called client

# give your database a name
db = client.somedb

# give your collection a name
collection = db.somecollection

doc = { "key1": "val1", "key2": 42 }
id = collection.insert_one(doc).inserted_id

docs = [{ "key1": "val1", "key2": 42 }, { "key1": "val1", "key2": 1 }]
ids = collection.insert_many(docs).inserted_ids # ids is an array
```

Here is the same idea as a complete program:

```python
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient()
db = client.mydatabase

# Create a new document
new_document = {"name": "John Doe", "age": 25, "email": "johndoe@example.com"}
result = db.mycollection.insert_one(new_document)

# Print the inserted document's ID
print("Document inserted with ID:", result.inserted_id)
```

**Discuss:** Investigate how to create an index in a MongoDB collection using PyMongo.

**Discuss:** What kind of data do you think is best suited for a relational database, and what kind might be better suited for this non-relational approach? As a group, write down three examples of each. Let's compare with the class and see who has the most unique ideas!

**Do:** Insert three documents of your own, then print the id each insert returns.

<details><summary>Speaker notes</summary>

Compare the lists across teams. The interesting ones are the examples that two teams placed on opposite sides.

</details>

## Read

`find_one` returns a single document. `find` returns a cursor that you loop over, and you can sort it or filter it with operators like `$in`, `$gt` and `$lt`.

```python
# TODO: retrieve your collection in a variable called collection

# returns only one result
doc = collection.find_one({"key1": "val1"})

# if the id is known:
doc = collection.find_one({"_id": id})

# for multiple results
cursor = collection.find({"key1": "val1"}).sort({"key2": -1})
for doc in cursor:
    print(doc['key2'])

docs = collection.find({"val1": {"$in": [0, 100]}})
docs = collection.find({"val1": {"$gt": -1, "$lt": 101}})
```

Here is a complete example:

```python
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient()
db = client.mydatabase

# Retrieve data
data = db.mycollection.find({"age": {"$gte": 18}})

# Print the retrieved documents
for document in data:
    print(document)
```

Try the [Python MongoDB example](https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonMongoDBExample.zip&title=Python%20MongoDB%20Example).

**Discuss:** Which statements search for items according to their value?

**Discuss:** How is the sorted cursor sorted?

**Do:** Modify the program above to insert records into a datastore and query them, iterating over the results.

**Do:** Investigate how to search for records that contain a key called `val3` in your collection. **Hint: consider the `$exists` clause.**

**Do:** By default, multiple items in a `find` are combined using a boolean `AND` operation. Investigate how to search by combining search terms with an `OR`. **Hint: Consider the `$or` clause.**

<details><summary>Speaker notes</summary>

Look up each operator in the PyMongo documentation. Reading the reference is part of the skill.

</details>

## Update

An update has a query that picks the documents and an operator that changes them. `$set` and `$unset` change fields, `$push` adds to an array, `$rename` renames a field, and `findAndModify` finds and changes in one step.

```python
# TODO: retrieve your collection in a variable called collection

collection.update({"key1": "val1"}, {"$set": {"val2": 0}})
collection.update({"key1": "val1"}, {"$unset": {"val2": ''}}, {"multi": true})
collection.update({"key1": "val1"}, {"$push": {"val3": 100}})
collection.update({"key1": "val1"}, {"$rename": {"val3": "value"}})

collection.findAndModify({query: {"val1" {"$gt": 10}}, update: {"$inc", {"val1": 1}}})
```

Here is a complete example with `update_one`:

```python
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient()
db = client.mydatabase

# Update a document
query = {"name": "John Doe"}
update = {"$set": {"age": 30, "email": "johndoe@example.com"}}
result = db.mycollection.update_one(query, update)

# Print the number of modified documents
print("Documents modified:", result.modified_count)
```

**Discuss:** What do you think `$set` and `$unset` do?

**Discuss:** What would the `update` without the `multi` modifier do?

**Discuss:** What does `$push` and `$rename` do?

**Discuss:** What does the `findAndModify` statement do in this example?

**Discuss:** What do you think would happen if the `query` parameter is set to `{}` in the `find` and `update` statements above?

**Do:** Predict the result of each change, then run it on a test collection to check.

<details><summary>Speaker notes</summary>

Run the `{}` query only on a throwaway collection. Say your prediction out loud first.

</details>

## Delete

`remove` takes a query and deletes the documents that match it. The complete example uses `delete_one`.

```python
# TODO: retrieve your collection in a variable called collection

collections.remove({"key1": "val1"})
```

```python
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient()
db = client.mydatabase

# Delete a document
query = {"name": "John Doe"}
result = db.mycollection.delete_one(query)

# Print the number of deleted documents
print("Documents deleted:", result.deleted_count)
```

**Discuss:** What is an alternative to removing items from a datastore so that you never actually delete anything, while omitting "removed" records from your queries?

**Do:** Do you think the `query` parameter works with `remove`? Try it out, and remove all items from the collection whose `val1` value is greater than 42!

<details><summary>Speaker notes</summary>

Think about why a real system might never delete a record. Then ask what each query has to do about it.

</details>

## MongoDB Reference Guide

Two gists collect the common commands:

- [MongoDB commands, by michaeltreat](https://gist.github.com/michaeltreat/d3bdc989b54cff969df86484e091fd0c)
- [MongoDB commands, by leommoore](https://gist.github.com/leommoore/6751647)

Further reading: [PyMongo Tutorial](https://pymongo.readthedocs.io/en/stable/tutorial.html).
