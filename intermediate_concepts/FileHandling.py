'''
Always open files using a with block
Common file modes:
'r' — Read (default; raises FileNotFoundError if missing)

'w' — Write (creates file or overwrites existing content)

'a' — Append (adds to the end without deleting existing content)

'x' — Exclusive create (fails if file already exists)
'''
# Writing to a file
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Line 1: Learning Python\n")
    f.write("Line 2: File handling\n")

# Appending to a file
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("Line 3: Appended line\n")

# Reading line by line (memory-efficient for large files)
with open("notes.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())  # .strip() removes the trailing '\n'

'''
For small files, f.read() reads the entire file into one string, and f.readlines() returns a list of lines
'''


#JSON
'''
JSON (JavaScript Object Notation) is the standard format for APIs and config files. It maps almost 1-to-1 with Python dictionaries and lists.
json.dump() / json.load() — Write to / read from a file.

json.dumps() / json.loads() — Convert to / from a JSON string (the s stands for string).
'''
import json

user = {
    "name":"manii",
    "skills":["Python","Java","MERN","AI"],
    "age":19,
    "active":True
}

#Writing into the JSON file
with open("user.json","w",encoding="utf-8") as f:
    json.dump(user,f,indent=4)  # indent=4 makes it human-readable

# Read JSON file back into a Python dictionary
with open("user.json","r",encoding="utf-8") as f:
    data_loader = json.load(f)

print(data_loader["skills"])

#CSV
'''
CSV (Comma-Separated Values) is used for tabular data like spreadsheets. Always pass newline=""
when opening CSV files so Python's csv module handles line endings properly across Windows, macOS, and Linux.

DictWriter and DictReader are usually cleaner than basic writer/reader because
they let you access columns by header name instead of index numbers:
'''
import csv

rows = [
    {"name": "Alice", "score": 92},
    {"name": "Bob", "score": 85},
]

# Writing a CSV with headers
with open("scores.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(rows)

# Reading a CSV as dictionaries
with open("scores.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Note: CSV values are always read as strings
        print(f"{row['name']} scored {int(row['score'])}")


tasks = ["Study Python", "Exercise", "Read"]
# Step 1: Write each task on its own line
with open("tasks.txt", "w", encoding="utf-8") as f:
    for task in tasks:
        f.write(f"{task}\n")

# Step 2: Read back and print with 1-based line numbers
with open("tasks.txt", "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number}. {line.strip()}")
#line.strip(): Removes the trailing \n newline character so print() doesn't add double blank lines.