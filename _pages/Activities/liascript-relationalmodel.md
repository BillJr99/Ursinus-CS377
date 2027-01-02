<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-relationalmodel.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The Relational Data Model

The relational model describes data as tables, and a table is a mathematical object we can reason about. Today we state what a table is, and then use Python to talk to three database engines.

**By the end of today you can:**

- Express database table relationships through mathematical abstraction
- Describe the advantages and disadvantages of different database engines
- Connect to a database from Python and run a query

<details><summary>Speaker notes</summary>

Ask teams to keep their Database Tables lab open. Everything on the first slides applies to those tables.

</details>

## Tables, Keys and Relationships

The relational model comes from logic and set theory. It organizes data into tables, where each table represents an entity and each row represents one instance of it. A row is a record (also called a tuple), and a column is an attribute (a field).

- **Tables** have columns (attributes) and rows (records).
- **Keys** identify records. A primary key uniquely identifies a record in its table, and a foreign key refers to a record in another table.
- **Relationships** link tables with keys. The common ones are one-to-one, one-to-many and many-to-many.

**Discuss:** In your Database Tables lab, which columns are primary keys and which are foreign keys?

<details><summary>Speaker notes</summary>

If a team's lab has no foreign key yet, ask where one would go.

</details>

## Domains and Relations

<table style="border-collapse:collapse;border-spacing:0" class="tg"><thead><tr><th style="background-color:#000000;border-color:inherit;border-style:solid;border-width:1px;color:#ffffff;font-family:Arial, sans-serif;font-size:14px;font-weight:normal;overflow:hidden;padding:10px 5px;text-align:center;vertical-align:top;word-break:normal">FirstName</th><th style="background-color:#000000;border-color:inherit;border-style:solid;border-width:1px;color:#ffffff;font-family:Arial, sans-serif;font-size:14px;font-weight:normal;overflow:hidden;padding:10px 5px;text-align:center;vertical-align:top;word-break:normal">LastName</th><th style="background-color:#000000;border-color:inherit;border-style:solid;border-width:1px;color:#ffffff;font-family:Arial, sans-serif;font-size:14px;font-weight:normal;overflow:hidden;padding:10px 5px;text-align:center;vertical-align:top;word-break:normal">Age</th></tr></thead><tbody><tr><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Alex</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Smith</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">20</td></tr><tr><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Lee</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Jones</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">21</td></tr><tr><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Brian</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">McMullen</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">18</td></tr><tr><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Samantha</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Johnson</td><td style="border-color:inherit;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">22</td></tr><tr><td style="border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Lee</td><td style="border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">Jones</td><td style="border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;overflow:hidden;padding:10px 5px;text-align:left;vertical-align:top;word-break:normal">24</td></tr></tbody></table>

$FirstName \times LastName \times Age = \{(firstname, lastname, age) : firstname \in \{a-zA-Z\}+, lastname \in \{a-zA-Z\}+, age \in \mathbb{Z}^{+}\}$

**Discuss:** If the **domain** of the `Age` field is all positive numbers `Age > 0`, what is the domain of `FirstName`?

**Discuss:** Translate the cartesian product formula into your own words describing the nature of the table it defines.

**Discuss:** This table relation has degree 3. What do you think that means?

**Discuss:** Is it ever appropriate to have the same row in a table more than once? What is the alternative if such a situation is needed?

**Do:** Suppose you wish to track the history and provenance of a record. For example, if someone changes their name, a record of both names and the dates during which each name was valid would be included. Sketch the tables and fields you might add to do this.

<details><summary>Speaker notes</summary>

Do the formula last. Teams who have the domain question straight find the notation friendly. The history question comes back next time with a worked design.

</details>

## Talking to a Database from Python

To work with a relational database from Python, we use a library for the engine. All three engines below follow the same four-step pattern:

1. Connect to the database.
2. Make a cursor, and execute a SQL query on it.
3. Fetch the results.
4. Close the connection.

| Engine | Python library | Notes |
|--------|----------------|-------|
| MySQL | [PyMySQL](https://pypi.org/project/PyMySQL/) | A pure Python client for MySQL databases. |
| SQLite | [Sqlite3](https://docs.python.org/3/library/sqlite3.html) | Built in to Python. SQLite is a serverless, file-based engine that is easy to set up. |
| PostgreSQL | [psycopg2](https://www.tutorialspoint.com/postgresql/postgresql_python.htm) | A PostgreSQL adapter for Python, and a powerful, feature-rich open source system. |

**Discuss:** Which of the three engines needs a server running somewhere else, and which one is only a file?

<details><summary>Speaker notes</summary>

The three code slides look almost the same on purpose. Have teams spot the one line that differs from slide to slide.

</details>

## PyMySQL

[PyMySQL](https://pypi.org/project/PyMySQL/) is a pure Python client library for MySQL databases.

```python
import pymysql

# Connect to the MySQL database
connection = pymysql.connect(host='localhost', user='username', password='password', database='dbname')

# Execute a SQL query
cursor = connection.cursor()
cursor.execute("SELECT * FROM users")

# Fetch all records
results = cursor.fetchall()

# Close the connection
connection.close()
```

**Do:** Mark the four steps from the last slide on this program.

<details><summary>Speaker notes</summary>

The host, user, password and database are placeholders. Remind teams that a real password never goes in a file we commit.

</details>

## Sqlite3

[Sqlite3](https://docs.python.org/3/library/sqlite3.html) is a built-in Python library for SQLite databases. It lets Python programs read and write SQLite database files.

```python
import sqlite3

# Connect or create a SQLite database
connection = sqlite3.connect('database.db')

# Create a cursor object
cursor = connection.cursor()

# Execute a SQL query
cursor.execute("SELECT * FROM users")

# Fetch all records
results = cursor.fetchall()

# Close the connection
connection.close()
```

**Discuss:** What is different between this program and the PyMySQL one?

<details><summary>Speaker notes</summary>

There is no host, user or password here, because a SQLite database is just a file.

</details>

## PostgreSQL

[psycopg2](https://www.tutorialspoint.com/postgresql/postgresql_python.htm) is a PostgreSQL adapter for Python. It lets Python programs talk to PostgreSQL databases.

```python
import psycopg2

# Connect to the PostgreSQL database
connection = psycopg2.connect(host='localhost', user='username', password='password', database='dbname')

# Create a cursor object
cursor = connection.cursor()

# Execute a SQL query
cursor.execute("SELECT * FROM users")

# Fetch all records
results = cursor.fetchall()

# Close the connection
connection.close()
```

**Do:** Rewrite the query to select only the users from one department, and decide which of the three engines you would run it against.

<details><summary>Speaker notes</summary>

Name the pattern one more time: connect, cursor, execute, fetch, close.

</details>

## Wrap-Up

**Exit question (in your notebook):** What would make you choose SQLite over PostgreSQL for a project, and what would make you choose the opposite?

**After class:**

- Read the [Databases and SQL notebook](https://github.com/comptoolsres/Jupyter_content/blob/main/py4e_ch15_databases.ipynb).
- Next, [The Relational Data Model, Part 2](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-relationalmodel2.md): data provenance, and recursive SQL.

<details><summary>Speaker notes</summary>

Collect the exit questions. The Database Design lab is handed out today, so leave time for it.

</details>
