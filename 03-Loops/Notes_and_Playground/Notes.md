# Python Loops

A loop repeats a set of instructions. Python has two types:

1. **Count-controlled loop** (`for` loop): used when you know how many times to repeat.
2. **Condition-controlled loop** (`while` loop): repeats as long as a condition is true.

## For Loop

```python
for x in range(10):  # runs 10 times (0 to 9)
    print(x)
```

> **Note:** Indentation is very important. The instructions to be executed inside the loop must be indented.

## Controlling the Index Range

```python
for i in range(start, stop, step):
    print(i)
```

| Part | Meaning | Default |
|---|---|---|
| `start` | Where the index begins | `0` |
| `stop` | Where the index stops (this value is **not** included) | Required |
| `step` | How much the index changes after each iteration | `1` |

```python
for i in range(2, 11, 2):
    print(i)  # 2, 4, 6, 8, 10

for i in range(5, 0, -1):
    print(i)  # 5, 4, 3, 2, 1
```

## While Loop

```python
while condition:
    print("hello")
```

Something inside the loop should eventually make the condition false, otherwise the loop runs forever.

```python
count = 1

while count <= 5:
    print("hello")
    count = count + 1
```

## Flag-Controlled Looping

A **flag** (also called a sentinel value) is a special value that stops the loop.

**Task:** Keep asking the user for numbers, find their sum, and stop when `0` is entered.

```python
total = 0
num = int(input("Enter a number (0 to stop): "))

while num != 0:
    total = total + num
    num = int(input("Enter a number (0 to stop): "))

print("Sum =", total)
```
