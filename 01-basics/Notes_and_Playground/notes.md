# Python Basics

Beginner notes on the core building blocks of Python.

## Contents

- [Key Features](#key-features)
- [Print Statement](#print-statement)
- [Variables](#variables)
- [Comments](#comments)
- [Data Types](#data-types)
- [String Concatenation](#string-concatenation)
- [Mathematical Operators](#mathematical-operators)
- [User Input](#user-input)

## Key Features

1. Python is **case sensitive**.
2. You do not need to declare data types.
3. There is no `CASE OF` statement. Python 3.10 and later has `match` / `case`, and `if` / `elif` / `else` works in every version.
4. **Indentation matters**. It defines which lines belong to a block of code.

```python
if 5 > 2:
    print("Five is greater than two")  # indented, so it is inside the if
```

## Print Statement

`print()` outputs text or the value stored in a variable.

```python
print("Enter text here") # Outputs text

x = 10
print(x) # Outputs the value of variable x

num = 25
print(num, "is largest")  # 25 is largest
```
Note: When you separate items with commas in print(), Python automatically adds a single space between them.


## Variables

Python has no command for declaring variables. A variable is created when you first assign a value to it.

```python
age = 17
name = "Ali"
```

### Naming rules

- Use a meaningful name.
- Start with a letter or an underscore (`_`).
- Do not start with a number.
- Use only letters, numbers and underscores (`A-Z`, `a-z`, `0-9`, `_`).
- Do not use reserved keywords such as `if`, `for` or `class`.
- Names are case sensitive: `age`, `Age` and `AGE` are three different variables.

| Valid | Invalid | Reason |
|---|---|---|
| `total_marks` | `total marks` | Contains a space |
| `_count` | `2count` | Starts with a number |
| `price1` | `price-1` | Contains a hyphen |

## Comments

Comments explain your code. Python ignores them when the program runs.

```python
# This is a comment
print("Hello")  # A comment can also follow code
```

## Data Types

| Type | Stores | Example |
|---|---|---|
| `int` | Whole numbers | `42` |
| `float` | Decimal numbers | `3.14` |
| `str` | Text or characters | `"Hello"` |
| `bool` | True or False | `True` |

Use `type()` to check the data type of a value:

```python
print(type(3.14))  # <class 'float'>
```

## String Concatenation

A **string** is any text inside quotation marks (`"..."` or `'...'`). **Concatenation** means joining strings together.

```python
first = "Hello"
second = "World"
print(first + " " + second)  # Hello World
```

You can only join strings to strings, so convert numbers first:

```python
age = 17
print("I am " + str(age))  # I am 17
print(f"I am {age}")       # f-string, no conversion needed
```

## Mathematical Operators

| Operator | Name | Example | Result |
|:---:|---|---|---|
| `+` | Addition | `7 + 2` | `9` |
| `-` | Subtraction | `7 - 2` | `5` |
| `*` | Multiplication | `7 * 2` | `14` |
| `/` | Division | `7 / 2` | `3.5` |
| `//` | Floor division | `7 // 2` | `3` |
| `%` | Modulus (remainder) | `7 % 2` | `1` |
| `**` | Exponent (power) | `7 ** 2` | `49` |

## User Input

`input()` **always returns a string**. To work with numbers, convert the value using `int()` or `float()`.

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in metres: "))

print(name, "will be", age + 1, "next year")
```
