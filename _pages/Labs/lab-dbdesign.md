---
layout: assignment
permalink: /Labs/DatabaseDesign
title: "CS377: Database Design - Database Design"


info:
  coursenum: CS377
  points: 100
  goals:
    - To design a database that is atomic, consistent, isolated, and durable (ACID)
    - To implement a database system in the SQL language using a programming language and SQL library
  rubric:
    - weight: 8
      description: "ER diagram sketch"
      preemerging: "ER diagram: at most one of entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn is present, or the work does not run or open."
      beginning: "ER diagram: only some of entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn are present or correct, or the work runs only on the simplest case."
      progressing: "ER diagram: entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn are all present and work, with one minor error or omission."
      proficient: "ER diagram: entities for each table, primary and foreign keys shown, and relationships and cardinalities drawn are all present and correct, and they work as the instructions describe."
    - weight: 12
      description: "At least three tables with keys"
      preemerging: "Schema: at most one of at least three tables, a primary key in each, and foreign key dependencies between them is present, or the work does not run or open."
      beginning: "Schema: only some of at least three tables, a primary key in each, and foreign key dependencies between them are present or correct, or the work runs only on the simplest case."
      progressing: "Schema: at least three tables, a primary key in each, and foreign key dependencies between them are all present and work, with one minor error or omission."
      proficient: "Schema: at least three tables, a primary key in each, and foreign key dependencies between them are all present and correct, and they work as the instructions describe."
    - weight: 8
      description: "Schema built with a Python SQL library"
      preemerging: "Schema code: at most one of a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start is present, or the work does not run or open."
      beginning: "Schema code: only some of a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start are present or correct, or the work runs only on the simplest case."
      progressing: "Schema code: a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start are all present and work, with one minor error or omission."
      proficient: "Schema code: a Python SQL library used to run the CREATE statements, the tables match the ER diagram, and the program runs from a clean start are all present and correct, and they work as the instructions describe."
    - weight: 7
      description: "Data populated"
      preemerging: "Sample data: at most one of rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows is present, or the work does not run or open."
      beginning: "Sample data: only some of rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows are present or correct, or the work runs only on the simplest case."
      progressing: "Sample data: rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows are all present and work, with one minor error or omission."
      proficient: "Sample data: rows inserted into every table, enough rows to show the relationships, and foreign keys that point to real rows are all present and correct, and they work as the instructions describe."
    - weight: 5
      description: "Insert mechanism"
      preemerging: "Insert: at most one of a function or statement to insert and it works across the tables it touches is present, or the work does not run or open."
      beginning: "Insert: only some of a function or statement to insert and it works across the tables it touches are present or correct, or the work runs only on the simplest case."
      progressing: "Insert: a function or statement to insert and it works across the tables it touches are all present and work, with one minor error or omission."
      proficient: "Insert: a function or statement to insert and it works across the tables it touches are all present and correct, and they work as the instructions describe."
    - weight: 5
      description: "Update mechanism"
      preemerging: "Update: at most one of a function or statement to update and it changes only the intended rows is present, or the work does not run or open."
      beginning: "Update: only some of a function or statement to update and it changes only the intended rows are present or correct, or the work runs only on the simplest case."
      progressing: "Update: a function or statement to update and it changes only the intended rows are all present and work, with one minor error or omission."
      proficient: "Update: a function or statement to update and it changes only the intended rows are all present and correct, and they work as the instructions describe."
    - weight: 5
      description: "Delete mechanism"
      preemerging: "Delete: at most one of a function or statement to delete and it deletes only the intended rows is present, or the work does not run or open."
      beginning: "Delete: only some of a function or statement to delete and it deletes only the intended rows are present or correct, or the work runs only on the simplest case."
      progressing: "Delete: a function or statement to delete and it deletes only the intended rows are all present and work, with one minor error or omission."
      proficient: "Delete: a function or statement to delete and it deletes only the intended rows are all present and correct, and they work as the instructions describe."
    - weight: 5
      description: "Query across multiple tables"
      preemerging: "Query: at most one of a query that spans more than one table and the result is correct is present, or the work does not run or open."
      beginning: "Query: only some of a query that spans more than one table and the result is correct are present or correct, or the work runs only on the simplest case."
      progressing: "Query: a query that spans more than one table and the result is correct are all present and work, with one minor error or omission."
      proficient: "Query: a query that spans more than one table and the result is correct are all present and correct, and they work as the instructions describe."
    - weight: 8
      description: "Aggregate query"
      preemerging: "Aggregate: at most one of an aggregate function such as an average, the result is correct, and the result is printed is present, or the work does not run or open."
      beginning: "Aggregate: only some of an aggregate function such as an average, the result is correct, and the result is printed are present or correct, or the work runs only on the simplest case."
      progressing: "Aggregate: an aggregate function such as an average, the result is correct, and the result is printed are all present and work, with one minor error or omission."
      proficient: "Aggregate: an aggregate function such as an average, the result is correct, and the result is printed are all present and correct, and they work as the instructions describe."
    - weight: 12
      description: "Referential integrity on deletion"
      preemerging: "Integrity: at most one of at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain is present, or the work does not run or open."
      beginning: "Integrity: only some of at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain are present or correct, or the work runs only on the simplest case."
      progressing: "Integrity: at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain are all present and work, with one minor error or omission."
      proficient: "Integrity: at least one deletion from a dependent table, an immediate deletion or update on the parent table, and no orphaned rows remain are all present and correct, and they work as the instructions describe."
    - weight: 5
      description: "Submitted on time"
      preemerging: "Submitted 6 to 10 days late, so the 10% per day late penalty applies and the deliverable is about to close (it closes 10 days after the due date, and nothing is accepted in finals week)."
      beginning: "Submitted 2 to 5 days late, and the 10% per day late penalty applies."
      progressing: "Submitted within 1 day after the due date, and the 10% late penalty for that day applies."
      proficient: "Submitted on or before the due date and time, with no late penalty."
    - weight: 3
      description: "Submission logistics"
      preemerging: "The submission cannot be found or opened, or it is not the file type asked for (one ZIP file exported from the project, submitted in Canvas)."
      beginning: "Submitted, but in the wrong format or place, split into several submissions, or with links that do not work, so the grader had to search or ask you."
      progressing: "Submitted as one ZIP file exported from the project, submitted in Canvas with one minor problem, such as a link that needs permission or a name that does not match the instructions."
      proficient: "Submitted as one ZIP file exported from the project, submitted in Canvas, in one submission, with every link and attachment opening."
    - weight: 5
      description: "Documentation"
      preemerging: "No README, or it is a template with nothing filled in."
      beginning: "The README is present but thin: it leaves out several things the instructions ask for, or a grader could not tell how to run or read the work."
      progressing: "A README describes the application domain and the schema, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points, with one small gap such as a missing run step or one unanswered question."
      proficient: "A README describes the application domain and the schema, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or the submission is empty or will not open."
      beginning: "Several required items are missing, empty, or do not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the ER diagram, the source code, and any SQL or data files the program reads, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Large unrelated material is included (database files generated by a run, compiled files, virtual environments, or IDE files), or a secret such as a password or key is in the submission."
      beginning: "Several stray items are included, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "One stray item is included, such as a single temporary file or one old copy."
      proficient: "Only what was asked for is included: no database files generated by a run, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
    - weight: 3
      description: "Organization"
      preemerging: "Items are in no clear order or place, so the grader has to hunt for each part."
      beginning: "Some structure exists, but a file sits in an odd place or the formatting is inconsistent in several places."
      progressing: "The layout is clear, with one place where a file sits in an odd place or the formatting is inconsistent."
      proficient: "The layout is clear: source, data, and the README are in a clear folder layout, with code in a logical order and consistent formatting."
    - weight: 2
      description: "Naming"
      preemerging: "Names are default, misleading, or random, so no file, table, or item can be identified from its name alone."
      beginning: "Some names are descriptive, but several are vague or inconsistent, or the names the assignment specifies are not used."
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

In this lab, you will create (or use an existing design of your own creation) a database schema, and implement that design using a programming language and database library.  Your schema should utilize primary and foreign keys, and use Python and a SQL library to construct, populate, and query that database.

Begin by sketching an ER diagram of your proposed database tables.  You should have at least three tables, each with primary and foreign key dependencies.  You should provide at least one aggregate query (*i.e.,* an average), and mechanisms to insert, update, delete, and query data across multiple tables.  When a deletion is made to a dependent table (which should occur at least once), an immediate deletion/update should be made on the parent table to ensure referential integrity.

The application domain is your choice, so feel free to be creative here!

## Exporting your Project for Submission

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  