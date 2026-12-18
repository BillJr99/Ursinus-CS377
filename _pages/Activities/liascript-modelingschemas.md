<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-modelingschemas.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Data Modeling and Schemas

Before we build tables we decide what they should hold and how they connect. A data model is the plan, and a schema is the plan written down for a database.

**By the end of today you can:**

- Say when the relational, network or hierarchical model fits a use case
- Create a database schema in a standard format

<details><summary>Speaker notes</summary>

This is the vocabulary day for the Database Tables lab, which is due at this session. Have the tables from your own lab in mind, because teams will want to compare.

</details>

## Data Modeling

Data modeling is the process of structuring data so it represents the real-world things and relationships we care about. It gives everyone a clear picture of what the data must hold.

There are three kinds of data model, from broad to specific:

1. **Conceptual:** the high-level entities, their attributes and their relationships. It documents ideas, not implementation.
2. **Logical:** the conceptual model turned into tables, columns, relationships and constraints for a kind of database system (a DBMS).
3. **Physical:** how the logical model is built in one specific DBMS, with data types, indexes, partitions and storage details.

A good data model gives you:

- **Structural clarity:** a clear way to organize and understand the data.
- **Data integrity:** relationships and constraints that prevent inconsistencies and errors.
- **Efficient querying:** designs that make good use of indexes and partitions.
- **Scalability and flexibility:** a design that can adapt to new requirements without major restructuring or data loss.

**Discuss:** Which of the three kinds of model would you show to a customer who is not a programmer? Which would your database administrator need?

<details><summary>Speaker notes</summary>

Keep the conceptual model in your pocket for the ER activity in two weeks. Today the emphasis is on the logical model and the schema.

</details>

## Network and Hierarchical Models

Before the relational model, data was often organized as a network or a hierarchy. Both are still in use.

<img src="https://opentextbc.ca/wp-content/uploads/sites/11/2013/12/Network-data-model-300x244.jpg" alt="The Network Data Model from Database Design 2nd Ed by Watt and Eng">

<img src="https://opentextbc.ca/wp-content/uploads/sites/11/2013/12/Hierarchical-Data-Model-300x116.jpg" alt="The Hierarchical Data Model from Database Design 2nd Ed by Watt and Eng">

**Discuss:** What do edges (or vertices) represent in each model?

**Discuss:** Do these edges represent 1:1 or 1:many relationships?

**Discuss:** How might you implement each of these models using the traditional relational database model?

**Do:** Sketch a model of the student enrollment tables we made previously in the hierarchical model.

**Do:** Design tables and keys to represent the manager-employee hierarchical model.

<details><summary>Speaker notes</summary>

Walk the room while teams sketch. A tree has one parent per node, and a network does not, so check that the enrollment sketch makes a choice about which side is the parent.

</details>

## Schemas

A schema is the logical structure of a database: the tables, columns, relationships, constraints and other elements. There are three kinds:

1. **Physical schema:** how data is stored on disk, including file structures, indices and storage methods.
2. **Logical schema:** the structure at a higher level, independent of storage. It focuses on relationships and constraints between tables.
3. **External schema:** a subset of the logical schema, giving a view tailored to a user group or an application. It defines the tables and columns that user can reach.

Schemas give you:

- **Data organization:** a structured way to store and retrieve data.
- **Data security:** control over who can reach specific tables or columns.
- **Data consistency:** relationships and constraints that keep the data correct across the database.
- **Modularity and scalability:** you can change one part of the schema without touching the rest, and spread work across machines.

**Discuss:** An advisor and a registrar both use the student database. Why might each need a different external schema?

<details><summary>Speaker notes</summary>

The external schema is the one students tend to skip. A database view is its everyday form.

</details>

## Reading a Real Schema

<a title="Timo Tijhof, CC BY 4.0 &lt;https://creativecommons.org/licenses/by/4.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:MediaWiki_1.28.0_database_schema.svg"><img width="512" alt="MediaWiki 1.28.0 database schema" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/MediaWiki_1.28.0_database_schema.svg"></a>

**Do:** Draw lines between the foreign keys that you find and their primary keys.

**Discuss:** What do you notice about these lines, with respect to the clusters of tables?

**Discuss:** Which tables need to be modified to add a log message to the database? Do any records need to be modified elsewhere? How might you define **physical data independence** based on this idea?

**Discuss:** How might you define **logical independence** (independence within the schema itself), given our definition of physical independence?

<details><summary>Speaker notes</summary>

Print this diagram or put it on a second screen. Teams do best with a colored pen for each cluster of tables.

</details>

## Writing a Schema in Python

Python libraries can create a schema for us. SQLAlchemy is an Object-Relational Mapping (ORM) tool: it lets you work with a database using Python classes and objects, and it writes the SQL for you.

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

# Create a database engine
engine = create_engine('sqlite:///mydatabase.db', echo=True)

# Define the base class for data models
Base = declarative_base()

# Define a data model class
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

# Create the tables in the database
Base.metadata.create_all(engine)
```

This example defines a `User` model with a table name, column names and data types. The `create_all` method builds the matching table in the database named by the engine.

**Do:** Add a `Post` class with its own `id` and a column for the text of the post, then run `create_all` again.

For a free tool that draws a schema and writes the SQL for you, try [dbdiagram.io](https://dbdiagram.io/home), and read [Design DB Schema and Generate SQL Code with dbdiagram](https://dev.to/techschoolguru/design-db-schema-and-generate-sql-code-with-dbdiagram-io-4ko5).

<details><summary>Speaker notes</summary>

Point out that `echo=True` prints the SQL SQLAlchemy writes. Read it together, because it is the schema in the standard format the lab asks for.

</details>

## Wrap-Up

**Exit question (in your notebook):** Choose one table from your lab. Say which kind of schema (physical, logical or external) you have written so far, and what you would add to write the other two.

<details><summary>Speaker notes</summary>

Collect the exit questions. The relational model activity is coming up.

</details>
