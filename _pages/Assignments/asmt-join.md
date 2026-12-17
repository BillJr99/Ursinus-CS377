---
layout: assignment
permalink: /Assignments/Join
title: "CS377: Database Design - The SQL Join"


info:
  purpose: "To write SQL queries that join tables and combine their records."
  coursenum: CS377
  points: 100
  rubric:
    - weight: 20
      description: "Join syntax and join type (Chapter 10 Exercises 1 and 2)"
      preemerging: "Join statements: the work does not run or open, or at most one of these is in place: each join written with explicit JOIN ... ON ... (no comma-separated tables), the join type named (INNER, LEFT, RIGHT, FULL OUTER) matches the question, and the ON condition uses the shared column."
      beginning: "Join statements: the work runs only on the simplest case, or only some of these are in place and correct: each join written with explicit JOIN ... ON ... (no comma-separated tables), the join type named (INNER, LEFT, RIGHT, FULL OUTER) matches the question, and the ON condition uses the shared column."
      progressing: "Join statements: all of these are in place and work, with one minor error or omission: each join written with explicit JOIN ... ON ... (no comma-separated tables), the join type named (INNER, LEFT, RIGHT, FULL OUTER) matches the question, and the ON condition uses the shared column."
      proficient: "Join statements: all of these are in place, correct, and working as the instructions describe: each join written with explicit JOIN ... ON ... (no comma-separated tables), the join type named (INNER, LEFT, RIGHT, FULL OUTER) matches the question, and the ON condition uses the shared column."
    - weight: 5
      description: "Read the tables first: join columns and unmatched rows"
      preemerging: "Hand tracing: the work does not run or open, or at most one of these is in place: the shared join column or columns identified and the rows that will not find a match listed."
      beginning: "Hand tracing: the work runs only on the simplest case, or only some of these are in place and correct: the shared join column or columns identified and the rows that will not find a match listed."
      progressing: "Hand tracing: all of these are in place and work, with one minor error or omission: the shared join column or columns identified and the rows that will not find a match listed."
      proficient: "Hand tracing: all of these are in place, correct, and working as the instructions describe: the shared join column or columns identified and the rows that will not find a match listed."
    - weight: 20
      description: "Result tables"
      preemerging: "Result tables: the work does not run or open, or at most one of these is in place: every row the join produces is shown, no missing matches and no invented rows, and a table for each exercise and join type asked."
      beginning: "Result tables: the work runs only on the simplest case, or only some of these are in place and correct: every row the join produces is shown, no missing matches and no invented rows, and a table for each exercise and join type asked."
      progressing: "Result tables: all of these are in place and work, with one minor error or omission: every row the join produces is shown, no missing matches and no invented rows, and a table for each exercise and join type asked."
      proficient: "Result tables: all of these are in place, correct, and working as the instructions describe: every row the join produces is shown, no missing matches and no invented rows, and a table for each exercise and join type asked."
    - weight: 15
      description: "NULLs for unmatched rows in outer joins"
      preemerging: "Outer join results: the work does not run or open, or at most one of these is in place: preserved unmatched rows are shown, NULL appears in the columns from the other table, and rows with NULL in the join column are treated as matching nothing."
      beginning: "Outer join results: the work runs only on the simplest case, or only some of these are in place and correct: preserved unmatched rows are shown, NULL appears in the columns from the other table, and rows with NULL in the join column are treated as matching nothing."
      progressing: "Outer join results: all of these are in place and work, with one minor error or omission: preserved unmatched rows are shown, NULL appears in the columns from the other table, and rows with NULL in the join column are treated as matching nothing."
      proficient: "Outer join results: all of these are in place, correct, and working as the instructions describe: preserved unmatched rows are shown, NULL appears in the columns from the other table, and rows with NULL in the join column are treated as matching nothing."
    - weight: 15
      description: "Explanation of kept and dropped rows"
      preemerging: "Explanations: the work does not run or open, or at most one of these is in place: one or two sentences for each unmatched row, each names which side of the join the row came from, and each says why the row was kept or dropped for that join type."
      beginning: "Explanations: the work runs only on the simplest case, or only some of these are in place and correct: one or two sentences for each unmatched row, each names which side of the join the row came from, and each says why the row was kept or dropped for that join type."
      progressing: "Explanations: all of these are in place and work, with one minor error or omission: one or two sentences for each unmatched row, each names which side of the join the row came from, and each says why the row was kept or dropped for that join type."
      proficient: "Explanations: all of these are in place, correct, and working as the instructions describe: one or two sentences for each unmatched row, each names which side of the join the row came from, and each says why the row was kept or dropped for that join type."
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
      progressing: "Your README lists which exercises you completed, answers every bolded question on the page, and explains any assumption you made, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README lists which exercises you completed, answers every bolded question on the page, and explains any assumption you made, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README and your SQL statements, result tables, and explanations for Exercises 1 and 2 of Chapter 10, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (unrelated files, scratch work, or old copies of earlier drafts), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no unrelated files, scratch work, or old copies of earlier drafts, and no secrets."
    - weight: 3
      description: "Organization"
      preemerging: "Your items are in no clear order or place, so the grader has to hunt for each part."
      beginning: "Some structure exists, but an answer is out of order or unlabeled in several places."
      progressing: "The layout is clear, with one place where an answer is out of order or unlabeled."
      proficient: "Your layout is clear: answers are grouped by exercise in the order the textbook lists them, each labeled with its exercise number."
    - weight: 2
      description: "Naming"
      preemerging: "Your names are default, misleading, or random, so no file, table, or item can be identified from its name alone."
      beginning: "Some of your names are descriptive, but several are vague or inconsistent, or you did not use the names the assignment specifies."
      progressing: "You use the names the assignment specifies (here: answers labeled with the exercise number and join type, for example ex1-left-join); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: answers labeled with the exercise number and join type, for example ex1-left-join); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  goals:
    - To read and interpret relational models for database systems according to specifications
  readings:
    - rtitle: "SQL Join Activity"
      rlink: "../Activities/Modeling/Join" 
      
tags:
  - joins
  - modeling
  
---

## Purpose

Joins are the mechanism that makes a *normalized* database usable: once we split data into multiple tables to eliminate redundancy and anomalies, joins are how we reassemble it to answer questions.  Practicing joins on paper - predicting exactly which rows appear in the result before running anything - is how database professionals debug queries that return too many rows, too few rows, or unexpected `NULL`s.  This assignment builds that prediction skill.

## Task

Complete Exercises 1 and 2 in Chapter 10 of the Database Design textbook.

For each exercise:

1. **Read the tables first.**  Identify the join column(s) shared between the tables, and note any rows that will *not* find a match on the other side - these unmatched rows are what distinguish the join types.
2. **Write the SQL statement** for the requested join, using explicit `INNER JOIN` / `LEFT JOIN` / `RIGHT JOIN` / `FULL OUTER JOIN ... ON ...` syntax rather than comma-separated tables.
3. **Show the result table** row by row, including `NULL` values in unmatched columns where an outer join preserves a row.
4. **Explain in one or two sentences** why each unmatched row was kept or dropped for that join type.

If you are unsure how to trace a join by hand, work through the step-by-step walkthrough in the [SQL Join Activity](../Activities/Modeling/Join) first - it traces an inner, left, right, and full outer join on the same pair of small tables.

**A common pitfall:** rows with `NULL` in the join column match *nothing* - not even other `NULL`s.  Watch for these when deciding which rows pair up.

## Criteria

Your submission is complete when you can check off each of the following:

- [ ] Each join is written in explicit `JOIN ... ON ...` syntax and names the correct join type for the question asked.
- [ ] Each result table contains exactly the rows the join produces - no missing matches, no invented rows.
- [ ] Unmatched rows preserved by outer joins show `NULL` in the columns from the other table.
- [ ] For every row that appears in one join type's result but not another's, your explanation identifies which side of the join it came from and why it was kept or dropped.
- [ ] Your README answers all bolded questions on this page.

## What to Turn In

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout; this page does not require specific names.
3. Include a README that answers every bolded question on this page, and your SQL statements, result tables, and explanations for Chapter 10 Exercises 1 and 2, each labeled with its exercise number and join type.
4. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.
