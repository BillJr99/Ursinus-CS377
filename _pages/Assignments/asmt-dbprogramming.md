---
layout: assignment
permalink: /Assignments/DatabaseProgramming
title: "CS377: Database Design - Database Programming"


info:
  purpose: "To write a Python program that reads and writes a database through SQL and a database driver."
  coursenum: CS377
  points: 100
  goals:
    - To manipulate databases through a programmatic interface
    - To utilize SQL libraries in a programming language
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan with gaps: some steps, but not how you will test them."
        three: "A clear plan: the schema, the data to insert, and the queries, with how you will check each."
      - description: "Working start"
        one: "Little or no work runs or exists yet."
        two: "Part of the work exists, or it works only on the simplest case (for example connect and create one table)."
        three: "The core of the program runs on a simple case: it connects, creates at least one table, and inserts a row, and you can show it."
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
    - weight: 10
      description: "Connection details kept out of the code"
      preemerging: "Configuration: the work does not run or open, or at most one of these is in place: connection details read from a .env file with python-dotenv and os.getenv, no credentials hard-coded in source, and .env listed in .gitignore, with a .env.example of placeholder values included."
      beginning: "Configuration: the work runs only on the simplest case, or only some of these are in place and correct: connection details read from a .env file with python-dotenv and os.getenv, no credentials hard-coded in source, and .env listed in .gitignore, with a .env.example of placeholder values included."
      progressing: "Configuration: all of these are in place and work, with one minor error or omission: connection details read from a .env file with python-dotenv and os.getenv, no credentials hard-coded in source, and .env listed in .gitignore, with a .env.example of placeholder values included."
      proficient: "Configuration: all of these are in place, correct, and working as the instructions describe: connection details read from a .env file with python-dotenv and os.getenv, no credentials hard-coded in source, and .env listed in .gitignore, with a .env.example of placeholder values included."
    - weight: 10
      description: "Schema with at least three tables"
      preemerging: "Schema: the work does not run or open, or at most one of these is in place: at least three tables, foreign keys linking them, and at least one 1:many relationship."
      beginning: "Schema: the work runs only on the simplest case, or only some of these are in place and correct: at least three tables, foreign keys linking them, and at least one 1:many relationship."
      progressing: "Schema: all of these are in place and work, with one minor error or omission: at least three tables, foreign keys linking them, and at least one 1:many relationship."
      proficient: "Schema: all of these are in place, correct, and working as the instructions describe: at least three tables, foreign keys linking them, and at least one 1:many relationship."
    - weight: 5
      description: "Schema drawn before implementing"
      preemerging: "Schema drawing: the work does not run or open, or at most one of these is in place: a diagram of the tables and keys is included and the diagram matches the tables the program creates."
      beginning: "Schema drawing: the work runs only on the simplest case, or only some of these are in place and correct: a diagram of the tables and keys is included and the diagram matches the tables the program creates."
      progressing: "Schema drawing: all of these are in place and work, with one minor error or omission: a diagram of the tables and keys is included and the diagram matches the tables the program creates."
      proficient: "Schema drawing: all of these are in place, correct, and working as the instructions describe: a diagram of the tables and keys is included and the diagram matches the tables the program creates."
    - weight: 10
      description: "Class per table with a SQL-string method"
      preemerging: "Table classes: the work does not run or open, or at most one of these is in place: one class for each table, a method that returns a string of SQL insert code with the field values, and the generated SQL is valid for your engine."
      beginning: "Table classes: the work runs only on the simplest case, or only some of these are in place and correct: one class for each table, a method that returns a string of SQL insert code with the field values, and the generated SQL is valid for your engine."
      progressing: "Table classes: all of these are in place and work, with one minor error or omission: one class for each table, a method that returns a string of SQL insert code with the field values, and the generated SQL is valid for your engine."
      proficient: "Table classes: all of these are in place, correct, and working as the instructions describe: one class for each table, a method that returns a string of SQL insert code with the field values, and the generated SQL is valid for your engine."
    - weight: 10
      description: "Create and insert executed"
      preemerging: "Execution: the work does not run or open, or at most one of these is in place: each statement is executed to create the tables and insert the records, data is read from a text file for repeat testing, and the program runs from start to finish without errors."
      beginning: "Execution: the work runs only on the simplest case, or only some of these are in place and correct: each statement is executed to create the tables and insert the records, data is read from a text file for repeat testing, and the program runs from start to finish without errors."
      progressing: "Execution: all of these are in place and work, with one minor error or omission: each statement is executed to create the tables and insert the records, data is read from a text file for repeat testing, and the program runs from start to finish without errors."
      proficient: "Execution: all of these are in place, correct, and working as the instructions describe: each statement is executed to create the tables and insert the records, data is read from a text file for repeat testing, and the program runs from start to finish without errors."
    - weight: 12
      description: "Three aggregated queries"
      preemerging: "Queries: the work does not run or open, or at most one of these is in place: at least three queries (aggregations, joins, or both) across your tables, each runs and returns correct results, and each uses data from more than one table or an aggregate function."
      beginning: "Queries: the work runs only on the simplest case, or only some of these are in place and correct: at least three queries (aggregations, joins, or both) across your tables, each runs and returns correct results, and each uses data from more than one table or an aggregate function."
      progressing: "Queries: all of these are in place and work, with one minor error or omission: at least three queries (aggregations, joins, or both) across your tables, each runs and returns correct results, and each uses data from more than one table or an aggregate function."
      proficient: "Queries: all of these are in place, correct, and working as the instructions describe: at least three queries (aggregations, joins, or both) across your tables, each runs and returns correct results, and each uses data from more than one table or an aggregate function."
    - weight: 8
      description: "Results printed in a loop"
      preemerging: "Output: the work does not run or open, or at most one of these is in place: a loop iterates over each result set and results print in a meaningful, labeled way."
      beginning: "Output: the work runs only on the simplest case, or only some of these are in place and correct: a loop iterates over each result set and results print in a meaningful, labeled way."
      progressing: "Output: all of these are in place and work, with one minor error or omission: a loop iterates over each result set and results print in a meaningful, labeled way."
      proficient: "Output: all of these are in place, correct, and working as the instructions describe: a loop iterates over each result set and results print in a meaningful, labeled way."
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
      progressing: "Your README describes the schema and the chosen database engine, answers every bolded question on the page, and says how to create your own .env from .env.example and run the program, with comments at the non-obvious points in the code, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the schema and the chosen database engine, answers every bolded question on the page, and says how to create your own .env from .env.example and run the program, with comments at the non-obvious points in the code, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the .env.example, the schema drawing, the source code, and the data text file, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (a real .env with credentials, database files, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no real .env with credentials, database files, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: a class per table named for the table, descriptive columns and variables, a .env.example file); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: a class per table named for the table, descriptive columns and variables, a .env.example file); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Relational Database Model Activity"
      rlink: "../Activities/RelationalModel" 
    - rlink: https://pypi.org/project/PyMySQL/
      rtitle: PyMySQL Python Library
    - rlink: https://docs.python.org/3/library/sqlite3.html
      rtitle: Sqlite3 Python Library
    - rlink: https://www.tutorialspoint.com/postgresql/postgresql_python.htm
      rtitle: PostgreSQL Python Library
    - rlink: https://pypi.org/project/python-dotenv/
      rtitle: python-dotenv Library
      
tags:
  - tables
  - programming
  
---

## What to Do

In this assignment, you will connect to a database engine and write a program that runs SQL commands on it.

1. **Choose a database engine.** You can [install the MySQL database engine](https://dev.mysql.com/doc/mysql-installation-excerpt/5.7/en/) locally. It gives you the connection details: a username, password, hostname, port number, and possibly a connection string that holds all of them in one URI. You may also use sqlite with the [`sqlite3` library](https://docs.python.org/3/library/sqlite3.html).
2. **Keep the connection details out of your code.** **Do not hard-code them in your source code.** Store them in a `.env` file loaded with the [python-dotenv](https://pypi.org/project/python-dotenv/) library, and read them with `os.getenv`, as in the [SQL activity's dotenv section](../Activities/SQL#keeping-credentials-out-of-your-code-with-dotenv). Add `.env` to your project's `.gitignore` so credentials never enter version control, and include a `.env.example` file with placeholder values so the grader knows which keys to supply. If you use sqlite, your `.env` may simply hold the database file path. The habit is what matters.
3. **Design a schema and draw it before you write code.** Choose any domain you like, and be creative. Your schema needs at least three tables related through foreign keys, and at least one of those relationships must be 1:many.
4. **Model each table as a class.** Import the library for your database engine (for example, PostgreSQL). Give each class a method that returns a string of SQL with the field values you want to insert.
5. **Create the tables and insert the records.** Execute each statement. I recommend reading the data to insert from a text file, so that you can test again and again very quickly.
6. **Write at least three aggregated queries** across your tables (mathematical aggregations, joins and so on). Loop over each result set and print the results to the screen in a meaningful way.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, a `.env.example` file (never your real `.env`), your schema drawing, your source code, and the data text file.
4. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- The program connects using values from `.env`, and no password or hostname appears in the source.
- The schema has at least three tables, with foreign keys and one 1:many relationship, and the drawing matches the code.
- The program creates the tables and inserts the data from the text file without changes by hand.
- At least three aggregated queries print readable results.
- `.env` is not in the ZIP, and `.env.example` is.
