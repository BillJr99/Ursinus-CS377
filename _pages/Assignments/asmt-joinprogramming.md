---
layout: assignment
permalink: /Assignments/JoinProgramming
title: "CS377: Database Design - SQL Join Programming with the Lahman Baseball Database"


info:
  purpose: "To write a Python program that joins tables in the Lahman baseball database and reports what it finds."
  coursenum: CS377
  points: 100
  goals:
    - To implement join statements to query an existing nontrivial database
    - To read and interpret relational models for database systems according to specifications
  rubric:
    - weight: 12
      description: "Chapter 12 Exercise 8 (normalization)"
      preemerging: "Written exercise: the work does not run or open, or at most one of these is in place: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
      beginning: "Written exercise: the work runs only on the simplest case, or only some of these are in place and correct: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
      progressing: "Written exercise: all of these are in place and work, with one minor error or omission: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
      proficient: "Written exercise: all of these are in place, correct, and working as the instructions describe: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
    - weight: 7
      description: "Connect to the Lahman database with sqlite3"
      preemerging: "Connection: the work does not run or open, or at most one of these is in place: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
      beginning: "Connection: the work runs only on the simplest case, or only some of these are in place and correct: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
      progressing: "Connection: all of these are in place and work, with one minor error or omission: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
      proficient: "Connection: all of these are in place, correct, and working as the instructions describe: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
    - weight: 7
      description: "Question 1: Phillies wins in 2019"
      preemerging: "Query 1: the work does not run or open, or at most one of these is in place: the teams table used, the 2019 Phillies row selected, and the wins value printed."
      beginning: "Query 1: the work runs only on the simplest case, or only some of these are in place and correct: the teams table used, the 2019 Phillies row selected, and the wins value printed."
      progressing: "Query 1: all of these are in place and work, with one minor error or omission: the teams table used, the 2019 Phillies row selected, and the wins value printed."
      proficient: "Query 1: all of these are in place, correct, and working as the instructions describe: the teams table used, the 2019 Phillies row selected, and the wins value printed."
    - weight: 7
      description: "Question 2: team with most hits in 2019"
      preemerging: "Query 2: the work does not run or open, or at most one of these is in place: the teams table used, the 2019 season selected, and the team with the most hits printed."
      beginning: "Query 2: the work runs only on the simplest case, or only some of these are in place and correct: the teams table used, the 2019 season selected, and the team with the most hits printed."
      progressing: "Query 2: all of these are in place and work, with one minor error or omission: the teams table used, the 2019 season selected, and the team with the most hits printed."
      proficient: "Query 2: all of these are in place, correct, and working as the instructions describe: the teams table used, the 2019 season selected, and the team with the most hits printed."
    - weight: 9
      description: "Question 3: highest paid player in 2016"
      preemerging: "Query 3: the work does not run or open, or at most one of these is in place: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
      beginning: "Query 3: the work runs only on the simplest case, or only some of these are in place and correct: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
      progressing: "Query 3: all of these are in place and work, with one minor error or omission: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
      proficient: "Query 3: all of these are in place, correct, and working as the instructions describe: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
    - weight: 9
      description: "Question 4: 2019 all-star players"
      preemerging: "Query 4: the work does not run or open, or at most one of these is in place: allstarfull joined to people, the 2019 season selected, and player names printed."
      beginning: "Query 4: the work runs only on the simplest case, or only some of these are in place and correct: allstarfull joined to people, the 2019 season selected, and player names printed."
      progressing: "Query 4: all of these are in place and work, with one minor error or omission: allstarfull joined to people, the 2019 season selected, and player names printed."
      proficient: "Query 4: all of these are in place, correct, and working as the instructions describe: allstarfull joined to people, the 2019 season selected, and player names printed."
    - weight: 10
      description: "Question 5: colleges of 2019 major leaguers"
      preemerging: "Query 5: the work does not run or open, or at most one of these is in place: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
      beginning: "Query 5: the work runs only on the simplest case, or only some of these are in place and correct: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
      progressing: "Query 5: all of these are in place and work, with one minor error or omission: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
      proficient: "Query 5: all of these are in place, correct, and working as the instructions describe: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
    - weight: 7
      description: "Question 6: your own question"
      preemerging: "Your question: the work does not run or open, or at most one of these is in place: the question stated in the README, a query that answers it, and the answer printed."
      beginning: "Your question: the work runs only on the simplest case, or only some of these are in place and correct: the question stated in the README, a query that answers it, and the answer printed."
      progressing: "Your question: all of these are in place and work, with one minor error or omission: the question stated in the README, a query that answers it, and the answer printed."
      proficient: "Your question: all of these are in place, correct, and working as the instructions describe: the question stated in the README, a query that answers it, and the answer printed."
    - weight: 7
      description: "Results printed readably"
      preemerging: "Output: the work does not run or open, or at most one of these is in place: a loop over each result set and labeled output for each question number."
      beginning: "Output: the work runs only on the simplest case, or only some of these are in place and correct: a loop over each result set and labeled output for each question number."
      progressing: "Output: all of these are in place and work, with one minor error or omission: a loop over each result set and labeled output for each question number."
      proficient: "Output: all of these are in place, correct, and working as the instructions describe: a loop over each result set and labeled output for each question number."
    - weight: 5
      description: "Submitted on time"
      preemerging: "Not submitted before it closes, 10 days after the due date."
      beginning: "Submitted two or more days late, before it closes. The 10% per day late penalty also applies."
      progressing: "Submitted up to one day late. The 10% late penalty also applies."
      proficient: "Submitted on or before the due date and time."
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
      progressing: "Your README describes the solution, states your Question 6 and why you chose it, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points in the queries, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the solution, states your Question 6 and why you chose it, answers every bolded question on the page, and says how to run the program, with comments at the non-obvious points in the queries, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the program, and the written answer to Chapter 12 Exercise 8, exported together in one ZIP (the Lahman database itself is linked, so do not include it)."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (a copy of the Lahman database file, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no copy of the Lahman database file, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: one function or labeled block per question, for example q1_phillies_wins, and table aliases that read clearly); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: one function or labeled block per question, for example q1_phillies_wins, and table aliases that read clearly); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "The Entity Relational (ER) Model Activity"
      rlink: "../Activities/ERModel"
    - rtitle: "The Structured Query Language (SQL) Activity"
      rlink: "../Activities/SQL"    
    - rtitle: "SQL Join Activity"
      rlink: "../Activities/Modeling/Join" 
      
tags:
  - sql
  - programming
  
---

## What to Do

In this assignment, you will query an existing large database to answer meaningful questions. There is a written part and a programming part.

### Part 1: Written

Complete Exercise 8 in Chapter 12 on Database Normalization of the Database Design textbook.

### Part 2: Programming

Write a program that uses the [`sqlite3` database library](https://docs.python.org/3/library/sqlite3.html) to connect to [this database](
https://github.com/WebucatorTraining/lahman-baseball-mysql/raw/master/lahmansbaseballdb.sqlite) and run your queries.

The [Baseball Archive](https://sabr.org/lahman-database/) database is maintained by Sean Lahman \[[^1]\], and holds statistics about players and teams up to and including the current baseball season. We use the 2019 season. You do not need to know baseball. Use the links shown in the schema below to connect the tables that hold what you need. That is a useful habit whenever we answer questions about a domain we do not know well.

![Lahman Baseball Database Schema](../images/asmt-joinprogramming/lahmansbaseballdb.sqlite.png)

The diagram shows the tables these questions use: `people` holds player identities, `teams` holds season totals, `appearances`, `salaries` and `allstarfull` hang per-year records off a player, and `collegeplaying` connects players to `schools`.

Answer these questions. You may write the queries for any year if you want to explore.

1. How many wins did the Philadelphia Phillies have in 2019? Use the `teams` table.
2. Which team had the most hits in 2019? The `teams` table has this too.
3. Who was the highest paid player in 2016? Connect the `salaries` table with the `people` table. Recall that `MAX` is an aggregating function that you can use in a `SELECT` statement.
4. Which players played in the all-star game in 2019? Connect the `allstarfull` table with the `people` table.
5. For each player in the major leagues in 2019 who also played in college, what is the name of the school or schools they attended? Connect the `people`, `appearances`, `collegeplaying` and `schools` tables.
6. Make up any question you like and answer it. If you are not a baseball fan, keep it simple. A little data exploration can be fun, and we will compare our questions and queries in class (anonymously if you prefer).

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page (and states your Question 6 and why you chose it), your program, and your written answer to Chapter 12 Exercise 8.
4. Link to the Lahman database as the page does. Do not include a copy of it.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, check each of these:

- Your program answers questions 1 to 6, and each answer prints on the screen.
- Questions 3 to 5 join the tables the question names.
- Your README states your own question 6 and why you chose it.
- Your answer to Chapter 12 Exercise 8 is included, and the database file is not.

[^1]: The database is copyright 1996-2021 by Sean Lahman and licensed under a Creative Commons Attribution-ShareAlike 3.0 Unported License.  For details see: [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/)
