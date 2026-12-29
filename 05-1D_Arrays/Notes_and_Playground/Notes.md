# Python Arrays

An **array** stores multiple values of the same data type under a single identifier.

Python uses a **list** as an array. A list can hold different data types, but in A Levels all values in an array should be of the same data type.

## Index and Bounds

Each value has its own index, starting from `0`.

- **Lower bound:** the lowest index
- **Upper bound:** the highest index

```python
marks = [78, 85, 62, 90, 55]
```

| Index | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Value | 78 | 85 | 62 | 90 | 55 |

Here the lower bound is `0` and the upper bound is `4`, which is `len(marks) - 1`.

## Creating an Array

```python
names = ["Ali", "Sara", "Ahmed"]  # with values
scores = [0] * 10                 # 10 integers, all 0
words = [""] * 5                  # 5 empty strings
```

## Accessing and Changing Values

```python
marks = [78, 85, 62, 90, 55]
print(marks[0])   # 78
marks[2] = 70     # replaces 62 with 70
print(len(marks)) # 5
```

## Traversing an Array

```python
for i in range(len(marks)):
    print(i, marks[i])

for mark in marks:  # use when the index is not needed
    print(mark)
```

## Taking Input

```python
numbers = [0] * 5

for i in range(5):
    numbers[i] = int(input("Enter a number: "))
```

## Total, Average and Maximum

```python
total = 0
highest = marks[0]

for i in range(len(marks)):
    total = total + marks[i]
    if marks[i] > highest:
        highest = marks[i]

print("Total:", total)
print("Average:", total / len(marks))
print("Highest:", highest)
```
