<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-sqlalchemy.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Object-Relational Mapping with SQLAlchemy

The database thinks in tables and rows, and Python thinks in classes and objects. An object-relational mapper (ORM) translates between the two, so we write Python and still get fast, safe SQL.

**By the end of today you can:**

- Map tables to Python classes and rows to objects with SQLAlchemy declarative models
- Express relationships and joins through `relationship()` attributes instead of hand-written `JOIN` clauses
- Model class hierarchies with single-table and joined-table inheritance
- Build queries that read like Python comprehensions, and see the SQL they generate

<details><summary>Speaker notes</summary>

We have been translating by hand all term: building SQL strings, unpacking result tuples by position and carrying foreign keys around. Today we let a library do that. Install SQLAlchemy before we start, and keep `echo=True` on so you can read the SQL it writes.

</details>

## Why an ORM?

Our database programs have a double life. The database thinks in *tables and rows*, Python thinks in *classes and objects*, and we translate by hand. An **Object-Relational Mapper (ORM)** automates that translation.

[SQLAlchemy](https://www.sqlalchemy.org/) is Python's most widely used ORM. You declare classes, and it generates the `CREATE TABLE`, `INSERT`, `SELECT` and `JOIN` statements for you, with parameters properly escaped, rows returned as real objects and relationships you can navigate as attributes.

The ORM is the middle layer of the [database interface stack](https://www.billmongan.com/Ursinus-CS377/Activities/WebServices#layers-of-database-interfaces). Underneath, it still speaks DB-API SQL (you can watch it with `echo=True`). Above, your program stays object-oriented.

Install it with `pip install sqlalchemy` (version 2.x is assumed below).

**Discuss:** Which parts of our earlier raw-SQL programs were the most tedious to write by hand?

**Do:** Install SQLAlchemy and check it with `python -c "import sqlalchemy; print(sqlalchemy.__version__)"`.

<details><summary>Speaker notes</summary>

Collect a short list of the tedious parts from teams, since we will check each one off as the ORM removes it. Everything below assumes SQLAlchemy 2.x, so check the version number.

</details>

## Declarative Models: Tables as Classes

A **declarative model** is a class whose attributes describe columns. Here is the Person/Email schema from our earlier raw-SQL work, declared as classes:

```python
from sqlalchemy import create_engine, ForeignKey, select
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column,
                            relationship, Session)

class Base(DeclarativeBase):
    pass

class Person(Base):
    __tablename__ = "person"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    age: Mapped[int]
    emails: Mapped[list["Email"]] = relationship(back_populates="person")

class Email(Base):
    __tablename__ = "email"
    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str]
    person_id: Mapped[int] = mapped_column(ForeignKey("person.id"))
    person: Mapped["Person"] = relationship(back_populates="emails")

engine = create_engine("sqlite:///people.db", echo=True)  # echo prints the SQL!
Base.metadata.create_all(engine)   # issues the CREATE TABLE statements
```

Read the correspondence line by line:

| Relational concept | Declarative equivalent |
|--------------------|------------------------|
| table `person` | `class Person(Base)` with `__tablename__` |
| column with type | `name: Mapped[str]` (type annotation gives the column type) |
| `PRIMARY KEY` | `mapped_column(primary_key=True)` |
| `FOREIGN KEY (person_id) REFERENCES person(id)` | `mapped_column(ForeignKey("person.id"))` |
| the join you would write to get a person's emails | `relationship()`, shown next |

**Discuss:** Which line in the table has no counterpart in a `CREATE TABLE` statement you wrote earlier this term?

**Do:** Run this program, and read the `CREATE TABLE` statements it prints.

<details><summary>Speaker notes</summary>

Have teams hold the printed `CREATE TABLE` statements next to the class definitions and match them up. The type annotations are the part that surprises students, because Python does not normally use them to do anything.

</details>

## relationship(): Joins as Attributes

The pair of `relationship()` attributes, `emails` and `person`, is the payoff. Insert related rows without touching a foreign key:

```python
with Session(engine) as session:
    ada = Person(name="Ada", age=36)
    ada.emails.append(Email(address="ada@example.com"))
    ada.emails.append(Email(address="lovelace@example.com"))
    session.add(ada)     # the Email objects come along automatically
    session.commit()     # INSERT person; INSERT email x2, with person_id filled in
```

Then navigate them without writing a `JOIN`:

```python
print([e.address for e in ada.emails])   # the ORM joins/loads behind the scenes
# ['ada@example.com', 'lovelace@example.com']
print(ada.emails[0].person.name)         # and back the other way
# 'Ada'
```

`back_populates` keeps the two sides consistent: appending to `ada.emails` also sets that email's `.person` to `ada`. The **session** is the ORM's unit of work. It batches your object changes and flushes them as SQL when you `commit()`, in one transaction that either all happens or not at all.

**Discuss:** Who fills in `person_id` for each email?

**Do:** Add a second person with one email address, commit, and read the `INSERT` statements in the output.

<details><summary>Speaker notes</summary>

Point at the commit comment: one `INSERT` for the person, then one per email. The foreign key never appears in our code, and that is the point. Tie the transaction idea back to the all-or-nothing discussion from the RDS session.

</details>

## From Raw SQL to the ORM

<img src="https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/images/PythonSqlExample.png" alt="Schema Definition Generated by eralchemy from the PythonSqlExample replit example">

<iframe title="Python SQL Example"
  height="600px"
  width="100%"
  src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonSqlExample.zip&title=Python%20SQL%20Example"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** The embedded example creates `PERSON` and `EMAIL` tables with raw SQL strings and a helper `query()` function. Rewrite its schema as SQLAlchemy declarative classes. Which parts of the `CREATE TABLE` strings become `mapped_column` definitions, and which become `relationship()` attributes?

**Discuss:** In the raw version, inserting a person and their email address takes two `INSERT` statements and a hand-carried foreign key. How does the ORM version (`person.emails.append(Email(...))`) accomplish the same thing? Who fills in the foreign key?

**Discuss:** What does the raw version have to do to prevent SQL injection, and what does the ORM version do about it?

**Discuss:** When might you still drop down to raw SQL even in an ORM project? Name a query from this course that would be awkward to express through the ORM.

<details><summary>Speaker notes</summary>

Work the first task in pairs with the embedded example and the declarative slide side by side. The last two questions have no single answer, so take a few from the room.

</details>

## Queries as Comprehensions

If you can write a Python list comprehension, you can read a SQLAlchemy query. The same query at three altitudes:

| Level | Query |
|---|---|
| Python list comprehension | `[p.name for p in people if p.age > 30]` |
| SQLAlchemy query | `session.scalars(select(Person.name).where(Person.age > 30))` |
| Generated SQL | `SELECT person.name FROM person WHERE person.age > 30` |

**Discuss:** Line up the three rows of the table. Which part of the comprehension plays the role of `SELECT`? Of `FROM`? Of `WHERE`?

**Discuss:** The comprehension filters *in Python*, after fetching everything. The query filters *in the database*. For a table of ten million people, why is that difference decisive?

**Discuss:** In `Person.age > 30`, `Person.age` is a class attribute, not a number, so `>` does not return `True` or `False`. What must SQLAlchemy be doing with the `>` operator to make this work? (Hint: Python lets classes overload operators.)

**Do:** Write the comprehension and the query for "people whose name starts with A".

<details><summary>Speaker notes</summary>

Give teams a minute with the three rows before taking the first question. For the ten million rows question, ask for a rough count of how many rows would cross the wire in each case.

</details>

## Writing Queries

The clauses line up one for one:

```python
# comprehension over objects        # ORM query (runs in the database)
[p.name                             select(Person.name)
 for p in people                    # FROM person
 if p.age > 30]                     .where(Person.age > 30)
```

```python
with Session(engine) as session:
    stmt = select(Person).where(Person.age > 30).order_by(Person.name)
    over_thirty = session.scalars(stmt).all()   # a list of Person objects
```

Given people Ada (36), Alan (41) and Grace (29), this prints real objects, filtered and sorted by the database:

```python
for p in over_thirty:
    print(p.name, p.age)
```

```
Ada 36
Alan 41
```

More patterns, and the SQL each becomes:

```python
# "emails of people named Ada" -- an implicit join through the relationship
stmt = select(Email.address).join(Email.person).where(Person.name == "Ada")
# SELECT email.address FROM email JOIN person ON person.id = email.person_id
#   WHERE person.name = ?

# aggregation: {name: number_of_emails}
from sqlalchemy import func
stmt = (select(Person.name, func.count(Email.id))
        .join(Person.emails)
        .group_by(Person.name))
# SELECT person.name, count(email.id) FROM person JOIN email ... GROUP BY person.name
```

`Person.age > 30` builds a *SQL expression object* through operator overloading rather than evaluating to a boolean. So the filtering happens **in the database**, and you get the comprehension's readability with the database's efficiency. Never fetch a million rows to keep three.

**Discuss:** Which of the three comprehension-style patterns above uses a `JOIN`, and where did you not have to write the `ON`?

**Do:** Run the first query and the aggregation, with Ada, Alan and Grace in the table.

<details><summary>Speaker notes</summary>

Ask teams to predict the printed list before they run each query. The aggregation is a good place to point at `group_by`, which is the same clause we used in SQL.

</details>

## Modeling Inheritance

Objects have subclasses, but tables do not. Suppose our design has a `Person` superclass with `Student` and `Instructor` subclasses. SQLAlchemy offers two standard translations, and choosing between them is a schema-design decision like any other:

```
Single-table:  person(id, name, type, major, office)   <- one wide table,
                                                            unused fields NULL
Joined-table:  person(id, name, type)
               student(id -> person.id, major)          <- one table per class,
               instructor(id -> person.id, office)         joined by primary key
```

**Discuss:** Which design would waste space if we added ten more subclasses? Which would need a join to load one object?

**Do:** Sketch the tables for `Person`, `Student` and `Instructor` both ways, and put one row in each.

<details><summary>Speaker notes</summary>

Take the two options as a design choice. Next we see each in code, so teams should have a sketch on paper to compare against.

</details>

## Single-Table Inheritance

Everything lives in one table. A **discriminator** column records each row's class, and subclass-specific columns are `NULL` for other classes:

```python
class Person(Base):
    __tablename__ = "person"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    type: Mapped[str]   # the discriminator: 'person', 'student', or 'instructor'
    __mapper_args__ = {"polymorphic_identity": "person", "polymorphic_on": "type"}

class Student(Person):
    major: Mapped[str] = mapped_column(nullable=True)
    __mapper_args__ = {"polymorphic_identity": "student"}

class Instructor(Person):
    office: Mapped[str] = mapped_column(nullable=True)
    __mapper_args__ = {"polymorphic_identity": "instructor"}
```

After `session.add_all([Student(name="Ada", major="CS"), Instructor(name="Bill", office="PFA 106G")])`, the single `person` table holds:

| id | name | type | major | office |
|----|------|------------|-------|----------|
| 1 | Ada | student | CS | NULL |
| 2 | Bill | instructor | NULL | PFA 106G |

Queries are fast, because there are no joins. But the table denormalizes as subclasses multiply: every subclass's fields pad every other subclass's rows with `NULL`s.

**Discuss:** What does the `type` column let SQLAlchemy do when it loads a row?

**Do:** Run this with a fresh database, and add a third kind of person of your own.

<details><summary>Speaker notes</summary>

Have teams open the database and look at the raw table. Seeing the `NULL`s in the file makes the tradeoff concrete.

</details>

## Joined-Table Inheritance

Give each subclass its own table, sharing the superclass's primary key:

```python
class Student(Person):
    __tablename__ = "student"
    id: Mapped[int] = mapped_column(ForeignKey("person.id"), primary_key=True)
    major: Mapped[str]
    __mapper_args__ = {"polymorphic_identity": "student"}
```

A `Student` row is now *split* across two tables, and loading one silently performs the join:

| `person` | | | | `student` | |
|----|------|---------|---|----|-------|
| **id** | **name** | **type** | | **id** | **major** |
| 1 | Ada | student | | 1 | CS |

```python
stmt = select(Student).where(Student.major == "CS")
# SELECT ... FROM person JOIN student ON person.id = student.id WHERE student.major = ?
```

Either way, a *polymorphic* query over the superclass returns the right subclasses:

```python
for p in session.scalars(select(Person)):
    print(type(p).__name__, p.name)
```

```
Student Ada
Instructor Bill
```

**Choosing:** single-table favors query speed and simplicity when subclasses are few and share most fields. Joined-table favors normalization (no `NULL` padding, and subclass constraints you can enforce) at the cost of a join on each load. This is the update and deletion anomaly reasoning from our normalization work, back again at the object layer.

**Discuss:** For a university with students, instructors, staff and alumni, which design would you choose, and why?

**Do:** Write down the two facts about the data that most affect your choice.

<details><summary>Speaker notes</summary>

There is no winner, so listen for the reasons teams give. A team that says "few subclasses, same fields" is making the single-table argument without naming it.

</details>

## Common Pitfalls

- **Forgetting to `commit()`.** The session queues your changes. Without a commit, they vanish with the session, and other connections never see them.
- **Filtering in Python out of habit.** `[p for p in session.scalars(select(Person)) if p.age > 30]` fetches *every* row. Put the condition in `.where()` so the database does the work.
- **The N+1 query problem.** Looping over people and touching `p.emails` inside the loop issues one query per person. For bulk work, ask for the join up front: `select(Person).options(selectinload(Person.emails))`.
- **Treating the ORM as magic.** It generates SQL you already know how to read. Create your engine with `echo=True` while you learn, and check that the SQL is what you would have written.

**Discuss:** Which pitfall would you only notice on a large table?

**Do:** Turn on `echo=True`, loop over people printing their emails, and count the `SELECT` statements.

<details><summary>Speaker notes</summary>

Do the N+1 count live with a handful of rows. The number of statements grows with the number of people, and students remember it once they see it.

</details>

## Further Reading

- [SQLAlchemy ORM Quick Start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [SQLAlchemy Unified Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/index.html)
- [SQLAlchemy Inheritance Mapping](https://docs.sqlalchemy.org/en/20/orm/inheritance.html)

<details><summary>Speaker notes</summary>

The quick start is the shortest path to the rest of what we need for the assignment.

</details>

## Further Reading

- [SQL Injections from Computerphile](https://www.youtube.com/watch?v=_jKylhJtPmI)
- [Avoiding SQL Injection Attacks by Learning to Execute One](https://www.youtube.com/watch?v=ciNHn38EyRc)
