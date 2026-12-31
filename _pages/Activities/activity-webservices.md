---
layout: activity
permalink: /Activities/WebServices
title: 'CS377: Database Design - RESTful Web Services to Map to CRUD Functionality'
info:
  goals:
  - To integrate a Flask web service with a NoSQL database
  - To differentiate the layers of database interfaces (driver/DB-API, ORM, and REST) and choose an appropriate one for an application
  additional_reading:
  - title: Flask RESTful Web Services
    link: https://blog.miguelgrinberg.com/post/designing-a-restful-api-with-python-and-flask
  - title: Authentication with Flask
    link: https://blog.miguelgrinberg.com/post/restful-authentication-with-flask
  - title: Python Requests Library
    link: https://realpython.com/python-requests/
  - title: How to use curl
    link: https://flaviocopes.com/http-curl/
tags:
- nosql
- restful
- programming
---

## Layers of Database Interfaces

A client sends an HTTP request to a web service. The service can use an object-relational mapper to translate operations on objects into SQL queries. A database driver sends those queries to the database and returns the results.

Follow a request through [the deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-webservices.md).
