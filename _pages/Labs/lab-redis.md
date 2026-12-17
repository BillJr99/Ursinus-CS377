---
layout: assignment
permalink: /Labs/Redis
title: "CS377: Database Design - Graph Databases with Redis"


info:
  purpose: "To store and query a graph in Redis with RedisGraph."
  coursenum: CS377
  points: 100
  goals:
    - To create a graph database schema and implementation with an appropriate application domain
  rubric:
    - weight: 8
      description: "Redis database with RedisGraph"
      preemerging: "Database setup: the work does not run or open, or at most one of these is in place: a Redis database created, the RedisGraph module enabled, and setup steps recorded in the README."
      beginning: "Database setup: the work runs only on the simplest case, or only some of these are in place and correct: a Redis database created, the RedisGraph module enabled, and setup steps recorded in the README."
      progressing: "Database setup: all of these are in place and work, with one minor error or omission: a Redis database created, the RedisGraph module enabled, and setup steps recorded in the README."
      proficient: "Database setup: all of these are in place, correct, and working as the instructions describe: a Redis database created, the RedisGraph module enabled, and setup steps recorded in the README."
    - weight: 8
      description: "Python connection with redis-py"
      preemerging: "Connection: the work does not run or open, or at most one of these is in place: the redis-py library used, the program connects to the graph, and connection details kept out of the source code."
      beginning: "Connection: the work runs only on the simplest case, or only some of these are in place and correct: the redis-py library used, the program connects to the graph, and connection details kept out of the source code."
      progressing: "Connection: all of these are in place and work, with one minor error or omission: the redis-py library used, the program connects to the graph, and connection details kept out of the source code."
      proficient: "Connection: all of these are in place, correct, and working as the instructions describe: the redis-py library used, the program connects to the graph, and connection details kept out of the source code."
    - weight: 12
      description: "Read the GEDCOM file"
      preemerging: "Reader: the work does not run or open, or at most one of these is in place: each line split into level, tag, and data, each INDI and FAM record handled, and names and family links extracted."
      beginning: "Reader: the work runs only on the simplest case, or only some of these are in place and correct: each line split into level, tag, and data, each INDI and FAM record handled, and names and family links extracted."
      progressing: "Reader: all of these are in place and work, with one minor error or omission: each line split into level, tag, and data, each INDI and FAM record handled, and names and family links extracted."
      proficient: "Reader: all of these are in place, correct, and working as the instructions describe: each line split into level, tag, and data, each INDI and FAM record handled, and names and family links extracted."
    - weight: 12
      description: "A node for each person"
      preemerging: "Nodes: the work does not run or open, or at most one of these is in place: one node per person identified, the name stored on the node, and no person created twice."
      beginning: "Nodes: the work runs only on the simplest case, or only some of these are in place and correct: one node per person identified, the name stored on the node, and no person created twice."
      progressing: "Nodes: all of these are in place and work, with one minor error or omission: one node per person identified, the name stored on the node, and no person created twice."
      proficient: "Nodes: all of these are in place, correct, and working as the instructions describe: one node per person identified, the name stored on the node, and no person created twice."
    - weight: 12
      description: "An edge for each relationship"
      preemerging: "Edges: the work does not run or open, or at most one of these is in place: one edge per relationship, each edge joins the right two people, and each edge typed (spouse, child, and so on)."
      beginning: "Edges: the work runs only on the simplest case, or only some of these are in place and correct: one edge per relationship, each edge joins the right two people, and each edge typed (spouse, child, and so on)."
      progressing: "Edges: all of these are in place and work, with one minor error or omission: one edge per relationship, each edge joins the right two people, and each edge typed (spouse, child, and so on)."
      proficient: "Edges: all of these are in place, correct, and working as the instructions describe: one edge per relationship, each edge joins the right two people, and each edge typed (spouse, child, and so on)."
    - weight: 15
      description: "Query with at least two links"
      preemerging: "Query: the work does not run or open, or at most one of these is in place: a relationship that crosses at least two links (aunts and uncles, grandparents, or cousins), the query runs, and the result is correct for your GEDCOM file."
      beginning: "Query: the work runs only on the simplest case, or only some of these are in place and correct: a relationship that crosses at least two links (aunts and uncles, grandparents, or cousins), the query runs, and the result is correct for your GEDCOM file."
      progressing: "Query: all of these are in place and work, with one minor error or omission: a relationship that crosses at least two links (aunts and uncles, grandparents, or cousins), the query runs, and the result is correct for your GEDCOM file."
      proficient: "Query: all of these are in place, correct, and working as the instructions describe: a relationship that crosses at least two links (aunts and uncles, grandparents, or cousins), the query runs, and the result is correct for your GEDCOM file."
    - weight: 8
      description: "Query output"
      preemerging: "Output: the work does not run or open, or at most one of these is in place: the results print in readable form and the relationship being asked is labeled."
      beginning: "Output: the work runs only on the simplest case, or only some of these are in place and correct: the results print in readable form and the relationship being asked is labeled."
      progressing: "Output: all of these are in place and work, with one minor error or omission: the results print in readable form and the relationship being asked is labeled."
      proficient: "Output: all of these are in place, correct, and working as the instructions describe: the results print in readable form and the relationship being asked is labeled."
    - weight: 5
      description: "Submitted on time"
      preemerging: "Submitted 6 to 10 days late, so the 10% per day late penalty applies and the deliverable is about to close (it closes 10 days after the due date, and nothing is accepted in finals week)."
      beginning: "Submitted 2 to 5 days late, and the 10% per day late penalty applies."
      progressing: "Submitted within 1 day after the due date, and the 10% late penalty for that day applies."
      proficient: "Submitted on or before the due date and time, with no late penalty."
    - weight: 3
      description: "Submission logistics"
      preemerging: "The grader cannot find or open your submission, or it is not the file type asked for (one ZIP file exported from the project, submitted in Canvas)."
      beginning: "You submitted, but in the wrong format or place, split across several submissions, or with links that do not work, so the grader had to search or ask you."
      progressing: "You submitted one ZIP file exported from the project in Canvas, with one minor problem, such as a link that needs permission or a name that does not match the instructions."
      proficient: "You submitted one ZIP file exported from the project in Canvas, in one submission, and every link and attachment opens."
    - weight: 5
      description: "Documentation"
      preemerging: "You have no README, or it is a template with nothing filled in."
      beginning: "Your README leaves out several things the instructions ask for, or a grader could not tell how to run or read your work."
      progressing: "Your README describes the graph design, states the relationship your query finds, answers every bolded question on the page, and says how to start the database and run the program, with comments at the non-obvious points, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the graph design, states the relationship your query finds, answers every bolded question on the page, and says how to start the database and run the program, with comments at the non-obvious points, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the source code, the GEDCOM file you used, and the database setup notes, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (Redis data or dump files, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no Redis data or dump files, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
    - weight: 3
      description: "Organization"
      preemerging: "Your items are in no clear order or place, so the grader has to hunt for each part."
      beginning: "Your submission has some structure, but a file sits in an odd place or the formatting is inconsistent in several places."
      progressing: "Your layout is clear, except one file sits in an odd place or the formatting is inconsistent in one spot."
      proficient: "Your layout is clear: source, data, and the README sit in a clear folder layout, with code in a logical order and consistent formatting."
    - weight: 2
      description: "Naming"
      preemerging: "Your names are default, misleading, or random, so no file, table, or item can be identified from its name alone."
      beginning: "Some of your names are descriptive, but several are vague or inconsistent, or you did not use the names the assignment specifies."
      progressing: "You use the names the assignment specifies (here: node labels and edge types that name the thing, such as Person and PARENT_OF, and descriptive function names); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: node labels and edge types that name the thing, such as Person and PARENT_OF, and descriptive function names); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "NoSQL Modeling Activity"
      rlink: "../Activities/NoSQL/DataModels" 
    - rtitle: "Redis Data Structures and Caching Activity"
      rlink: "../Activities/Redis"
      
tags:
  - nosql
  - graph
  - programming
  
---

In this lab, you will create a graph database schema design including graph-based relationships.  

Using [Redis](https://redis.com/), create a graph database and connect to it from a Python program using the [redis-py](https://redis-py.readthedocs.io/en/stable/) library.  When you create your database, enable the RedisGraph module!

Read a GEDCOM file, and create a node for each person that you identify.  For each relationship, create an edge.  Write a query to output a particular set of relationships.  You can choose the relationship, but it should include at least two links.  For example, aunts and uncles, grandparents, or cousins, as opposed to parents or siblings.

### The GEDCOM File Format and Specification

The [FamilySearch GEDCOM Specification](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) was developed by the Family History Department of The Church of Jesus Christ of Latter-day Saints, and released under the [Apache 2.0](http://www.apache.org/licenses/LICENSE-2.0) license.

#### Reading the Records File

The GEDCOM file format uses a line-based hierarchical structure to represent individuals and relationships.  Each line has roughly the same format, with each field separated by spaces:

```
NUM TYPE DATA
```

For example:

```
0 @I1@ INDI
1 NAME Kelly /Lee/
2 SURN Lee
2 GIVN Kelly
1 SEX F
1 BIRT
2 DATE 1 Jan 1990
2 PLAC Collegeville, Pennsylvania, United States of America
1 FAMC @F1@
0 @I2@ INDI
1 NAME Chris /Lee/
2 SURN Lee
2 GIVN Chris
1 SEX M
1 FAMC @F1@
0 @F1@ FAM
1 WIFE @I1@
1 CHIL @I2@
```

In this example, Kelly Lee has one child named Chris.  On each line, the number represents the level in the hierarchy; higher numbers represent data within the umbrella of the higher number that came above.  You might think of this example according to that hierarchy:

- 0 @I1@ INDI
  - 1 NAME Kelly /Lee/
    - 2 SURN Lee
    - 2 GIVN Kelly
  - 1 SEX F
  - 1 BIRT
    - 2 DATE 1 Jan 1990
    - 2 PLAC Collegeville, Pennsylvania, United States of America
  - 1 FAMC @F1@
- 0 @I2@ INDI
  - 1 NAME Chris /Lee/
    - 2 SURN Lee
    - 2 GIVN Chris
  - 1 SEX M
  - 1 FAMC @F1@
- 0 @F1@ FAM
  - 1 WIFE @I1@
  - 1 CHIL @I2@
  
The first line (`0 @I1@ INDI`) specifies that an individual is being defined.  The `1 NAME Kelly /Lee/` line indicates that the person's name is Kelly Lee (the slashes indicate the person's surname, as opposed to their given name; keep in mind that this is not always the person's "last name").  Specifically, Kelly Lee is the name of the person referred to by `@I1@`, because it appears below that line in the hierarchy.  In general, if you read the file one-line-at-a-time, each time you encounter a `0` line, you're defining a new person or family structure.  You can read the first two tokens of each line, after tokenizing by space, to determine the hierarchy number and record type/identifier.  The rest of the line is the data associated with the record, which you can de-tokenize (or append, or extract from the text of the line) and store in a variable.

Example files can be found on the [GEDCOM website](https://www.gedcom.org/samples.html).  The GEDCOM file format specification is large and detailed; it is not necessary to process every type of relationship.  At a minimum, you should extract the names of individuals and their familial relationships (*i.e.*, spouse, children, *etc*).  You are welcome, and encouraged, to extract additional information as your creativity allows!

## What to Turn In

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout; this page does not require specific names.
3. Include a README that answers every bolded question on this page, your source code, the GEDCOM file you used, and your database setup notes.
4. Leave out Redis data and dump files.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.
