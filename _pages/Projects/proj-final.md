---
layout: assignment
permalink: /Projects/Final
title: "CS377: Database Design - Final Project"


info:
  purpose: "To design and build a complete database application for a domain you choose, and to explain the design you made."
  coursenum: CS377
  points: 100
  goals:
    - To demonstrate the fundamental concepts of database design and programming in a unified project
    - To work effectively as a member of a small group using collaborative tools for software development
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan"
        one: "No plan yet."
        two: "A plan with gaps: some steps, but not how you will test them."
        three: "A clear plan: the topic, the database design, the routes, and each member's tasks, with how you will check it works."
      - description: "Working start"
        one: "Little or no work runs or exists yet."
        two: "Part of the work exists, or it works only on the simplest case (for example a table and one route)."
        three: "The core of the project runs on a simple case: one table or collection and one working route, and you can show it."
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
    - weight: 8
      description: "Proposal document"
      preemerging: "Proposal: the work does not run or open, or at most one of these is in place: the names of all students, a summary of the project, each student's responsibilities, and the same document sent by each student to the instructor for approval."
      beginning: "Proposal: the work runs only on the simplest case, or only some of these are in place and correct: the names of all students, a summary of the project, each student's responsibilities, and the same document sent by each student to the instructor for approval."
      progressing: "Proposal: all of these are in place and work, with one minor error or omission: the names of all students, a summary of the project, each student's responsibilities, and the same document sent by each student to the instructor for approval."
      proficient: "Proposal: all of these are in place, correct, and working as the instructions describe: the names of all students, a summary of the project, each student's responsibilities, and the same document sent by each student to the instructor for approval."
    - weight: 3
      description: "Group of two or three"
      preemerging: "Group: the work does not run or open, or at most one of these is in place: at least 2 and up to 3 members and the group approved by the instructor by email."
      beginning: "Group: the work runs only on the simplest case, or only some of these are in place and correct: at least 2 and up to 3 members and the group approved by the instructor by email."
      progressing: "Group: all of these are in place and work, with one minor error or omission: at least 2 and up to 3 members and the group approved by the instructor by email."
      proficient: "Group: all of these are in place, correct, and working as the instructions describe: at least 2 and up to 3 members and the group approved by the instructor by email."
    - weight: 10
      description: "Database design"
      preemerging: "Design: the work does not run or open, or at most one of these is in place: table or collection design, relationships between them, and a design that fits the application domain."
      beginning: "Design: the work runs only on the simplest case, or only some of these are in place and correct: table or collection design, relationships between them, and a design that fits the application domain."
      progressing: "Design: all of these are in place and work, with one minor error or omission: table or collection design, relationships between them, and a design that fits the application domain."
      proficient: "Design: all of these are in place, correct, and working as the instructions describe: table or collection design, relationships between them, and a design that fits the application domain."
    - weight: 6
      description: "Architecture models and application domain"
      preemerging: "Architecture: the work does not run or open, or at most one of these is in place: an architecture model or diagram and the application domain described."
      beginning: "Architecture: the work runs only on the simplest case, or only some of these are in place and correct: an architecture model or diagram and the application domain described."
      progressing: "Architecture: all of these are in place and work, with one minor error or omission: an architecture model or diagram and the application domain described."
      proficient: "Architecture: all of these are in place, correct, and working as the instructions describe: an architecture model or diagram and the application domain described."
    - weight: 10
      description: "Data collection program"
      preemerging: "Program: the work does not run or open, or at most one of these is in place: inserts values, queries values, and updates values as the system needs."
      beginning: "Program: the work runs only on the simplest case, or only some of these are in place and correct: inserts values, queries values, and updates values as the system needs."
      progressing: "Program: all of these are in place and work, with one minor error or omission: inserts values, queries values, and updates values as the system needs."
      proficient: "Program: all of these are in place, correct, and working as the instructions describe: inserts values, queries values, and updates values as the system needs."
    - weight: 10
      description: "RESTful web service interface"
      preemerging: "Web service: the work does not run or open, or at most one of these is in place: exposes the database functionality to an end user, CRUD mapped to HTTP methods, and status codes for missing or invalid input."
      beginning: "Web service: the work runs only on the simplest case, or only some of these are in place and correct: exposes the database functionality to an end user, CRUD mapped to HTTP methods, and status codes for missing or invalid input."
      progressing: "Web service: all of these are in place and work, with one minor error or omission: exposes the database functionality to an end user, CRUD mapped to HTTP methods, and status codes for missing or invalid input."
      proficient: "Web service: all of these are in place, correct, and working as the instructions describe: exposes the database functionality to an end user, CRUD mapped to HTTP methods, and status codes for missing or invalid input."
    - weight: 5
      description: "Testing with curl or a client"
      preemerging: "Tests: the work does not run or open, or at most one of these is in place: a request for each main operation, the commands or client code included, and results recorded."
      beginning: "Tests: the work runs only on the simplest case, or only some of these are in place and correct: a request for each main operation, the commands or client code included, and results recorded."
      progressing: "Tests: all of these are in place and work, with one minor error or omission: a request for each main operation, the commands or client code included, and results recorded."
      proficient: "Tests: all of these are in place, correct, and working as the instructions describe: a request for each main operation, the commands or client code included, and results recorded."
    - weight: 6
      description: "Version control and contributions"
      preemerging: "Contributions: the work does not run or open, or at most one of these is in place: each student has meaningful check-ins on version control (or code commented with initials) and a readable history."
      beginning: "Contributions: the work runs only on the simplest case, or only some of these are in place and correct: each student has meaningful check-ins on version control (or code commented with initials) and a readable history."
      progressing: "Contributions: all of these are in place and work, with one minor error or omission: each student has meaningful check-ins on version control (or code commented with initials) and a readable history."
      proficient: "Contributions: all of these are in place, correct, and working as the instructions describe: each student has meaningful check-ins on version control (or code commented with initials) and a readable history."
    - weight: 7
      description: "Final presentation. If you present virtually, your overall project grade cannot exceed a B. If you do not present, it cannot exceed a C."
      preemerging: "Presentation: the work does not run or open, or at most one of these is in place: given live to the class, every student has a speaking role, and covers the design, the program, and a demo."
      beginning: "Presentation: the work runs only on the simplest case, or only some of these are in place and correct: given live to the class, every student has a speaking role, and covers the design, the program, and a demo."
      progressing: "Presentation: all of these are in place and work, with one minor error or omission: given live to the class, every student has a speaking role, and covers the design, the program, and a demo."
      proficient: "Presentation: all of these are in place, correct, and working as the instructions describe: given live to the class, every student has a speaking role, and covers the design, the program, and a demo."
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
      preemerging: "The grader cannot find or open your submission, or it is not the file type asked for (one submission per team in Canvas (a ZIP or a repository link), as the instructions describe)."
      beginning: "You submitted, but in the wrong format or place, split across several submissions, or with links that do not work, so the grader had to search or ask you."
      progressing: "Submitted as one submission per team in Canvas (a ZIP or a repository link), as the instructions describe with one minor problem, such as a link that needs permission or a name that does not match the instructions."
      proficient: "Submitted as one submission per team in Canvas (a ZIP or a repository link), as the instructions describe, in one submission, with every link and attachment opening, and every team member is listed."
    - weight: 5
      description: "Documentation"
      preemerging: "You have no README, or it is a template with nothing filled in."
      beginning: "Your README leaves out several things the instructions ask for, or a grader could not tell how to run or read your work."
      progressing: "Your README describes the project, the database design, and the architecture, lists who did what, answers every bolded question on the page, and says how to set up and run the system, with comments at the non-obvious points, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README describes the project, the database design, and the architecture, lists who did what, answers every bolded question on the page, and says how to set up and run the system, with comments at the non-obvious points, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, the proposal document, the source code, the architecture model, the test commands or client, and the presentation slides, in one ZIP or repository."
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
      progressing: "You use the names the assignment specifies (here: descriptive route, table, class, and function names, and meaningful commit messages); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: descriptive route, table, class, and function names, and meaningful commit messages); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."
tags:
  - project
  
---

## What to Do

In this project, you will propose a topic of your choosing, form a group of 2 or 3 members, and build a database system. The instructor must approve the project before it starts, but the topic is entirely up to you. Multidisciplinary projects with a broader impact are encouraged. You are welcome to talk with a stakeholder outside the department for inspiration. This person gives disciplinary context only and does not contribute code.

### Step 1: Form a Group and Get Approval

1. Draft a text document with the names of everyone in the group, a summary of the proposed project, and a breakdown of each student's responsibilities.
2. **Each student** sends this identical document to me by e-mail for approval.
3. I reply by e-mail to the **entire** group to say the project is approved and which members are on the team. If I add or remove members, I notify the entire group by e-mail. This reply is the agreement of every member to the project responsibilities.
4. If you do not submit the proposal document within 3 days of the project hand-out date (even if another group's proposal names you), I will assign you to a group and notify you by e-mail.

If a team member does not participate to the standards in the proposal document:

1. One or more members notify that student by e-mail of the specific tasks they agreed to in the proposal, with a deadline to reply to the group. Copy me on the message.
2. If the student does not reply within 2 days, the group notifies me by e-mail.
3. I investigate. If it is appropriate, I may re-organize the team by moving one or more members to other groups, or remove the student from the group. I notify each affected student by e-mail.

### Step 2: Build the System

Design a database system of your choosing. The design covers table or collection design, relationships, architecture models and the application domain.

1. Implement a program that collects data for the database and inserts, queries and updates values as the system you proposed needs.
2. Expose the database functionality to an end user through a RESTful web service interface.
3. Test your program with curl statements or with a client program.

### Step 3: Share the Work

You may use git or another version control system to coordinate with your team. See [this video](../Modules/Github/Module) on using Git to synchronize your project with your partners.

**Each student shall contribute by checking in meaningful contributions to the project on the version control system.** If you do not use a version control system, comment each code section with the initials or recognized pseudonym of the student who wrote it.

### Step 4: Present

Prepare a project presentation as a team, and present it live to the class in the final presentations. **Each student must have a speaking role.**

## What to Turn In

1. Submit one submission per team in Canvas, either one ZIP file exported from your project or a link to your team's repository that the instructor can open. List every team member in the submission and in the README.
2. Name the ZIP and the files in it clearly, and use the same naming convention throughout. This page does not require specific names.
3. Include a README that describes the project, your database design and the architecture, lists who did what, answers every bolded question on this page, and says how to set up and run the system. Add a `.env.example` file if the system needs configuration (never your real `.env`).
4. Include the approved proposal document, your source code, your architecture model, the `curl` commands or client program you used to test the service, and your presentation slides.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.
6. For the first draft, submit what you have by the first draft due date in the same way. For the final, add a short reflection on how you used the feedback.
7. Present live to the class. Every team member has a speaking role.

## How It Is Graded

The rubric below lists every item I look for, with the four levels for each. The four levels are pre-emerging (below 50%), beginning (50%), progressing (85%) and proficient (100%).

## Self-Check

Before you submit, check each of these:

- The approved proposal is included, and every team member is listed in the submission and the README.
- The system implements your design, and a RESTful service exposes it.
- The README says who did what and how to set up and run the system.
- Every student has meaningful contributions in version control, or initials on the code they wrote.
- Your presentation is ready, and every student has a speaking role.
