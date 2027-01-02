<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-relationalmodel2.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# The Relational Data Model, Part 2

Real data changes: people move, change names and switch insurance. Today we design tables that remember their history, then write a recursive query in SQL.

**By the end of today you can:**

- Implement a database schema in code, with libraries and database engines
- Describe and implement strategies for data provenance
- Write recursive queries in pure SQL

<details><summary>Speaker notes</summary>

This continues [The Relational Data Model](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-relationalmodel.md). The Part 1 question about tracking a name change is the thread through the first half.

</details>

## One Program, Two Engines

These two programs implement the same database, one for SQLite and one for MySQL:

- [The SQLite version](https://gist.github.com/BillJr99/53c92b77f465ba1f7259beeec31f50cb)
- [The MySQL version](https://gist.github.com/BillJr99/138231874d9d1c00bab4d20d1ff4267e)

<iframe title="SQLite Recursive Example" height="600px" width="100%" src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FSqliteRecursiveExample.zip&title=SQLite%20Recursive%20Example" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

**Do:** Sketch the database schema implemented with the two programs (they are the same!).

**Discuss:** What basic aggregation operations can you find in each program?

**Discuss:** Why do you think there are two versions of this program, one for the Sqlite database engine, and one for the MySQL database engine?

<details><summary>Speaker notes</summary>

Give teams time to open the gists. The embedded viewer above has the SQLite example we return to at the end.

</details>

## Data Provenance: Date Stamps and Users

Data provenance means tracking where your data came from, how it moves and how it changes. It supports auditing, compliance and data integrity.

To track changes over time, add date stamps and user history columns:

```sql
CREATE TABLE example_table (
    id INT PRIMARY KEY,
    data VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by VARCHAR(255),
    updated_by VARCHAR(255)
);
```

- `created_at` is the timestamp when the record was created.
- `updated_at` is the timestamp when the record was last updated.
- `created_by` is the user who created the record.
- `updated_by` is the user who last updated the record.

When you insert or update, include the user making the change:

```sql
INSERT INTO example_table (id, data, created_by, updated_by) VALUES (1, 'example', 'user1', 'user1');
UPDATE example_table SET data = 'new data', updated_by = 'user2' WHERE id = 1;
```

**Do:** Run these statements in MySQL, and look at the row after each one.

<details><summary>Speaker notes</summary>

`ON UPDATE CURRENT_TIMESTAMP` is MySQL syntax. SQLite gets the same effect from the triggers later in this deck.

</details>

## Soft Deletes

Instead of removing a record with a SQL `DELETE`, you can use a "soft delete". Add an `is_deleted` flag to the table:

```sql
ALTER TABLE example_table ADD COLUMN is_deleted BOOLEAN DEFAULT 0;
```

To "delete" a record, set the flag to 1:

```sql
UPDATE example_table SET is_deleted = 1 WHERE id = 1;
```

The record stays in the database, but you treat it as deleted. When you query, leave the "deleted" records out:

```sql
SELECT * FROM example_table WHERE is_deleted = 0;
```

This lets you recover "deleted" data and keeps a history of every change, including deletions. Remember the cost: "deleted" records still take up space and can slow queries.

**Discuss:** When would you not want to keep a deleted record, for example because of privacy rules?

<details><summary>Speaker notes</summary>

Soft deletes are a design trade-off, not a rule. Let teams argue both sides.

</details>

## Evolving Data: Medical Insurance

In health care, you must track changes in a person's insurance coverage over time. The design has two tables: `Person` holds information about individuals, and `Insurance` holds each person's coverage over time.

**Person**

| Column Name | Data Type | Description |
|-------------|-----------|-------------|
| person_id   | INT       | Unique identifier for each person. Primary Key. |
| first_name  | VARCHAR   | First name of the person. |
| last_name   | VARCHAR   | Last name of the person. |

**Insurance**

| Column Name | Data Type | Description |
|-------------|-----------|-------------|
| insurance_id   | INT       | Unique identifier for each insurance record. Primary Key. |
| person_id      | INT       | Identifier for the person. Foreign Key referencing Person.person_id. |
| insurance_provider | VARCHAR | Name of the insurance provider. |
| start_date    | DATE      | Start date of the insurance coverage. |
| end_date      | DATE      | End date of the insurance coverage. Null if the insurance is currently active. |

**Discuss:** Compare this design with the one you sketched in Part 1 for tracking a name change. What is the same?

<details><summary>Speaker notes</summary>

A row per period, with a start and an end, is the pattern. Have teams point at the foreign key and say what it connects.

</details>

## Creating the Tables

<!-- run: id=cs377-activity-relationalmodel2-1 viz=sql -->
```sql
CREATE TABLE Person (
    person_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    age INT,
    CHECK(age >= 0) -- what does this do?
);

CREATE TABLE Insurance (
    insurance_id INT PRIMARY KEY,
    person_id INT,
    insurance_provider VARCHAR(50),
    start_date DATE DEFAULT NOW,
    end_date DATE,
    FOREIGN KEY (person_id) REFERENCES Person(person_id)
);
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-relationalmodel2-1) <!-- code-viz link -->

**Discuss:** What does the `CHECK(age >= 0)` line do?

<details><summary>Speaker notes</summary>

Read the comment in the code aloud and let teams answer it before you move on.

</details>

## Inserting and Updating Data

Insert a person and a policy:

<!-- run: id=cs377-activity-relationalmodel2-2 viz=sql setup=cs377-activity-relationalmodel2-1 -->
```sql
INSERT INTO Person (person_id, first_name, last_name)
VALUES (1, 'John', 'Doe');

INSERT INTO Insurance (insurance_id, person_id, insurance_provider, start_date, end_date)
VALUES (1, 1, 'Provider A', '2022-01-01', '2022-12-31');
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-relationalmodel2-2) <!-- code-viz link -->

Then end the policy:

<!-- run: id=cs377-activity-relationalmodel2-3 viz=sql setup=cs377-activity-relationalmodel2-1,cs377-activity-relationalmodel2-2 -->
```sql
UPDATE Insurance
SET end_date = '2023-12-31'
WHERE insurance_id = 1;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-relationalmodel2-3) <!-- code-viz link -->

**Do:** Predict the contents of `Insurance` after the update, then run the three code blocks in order to check.

<details><summary>Speaker notes</summary>

The run ids on these blocks chain together, so the visualizer runs the earlier ones first.

</details>

## Transactions

A change to a person's coverage takes two steps: end the old row and start a new one. If only one step happens, the data is wrong. A transaction groups statements so that they all happen, or none do.

```sql
BEGIN TRANSACTION; -- what do you think this does?

UPDATE Insurance 
	SET end_date = current_timestamp()
	WHERE ID = (SELECT ID FROM Person WHERE last_name = "Smith");

INSERT INTO INSURANCE (PersonID, Provider) VALUES ((SELECT ID FROM Person WHERE last_name = "Smith"), "Acme Insurance");

COMMIT; -- ... and this?
```

**Discuss:** What do you think `BEGIN TRANSACTION` does? And `COMMIT`?

<details><summary>Speaker notes</summary>

The comments in the code ask the same questions. Teams should answer in terms of the two steps above.

</details>

## Querying the Current Coverage

To find a person's current active insurance coverage:

```sql
SELECT P.first_name, P.last_name, I.insurance_provider
FROM Person P
JOIN Insurance I ON P.person_id = I.person_id
WHERE I.end_date IS NULL;
```

**Discuss:** Why does the query test `end_date IS NULL`?

<details><summary>Speaker notes</summary>

Connect this to the design table two slides back, where the `end_date` description says when it is null.

</details>

## Triggers for Provenance and Referential Integrity

A trigger is SQL that the database runs for you when something changes. Here the triggers keep `Updated_At` current, and when a person is soft-deleted they end that person's insurance and mark it deleted too. The script below ends with a series of transactions and queries so you can watch them work.

```sql
.headers on -- view column headings on output

PRAGMA foreign_keys = ON; -- Enforce foreign key constraints

CREATE TABLE IF NOT EXISTS People (
	ID INTEGER PRIMARY KEY AUTOINCREMENT,
	FName TEXT,
	LName TEXT,
	Age INTEGER,
           Created_At DATETIME DEFAULT CURRENT_TIMESTAMP,
           Updated_At DATETIME DEFAULT CURRENT_TIMESTAMP,
           is_deleted INTEGER DEFAULT 0,
	CHECK(Age >= 0) -- what does this do to enforce the domain and range of values?
);

CREATE TABLE IF NOT EXISTS Insurance (
	ID INTEGER PRIMARY KEY AUTOINCREMENT,
	PersonID INTEGER,
	Provider TEXT,
	StartDate DATETIME DEFAULT current_timestamp,
	EndDate DATETIME DEFAULT NULL,
           Created_At DATETIME DEFAULT CURRENT_TIMESTAMP,
           Updated_At DATETIME DEFAULT CURRENT_TIMESTAMP,
           is_deleted INTEGER DEFAULT 0,
	FOREIGN KEY (PersonID) REFERENCES People(ID)
);

-- Triggers for Provenance
CREATE TRIGGER PersonUpdatedDate UPDATE OF FName, LName, Age ON People 
  BEGIN
    UPDATE People SET Updated_At = CURRENT_TIMESTAMP WHERE ID = old.ID;
  END;

CREATE TRIGGER InsuranceUpdatedDate UPDATE OF PersonID, Provider, EndDate, StartDate ON Insurance 
  BEGIN
    UPDATE Insurance SET Updated_At = CURRENT_TIMESTAMP WHERE ID = old.ID;
  END;

-- Trigger for Referential Integrity
CREATE TRIGGER PersonDeleted UPDATE OF is_deleted ON People
  BEGIN
    UPDATE Insurance SET is_deleted = 1 WHERE PersonID = old.ID;
    UPDATE Insurance SET EndDate = CURRENT_TIMESTAMP WHERE PersonID = old.ID AND EndDate IS NULL;
  END;

BEGIN TRANSACTION;
INSERT INTO People (FName, LName, Age) VALUES ("Bill", "Mongan", 41);
INSERT INTO Insurance (PersonID, Provider) VALUES (last_insert_rowid(), "Blue Cross");
COMMIT;

SELECT * FROM Insurance INNER JOIN People 
			ON Insurance.PersonID = People.ID
	WHERE FName = "Bill" 
	AND LName = "Mongan" 
	AND EndDate IS NULL;

-- Invalidate someone's insurance and give them a new policy
BEGIN TRANSACTION;

UPDATE Insurance 
	SET EndDate = CURRENT_TIMESTAMP
	WHERE ID = (SELECT ID FROM People WHERE LName = "Mongan");

INSERT INTO INSURANCE (PersonID, Provider) VALUES ((SELECT ID FROM People WHERE LName = "Mongan"), "Blue Shield");

COMMIT;

-- Delete Bill from People Table
UPDATE People SET is_deleted = 1 WHERE LName = "Mongan";

SELECT * FROM People WHERE is_deleted = 0;
SELECT * FROM Insurance;
```

In SQL, `NULL` means "unknown", so `EndDate = NULL` is never true, even for a row whose `EndDate` is empty. Use `EndDate IS NULL` to find the rows with no end date.

**Discuss:** What does `CHECK(Age >= 0)` do to enforce the domain and range of values?

**Do:** Run the script in the SQLite command line, and after each statement look at the rows in `People` and `Insurance`.

<details><summary>Speaker notes</summary>

Walk the script top to bottom: tables, triggers, then the transactions. Pause after the soft delete and ask what happened to the insurance row without anyone touching it.

</details>

## Recursive Queries

<iframe title="SQLite Recursive Example" height="600px" width="100%" src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FSqliteRecursiveExample.zip&title=SQLite%20Recursive%20Example" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

**Do:** Describe the recursive SQL query that prints a family tree in the SQL example above.

<details><summary>Speaker notes</summary>

Ask teams to find the two halves of the query: the one that starts the tree, and the one that repeats.

</details>

## Wrap-Up

**Exit question (in your notebook):** Choose one table in your own database design. Say which provenance columns it needs and whether you would soft-delete from it.

**After class:** Read about the libraries we used: [PyMySQL](https://pypi.org/project/PyMySQL/), [Sqlite3](https://docs.python.org/3/library/sqlite3.html) and [PostgreSQL](https://www.tutorialspoint.com/postgresql/postgresql_python.htm).

<details><summary>Speaker notes</summary>

Collect the exit questions. The Database Design lab is the place to use these ideas.

</details>
