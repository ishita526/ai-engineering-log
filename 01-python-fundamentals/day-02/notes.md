# Day 2 – Python Packages, APIs & OOP

**Date:** 1 December 2026
**Topics:** Packages, Libraries, APIs, Classes, Methods, Attributes & Inheritance

---

## 1. Python Modules & Packages

Packages and libraries extend Python's functionality.

### Important Terminology

| Term     | Meaning                              |
| -------- | ------------------------------------ |
| Module   | A single Python file                 |
| Package  | A folder containing multiple modules |
| Function | A reusable block of code             |
| Class    | A blueprint for creating objects     |
| Library  | Reusable collection of code          |

### Importing Modules

```python
# Import entire module
import math
print(math.sqrt(16))

# Import specific functions
from math import sqrt, pi
print(sqrt(16))

# Import with alias
import pandas as pd

# Avoid
from math import *
```

### Common Built-in Modules

| Module     | Purpose                     |
| ---------- | --------------------------- |
| `math`     | Mathematical operations     |
| `random`   | Random numbers and choices  |
| `datetime` | Date and time               |
| `os`       | Operating system operations |
| `json`     | JSON data handling          |

Example:

```python
import random
import datetime
import os
import json

number = random.randint(1, 10)
today = datetime.date.today()
current_dir = os.getcwd()

data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)
```

### Installing External Packages

Use `pip` to install external packages.

```bash
pip install requests
pip install pandas numpy matplotlib

# Specific version
pip install requests==2.28.0
```

**Important:** Activate your virtual environment before installing packages.

### requirements.txt

Used to share project dependencies.

```bash
# Create requirements file
pip freeze > requirements.txt

# Install dependencies
pip install -r requirements.txt
```

**Remember:** Virtual environments prevent dependency conflicts between projects.

---

## 2. Working with APIs

### What is an API?

API stands for **Application Programming Interface**.

It allows different software applications to communicate and exchange data.

**Example:** An application uses a weather API to retrieve current weather information.

### How APIs Work

1. Send a request to an API.
2. API processes the request.
3. Receive a response.
4. Extract and use the required data.

### Making an API Request

First install:

```bash
pip install requests
```

Example using Open-Meteo:

```python
import requests

latitude = 48.85
longitude = 2.35

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

response = requests.get(url)
data = response.json()

temperature = data["current"]["temperature_2m"]

print(f"Temperature: {temperature}°C")
```

### Important Concepts

| Concept          | Meaning                                          |
| ---------------- | ------------------------------------------------ |
| API              | Interface for communication between applications |
| Request          | Message sent to an API                           |
| Response         | Data returned by an API                          |
| JSON             | Common format for exchanging data                |
| `requests.get()` | Sends an HTTP GET request                        |
| `.json()`        | Converts JSON response into Python data          |

### Nested JSON

JSON data often contains nested dictionaries.

```python
data = {
    "current": {
        "temperature": 20.0
    }
}

temperature = data["current"]["temperature"]
```

**AI Engineering Connection:** APIs allow applications to connect with AI models, external databases, weather services and other systems.

---

## 3. Object-Oriented Programming (OOP)

### What is OOP?

OOP is a programming approach that organizes code using objects.

It combines related data and functions into reusable structures.

### What is a Class?

A class is a blueprint for creating objects.

It contains:

- **Attributes:** Data stored by an object.
- **Methods:** Functions belonging to a class.
- **Objects:** Instances created from a class.

### Basic Class Example

```python
class OpenAIClient:

    def __init__(self, name, model):
        self.name = name
        self.model = model

    def generate_response(self, prompt):
        print(f"Generating response for: {prompt}")


client = OpenAIClient("OpenAI", "gpt-model")

client.generate_response("Explain Python")
```

### Important Concepts

| Concept      | Meaning                         |
| ------------ | ------------------------------- |
| `class`      | Defines a class                 |
| `__init__()` | Constructor/initializer         |
| `self`       | Refers to the current instance  |
| Object       | Instance of a class             |
| Attribute    | Variable belonging to an object |
| Method       | Function belonging to a class   |

---

## 4. Methods & Attributes

### Instance Attributes

Attributes unique to each object.

```python
class APIClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.request_count = 0


client1 = APIClient("key1")
client2 = APIClient("key2")
```

Each object has its own attributes.

### Class Attributes

Attributes shared by all instances unless overridden.

```python
class APIClient:
    version = "1.0"
    max_retries = 3

    def __init__(self, api_key):
        self.api_key = api_key
```

### Methods

Methods are functions defined inside a class.

```python
class DataValidator:

    def __init__(self):
        self.errors = []

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append("Invalid email")
            return False
        return True


validator = DataValidator()

validator.validate_email("test@example.com")
```

**Important:** Python automatically passes the current object as `self` when an instance method is called.

### Common Mistake

Avoid using mutable objects like lists as class attributes when each instance needs its own separate data.

```python
# Correct
class TodoList:
    def __init__(self):
        self.items = []
```

---

## 5. Inheritance

### What is Inheritance?

Inheritance allows a child class to reuse attributes and methods from a parent class.

**Example:** A Dog is an Animal.

### Basic Example

```python
class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"


class Dog(Animal):

    def bark(self):
        return f"{self.name} says woof!"


dog = Dog("Buddy")

print(dog.eat())
print(dog.bark())
```

### super()

`super()` allows a child class to call methods from its parent class.

```python
class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed


dog = Dog("Buddy", "Golden Retriever")

print(dog.name)
print(dog.breed)
```

### Method Overriding

A child class can provide its own implementation of a parent method.

```python
class Animal:
    def make_sound(self):
        return "Animal makes a sound"


class Dog(Animal):
    def make_sound(self):
        return "Woof!"


dog = Dog()
print(dog.make_sound())
```

### When to Use Inheritance

Use inheritance when:

- Classes have an IS-A relationship.
- Child classes share common functionality.
- You want to extend existing functionality.

Avoid inheritance when the relationship between classes is forced or unnecessary.

---

## 6. Quick Revision

| Topic              | Key Takeaway                               |
| ------------------ | ------------------------------------------ |
| Module             | Single Python file                         |
| Package            | Collection of modules                      |
| `import`           | Imports modules                            |
| `pip`              | Installs external packages                 |
| `requirements.txt` | Records project dependencies               |
| API                | Enables communication between applications |
| JSON               | Data exchange format                       |
| Class              | Blueprint for objects                      |
| Object             | Instance of a class                        |
| Attribute          | Stores object data                         |
| Method             | Defines object behaviour                   |
| `self`             | Refers to current instance                 |
| `super()`          | Accesses parent class functionality        |
| Inheritance        | Reuses parent class functionality          |

---

## 7. AI Engineering Connection

These concepts are essential for building real AI applications.

- **Packages:** Install libraries like NumPy, Pandas and Requests.
- **APIs:** Connect applications to external AI models.
- **JSON:** Handle API responses and structured data.
- **Classes:** Build reusable AI clients and components.
- **Inheritance:** Create related model classes with shared functionality.

---

**Day 2 Complete:** Packages, APIs, Classes, Methods, Attributes & Inheritance.
