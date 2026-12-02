# JSON and Data Persistence

## 1. What is JSON?

JSON = JavaScript Object Notation.

A lightweight, text-based format used to store and exchange structured data. It is language-independent.

## 2. JSON Data Types

- String → `"Alice"`
- Number → `25`, `3.14`
- Boolean → `true`, `false`
- Null → `null`
- Array → `[1, 2, 3]`
- Object → `{"name": "Alice"}`

Python equivalents: `str`, `int`/`float`, `True`/`False`, `None`, `list`, `dict`.

## 3. Python JSON Module

```python
import json
```

Built into Python; no pip installation required.

## 4. Four Important Functions

| Function       | Purpose                     |
| -------------- | --------------------------- |
| `json.dump()`  | Python object → JSON file   |
| `json.load()`  | JSON file → Python object   |
| `json.dumps()` | Python object → JSON string |
| `json.loads()` | JSON string → Python object |

## 5. Serialization and Deserialization

- Serialization: converting Python data into JSON.
- Deserialization: converting JSON into Python data.

## 6. Writing JSON

```python
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)
```

- `"w"` = write mode; overwrites existing contents.
- `indent=4` = readable formatting.
- `with` automatically closes the file.

## 7. Reading JSON

```python
with open("data.json", "r") as file:
    data = json.load(file)
```

- `"r"` = read mode.
- `json.load()` returns the corresponding Python object.

## 8. Error Handling

```python
try:
    with open("data.json", "r") as file:
        data = json.load(file)
except FileNotFoundError:
    data = None
```

Handles the case where the JSON file does not exist.

Malformed JSON can raise `json.JSONDecodeError`.

## 9. File Modes

- `"r"` = read
- `"w"` = write / overwrite
- `"a"` = append
- `"x"` = create only if the file doesn't exist

## 10. Data Persistence

Data persistence means storing information so it remains available after a program terminates.

## 11. StudyTrack Implementation

```python
def save_current_data():
    data = {
        "subjects": sub,
        "tasks": tasks
    }
    save_data(data)
```

Loading:

```python
saved_data = load_data()

if saved_data is not None:
    sub[:] = saved_data.get("subjects", [])
    tasks.update(saved_data.get("tasks", {}))
```

- `dict.get(key, default)` retrieves a value or a fallback.
- `list[:] = ...` updates the existing list without replacing its identity.
- `dict.update()` adds entries from another dictionary.

## 12. Key Takeaway

JSON lets Python applications save structured data to a file and restore it later. This is how StudyTrack retains subjects, tasks and task statuses across program runs.
