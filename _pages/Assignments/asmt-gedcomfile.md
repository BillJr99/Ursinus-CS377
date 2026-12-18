---
layout: assignment
permalink: /Assignments/GEDCOM/FileIO
title: "CS377: Database Design - The GEDCOM File Format"


info:
  purpose: "To write a program that reads and writes a GEDCOM family-tree file, and to see what a fixed record format can and cannot express."
  coursenum: CS377
  points: 100
  goals:
    - To use file I/O to read and process records in a flat file format
    - To implement a file structure standard
    - To explore records, types, and relationships among data
  rubric:
    - weight: 10
      description: "Read the GEDCOM file line by line"
      preemerging: "File reader: the work does not run or open, or at most one of these is in place: each line split on spaces into NUM, TYPE, and DATA, a level 0 line starts a new person or family record, and the rest of the line stored as the record's data."
      beginning: "File reader: the work runs only on the simplest case, or only some of these are in place and correct: each line split on spaces into NUM, TYPE, and DATA, a level 0 line starts a new person or family record, and the rest of the line stored as the record's data."
      progressing: "File reader: all of these are in place and work, with one minor error or omission: each line split on spaces into NUM, TYPE, and DATA, a level 0 line starts a new person or family record, and the rest of the line stored as the record's data."
      proficient: "File reader: all of these are in place, correct, and working as the instructions describe: each line split on spaces into NUM, TYPE, and DATA, a level 0 line starts a new person or family record, and the rest of the line stored as the record's data."
    - weight: 8
      description: "Extract names of individuals"
      preemerging: "Names: the work does not run or open, or at most one of these is in place: every INDI record's NAME is read, the surname slashes are handled, and names appear correctly in the output."
      beginning: "Names: the work runs only on the simplest case, or only some of these are in place and correct: every INDI record's NAME is read, the surname slashes are handled, and names appear correctly in the output."
      progressing: "Names: all of these are in place and work, with one minor error or omission: every INDI record's NAME is read, the surname slashes are handled, and names appear correctly in the output."
      proficient: "Names: all of these are in place, correct, and working as the instructions describe: every INDI record's NAME is read, the surname slashes are handled, and names appear correctly in the output."
    - weight: 10
      description: "Extract familial relationships"
      preemerging: "Relationships: the work does not run or open, or at most one of these is in place: spouse links from FAM records, child links from CHIL lines, and each link joins the right two people."
      beginning: "Relationships: the work runs only on the simplest case, or only some of these are in place and correct: spouse links from FAM records, child links from CHIL lines, and each link joins the right two people."
      progressing: "Relationships: all of these are in place and work, with one minor error or omission: spouse links from FAM records, child links from CHIL lines, and each link joins the right two people."
      proficient: "Relationships: all of these are in place, correct, and working as the instructions describe: spouse links from FAM records, child links from CHIL lines, and each link joins the right two people."
    - weight: 8
      description: "Person structure"
      preemerging: "Person class or struct: the work does not run or open, or at most one of these is in place: a field for the name, a unique integer serial number you generate (one more each time), and any extra fields you chose to graph."
      beginning: "Person class or struct: the work runs only on the simplest case, or only some of these are in place and correct: a field for the name, a unique integer serial number you generate (one more each time), and any extra fields you chose to graph."
      progressing: "Person class or struct: all of these are in place and work, with one minor error or omission: a field for the name, a unique integer serial number you generate (one more each time), and any extra fields you chose to graph."
      proficient: "Person class or struct: all of these are in place, correct, and working as the instructions describe: a field for the name, a unique integer serial number you generate (one more each time), and any extra fields you chose to graph."
    - weight: 8
      description: "Relationship structure and constants"
      preemerging: "Relationship class or struct: the work does not run or open, or at most one of these is in place: references to the two people (pointer or serial number), an integer relationship type, and a global const int for each relationship type (spouse, sibling, and so on)."
      beginning: "Relationship class or struct: the work runs only on the simplest case, or only some of these are in place and correct: references to the two people (pointer or serial number), an integer relationship type, and a global const int for each relationship type (spouse, sibling, and so on)."
      progressing: "Relationship class or struct: all of these are in place and work, with one minor error or omission: references to the two people (pointer or serial number), an integer relationship type, and a global const int for each relationship type (spouse, sibling, and so on)."
      proficient: "Relationship class or struct: all of these are in place, correct, and working as the instructions describe: references to the two people (pointer or serial number), an integer relationship type, and a global const int for each relationship type (spouse, sibling, and so on)."
    - weight: 5
      description: "One instance per person"
      preemerging: "In-memory records: the work does not run or open, or at most one of these is in place: each person is created once and relationships refer to the person by reference or serial number rather than copying the person."
      beginning: "In-memory records: the work runs only on the simplest case, or only some of these are in place and correct: each person is created once and relationships refer to the person by reference or serial number rather than copying the person."
      progressing: "In-memory records: all of these are in place and work, with one minor error or omission: each person is created once and relationships refer to the person by reference or serial number rather than copying the person."
      proficient: "In-memory records: all of these are in place, correct, and working as the instructions describe: each person is created once and relationships refer to the person by reference or serial number rather than copying the person."
    - weight: 12
      description: "DOT graph output"
      preemerging: "DOT file: the work does not run or open, or at most one of these is in place: one node per individual labeled with the name, one edge per relationship between related nodes, and each edge labeled with the relationship type."
      beginning: "DOT file: the work runs only on the simplest case, or only some of these are in place and correct: one node per individual labeled with the name, one edge per relationship between related nodes, and each edge labeled with the relationship type."
      progressing: "DOT file: all of these are in place and work, with one minor error or omission: one node per individual labeled with the name, one edge per relationship between related nodes, and each edge labeled with the relationship type."
      proficient: "DOT file: all of these are in place, correct, and working as the instructions describe: one node per individual labeled with the name, one edge per relationship between related nodes, and each edge labeled with the relationship type."
    - weight: 5
      description: "Converting and viewing the graph"
      preemerging: "Graphviz output: the work does not run or open, or at most one of these is in place: the DOT file converts with dot (for example SVG or JPEG) and the image opens and shows the tree."
      beginning: "Graphviz output: the work runs only on the simplest case, or only some of these are in place and correct: the DOT file converts with dot (for example SVG or JPEG) and the image opens and shows the tree."
      progressing: "Graphviz output: all of these are in place and work, with one minor error or omission: the DOT file converts with dot (for example SVG or JPEG) and the image opens and shows the tree."
      proficient: "Graphviz output: all of these are in place, correct, and working as the instructions describe: the DOT file converts with dot (for example SVG or JPEG) and the image opens and shows the tree."
    - weight: 9
      description: "Testing with at least two family trees"
      preemerging: "Tests: the work does not run or open, or at most one of these is in place: at least two family tree inputs with meaningful relationships, a DOT graph generated for each, and the graphical output checked against the relationships you modeled, and noted in the README."
      beginning: "Tests: the work runs only on the simplest case, or only some of these are in place and correct: at least two family tree inputs with meaningful relationships, a DOT graph generated for each, and the graphical output checked against the relationships you modeled, and noted in the README."
      progressing: "Tests: all of these are in place and work, with one minor error or omission: at least two family tree inputs with meaningful relationships, a DOT graph generated for each, and the graphical output checked against the relationships you modeled, and noted in the README."
      proficient: "Tests: all of these are in place, correct, and working as the instructions describe: at least two family tree inputs with meaningful relationships, a DOT graph generated for each, and the graphical output checked against the relationships you modeled, and noted in the README."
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
      progressing: "Your README describes how the program reads GEDCOM and builds the graph, says how to run it and convert the DOT file, answers every bolded question on the page, and states which relationship types it handles, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes how the program reads GEDCOM and builds the graph, says how to run it and convert the DOT file, answers every bolded question on the page, and states which relationship types it handles, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the source code, each GEDCOM test file, each generated DOT file, and each converted graph image, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (compiled files, virtual environments, IDE files, or the full GEDCOM sample library you did not use), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no compiled files, virtual environments, IDE files, or the full GEDCOM sample library you did not use, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: a person class or struct, a relationship class or struct, and relationship constants with names such as SPOUSE and CHILD); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: a person class or struct, a relationship class or struct, and relationship constants with names such as SPOUSE and CHILD); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Text and File Management Activity"
      rlink: "../../Activities/TextAndFileManagement"  
      
tags:
  - introduction
  
---

## What to Do

In this assignment, you will write a program that reads a [GEDCOM](https://en.wikipedia.org/wiki/GEDCOM) ancestral history file, builds an object record for each individual and family relationship, and outputs a graphical family tree using the [DOT](https://graphviz.org/doc/info/lang.html) graphing language.

The [FamilySearch GEDCOM Specification](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) was developed by the Family History Department of The Church of Jesus Christ of Latter-day Saints, and released under the [Apache 2.0](http://www.apache.org/licenses/LICENSE-2.0) license.

### Part 1: Read the Records File

A GEDCOM file is line-based and hierarchical. Each line has roughly the same format, with the fields separated by spaces:

```
NUM TYPE DATA
```

For example:

```
0 @I1@ INDI
1 NAME Kelly /Lee/
2 SURN Lee
2 GIVN Kelly
1 SEX F
1 BIRT
2 DATE 1 Jan 1990
2 PLAC Collegeville, Pennsylvania, United States of America
1 FAMC @F1@
0 @I2@ INDI
1 NAME Chris /Lee/
2 SURN Lee
2 GIVN Chris
1 SEX M
1 FAMC @F1@
0 @F1@ FAM
1 WIFE @I1@
1 CHIL @I2@
```

In this example, Kelly Lee has one child named Chris. On each line, the number is the level in the hierarchy. A higher number is data that belongs to the nearest lower-numbered line above it. Here is the same file as an outline:

- 0 @I1@ INDI
  - 1 NAME Kelly /Lee/
    - 2 SURN Lee
    - 2 GIVN Kelly
  - 1 SEX F
  - 1 BIRT
    - 2 DATE 1 Jan 1990
    - 2 PLAC Collegeville, Pennsylvania, United States of America
  - 1 FAMC @F1@
- 0 @I2@ INDI
  - 1 NAME Chris /Lee/
    - 2 SURN Lee
    - 2 GIVN Chris
  - 1 SEX M
  - 1 FAMC @F1@
- 0 @F1@ FAM
  - 1 WIFE @I1@
  - 1 CHIL @I2@
  
The first line (`0 @I1@ INDI`) says that an individual is being defined. The `1 NAME Kelly /Lee/` line says that the person's name is Kelly Lee. The slashes mark the surname, as opposed to the given name; keep in mind that this is not always the person's "last name." Kelly Lee is the person referred to by `@I1@`, because that line sits below `@I1@` in the hierarchy.

To read the file:

1. Read one line at a time. Each time you meet a `0` line, you are defining a new person or family structure.
2. Split each line on spaces. The first two tokens give the hierarchy number and the record type or identifier.
3. The rest of the line is the data for the record. Join it back together (or extract it from the text of the line) and store it in a variable.

Example files are on the [GEDCOM website](https://www.gedcom.org/samples.html). The specification is large, and you do not have to process every type of relationship. At a minimum, extract the names of individuals and their familial relationships (*i.e.*, spouse, children, *etc*). You are welcome, and encouraged, to extract more as your creativity allows.

### Part 2: Build the Internal Records

Before you convert the file to a graph, build an in-memory structure that models the individuals and relationships.

1. Create a `struct` or `class` for a person, and make one object for each person in your file. Store, as fields, each piece of information you plan to graph. At a minimum, store the person's name and an integer serial number that you generate (add one each time you create a person).
2. Create a second `struct` or `class` for a relationship. It holds a pointer to, or the serial number of, each person in the relationship, and an integer for the type of relationship. Create a global `const int` for each type of relationship (spouse, sibling, *etc*).
3. Never keep more than one instance of a person in memory. Relationships hold the reference, serial number or pointer to the person, not a copy.

### Part 3: Output the Graph

You will use the DOT file format for your graph. It is a text file in which each line is an edge of the graph, and further lines give attributes of a node (such as label, color and shape). Here is an example:

```
digraph mygraph {
    A -> B;
    B -> C [label="Edge Label"];

    A [label="Node A"];
    B [shape=box, label="Node B", color="red"];
}
```

This graph generates the following image when compiled using the Graphviz parser:

![Example graph resulting from the sample DOT file, with three nodes A, B, and C, and edges between A and B, and B and C.](../../images/asmt-gedcom/example.jpg)

Loop over your internal representation. Output a node for each individual, labeled with the person's name, and an edge between nodes that are related (spouse, child, *etc*), labeled with the type of relationship. You may label them with more information if you like.

#### View the Graph

Convert your DOT graph to a graphical format like [jpeg](https://en.wikipedia.org/wiki/JPEG) with the [Graphviz](https://graphviz.org/download/) tool. Download and install Graphviz, and run this command from the console:

```
dot -Tsvg -o example.svg example.dot
```

This outputs an [SVG](https://en.wikipedia.org/wiki/Scalable_Vector_Graphics) graphic from the input graph, which you can open in most web browsers. Some installations support other formats too. For example, you can output a jpeg or [postscript](https://en.wikipedia.org/wiki/PostScript) file with one of these variants:

```
dot -Tjpg -o example.jpg example.dot
dot -Tps -o example.ps example.dot
```

The `-o` parameter names the output file (here, `example.jpg` or `example.ps`). The `-T` parameter names the output file type; if you enter an invalid one, the software lists the formats it supports. The last parameter is the input graph file (here, `example.dot`). Choose your favorite supported format and open the output graph to check your results.

### Part 4: Test Your Program

Create at least two family trees with meaningful relationships, and use your program to generate a DOT graph for each. Convert each DOT graph to an image, and check that it shows the relationships you modeled.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, your source code, each GEDCOM test file you used (at least two family trees), each `.dot` file you generated, and each converted graph image.
4. Include only the GEDCOM files you used, not the full sample library.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- Your program reads each GEDCOM file and finds every person and the family relationships.
- Each person exists once in memory, and relationships refer to people by reference or serial number.
- Each `.dot` file converts to an image, and each image shows the nodes and labeled edges you expect.
- You have at least two family trees, each with its `.dot` file and image.
