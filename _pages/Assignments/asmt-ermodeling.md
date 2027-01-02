---
layout: assignment
permalink: /Assignments/ERModeling
title: "CS377: Database Design - ER Modeling"


info:
  purpose: "To practice entity-relationship modeling: finding the entities, relationships, keys and cardinalities in a described domain."
  coursenum: CS377
  points: 100
  rubric:
    - weight: 25
      description: "Chapter 8 Exercise 2"
      preemerging: "Exercise 2: the work does not run or open, or at most one of these is in place: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      beginning: "Exercise 2: the work runs only on the simplest case, or only some of these are in place and correct: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      progressing: "Exercise 2: all of these are in place and work, with one minor error or omission: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      proficient: "Exercise 2: all of these are in place, correct, and working as the instructions describe: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
    - weight: 25
      description: "Chapter 8 Exercise 4"
      preemerging: "Exercise 4: the work does not run or open, or at most one of these is in place: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      beginning: "Exercise 4: the work runs only on the simplest case, or only some of these are in place and correct: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      progressing: "Exercise 4: all of these are in place and work, with one minor error or omission: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      proficient: "Exercise 4: all of these are in place, correct, and working as the instructions describe: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
    - weight: 25
      description: "Chapter 8 Exercise 5"
      preemerging: "Exercise 5: the work does not run or open, or at most one of these is in place: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      beginning: "Exercise 5: the work runs only on the simplest case, or only some of these are in place and correct: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      progressing: "Exercise 5: all of these are in place and work, with one minor error or omission: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
      proficient: "Exercise 5: all of these are in place, correct, and working as the instructions describe: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled."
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
      progressing: "Your README lists which exercises you completed, answers every bolded question on the page, and explains any assumption you made, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README lists which exercises you completed, answers every bolded question on the page, and explains any assumption you made, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README and your written answers or diagrams for every assigned exercise, exported together in one ZIP."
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
      progressing: "You use the names the assignment specifies (here: files and sections labeled with the chapter and exercise number, for example ch8-ex2); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: files and sections labeled with the chapter and exercise number, for example ch8-ex2); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  goals:
    - To read and interpret relational models for database systems according to specifications
  readings:
    - rtitle: "The Entity Relational (ER) Model Activity"
      rlink: "../Activities/ERModel" 
      
tags:
  - er
  - modeling
  
---

## What to Do

Complete Exercises 2, 4 and 5 in Chapter 8 of the Database Design textbook. For each exercise:

1. Read the whole exercise and underline every thing the domain keeps track of. These are your entities.
2. List the relationships between the entities, and decide for each one whether it is one-to-one, one-to-many or many-to-many.
3. Draw the diagram, with the primary key of each entity and the cardinality of each relationship, as the exercise asks. The [Entity-Relational Model activity](../Activities/ERModel) works through kernel, weak and characteristic entities with diagrams you can copy as a pattern.
4. Label your answer with its exercise number.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, and your written answers or diagrams for Chapter 8 Exercises 2, 4 and 5, each labeled with its exercise number.
4. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- Each of the three exercises is answered in full and labeled with its number.
- Every diagram is legible, and its entities, relationships, keys and cardinalities are labeled as the exercise asks.
- The README lists which exercises you completed.
