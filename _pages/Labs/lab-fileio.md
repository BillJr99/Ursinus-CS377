---
layout: assignment
permalink: /Labs/FileIO
title: "CS377: Database Design - File I/O"


info:
  purpose: "To design a flat file format for a family tree, write a program that writes it, and read a partner's format from their documentation alone."
  coursenum: CS377
  points: 100
  goals:
    - To use file I/O to read and process records in a flat file format
  rubric:
    - weight: 8
      description: "File format design"
      preemerging: "File format: the work does not run or open, or at most one of these is in place: a unique identification record number for each person, relationships that refer to those numbers, and no duplicated data in the file."
      beginning: "File format: the work runs only on the simplest case, or only some of these are in place and correct: a unique identification record number for each person, relationships that refer to those numbers, and no duplicated data in the file."
      progressing: "File format: all of these are in place and work, with one minor error or omission: a unique identification record number for each person, relationships that refer to those numbers, and no duplicated data in the file."
      proficient: "File format: all of these are in place, correct, and working as the instructions describe: a unique identification record number for each person, relationships that refer to those numbers, and no duplicated data in the file."
    - weight: 8
      description: "People and relationships in the format"
      preemerging: "File contents: the work does not run or open, or at most one of these is in place: people with name and date of birth, relationships such as parent, child, and sibling, and any extra information you chose to include."
      beginning: "File contents: the work runs only on the simplest case, or only some of these are in place and correct: people with name and date of birth, relationships such as parent, child, and sibling, and any extra information you chose to include."
      progressing: "File contents: all of these are in place and work, with one minor error or omission: people with name and date of birth, relationships such as parent, child, and sibling, and any extra information you chose to include."
      proficient: "File contents: all of these are in place, correct, and working as the instructions describe: people with name and date of birth, relationships such as parent, child, and sibling, and any extra information you chose to include."
    - weight: 12
      description: "File format documentation"
      preemerging: "Format documentation: the work does not run or open, or at most one of these is in place: a detailed explanation of how the format works, what each part of the file represents, and how to read and write the file."
      beginning: "Format documentation: the work runs only on the simplest case, or only some of these are in place and correct: a detailed explanation of how the format works, what each part of the file represents, and how to read and write the file."
      progressing: "Format documentation: all of these are in place and work, with one minor error or omission: a detailed explanation of how the format works, what each part of the file represents, and how to read and write the file."
      proficient: "Format documentation: all of these are in place, correct, and working as the instructions describe: a detailed explanation of how the format works, what each part of the file represents, and how to read and write the file."
    - weight: 12
      description: "File writer program"
      preemerging: "Writer: the work does not run or open, or at most one of these is in place: takes input at the console, writes a file in your format, and the file represents a family tree."
      beginning: "Writer: the work runs only on the simplest case, or only some of these are in place and correct: takes input at the console, writes a file in your format, and the file represents a family tree."
      progressing: "Writer: all of these are in place and work, with one minor error or omission: takes input at the console, writes a file in your format, and the file represents a family tree."
      proficient: "Writer: all of these are in place, correct, and working as the instructions describe: takes input at the console, writes a file in your format, and the file represents a family tree."
    - weight: 12
      description: "Partner file reader"
      preemerging: "Reader: the work does not run or open, or at most one of these is in place: reads a file in your partner's format, built from their documentation, not their code, and handles their people and relationships."
      beginning: "Reader: the work runs only on the simplest case, or only some of these are in place and correct: reads a file in your partner's format, built from their documentation, not their code, and handles their people and relationships."
      progressing: "Reader: all of these are in place and work, with one minor error or omission: reads a file in your partner's format, built from their documentation, not their code, and handles their people and relationships."
      proficient: "Reader: all of these are in place, correct, and working as the instructions describe: reads a file in your partner's format, built from their documentation, not their code, and handles their people and relationships."
    - weight: 6
      description: "Family tree printed to the screen"
      preemerging: "Printed tree: the work does not run or open, or at most one of these is in place: every person shown, the relationships shown, and readable output."
      beginning: "Printed tree: the work runs only on the simplest case, or only some of these are in place and correct: every person shown, the relationships shown, and readable output."
      progressing: "Printed tree: all of these are in place and work, with one minor error or omission: every person shown, the relationships shown, and readable output."
      proficient: "Printed tree: all of these are in place, correct, and working as the instructions describe: every person shown, the relationships shown, and readable output."
    - weight: 8
      description: "Dotty graph generated"
      preemerging: "Dotty graph: the work does not run or open, or at most one of these is in place: a .dot file with a node per person, edges labeled with the relationship, and converts to an image with dot -Tpng."
      beginning: "Dotty graph: the work runs only on the simplest case, or only some of these are in place and correct: a .dot file with a node per person, edges labeled with the relationship, and converts to an image with dot -Tpng."
      progressing: "Dotty graph: all of these are in place and work, with one minor error or omission: a .dot file with a node per person, edges labeled with the relationship, and converts to an image with dot -Tpng."
      proficient: "Dotty graph: all of these are in place, correct, and working as the instructions describe: a .dot file with a node per person, edges labeled with the relationship, and converts to an image with dot -Tpng."
    - weight: 3
      description: "Reflection question 1: improving your own format"
      preemerging: "Question 1: the work does not run or open, or at most one of these is in place: the discussion with your partner recorded and specific suggestions for improvement documented."
      beginning: "Question 1: the work runs only on the simplest case, or only some of these are in place and correct: the discussion with your partner recorded and specific suggestions for improvement documented."
      progressing: "Question 1: all of these are in place and work, with one minor error or omission: the discussion with your partner recorded and specific suggestions for improvement documented."
      proficient: "Question 1: all of these are in place, correct, and working as the instructions describe: the discussion with your partner recorded and specific suggestions for improvement documented."
    - weight: 3
      description: "Reflection question 2: why relationships are hard in CSV or json"
      preemerging: "Question 2: the work does not run or open, or at most one of these is in place: a specific difficulty named and reasoning given."
      beginning: "Question 2: the work runs only on the simplest case, or only some of these are in place and correct: a specific difficulty named and reasoning given."
      progressing: "Question 2: all of these are in place and work, with one minor error or omission: a specific difficulty named and reasoning given."
      proficient: "Question 2: all of these are in place, correct, and working as the instructions describe: a specific difficulty named and reasoning given."
    - weight: 3
      description: "Reflection question 3: data structures to speed up relationship search"
      preemerging: "Question 3: the work does not run or open, or at most one of these is in place: at least one data structure named, how it speeds up search, and how it could be encoded in the file."
      beginning: "Question 3: the work runs only on the simplest case, or only some of these are in place and correct: at least one data structure named, how it speeds up search, and how it could be encoded in the file."
      progressing: "Question 3: all of these are in place and work, with one minor error or omission: at least one data structure named, how it speeds up search, and how it could be encoded in the file."
      proficient: "Question 3: all of these are in place, correct, and working as the instructions describe: at least one data structure named, how it speeds up search, and how it could be encoded in the file."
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
      progressing: "Your README holds the file format documentation, the reflection on how easy or difficult it was to follow your partner's documentation and why, and answers to the three questions, and says how to run the writer and the reader, with comments in the code, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README holds the file format documentation, the reflection on how easy or difficult it was to follow your partner's documentation and why, and answers to the three questions, and says how to run the writer and the reader, with comments in the code, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README (with the reflection), your file format documentation, the writer program, the reader program, a sample file in your format, and the dotty file with its image, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (your partner's code, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no copy of your partner's code, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: descriptive names for the writer, the reader, the sample file, and the dot file); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: descriptive names for the writer, the reader, the sample file, and the dot file); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Text and File Management Activity"
      rlink: "../Activities/TextAndFileManagement"    
      
tags:
  - introduction
  
---

In this lab, you will create and document your own file format for a family tree. You will also write a program to input information and output a family tree file in your format. You will then exchange file formats with a partner, who will write a program to read a file in your format and print the family tree to the screen and generate a dotty graph of the family tree.

## What to Do

### 1. Design the format

Invent your own file format for a family tree. Each person gets a unique identification number, and
everywhere else the file refers to that number. Do not duplicate data: write a person's name and dates
once, and refer to them.

The file holds people (name, date of birth, and anything else you want) and relationships between them
(parent, child, sibling and so on).

### 2. Document the format

Write down how the format works: what each part of a line means, and how to read and write the file.
Your partner will build their reader from this document alone, so it has to stand by itself.

### 3. Write the file writer

Write a program that asks for information at the console and writes a family tree file in your format.

### 4. Exchange and write the reader

Swap your documentation with a partner. Do not swap code.

Then write a program that reads a file in **your partner's** format, prints the family tree to the
screen, and makes a [dotty graph](https://graphviz.org/doc/info/lang.html) of it.

Here is a directed graph in the DOT language. Node names are quoted, with the label in the properties
brackets. Edges join two node names with `->` and can carry a label, such as the relationship.

```
digraph family_tree {
    // Define nodes
    "John" [label="John\n(1970- )"]
    "Jane" [label="Jane\n(1972- )"]
    "Alice" [label="Alice\n(1995- )"]
    "Bob" [label="Bob\n(1998- )"]

    // Define relationships
    "John" -> "Alice" [label="parent"]
    "John" -> "Bob" [label="parent"]
    "Jane" -> "Alice" [label="parent"]
    "Jane" -> "Bob" [label="parent"]
}
```

Convert it to an image with `dot -Tpng filename.dot -o outfile.png` once graphviz is installed.

### 5. Reflect

In your README, write about how easy or difficult it was to follow your partner's documentation, and
why. Then answer these three questions.

1. Talk with your partner about ways to improve your own format, and write down what you decided.
2. Why is it hard to encode relationships in a text format such as CSV or json? You can do it. What
   makes it hard?
3. How could a data structure speed up searching for relationships in your format? You do not have to
   build it. Describe how you would use one and how you would store it in the file.

## What to Turn In

Save everything, then export your project to one ZIP file and submit it once in Canvas.

1. One ZIP file, exported from your project, in one Canvas submission.
2. Name the ZIP and the files inside it clearly, and use the same naming convention throughout. This
   page does not require specific names.
3. Include your README (with the format documentation, your reflection on your partner's documentation,
   and the three answers), your writer program, your reader program, a sample file in your format, and
   the dotty file with its image.
4. Leave out your partner's code.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files your
   program created, duplicate or old copies, and anything secret. If you keep the project in a
   repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are
pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- The format documentation is there, and a reader who has not seen your code could follow it.
- The writer runs and produces a file in your format; the reader runs on your partner's sample file.
- The screen shows the whole family tree and the dotty image opens.
- The README answers all three reflection questions.
- Your partner's code is not in the ZIP.
