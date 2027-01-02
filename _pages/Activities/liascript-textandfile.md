<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-textandfile.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Text and File Management

A database starts as data in a file. Today we read files, write files, and look at the text formats (flat files, JSON and CSV) that programs use to share data.

**By the end of today you can:**

- Read a file for processing, line by line
- Write and append to a file
- Represent a model in a text file format such as JSON or CSV
- Say what an encoding is and why a program has to name one

<details><summary>Speaker notes</summary>

This is the first full day, so go slowly and let teams get comfortable working together. Everything here is Python you have seen before, applied to files. The File I/O lab, handed out next time, is built on these slides.

</details>

## A Flat File: GEDCOM

<a title="Gringer, Public domain, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:CousinTree_kinship.svg"><img width="512" alt="CousinTree kinship" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/CousinTree_kinship.svg"></a>

<iframe title="Embedded content: en.wikipedia.org GEDCOM" src="https://en.wikipedia.org/wiki/GEDCOM#Example" width="100%"></iframe>

The GEDCOM file format defines ancestral history. Open the [example on Wikipedia](https://en.wikipedia.org/wiki/GEDCOM#Example) if it does not display above.

**Discuss:** What do you think each of the line headings mean? If you aren't sure, write one down and skip it for now; we'll check the [specifications](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) later!

**Discuss:** What do you think the numbers mean at the beginning of each line?

**Discuss:** What is a "record" in this format? How many different types of records can you find, and how many records of each type are there?

**Do:** Draw a diagram representing the family depicted by this example.

**Do:** Could you represent this data in a more friendly way by making "tables" or spreadsheets? Try representing the basic information in Microsoft Excel, using the [`VLOOKUP` function](https://support.microsoft.com/en-us/office/vlookup-function-0bbc8083-26fe-4963-8ab8-93a18ad188a1) to refer to data across tables.

<details><summary>Speaker notes</summary>

Let teams guess before you open the specification. The table version is the first hint that a database is a better home for this data than a flat file.

</details>

## JSON

<iframe title="Embedded content: api.weatherusa.net forecast" src="https://api.weatherusa.net/v1/forecast?q=40.1915,-75.4559&daily=0&units=e&maxtime=7d" width="100%"></iframe>

This JSON result was returned from a web request to [https://api.weatherusa.net/v1/forecast?q=40.1915,-75.4559&daily=0&units=e&maxtime=7d](https://api.weatherusa.net/v1/forecast?q=40.1915,-75.4559&daily=0&units=e&maxtime=7d), which obtains the 7-day forecast at Ursinus College given the College's latitude and longitude GPS coordinates. Use a [JSON Pretty Printer](https://jsonformatter.org/json-pretty-print) to better format the JSON for reading.

<iframe title="Python Weather Client" height="600px" width="100%" src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonWeatherClient.zip&title=Python%20Weather%20Client" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

**Discuss:** What do the curly braces represent?

**Discuss:** What does the square bracket represent?

**Do:** Paste the result into the pretty printer, and find the part of the forecast you would want to show on a weather app.

<details><summary>Speaker notes</summary>

The code viewer above holds a small client that fetches this result. We come back to it when we read JSON in Python.

</details>

## Reading a JSON Response

<div align="left">
<pre>
<code>
{
    "response": {
        "version": "0.1",
        "termsofService": "http://www.wunderground.com/weather/api/d/terms.html",
        "features": {
            "conditions": 1
        }
    },
    "current_observation": {
        "image": {
            "url": "http://icons-ak.wxug.com/graphics/wu2/logo_130x80.png",
            "title": "Weather Underground",
            "link": "http://www.wunderground.com"
        },
        "display_location": {
            "city": "Philadelphia",
            "state": "PA",
            "zip": "19104",
            "latitude": "39.96150970",
            "longitude": "-75.19716644",
            "elevation": "41.00000000"
        },
        "observation_location": {
            "full": "University City - West Philadelphia, Philadelphia, Pennsylvania",
            "city": "University City - West Philadelphia, Philadelphia",
            "state": "Pennsylvania",
            "latitude": "39.950554",
            "longitude": "-75.211868",
            "elevation": "70 ft"
        },
      "temp_f": 76.5,      
    }
}
</code>
<pre>
</div>

**Discuss:** What is the path to `longitude`?

**Discuss:** What is the path to `temp_f`?

**Do:** Write each path as a chain of names, from the outermost brace inward.

<details><summary>Speaker notes</summary>

Two different `longitude` values live in this file, so a path has to say which one. That is the idea behind a key.

</details>

## Characters Are Numbers

Computers store bits, so text has to be turned into numbers. ASCII (American Standard Code for Information Interchange) gives each character a number: `A` is 65. Unicode extends the idea to cover Latin, Cyrillic, Chinese and many other scripts.

In Python, `ord()` gives the number for a character, and `chr()` gives the character for a number.

<!-- run: id=cs377-activity-textandfile-1 viz=env -->
```python
# ASCII value of 'A'
ascii_value = ord('A')
print(ascii_value)  # Output: 65

# Character corresponding to Unicode code point 65
character = chr(65)
print(character)  # Output: A
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-1) <!-- code-viz link -->

Further reading:

- [ASCII - Wikipedia](https://en.wikipedia.org/wiki/ASCII)
- [Unicode - Wikipedia](https://en.wikipedia.org/wiki/Unicode)

**Do:** Predict what `chr(66)` and `ord('a')` print, then run them.

<details><summary>Speaker notes</summary>

Ask a team to say out loud how a program could change a letter's case using only these two functions.

</details>

## Encoding and Decoding

An encoding turns text into bytes, and decoding turns bytes back into text. If a program reads a file with the wrong encoding, the text can be garbled or lost. Python's `encode()` and `decode()` methods take the encoding as an argument.

<!-- run: id=cs377-activity-textandfile-2 viz=env -->
```python
text = 'Hello, World!'

# Encoding text to UTF-8
encoded_text = text.encode('utf-8')
print(encoded_text)  # Output: b'Hello, World!'

# Decoding UTF-8 text
decoded_text = encoded_text.decode('utf-8')
print(decoded_text)  # Output: Hello, World!
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-2) <!-- code-viz link -->

When you read or write a text file, name the encoding with the `encoding` parameter of `open()`. If you leave it out, Python picks one for you, and it can differ from machine to machine.

Further reading: [Standard encodings - Python documentation](https://docs.python.org/3/library/codecs.html#standard-encodings)

**Discuss:** What does the `b` in front of the encoded string tell you about its type?

<details><summary>Speaker notes</summary>

The practice deck shows ASCII, UTF-8 and UTF-16 side by side. For today, remember that UTF-8 is the usual choice.

</details>

## Opening a File

`open()` takes a path and a mode. The common modes are:

- **"r"**: read (the default)
- **"w"**: write; creates the file, or erases it if it already exists
- **"a"**: append; creates the file if needed and adds to the end
- **"x"**: create; fails if the file already exists
- **"b"**: binary mode, for non-text files
- **"t"**: text mode (the default)

Close a file when you are done so Python releases it. The `with` statement does this for you, even if an error happens in the middle.

**Discuss:** Which mode would you use to add one line to a log file without losing the old lines? Which would you use to start a fresh copy of a file?

**Do:** Predict what happens to a file that already has data in it if you open it with `"w"` and close it right away.

<details><summary>Speaker notes</summary>

Opening with `"w"` is the classic way to lose a file by accident. Have teams try it on a throwaway file.

</details>

## Reading a File

There are three common ways to read:

- `read()` returns the whole file as one string
- `readline()` returns one line
- `readlines()` returns all the lines as a list of strings

```python
# Open the file in read mode
file = open("data.txt", "r")

# Read the entire content of the file
content = file.read()
print(content)

# Close the file
file.close()
```

The `with` statement closes the file for us:

```python
# Read a file using 'with' statement
with open('example.txt', 'r') as file:
    contents = file.read()
    print(contents)
```

To handle one line at a time, loop over the file object. This works on files of any size, because only one line is in memory at a time.

```python
# Read a file line by line
with open('example.txt', 'r') as file:
    for line in file:
        # Process each line
        print(line)
```

**Discuss:** Why does each line print with a blank line after it? (Hint: what does `print` add, and what does each line already end with?)

**Do:** Make a small `example.txt` of your own, and read it with `read()`, then `readlines()`, then the loop. Compare what each gives you.

<details><summary>Speaker notes</summary>

Do not rush the blank-line question. Every student hits it once, and teams will find the fix in the CSV slides.

</details>

## Writing a File

Open the file in write mode and call `write()`. Writing overwrites what was there. To add to the end instead, open the file in append mode.

```python
# Open the file in write mode
file = open("output.txt", "w")

# Write data to the file
file.write("Hello, World!")

# Close the file
file.close()
```

Here is the basic pattern again, with a model you can run. It opens a file for appending, writes, reads the contents back and splits them into lines and words.

```python
f = open("somepath.txt", "a+") # a+ for append to the end, w for overwrite

f.write("This is a test")

data = f.read() # can provide the number of bytes

lines = data.split("\n")
words = data.split()

f.close()
```

<iframe title="Python File IO" height="600px" width="100%" src="https://www.billmongan.com/Ursinus-CS377/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-CS377%2Fgh-pages%2Ffiles%2Freplit%2FPythonFileIO.zip&title=Python%20File%20IO" scrolling="yes" frameborder="no" allowfullscreen="true" sandbox="allow-scripts allow-same-origin"></iframe>

**Do:** Modify this program to read a comma separated value, and for each row, print every column individually via a loop (so that they print without the commas!).

<details><summary>Speaker notes</summary>

The CSV exercise sets up the next two slides. Let teams use `split(',')` and see where it breaks, before we meet the `csv` library.

</details>

## JSON in Python

JSON (JavaScript Object Notation) is a popular data format for sending data between programs, including between web applications and servers. Python's built-in `json` module reads and writes it.

```python
import json
```

To read, use `json.load()` for a file and `json.loads()` for a string:

```python
import json

with open('data.json') as f:
    data = json.load(f)

print(data)
```

<!-- run: id=cs377-activity-textandfile-12 viz=env -->
```python
import json

json_string = '{"name": "John", "age": 30, "city": "New York"}'
data = json.loads(json_string)

print(data)
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-12) <!-- code-viz link -->

To write, use `json.dump()` for a file and `json.dumps()` for a string:

```python
import json

data = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

with open('data.json', 'w') as f:
    json.dump(data, f)
```

<!-- run: id=cs377-activity-textandfile-13 viz=env -->
```python
import json

data = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

json_string = json.dumps(data)

print(json_string)
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-13) <!-- code-viz link -->

**Discuss:** Which of these four calls would you use to turn the weather response from earlier into something you can index?

<details><summary>Speaker notes</summary>

The trailing `s` stands for string. That is the whole difference between `load` and `loads`, and between `dump` and `dumps`.

</details>

## JSON Becomes a Dictionary

JSON maps naturally to a Python dictionary, because both are collections of keys and values. After `json.loads()` or `json.load()`, you use the result like any other dictionary.

<!-- run: id=cs377-activity-textandfile-14 viz=env -->
```python
import json

# JSON string
json_string = '{"name": "John", "age": 30, "city": "New York"}'

# Use json.loads() to convert JSON string to a Python dictionary
data = json.loads(json_string)

# Now data is a Python dictionary
print(type(data))  # <class 'dict'>
print(data)  # {'name': 'John', 'age': 30, 'city': 'New York'}
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-14) <!-- code-viz link -->

For example, `data['name']` gives you the name. A file loads the same way:

```python
import json

# Open the JSON file
with open('data.json') as f:
    data = json.load(f)

# Now data is a Python dictionary
print(type(data))  # <class 'dict'>
```

**Do:** Using the sample response from earlier, write the Python expressions that reach `longitude` and `temp_f` once the response is in a dictionary named `data`.

<details><summary>Speaker notes</summary>

This connects the paths from the sample response slide to the square-bracket syntax. Dictionaries inside dictionaries need one bracket pair per level.

</details>

## CSV by Hand

CSV (Comma-Separated Values) is a common format for tables. First, let's read and write one with only the file operations we already know, so we see what the format is.

To read, we split each line on the comma:

```python
filename = "data.csv"

# Open the CSV file in read mode
with open(filename, 'r') as file:
    # Read all lines from the file
    lines = file.readlines()

    # Process each line
    for line in lines:
        # Split the line into values
        values = line.strip().split(',')

        # Process the values
        for value in values:
            # Do something with the value
            print(value)
```

To write, we join each row with commas and end it with a newline:

```python
filename = "output.csv"

# Sample data
data = [
    ['Name', 'Age', 'Country'],
    ['John', '25', 'USA'],
    ['Alice', '30', 'Canada'],
    ['Bob', '20', 'UK']
]

# Open the CSV file in write mode
with open(filename, 'w') as file:
    # Write data to the file
    for row in data:
        line = ','.join(row)
        file.write(line + '\n')
```

**Discuss:** What would break if a name in the data contained a comma, like `"Smith, John"`?

<details><summary>Speaker notes</summary>

That question is the reason the `csv` library exists. Let teams find a failing row before you show the library on the next slide.

</details>

## CSV with the `csv` Library

Python's `csv` library handles the details for us. `csv.reader` gives you each row as a list, and `csv.writer` writes rows for you.

```python
import csv

filename = "data.csv"

# Open the CSV file using csv.reader
with open(filename, 'r') as file:
    # Create a csv.reader object
    reader = csv.reader(file)

    # Process each row
    for row in reader:
        # Process the values
        for value in row:
            # Do something with the value
            print(value)
```

```python
import csv

filename = "output.csv"

# Sample data
data = [
    ['Name', 'Age', 'Country'],
    ['John', '25', 'USA'],
    ['Alice', '30', 'Canada'],
    ['Bob', '20', 'UK']
]

# Open the CSV file using csv.writer
with open(filename, 'w', newline='') as file:
    # Create a csv.writer object
    writer = csv.writer(file)

    # Write data to the file
    writer.writerows(data)
```

**Do:** Rewrite your earlier column-printing loop with `csv.reader`, and try it on a row that has a quoted comma in it.

<details><summary>Speaker notes</summary>

Point out `newline=''` on the writer. Without it you can get blank lines between rows on some systems.

</details>

## Wrap-Up

**Exit question (in your notebook):** A flat file, a JSON file and a CSV file can all hold the same family tree. What would you gain and what would you lose by choosing each one?

**After class:**

- Work through the [practice deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-textandfile-practice.md): seeking in large files, reading in chunks, error handling, permissions, character encodings, binary files and the ZIP format.
- The File I/O lab (handed out next time) has you design a family tree file format, write a program that writes it, and read a partner's format. Keep the GEDCOM slide in mind.

<details><summary>Speaker notes</summary>

Collect the exit questions. The practice deck is self-paced reading for anyone who wants it, and nothing in it is needed for the first lab.

</details>
