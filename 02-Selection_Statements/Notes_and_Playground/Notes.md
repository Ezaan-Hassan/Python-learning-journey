# Python Selection Statements

Selection statements test a condition, and different instructions are executed depending on the result.

## Logical Conditions

| Condition | Meaning |
|---|---|
| `a == b` | Equal |
| `a != b` | Not equal |
| `a < b` | Less than |
| `a > b` | Greater than |
| `a <= b` | Less than or equal to |
| `a >= b` | Greater than or equal to |

## If Statement

The indented code runs only if the condition is true.

```python
if condition:
    print("xyz")
```

> **Note:** Python relies on indentation to define blocks of code. Many other programming languages use curly brackets `{}` for this.

## Else Statement

`else` runs if the condition is false.

```python
if condition:
    print("xyz")
else:
    print("abc")
```

## Elif Statement

`elif` means "if the previous conditions were not true, then try this condition".

```python
if condition1:
    print("xyz")
elif condition2:
    print("qwr")
else:
    print("abc")
```

## Boolean Operators

| Operator | True when |
|---|---|
| `and` | Both conditions are true |
| `or` | At least one condition is true |
| `not` | The condition is false |

## Example

```python
marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 80:
    print("Grade A")
elif marks >= 50:
    print("Pass")
else:
    print("Fail")
```
