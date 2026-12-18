<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-sql2.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# SQL with a Database in Docker

A real database server is a program we can start and stop like any other. Docker lets us run PostgreSQL on our own computer with no installation fights, then connect to it from the command line and from Python.

**By the end of today you can:**

- Start a database engine with Docker
- Connect to it with `psql` and with Python, and run SQL against it
- Keep your connection parameters out of your source code

<details><summary>Speaker notes</summary>

Docker installs vary a lot by operating system, so give teams a few minutes to compare notes. If one team's install is stuck, pair them with a team that is already running, and keep going.

</details>

## Installing Docker

Install Docker on your computer. On Ubuntu:

```
# alternatively, add the docker apt repository and install using apt: 
# https://docs.docker.com/engine/install/ubuntu/
sudo apt install snapd
sudo snap install docker

sudo groupadd docker
sudo usermod -aG docker ${USER}
sudo chmod 666 /var/run/docker.sock
```

**Discuss:** What does each of these commands do, judging by its name?

**Do:** Install Docker, then check it with `docker --version`.

<details><summary>Speaker notes</summary>

These are the Ubuntu commands. Windows and macOS students use Docker Desktop from the Docker site. Mention that the `chmod` line is a convenience for a personal machine, not something to do on a shared server.

</details>

## A Docker Compose File

We can describe the services and settings for our containers in a `docker-compose.yml` file, and Docker pulls the images from Docker Hub. Create this file:

```
version: '3.1'

services:

  db:
    image: postgres
    container_name: pgdb
    restart: always
    environment:
      POSTGRES_USER: root
      POSTGRES_PASSWORD: root
      POSTGRES_DB: mydb
    ports:
      - "5432:5432"

  adminer:
    image: adminer
    container_name: pgadmin
    restart: always
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@admin.com
      PGADMIN_DEFAULT_PASSWORD: root
    ports:
      - "8080:8080"
```

To start both services, run `docker-compose up -d`.

**Discuss:** The file defines two services. What does each one do, and which line tells you?

**Do:** Create the file and run `docker-compose up -d`. Then run `docker ps` and find both containers.

<details><summary>Speaker notes</summary>

Walk the file top to bottom: the image, the container name, the environment settings that create the user and database, and the port mapping. The port mapping is the key idea for the next slide.

</details>

## Exploring the Container

Open `localhost:8080`. That is a port on your own computer that forwards to port 8080 in the container, as set by the `ports` lines in `docker-compose.yml`. Log in with host `db` (the service name in the file), username `root`, password `root` and database `mydb`.

To get a shell inside the container, run `docker exec -it pgdb bash`, where `pgdb` is the container name from the compose file.

**Discuss:** Why is the host called `db` here, and not `localhost`?

**Do:** Log in through the web page, then open a shell with `docker exec` and run `ls`.

<details><summary>Speaker notes</summary>

The web page runs in its own container, so it reaches the database by service name. Your terminal runs on your own computer, so it reaches the database through the published port. We use that on the next slide.

</details>

## Connecting with psql

Install the PostgreSQL client:

```
sudo apt install postgresql-client postgresql-client-common postgresql-common libpq-dev
```

Connect with `psql`, giving the hostname, port, username and database. It prompts for the password you set in the compose file:

```
psql -h localhost -p 5432 -U root -d mydb
```

Once connected, you can run SQL in the usual way:

<!-- run: id=cs377-activity-sql2-1 viz=sql -->
```sql
CREATE TABLE accounts (
	user_id serial PRIMARY KEY,
	username VARCHAR ( 50 ) UNIQUE NOT NULL,
	password VARCHAR ( 50 ) NOT NULL,
	email VARCHAR ( 255 ) UNIQUE NOT NULL,
	created_on TIMESTAMP NOT NULL,
        last_login TIMESTAMP 
);

INSERT INTO accounts (username, password, email, created_on) VALUES ('user', 'pass', 'user@user.com', '10/16/2023');

SELECT * FROM accounts;
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-sql2-1)

Back in the web interface, you can see this table, with options to create triggers and foreign keys directly.

**Discuss:** Which constraints does the `accounts` table enforce, and on which columns?

**Do:** Run the three statements in `psql`, then reload the web page and find the table.

<details><summary>Speaker notes</summary>

This table stores a plain-text password for the sake of a short example. In real systems you store a hash of the password, never the password itself.

</details>

## Connecting from Python

You can connect to the same instance from a program:

```python
import psycopg2

try:
    conn = psycopg2.connect(host="localhost", database="mydb", user="root", password="root", port=5432)

    cur = conn.cursor()

    cur.execute('SELECT * FROM accounts')
    result = cur.fetchall()

    print(result)
except (Exception, psycopg2.DatabaseError) as e:
    print(e)
finally:
    if not (conn is None):
        conn.close()
```

**Discuss:** Which values here would you rather not type into your source code?

**Do:** Install the library with `pip install psycopg2-binary`, run the program, and check that it prints the row you inserted.

<details><summary>Speaker notes</summary>

The `finally` block closes the connection whether or not the query worked.

</details>

## Protecting Connection Parameters

The `configparser` library lets you keep connection parameters, such as the password, in a file you can set to `600` permissions, so only the file owner can read or write it. Run `chmod 600 database.ini` and add the file to your `.gitignore` so it never uploads to a repository. For more protection, you could encrypt the file with a private key on your computer and decrypt it inside the program.

Add this function to your program:

```python
# https://www.postgresqltutorial.com/postgresql-python/connect/
from configparser import ConfigParser

def config(filename='database.ini', section='postgresql'):
    # create a parser
    parser = ConfigParser()
    # read config file
    parser.read(filename)

    # get section, default to postgresql
    db = {}
    if parser.has_section(section):
        params = parser.items(section)
        for param in params:
            db[param[0]] = param[1]
    else:
        raise Exception('Section {0} not found in the {1} file'.format(section, filename))

    return db
```

It returns a dictionary you can pass as keyword arguments to `psycopg2.connect()`:

```python
db_params = config()
conn = psycopg2.connect(**db_params) # replace the call above
```

Your `database.ini` file holds the connection parameters:

```
[postgresql]
host=localhost
port=5432
database=mydb
user=root
password=root
```

**Discuss:** Why does this file need `600` permissions and a `.gitignore` entry?

**Do:** Create `database.ini`, set its permissions, and change your program to read its parameters from it.

<details><summary>Speaker notes</summary>

Connect this to the dotenv slide from the previous session. Both approaches keep secrets out of the source.

</details>

## Initializing the Database at Startup

Create a file named `init.sql` in a directory `postgres/init` inside your Docker directory (the one with `docker-compose.yml`). It can hold your setup statements, such as your `CREATE TABLE` commands.

Next, create a `Dockerfile` with these contents. It creates a `docker-entrypoint-initdb.d` directory, which holds startup scripts that PostgreSQL runs when the container starts, and copies your `init.sql` into it:

```
FROM postgres

RUN mkdir -p /docker-entrypoint-initdb.d/
ADD postgres/init/init.sql /docker-entrypoint-initdb.d/init.sql
RUN chmod -R 775 /docker-entrypoint-initdb.d

ENV MYSQL_ROOT_PASSWORD root

```

Then change the `db` service in `docker-compose.yml` to build from this directory, mount `init`, and set a default `POSTGRES_ROOT_PASSWORD`:

```
  db:
    build: .
    image: postgres
    container_name: pgdb
    restart: always
    environment:
      POSTGRES_USER: root
      POSTGRES_PASSWORD: root
      POSTGRES_DB: mydb
      POSTGRES_ROOT_PASSWORD: root
    ports:
      - "5432:5432"
    volumes:
      - ./postgres/init:/docker-entrypoint-initdb.d
```

Build the image first with `docker build .`, then run `docker-compose up -d` as before. You may need to remove and re-create the containers and images, as shown on the next slide.

**Discuss:** What is the benefit of putting `CREATE TABLE` in `init.sql` rather than typing it into `psql` each time?

**Do:** Move the `accounts` table into `init.sql`, rebuild, and check that the table exists on a fresh start.

<details><summary>Speaker notes</summary>

PostgreSQL only runs these scripts when it creates a brand new data directory. If a table does not appear, the old container is probably still holding the old data, so use the cleanup commands on the next slide.

</details>

## Removing the Docker Instance

To remove your containers and images for good:

```
# List all containers (only IDs)
docker ps -aq
# Stop all running containers
docker stop $(docker ps -aq)
# Remove all containers
docker rm $(docker ps -aq)
# Remove all images
docker rmi $(docker images -q)
# Remove all volumes
docker volume rm $(docker volume ls)
```

**Discuss:** These commands remove everything, not just this project. When is that what you want, and when is it risky?

**Do:** Run the first command and read the list before you run any removal.

<details><summary>Speaker notes</summary>

Read the list of containers aloud before running the removal commands, because they apply to every container on the machine, not only ours.

</details>

## Further Reading

- [Installing Docker](https://docs.docker.com/engine/install/ubuntu/)
- [postgres Tutorial](https://www.postgresqltutorial.com/postgresql-python/connect/)
- [Execute SQL Commands at postgresql DB Startup with Docker](https://medium.com/@aedemirsen/execute-sql-commands-at-postgresql-db-startup-with-docker-2be0abadec48)

<details><summary>Speaker notes</summary>

The first link is the full install guide for platforms other than Ubuntu.

</details>
