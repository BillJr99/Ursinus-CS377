---
layout: assignment
permalink: /Labs/Schemas
title: "CS377: Database Design - Schemas"


info:
  purpose: "To map graduation requirements onto a relational schema."
  coursenum: CS377
  points: 100
  goals:
    - To create a database schema that handles relational references
  rubric:
    - weight: 15
      description: "Schema design for graduation requirements"
      preemerging: "Design: the work does not run or open, or at most one of these is in place: a table for courses, a table for requirements, and keys that connect them."
      beginning: "Design: the work runs only on the simplest case, or only some of these are in place and correct: a table for courses, a table for requirements, and keys that connect them."
      progressing: "Design: all of these are in place and work, with one minor error or omission: a table for courses, a table for requirements, and keys that connect them."
      proficient: "Design: all of these are in place, correct, and working as the instructions describe: a table for courses, a table for requirements, and keys that connect them."
    - weight: 15
      description: "Course to requirement mapping table"
      preemerging: "Mapping table: the work does not run or open, or at most one of these is in place: one row maps a course ID to a requirement ID, several rows allowed for the same course, and the 1:many relationship works."
      beginning: "Mapping table: the work runs only on the simplest case, or only some of these are in place and correct: one row maps a course ID to a requirement ID, several rows allowed for the same course, and the 1:many relationship works."
      progressing: "Mapping table: all of these are in place and work, with one minor error or omission: one row maps a course ID to a requirement ID, several rows allowed for the same course, and the 1:many relationship works."
      proficient: "Mapping table: all of these are in place, correct, and working as the instructions describe: one row maps a course ID to a requirement ID, several rows allowed for the same course, and the 1:many relationship works."
    - weight: 10
      description: "Primary and foreign keys"
      preemerging: "Keys: the work does not run or open, or at most one of these is in place: a primary key in each table and foreign keys that reference the parent tables."
      beginning: "Keys: the work runs only on the simplest case, or only some of these are in place and correct: a primary key in each table and foreign keys that reference the parent tables."
      progressing: "Keys: all of these are in place and work, with one minor error or omission: a primary key in each table and foreign keys that reference the parent tables."
      proficient: "Keys: all of these are in place, correct, and working as the instructions describe: a primary key in each table and foreign keys that reference the parent tables."
    - weight: 15
      description: "CREATE TABLE statements"
      preemerging: "Table creation: the work does not run or open, or at most one of these is in place: a CREATE TABLE statement for each table, statements that run without errors, and tables that match your design."
      beginning: "Table creation: the work runs only on the simplest case, or only some of these are in place and correct: a CREATE TABLE statement for each table, statements that run without errors, and tables that match your design."
      progressing: "Table creation: all of these are in place and work, with one minor error or omission: a CREATE TABLE statement for each table, statements that run without errors, and tables that match your design."
      proficient: "Table creation: all of these are in place, correct, and working as the instructions describe: a CREATE TABLE statement for each table, statements that run without errors, and tables that match your design."
    - weight: 15
      description: "INSERT INTO statements"
      preemerging: "Data: the work does not run or open, or at most one of these is in place: INSERT INTO for each table, rows that insert without errors, and data that respects the foreign keys."
      beginning: "Data: the work runs only on the simplest case, or only some of these are in place and correct: INSERT INTO for each table, rows that insert without errors, and data that respects the foreign keys."
      progressing: "Data: all of these are in place and work, with one minor error or omission: INSERT INTO for each table, rows that insert without errors, and data that respects the foreign keys."
      proficient: "Data: all of these are in place, correct, and working as the instructions describe: INSERT INTO for each table, rows that insert without errors, and data that respects the foreign keys."
    - weight: 5
      description: "One course satisfying multiple requirements"
      preemerging: "Example: the work does not run or open, or at most one of these is in place: a course that meets two or more requirements and that course appearing in the mapping table more than once."
      beginning: "Example: the work runs only on the simplest case, or only some of these are in place and correct: a course that meets two or more requirements and that course appearing in the mapping table more than once."
      progressing: "Example: all of these are in place and work, with one minor error or omission: a course that meets two or more requirements and that course appearing in the mapping table more than once."
      proficient: "Example: all of these are in place, correct, and working as the instructions describe: a course that meets two or more requirements and that course appearing in the mapping table more than once."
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
      progressing: "Your README describes the design and each table, answers every bolded question on the page, and says how to run the SQL, with comments in the SQL file, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the design and each table, answers every bolded question on the page, and says how to run the SQL, with comments in the SQL file, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the schema design, and the SQL file with the CREATE TABLE and INSERT INTO statements, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (database files generated by a run, scratch work, or old copies), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no database files generated by a run, scratch work, or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: descriptive table names such as course and requirement, and key names such as course_id); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: descriptive table names such as course and requirement, and key names such as course_id); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Data Modeling and Schemas Activity"
      rlink: "../Activities/Modeling/Schemas" 
      
tags:
  - schemas
  - programming
  
---

## What to Do

In this lab, you will create a database schema design that includes hierarchical relationships.

Consider planning your graduation requirements. A course can meet several requirements at once, both for your major and for the college, and you must take a certain number of courses for each requirement.

1. Design a schema, with tables and keys, that helps you satisfy these requirements. A good start is a table just for requirements, which maps one course ID to one requirement ID. Several entries may share the same course ID. That is the 1:many relationship of a hierarchical model.
2. Create the tables with SQL `CREATE TABLE` statements.
3. Insert data into each table with `INSERT INTO` commands.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, your schema design, and the SQL file with your `CREATE TABLE` and `INSERT INTO` statements.
4. Leave out database files created by running your SQL.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- Your design shows every table and key, including the table that maps courses to requirements.
- One course can satisfy more than one requirement in your data.
- Your SQL file creates the tables and inserts the data when you run it from the start.
