<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-nosqlaggregating.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Aggregation with NoSQL

Aggregation computes one answer from many documents: a total, an average, a count per group. We do it inside the database so we do not have to pull every document into our program.

**By the end of today you can:**

- Define functions to aggregate values in a MongoDB data store
- Group documents by a key and compute a statistic for each group
- Explain MapReduce and where a pipeline runs

<details><summary>Speaker notes</summary>

Keep the earlier `find` examples open. Aggregation takes the same collection and asks a different kind of question.

</details>

## Aggregation Methods

This gist collects the common methods: [Aggregation Methods](https://gist.github.com/javierarilos/015e2ce27cecdea63564).

**Do:** Investigate how to limit to two results on a `find`, but to make those results the second and third documents from the sorted result set.

<details><summary>Speaker notes</summary>

Think about which two cursor methods you need, and whether the order you call them in matters.

</details>

## Grouping with `$group`

```python
# TODO: create the MongoDB pymongo client
# ... with a variable called client

# Compute the average of the $grade field in the collection, in a key called TotalGrade
collection.aggregate([{"$group": {"_id": "_id", "TotalGrade": {"$avg": "$grade"}}}])

# Compute the average grade of each assignment type
collection.aggregate([{"$group": {"_id": "$asmttype", "TotalGrade": {"$avg": "$grade"}}}])
```

**Discuss:** By specifying an `_id` of `_id`, each item is individually counted in the average. Suppose `asmttype` is a key in your document; what do you think using that key as the `_id` of the aggregation does to the group?

**Do:** Try it to find out.

<details><summary>Speaker notes</summary>

Make a few documents with two or three different values of `asmttype` first, so you can tell the groups apart.

</details>

## MapReduce

MapReduce splits processing into two stages. In the **Map** stage the input is divided into chunks, and a map function turns each chunk into key-value pairs. In the **Reduce** stage the pairs are grouped by key and a reduce function aggregates them, for example with a sum, count or average.

<!-- run: id=cs377-activity-nosqlaggregating-1 viz=env -->
```python
# Import required libraries
from functools import reduce

# Sample input data
data = [1, 2, 3, 4, 5]

# Map function
mapped_data = list(map(lambda x: (x, x**2), data))

# Reduce function
reduced_data = reduce(lambda x, y: (x[0] + y[0], x[1] + y[1]), mapped_data)

print(reduced_data)
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-nosqlaggregating-1) <!-- code-viz link -->

The map function turns each element into a tuple of the value and its square. The reduce function adds them up into a final result of (15, 55).

**Do:** Change the input list, and predict the result before you run it.

<details><summary>Speaker notes</summary>

Step through the visualizer once. Watch what `reduce` holds after each element.

</details>

## Distributed Query Processing

NoSQL databases can spread a query across several machines. The data is divided into partitions, each partition is processed in parallel, and the results are combined.

```python
# Import required libraries
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient()
db = client['mydb']
collection = db['mycollection']

# Perform distributed query processing
result = collection.aggregate([
  { "$group": { "_id": "$category", "totalAmount": { "$sum": "$amount" } } },
  { "$sort": { "totalAmount": -1 } }
])

for doc in result:
  print(doc)
```

The pipeline has two stages: group by category and sum the amount, then sort the results in descending order.

## Faster Processing with Apache Spark

An in-memory engine such as Apache Spark can process data from MongoDB faster. This example reads data from MongoDB, processes the age and gender columns, and writes the result back.

```python
# Python code for NoSQL data processing using Apache Spark

from pyspark.sql import SparkSession

# Create a Spark session
spark = SparkSession.builder \
    .appName("NoSQL Data Processing") \
    .getOrCreate()

# Read data from MongoDB
mongo_uri = "mongodb://localhost/mydb.myCollection"
df = spark.read.format("mongo").option("uri", mongo_uri).load()

# Process the data using Spark SQL or Spark DataFrame operations
processed_df = df.filter(df["age"] > 30).groupBy("gender").count()

# Write the processed data back to MongoDB
processed_df.write.format("mongo").mode("append").option("uri", mongo_uri).save()

# Stop the Spark session
spark.stop()
```

NoSQL databases offer powerful aggregation through techniques like MapReduce and distributed query processing. Using them well takes a good understanding of the concepts and of the features of the database you choose.
