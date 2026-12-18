<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-rds.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Relational Database Systems (RDS)

A relational database system stores data in tables and keeps it fast, safe and consistent for us. Today we look inside one, and we find out why an index makes searching quick.

**By the end of today you can:**

- Name the main parts of a relational database system (RDS)
- Weigh the benefits and costs of different indexing structures for searching
- Choose between memory and disk structures for backing a database
- Recommend a data structure to store and search relational data through an index

<details><summary>Speaker notes</summary>

We start with the big picture of what a database system is made of, then zoom in on indexes, then finish with the guarantees a database makes (ACID and BASE). Every slide has a question for your team before the explanation.

</details>

## Structure of a Relational Database Management System (RDBMS)

<a title="Scifipete, CC BY-SA 3.0 &lt;https://creativecommons.org/licenses/by-sa/3.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:RDBMS_structure.png"><img width="512" alt="RDBMS structure" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/RDBMS_structure.png"></a>

Image: Scifipete, CC BY-SA 3.0, via Wikimedia Commons.

**Discuss:** Some items are stored in memory as well as on disk. How is this reconciled?

**Discuss:** What would happen to the in-memory data if the database system was shut down before it was written to disk? How might this data be recovered?

**Do:** Point to one box in the diagram that lives in memory and one that lives on disk. Say in one sentence why each belongs where it is.

<details><summary>Speaker notes</summary>

Give teams two minutes with the diagram and then take guesses. We come back to the shutdown question later in the session.

</details>

## Tables, Keys and Relationships

A **table** holds one kind of thing. Each row is a record, and each column has a data type (text, number, date and so on).

A **primary key** is a column, or set of columns, that identifies each row uniquely. It prohibits duplicate values.

Tables link to each other through **relationships**:

| Relationship | Meaning |
|---|---|
| One-to-one (1:1) | Each record in one table relates to exactly one record in another table |
| One-to-many (1:N) | Each record in one table can relate to many records in another table |
| Many-to-many (N:N) | Many records in one table relate to many records in another table |

A **join** combines related tables so one query can read across them. An **index** is a lookup structure on a column that makes finding rows faster.

**Discuss:** Pick one relationship from your day (students and courses, authors and books). Which row of the table is it, and is it 1:1, 1:N or N:N?

**Do:** Write two sentences in the form "Each ___ can have ___ ___" to describe your example, and name its primary key.

<details><summary>Speaker notes</summary>

Keep this quick, because we build on keys all term. Students usually say N:N for students and courses, and we draw out why in the next two sessions.

</details>

## Indexing

<img src="https://opentextbc.ca/dbdesign01/wp-content/uploads/sites/11/2014/08/MemFormAug2014.jpg" alt="An example database from Database Design 2nd Ed by Watt and Eng">

Image: an example database from Database Design, 2nd Ed., by Watt and Eng (opentextbc.ca).

<a title="Jorge Stolfi, Public domain, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Hash_table_4_1_1_0_0_1_0_LL.svg"><img width="256" alt="Hash table 4 1 1 0 0 1 0 LL" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Hash_table_4_1_1_0_0_1_0_LL.svg"></a>

Image: Jorge Stolfi, public domain, via Wikimedia Commons.

**Discuss:**

1. What are some strategies you might use to allow a person to look up the location of a record in a database more quickly than by linear search?
2. Can you have more than one index on the same table? What might this mean?
3. Given a person's name, how might you use a hash table to quickly identify the row that contains the corresponding record?
4. How might you change the hash if you wanted to search by date of birth rather than by name?
5. If the hash table is not big enough to hold every possible record hash, what could happen? What would the drawback be?
6. Some indices allow `O(1)` constant time lookups, while others are `O(log n)` logarithmic time lookups in the number of records `n`. What might you speculate is the underlying data structure used to create an index?

**Do:** Start with question 3. Write the steps to find "Alex" in a table of 1,000 names, first by scanning, then by hashing the name. Count how many rows each approach touches.

<details><summary>Speaker notes</summary>

Work the questions in order and stop after each one for a few ideas. Question 1 gets the most answers, and question 6 is the stretch question. Hold the code for the next slide until teams have tried their own description.

</details>

## A Hash Index in Python

We can use hashing to look up a record's location in constant `O(1)` time. We store the hash table in the datastore along with the records. This code uses Python's `pickle` module to save and load the index, and `hashlib` to hash each key.

<!-- run: id=cs377-activity-rds-2 viz=env -->
```python
import os
import pickle
import hashlib

class HashIndex:

    def __init__(self, file_name):
        self.file_name = file_name
        self.index = {}
        if os.path.exists(self.file_name):
            self._load()

    def _load(self):
        with open(self.file_name, 'rb') as f:
            self.index = pickle.load(f)

    def _save(self):
        with open(self.file_name, 'wb') as f:
            pickle.dump(self.index, f)

    def add(self, key, value):
        hash_key = self._hash(key)
        self.index[hash_key] = value
        self._save()

    def get(self, key):
        hash_key = self._hash(key)
        return self.index.get(hash_key)

    def _hash(self, key):
        return hashlib.sha256(key.encode()).hexdigest()


# Usage
index = HashIndex('index.bin')
index.add('key1', 'value1')
print(index.get('key1'))  # Outputs: value1
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-rds-2)

`HashIndex` is a hash-based index stored in a binary file. The `add` method adds a key-value pair, and `get` retrieves a value by its key. `_hash` computes the SHA-256 hash of a key, and `_load` and `_save` read and write the index file.

**Discuss:** Which method would you call on every lookup, and which only when the index changes?

**Do:** Run the example. Then add a second key, `'key2'`, with its own value, and read both back. Check that `get('missing')` returns `None`.

<details><summary>Speaker notes</summary>

Walk the class through `add` and `get` top to bottom. Point out that `_save` runs on every add, which is simple but slow for many records, and ask them what a real database would do instead.

</details>

## RDS in Python

Python has several libraries for working with relational databases. `sqlite3` is built in:

```python
import sqlite3

# Connect to an existing SQLite database or create a new one
conn = sqlite3.connect('database.db')

# Create a cursor object to execute SQL statements
cursor = conn.cursor()

# Execute SQL statements
cursor.execute('CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)')

# Commit changes and close the connection
conn.commit()
conn.close()
```

SQLAlchemy is a SQL toolkit that maps tables to Python classes:

```python
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Define a model
Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'
  
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)

# Connect to the database
engine = create_engine('sqlite:///database.db')
Session = sessionmaker(bind=engine)
session = Session()

# Create a new student
new_student = Student(name='John Doe', age=20)
session.add(new_student)
session.commit()

# Retrieve all students
students = session.query(Student).all()
for student in students:
    print(student.name, student.age)

# Close the session
session.close()
```

**Discuss:** Which line in each program declares the primary key?

**Do:** Run the `sqlite3` program first. Then run the SQLAlchemy one, which adds a student to the table the first program created.

<details><summary>Speaker notes</summary>

We use SQLAlchemy properly in a later session. For today, just notice that the same table comes from SQL text in one and from a class in the other. The SQLAlchemy program expects the `students` table to exist already, which is why the `sqlite3` program runs first.

</details>

## ACID and BASE, and the CAP Theorem

<a title="Ashish.rana44, CC BY-SA 4.0 &lt;https://creativecommons.org/licenses/by-sa/4.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:CAP_theorem.png"><img width="256" alt="CAP theorem" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/CAP_theorem.png"></a>

Image: Ashish.rana44, CC BY-SA 4.0, via Wikimedia Commons.

| ACID | BASE |
|---|---|
| Atomic | Basically Available |
| Consistent | Soft State |
| Isolated | Eventual Consistency |
| Durable | |

**Discuss:** The CAP Theorem specifies the tradeoff between availability, consistency and partition tolerance. What do you think these mean?

**Discuss:** Why do you think it is not possible to achieve all three items in the CAP Theorem?

**Discuss:** How do the ACID and BASE models appear to balance these tradeoffs?

**Do:** Write your own one-line meaning for each of the three CAP words before the next slide.

<details><summary>Speaker notes</summary>

Collect guesses before moving on and write them on the board. The next slides give the formal definitions, and we compare them with the class's guesses.

</details>

## The CAP Theorem

The CAP theorem, also called Brewer's theorem, says a distributed data store cannot provide more than two of these three guarantees at once:

- **Consistency:** every read receives the most recent write or an error.
- **Availability:** every request receives a response, without a guarantee that it contains the most recent write.
- **Partition tolerance:** the system keeps working even when the network drops or delays any number of messages between nodes.

For relational databases, this matters because it explains the trade-offs when designing distributed systems. A database that must be highly available and partition-tolerant may have to give up consistency.

**Discuss:** How close were your one-line meanings?

**Do:** Fix any definition of yours that was off, in your own words.

<details><summary>Speaker notes</summary>

Compare with the guesses on the board. Stress that "pick two" only bites when the network actually splits, which is the case the theorem is about.

</details>

## ACID

ACID guarantees that database transactions are processed reliably:

- **Atomicity:** all operations in a unit of work complete, or the transaction is aborted at the failure point and the earlier operations are rolled back to their former state.
- **Consistency:** a transaction takes the database from one valid state to another. Any data written must satisfy all defined rules, including constraints, cascades, triggers and any combination of them.
- **Isolation:** running transactions at the same time leaves the database in the same state as running them one after another.
- **Durability:** once a transaction commits, it stays committed even if the system fails. This is usually done with a transaction log that can be replayed to rebuild the state right before the failure.

ACID properties give relational databases a safe environment where each transaction guarantees a valid database state.

**Discuss:** Which ACID property answers the shutdown question from the first slide?

**Do:** In one sentence, describe a bank transfer that violates atomicity.

<details><summary>Speaker notes</summary>

Revisit the shutdown question from the first slide here, and see whether teams want to change their answer. Keep the bank transfer short, because it returns in the trade-offs slide.

</details>

## BASE

BASE stands for Basically Available, Soft state, Eventually consistent. It is a design philosophy that prefers availability over consistency.

- **Basically Available:** the system guarantees availability, in the sense of the CAP theorem.
- **Soft state:** the state of the system can change over time, even without input, because of the eventual consistency model.
- **Eventually consistent:** the system becomes consistent over time, as long as it receives no input in the meantime.

BASE is often seen as the opposite of ACID. ACID aims for consistency at the end of each transaction. BASE allows the system to be inconsistent at times, but guarantees that it will eventually become consistent.

**Discuss:** What does "even without input" tell you about where data may still be moving?

**Do:** Complete the sentence: "A BASE system is willing to show an old value because ___."

<details><summary>Speaker notes</summary>

Contrast this directly with the ACID slide. Ask for the one-word difference in what each model gives up.

</details>

## ACID vs. BASE: Trade-offs

ACID and BASE are two approaches to managing data in a distributed system, and each has costs.

**ACID** gives a strict, predictable framework for transactions. In CAP terms, ACID databases often prioritize Consistency and Partition Tolerance (CP) over Availability. During a network partition, an ACID database might become unavailable so that all data stays consistent. The cost is that the system might not always be accessible.

**BASE** prioritizes Availability and Partition Tolerance (AP) over Consistency. During a network partition, a BASE system stays available but might not give you the most recent data. The cost is that consistency is not immediate, though it arrives over time.

**ACID-compliant databases** suit systems where consistency is critical. In a banking system, a transfer must deduct from one account and add to the other in a single atomic operation. If the system fails at any point, the transaction rolls back to protect data integrity.

**BASE-compliant databases** suit systems where availability matters more than immediate consistency. In a social media application like Twitter, users must be able to post and read at any time, even if updates take a moment to spread. If a user likes a tweet, it is acceptable for some users to see the new like count a little later, as long as the system stays available and the data becomes consistent.

The right choice depends on what the system needs. If consistency matters most, ACID fits. If high availability matters most, BASE fits.

**Discuss:** Would you use ACID or BASE for a class roster, a "likes" counter, and a course grade book? Defend each choice.

**Do:** Classify each of the three systems as CP or AP, and say what a user would notice during a network failure.

<details><summary>Speaker notes</summary>

There is no single right answer for the roster, so listen for the reason a team gives. Close by pointing at the next session, which starts writing queries against tables like these.

</details>

## What Is Next

You can now name the parts of an RDS, explain why an index speeds up lookups, and describe what ACID and BASE promise. Next, we build tables with keys and aggregate across them: [Aggregation in Relational Databases](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-rdsaggregating.md).

<details><summary>Speaker notes</summary>

Remind them to read the aggregation function documentation before class and to bring questions about keys.

</details>
