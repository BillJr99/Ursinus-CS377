<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-organizingdata.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Data Organization: Fields, Records, and Keys

Every database is built from three ideas: a field holds one piece of data, a record groups related fields, and a key tells records apart. Today we name each one and see how Python represents it.

**By the end of today you can:**

- Define a record, field and key in a database system
- Explain why internal consistency matters, and what makes it hard
- Represent sparse data compactly with Compressed Sparse Row (CSR) storage, and decode it back to its original form

<details><summary>Speaker notes</summary>

Last time we read data out of files. Today we ask what that data looks like once it is organized. Start with the logbook picture and let the vocabulary come from the teams.

</details>

## Records, Fields and Keys

<img alt="Ham Radio Logbook Showing Two Records with Slightly Different Field Values" src="https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/images/logbook.png">

A **field** is a single piece of information, such as a name, an age or a date. A **record** is a set of related fields, usually one row of a table. A **key** is a field (or several fields) that identifies each record.

**Discuss:** What records do you see in the data? What fields?

**Discuss:** What should happen if a particular field does not have a value?

**Discuss:** Two records are sometimes linked together; what do you think this means in this application?

**Discuss:** The two records are somewhat different; how, and what should be done about this?

**Discuss:** What field(s) are most likely to be unique throughout the table? These are referred to as a **key**, but a single serial number is often used instead to guarantee uniqueness.

**Do:** Write down the fields of this logbook as a list, and circle the one you would use as the key.

<details><summary>Speaker notes</summary>

Give teams a few minutes with the picture before you talk about definitions. When you do define the words, tie each one back to something they pointed at.

</details>

## Fields

A field is the smallest unit of data in a database. It is an attribute of an entity. In an employee database, the fields could be the name, age and job title. Each field holds one type of data, such as text, a number, a date or a Boolean. Define fields carefully so the data stays consistent and accurate.

In Python, a field is a variable of the right type. A field called `age` could look like this:

```python
age = 25
```

**Do:** Name three fields for a library book, and pick a Python type for each.

<details><summary>Speaker notes</summary>

Title, author, year and ISBN are the usual answers. Ask which of them could be left empty.

</details>

## Records

A record is a collection of related fields that together make one complete item. In a database table, a record is usually a row. An employee record might hold a name, age, job title, department and salary. In the library database, each book is a record.

In Python, a record can be a list, a tuple or a dictionary. Here is one as a dictionary:

```python
person = {
    "name": "John",
    "age": 25,
    "gender": "Male"
}
```

The dictionary keys `"name"`, `"age"` and `"gender"` are the fields, and their values are the data.

**Do:** Write a dictionary for one of the books from the last slide.

<details><summary>Speaker notes</summary>

Point out that the dictionary keys here are field names, which is a different use of the word "key" from the database key on the next slide.

</details>

## Keys

A key is a field, or a combination of fields, that uniquely identifies each record in a table. Keys make querying and indexing efficient.

- A **primary key** is the unique identifier for a record, and other tables often refer to it.
- A **composite key** combines two or more fields that together identify a record.
- Other kinds include **candidate keys** and **foreign keys**.

In a library database, the ISBN can be the key for a book record:

```python
book = {
    "title": "Introduction to Database Systems",
    "author": "C. J. Date",
    "publication_year": 2004,
    "isbn": "978-0321197849"
}
```

Here the `"isbn"` field is the key, so it identifies this one book.

**Discuss:** Why might two different books have the same title? Why would the title be a bad key?

<details><summary>Speaker notes</summary>

Come back to the logbook. Ask teams which of its fields they would trust as a key, and which they would not.

</details>

## Organizing Data in Python

Python gives us three common ways to organize data. Here is one employee in each.

A dictionary:

```python
employee = {
    'name': 'John Doe',
    'age': 30,
    'job_title': 'Software Engineer',
    'department': 'IT',
    'salary': 50000
}
```

A list of dictionaries, where each dictionary is a record:

```python
employees = [
    {'name': 'John Doe', 'age': 30, 'job_title': 'Software Engineer', 'salary': 50000},
    {'name': 'Jane Smith', 'age': 25, 'job_title': 'Data Analyst', 'salary': 45000},
    {'name': 'Mike Johnson', 'age': 35, 'job_title': 'Project Manager', 'salary': 60000}
]
```

A class:

```python
class Employee:
    def __init__(self, name, age, job_title, salary):
        self.name = name
        self.age = age
        self.job_title = job_title
        self.salary = salary

employee = Employee('John Doe', 30, 'Software Engineer', 50000)
```

**Discuss:** The list of dictionaries looks like a table. What plays the role of a row, and what plays the role of a column?

**Do:** Add a fourth employee to the list, then write a loop that prints each employee's name.

<details><summary>Speaker notes</summary>

The list of dictionaries is the closest to what a database table will be. Which of the three would you pick for ten thousand employees is a good question to leave open.

</details>

## Internal Consistency

<img alt="An Example Gradebook" src="https://s3.amazonaws.com/kb-media.populi.co/course_gradebook_editing_grades.png">

**Discuss:** Which fields should a user be able to update? Which ones should a user not update directly, and why?

**Do:** Pick one field that is computed from others, and say which fields it depends on.

<details><summary>Speaker notes</summary>

Think of a course total in a gradebook. If you could type over it, what would it stop agreeing with?

</details>

## Sparse Data

So far our records have been dense: every field of every record holds a value. Much real data is sparse, which means it is almost entirely empty. Think of which customers bought which products (most customers buy almost none of the products), a word-document frequency matrix in a search engine, or the friendship graph of a social network (most pairs of people are not friends). Storing every empty cell wastes most of the space.

**Compressed Sparse Row (CSR)** storage keeps only the nonzero values, plus just enough bookkeeping to know where each one belongs. Scientific libraries like `scipy.sparse`, search engines and graph databases use it to lay out sparse tables and adjacency matrices.

**Discuss:** Name one more table from everyday life that would be mostly empty.

<details><summary>Speaker notes</summary>

A seating chart for a stadium on a day with one person in the stands is the extreme case. The rest of the section is one worked example, so let teams settle in.

</details>

## The Three Arrays

CSR replaces a matrix with three flat arrays:

| Array | One entry per... | Meaning |
|-------|------------------|---------|
| `data` | nonzero value | the values themselves, read left-to-right, top row first |
| `indices` | nonzero value | the **column** where the matching `data` entry lives |
| `indptr` | row, plus one extra | `indptr[i]` says where row `i` **starts** inside `data`/`indices` |

The rows are "compressed": instead of storing each row's empty cells, we store one pointer per row into the packed list of values.

Here is a small matrix and its three arrays. (This one is mostly full, so CSR would not save space here. It is small so we can trace every entry. CSR pays off when most cells are zero.)

<table border="1" cellpadding="4">
  <caption>A small example matrix, and the three arrays that store only its nonzero values in Compressed Sparse Row (CSR) form (this one is mostly full, so CSR would not save space here -- it is small so we can trace every entry; CSR pays off when most cells are zero)</caption>
  <tr><th></th><th>col 0</th><th>col 1</th><th>col 2</th></tr>
  <tr><th>row 0</th><td>1</td><td>0</td><td>2</td></tr>
  <tr><th>row 1</th><td>0</td><td>3</td><td>4</td></tr>
  <tr><th>row 2</th><td>5</td><td>6</td><td>7</td></tr>
</table>
<pre>
data    = [1, 2, 3, 4, 5, 6, 7]   # the nonzero values, row by row
indices = [0, 2, 1, 2, 0, 1, 2]   # the column of each value
indptr  = [0, 2, 4, 7]            # where each row starts in data
</pre>

<details><summary>Speaker notes</summary>

Keep this slide up while the next two are discussed. Teams will want to look back at the three arrays.

</details>

## Encoding, Step by Step

Take the 3×3 matrix from the last slide.

1. **Walk the matrix row by row, skipping zeros**, appending each nonzero value to `data` and its column to `indices`:
   - Row 0 contributes value `1` (column 0) and value `2` (column 2).
   - Row 1 contributes `3` (column 1) and `4` (column 2).
   - Row 2 contributes `5` (column 0), `6` (column 1), and `7` (column 2).
   - Result: `data = [1, 2, 3, 4, 5, 6, 7]`, `indices = [0, 2, 1, 2, 0, 1, 2]`.
2. **Record where each row began.** Row 0 started at position 0; row 1 started at position 2 (row 0 used two slots); row 2 started at position 4; and everything ends at position 7. So `indptr = [0, 2, 4, 7]`. It is always one entry longer than the number of rows, so every row has both a start and an end.

**Do:** Encode this matrix in CSR on paper, then compare with a neighbor:

```
[[0 0 8]
 [9 0 0]
 [0 0 0]]
```

<details><summary>Speaker notes</summary>

Check the last row. An empty row is still a row, and `indptr` has to say so.

</details>

## Decoding, Step by Step

To read **row `i`**, slice between consecutive row pointers. This is the entire trick:

1. `start = indptr[i]` and `end = indptr[i+1]`.
2. Row `i`'s values are `data[start:end]`.
3. Their columns are `indices[start:end]`.
4. Every other column in row `i` is zero.

The number of nonzeros in the row is `end - start`, with no scanning required.

A single element lookup, say cell `(1, 2)`, is the same slice plus a search: among `indices[2:4] = [1, 2]`, column 2 appears at offset 1 of the slice, so the value is `data[2 + 1] = 4`.

**Discuss:** Using only the three arrays, reconstruct row 1 of the matrix: `indptr[1] = 2` and `indptr[2] = 4`, so row 1's values are `data[2:4]` in columns `indices[2:4]`. What are they, and does your answer match the table?

<details><summary>Solution</summary>

`start = indptr[1] = 2`, `end = indptr[2] = 4`. The values `data[2:4] = [3, 4]` belong in columns `indices[2:4] = [1, 2]`. Filling the remaining column (0) with zero reconstructs row 1 exactly: `[0, 3, 4]`. As a bonus, `end - start` (here `4 - 2 = 2`) is the number of nonzeros in the row.

</details>

**Discuss:** How many values does row `i` contain, in terms of `indptr`? What does it mean when `indptr[i] == indptr[i+1]`?

<details><summary>Speaker notes</summary>

Let teams do the row 1 reconstruction on paper before anyone opens the solution.

</details>

## Checking It in Code

`scipy` builds a matrix straight from the three arrays. `toarray()` shows the matrix they describe.

<!-- run: id=cs377-activity-organizingdata-1 viz=env -->
```python
import numpy as np
from scipy.sparse import csr_matrix

m = csr_matrix((np.array([1, 2, 3, 4, 5, 6, 7]),      # data
                np.array([0, 2, 1, 2, 0, 1, 2]),      # indices
                np.array([0, 2, 4, 7])),              # indptr
               shape=(3, 3))
print(m.toarray())
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-organizingdata-1) <!-- code-viz link -->

Expected output:

```
[[1 0 2]
 [0 3 4]
 [5 6 7]]
```

**Do:** Change one number in the `indices` array and predict what `toarray()` prints before you run it.

<details><summary>Speaker notes</summary>

If a team's prediction is wrong, have them trace which entry of `data` moved and why.

</details>

## Why Databases Care

- **Space:** a matrix with a million rows and columns but about 10 nonzeros per row needs about 10<sup>7</sup> stored numbers in CSR instead of 10<sup>12</sup> cells dense, a 100,000× saving. (Our tiny 3×3 example is *worse* in CSR. Compression only pays when most cells are empty.)
- **Row access is fast:** fetching a row is one slice. That is the access pattern of "give me this customer's purchases" or "give me this node's neighbors."
- **Trade-off:** *column* access and single-cell updates are awkward, because inserting a nonzero shifts everything after it, like inserting into the middle of an array. A sibling format, CSC (Compressed Sparse **Column**), makes the opposite trade. The right physical organization depends on your query pattern.

The dense 3×3 matrix stores 9 numbers; CSR stores 7 + 7 + 4 = 18, so for this small, mostly-full matrix CSR is *bigger*.

<iframe title="Compressed Sparse Row Graph DFS Example" height="600px" width="100%" src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FCompressedSparseRowGraphDFSExamplePython.zip&title=Compressed%20Sparse%20Row%20Graph%20DFS%20Example" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

**Discuss:** For what kinds of data does CSR win, and by how much would it win for a 1,000,000 × 1,000,000 matrix with 10 nonzeros per row?

**Do:** Run the embedded example, which stores a graph's edges as a CSR adjacency matrix and traverses it with depth-first search. Find where in the code `indptr` and `indices` are used to find a node's neighbors.

<details><summary>Speaker notes</summary>

The graph example is the payoff. A node's neighbors are one slice of `indices`, and that is what depth-first search needs.

</details>

## Wrap-Up

**Exit question (in your notebook):** Pick one table from your own life, such as a class schedule or a playlist. Name its records, its fields and a good key.

**After class:**

- Read the Compressed Sparse Row slides again, and encode and decode one more matrix by hand.
- The File I/O lab is handed out today. It asks for a unique record number for each person in your file format, and that number is a key.

<details><summary>Speaker notes</summary>

Collect the exit questions. Hand out the File I/O lab and point at the key. Teams that had trouble with the empty row in the encoding exercise should redo it.

</details>

## Further Reading

- [Database Introduction](https://comptoolsres.github.io/Database_Introduction.html)
