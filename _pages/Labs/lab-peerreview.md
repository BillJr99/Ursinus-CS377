---
layout: assignment
permalink: /Labs/PeerReview
title: "CS377: Database Design - Peer Review"


info:
  purpose: "To read a partner's work and write a review that helps them improve it."
  coursenum: CS377
  points: 100
  goals:
    - To identify good database design elements
    - To identify instances of a database system design that could be improved
  rubric:
    - weight: 5
      description: "Chosen project"
      preemerging: "Project: at most one of a recent lab or assignment of yours and the project database design and code included is present, or the work does not run or open."
      beginning: "Project: only some of a recent lab or assignment of yours and the project database design and code included are present or correct, or the work runs only on the simplest case."
      progressing: "Project: a recent lab or assignment of yours and the project database design and code included are all present and work, with one minor error or omission."
      proficient: "Project: a recent lab or assignment of yours and the project database design and code included are all present and correct, and they work as the instructions describe."
    - weight: 12
      description: "Review reports written for each partner"
      preemerging: "Reports: at most one of one report for each of your two partners, each at least one page, and each covering database design and code style is present, or the work does not run or open."
      beginning: "Reports: only some of one report for each of your two partners, each at least one page, and each covering database design and code style are present or correct, or the work runs only on the simplest case."
      progressing: "Reports: one report for each of your two partners, each at least one page, and each covering database design and code style are all present and work, with one minor error or omission."
      proficient: "Reports: one report for each of your two partners, each at least one page, and each covering database design and code style are all present and correct, and they work as the instructions describe."
    - weight: 10
      description: "At least three things done well"
      preemerging: "Strengths: at most one of three items per report, each specific, and covering both readability and style and database design is present, or the work does not run or open."
      beginning: "Strengths: only some of three items per report, each specific, and covering both readability and style and database design are present or correct, or the work runs only on the simplest case."
      progressing: "Strengths: three items per report, each specific, and covering both readability and style and database design are all present and work, with one minor error or omission."
      proficient: "Strengths: three items per report, each specific, and covering both readability and style and database design are all present and correct, and they work as the instructions describe."
    - weight: 10
      description: "At least three improvements"
      preemerging: "Improvements: at most one of three items per report, each specific enough for the partner to act on, and each saying what to do is present, or the work does not run or open."
      beginning: "Improvements: only some of three items per report, each specific enough for the partner to act on, and each saying what to do are present or correct, or the work runs only on the simplest case."
      progressing: "Improvements: three items per report, each specific enough for the partner to act on, and each saying what to do are all present and work, with one minor error or omission."
      proficient: "Improvements: three items per report, each specific enough for the partner to act on, and each saying what to do are all present and correct, and they work as the instructions describe."
    - weight: 8
      description: "Reports exchanged and discussed"
      preemerging: "Exchange: at most one of each report given to the right partner and a note in the README that the discussion with partners took place is present, or the work does not run or open."
      beginning: "Exchange: only some of each report given to the right partner and a note in the README that the discussion with partners took place are present or correct, or the work runs only on the simplest case."
      progressing: "Exchange: each report given to the right partner and a note in the README that the discussion with partners took place are all present and work, with one minor error or omission."
      proficient: "Exchange: each report given to the right partner and a note in the README that the discussion with partners took place are all present and correct, and they work as the instructions describe."
    - weight: 15
      description: "Recommendations implemented"
      preemerging: "Changes: at most one of changes made to the database design, changes made to the program implementation, and each partner recommendation addressed or declined with a reason is present, or the work does not run or open."
      beginning: "Changes: only some of changes made to the database design, changes made to the program implementation, and each partner recommendation addressed or declined with a reason are present or correct, or the work runs only on the simplest case."
      progressing: "Changes: changes made to the database design, changes made to the program implementation, and each partner recommendation addressed or declined with a reason are all present and work, with one minor error or omission."
      proficient: "Changes: changes made to the database design, changes made to the program implementation, and each partner recommendation addressed or declined with a reason are all present and correct, and they work as the instructions describe."
    - weight: 10
      description: "Received report submitted with the project"
      preemerging: "Received reports: at most one of the report you received included and the revised project included is present, or the work does not run or open."
      beginning: "Received reports: only some of the report you received included and the revised project included are present or correct, or the work runs only on the simplest case."
      progressing: "Received reports: the report you received included and the revised project included are all present and work, with one minor error or omission."
      proficient: "Received reports: the report you received included and the revised project included are all present and correct, and they work as the instructions describe."
    - weight: 5
      description: "Partners' work removed"
      preemerging: "Cleanup: at most one of no copies of your partners' code or design left in your submission and only the reports you wrote and received is present, or the work does not run or open."
      beginning: "Cleanup: only some of no copies of your partners' code or design left in your submission and only the reports you wrote and received are present or correct, or the work runs only on the simplest case."
      progressing: "Cleanup: no copies of your partners' code or design left in your submission and only the reports you wrote and received are all present and work, with one minor error or omission."
      proficient: "Cleanup: no copies of your partners' code or design left in your submission and only the reports you wrote and received are all present and correct, and they work as the instructions describe."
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
      progressing: "Your README summarizes the review, lists each recommendation you received and what you changed in response, answers every bolded question on the page, and says how to run the project, with one small gap such as a missing run step or one unanswered question."
      proficient: "Your README summarizes the review, lists each recommendation you received and what you changed in response, answers every bolded question on the page, and says how to run the project, and a grader can follow it to run or read the work without asking anything."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing, or your submission is empty or will not open."
      beginning: "Several required items are missing, empty, or will not open."
      progressing: "Every required item is present except one minor item, or one item does not open."
      proficient: "Every item the page asks for is present and opens: the README, your revised project, the reports you wrote, and the reports you received, exported together in one ZIP."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "You included large unrelated material (your partners' code, compiled files, virtual environments, or IDE files), or a secret such as a password or key."
      beginning: "You included several stray items, such as build output, IDE or operating system files, or duplicate or old copies."
      progressing: "You included one stray item, such as a single temporary file or one old copy."
      proficient: "You included only what was asked for: no copy of your partners' code, compiled files, virtual environments, or IDE files, no duplicate or old copies, and no secrets."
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
      progressing: "You use the names the assignment specifies (here: reports named by author and reviewer, for example review-of-name-by-name); every other name follows a reasonable convention that you chose, with one or two inconsistencies."
      proficient: "You use the names the assignment specifies (here: reports named by author and reviewer, for example review-of-name-by-name); every other name follows a reasonable convention that you chose and apply consistently, and each name says what the thing is or does."

tags:
  - review
  
---

In this lab, you will review a sample from each partner in your group, identify good examples of database design principles, and make recommendations for improvement.  When you receive these recommendations from each partner, implement them in your project database design *and* program implementation, and submit your chosen project along with the report you received.

You will work in groups of three in this lab, so that each person will review the code of two other people, and receive feedback from two others as well.

## What to Do
Choose one of your recent database design and implementation projects (a lab or an assignment), and exchange it with your partners, one-at-a-time.  You can do this by sharing your screen with them via a Zoom or Google Hangouts connection.  While your partner is reviewing your project, you can review theirs.

Write a report of at least one page for each partner's work, commenting on their database design and implementation code style.  Specifically, you should highlight at least three items that were done well in terms of code readability and style as well as database system design, plus at least three items that could be improved.  You will be asked to make the changes from your partner's feedback, so the more detailed and specific you can be about what to do, the easier it will be for your partner (and, in turn, for you!).  

When you are finished writing your reports, exchange each with the appropriate partner.  Each partner should take turns sharing their screen and allowing the other partners to discuss the code and their reports as a group together.

Remove the work you received from your partners when finished.

## A Word about Code Reviews

Sharing your code with others in a [code review](https://en.wikipedia.org/wiki/Code_review) for feedback can feel unnatural at first, since you are exposing your creative effort to others for their opinions.  Writing code is indeed a creative process, and it reveals something about the way each individual thinks about solving problems.  One important thing to remember is that the code review process does not exist to critique one's approach to problem solving; instead, the goal is to find bugs or vulnerabilities in that code, and to help elevate everyone's coding quality by discussing best practices as a group.  I remember learning programming the first time and wondering "am I really doing this correctly?"  Code review offers a peer review process that is intended not to critique your work, but rather to offer opportunities to elevate your code quality in ways you might not have considered before.  Computer Science and software development are collaborative disciplines and activities, and writing code that is easy to share with others benefits your team and your software's users.  Remember that it is not personal: it is about helping each other to make good code even better.

## What to Turn In

When you're done, write a README for your project, and save all your files, before exporting your project to ZIP.  In your README, answer any bolded questions presented on this page.  

1. Submit one ZIP file exported from your project, in a single Canvas submission.
2. Name your ZIP and the files in it clearly, and use the same naming convention throughout; this page does not require specific names.
3. Include a README that answers every bolded question on this page, your revised project, the review reports you wrote, and the review reports you received.
4. Remove the work you received from your partners; do not include their code.
5. Leave out compiled files, virtual environments, IDE and operating system files, database files created by running your program, duplicate or old copies, and anything secret. If you keep the project in a repository, add a `.gitignore` for these.
