---
layout: assignment
permalink: /Labs/DatabaseDesign
title: "CS377: Database Design - Database Design"


info:
  purpose: "To design a database for a real set of requirements and document it."
  coursenum: CS377
  points: 100
  goals:
    - To design a database that is atomic, consistent, isolated, and durable (ACID)
    - To implement a database system in the SQL language using a programming language and SQL library
  rubric:
    - weight: 8
      description: "ER diagram sketch"
      preemerging: "ER diagram: the work does not run or open, or at most one of these is in place: entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn."
      beginning: "ER diagram: the work runs only on the simplest case, or only some of these are in place and correct: entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn."
      progressing: "ER diagram: all of these are in place and work, with one minor error or omission: entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn."
      proficient: "ER diagram: all of these are in place, correct, and working as the instructions describe: entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn."
    - weight: 12
      description: "At least three tables with keys"
      preemerging: "Schema: the work does not run or open, or at most one of these is in place: at least three tables, a primary key in each, and foreign key dependencies between them."
      beginning: "Schema: the work runs only on the simplest case, or only some of these are in place and correct: at least three tables, a primary key in each, and foreign key dependencies between them."
      progressing: "Schema: all of these are in place and work, with one minor error or omission: at least three tables, a primary key in each, and foreign key dependencies between them."
      proficient: "Schema: all of these are in place, correct, and working as the instructions describe: at least three tables, a primary key in each, and foreign key dependencies between them."
    - weight: 8
      description: "Schema built with a Python SQL library"
      preemerging: "Schema code: the work does not run or open, or at most one of these is in place: a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start."
      beginning: "Schema code: the work runs only on the simplest case, or only some of these are in place and correct: a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start."
      progressing: "Schema code: all of these are in place and work, with one minor error or omission: a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start."
      proficient: "Schema code: all of these are in place, correct, and working as the instructions describe: a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start."
    - weight: 7
      description: "Data populated"
      preemerging: "Sample data: the work does not run or open, or at most one of these is in place: rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows."
      beginning: "Sample data: the work runs only on the simplest case, or only some of these are in place and correct: rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows."
      progressing: "Sample data: all of these are in place and work, with one minor error or omission: rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows."
      proficient: "Sample data: all of these are in place, correct, and working as the instructions describe: rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows."
    - weight: 5
      description: "Insert mechanism"
      preemerging: "Insert: the work does not run or open, or at most one of these is in place: a function or statement to insert and it works across the tables it touches."
      beginning: "Insert: the work runs only on the simplest case, or only some of these are in place and correct: a function or statement to insert and it works across the tables it touches."
      progressing: "Insert: all of these are in place and work, with one minor error or omission: a function or statement to insert and it works across the tables it touches."
      proficient: "Insert: all of these are in place, correct, and working as the instructions describe: a function or statement to insert and it works across the tables it touches."
    - weight: 5
      description: "Update mechanism"
      preemerging: "Update: the work does not run or open, or at most one of these is in place: a function or statement to update and it changes only the intended rows."
      beginning: "Update: the work runs only on the simplest case, or only some of these are in place and correct: a function or statement to update and it changes only the intended rows."
      progressing: "Update: all of these are in place and work, with one minor error or omission: a function or statement to update and it changes only the intended rows."
      proficient: "Update: all of these are in place, correct, and working as the instructions describe: a function or statement to update and it changes only the intended rows."
    - weight: 5
      description: "Delete mechanism"
      preemerging: "Delete: the work does not run or open, or at most one of these is in place: a function or statement to delete and it deletes only the intended rows."
      beginning: "Delete: the work runs only on the simplest case, or only some of these are in place and correct: a function or statement to delete and it deletes only the intended rows."
      progressing: "Delete: all of these are in place and work, with one minor error or omission: a function or statement to delete and it deletes only the intended rows."
      proficient: "Delete: all of these are in place, correct, and working as the instructions describe: a function or statement to delete and it deletes only the intended rows."
    - weight: 5
      description: "Query across multiple tables"
      preemerging: "Query: the work does not run or open, or at most one of these is in place: a query that spans more than one table and the result is correct."
      beginning: "Query: the work runs only on the simplest case, or only some of these are in place and correct: a query that spans more than one table and the result is correct."
      progressing: "Query: all of these are in place and work, with one minor error or omission: a query that spans more than one table and the result is correct."
      proficient: "Query: all of these are in place, correct, and working as the instructions describe: a query that spans more than one table and the result is correct."
    - weight: 8
      description: "Aggregate query"
      preemerging: "Aggregate: the work does not run or open, or at most one of these is in place: an aggregate function such as an average, the result is correct, and the result is printed."
      beginning: "Aggregate: the work runs only on the simplest case, or only some of these are in place and correct: an aggregate function such as an average, the result is correct, and the result is printed."
      progressing: "Aggregate: all of these are in place and work, with one minor error or omission: an aggregate function such as an average, the result is correct, and the result is printed."
      proficient: "Aggregate: all of these are in place, correct, and working as the instructions describe: an aggregate function such as an average, the result is correct, and the result is printed."
    - weight: 12
      description: "Referential integrity on deletion"
      preemerging: "Integrity: the work does not run or open, or at most one of these is in place: at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain."
      beginning: "Integrity: the work runs only on the simplest case, or only some of these are in place and correct: at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain."
      progressing: "Integrity: all of these are in place and work, with one minor error or omission: at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain."
      proficient: "Integrity: all of these are in place, correct, and working as the instructions describe: at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain."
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
      progressing: "Your README describes the application domain and the schema, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the application domain and the schema, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the ER diagram, the source code, and any SQL or data files the program reads, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (database files generated by a run, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no database files generated by a run, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: singular, descriptive table names, clear key names such as employee_id, and readable function names); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: singular, descriptive table names, clear key names such as employee_id, and readable function names); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Database Integrity Activity"
      rlink: "../Activities/DataIntegrity" 
    - rtitle: "Structured Query Language (SQL) Activity"
      rlink: "../Activities/SQL"    
    - rtitle: "The Relational Database Model Activity"
      rlink: "../Activities/RelationalModel"
      
tags:
  - modeling
  - programming
  
---

## What to Do

In this lab, you will design a database schema (a design of your own, or one you already made) and implement it with a programming language and a database library. Use Python and a SQL library to build, fill and query the database. The application domain is your choice, so be creative.

1. Sketch an ER diagram of your proposed tables. You need at least three tables, each with primary and foreign key dependencies.
2. Write the program that creates the tables and inserts data into them.
3. Add mechanisms to insert, update, delete and query data across multiple tables.
4. Provide at least one aggregate query (*i.e.,* an average).
5. Delete from a dependent table at least once. When you do, make an immediate deletion or update on the parent table, so that referential integrity holds.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, your ER diagram, your source code, and any SQL or data files your program reads.
4. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- The ER diagram shows at least three tables with their primary and foreign keys, and the code matches it.
- You can insert, update, delete and query across more than one table.
- At least one aggregate query runs and prints its result.
- At least one deletion from a dependent table is followed by the matching deletion or update on the parent table.
