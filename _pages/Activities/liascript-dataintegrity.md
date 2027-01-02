<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-dataintegrity.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Data Integrity

A database is only useful if we can trust what is in it. Data integrity is the set of rules and habits that keep records accurate, complete and consistent from the day they are created until the day they are deleted.

**By the end of today you can:**

- Differentiate between domain and integrity constraints
- Use Python to profile, clean and validate data

<details><summary>Speaker notes</summary>

Start with the schema on the next slide, because it gives us something concrete to break. After that, the rest of the session is the toolbox for keeping data trustworthy.

</details>

## Domain and Integrity Constraints

```sql
-- Employees Table
CREATE TABLE EMPLOYEE (
    ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
    FirstName TEXT NOT NULL, 
    LastName TEXT NOT NULL, 
    Age INTEGER,
    SMOKER INTEGER DEFAULT 0
);

-- Spouse Table
CREATE TABLE SPOUSE (
    ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
    EmployeeID INTEGER NOT NULL,
    FirstName TEXT NOT NULL, 
    LastName TEXT NOT NULL, 
    Age INTEGER,
    SMOKER INTEGER DEFAULT 0,
    FOREIGN KEY(EmployeeID) REFERENCES EMPLOYEE(ID)
);

-- Child Table
CREATE TABLE CHILD (
    ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
    EmployeeID INTEGER NOT NULL,
    FirstName TEXT NOT NULL, 
    LastName TEXT NOT NULL, 
    Age INTEGER,
    SMOKER INTEGER DEFAULT 0,
    FOREIGN KEY(EmployeeID) REFERENCES EMPLOYEE(ID)
);        
```

The **domain** of the `SMOKER` attribute is all positive integers, but it is really meant to be `0` or `1`. That rule is an *integrity constraint*, because the domain alone cannot restrict it (although some SQL engines do support boolean types!).

**Discuss:** What other integrity constraints do you see in these tables?

**Discuss:** Describe a potential **referential integrity** violation that could occur in this database if records can be deleted from the `EMPLOYEE` table without checking the `SPOUSE` table first.

**Discuss:** What should be done in the `EMPLOYEE` table if an entry is deleted in the `SPOUSE` table?

**Do:** Draw this schema, and indicate the cardinality of each relationship (1:1, 1:many, optional).

**Discuss:** What inefficiency exists within these tables? Could someone be a spouse of one person and a child of another?

**Do:** Re-design this schema to eliminate the redundant data storage.

**Discuss:** What do you think a [CHECK Constraint](https://www.w3schools.com/sql/sql_check.asp) does?

<details><summary>Speaker notes</summary>

Give teams the schema on paper for the drawing. Take the questions one at a time and stop for answers after each, because they build on each other. Save the `CHECK` question for last, and have teams guess before they open the link.

</details>

## Why Data Integrity Matters

Data integrity means the accuracy, completeness, consistency and reliability of data throughout its lifecycle. Data stays unchanged, complete and valid from creation to deletion. It matters in finance, healthcare, e-commerce and scientific research, for four reasons:

1. **Trustworthiness.** Users rely on accurate, consistent data to make decisions.
2. **Compliance.** Many industries have regulatory requirements for data integrity, such as HIPAA in healthcare or the Sarbanes-Oxley Act in finance.
3. **Efficiency.** Accurate, reliable data streamlines business processes, reduces errors and improves efficiency.
4. **Data analysis.** High integrity enables accurate, meaningful analysis and better-informed decisions.

**Discuss:** Which of these four reasons would hurt your own project's users first if the data were wrong?

**Do:** Pick one reason and write one sentence about what it would look like in a course gradebook.

<details><summary>Speaker notes</summary>

Keep this brief, because the point is the motivation. A gradebook is a good example because students care about it.

</details>

## Maintaining Data Integrity

Five techniques help maintain integrity:

1. **Data validation.** Check data at entry against predefined criteria, using data type checks, format validations and range validations.
2. **Access controls.** Use user permissions to prevent unauthorized changes to data.
3. **Backup and recovery.** Back up data regularly, and establish recovery procedures to restore it after accidental or intentional corruption.
4. **Version control.** Track changes made to data, with a way to revert to previous versions.
5. **Hash functions.** Use a cryptographic hash to generate a unique value for the data. Comparing hashes verifies integrity.

**Discuss:** Which technique would have stopped the bad `SMOKER` value from the first slide?

**Do:** For each technique, name one place you have already used it this term.

<details><summary>Speaker notes</summary>

Students have used more of these than they realize: git is version control, and their lab backups count. We use validation and hashing in code in the next slides.

</details>

## Profiling Data in Python

We can profile a dataset with pandas, checking its shape, summary statistics and missing values:

```python
import pandas as pd

# Load dataset
df = pd.read_csv("dataset.csv")

# Data profiling
print("Data Shape:", df.shape)
print("Data Summary:")
print(df.describe())
print("Missing Values:")
print(df.isnull().sum())
```

**Discuss:** What would you do about a column that shows many missing values?

**Do:** Run this on a small CSV file of your own, with at least one blank cell, and find the blank in the output.

A full worked pass over a small sensor CSV -- the profile, the cleaning decisions, and a pydantic validation -- is in [Profiling a Dataset, Worked in Python](https://www.billmongan.com/Ursinus-CS377/Tutorials/Profiling).

<details><summary>Speaker notes</summary>

Make a small CSV of five rows with one blank before class, and run the program live. The `isnull().sum()` line is the one students will reuse.

</details>

## Cleansing Data in Python

We can remove duplicate rows from a pandas dataframe, and save the cleansed result:

```python
import pandas as pd

# Load dataset
df = pd.read_csv("dataset.csv")

# Remove duplicate entries
df.drop_duplicates(inplace=True)

# Save cleansed dataset
df.to_csv("cleansed_dataset.csv", index=False)
```

**Discuss:** Why does this program save to a new file instead of overwriting `dataset.csv`?

**Do:** Add a duplicate row to your CSV file, run the program, and compare the two files.

<details><summary>Speaker notes</summary>

Link this back to the backup technique. Cleansing changes data, so we keep the original.

</details>

## Validating Data with pydantic

`pydantic` is a lightweight library for runtime data validation and parsing in Python:

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user_data = {"name": "John", "age": "25"}
user = User(**user_data)  # pydantic converts the string "25" to the integer 25
```

By default, pydantic converts values it can, so `"25"` becomes `25` and no error is raised. A value that cannot become an integer, such as `"twenty"`, raises a validation error.

**Discuss:** Is converting `"25"` to `25` the behavior you want from a validator? When might it not be?

**Do:** Change the age to `"twenty"` and run it to see the validation error.

<details><summary>Speaker notes</summary>

Install it with `pip install pydantic`. The conversion is a design choice, and strict modes exist for when you do not want it.

</details>

## Hash Functions with hashlib

The `hashlib` module gives access to secure hash and message digest algorithms. A hash is a short value that changes completely when the data changes by even one character:

<!-- run: id=cs377-activity-dataintegrity-2 viz=env -->
```python
import hashlib

def calculate_hash(data):
    hasher = hashlib.sha256()
    hasher.update(data.encode())
    return hasher.hexdigest()

original_data = "Hello, World!"
hash_value = calculate_hash(original_data)  # Calculate hash value
print(hash_value)

modified_data = "Hello, World!!"
modified_hash_value = calculate_hash(modified_data)  # Calculate hash value
print(modified_hash_value)

print(hash_value == modified_hash_value)  # False, indicating data modification
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-dataintegrity-2)

**Discuss:** How would you use a stored hash to find out whether a file was changed?

**Do:** Change one character in `original_data`, and compare the two hashes by eye.

<details><summary>Speaker notes</summary>

Have teams predict how many characters of the hash will change before running it. We use the same SHA-256 hash for the index in the RDS session.

</details>

## What Is Next

You can now name the kinds of constraints, apply techniques to protect integrity and check data in Python. In the next sessions, triggers let the database enforce these rules itself: [SQL Triggers](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-sqltriggers.md).

<details><summary>Speaker notes</summary>

Ask teams to bring one integrity rule from their own schema that the database cannot enforce with a constraint alone.

</details>
