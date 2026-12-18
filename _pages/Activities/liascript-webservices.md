<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-webservices.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# RESTful Web Services and Databases

A web service puts a database behind HTTP, so any client in any language can use the data without database credentials. Today we see where a web service sits among the ways a program can talk to a database, then build and call one.

**By the end of today you can:**

- Integrate a Flask web service with a NoSQL database
- Tell apart the layers of database interfaces (driver/DB-API, ORM and REST) and choose an appropriate one for an application
- Call a web service from Python, `curl` and a web page

<details><summary>Speaker notes</summary>

You will build this stack in the RESTful Web Services assignment. Today is the vocabulary and the first working pieces.

</details>

## Layers of Database Interfaces

There are three common "altitudes" for talking to a database, and real systems usually stack them:

```
+---------------------------------------------------------------+
|  Any client: browser, curl, mobile app, another service        |
|      |  HTTP + JSON ("GET /api/v1/person/1")                   |
|      v                                                         |
|  REST web service (Flask)          <- interface 3: the network |
|      |  Python objects (Person)                                |
|      v                                                         |
|  ORM layer (e.g., SQLAlchemy)      <- interface 2: objects     |
|      |  SQL ("SELECT ... WHERE id = ?")                        |
|      v                                                         |
|  Driver / DB-API (sqlite3, PyMySQL) <- interface 1: SQL        |
|      |  the database's wire protocol                           |
|      v                                                         |
|  Database engine                                               |
+---------------------------------------------------------------+
```

| Layer | You write | Example | Who typically uses it |
|---|---|---|---|
| Driver / DB-API | SQL strings | `cursor.execute("SELECT * FROM person WHERE id = ?", (pid,))` | Code running next to the database |
| ORM | Classes and objects | `session.get(Person, pid)` | Application developers on the same team |
| REST web service | HTTP requests | `GET /api/v1/person/1` | Any client, anywhere, in any language |

**Discuss:** The [Flask REST example](https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FFlaskExample.zip&title=Flask%20REST%20Example) stores its `people` list in memory rather than a database. Which layer(s) from the table would you add to persist the data, and where in the code would each go?

<details><summary>Speaker notes</summary>

Open the example and find the list before you answer. Then trace one request from the client down to the data.

</details>

## Interface 1: The Python DB-API

Python database drivers such as `sqlite3`, `PyMySQL` and `psycopg2` all follow [PEP 249, the Python Database API](https://peps.python.org/pep-0249/). That is why the code looks alike across engines: `connect()` gives you a connection, `cursor()` a cursor, `execute()` runs SQL (with `?` or `%s` placeholders), and `fetchall()` or `fetchone()` return results.

```python
import sqlite3

conn = sqlite3.connect("people.db")
cur = conn.cursor()
cur.execute("SELECT name, age FROM person WHERE id = ?", (1,))
row = cur.fetchone()   # e.g., ("Alex", 38)
conn.close()
```

You write raw SQL, so you have full control. You are also responsible for parameterizing inputs (never concatenate), managing transactions, and turning rows (plain tuples) into objects.

**Do:** Change the query to look up a person by name, keeping the parameter placeholder.

<details><summary>Speaker notes</summary>

If a team concatenates the name into the string, stop and ask what happens with a quote in the name.

</details>

## Interface 2: The ORM Layer

An **Object-Relational Mapper (ORM)** such as [SQLAlchemy](https://www.sqlalchemy.org/) sits on a DB-API driver. It maps tables to classes and rows to objects, and it generates the SQL.

```python
person = session.get(Person, 1)   # ORM issues the SELECT for us
print(person.name, person.age)    # a real Python object, not a tuple
```

It handles parameterization, type conversion and relationships (a `person.emails` attribute instead of a manual join). The trade-off is a layer of machinery between you and the SQL, so for unusual or performance-critical queries developers often drop back to interface 1. We use this layer in the [SQLAlchemy activity](https://www.billmongan.com/Ursinus-CS377/Activities/SQLAlchemy).

## Interface 3: REST over the Database

The first two interfaces need a client that is *your own program*, with database credentials and a network route to the database. A **RESTful web service** wraps the database in HTTP, so any client can use it without database credentials.

| CRUD operation | SQL (interface 1) | HTTP (interface 3) |
|----------------|-------------------|---------------------|
| Create | `INSERT INTO person ...` | `POST /api/v1/person` |
| Read   | `SELECT ... WHERE id = 1` | `GET /api/v1/person/1` |
| Update | `UPDATE person SET ... WHERE id = 1` | `PUT /api/v1/person/1` |
| Delete | `DELETE FROM person WHERE id = 1` | `DELETE /api/v1/person/1` |

**Discuss:** Each layer trades control for convenience. What does the REST layer give you that the DB-API layer cannot? What does the DB-API layer let you do that would be awkward through REST?

**Discuss:** Why do we not simply expose the database's own network port (for example, MySQL's port 3306) to the Internet and let clients run SQL directly? List at least two reasons.

<details><summary>Check your answers</summary>

The web service layer enforces *authentication* (who are you?), *authorization* (which rows may you touch?), *validation* (is this input sane?) and *shape* (clients see friendly JSON, not your schema). The database credentials stay on the server, ideally in a `.env` configuration file rather than in the code, as in the [SQL activity](https://www.billmongan.com/Ursinus-CS377/Activities/SQL#keeping-credentials-out-of-your-code-with-dotenv).

**Choosing a layer:** inside one program, use the DB-API or an ORM. Between programs, machines or organizations, put a REST interface in front. Most production systems use all three, which is the stack you build in the [RESTful Web Services assignment](https://www.billmongan.com/Ursinus-CS377/Assignments/RESTful).

</details>

## A RESTful Web Service in Flask

![SQL and HTTP](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/SQLyHTTP.JPG)

Image: Santiago Paredes, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:SQLyHTTP.JPG).

Open the [Python Flask DB example](https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonFlaskDBExample.zip&title=Python%20Flask%20DB%20Example). Miguel Grinberg's tutorial, [Flask RESTful Web Services](https://blog.miguelgrinberg.com/post/designing-a-restful-api-with-python-and-flask), covers resource modeling, routing, request handling and response formatting, and stresses using HTTP status codes to report the outcome of a request.

**Discuss:** The URL bindings to each function look similar from function to function; what differentiates them and what actions each function takes?

**Discuss:** What HTTP **methods** (or verbs) do you see in this program? To what part of the CRUD model does each correspond?

**Discuss:** What happens if you request a person ID that doesn't exist?

**Discuss:** How would you modify this example to incorporate a NoSQL database backend? How about a relational database backend?

**Do:** Investigate what it means to be a **RESTful** web service.

<details><summary>Speaker notes</summary>

Run the example and request an id that exists and one that does not. Compare the status codes you get back.

</details>

## Calling a Service from Python

With the [requests](https://realpython.com/python-requests/) library, this call creates a person:

```python
import requests

resp = requests.post("http://127.0.0.1/api/v1/person", json={"age": 38, "name": "Alex"}, headers={'Accept': 'application/json'})
```

**Discuss:** How might you make an HTTP get request to retrieve the set of people from your example web service?

**Do:** Investigate how to add authentication to an HTTP request.

The same library handles GET, POST, PUT and DELETE, headers, query parameters and JSON responses. A GET request:

```python
import requests

response = requests.get('https://api.example.com/users')
if response.status_code == 200:
    users = response.json()
    print(users)
```

A POST request, using the JSONPlaceholder fake REST API for testing and prototyping:

```python
import requests
import json

url = 'https://jsonplaceholder.typicode.com/posts'
data = {'title': 'foo', 'body': 'bar', 'userId': 1}

response = requests.post(url, data=json.dumps(data))

print(response.status_code)
print(response.json())
```

And a PUT request:

```python
import requests
import json

url = 'https://jsonplaceholder.typicode.com/posts/1'
data = {'id': 1, 'title': 'foo', 'body': 'bar', 'userId': 1}

response = requests.put(url, data=json.dumps(data))

print(response.status_code)
print(response.json())
```

POST submits data to be processed by a resource, such as a completed web form. PUT updates an existing resource with new data.

<details><summary>Speaker notes</summary>

Run the GET first and print the JSON before you touch the other two.

</details>

## Calling a Service with curl

[curl](https://flaviocopes.com/http-curl/) is a command-line tool for HTTP requests. It can pass headers, cookies and authentication, follow redirects, set the method and body, and show response headers and status codes. See the [curl manual](https://curl.se/docs/manpage.html).

```bash
curl -X GET https://api.example.com/users
```

The POST and PUT requests above, as curl:

```bash
curl -X POST -H "Content-Type: application/json" -d '{"title":"foo", "body":"bar", "userId":1}' https://jsonplaceholder.typicode.com/posts
```

```bash
curl -X PUT -H "Content-Type: application/json" -d '{"id":1, "title":"foo", "body":"bar", "userId":1}' https://jsonplaceholder.typicode.com/posts/1
```

**Do:** Investigate how to use curl to invoke the web services in your own Flask example, and make each of your requests with curl.

<details><summary>Speaker notes</summary>

Compare each curl option with the argument it matches in the Python call.

</details>

## Authentication

Common RESTful methods include Basic Auth, OAuth, JWT (JSON Web Tokens) and API keys. See [Authentication with Flask](https://blog.miguelgrinberg.com/post/restful-authentication-with-flask). For Basic Auth in Python:

```python
import requests
from requests.auth import HTTPBasicAuth

response = requests.get('https://api.github.com/user', auth=HTTPBasicAuth('user', 'pass'))

print(response.status_code)
```

And with curl:

```bash
curl -u user:pass https://api.github.com/user
```

This accesses the GitHub API, which supports Basic Auth for some operations. Replace `user` and `pass` with your own credentials, and store them outside your code, perhaps in an encrypted file that only your user can read.

## Accessing RESTful Data from a Web Page

A page can call a service with `fetch` and show the result. This one asks the National Weather Service for a forecast point, follows the forecast URL it returns, and fills in the page.

```
<!DOCTYPE html>
<html>
<head>
    <title>Weather App</title>
    <style>
        #weather {
            font-size: 2em;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <h1>Current Weather</h1>
    <div id="weather">Loading...</div>

    <script>
        // Initial API endpoint
        const initialApiUrl = 'https://api.weather.gov/points/40.194,-75.4563';

        // Fetch initial data from API
        fetch(initialApiUrl)
            .then(response => response.json())
            .then(data => {
                // Get forecast URL from initial data
                const forecastApiUrl = data.properties.forecast;

                // Fetch forecast data from API
                return fetch(forecastApiUrl);
            })
            .then(response => response.json())
            .then(data => {
                // Update div with forecast data
                const weatherDiv = document.getElementById('weather');
                const forecast = data.properties.periods[0];
                weatherDiv.innerHTML = `
                    <h2>${forecast.name}</h2>
                    <p>${forecast.detailedForecast}</p>
                `;
            })
            .catch(error => {
                console.error('Error:', error);
            });
    </script>
</body>
</html>
```

**Do:** Save this as an HTML file, open it in a browser, and change it to show a second forecast period.

<details><summary>Speaker notes</summary>

Notice the second `fetch` uses a URL that came out of the first response.

</details>

## Further Reading

- [Flask RESTful Web Services](https://blog.miguelgrinberg.com/post/designing-a-restful-api-with-python-and-flask)
- [Authentication with Flask](https://blog.miguelgrinberg.com/post/restful-authentication-with-flask)
- [Python Requests Library](https://realpython.com/python-requests/)
- [How to use curl](https://flaviocopes.com/http-curl/)
