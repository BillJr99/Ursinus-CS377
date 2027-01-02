<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-rdsaggregating2.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Aggregation in SQL

Last time we drew students, courses and enrollments on paper. Today we build those same tables in SQL and ask the database the questions we answered by hand.

**By the end of today you can:**

- Explain how primary and foreign keys work in a database
- Aggregate records across multiple tables with referential keys
- Express basic queries in SQL (the Structured Query Language)

<details><summary>Speaker notes</summary>

Have the three-table drawing from last time out. Everything in the code today is a line-by-line copy of that drawing, so students should be able to point at a statement and say which part of the drawing it is.

</details>

## Creating Tables and Inserting Records

<!-- run: id=cs377-activity-rdsaggregating2-1 viz=sql -->
```sql
PRAGMA foreign_keys = ON; -- Enforce foreign key constraints

-- Students Table
CREATE TABLE STUDENTS (
    ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
    FirstName TEXT NOT NULL, 
    LastName TEXT NOT NULL, 
    Age INTEGER
);

INSERT INTO STUDENTS (FirstName, LastName, Age) VALUES ("Alex", "Smith", 20);
INSERT INTO STUDENTS (FirstName, LastName, Age) VALUES ("Lee", "Jones", 21);
INSERT INTO STUDENTS (FirstName, LastName, Age) VALUES ("Brian", "McMullen", 18);
INSERT INTO STUDENTS (FirstName, LastName, Age) VALUES ("Samantha", "Johnson", 22);
INSERT INTO STUDENTS (FirstName, LastName, Age) VALUES ("Lee", "Jones", 24);

-- Courses Table
CREATE TABLE COURSES (
  ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
  CourseNum TEXT NOT NULL, 
  CourseName TEXT NOT NULL
);

INSERT INTO COURSES (CourseNum, CourseName) VALUES ("CS377", "Database Design");
INSERT INTO COURSES (CourseNum, CourseName) VALUES ("CS173", "Intro to Computer Science");
INSERT INTO COURSES (CourseNum, CourseName) VALUES ("CS174", "Object Oriented Programming");
INSERT INTO COURSES (CourseNum, CourseName) VALUES ("CS275", "Software Engineering");

-- Try it out
SELECT * FROM STUDENTS;
SELECT * FROM COURSES;

-- Link the Tables Together with Primary and Foreign Keys
CREATE TABLE ENROLLMENTS (
  ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
  StudentID INTEGER NOT NULL, 
  CourseID INTEGER NOT NULL, 
  FOREIGN KEY(StudentID) REFERENCES STUDENTS(ID), 
  FOREIGN KEY(CourseID) REFERENCES COURSES(ID)
);

INSERT INTO ENROLLMENTS(StudentID, CourseID) VALUES (1, 1);
INSERT INTO ENROLLMENTS(StudentID, CourseID) VALUES (2, 1);
INSERT INTO ENROLLMENTS(StudentID, CourseID) VALUES (3, 2);

SELECT * FROM ENROLLMENTS;        
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-rdsaggregating2-1)

**Discuss:** Which statements create tables, and which statements insert records into tables?

**Discuss:** What is unique about the `ID` columns? What does `AUTOINCREMENT` mean?

**Discuss:** What are the values of the `STUDENTS` and `COURSES` tables?

**Do:** Before you run anything, write down the five rows you expect in `STUDENTS`. Then run the code and compare.

<details><summary>Speaker notes</summary>

Read the code in three chunks: students, courses, enrollments. Ask teams to point to the line that is the foreign key and to the line in last class's drawing that matches it. Do not give the table values until teams have written their own.

</details>

<details><summary>Check your table values</summary>

`SELECT * FROM STUDENTS` returns five rows: `(1, Alex, Smith, 20)`, `(2, Lee, Jones, 21)`, `(3, Brian, McMullen, 18)`, `(4, Samantha, Johnson, 22)` and `(5, Lee, Jones, 24)`.

`SELECT * FROM COURSES` returns four rows: `(1, CS377, Database Design)`, `(2, CS173, Intro to Computer Science)`, `(3, CS174, Object Oriented Programming)` and `(4, CS275, Software Engineering)`.

`SELECT * FROM ENROLLMENTS` returns three rows: `(1, 1, 1)`, `(2, 2, 1)` and `(3, 3, 2)`.

</details>

## Joining, Aggregating, Grouping and Sorting

<!-- run: id=cs377-activity-rdsaggregating2-2 viz=sql setup=cs377-activity-rdsaggregating2-1 -->
```sql
-- These use the table created by the statements above...
-- You can paste that code together to run everything at once
-- Join
SELECT * FROM ENROLLMENTS 
  INNER JOIN STUDENTS
    ON STUDENTS.ID = ENROLLMENTS.StudentID
  INNER JOIN COURSES
    ON COURSES.ID = ENROLLMENTS.CourseID;

-- Aggregation
SELECT 
  COUNT(ENROLLMENTS.ID) AS NumStudents, 
  AVG(STUDENTS.Age) AS AvgAge 
FROM ENROLLMENTS
  INNER JOIN STUDENTS
    ON STUDENTS.ID = ENROLLMENTS.StudentID
  INNER JOIN COURSES
    ON COURSES.ID = ENROLLMENTS.CourseID
WHERE COURSES.CourseNum = "CS377";

-- Group and Sort
SELECT 
  COUNT(ENROLLMENTS.ID) AS NumStudents, 
  AVG(STUDENTS.Age) AS AvgAge,
  CourseNum
FROM ENROLLMENTS
  INNER JOIN STUDENTS
    ON STUDENTS.ID = ENROLLMENTS.StudentID
  INNER JOIN COURSES
    ON COURSES.ID = ENROLLMENTS.CourseID
GROUP BY CourseNum
ORDER BY NumStudents DESC;        
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-rdsaggregating2-2)

<iframe title="SQL Aggregation Example"
  height="600px"
  width="100%"
  src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FSql-AggregationExample.zip&title=SQL%20Aggregation%20Example"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:** What is being used to create **aggregated** calculated columns, like the average of a column?

**Discuss:** What clause gives a column a custom name?

**Discuss:** How do you think you sort by the average age of the students in each class in ascending order?

**Discuss:** What do you think the `INNER JOIN` keyword does, and what does the resulting table look like?

**Do:** Sentence starter: "An `INNER JOIN` keeps a row only when ___ in both tables." Finish it, then run the first query to check.

**Do:** Modify the SQL above to incorporate the revisions the class recommended.

**Do:** Select all data from the `sqlite_master` table and the `sqlite_sequence` table. What do you think these contain?

**Discuss:** How might you update or delete records in these tables? What should you be careful of when deleting records?

<details><summary>Speaker notes</summary>

Run the three queries one at a time and read each result aloud before the next. Teams change one thing at a time, such as the course number in the `WHERE` clause, and say what they expect before running it.

</details>

<details><summary>Check the three results</summary>

The join returns three rows, each with the enrollment, student and course columns side by side.

The aggregation returns `NumStudents` 2 and `AvgAge` 20.5, which is the average of Alex (20) and Lee (21).

The grouped query returns `(2, 20.5, CS377)` first, then `(1, 18.0, CS173)`.

</details>

## Inserting with SQL Subqueries

<!-- run: id=cs377-activity-rdsaggregating2-3 viz=sql setup=cs377-activity-rdsaggregating2-1 -->
```sql
INSERT INTO ENROLLMENTS(StudentID, CourseID) VALUES (
  (SELECT ID FROM STUDENTS WHERE FirstName="Alex" AND LastName="Smith"), 
  (SELECT ID FROM COURSES WHERE CourseNum="CS377")
);
INSERT INTO ENROLLMENTS(StudentID, CourseID) VALUES (
  (SELECT ID FROM STUDENTS WHERE FirstName="Lee" AND LastName="Jones"), 
  (SELECT ID FROM COURSES WHERE CourseNum="CS377")
);
INSERT INTO ENROLLMENTS(StudentID, CourseID) VALUES (
  (SELECT ID FROM STUDENTS WHERE FirstName="Brian" AND LastName="McMullen"), 
  (SELECT ID FROM COURSES WHERE CourseNum="CS173")
);       
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-rdsaggregating2-3)

<iframe title="SQL Aggregation Subquery Example"
  height="600px"
  width="100%"
  src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FSql-AggregationSubqueryExample.zip&title=SQL%20Aggregation%20Subquery%20Example"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:** What values are being inserted into the `ENROLLMENTS` table, and how?

**Do:** Run the three inserts after the first example, then run `SELECT * FROM ENROLLMENTS;` and count the rows.

<details><summary>Speaker notes</summary>

The point is that we write names while the database stores keys. Ask which part of each `INSERT` is the lookup. The inserts run on top of the three enrollments we already had, so the table grows rather than being replaced.

</details>

## Aggregation Functions

Aggregation functions do a calculation on many rows of one column and return a single value.

`COUNT()` returns the number of rows that match a criterion:

```sql
SELECT COUNT(column_name)
FROM table_name
WHERE condition;
```

`SUM()` returns the total of a numeric column:

```sql
SELECT SUM(column_name)
FROM table_name
WHERE condition;
```

`AVG()` returns the average of a numeric column:

```sql
SELECT AVG(column_name)
FROM table_name
WHERE condition;
```

`MIN()` and `MAX()` return the smallest and largest value of the selected column:

```sql
SELECT MIN(column_name)
FROM table_name
WHERE condition;

SELECT MAX(column_name)
FROM table_name
WHERE condition;
```

`GROUP BY` groups the result by one or more columns, and is often paired with an aggregate function:

```sql
SELECT column_name, aggregate_function(column_name)
FROM table_name
WHERE condition
GROUP BY column_name;
```

`HAVING` filters groups after they are formed. It exists because `WHERE` cannot be used with aggregate functions, and it usually goes with `GROUP BY`:

```sql
SELECT column_name, aggregate_function(column_name)
FROM table_name
WHERE condition
GROUP BY column_name
HAVING aggregate_function(column_name) condition;
```

**Discuss:** Which of these would you use to list only the courses with more than one student?

**Do:** Write that query against the tables you built, then run it.

<details><summary>Speaker notes</summary>

This is the reference slide. Point at the one difference between `WHERE` and `HAVING`: one filters rows before grouping, the other filters groups after.

</details>

## Subqueries

A subquery is a query nested inside a larger query. It can appear in a `SELECT`, `FROM` or `WHERE` clause, and inside a `SELECT`, `INSERT`, `UPDATE` or `DELETE` statement, or inside another subquery.

```sql
SELECT column_name
FROM table_name
WHERE column_name = (SELECT column_name FROM table_name WHERE condition);
```

More examples of subqueries:

- [CSE 344: Introduction to Data Management](https://github.com/ldfaiztt/CSE344/blob/c765a2b62d1688c423c3acd8064c46e54f8b6460/lecture07-sql-subqueries-additional-examples.sql)
- [SQL_use_case_chinook_db](https://github.com/alzaia/SQL_use_case_chinook_db/blob/f753bf346378baaf133a47c217d04b535bfccd16/SQLite_Chinook_code/03_sql_subqueries_and_joins.sql)

**Discuss:** Where in the subquery example from the last slide did you see one of these?

**Do:** Write a query that finds the students enrolled in CS377 without using `JOIN`.

<details><summary>Speaker notes</summary>

Link this back to the inserts in the previous example. We meet subqueries again in the SQL session, so a first try is enough today.

</details>

## Joins

A `JOIN` clause combines rows from two or more tables based on a related column between them.

`INNER JOIN` selects records that have matching values in both tables:

```sql
SELECT column_name(s)
FROM table1
INNER JOIN table2
ON table1.column_name = table2.column_name;
```

`LEFT (OUTER) JOIN` returns all records from the left table (`table1`) and the matched records from the right table (`table2`). The result is `NULL` on the right side if there is no match:

```sql
SELECT column_name(s)
FROM table1
LEFT JOIN table2
ON table1.column_name = table2.column_name;
```

`RIGHT (OUTER) JOIN` returns all records from the right table (`table2`) and the matched records from the left table (`table1`). The result is `NULL` on the left side when there is no match:

```sql
SELECT column_name(s)
FROM table1
RIGHT JOIN table2
ON table1.column_name = table2.column_name;
```

`FULL (OUTER) JOIN` returns all records when there is a match in either the left (`table1`) or right (`table2`) table:

```sql
SELECT column_name(s)
FROM table1
FULL OUTER JOIN table2
ON table1.column_name = table2.column_name;
```

More examples of joins: [SQL_use_case_chinook_db](https://github.com/alzaia/SQL_use_case_chinook_db/blob/f753bf346378baaf133a47c217d04b535bfccd16/SQLite_Chinook_code/03_sql_subqueries_and_joins.sql).

**Discuss:** Using the three enrollments from the first example, which courses would appear in a `LEFT JOIN` from `COURSES` to `ENROLLMENTS` but not in an `INNER JOIN`?

**Do:** Run that `LEFT JOIN` and look for the `NULL` values in the result.

<details><summary>Speaker notes</summary>

Draw two overlapping circles and shade the part each join keeps. Teams work out which courses are missing on their own from the data.

</details>

## Data Cleansing

**Data cleansing**, also called data cleaning or data scrubbing, is the process of finding and correcting or removing corrupt, inaccurate, incomplete or irrelevant parts of a dataset. It is a crucial step in data preparation, because the quality of the data decides the quality of the insights and decisions we make from it.

Four common techniques:

1. **Removing duplicates.** Duplicates arise for many reasons and can skew analysis results.
2. **Handling missing values.** Ignore the record, fill the gap with a specific value or an average, or estimate it with a prediction model.
3. **Correcting data types.** A number recorded as a string must be converted before it works in calculations and comparisons.
4. **Correcting syntax and spelling.** Fix typos, capitalization errors and inconsistent spellings.

These SQL examples are generic, so you may need to adjust them for your own tables.

Removing duplicates:

```sql
DELETE FROM table_name
WHERE row_id NOT IN (
    SELECT MIN(row_id)
    FROM table_name
    GROUP BY column1, column2, ..., columnN
);
```

Handling missing values:

```sql
-- Filling missing values with a specific value
UPDATE table_name
SET column_name = 'value'
WHERE column_name IS NULL;

-- Filling missing values with an average
UPDATE table_name
SET column_name = (
    SELECT AVG(column_name) 
    FROM table_name
)
WHERE column_name IS NULL;
```

Correcting a data type:

```sql
-- Changing data type from string to integer
ALTER TABLE table_name
ALTER COLUMN column_name TYPE INT USING column_name::integer;
```

Correcting a typo:

```sql
-- Correcting a typo
UPDATE table_name
SET column_name = REPLACE(column_name, 'incorrect', 'correct')
WHERE column_name LIKE '%incorrect%';
```

Data cleansing is an iterative process, and it often needs a deep understanding of the data. Always back up your data before you cleanse it.

**Discuss:** Which cleansing technique fits the two Lee Jones rows in our `STUDENTS` table, and why is it risky to apply it blindly?

**Do:** List the data problems you can spot in your own Students table design. Pick one technique for each.

<details><summary>Speaker notes</summary>

Stress the backup advice, since every statement on this slide changes data.

</details>

## Further Reading

- [Database Introduction](https://comptoolsres.github.io/Database_Introduction.html)
- [Sqlite Aggregating Functions](https://www.sqlite.org/lang_aggfunc.html)

<details><summary>Speaker notes</summary>

The SQLite function page is the one to keep open while you work on the lab.

</details>
