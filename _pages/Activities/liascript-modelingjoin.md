<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-modelingjoin.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Integrity and the SQL Join

Splitting data across tables keeps it correct, and a join puts it back together when we query. Today we find the anomalies that bad designs cause, and trace each kind of join by hand.

**By the end of today you can:**

- Model table joins
- Tell the different types of join apart
- Spot potential anomalies in a data schema
- Take steps to normalize a schema to avoid anomalies

<details><summary>Speaker notes</summary>

Data integrity means the data is accurate, consistent and reliable. The first half of today is about how a schema protects it, and the second half is the join that reassembles it. The Database Design lab is due today, so teams will have relevant designs fresh in mind.

</details>

## Relational Design

<img src="https://opentextbc.ca/wp-content/uploads/sites/11/2013/12/Bank-Accounts-1-300x197.jpg" alt="Bank Accounts Table from Database Design 2nd Ed by Watt and Eng">

**Discuss:** What data redundancies do you see in this table, and how can you fix each?

**Discuss:** How would you change the address of a bank? Remove a bank? Insert a new account at an existing bank, but with an updated address? These are **update anomalies**, **deletion anomalies**, and **insertion anomalies**.

**Do:** Design a schema that eliminates data redundancy in this table.

<details><summary>Speaker notes</summary>

Let teams discover the anomalies by trying each change on the picture. Name them only after teams have said what went wrong.

</details>

## Case Study

<img src="https://opentextbc.ca/wp-content/uploads/sites/11/2013/12/Ch-10-ProjectEmp-table.jpg" alt="Flawed Projects Table from Database Design 2nd Ed by Watt and Eng">

<img src="https://opentextbc.ca/wp-content/uploads/sites/11/2013/12/Ch-10-Project-to-Emp-ERD-300x114.jpg" alt="An Improved Projects Schema from Database Design 2nd Ed by Watt and Eng">

<img src="https://opentextbc.ca/wp-content/uploads/sites/11/2013/12/Ch-10-Project-and-Emp-tables-300x89.jpg" alt="The Improved Projects Table from Database Design 2nd Ed by Watt and Eng">

**Do:** Induce as many anomalies as you can in the flawed table above!

**Discuss:** How does the improved (**normalized**) schema help prevent the anomalies you were able to identify?

<details><summary>Speaker notes</summary>

Keep a tally on the board of the anomalies by type.

</details>

## The SQL Join

A SQL join combines rows from two or more tables, based on a related column between them. The result is a new table (a result set) that holds the combined rows. The condition is usually that the values in the related columns are equal.

The Wikipedia article on [SQL Joins](https://en.wikipedia.org/wiki/Join_(SQL)) describes the inner, left, right and outer joins, with examples.

<h3>Inner Join</h3>
<a title="GermanX, CC BY-SA 4.0 &lt;https://creativecommons.org/licenses/by-sa/4.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:SQL_Join_-_07_A_Inner_Join_B.svg"><img width="128" alt="SQL Join - 07 A Inner Join B" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/SQL_Join_-_07_A_Inner_Join_B.svg"></a>

<h3>Left Outer Join</h3>
<a title="GermanX, CC BY-SA 4.0 &lt;https://creativecommons.org/licenses/by-sa/4.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:SQL_Join_-_01_A_Left_Join_B.svg"><img width="128" alt="SQL Join - 01 A Left Join B" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/SQL_Join_-_01_A_Left_Join_B.svg"></a>

Joins are classified by which records are included if a corresponding match is not found in one table. An **inner join** includes only records that match across both tables. A **left outer** join includes all rows from the first table and their corresponding match from the second table (or `NULL` if no match exists from the second table).

**Discuss:** What do you think a **right outer join** is, and a **full outer join**?

**Do:** What records are included in an inner join, a left outer join, a right outer join, and a full outer join, for [this data table](https://en.wikipedia.org/wiki/Join_(SQL))? Write the SQL `JOIN` statements required to implement each join by linking the `DepartmentID` column.

<details><summary>Speaker notes</summary>

Let teams try this on the Wikipedia tables before the walkthrough. The next slides trace a smaller example so they can check their method.

</details>

## A Join Walkthrough: The Tables

Joins are easiest to understand by tracing them by hand on tiny tables. We'll use two tables: an `Employee` table and a `Department` table, related through the `DeptID` column. Notice the deliberate mismatches: Grace has no department (`NULL`), and no employee works in Marketing (`DeptID` 40).

**Employee** (the "left" table):

| Name  | DeptID |
|-------|--------|
| Ada   | 10     |
| Grace | NULL   |
| Alan  | 20     |
| Edsger| 20     |

**Department** (the "right" table):

| DeptID | DeptName    |
|--------|-------------|
| 10     | Engineering |
| 20     | Research    |
| 40     | Marketing   |

The mental procedure for *any* join is the same three steps:

1. **Pair up rows.** For each row of the left table, scan the right table for rows whose join column matches (`Employee.DeptID = Department.DeptID`).
2. **Keep the matches.** Every matching pair becomes one output row containing columns from *both* tables.
3. **Decide what to do with the leftovers.** Rows that matched nothing are where the join types differ. This is the *only* place they differ.

**Do:** Before the next slides, write down which rows you expect in the inner join of these two tables.

<details><summary>Speaker notes</summary>

Teams that write the expected result first get much more out of the trace on the next slide.

</details>

## Inner Join: Matches Only

```sql
SELECT e.Name, e.DeptID, d.DeptName
FROM Employee e
INNER JOIN Department d ON e.DeptID = d.DeptID;
```

Trace it row by row: Ada (10) matches Engineering, so keep it. Grace (`NULL`) matches nothing (`NULL` never equals anything, not even `NULL`!), so **discard** it. Alan (20) and Edsger (20) each match Research, so keep both. Marketing never matched, so **discard** it.

| Name   | DeptID | DeptName    |
|--------|--------|-------------|
| Ada    | 10     | Engineering |
| Alan   | 20     | Research    |
| Edsger | 20     | Research    |

**Discuss:** Does your expected result match? If not, which row did you add or leave out?

<details><summary>Speaker notes</summary>

Pause on the `NULL` rule. It surprises almost everyone and comes back in the pitfalls slide.

</details>

## Left Outer Join: Matches, Plus Every Left Row

```sql
SELECT e.Name, e.DeptID, d.DeptName
FROM Employee e
LEFT JOIN Department d ON e.DeptID = d.DeptID;
```

These are the same three matched rows as before, but now the leftover *left* row (Grace) is kept, padded with `NULL` for the right table's columns:

| Name   | DeptID | DeptName    |
|--------|--------|-------------|
| Ada    | 10     | Engineering |
| Grace  | NULL   | NULL        |
| Alan   | 20     | Research    |
| Edsger | 20     | Research    |

Use a left join when the question is "show me every employee, with their department *if they have one*."

**Do:** Write a question in plain English that needs a left join on the `Department` table, with `Department` as the left table.

<details><summary>Speaker notes</summary>

Have a few teams read their questions aloud, and ask the class which rows would be missing with an inner join.

</details>

## Right Outer Join: Matches, Plus Every Right Row

```sql
SELECT e.Name, e.DeptID, d.DeptName
FROM Employee e
RIGHT JOIN Department d ON e.DeptID = d.DeptID;
```

Now the unmatched *right* row (Marketing) is kept instead, padded with `NULL` on the employee side:

| Name   | DeptID | DeptName    |
|--------|--------|-------------|
| Ada    | 10     | Engineering |
| Alan   | 20     | Research    |
| Edsger | 20     | Research    |
| NULL   | NULL   | Marketing   |

A right join is just a left join with the tables swapped: `A RIGHT JOIN B` returns the same rows as `B LEFT JOIN A`. Older versions of SQLite (before 3.39, released in 2022) had no `RIGHT JOIN` *or* `FULL OUTER JOIN`, for exactly this reason: a right join can always be rewritten as a swapped left join, and a full outer join can be emulated by `UNION`ing a left join with the right side's unmatched rows. If a join keyword errors out in your environment, check the dialect version before checking your syntax.

**Do:** Rewrite this query as a `LEFT JOIN` that returns the same rows.

<details><summary>Speaker notes</summary>

Check that teams swap the table order and keep the `ON` condition meaningful.

</details>

## Full Outer Join: Matches, Plus Every Leftover

```sql
SELECT e.Name, e.DeptID, d.DeptName
FROM Employee e
FULL OUTER JOIN Department d ON e.DeptID = d.DeptID;
```

| Name   | DeptID | DeptName    |
|--------|--------|-------------|
| Ada    | 10     | Engineering |
| Grace  | NULL   | NULL        |
| Alan   | 20     | Research    |
| Edsger | 20     | Research    |
| NULL   | NULL   | Marketing   |

The four join types differ only in which unmatched rows survive:

| Join type | Matched pairs | Unmatched left rows (Grace) | Unmatched right rows (Marketing) |
|-----------|:-------------:|:---------------------------:|:--------------------------------:|
| `INNER JOIN` | kept | dropped | dropped |
| `LEFT JOIN`  | kept | kept (NULL-padded) | dropped |
| `RIGHT JOIN` | kept | dropped | kept (NULL-padded) |
| `FULL OUTER JOIN` | kept | kept (NULL-padded) | kept (NULL-padded) |

**Discuss:** Check your answer to the Wikipedia data table question. Did you get each of the four joins right?

<details><summary>Speaker notes</summary>

Leave the summary table up for the rest of the session. It answers most join questions.

</details>

## Reasoning About Join Order

With two tables, order only matters for *outer* joins (which side is "kept"?). With three or more tables, joins are evaluated left to right: each join's result becomes the left input of the next, and the order in which you introduce outer joins can change the answer. Consider adding a `Building` table and asking for every employee, their department, and that department's building:

```sql
SELECT e.Name, d.DeptName, b.BuildingName
FROM Employee e
LEFT JOIN Department d ON e.DeptID = d.DeptID
LEFT JOIN Building b ON d.BuildingID = b.BuildingID;
```

Step through it:

1. `Employee LEFT JOIN Department` keeps all four employees; Grace's department columns are `NULL`.
2. That intermediate result is then left-joined with `Building`. Grace's `d.BuildingID` is `NULL`, so she matches no building, but the *left* join keeps her anyway, with a `NULL` building.

Had we written `INNER JOIN Building` in step 2, Grace would be silently dropped even though the first join carefully preserved her. This is a classic pitfall: **an inner join later in the chain can undo an outer join earlier in the chain**. When mixing join types, ask of each unmatched row: "does the next join keep me or drop me?"

For *inner* joins, order does not change the result (joins are associative and commutative in that case), but it can change *performance*. Query optimizers reorder inner joins to start with the smallest intermediate results; we will revisit this when we discuss query planning and indexing.

**Do:** Write the version of this query that would drop Grace, and say in one sentence why.

<details><summary>Speaker notes</summary>

If time is short, this is the slide to assign as reading. The pitfall is the part to keep.

</details>

## Common Pitfalls

- **Forgetting the join condition** (`ON ...`) produces a *cross join*: every left row paired with every right row (4 × 3 = 12 rows here). This is usually a bug, and enormous on real tables.
- **`NULL` never matches.** Grace's `NULL` DeptID does not join to anything, even another `NULL`. Filtering an outer join's `NULL`-padded columns in a `WHERE` clause (for example, `WHERE d.DeptName = 'Research'`) silently turns it back into an inner join. Put such conditions in the `ON` clause if you mean to keep unmatched rows.
- **Duplicate matches multiply.** If two rows on each side share a key, you get 2 × 2 = 4 output rows. Joining on a non-key column is the usual culprit when a query "invents" rows.

**Discuss:** Which of these three mistakes would be hardest to spot in a query that returns only a few rows?

<details><summary>Speaker notes</summary>

Connect the duplicate matches back to the anomalies at the start. A bad design and a bad join condition both produce rows that should not exist.

</details>

## Wrap-Up

**Exit question (in your notebook):** Describe a request for data that needs a left join, and say what would go missing if you used an inner join instead.

**After class:** Work the SQL Joins exercise, and read [SQL Joins](https://en.wikipedia.org/wiki/Join_(SQL)) on Wikipedia.

<details><summary>Speaker notes</summary>

Collect the exit questions. The SQL Joins exercise is due at the Normalization session.

</details>
