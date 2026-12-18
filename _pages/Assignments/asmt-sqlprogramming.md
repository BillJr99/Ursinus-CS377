---
layout: assignment
permalink: /Assignments/SQLProgramming
title: "CS377: Database Design - SQL Programming"


info:
  purpose: "To write a Python program that issues SQL queries and works with the results."
  coursenum: CS377
  points: 100
  goals:
    - To implement a program to create and populate a database using fundamental programming constructs
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan with gaps: some steps, but not how you will test them."
        three: "A clear plan: the tables, the dependents function, and how you will check the coverage rows."
      - description: "Working start"
        one: "Little or no work runs or exists yet."
        two: "Part of the work exists, or it works only on the simplest case (for example create the schema and add one dependent)."
        three: "The core of the program runs on a simple case: the schema is created and one employee's dependents are added, and you can show it."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or a blocker is described, but not what you tried."
        three: "Specific questions about what is hard, with what you already tried."
      - description: "Submitted on time"
        one: "Submitted more than 1 day after the first draft due date."
        two: "Submitted within 1 day after the first draft due date."
        three: "Submitted on or before the first draft due date and time."
      - description: "Documentation"
        one: "No README or comments in what you submitted."
        two: "Your README or comments exist, but leave out how to run it or what is done and not done."
        three: "Your README or comments say what is done, what is not, and how to run it."
      - description: "Files and organization"
        one: "Files are missing or scattered, or build output, IDE files, or old copies are mixed in."
        two: "Most files are present and in order, with one missing item or a few stray items."
        three: "Every file the draft needs is present, in a clear folder layout, with nothing extraneous."
      - description: "Naming"
        one: "Names are default, vague, or misleading, or the names the assignment specifies are not used."
        two: "Some names are descriptive; several are vague or inconsistent."
        three: "You use the names the assignment specifies; every other name follows a reasonable convention that you chose and apply consistently."
  rubric:
    - weight: 15
      description: "Insurance schema created with sqlite3"
      preemerging: "Schema: the work does not run or open, or at most one of these is in place: the sqlite3 library used, every table of the insurance schema created, including DEPENDENTCOVERAGE, and the primary and foreign keys from the reference schema."
      beginning: "Schema: the work runs only on the simplest case, or only some of these are in place and correct: the sqlite3 library used, every table of the insurance schema created, including DEPENDENTCOVERAGE, and the primary and foreign keys from the reference schema."
      progressing: "Schema: all of these are in place and work, with one minor error or omission: the sqlite3 library used, every table of the insurance schema created, including DEPENDENTCOVERAGE, and the primary and foreign keys from the reference schema."
      proficient: "Schema: all of these are in place, correct, and working as the instructions describe: the sqlite3 library used, every table of the insurance schema created, including DEPENDENTCOVERAGE, and the primary and foreign keys from the reference schema."
    - weight: 10
      description: "Records inserted"
      preemerging: "Inserts: the work does not run or open, or at most one of these is in place: sample employees inserted, sample dependents inserted, and inserts run without errors."
      beginning: "Inserts: the work runs only on the simplest case, or only some of these are in place and correct: sample employees inserted, sample dependents inserted, and inserts run without errors."
      progressing: "Inserts: all of these are in place and work, with one minor error or omission: sample employees inserted, sample dependents inserted, and inserts run without errors."
      proficient: "Inserts: all of these are in place, correct, and working as the instructions describe: sample employees inserted, sample dependents inserted, and inserts run without errors."
    - weight: 12
      description: "Function to add an employee's dependents"
      preemerging: "Function: the work does not run or open, or at most one of these is in place: one function that takes the employee, it adds that employee's dependents to the database, and it is called from the program."
      beginning: "Function: the work runs only on the simplest case, or only some of these are in place and correct: one function that takes the employee, it adds that employee's dependents to the database, and it is called from the program."
      progressing: "Function: all of these are in place and work, with one minor error or omission: one function that takes the employee, it adds that employee's dependents to the database, and it is called from the program."
      proficient: "Function: all of these are in place, correct, and working as the instructions describe: one function that takes the employee, it adds that employee's dependents to the database, and it is called from the program."
    - weight: 10
      description: "Look up the employee's dependents"
      preemerging: "Lookup: the work does not run or open, or at most one of these is in place: a query that finds the employee's dependents, it uses the employee's key, and it handles an employee with no dependents."
      beginning: "Lookup: the work runs only on the simplest case, or only some of these are in place and correct: a query that finds the employee's dependents, it uses the employee's key, and it handles an employee with no dependents."
      progressing: "Lookup: all of these are in place and work, with one minor error or omission: a query that finds the employee's dependents, it uses the employee's key, and it handles an employee with no dependents."
      proficient: "Lookup: all of these are in place, correct, and working as the instructions describe: a query that finds the employee's dependents, it uses the employee's key, and it handles an employee with no dependents."
    - weight: 12
      description: "Loop adds a DEPENDENTCOVERAGE row per dependent"
      preemerging: "Loop: the work does not run or open, or at most one of these is in place: a loop over the dependents found, one DEPENDENTCOVERAGE row inserted for each, and no dependent skipped or duplicated."
      beginning: "Loop: the work runs only on the simplest case, or only some of these are in place and correct: a loop over the dependents found, one DEPENDENTCOVERAGE row inserted for each, and no dependent skipped or duplicated."
      progressing: "Loop: all of these are in place and work, with one minor error or omission: a loop over the dependents found, one DEPENDENTCOVERAGE row inserted for each, and no dependent skipped or duplicated."
      proficient: "Loop: all of these are in place, correct, and working as the instructions describe: a loop over the dependents found, one DEPENDENTCOVERAGE row inserted for each, and no dependent skipped or duplicated."
    - weight: 6
      description: "Result shown"
      preemerging: "Verification: the work does not run or open, or at most one of these is in place: a query that prints the DEPENDENTCOVERAGE rows and the printed rows match the dependents."
      beginning: "Verification: the work runs only on the simplest case, or only some of these are in place and correct: a query that prints the DEPENDENTCOVERAGE rows and the printed rows match the dependents."
      progressing: "Verification: all of these are in place and work, with one minor error or omission: a query that prints the DEPENDENTCOVERAGE rows and the printed rows match the dependents."
      proficient: "Verification: all of these are in place, correct, and working as the instructions describe: a query that prints the DEPENDENTCOVERAGE rows and the printed rows match the dependents."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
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
      progressing: "Your README describes the program, answers every bolded question on the page, and says how to run it, with comments or docstrings on the dependents function, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the program, answers every bolded question on the page, and says how to run it, with comments or docstrings on the dependents function, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README and the Python program, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (the database file generated by a run, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no database file generated by a run, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: table and column names that match the reference schema, and a function name that says it adds dependents); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: table and column names that match the reference schema, and a function name that says it adds dependents); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "The Entity Relational (ER) Model Activity"
      rlink: "../Activities/ERModel"
    - rtitle: "The Structured Query Language (SQL) Activity"
      rlink: "../Activities/SQL"    
      
tags:
  - sql
  - programming
  
---

## What to Do

In this assignment, you will write a program to implement the insurance database we considered in class. You may have noticed that it was hard to add a `DEPENDENTCOVERAGE` entry for every dependent of an employee. This time, a function will do it for you. The reference schema is at the bottom of this page.

1. Using the [sqlite3](https://docs.python.org/3/library/sqlite3.html) Python library, write a program that creates the insurance coverage schema. Match the table and column names in the reference schema.
2. Insert records into the tables.
3. Write a function that adds an employee's dependents to the database. Look up the employee's dependents, and in a loop, add a row for each one into the `DEPENDENTCOVERAGE` table.
4. Call your function for at least one employee who has more than one dependent, and print the `DEPENDENTCOVERAGE` rows to check them.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, and your Python program. Match the table and column names in the reference schema below.
4. Leave out any database file your program creates when it runs.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, check each of these:

- Your program creates the tables and columns named in the reference schema.
- Your function adds one `DEPENDENTCOVERAGE` row for every dependent of the employee.
- The program runs from a fresh start, and the database file it creates is not in the ZIP.

## Reference Schema

<iframe height="500px" width="100%" src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FSql-ERModels.zip&title=SQL%20ER%20Models" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>
