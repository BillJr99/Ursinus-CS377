---
layout: assignment
permalink: /Assignments/ERModeling
title: "CS377: Database Design - ER Modeling"


info:
  coursenum: CS377
  points: 100
  rubric:
    - weight: 25
      description: "Chapter 8 Exercise 2"
      preemerging: "Exercise 2: at most one of every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled is present, or the work does not run or open."
      beginning: "Exercise 2: only some of every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are present or correct, or the work runs only on the simplest case."
      progressing: "Exercise 2: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are all present and work, with one minor error or omission."
      proficient: "Exercise 2: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are all present and correct, and they work as the instructions describe."
    - weight: 25
      description: "Chapter 8 Exercise 4"
      preemerging: "Exercise 4: at most one of every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled is present, or the work does not run or open."
      beginning: "Exercise 4: only some of every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are present or correct, or the work runs only on the simplest case."
      progressing: "Exercise 4: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are all present and work, with one minor error or omission."
      proficient: "Exercise 4: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are all present and correct, and they work as the instructions describe."
    - weight: 25
      description: "Chapter 8 Exercise 5"
      preemerging: "Exercise 5: at most one of every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled is present, or the work does not run or open."
      beginning: "Exercise 5: only some of every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are present or correct, or the work runs only on the simplest case."
      progressing: "Exercise 5: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are all present and work, with one minor error or omission."
      proficient: "Exercise 5: every part of the exercise is answered, the answer matches what the exercise specifies (entities, relationships, keys, or cardinalities as asked), and diagrams or tables are legible and labeled are all present and correct, and they work as the instructions describe."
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
      progressing: "A README lists which exercises you completed, answers every bolded question on the page, and explains any assumption you made, with one small gap such as a missing run step or one unanswered question."
      proficient: "A README lists which exercises you completed, answers every bolded question on the page, and explains any assumption you made, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or the submission is empty or will not open."
      beginning: "Several required items are missing, empty, or do not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README and your written answers or diagrams for every assigned exercise, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Large unrelated material is included (unrelated files, scratch work, or old copies of earlier drafts), or a secret such as a password or key is in the submission."
      beginning: "Several stray items are included, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "One stray item is included, such as a single temporary file or one old copy."
      proficient: "Only what was asked for is included: no unrelated files, scratch work, or old copies of earlier drafts, no duplicate or old copies, and no secrets."
    - weight: 3
      description: "Organization"
      preemerging: "Items are in no clear order or place, so the grader has to hunt for each part."
      beginning: "Some structure exists, but an answer is out of order or unlabeled in several places."
      progressing: "The layout is clear, with one place where an answer is out of order or unlabeled."
      proficient: "The layout is clear: answers are grouped by exercise in the order the textbook lists them, each labeled with its exercise number."
    - weight: 2
      description: "Naming"
      preemerging: "Names are default, misleading, or random, so no file, table, or item can be identified from its name alone."
      beginning: "Some names are descriptive, but several are vague or inconsistent, or the names the assignment specifies are not used."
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

## Written Assignment

Complete Exercises 2, 4, and 5 in Chapter 8 of the Database Design textbook.

## Exporting your Project for Submission

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  