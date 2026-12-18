<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-textandfile-practice.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Text and File Management: Practice

This is the self-paced part of [Text and File Management](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-textandfile.md). Read it after class, and come back to it when a lab needs a technique from here.

**By the end of this deck you can:**

- Jump around in a large file with `seek()`
- Read a file in chunks, and handle errors from file operations
- Open a file in a specific encoding, and read and write binary data
- Read the header of a ZIP file by hand

## Seeking in Large Files

Reading a whole large file into memory is slow, and often you need only one section. File seeking moves the file's current position, so you can read or write at a specific place.

Python's `seek()` method takes an offset and a reference point:

```python
file_object.seek(offset, whence)
```

- `offset`: the number of bytes to move, relative to `whence`
- `whence`: the reference point for the offset
  - `0` (default): the beginning of the file
  - `1`: the current position
  - `2`: the end of the file

**Discuss:** Why would seeking to a byte position be risky in a file where lines have different lengths?

<details><summary>Speaker notes</summary>

Seeking works in bytes, not lines. That matters in the next slide, where the position we pick may land in the middle of a record.

</details>

## Example: A Section of a Large CSV

Suppose a CSV file has millions of records and you need only one section:

```
Name,Age,Location
John Doe,25,New York
Jane Smith,30,San Francisco
Alice Johnson,27,Chicago
... (millions of other records)
```

The steps are:

1. Open the file with `open()` to get a file object.
2. Decide the start and end positions of the section, from known offsets or markers in the file.
3. Use `seek()` to move to the starting position.
4. Read the number of bytes you need with `read()`.
5. Close the file when you are done.

```python
with open('large_file.csv', 'r') as file:
    # Seek to the desired starting position (e.g., 100 bytes into the file)
    file.seek(100)

    # Read the next 200 bytes (assuming the desired section ends there)
    data = file.read(200)

    # Process the extracted data
    # (e.g., parse the CSV data and perform relevant operations)

    print(data)  # Output or further processing
```

Seeking lets us read and process a large file without loading all of it, which saves memory and time.

**Do:** The sample above starts 100 bytes in. Describe what you would need to check before parsing `data` as CSV rows.

<details><summary>Speaker notes</summary>

Think about where the first and last bytes of the section land relative to the line breaks.

</details>

## Reading in Chunks

Another way to save memory is to read a fixed amount at a time. This example reads a file 1 kilobyte at a time:

```python
# Read a file in chunks
with open('example.txt', 'r') as file:
    while True:
        chunk = file.read(1024)  # Read 1 kilobyte at a time
        if not chunk:
            break
        # Process the chunk
        print(chunk)
```

Reading line by line or in chunks keeps memory use low on large files.

Further reading: [Methods of file objects - Python documentation](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects)

**Discuss:** What does an empty string from `read()` tell the loop?

<details><summary>Speaker notes</summary>

Compare this loop with the line-by-line loop from class. Each reads in a different unit.

</details>

## Streamed File Processing

A function can process a large file one line at a time and never hold the whole file:

- Reference: Beazley, D. M. (2009). Python Essential Reference. Addison-Wesley Professional.

- Python Example:
```python
def process_large_file(file_path):
    with open(file_path, 'r') as large_file:
        for line in large_file:
            # Process each line
            print(line)

process_large_file("large_file.txt")
```

**Do:** Change `process_large_file` so it prints only the lines that contain a word you pass in.

<details><summary>Speaker notes</summary>

A search over a large log file is the usual real example. Nothing needs to be held in memory between lines.

</details>

## Error Handling

File operations fail for ordinary reasons: the file is missing, or the disk has a problem. Catch the errors you expect, and say what happened.

- Reference: Flanagan, D., & Flanagan, Y. A. (2021). Python Cookbook: Modern Recipes for Busy Developers. O'Reilly Media.

- Python Example:
<!-- run: id=cs377-activity-textandfile-8 viz=env -->
```python
try:
    file = open("file.txt", "r")
    # Perform file I/O operations
    file.close()
except FileNotFoundError:
    print("File not found.")
except IOError:
    print("An I/O error occurred.")
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-8) <!-- code-viz link -->

**Discuss:** Why is `FileNotFoundError` listed before `IOError`? What would change if the order were swapped?

<details><summary>Speaker notes</summary>

Have teams read the two `except` lines and say which one runs first for a missing file.

</details>

## File Permissions

The operating system decides who can read, write or run a file. Python can read and change those permissions:

- Reference: Lutz, M. (2013). Learning Python. O'Reilly Media.

- Python Example:
```python
import os

# Get current file permissions
permissions = os.stat("file.txt").st_mode
print(f"Current permissions: {permissions:o}")

# Change file permissions
os.chmod("file.txt", 0o755)
```

**Discuss:** Why might a database file need tighter permissions than a web page?

<details><summary>Speaker notes</summary>

Keep this short. The point is that a file is not only its contents. It also has an owner and a set of rules.

</details>

## Character Encodings: ASCII

An encoding determines how the bytes in a file are turned into characters. The character set is the set of characters it can represent.

ASCII is one of the earliest standards. It uses 7 bits, for 128 characters: basic Latin letters, digits, punctuation and control characters.

- It is simple and straightforward.
- It takes less space than other encodings.
- Most computer systems understand it.

Reading ASCII-encoded data:

```python
with open('file.txt', 'r', encoding='ascii') as file:
    data = file.read()
    print(data)
```

Writing ASCII-encoded data:

```python
data = "Hello, ASCII!"
with open('file.txt', 'w', encoding='ascii') as file:
    file.write(data)
```

**Discuss:** What do you think happens if you write the character `é` with the `ascii` encoding?

<details><summary>Speaker notes</summary>

Have teams try it and read the error message together.

</details>

## Character Encodings: UTF-8

UTF-8 supports almost every character in every script. It uses 1 to 4 bytes per character.

- It is backward-compatible with ASCII: ASCII characters take one byte, so old ASCII files are valid UTF-8.
- It covers a vast range of characters, including other languages, mathematical symbols and emoji.
- It is storage-efficient, because common characters take fewer bytes.

Reading UTF-8-encoded data:

```python
with open('file.txt', 'r', encoding='utf-8') as file:
    data = file.read()
    print(data)
```

Writing UTF-8-encoded data:

```python
data = "Hello, UTF-8!"
with open('file.txt', 'w', encoding='utf-8') as file:
    file.write(data)
```

<details><summary>Speaker notes</summary>

UTF-8 is the default to reach for. Use another encoding only when a file format tells you to.

</details>

## Character Encodings: UTF-16

UTF-16 uses 2 or 4 bytes per character. It can represent every Unicode character, including those outside the Basic Multilingual Plane, which it writes as surrogate pairs.

- Most characters take the same number of bytes, which can simplify some text processing.
- It covers many scripts, including less common and historic ones.

Reading UTF-16-encoded data:

```python
with open('file.txt', 'r', encoding='utf-16') as file:
    data = file.read()
    print(data)
```

Writing UTF-16-encoded data:

```python
data = "Hello, UTF-16!"
with open('file.txt', 'w', encoding='utf-16') as file:
    file.write(data)
```

By choosing the encoding on purpose, you keep characters correct and your files readable by other programs.

**Do:** Write the same string with all three encodings, then compare the sizes of the three files.

<details><summary>Speaker notes</summary>

Compare file sizes with `ls -l` or `os.path.getsize`. Ask teams to explain the differences from what they read above.

</details>

## Binary Files

Not every file is text. Open a file in binary mode (`"wb"` and `"rb"`) to write and read raw bytes.

- Reference: VanderPlas, J. (2016). Python Data Science Handbook: Essential Tools for Working with Data. O'Reilly Media.

- Python Example:
<!-- run: id=cs377-activity-textandfile-21 viz=env -->
```python
# Write binary data
with open("file.bin", "wb") as binary_file:
    binary_file.write(b'\x00\x01\x02\x03')

# Read binary data
with open("file.bin", "rb") as binary_file:
    data = binary_file.read()
    print(data)
```
[Visualize this example](https://billjr99.github.io/Ursinus-CS377/viz/#cs377-activity-textandfile-21) <!-- code-viz link -->

**Discuss:** What would you see if you opened `file.bin` in a text editor?

<details><summary>Speaker notes</summary>

Have teams open the file and compare what they see with the four bytes in the code.

</details>

## Example: The ZIP Format

ZIP files are a binary format. With the `zipfile` module, Python compresses and extracts them for you:

- Reference: Ramalho, L. (2020). Fluent Python. O'Reilly Media.

- Python Example (Using `zipfile` module):
```python
import zipfile

# Compress files
with zipfile.ZipFile("archive.zip", "w") as zip_file:
    zip_file.write("file1.txt")
    zip_file.write("file2.txt")

# Extract files from archive
with zipfile.ZipFile("archive.zip", "r") as zip_file:
    zip_file.extractall("extracted_files")
```

Using the `zipfile` library, we can read and write zip files using its binary format. Let's also read binary data from a zip file using Python's raw file read/write operations. We will focus on the header information and the list of files inside the zip file.

We can learn about the binary format of a zip file by reviewing the [ZIP file format specification](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT) provided by PKWARE. It contains detailed information about the structure and components of ZIP files, which we use below.

<details><summary>Speaker notes</summary>

The point of the next two slides is not to build a ZIP reader. It is to see that a binary format is a set of documented byte positions.

</details>

## Reading the Zip File Header

The header of a zip file contains metadata about the file, such as the version, compression method and file entry information.

```python
# Open the zip file in binary mode
with open('example.zip', 'rb') as file:
    # Read the first 30 bytes of the file
    header_data = file.read(30)

# Extract the relevant information from the header data
version = header_data[4:6]
compression_method = header_data[6:8]
# ... (Extract other relevant information)

# Print the extracted information
print(f"Version: {version}")
print(f"Compression Method: {compression_method}")
# ... (Print other extracted information)
```

We open the zip file in binary mode, read the first 30 bytes, and pull out the values we want with slices. Then we print them.

**Do:** Find the version and compression method fields in the specification, and check that the byte positions in the slices match.

<details><summary>Speaker notes</summary>

Handle errors and edge cases when you work with binary data. The sample is a sketch, so some fields are left as comments.

</details>

## Reading the List of Files

After the header, we can list the files in the zip. Each file entry has its own header, with the file name, size and other attributes.

```python
# Open the zip file in binary mode
with open('example.zip', 'rb') as file:
    # Read the header to determine the start of the file entries
    header_data = file.read(30)
    central_directory_offset = int.from_bytes(header_data[16:20], byteorder='little')

    # Seek to the start of the central directory
    file.seek(central_directory_offset)

    # Read the central directory and extract file entries
    while file.read(4) == b'PK\x01\x02':
        # Read the file entry data
        file_entry_data = file.read(46)

        # Extract relevant information from the file entry data
        file_name = file_entry_data[28:30]
        file_size = int.from_bytes(file_entry_data[18:22], byteorder='little')
        # ... (Extract other relevant information)

        # Print the extracted information
        print(f"File Name: {file_name}")
        print(f"File Size: {file_size}")
        # ... (Print other extracted information)
```

First we read the header to find where the central directory starts, and `seek()` to it. Then we loop over the directory entries by checking for the signature bytes `PK\x01\x02`, and read the details of each one.

**Discuss:** Why does this loop stop when the four bytes are not the signature?

<details><summary>Speaker notes</summary>

Connect this back to `seek()` at the start of the deck. Without it we would have to read through every byte of the archive to get to the directory.

</details>

## Additional Resources

For more on file I/O in Python:

1. Van Rossum, G., & Drake, F. L. (1995). Python tutorial. Centrum voor Wiskunde en Informatica Amsterdam, The Netherlands, Tech. Rep, 9509.

2. Beazley, D. M. (2009). Python Essential Reference. Addison-Wesley.

3. Lundh, F. (2021). Python Standard Library. File I/O. Retrieved from [File Objects - Python documentation](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)

**After this deck:** return to [Text and File Management](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-textandfile.md), then use what you need in the File I/O lab.

<details><summary>Speaker notes</summary>

These are optional reading for students who want more.

</details>
