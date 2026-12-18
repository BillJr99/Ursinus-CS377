<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-sqltriggers.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# SQL Triggers

So far, we kept data consistent by trusting every program to follow the rules. A trigger moves the rule into the database, so it runs no matter who changes the data.

**By the end of today you can:**

- Explain how a trigger automates integrity constraints and audit logging inside the database
- Write a `CREATE TRIGGER` statement that fires before or after an `INSERT`, `UPDATE` or `DELETE`
- Trace, row by row, what a trigger does to a database when a statement fires it

<details><summary>Speaker notes</summary>

We use the pubs bookstore database for every example. Have `pubs.db` downloaded and open in `sqlite3` before we start, since the worked example runs against it as written.

</details>

## Why Triggers?

When we wanted two pieces of data to stay consistent, such as a running total, a log of changes or a rule like "quantity must be positive", we relied on every *program* that touches the database to remember to enforce it. That works until someone writes a new program, or opens an interactive SQL shell, and forgets.

A **trigger** moves the rule into the database. It is a saved piece of SQL that the database runs *automatically* whenever a particular event happens on a particular table. No application can forget to run it, because no application runs it. The database does.

Triggers are the enforcement half of the data integrity story. Constraints (`NOT NULL`, `UNIQUE`, `FOREIGN KEY`, `CHECK`) declare simple rules, and triggers handle everything richer: cross-table bookkeeping, audit trails and validations that need a little logic.

**Discuss:** A trigger is a rule stored *inside* the database: **when** some event happens (an `INSERT`, `UPDATE` or `DELETE` on a table), the database automatically runs some SQL of yours. Why might it be safer to enforce a rule like "keep the year-to-date total up to date" inside the database, rather than trusting every application program to remember to do it?

**Do:** Write down one rule from a program you wrote this term that would be safer as a trigger.

<details><summary>Speaker notes</summary>

Let teams argue the safety question before we define the pieces. The interactive SQL shell is the case students forget about, since a person can type any statement at any time.

</details>

## Anatomy of a Trigger

A trigger is an event, a condition and an action. Here is a rule in plain language, next to its SQL trigger equivalent:

| Plain language | Trigger clause |
|---|---|
| "Whenever a new sale is recorded..." | `AFTER INSERT ON sales` |
| "...if the book actually exists..." | `WHEN (a condition on the new row)` |
| "...add its quantity to that book's year-to-date total." | `UPDATE titles SET ytd_sales = ...` |

**Discuss:** Triggers can fire `BEFORE` or `AFTER` the triggering statement. Which would you use to *reject* a bad row, and which would you use to *react* to a row that was just saved? Why?

**Discuss:** Inside the trigger body, `NEW` refers to the row being inserted or the new version of an updated row, and `OLD` refers to the row being deleted or the old version of an updated row. Which of `NEW` and `OLD` are available in an `INSERT` trigger? A `DELETE` trigger? An `UPDATE` trigger?

**Do:** Make a three-row, three-column table with `INSERT`, `UPDATE` and `DELETE` down the side, and `NEW` and `OLD` across the top. Mark each cell available or not.

<details><summary>Speaker notes</summary>

Give teams a minute with the plain-language table first. The grid answers the `NEW` and `OLD` question, so have teams fill it in before the next slide.

</details>

## The Shape of a CREATE TRIGGER Statement

Every trigger answers three questions: *when*, *on what event* and *do what*:

```sql
CREATE TRIGGER trigger_name        -- 1. a name, so you can DROP it later
BEFORE INSERT ON tablename         -- 2. when (BEFORE/AFTER) and which event (INSERT/UPDATE/DELETE) on which table
FOR EACH ROW                       -- 3. run once per affected row
BEGIN
    -- 4. the SQL to run; NEW.column and OLD.column refer to the row involved
END;
```

| Clause | Choices | What it means |
|--------|---------|---------------|
| `BEFORE` / `AFTER` | before or after the row change is applied | `BEFORE` can inspect and *veto* the change; `AFTER` reacts to a change that already happened |
| `INSERT` / `UPDATE` / `DELETE` | the triggering event | which statement type wakes the trigger up |
| `FOR EACH ROW` | once per row | a statement that changes 10 rows fires the trigger 10 times |
| `NEW` / `OLD` | pseudo-rows | `NEW` = the incoming row (INSERT/UPDATE); `OLD` = the prior row (UPDATE/DELETE) |

A helpful mental model: `NEW` and `OLD` are temporary one-row "variables" the database hands your trigger, holding the row that caused the trigger to fire.

**Discuss:** A single `INSERT` adds 3 rows to `sales`. How many times does `update_ytd_sales` run, and why?

**Do:** Check your grid from the last slide against the last row of this table, and fix any cell that differs.

<details><summary>Speaker notes</summary>

Read the four numbered comments aloud in order. Each one maps to one of the three questions at the top of the slide, plus the body.

</details>

## A Trigger on the pubs Database

```sql
CREATE TRIGGER update_ytd_sales
AFTER INSERT ON sales
FOR EACH ROW
BEGIN
    UPDATE titles
    SET ytd_sales = COALESCE(ytd_sales, 0) + NEW.qty
    WHERE title_id = NEW.title_id;
END;
```

In the [pubs bookstore database](https://www.billmongan.com/Ursinus-CS377/files/mspubs/pubs.pdf), the `sales` table records each order (`stor_id`, `ord_num`, `qty`, `title_id`), and the `titles` table caches a running `ytd_sales` total for each book.

**Discuss:** Walk through what happens, step by step, when a store inserts a sale of 20 copies of title `BU1032`. Which table changes first? Which row of `titles` is touched, and why only that one?

**Discuss:** What could go wrong if `ytd_sales` were updated by every cash-register application on its own? Which anomaly from our data integrity discussions does the trigger prevent?

**Do:** Write a `BEFORE INSERT` trigger on `sales` that raises an error (in SQLite: `SELECT RAISE(ABORT, 'quantity must be positive');`) when `NEW.qty <= 0`. Test it with a bad insert. What does the database report, and does the bad row appear in the table?

**Do:** Design an **audit log**. Create a table `price_history(title_id, old_price, new_price, changed_on)` and write an `AFTER UPDATE` trigger on `titles` that records every price change.

**Discuss:** Why is a trigger a natural home for provenance data like this?

<details><summary>Speaker notes</summary>

The first question is the same walk-through we do as a worked example on the next slides, so have teams answer from the trigger body alone first. The two `Do` tasks are the lab warm-up, and the vetoing slide shows the syntax for the first one.

</details>

## A Worked Example, End to End

Let's keep a running year-to-date sales total on the pubs bookstore database. Suppose `titles` starts like this (abbreviated):

| title_id | title | ytd_sales |
|----------|-------------------------------------|-----------|
| BU1032 | The Busy Executive's Database Guide | 4095 |
| BU1111 | Cooking with Computers | 3876 |

**Step 1 - install the trigger** (this runs once, like `CREATE TABLE`, and nothing fires yet):

```sql
CREATE TRIGGER update_ytd_sales
AFTER INSERT ON "dbo.sales"
FOR EACH ROW
BEGIN
    UPDATE "dbo.titles"
    SET ytd_sales = COALESCE(ytd_sales, 0) + NEW.qty
    WHERE title_id = NEW.title_id;
END;
```

`COALESCE(ytd_sales, 0)` guards against a `NULL` total, because `NULL + 20` would be `NULL`, a classic pitfall. The quotes are there because the SQLite conversion of pubs keeps the SQL Server schema prefix in each table's name. The table is literally named `dbo.sales`, so we quote it to keep the dot from being read as a `schema.table` separator.

**Step 2 - a store records a sale:**

```sql
INSERT INTO "dbo.sales" (stor_id, ord_num, ord_date, qty, payterms, title_id)
VALUES ('7066', 'QA7442.3', '2023-09-13', 20, 'Net 30', 'BU1032');
```

**Step 3 - trace what the database does, in order:**

1. The row is inserted into `"dbo.sales"` (it is an `AFTER` trigger, so the insert happens first).
2. The insert event fires `update_ytd_sales`, with `NEW.qty = 20` and `NEW.title_id = 'BU1032'`.
3. The trigger body runs its `UPDATE`, matching only the row `WHERE title_id = 'BU1032'`.
4. That row's `ytd_sales` becomes `4095 + 20 = 4115`.

**Step 4 - verify the result:**

```sql
SELECT title_id, ytd_sales FROM "dbo.titles" WHERE title_id = 'BU1032';
```

| title_id | ytd_sales |
|----------|-----------|
| BU1032 | 4115 |

`BU1111` is untouched, because the `WHERE` clause in the trigger body scoped the update to the one book that was sold. The application issued a single `INSERT`, and the bookkeeping came for free.

Download [pubs.db](https://www.billmongan.com/Ursinus-CS377/files/mspubs/pubs.db) and run these in the `sqlite3` shell or from Python's `sqlite3` module. If you build your own database instead, drop the `dbo.` prefixes and use plain `sales` and `titles` names. Only the pubs conversion carries them.

**Discuss:** What would the `ytd_sales` of `BU1032` be after a second sale of 5 copies, with a different order number?

**Do:** Run the four steps against `pubs.db`, then insert a sale for `BU1111` and check that only that book changes.

<details><summary>Speaker notes</summary>

Do the four steps live, and stop after step 3 to let teams predict the final value. Point out that the trigger runs once for each inserted row.

</details>

## Vetoing Bad Data with a BEFORE Trigger

`AFTER` triggers react, and `BEFORE` triggers can refuse. In SQLite, `RAISE(ABORT, message)` cancels the triggering statement entirely:

```sql
CREATE TRIGGER check_positive_qty
BEFORE INSERT ON "dbo.sales"
FOR EACH ROW
WHEN NEW.qty <= 0
BEGIN
    SELECT RAISE(ABORT, 'sales quantity must be positive');
END;
```

Now `INSERT INTO "dbo.sales" (...) VALUES (..., -5, ...)` fails with `sales quantity must be positive`, and the bad row never lands in the table. The optional `WHEN` clause is a filter, so the body only runs for rows that match it.

**Discuss:** What happens to the trigger from the worked example when this one aborts an insert?

**Do:** Install this trigger, try an insert with a quantity of -5 and one with a quantity of 5, and read the result of each.

<details><summary>Speaker notes</summary>

Have teams predict what each insert does to `ytd_sales` before they run it. Compare with the `BEFORE` and `AFTER` question from the anatomy slide.

</details>

## Common Pitfalls

- **Forgetting the trigger exists.** Triggers run silently. When a table seems to "change by itself", check `SELECT name, sql FROM sqlite_master WHERE type = 'trigger';`.
- **Trigger cascades.** A trigger's body can change tables that have their own triggers. Keep bodies small, and be wary of a trigger updating the table it fires on (recursion!).
- **Doing application logic in triggers.** Triggers are for *integrity* (totals, logs, validations), not for sending emails or calling web services. If a rule belongs to one application rather than to the data itself, keep it in the application.
- **Dialect differences.** The event, `NEW` and `OLD` model is standard, but the veto syntax varies. SQLite uses `RAISE(ABORT, ...)`, MySQL uses `SIGNAL SQLSTATE '45000'`, and PostgreSQL attaches a trigger *function*. Check your engine's documentation before porting a trigger.

**Discuss:** Which of these four would be hardest to notice in a database someone else built?

**Do:** Run the `sqlite_master` query on `pubs.db` and list every trigger you find.

<details><summary>Speaker notes</summary>

The `sqlite_master` query is worth memorizing, since a surprise trigger is a common cause of a confusing bug.

</details>

## Cleaning Up

Triggers persist like tables do. To remove one:

<!-- run: id=cs377-activity-sqltriggers-2 viz=sql -->
```sql
DROP TRIGGER IF EXISTS update_ytd_sales;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-sqltriggers-2)

**Do:** Drop both triggers you created today, then run the `sqlite_master` query to confirm they are gone.

<details><summary>Speaker notes</summary>

Dropping a trigger does not undo the changes it already made, so keep a fresh copy of `pubs.db` if you want to start over.

</details>

## Further Reading

- [SQLite CREATE TRIGGER Documentation](https://www.sqlite.org/lang_createtrigger.html)
- [SQL Triggers Slides](https://www.billmongan.com/Ursinus-CS377/files/cosc_304/topics/15_triggers/304_15_Triggers.pdf)
- [The pubs Sample Database Schema](https://www.billmongan.com/Ursinus-CS377/files/mspubs/pubs.pdf)

<details><summary>Speaker notes</summary>

The SQLite page lists every clause, including ones we skipped, like `INSTEAD OF` triggers on views.

</details>
