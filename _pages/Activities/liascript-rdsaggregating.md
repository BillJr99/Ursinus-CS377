<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-rdsaggregating.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Aggregation in Relational Databases

A table with the same facts typed over and over is hard to keep correct. Keys let us store each fact once and look it up from everywhere else, and aggregation lets us ask questions across all the rows.

**By the end of today you can:**

- Explain how primary and foreign keys work in a database
- Aggregate records across multiple tables with referential keys

<details><summary>Speaker notes</summary>

Today is on paper. We draw tables, fix a bad design with keys, and then work out by hand how to answer a question across tables. Next class we write the same thing in SQL, so the hand-drawn design matters.

</details>

## Tables

| FirstName | LastName | Age |
|---|---|---|
| Alex | Smith | 20 |
| Lee | Jones | 21 |
| Brian | McMullen | 18 |
| Samantha | Johnson | 22 |
| Lee | Jones | 24 |

| CourseNum | CourseName |
|---|---|
| CS377 | Database Design |
| CS173 | Intro to Computer Science |
| CS174 | Object Oriented Programming |
| CS275 | Software Engineering |

**Discuss:** How might you compare database tables and records with software classes and objects?

**Discuss:** How can you differentiate between the two students named Lee?

**Discuss:** Not all cultures use "first" and "last" names. What might be a better choice for these column names?

**Do:** Fill in this sentence for the first table: "A table is like a class, a row is like a ___, and a column is like a ___."

<details><summary>Speaker notes</summary>

Give teams a minute for the class comparison, then take the two Lees. The pair of Lee Jones rows is deliberate: it sets up why we need a key. For the names question, we are listening for ideas, not one right word.

</details>

## Primary and Foreign Keys

| FirstName | LastName | Age | Course |
|---|---|---|---|
| Alex | Smith | 20 | CS377 Database Design |
| Lee | Jones | 21 | CS377 Database Design |
| Brian | McMullen | 18 | CS173 Intro to Computer Science |
| Samantha | Johnson | 22 | CS174 Object Oriented Programming |
| Lee | Jones | 24 | CS174 Object Oriented Programming |
| Lee | Jones | 21 | CS275 Software Engineering |

**Discuss:** What is unfortunate about the structure of these tables? What could we do to improve upon it?

**Do:** Copy the Students and Courses tables from the last slide onto paper and add a "serial number" column, a **primary key**, to each. Start with the numbers 1, 2, 3 and so on.

**Discuss:** Can you think of a way to identify courses without having to number them? What might a more "natural key" be?

**Discuss:** What disadvantage could arise from using the data itself (like "CS377") as a key, particularly if that data changes over time?

**Do:** Eliminate the redundant data in the combined table above. Replace each repeated value with a new column and row that holds the key you can look up in the corresponding table. This is called a **foreign key**.

Sentence starter: "Instead of writing the course name in each row, we store ___ and look it up in the ___ table."

<details><summary>Speaker notes</summary>

Let teams spot the repeated course names on their own before anyone names the problem. Do the primary keys first, then the natural key discussion, then the foreign key step. A tidy drawing of three tables, one linking students to courses, is the goal.

</details>

## Aggregation

| FirstName | LastName | Age | Course |
|---|---|---|---|
| Alex | Smith | 20 | CS377 Database Design |
| Lee | Jones | 21 | CS377 Database Design |
| Brian | McMullen | 18 | CS173 Intro to Computer Science |
| Samantha | Johnson | 22 | CS174 Object Oriented Programming |
| Lee | Jones | 24 | CS174 Object Oriented Programming |
| Lee | Jones | 21 | CS275 Software Engineering |

**Discuss:** Using your new table structure, describe an algorithm to determine the average age of students enrolled in CS377.

Sentence starter: "First, find ___ in the ___ table. Then, collect the ___ that match it in the ___ table. Finally, look up each ___ and ___ their ages."

**Discuss:** What other types of aggregation functions might be useful across these tables?

**Do:** Extend the course database to show enrollments in a particular semester. Once the class agrees on a design, draw out the tables and data, including the key values.

<details><summary>Speaker notes</summary>

Have teams use their own three-table drawing from the previous slide, not the combined table. When teams share, check that each step follows a key from one table to the next. The semester extension is open ended, so let the class vote on one design and draw it together.

</details>

## SQL Aggregating Functions

SQLite provides aggregating functions such as `COUNT`, `SUM`, `AVG`, `MIN` and `MAX`. They work on a column or an expression, and they let us calculate over a group of rows or the whole result set.

To count the records in a table:

```sql
SELECT COUNT(*) FROM table_name;
```

To compute the average value of a column:

```sql
SELECT AVG(column_name) FROM table_name;
```

**Discuss:** Which function would answer "how many students take CS377?" and which would answer "how old are they on average?"

**Do:** Write the two queries on paper, using the table and column names from your own three-table design.

<details><summary>Speaker notes</summary>

We only preview the syntax today. The join that connects the tables is next session's work, so do not worry if the queries on paper are incomplete.

</details>

## Aggregating in Python with pandas

Outside a database, pandas offers the same operations on a data file:

```python
import pandas as pd

# Load data from a CSV file
data = pd.read_csv('data.csv')

# Filtering data
filtered_data = data[data['age'] > 30]

# Aggregating data
aggregated_data = data.groupby('category').agg({'value': 'sum', 'count': 'mean'})
```

The first example keeps only the records where the age is greater than 30. The second groups the data by category, then sums the `value` column and averages the `count` column.

**Discuss:** Which line is the filter, and which is the aggregation?

**Do:** Say in words what each of the two results would hold, for a file of your own invention.

<details><summary>Speaker notes</summary>

This is a short side trip to show that the idea is not tied to SQL. Students do not need to run it today.

</details>

## Further Reading and What Is Next

- [Database Introduction](https://comptoolsres.github.io/Database_Introduction.html)
- [Sqlite Aggregating Functions](https://www.sqlite.org/lang_aggfunc.html)

Next, we turn the same tables into SQL: [SQL Aggregation, Joins and Subqueries](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-rdsaggregating2.md).

<details><summary>Speaker notes</summary>

Ask them to keep the three-table drawing, because the next deck builds exactly those tables.

</details>
