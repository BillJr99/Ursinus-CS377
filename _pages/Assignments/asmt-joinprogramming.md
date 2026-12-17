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
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan with gaps: some steps, but not how you will test them."
        three: "A clear plan: the query for each question, which tables you will join, and how you will check each answer."
      - description: "Working start"
        one: "Little or no work runs or exists yet."
        two: "Part of the work exists, or it works only on the simplest case (for example connect and answer Question 1)."
        three: "The core of the program runs on a simple case: it connects to the database and answers at least the first two questions, and you can show it."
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
      description: "Chapter 12 Exercise 8 (normalization)"
      preemerging: "Written exercise: the work does not run or open, or at most one of these is in place: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
      beginning: "Written exercise: the work runs only on the simplest case, or only some of these are in place and correct: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
      progressing: "Written exercise: all of these are in place and work, with one minor error or omission: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
      proficient: "Written exercise: all of these are in place, correct, and working as the instructions describe: every part of the exercise answered, normal forms identified correctly, and the reasoning for each step shown."
    - weight: 6
      description: "Connect to the Lahman database with sqlite3"
      preemerging: "Connection: the work does not run or open, or at most one of these is in place: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
      beginning: "Connection: the work runs only on the simplest case, or only some of these are in place and correct: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
      progressing: "Connection: all of these are in place and work, with one minor error or omission: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
      proficient: "Connection: all of these are in place, correct, and working as the instructions describe: the sqlite3 library imported and used, the database opened without hard-coded personal paths, and the connection closed or managed cleanly."
    - weight: 6
      description: "Question 1: Phillies wins in 2019"
      preemerging: "Query 1: the work does not run or open, or at most one of these is in place: the teams table used, the 2019 Phillies row selected, and the wins value printed."
      beginning: "Query 1: the work runs only on the simplest case, or only some of these are in place and correct: the teams table used, the 2019 Phillies row selected, and the wins value printed."
      progressing: "Query 1: all of these are in place and work, with one minor error or omission: the teams table used, the 2019 Phillies row selected, and the wins value printed."
      proficient: "Query 1: all of these are in place, correct, and working as the instructions describe: the teams table used, the 2019 Phillies row selected, and the wins value printed."
    - weight: 6
      description: "Question 2: team with most hits in 2019"
      preemerging: "Query 2: the work does not run or open, or at most one of these is in place: the teams table used, the 2019 season selected, and the team with the most hits printed."
      beginning: "Query 2: the work runs only on the simplest case, or only some of these are in place and correct: the teams table used, the 2019 season selected, and the team with the most hits printed."
      progressing: "Query 2: all of these are in place and work, with one minor error or omission: the teams table used, the 2019 season selected, and the team with the most hits printed."
      proficient: "Query 2: all of these are in place, correct, and working as the instructions describe: the teams table used, the 2019 season selected, and the team with the most hits printed."
    - weight: 8
      description: "Question 3: highest paid player in 2016"
      preemerging: "Query 3: the work does not run or open, or at most one of these is in place: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
      beginning: "Query 3: the work runs only on the simplest case, or only some of these are in place and correct: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
      progressing: "Query 3: all of these are in place and work, with one minor error or omission: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
      proficient: "Query 3: all of these are in place, correct, and working as the instructions describe: salaries joined to people, MAX (or an equivalent) used for 2016, and the player's name and salary printed."
    - weight: 8
      description: "Question 4: 2019 all-star players"
      preemerging: "Query 4: the work does not run or open, or at most one of these is in place: allstarfull joined to people, the 2019 season selected, and player names printed."
      beginning: "Query 4: the work runs only on the simplest case, or only some of these are in place and correct: allstarfull joined to people, the 2019 season selected, and player names printed."
      progressing: "Query 4: all of these are in place and work, with one minor error or omission: allstarfull joined to people, the 2019 season selected, and player names printed."
      proficient: "Query 4: all of these are in place, correct, and working as the instructions describe: allstarfull joined to people, the 2019 season selected, and player names printed."
    - weight: 9
      description: "Question 5: colleges of 2019 major leaguers"
      preemerging: "Query 5: the work does not run or open, or at most one of these is in place: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
      beginning: "Query 5: the work runs only on the simplest case, or only some of these are in place and correct: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
      progressing: "Query 5: all of these are in place and work, with one minor error or omission: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
      proficient: "Query 5: all of these are in place, correct, and working as the instructions describe: people, appearances, collegeplaying, and schools joined, restricted to 2019 players who played in college, and each school name printed with its player."
    - weight: 6
      description: "Question 6: your own question"
      preemerging: "Your question: the work does not run or open, or at most one of these is in place: the question stated in the README, a query that answers it, and the answer printed."
      beginning: "Your question: the work runs only on the simplest case, or only some of these are in place and correct: the question stated in the README, a query that answers it, and the answer printed."
      progressing: "Your question: all of these are in place and work, with one minor error or omission: the question stated in the README, a query that answers it, and the answer printed."
      proficient: "Your question: all of these are in place, correct, and working as the instructions describe: the question stated in the README, a query that answers it, and the answer printed."
    - weight: 6
      description: "Results printed readably"
      preemerging: "Output: the work does not run or open, or at most one of these is in place: a loop over each result set and labeled output for each question number."
      beginning: "Output: the work runs only on the simplest case, or only some of these are in place and correct: a loop over each result set and labeled output for each question number."
      progressing: "Output: all of these are in place and work, with one minor error or omission: a loop over each result set and labeled output for each question number."
      proficient: "Output: all of these are in place, correct, and working as the instructions describe: a loop over each result set and labeled output for each question number."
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

In this assignment, you will query an existing large database to answer meaningful questions.

## Written Assignment

Complete Exercise 8 in Chapter 12 on Database Normalization of the Database Design textbook.

## Programming Assignment

Write a program that uses the [`sqlite3` database library](https://docs.python.org/3/library/sqlite3.html) to connect to [this database](
https://github.com/WebucatorTraining/lahman-baseball-mysql/raw/master/lahmansbaseballdb.sqlite) and to execute your queries.

### About the Dataset
The [Baseball Archive](https://web.archive.org/web/20220127211238/http://www.seanlahman.com/baseball-archive/statistics/) database is maintained by Sean Lahman \[[^1]\], and contains a number of statistics about players and teams up to and including the current baseball season.  We will use the database for the 2019 season.  It is not important that you are familiar with the game of baseball to query this data; rather, that you use the links shown in the database schema to connect relevant tables together.  This is often helpful when we are called upon to answer questions about data with queries in application domains about which we are less familiar!  The schema for this database is provided below:

![Lahman Baseball Database Schema](../images/asmt-joinprogramming/lahmansbaseballdb.sqlite.png)

### What to Do
Answer the following questions using the dataset (feel free to write these queries for any year if you'd like to explore!):

1. How many wins did the Philadelphia Phillies have in 2019?  You will use the `teams` table to find this.
2. Which team had the most hits in 2019?  The `teams` table has this as well.
3. Who was the highest paid player in 2016?  To find this, you will connect the `salaries` table with the `people` table .  Recall that `MAX` is an aggregating function that can be used in a `SELECT` statement.
4. What players played in the all-star game in 2019?  You will connect the `allstarfull` table with the `people` table to find this.
5. For each player in the major leagues in 2019 that also played in college, what is the name of the school(s) they attended?  You will connect the `people`, `appearances`, `collegeplaying`, and `schools` table to find this.
6. Make up any question you'd like and answer it.  If you're not a baseball fan, you can keep this relatively simple, but a little data exploration can be fun and we will compare our questions and queries (anonymously if you prefer!) in class.

## What to Turn In

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout; this page does not require specific names.
3. Include a README that answers every bolded question on this page (and state your Question 6 and why you chose it), your program, and your written answer to Chapter 12 Exercise 8.
4. Link to the Lahman database as the page does; do not include a copy of it.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

[^1]: The database is copyright 1996-2021 by Sean Lahman and licensed under a Creative Commons Attribution-ShareAlike 3.0 Unported License.  For details see: [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/)
