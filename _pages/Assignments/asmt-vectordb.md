---
layout: assignment
permalink: /Assignments/VectorDB
title: "CS377: Database Design - Vector Databases"


info:
  purpose: "To build a vector database for a domain you choose, and to use it to recommend items by finding the nearest neighbours to a query of features."
  coursenum: CS377
  points: 100
  goals:
    - To implement a program to create and populate a vector database using fundamental programming constructs and a flat file data store
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan with gaps: some steps, but not how you will test them."
        three: "A clear plan: your domain, the features in each vector, and how you will check the matches."
      - description: "Working start"
        one: "Little or no work runs or exists yet."
        two: "Part of the work exists, or it works only on the simplest case (for example the restaurants example from Part 1)."
        three: "The core of the program runs on a simple case: the Collection class loads a few vectors and a query returns nearest matches, and you can show it."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or a blocker is described, but not what you tried."
        three: "Specific questions about what is hard, with what you already tried."
      - description: "Submitted on time"
        one: "Submitted more than 1 day after the first draft due date."
        two: "Submitted within 1 day after the first draft due date."
        three: "Submitted on or before the first draft due date and time."
      - description: "Documentation"
        one: "No README or comments in what you submitted."
        two: "Your README or comments exist, but leave out how to run it or what is done and not done."
        three: "Your README or comments say what is done, what is not, and how to run it."
      - description: "Files and organization"
        one: "Files are missing or scattered, or build output, IDE files, or old copies are mixed in."
        two: "Most files are present and in order, with one missing item or a few stray items."
        three: "Every file the draft needs is present, in a clear folder layout, with nothing extraneous."
      - description: "Naming"
        one: "Names are default, vague, or misleading, or the names the assignment specifies are not used."
        two: "Some names are descriptive; several are vague or inconsistent."
        three: "You use the names the assignment specifies; every other name follows a reasonable convention that you chose and apply consistently."
  rubric:
    - weight: 10
      description: "Part 1: restaurants example ported to a flat file"
      preemerging: "Part 1: the work does not run or open, or at most one of these is in place: the Collection class stored in a flat json file, the restaurants collection built with dimension 7, and a query for a feature vector returns results."
      beginning: "Part 1: the work runs only on the simplest case, or only some of these are in place and correct: the Collection class stored in a flat json file, the restaurants collection built with dimension 7, and a query for a feature vector returns results."
      progressing: "Part 1: all of these are in place and work, with one minor error or omission: the Collection class stored in a flat json file, the restaurants collection built with dimension 7, and a query for a feature vector returns results."
      proficient: "Part 1: all of these are in place, correct, and working as the instructions describe: the Collection class stored in a flat json file, the restaurants collection built with dimension 7, and a query for a feature vector returns results."
    - weight: 10
      description: "Part 2: your own domain and feature vectors"
      preemerging: "Part 2: the work does not run or open, or at most one of these is in place: a domain of your choosing, feature vectors of your choice, and upsert used to add the items."
      beginning: "Part 2: the work runs only on the simplest case, or only some of these are in place and correct: a domain of your choosing, feature vectors of your choice, and upsert used to add the items."
      progressing: "Part 2: all of these are in place and work, with one minor error or omission: a domain of your choosing, feature vectors of your choice, and upsert used to add the items."
      proficient: "Part 2: all of these are in place, correct, and working as the instructions describe: a domain of your choosing, feature vectors of your choice, and upsert used to add the items."
    - weight: 8
      description: "Sample data read from a CSV file"
      preemerging: "CSV: the work does not run or open, or at most one of these is in place: a CSV with well-described headers, the program reads it into the collection, and headers clear enough that another person could write their own sample data."
      beginning: "CSV: the work runs only on the simplest case, or only some of these are in place and correct: a CSV with well-described headers, the program reads it into the collection, and headers clear enough that another person could write their own sample data."
      progressing: "CSV: all of these are in place and work, with one minor error or omission: a CSV with well-described headers, the program reads it into the collection, and headers clear enough that another person could write their own sample data."
      proficient: "CSV: all of these are in place, correct, and working as the instructions describe: a CSV with well-described headers, the program reads it into the collection, and headers clear enough that another person could write their own sample data."
    - weight: 6
      description: "User preferences prompt"
      preemerging: "Prompt: the work does not run or open, or at most one of these is in place: the program asks the user for their preferences and the answers become the query vector."
      beginning: "Prompt: the work runs only on the simplest case, or only some of these are in place and correct: the program asks the user for their preferences and the answers become the query vector."
      progressing: "Prompt: all of these are in place and work, with one minor error or omission: the program asks the user for their preferences and the answers become the query vector."
      proficient: "Prompt: all of these are in place, correct, and working as the instructions describe: the program asks the user for their preferences and the answers become the query vector."
    - weight: 8
      description: "Top k nearest matches returned"
      preemerging: "Search: the work does not run or open, or at most one of these is in place: search returns the top k items, each result shows its id and score, and results are in order of match."
      beginning: "Search: the work runs only on the simplest case, or only some of these are in place and correct: search returns the top k items, each result shows its id and score, and results are in order of match."
      progressing: "Search: all of these are in place and work, with one minor error or omission: search returns the top k items, each result shows its id and score, and results are in order of match."
      proficient: "Search: all of these are in place, correct, and working as the instructions describe: search returns the top k items, each result shows its id and score, and results are in order of match."
    - weight: 10
      description: "Part 3: approximate nearest neighbors with annoy"
      preemerging: "ANN: the work does not run or open, or at most one of these is in place: the Collection class modified to use annoy, an annoy index built from the vectors, and search runs through get_nns_by_vector."
      beginning: "ANN: the work runs only on the simplest case, or only some of these are in place and correct: the Collection class modified to use annoy, an annoy index built from the vectors, and search runs through get_nns_by_vector."
      progressing: "ANN: all of these are in place and work, with one minor error or omission: the Collection class modified to use annoy, an annoy index built from the vectors, and search runs through get_nns_by_vector."
      proficient: "ANN: all of these are in place, correct, and working as the instructions describe: the Collection class modified to use annoy, an annoy index built from the vectors, and search runs through get_nns_by_vector."
    - weight: 6
      description: "Save and load with the annoy index"
      preemerging: "Save and load: the work does not run or open, or at most one of these is in place: save writes the .ann and .json files, load restores both, and the loaded collection returns the same results."
      beginning: "Save and load: the work runs only on the simplest case, or only some of these are in place and correct: save writes the .ann and .json files, load restores both, and the loaded collection returns the same results."
      progressing: "Save and load: all of these are in place and work, with one minor error or omission: save writes the .ann and .json files, load restores both, and the loaded collection returns the same results."
      proficient: "Save and load: all of these are in place, correct, and working as the instructions describe: save writes the .ann and .json files, load restores both, and the loaded collection returns the same results."
    - weight: 7
      description: "get_nns_by_vector input and scores"
      preemerging: "Query details: the work does not run or open, or at most one of these is in place: the single query vector (query_vectors[0]) passed, distances from get_distance, and score set to 1/distance."
      beginning: "Query details: the work runs only on the simplest case, or only some of these are in place and correct: the single query vector (query_vectors[0]) passed, distances from get_distance, and score set to 1/distance."
      progressing: "Query details: all of these are in place and work, with one minor error or omission: the single query vector (query_vectors[0]) passed, distances from get_distance, and score set to 1/distance."
      proficient: "Query details: all of these are in place, correct, and working as the instructions describe: the single query vector (query_vectors[0]) passed, distances from get_distance, and score set to 1/distance."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
    - weight: 5
      description: "Submitted on time"
      preemerging: "Submitted 6 to 10 days late, so the 10% per day late penalty applies and the deliverable is about to close (it closes 10 days after the due date, and nothing is accepted in finals week)."
      beginning: "Submitted 2 to 5 days late, and the 10% per day late penalty applies."
      progressing: "Submitted within 1 day after the due date, and the 10% late penalty for that day applies."
      proficient: "Submitted on or before the due date and time, with no late penalty."
    - weight: 3
      description: "Submission logistics"
      preemerging: "The grader cannot find or open your submission, or it is not the file type asked for (one ZIP file exported from the project, submitted in Canvas)."
      beginning: "You submitted, but in the wrong format or place, split across several submissions, or with links that do not work, so the grader had to search or ask you."
      progressing: "You submitted one ZIP file exported from the project in Canvas, with one minor problem, such as a link that needs permission or a name that does not match the instructions."
      proficient: "You submitted one ZIP file exported from the project in Canvas, in one submission, and every link and attachment opens."
    - weight: 5
      description: "Documentation"
      preemerging: "You have no README, or it is a template with nothing filled in."
      beginning: "Your README leaves out several things the instructions ask for, or a grader could not tell how to run or read your work."
      progressing: "Your README describes your domain and its features, documents the CSV headers, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points in the Collection class, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes your domain and its features, documents the CSV headers, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points in the Collection class, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the source code, the CSV of sample data, and the saved .json and .ann files if you saved them, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (compiled files, virtual environments, caches, large data you did not need, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no compiled files, virtual environments, caches, large data you did not need, or IDE files, no duplicate or old copies, and no secrets."
    - weight: 3
      description: "Organization"
      preemerging: "Your items are in no clear order or place, so the grader has to hunt for each part."
      beginning: "Your submission has some structure, but a file sits in an odd place or the formatting is inconsistent in several places."
      progressing: "Your layout is clear, except one file sits in an odd place or the formatting is inconsistent in one spot."
      proficient: "Your layout is clear: source, data, and the README sit in a clear folder layout, with code in a logical order and consistent formatting."
    - weight: 2
      description: "Naming"
      preemerging: "Your names are default, misleading, or random, so no file, table, or item can be identified from its name alone."
      beginning: "Some of your names are descriptive, but several are vague or inconsistent, or you did not use the names the assignment specifies."
      progressing: "You use the names the assignment specifies (here: a clearly named Collection and clear feature names that match the CSV headers); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: a clearly named Collection and clear feature names that match the CSV headers); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Vector Databases"
      rlink: "../Activities/VectorDB"
      
tags:
  - vector
  - programming
  
---

In this assignment, you will create and use a vector database for an application domain of your choosing, and use it to make recommendations by finding nearest neighbors to your query vector of features.

## Using a Flat File to Store Vector Data

You can use a database, grid, or other structure to store vector data; however, for simplicity, we will use a flat file using the `json` library in Python.  Flat files are not efficient for storage or retrieval, but will simplify our programming.  We will discuss methods to more efficiently store and search data during the course.

The following `Collection` class will simulate a database of vector data by creating an array of dictionary objects; each dictionary will contain the vector of features.  The dimension of the collection is equal to the length of the features vector (in other words, if each item in the collection has 7 features, then the dimension of the collection is 7).

```python
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import json

class Collection:     
    def __init__(self, name, dimension):
        self.name = name
        self.dimension = dimension
        self.data = []
        
    def upsert(self, vectors, ids, metadata):
        for vector, id_, meta in zip(vectors, ids, metadata):
            # find index if id already exists
            index = next((index for (index, d) in enumerate(self.data) if d['id'] == id_), None)
            if index is None:
                # insert new item
                self.data.append({'id': id_, 'vector': vector, 'metadata': meta})
            else:
                # update existing item
                self.data[index]['vector'] = vector
                self.data[index]['metadata'] = meta
 
    def search(self, query_vectors, top_k):
        query_vectors = np.array(query_vectors)
        db_vectors = np.array([d['vector'] for d in self.data])
        scores = cosine_similarity(query_vectors, db_vectors)
        top_indices = scores.argsort()[0][::-1][:top_k]

        # return a list of objects representing the ID and score of each item in the search result
        class DictObj(object):
          def __init__(self, _id, _score):
            self.id = _id
            self.score = _score
            
        return [DictObj(self.data[i]['id'], scores[0][i]) for i in top_indices]

    def save(self, filename):
        with open(f'{filename}.json', 'w') as f:
            json.dump(self.data, f)

    @classmethod
    def load(cls, filename, dimension):
        c = cls(filename, dimension)
        with open(f'{filename}.json', 'r') as f:
            c.data = json.load(f)
        return c
```

You can instantiate one of these collections as follows, and then you can call `upsert` and `search` as you normally would.

```python
restaurants = Collection(name="restaurants", dimension=7)
```

## Part 1: Porting the Restaurants Tutorial
Using the tutorial example from class, set up the restaurants example using a flat file store above, and verify that you are able to query for a given feature vector.

## Part 2: Implementing Your Own Vector Database and Making Recommendations with User Input
Be creative here!  Modify your program to use feature vectors of your choice.  You could search for videos, houses, books, or anything else that you can describe semantically using feature vectors.  Create an initial vector database of sample data by reading vector features from a CSV file with well-described headers (so that another person could create sample data for your program!).  Then, prompt the user within your program to enter their preferences, and search and return the top `k` nearest matches.

## Part 3: Improving Search Performance Using Approximate Nearest Neighbors (ANN)
Modify the `Collection` class to support ANN for increased search efficiency over using the cosine similarity metric.  Use the example from our class notes to get started with sample code demonstrating the usage of ANN via the `annoy` library in Python.

### Modifying the Flat File
To save and load this into your flat file, you can modify the `save` and `load` functions of the `Collection` class as follows:

```python
    def save(self, filename):
        self.annoy_index.save(f'{filename}.ann')
        with open(f'{filename}.json', 'w') as f:
            json.dump(self.data, f)

    @classmethod
    def load(cls, filename, dimension):
        c = cls(filename, dimension)
        c.annoy_index.load(f'{filename}.ann')
        with open(f'{filename}.json', 'r') as f:
            c.data = json.load(f)
        c.count = len(c.data)
        return c
```

### Passing the Right Input to `get_nns_by_vector`
When you call `annoy_index.get_nns_by_vector`, the `annoy` library assumes that you are passing a single vector of size `dimension`.  The `cosine_similarity` function takes a 2-dimensional array in which the first item is an array of size `dimension`.  You can simply pass `query_vectors[0]` to `annoy_index.get_nns_by_vector` instead of `query_vectors` to remedy this.

### Calculating a Score for each Nearest Neighbor
`get_nns_by_vector` does not return the scores, but you can obtain distances which you can insert into your result object for each score by calling `annoy_index.get_distance(i, j)` to get the distance between each item (`i`) in the return set of `get_nns_by_vector` and the `query_vectors[0]` input (`j`).  Since the score is inversely proportional to the distance (that is, higher distances imply a lower score), you can set the score to `1/distance` for each distance.

## What to Turn In

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout; this page does not require specific names.
3. Include a README that answers every bolded question on this page, your source code, the CSV of sample data (describe its headers in the README), and the saved `.json` and `.ann` files if you saved them.
4. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.
