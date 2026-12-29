# Python Functions and Procedures

A **subroutine** is a named block of code that performs a specific task. It is written once and can be called many times.

- **Procedure:** performs a task but does not return a value.
- **Function:** performs a task and **returns** a value.

Both are defined using the `def` keyword.

## Procedure

```python
def greet():
    print("Hello")

greet()  # calling the procedure
```

A subroutine must be defined before it is called.

## Parameters and Arguments

A **parameter** is the variable in the definition. An **argument** is the actual value passed in the call.

```python
def greet(name):      # name is the parameter
    print("Hello", name)

greet("Ezaan")        # "Ezaan" is the argument
```

## Function

A function uses `return` to send a value back to the place where it was called.

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # 8
```

> **Note:** `return` ends the function immediately. Any code after it in the same block does not run.

## Difference Between Them

| Procedure | Function |
|---|---|
| Does not return a value | Returns a value |
| Called as a statement: `greet()` | Used in an expression: `x = add(5, 3)` |

In Python, a procedure technically returns `None`.

## Local and Global Variables

- **Local variable:** declared inside a subroutine and can only be used there.
- **Global variable:** declared outside all subroutines and can be read anywhere.

```python
count = 0  # global

def increase():
    global count  # needed to change a global variable
    step = 1      # local
    count = count + step

increase()
print(count)  # 1
```

## Passing Parameters

A Level pseudocode uses two methods:

- **By value (`BYVAL`):** a copy is passed, so the original does not change.
- **By reference (`BYREF`):** the original variable can be changed.

Python does not have these keywords. Changing the contents of a list inside a subroutine affects the original, but assigning a new value to a parameter does not.

```python
def change(numbers, x):
    numbers[0] = 100  # changes the original list
    x = 100           # does not change the original variable

values = [1, 2, 3]
n = 5
change(values, n)

print(values)  # [100, 2, 3]
print(n)       # 5
```

## Example

```python
def is_even(number):
    return number % 2 == 0

def show_result(number):
    if is_even(number):
        print(number, "is even")
    else:
        print(number, "is odd")

show_result(int(input("Enter a number: ")))
```

## Why Use Them?

- Avoid repeating code.
- Break a large problem into smaller parts.
- Make programs easier to read, test and debug.
