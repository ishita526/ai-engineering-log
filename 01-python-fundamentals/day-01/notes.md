# Day 1 – Python Data Structures

**Date:** 30th November 2026
**Topic:** Lists, Dictionaries, Tuples & Sets
**Learning Track:** Python for AI - Dave Ebbleaar

---

## 1. Introduction to Python Data Structures

Python provides built-in data structures to store and organize collections of data.

| Data Structure | Real-world Analogy         | Main Purpose                     |
| -------------- | -------------------------- | -------------------------------- |
| List           | Shopping list              | Ordered, changeable collection   |
| Dictionary     | Phone book                 | Key-value pair storage           |
| Tuple          | Coordinates                | Ordered, unchangeable collection |
| Set            | Unique collection of items | Stores unique values             |

### Quick Comparison

| Feature    | List | Dictionary            | Tuple | Set                 |
| ---------- | ---- | --------------------- | ----- | ------------------- |
| Syntax     | `[]` | `{key: value}`        | `()`  | `{}`                |
| Ordered    | Yes  | Yes (insertion order) | Yes   | No guaranteed order |
| Mutable    | Yes  | Yes                   | No    | Yes                 |
| Duplicates | Yes  | Keys: No              | Yes   | No                  |
| Indexing   | Yes  | By key                | Yes   | No                  |

---

# 2. Lists

## What are Lists?

Lists are one of Python's most versatile data structures. They store multiple items in a specific order.

**Real-world examples:**

- Shopping lists
- To-do lists
- Playlists
- Student names

## Creating Lists

```python
# Empty list
my_list = []

# List with items
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]

# Mixed data types
mixed = ["hello", 42, True, 3.14]
```

Lists use square brackets `[]`, and elements are separated by commas.

## Accessing Elements

Python uses zero-based indexing.

```python
fruits = ["apple", "banana", "orange"]

print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[-1])  # orange
print(fruits[-2])  # banana
```

### List Slicing

Slicing extracts a portion of a list.

Syntax: `list[start:end]`

```python
print(fruits[0:2])  # ['apple', 'banana']
print(fruits[1:])   # ['banana', 'orange']
print(fruits[:2])   # ['apple', 'banana']
```

Note: The ending index is excluded.

## Modifying Lists

Lists are mutable, meaning their elements can be changed.

```python
fruits = ["apple", "banana", "orange"]

fruits[0] = "mango"

fruits.append("grape")
fruits.insert(1, "kiwi")

fruits.remove("banana")
last = fruits.pop()
del fruits[0]

print(fruits)
```

### Important List Methods

| Method         | Purpose                                 |
| -------------- | --------------------------------------- |
| `append(x)`    | Adds an element at the end              |
| `insert(i, x)` | Inserts an element at a position        |
| `remove(x)`    | Removes an element by value             |
| `pop()`        | Removes and returns the last element    |
| `pop(i)`       | Removes and returns an element by index |
| `clear()`      | Removes all elements                    |
| `sort()`       | Sorts the list in place                 |
| `reverse()`    | Reverses the list                       |
| `copy()`       | Creates a shallow copy                  |
| `count(x)`     | Counts occurrences                      |
| `index(x)`     | Returns the first matching index        |

### Useful List Operations

```python
numbers = [3, 1, 4, 1, 5, 9]

print(len(numbers))
print(numbers.count(1))
print(numbers.index(4))

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

new_list = numbers.copy()
```

## Checking List Membership

```python
fruits = ["apple", "banana", "orange"]

if "apple" in fruits:
    print("Found apple!")

if fruits:
    print("List has items")
else:
    print("List is empty")
```

**Important:** An empty list evaluates to `False`, while a non-empty list evaluates to `True`.

---

# 3. Dictionaries

## What are Dictionaries?

Dictionaries store data in **key-value pairs**.

Think of a phone book:

- Name = Key
- Phone number = Value

**Real-world examples:**

- User profiles
- Student records
- Product information
- Configuration settings

## Creating Dictionaries

```python
my_dict = {}

person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

scores = dict(math=95, english=87, science=92)
```

Dictionaries use curly braces `{}` and colons `:` to separate keys and values.

**Important:** Dictionary keys must be unique and hashable. Values can be duplicated.

## Accessing Values

```python
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(person["name"])
print(person["age"])
```

### Using get()

`get()` safely retrieves a value without raising a KeyError when the key is missing.

```python
print(person.get("job"))
print(person.get("job", "Unknown"))
```

## Adding and Updating Values

```python
person["email"] = "alice@email.com"
person["age"] = 31
```

## Removing Elements

```python
del person["email"]

age = person.pop("age")

person.clear()
```

## Important Dictionary Methods

| Method     | Purpose                             |
| ---------- | ----------------------------------- |
| `keys()`   | Returns all keys                    |
| `values()` | Returns all values                  |
| `items()`  | Returns key-value pairs             |
| `get(key)` | Safely retrieves a value            |
| `update()` | Adds or updates multiple entries    |
| `pop(key)` | Removes a key and returns its value |
| `clear()`  | Removes all entries                 |

Example:

```python
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(person.keys())
print(person.values())
print(person.items())

if "name" in person:
    print("Name found!")

person.update({
    "age": 31,
    "job": "Engineer"
})
```

## Nested Dictionaries

A dictionary can contain other dictionaries.

```python
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

print(students["alice"]["grade"])
```

**AI Engineering Connection:** Dictionaries are frequently used to represent structured data, JSON objects, API responses, and configuration parameters.

---

# 4. Tuples

## What are Tuples?

Tuples are ordered collections that cannot be modified after creation.

They are **immutable**.

Use tuples when data should remain unchanged.

**Real-world examples:**

- Coordinates `(x, y)`
- RGB colors `(255, 0, 0)`
- Fixed configuration values
- Function return values

## Creating Tuples

```python
empty = ()

point = (3, 5)
colors = ("red", "green", "blue")

single = (42,)

not_tuple = (42)

coordinates = 10, 20
```

**Important:** A single-element tuple requires a trailing comma.

`(42,)` is a tuple, whereas `(42)` is an integer.

## Accessing Elements

```python
point = (3, 5)
colors = ("red", "green", "blue")

print(point[0])
print(colors[-1])
print(colors[0:2])
```

## Tuple Unpacking

Tuple unpacking assigns tuple elements to separate variables.

```python
point = (3, 5)

x, y = point

print(x)
print(y)
```

### Multiple Assignment

```python
a, b, c = 1, 2, 3
```

### Swapping Variables

```python
x = 10
y = 20

x, y = y, x

print(x)
print(y)
```

**Remember:** Tuples are immutable, but they can contain mutable objects. Those contained objects may still be modified.

---

# 5. Sets

## What are Sets?

Sets are collections that store only unique values.

They automatically eliminate duplicate elements.

**Real-world examples:**

- Unique student IDs
- Guest lists
- Unique categories
- Removing duplicate records

## Creating Sets

```python
empty_set = set()

numbers = {1, 2, 3, 4, 5}

fruits = set(["apple", "banana", "orange"])

scores = [85, 90, 85, 92, 90]

unique_scores = set(scores)

print(unique_scores)
```

**Important:** Use `set()` to create an empty set. `{}` creates an empty dictionary.

## Basic Set Operations

```python
colors = {"red", "blue"}

colors.add("green")

colors.remove("blue")

colors.discard("yellow")

print(colors)
```

Difference between `remove()` and `discard()`:

- `remove()` raises a KeyError if the element doesn't exist.
- `discard()` does not raise an error if the element doesn't exist.

## Set Operations

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Union
print(A | B)

# Intersection
print(A & B)

# Difference
print(A - B)

# Symmetric difference
print(A ^ B)
```

| Operation            | Symbol | Meaning                              |
| -------------------- | ------ | ------------------------------------ |
| Union                | `\|`   | Combines both sets                   |
| Intersection         | `&`    | Finds common elements                |
| Difference           | `-`    | Finds elements in the first set only |
| Symmetric Difference | `^`    | Finds elements that are not common   |

## Common Uses

### Removing Duplicates

```python
names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]

unique_names = list(set(names))

print(unique_names)
```

Note: Converting a set back to a list does not preserve the original ordering.

### Fast Membership Testing

```python
allowed_users = {"alice", "bob", "charlie"}

if "alice" in allowed_users:
    print("Access granted")
```

---

# 6. When to Use Which Data Structure?

| Situation               | Best Choice | Reason                           |
| ----------------------- | ----------- | -------------------------------- |
| Store a list of tasks   | List        | Ordered and mutable              |
| Store user information  | Dictionary  | Key-value structure              |
| Store fixed coordinates | Tuple       | Immutable                        |
| Store unique usernames  | Set         | Automatically removes duplicates |
| Store API response data | Dictionary  | Structured key-value data        |
| Store multiple subjects | List        | Easy to add and remove           |
| Find common elements    | Set         | Built-in intersection            |

---

# 7. Connection to AI Engineering

These four data structures are fundamental to Python development and AI/ML workflows.

| Data Structure | AI Engineering Application                         |
| -------------- | -------------------------------------------------- |
| Lists          | Storing datasets, predictions, batches             |
| Dictionaries   | JSON, API responses, model configurations          |
| Tuples         | Fixed dimensions, coordinates, immutable records   |
| Sets           | Removing duplicate data, unique labels, vocabulary |

Examples:

```python
predictions = [0.91, 0.82, 0.76]

model_config = {
    "learning_rate": 0.001,
    "epochs": 50,
    "batch_size": 32
}

image_size = (224, 224)

labels = {"cat", "dog", "bird"}
```

---

# 8. Key Takeaways

- Lists are ordered and mutable.
- Dictionaries store key-value pairs.
- Tuples are ordered and immutable.
- Sets store unique elements.
- Python uses zero-based indexing.
- Negative indexing accesses elements from the end.
- Slicing extracts portions of sequences.
- `append()` adds an element to a list.
- `get()` safely retrieves dictionary values.
- Tuple unpacking assigns multiple variables at once.
- Sets are useful for removing duplicates and performing mathematical set operations.

---

# 9. Mini Project – StudyTrack CLI

\<badge>Phase 1 · Project 1\</badge>

## Project Overview

**StudyTrack** is a command-line study tracker built using Python.

The objective is to create a simple application that helps students manage their subjects and study tasks directly through the terminal.

This project applies Python fundamentals to a practical problem while developing modular programming skills.

### Technologies

- Python
- VS Code
- Git and GitHub

### Concepts Practiced

- Lists
- Dictionaries
- Functions
- Loops
- Conditional statements
- Modules and imports
- User input and output

## Project Structure

```text
StudyTrack/
│
├── main.py
├── subjects.py
├── tasks.py
├── README.md
└── .gitignore
```

### File Responsibilities

| File          | Responsibility                     |
| ------------- | ---------------------------------- |
| `main.py`     | Main program and CLI menu          |
| `subjects.py` | Subject-related functions and data |
| `tasks.py`    | Task-related functions and data    |
| `README.md`   | Project documentation              |
| `.gitignore`  | Files Git should ignore            |

## Features

### Currently Implemented

- Welcome message.
- Command-line menu.
- Add a subject.
- View all subjects.
- Add a task.
- View all tasks.
- Menu loop and exit functionality.
- Separate modules for subjects and tasks.

---

**Day 1 Status:** Python Data Structures – Lists, Dictionaries, Tuples & Sets

**Mini Project:** StudyTrack CLI – Project 1
