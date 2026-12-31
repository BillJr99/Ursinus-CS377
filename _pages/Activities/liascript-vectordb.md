<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-vectordb.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Vector Databases

A text search finds the words you typed. A vector database finds the items that are closest in meaning, because every item is stored as a list of numbers and "close" becomes a distance we can compute.

**By the end of today you can:**

- Explain the benefits of a vector database approach
- Describe how a similarity query is vectorized, searched, ranked and retrieved
- Explore applications of vector databases, including Large Language Models
- Name ways to scale a similarity search

<details><summary>Speaker notes</summary>

You will use this in the Vector Databases programming assignment. Keep the restaurant example in mind: it is small enough to do by hand.

</details>

## Vector Database Design

Suppose we have a database of restaurants, and each restaurant is a vector of features such as cuisine type, price range and so on. A vector database lets us run an efficient similarity search, such as finding restaurants like a given restaurant.

```python
import vecs

DB_CONNECTION = "postgresql://<user>:<password>@<host>:<port>/<db_name>"

# create vector store client
vx = vecs.create_client(DB_CONNECTION)

# Create a collection to store vectors specifying the collections name and the number of dimensions in the vectors you intend to store.
restaurants = vx.create_collection(name="restaurants", dimension=7)  # assuming we have 7 features

# To access a previously created collection, use `get_collection` to retrieve it by name
restaurants = vx.get_collection(name="restaurants")

# `vecs` combines the concepts of "insert" and "update" into "upsert". Upserting records adds them to the collection if the `id` is not present, or updates the existing record if the `id` does exist.
# add records to the collection
restaurants.upsert(
    vectors=[
        # your vectors here, each vector is a list of 7 numbers representing the features of a restaurant
        # The first number is the price range, the next three numbers represent the cuisine type, the fifth number is the rating, the sixth number indicates whether the restaurant is vegetarian-friendly, and the seventh number indicates whether the restaurant has outdoor seating.
        [0.5, 1, 0, 0, 0.8, 1, 0],  # a mid-priced Italian restaurant with good ratings, vegetarian-friendly, with outdoor seating
        [0.2, 0, 1, 0, 0.6, 0, 1],  # an inexpensive Chinese restaurant with medium ratings, not vegetarian-friendly, with outdoor seating
        [0.7, 0, 0, 1, 0.9, 1, 1],  # an expensive Mexican restaurant with excellent ratings, vegetarian-friendly, with no outdoor seating
    ],
    ids=[
        # your ids here, each id is a unique identifier for a restaurant
        "restaurant_1",
        "restaurant_2",
        "restaurant_3",
    ],
    metadata=[
        # your metadata here, each metadata is a dictionary containing additional information about a restaurant
        {"name": "Italian Restaurant", "location": "123 Main St"},
        {"name": "Chinese Restaurant", "location": "456 Oak St"},
        {"name": "Mexican Restaurant", "location": "789 Pine St"},
    ]
)

# Now, let's say we have a user's cuisine preference represented as a vector
user_pref_vector = [0.3, 1, 1, 1, 0.9, 0, 1]  # this should be generated based on the user's preferences

# We can find the top 5 restaurants that are most similar to the user's preference
results = restaurants.search(query_vectors=[user_pref_vector], top_k=5)

for result in results:
    print(f"Restaurant ID: {result.id}, Score: {result.score}")
```

**Discuss:** What do you think the values within the `user_pref_vector` represent?

**Discuss:** Given a set of similar vectors in the `restaurants` collection, what kind of math might you perform to find restaurants most similar to the user's preferences given the `user_pref_vector`?

**Discuss:** Given the user preference vector, what restaurant would you recommend?

**Discuss:** Why might this data storage and query technique be advantageous over traditional text-based search methods?

**Discuss:** What are the operational tradeoffs to this approach? In other words, what are the challenges we must manage?

<details><summary>Check the tradeoffs</summary>

A vector database faces challenges with large-scale data:

1. **Data volume:** data can be massive, especially at high resolution. Efficient storage and query performance become critical.
2. **Indexing:** choosing the right index structure and tuning it matters for efficient querying.
3. **Query optimization:** planning and executing queries well is crucial for complex queries with several conditions.

</details>

<details><summary>Speaker notes</summary>

Read the comments in the code: each position in a restaurant vector has a meaning. Work out which position is which before you compare anything.

</details>

## Querying a Vector Database

A query asks for the vectors most similar to a query vector. Similarity is usually cosine similarity or Euclidean distance. The steps are:

1. **Vectorization:** convert the query to a vector the same way the original data was converted. That might be one-hot encoding, word embeddings or a more complex machine learning model.
2. **Similarity search:** compare the query vector to the vectors in the database and compute a similarity score for each.
3. **Ranking:** rank the vectors by score and keep the top K, the ones most similar to the query.
4. **Retrieval:** fetch the data associated with those top K vectors and return it as the result.

Here is how the similarity scores might be calculated with cosine similarity:

<!-- run: id=cs377-activity-vectordb-1 viz=env -->
```python
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def find_nearest_vector(vectors, target_vector):
    cosine_similarities = cosine_similarity(vectors, target_vector.reshape(1, -1))
    nearest_index = np.argmax(cosine_similarities)
    nearest_vector = vectors[nearest_index]
    return nearest_vector

# Example usage
vectors = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) # the collection of vectors
target_vector = np.array([2, 4, 6]) # the user preference vector for which we are seeking a nearest match in the collection

nearest_vector = find_nearest_vector(vectors, target_vector)
print("Nearest vector:", nearest_vector)
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-vectordb-1) <!-- code-viz link -->

We use `cosine_similarity` from `sklearn.metrics.pairwise` to compare each vector in `vectors` with `target_vector`. The function expects input shaped `(n_samples, n_features)`, so we reshape the target with `reshape(1, -1)`. It returns a similarity matrix of shape `(n_samples, 1)`, where each element is the cosine similarity between a vector and the target. `np.argmax` finds the index of the highest value, and we use that index to return the nearest vector.

**Discuss:** Which of the three vectors do you expect to be nearest to `[2, 4, 6]`?

**Do:** Run the example, then change the target vector and predict the result before you run it again.

<details><summary>Speaker notes</summary>

Use the visualizer to step through it once. Watch the matrix of similarities that comes back.

</details>

## Vector Databases and Large Language Models

Large language models like GPT-3 or BERT can be thought of as a kind of vector database. During training a model learns to represent words, phrases or whole sentences as high-dimensional vectors that capture their meaning. When you ask a question, the model vectorizes it, compares it to what it has learned, and generates a response from the vectors most similar to your query.

Models do not store every vector they produce. They learn a function that can generate a vector for any input, so they can work with a nearly unlimited amount of data.

The two can also work together. A language model vectorizes text, and the vectors go into a vector database. That makes similarity search efficient on large text collections, for information retrieval, recommendation systems and question answering.

**Discuss:** Where would a vector database sit in a question answering system built on a language model?

<details><summary>Speaker notes</summary>

Draw the pipeline on the board: question, vector, search, retrieved text, answer.

</details>

## How Vectors Are Stored

In PostgreSQL, vector data can be stored in several ways:

- **Array data type:** a vector is an array of numbers. This is simple, but it does not support advanced vector operations.
- **PostGIS extension:** stores geographic features. [Which restaurants are in our delivery zone?](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-postgis.md) uses points, lines and polygons to answer a spatial question.
- **Cube extension:** the `cube` type represents multidimensional cubes, in other words vectors, with functions and operators for them.
- **Custom extensions:** extensions built for vectors, such as the FAISS extension for PostgreSQL, for efficient similarity search.

The `vecs` library in the example is a Python client for [pgvector](https://github.com/pgvector/pgvector), a PostgreSQL extension that adds a `vector` column type and similarity search. The [vecs documentation](https://supabase.github.io/vecs/) describes it as a client for managing and querying vector stores in PostgreSQL that uses the pgvector extension. It does not use `cube` or `pg_trgm`. Each record in a `vecs` collection holds an ID, a vector and optional metadata.

PostgreSQL and its extensions can store vectors and operate on them, but they do not match a dedicated vector database or a vector search library like FAISS. For advanced vector operations you would normally use a specialized tool. We use an RDBMS here to show the approach with an engine you already know.

## Scaling for Efficiency

Comparing the query to every vector is slow for a large database. Two common fixes are approximate nearest neighbor search and dimensionality reduction.

**Approximate Nearest Neighbor (ANN) search** trades some accuracy for speed. Algorithms such as Locality-Sensitive Hashing (LSH) and k-d trees partition the vector space into smaller regions, so large parts of the database are ruled out without computing an exact similarity. Here is an example with the `annoy` library:

```python
from annoy import AnnoyIndex

# Example data
vectors = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]

# Build the Annoy index
annoy_index = AnnoyIndex(len(vectors[0]), 'euclidean')
for i, vec in enumerate(vectors):
    annoy_index.add_item(i, vec)
annoy_index.build(10)  # Number of trees in the index

# Query for the nearest neighbors
query_vector = [3, 4, 5]
nearest_indexes = annoy_index.get_nns_by_vector(query_vector, n=2)

# Retrieve the nearest vectors
nearest_vectors = [vectors[i] for i in nearest_indexes]

print("Nearest vectors:", nearest_vectors)
```

**Dimensionality reduction** shrinks the vectors before comparing them. Techniques like Principal Component Analysis (PCA) or t-distributed Stochastic Neighbor Embedding (t-SNE) turn high-dimensional vectors into lower-dimensional ones while preserving their structure and similarity relationships, so the similarity calculation is cheaper. Here is an example with PCA:

<!-- run: id=cs377-activity-vectordb-2 viz=env -->
```python
import numpy as np
from sklearn.decomposition import PCA

# Example data
vectors = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])

# Dimensionality reduction using PCA
pca = PCA(n_components=2)
reduced_vectors = pca.fit_transform(vectors)

print("Original vectors:")
print(vectors)
print("Reduced vectors:")
print(reduced_vectors)
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-vectordb-2) <!-- code-viz link -->

The two can be combined: reduce the dimensions first, then run an ANN search in the smaller space.

**Do:** Change `n=2` in the Annoy example and note how the result changes.

<details><summary>Speaker notes</summary>

Compare the exact answer from the cosine example with the approximate one here. Do they agree on this small data?

</details>
