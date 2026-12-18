---
layout: assignment
permalink: /Assignments/RESTful
title: "CS377: Database Design - RESTful Web Services with Database Backends"


info:
  purpose: "To build a RESTful web service that reads and writes a database behind HTTP."
  coursenum: CS377
  points: 100
  goals:
    - To implement a RESTful web service interface to expose database functionality to users, in both the relational and NoSQL models
  rubric:
    - weight: 10
      description: "Relational database design"
      preemerging: "Relational model: the work does not run or open, or at most one of these is in place: the tables with keys, normalization where it applies, and a short justification of the design in the README."
      beginning: "Relational model: the work runs only on the simplest case, or only some of these are in place and correct: the tables with keys, normalization where it applies, and a short justification of the design in the README."
      progressing: "Relational model: all of these are in place and work, with one minor error or omission: the tables with keys, normalization where it applies, and a short justification of the design in the README."
      proficient: "Relational model: all of these are in place, correct, and working as the instructions describe: the tables with keys, normalization where it applies, and a short justification of the design in the README."
    - weight: 10
      description: "NoSQL database design"
      preemerging: "NoSQL model: the work does not run or open, or at most one of these is in place: the collection, document, or key structure, a structure that fits the data, and a short justification of the design in the README."
      beginning: "NoSQL model: the work runs only on the simplest case, or only some of these are in place and correct: the collection, document, or key structure, a structure that fits the data, and a short justification of the design in the README."
      progressing: "NoSQL model: all of these are in place and work, with one minor error or omission: the collection, document, or key structure, a structure that fits the data, and a short justification of the design in the README."
      proficient: "NoSQL model: all of these are in place, correct, and working as the instructions describe: the collection, document, or key structure, a structure that fits the data, and a short justification of the design in the README."
    - weight: 15
      description: "CRUD routes mapped to HTTP methods"
      preemerging: "Flask routes: the work does not run or open, or at most one of these is in place: POST to create, GET to read, and PUT to update and DELETE to delete."
      beginning: "Flask routes: the work runs only on the simplest case, or only some of these are in place and correct: POST to create, GET to read, and PUT to update and DELETE to delete."
      progressing: "Flask routes: all of these are in place and work, with one minor error or omission: POST to create, GET to read, and PUT to update and DELETE to delete."
      proficient: "Flask routes: all of these are in place, correct, and working as the instructions describe: POST to create, GET to read, and PUT to update and DELETE to delete."
    - weight: 8
      description: "HTTP status codes"
      preemerging: "Responses: the work does not run or open, or at most one of these is in place: 404 for a missing record, 400 for invalid input, and success codes for working requests."
      beginning: "Responses: the work runs only on the simplest case, or only some of these are in place and correct: 404 for a missing record, 400 for invalid input, and success codes for working requests."
      progressing: "Responses: all of these are in place and work, with one minor error or omission: 404 for a missing record, 400 for invalid input, and success codes for working requests."
      proficient: "Responses: all of these are in place, correct, and working as the instructions describe: 404 for a missing record, 400 for invalid input, and success codes for working requests."
    - weight: 8
      description: "Relational database access"
      preemerging: "Relational layer: the work does not run or open, or at most one of these is in place: the service talks to the relational database through its Python interface and create, read, update, and delete each change the data."
      beginning: "Relational layer: the work runs only on the simplest case, or only some of these are in place and correct: the service talks to the relational database through its Python interface and create, read, update, and delete each change the data."
      progressing: "Relational layer: all of these are in place and work, with one minor error or omission: the service talks to the relational database through its Python interface and create, read, update, and delete each change the data."
      proficient: "Relational layer: all of these are in place, correct, and working as the instructions describe: the service talks to the relational database through its Python interface and create, read, update, and delete each change the data."
    - weight: 8
      description: "NoSQL database access"
      preemerging: "NoSQL layer: the work does not run or open, or at most one of these is in place: the service talks to the NoSQL database through its Python interface and create, read, update, and delete each change the data."
      beginning: "NoSQL layer: the work runs only on the simplest case, or only some of these are in place and correct: the service talks to the NoSQL database through its Python interface and create, read, update, and delete each change the data."
      progressing: "NoSQL layer: all of these are in place and work, with one minor error or omission: the service talks to the NoSQL database through its Python interface and create, read, update, and delete each change the data."
      proficient: "NoSQL layer: all of these are in place, correct, and working as the instructions describe: the service talks to the NoSQL database through its Python interface and create, read, update, and delete each change the data."
    - weight: 8
      description: "Tested with curl or a client program"
      preemerging: "Tests: the work does not run or open, or at most one of these is in place: a request for each CRUD operation on each database, the commands or client code included, and the expected results recorded."
      beginning: "Tests: the work runs only on the simplest case, or only some of these are in place and correct: a request for each CRUD operation on each database, the commands or client code included, and the expected results recorded."
      progressing: "Tests: all of these are in place and work, with one minor error or omission: a request for each CRUD operation on each database, the commands or client code included, and the expected results recorded."
      proficient: "Tests: all of these are in place, correct, and working as the instructions describe: a request for each CRUD operation on each database, the commands or client code included, and the expected results recorded."
    - weight: 8
      description: "Configuration kept out of the code"
      preemerging: "Configuration: the work does not run or open, or at most one of these is in place: hostnames, usernames, passwords, and URIs read from a .env file with python-dotenv, .env in .gitignore, and a .env.example with placeholder values submitted."
      beginning: "Configuration: the work runs only on the simplest case, or only some of these are in place and correct: hostnames, usernames, passwords, and URIs read from a .env file with python-dotenv, .env in .gitignore, and a .env.example with placeholder values submitted."
      progressing: "Configuration: all of these are in place and work, with one minor error or omission: hostnames, usernames, passwords, and URIs read from a .env file with python-dotenv, .env in .gitignore, and a .env.example with placeholder values submitted."
      proficient: "Configuration: all of these are in place, correct, and working as the instructions describe: hostnames, usernames, passwords, and URIs read from a .env file with python-dotenv, .env in .gitignore, and a .env.example with placeholder values submitted."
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
      progressing: "Your README describes both database designs, lists each route with its method, answers every bolded question on the page, and says how to create the .env from .env.example and run the service, with comments at the non-obvious points in the code, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes both database designs, lists each route with its method, answers every bolded question on the page, and says how to create the .env from .env.example and run the service, with comments at the non-obvious points in the code, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the .env.example, the Flask service code, the database setup code, and the curl commands or client program, exported together in one ZIP."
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
      progressing: "You use the names the assignment specifies (here: route paths that name the resource, descriptive function names, and a .env.example file); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: route paths that name the resource, descriptive function names, and a .env.example file); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
  readings:
    - rtitle: "Web Services Activity"
      rlink: "../Activities/WebServices"
      
tags:
  - sql
  - nosql
  - restful
  - programming
  
---

## What to Do

In this assignment, you will design a database in a relational model and in a NoSQL model, and put a RESTful web service in front of them. The two designs can be the same design implemented in both models, or two different designs that suit each model. Your service creates, reads, updates and deletes data in each database, and you test it with curl or a client program.

Your web service is the top layer of the database interface stack in the [Web Services activity](../Activities/WebServices#layers-of-database-interfaces). Clients speak HTTP to your Flask service, and your service speaks to the databases through their Python interfaces.

1. Design both databases and set them up.
2. Write the Flask service. Map each CRUD operation to an HTTP method and route: `POST` to create, `GET` to read, `PUT` to update and `DELETE` to delete.
3. Return appropriate HTTP status codes, for example `404` for a missing record and `400` for invalid input.
4. Keep your connection details out of your code. Your service holds credentials for *two* databases, so configuration matters here. Put hostnames, usernames, passwords and connection URIs in a `.env` file loaded with [python-dotenv](https://pypi.org/project/python-dotenv/), add `.env` to your `.gitignore`, and submit a `.env.example` with placeholder values. The [SQL activity's dotenv section](../Activities/SQL#keeping-credentials-out-of-your-code-with-dotenv) shows the pattern.
5. Test every operation against both databases with curl commands or a client program, and keep the commands.

## What to Turn In

Write a README, save all your files, and export your project to one ZIP file. In your README, answer any bolded questions on this page.

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that answers every bolded question on this page, a `.env.example` file (never your real `.env`), your Flask service code, your database setup code, and the `curl` commands or client program you used to test the service.
4. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, open your ZIP and check each of these:

- Create, read, update and delete each work against both the relational and the NoSQL database.
- A missing record returns `404` and invalid input returns `400`.
- No credential appears in the source, and `.env` is not in the ZIP.
- Your test commands run against the service as submitted.
