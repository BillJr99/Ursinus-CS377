<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-modelingnormalization.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Data Modeling and Normalization

Normalization is how we take a table that repeats itself and split it into tables that say each thing once. We start with the notation for dependencies, then walk a table through first, second and third normal form.

**By the end of today you can:**

- Model database dependencies with a formal notation
- Normalize a schema to first, second and third normal form

<details><summary>Speaker notes</summary>

The anomalies from the join activity are the motivation. Ask teams to recall one of them as you start.

</details>

## Determinants and Dependents

$SSN \longrightarrow Name$

$SSN, PhoneNumber \longrightarrow Name, PhoneNumber$

$SSN \longrightarrow Name$, $Name \longrightarrow Address$

An arrow reads "determines": if you know the left side, you can look up the right side.

**Discuss:** What is the **determinant** attribute and the **dependent** attribute above? In other words, if you know the determinant, you can look up the dependent value?

**Discuss:** What determinant / dependent relationships can you find from the data schema in the [ER Modeling Activity](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-ermodel.md)?

**Discuss:** Is a primary key a determinant or a dependent? How about records with a foreign key?

**Discuss:** Describe, in your own words, the axiom of augmentation from the second rule above.

**Do:** The `Phone Number` field should not be part of the primary key; how can we break up this relationship to create a normalized schema?

**Do:** Describe the axiom of transitivity, showing that `Address` ultimately depends upon `SSN` from the third relationship above.

<details><summary>Speaker notes</summary>

Read each arrow aloud as "determines" for the first minute. Teams who can say the sentence usually find the determinant quickly.

</details>

## What Normalization Is For

Normalization organizes a database so that each table is about one specific topic, with only supporting topics included. The purpose is to:

1. Eliminate redundant data
2. Ensure data dependencies make sense

Each attribute should depend only on the table's primary key, not on another non-key attribute. This cuts duplication, keeps data consistent and reduces update anomalies.

There are three common forms: first, second and third normal form (1NF, 2NF and 3NF). There are stricter ones as well. The tables on the next slides are shown at a high level, so we can see how tables, relationships and keys should be organized at each level.

<img src="https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/images/unnormalized.png" alt="Unnormalized data schema from https://en.wikipedia.org/wiki/Database_normalization under a Creative Commons Attribution-ShareAlike License">

There are many normal forms, and you have been following **unnormalized form** already because you incorporate a primary key in your tables! We will explore first, second, and third normal forms.

<details><summary>Speaker notes</summary>

The picture is the starting table for the exercises on the next slides. Give teams a moment to read it before anyone says what is wrong.

</details>

## First Normal Form (1NF)

For a table to be in First Normal Form, it should follow these four rules:

1. It should only have single (atomic) valued attributes and columns.
2. Values stored in a column should be of the same domain.
3. All the columns in a table should have unique names.
4. The order in which data is stored does not matter.

**Do:** The table in the picture contains multiple values within one column (`Subject`). Normalize it to 1NF by re-designing the schema to make Subject a dependency in another table, and thus make the `Subject` value **atomic** (singular valued).

**Do:** Suppose you have a table with a person's entire postal address in a single column. How would you normalize this to 1NF?

<details><summary>Speaker notes</summary>

The address question has more than one reasonable answer. Compare two teams' column choices.

</details>

## 1NF Example

The original table (not normalized):

| Order_ID | Product_ID | Product_Name | Customer_ID | Customer_Name | Country | Country_Code |
|----------|------------|--------------|-------------|---------------|---------|--------------|
| 1        | 101        | Product1     | 201         | Alice         | USA     | +1           |
| 2        | 102        | Product2     | 202         | Bob           | UK      | +44          |
| 3        | 103        | Product3     | 201         | Alice         | USA     | +1           |

After applying 1NF:

**Orders**

| Order_ID | Product_ID | Customer_ID |
|----------|------------|-------------|
| 1        | 101        | 201         |
| 2        | 102        | 202         |
| 3        | 103        | 201         |

**Products**

| Product_ID | Product_Name |
|------------|--------------|
| 101        | Product1     |
| 102        | Product2     |
| 103        | Product3     |

**Customers**

| Customer_ID | Customer_Name | Country |
|-------------|---------------|---------|
| 201         | Alice         | USA     |
| 202         | Bob           | UK      |

**Discuss:** Alice appears twice in the original table. What would you have to do to change her country there, and what do you do now?

<details><summary>Speaker notes</summary>

Connect this to the update anomaly from the join activity.

</details>

## Second Normal Form (2NF)

For a table to be in Second Normal Form:

1. It should be in First Normal Form.
2. It should not have a partial dependency.

A partial dependency occurs when a non-prime attribute (an attribute that doesn't belong to any candidate key) depends on only a part of a candidate key.

In this example, the three tables from the 1NF step already have no partial dependency, so they stay the same: `Orders`, `Products` and `Customers`.

**Do:** Find the composite primary key of the table in the picture. To establish 2NF, establish a single column primary key: move the composite key columns into their own table that you can link via a foreign key.

<details><summary>Speaker notes</summary>

Ask teams to say which key column each non-key column depends on. Partial dependencies show up when one non-key column follows only half the key.

</details>

## Third Normal Form (3NF)

A table is in Third Normal Form when:

1. It is in Second Normal Form.
2. It does not have a transitive dependency.

A transitive dependency occurs when a non-prime attribute depends on another non-prime attribute.

After applying 3NF, the first three tables are unchanged, and a fourth one holds the country codes:

**Countries**

| Country | Country_Code |
|---------|--------------|
| USA     | +1           |
| UK      | +44          |

**Do:** To establish 3NF in the picture's table, identify any transitive dependencies, and create separate tables for each group of related columns. This way, no non-key field values depend on one another within the same table.

**Discuss:** In the original table, which column depends on another non-key column?

<details><summary>Speaker notes</summary>

Have teams look for the same pattern in the picture's table, after they find it here.

</details>

## Building the 3NF Tables in Python

This program creates the four tables above in SQLite and inserts the data.

```python
import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect('orders.db')

# Create a cursor object
c = conn.cursor()

# Create table Orders
c.execute('''
    CREATE TABLE Orders(
        Order_ID INT PRIMARY KEY NOT NULL,
        Product_ID INT NOT NULL,
        Customer_ID INT NOT NULL);
''')

# Create table Products
c.execute('''
    CREATE TABLE Products(
        Product_ID INT PRIMARY KEY NOT NULL,
        Product_Name TEXT NOT NULL);
''')

# Create table Customers
c.execute('''
    CREATE TABLE Customers(
        Customer_ID INT PRIMARY KEY NOT NULL,
        Customer_Name TEXT NOT NULL,
        Country TEXT NOT NULL);
''')

# Create table Countries
c.execute('''
    CREATE TABLE Countries(
        Country TEXT PRIMARY KEY NOT NULL,
        Country_Code TEXT NOT NULL);
''')

# Insert data into Orders table
orders = [(1, 101, 201), (2, 102, 202), (3, 103, 201)]
c.executemany('INSERT INTO Orders VALUES (?,?,?)', orders)

# Insert data into Products table
products = [(101, 'Product1'), (102, 'Product2'), (103, 'Product3')]
c.executemany('INSERT INTO Products VALUES (?,?)', products)

# Insert data into Customers table
customers = [(201, 'Alice', 'USA'), (202, 'Bob', 'UK')]
c.executemany('INSERT INTO Customers VALUES (?,?,?)', customers)

# Insert data into Countries table
countries = [('USA', '+1'), ('UK', '+44')]
c.executemany('INSERT INTO Countries VALUES (?,?)', countries)

# Commit the transaction
conn.commit()

# Close the connection
conn.close()
```

**Do:** Run the program, then write a query that joins `Orders`, `Customers` and `Countries` to list each order with the customer's name and the country code.

<details><summary>Speaker notes</summary>

Remind teams to delete `orders.db` before a second run, or the `CREATE TABLE` statements will fail.

</details>

## Entities in Python

We can define entities, relationships and attributes with Python classes in SQLAlchemy, and then create the tables from them.

```python
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

engine = create_engine('sqlite://')
Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author_id = Column(Integer, ForeignKey('authors.id'))
    author = relationship('Author', backref='books')

class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('books.id'))
    book = relationship('Book')

class Customer(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    order_id = Column(Integer, ForeignKey('orders.id'))
    order = relationship('Order')

# Create tables and relationships
Base.metadata.create_all(engine)
```

The program defines `Author`, `Book`, `Order` and `Customer` as classes. Foreign keys define the relationships between them, and SQLAlchemy builds the associations.

**Discuss:** Which of these classes would be a kernel, and which would depend on another to exist?

<details><summary>Speaker notes</summary>

Connect this back to the ER activity's vocabulary.

</details>

## Beyond Third Normal Form

**Discuss:** Sixth normal form (6NF) states that each row contains a primary key and just one additional column! What is the major drawback that precludes 6NF in practice? What benefit might be obtained if 6NF were achieved?

<details><summary>Speaker notes</summary>

Let teams argue it out before you say anything.

</details>

## Wrap-Up

**Exit question (in your notebook):** Take one table from your Database Programming assignment and say which normal form it is in, and why.

<details><summary>Speaker notes</summary>

Collect the exit questions. Teams that disagree about a table's form are a good start for the next session.

</details>
