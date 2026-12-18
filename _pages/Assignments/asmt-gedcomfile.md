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

In this assignment, you will develop a program to read a [GEDCOM](https://en.wikipedia.org/wiki/GEDCOM) ancestral history file, generating object records for each individual and family relationship, and outputting a graphical family tree using the [DOT](https://graphviz.org/doc/info/lang.html) graphing language.

The [FamilySearch GEDCOM Specification](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) was developed by the Family History Department of The Church of Jesus Christ of Latter-day Saints, and released under the [Apache 2.0](http://www.apache.org/licenses/LICENSE-2.0) license.

### Reading the Records File

The GEDCOM file format uses a line-based hierarchical structure to represent individuals and relationships.  Each line has roughly the same format, with each field separated by spaces:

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

In this example, Kelly Lee has one child named Chris.  On each line, the number represents the level in the hierarchy; higher numbers represent data within the umbrella of the higher number that came above.  You might think of this example according to that hierarchy:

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
  
The first line (`0 @I1@ INDI`) specifies that an individual is being defined.  The `1 NAME Kelly /Lee/` line indicates that the person's name is Kelly Lee (the slashes indicate the person's surname, as opposed to their given name; keep in mind that this is not always the person's "last name").  Specifically, Kelly Lee is the name of the person referred to by `@I1@`, because it appears below that line in the hierarchy.  In general, if you read the file one-line-at-a-time, each time you encounter a `0` line, you're defining a new person or family structure.  You can read the first two tokens of each line, after tokenizing by space, to determine the hierarchy number and record type/identifier.  The rest of the line is the data associated with the record, which you can de-tokenize (or append, or extract from the text of the line) and store in a variable.

Example files can be found on the [GEDCOM website](https://www.gedcom.org/samples.html).  The GEDCOM file format specification is large and detailed; it is not necessary to process every type of relationship.  At a minimum, you should extract the names of individuals and their familial relationships (*i.e.*, spouse, children, *etc*).  You are welcome, and encouraged, to extract additional information as your creativity allows!

### Creating the Internal Records Representation

Before you convert the records file to a graph, it is helpful to create an in-memory structure that models the individuals and relationships that you will process.  Create a `struct` or `class` to represent a person, and create an object for each person that you process within your file.  You should store, as fields, each piece information about the person that you intend to graph.  At a minimum, this should include the person's name, and an integer with a unique serial number that you generate (you can simply add one to this number each time you create a person object).  

Create an additional `struct` or `class` to represent a relationship.  This should contain a pointer to, or the serial number you created of, each person in the relationship.  Create a global `const int` to represent each type of relationship (spouse, sibling, *etc*), and store the type of relationship as well.  At a minimum, your structure should contain references to the two people in the relationship, and an integer representing the type of relationship.  Note that you should never have more than one instance of an individual person in-memory; instead, the reference, serial number, or pointer to that object should be used in the relationship structures.

### Outputting the Graph

You will use the DOT file format to generate your graph.  This is another text file format in which each line represents an edge of the graph, and additional lines of text represent attributes about the node (such as label, color, and shape).  Here is an example graph to help you understand the format:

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

Iterate over your internal representation and output a node for each individual, and create an edge between nodes that are related (spouse, child, *etc*).  Label each node with the name of the person, and label each edge with the type of relationship.  You can label nodes and edges with additional information about the person if you'd like; feel free to get creative!

#### Viewing the Graph

You can convert your DOT graph to a graphical format like [jpeg](https://en.wikipedia.org/wiki/JPEG) using the [Graphviz](https://graphviz.org/download/) tool.  Download and install Graphviz, and you can run this command from the console:

```
dot -Tsvg -o example.svg example.dot
```

This command outputs an [SVG](https://en.wikipedia.org/wiki/Scalable_Vector_Graphics) graphic from the input dotty graph, which you can open in most web browsers.  Some installations support other file formats as well; for example, you can output to a jpeg or [postscript](https://en.wikipedia.org/wiki/PostScript) file using one of these variants:

```
dot -Tjpg -o example.jpg example.dot
dot -Tps -o example.ps example.dot
```

The `-o` parameter specifies the output file (here, `example.jpg` or `example.ps`), the `-T` parameter specifies the output file type (if you enter an invalid one, it will list the formats that the software supports), and the last parameter is the input graph filename (here, `example.dot`).  Feel free to choose your favorite supported format, and you can open the output graph to view your results!

### Testing Your Program

Create at least two family tree structures with meaningful relationships, and, using your program, generate a DOT graph for each.  Convert your DOT graph to a graphical output, and verify that it correctly depicts the relationships you've modeled in the tests.

## What to Turn In

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout; this page does not require specific names.
3. Include a README that answers every bolded question on this page, your source code, each GEDCOM test file you used (at least two family trees), each `.dot` file you generated, and each converted graph image.
4. Include only the GEDCOM files you used, not the full sample library.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.
