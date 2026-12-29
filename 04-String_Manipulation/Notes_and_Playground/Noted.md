# Python String Manipulation

## Accessing Characters

Each character in a string has an **index**. Python starts indexing from `0`.

```python
name = "Ezaan Hassan"
print(name[0])   # E
print(name[1])   # z
print(name[-1])  # n (last character)
```

| Character | E | z | a | a | n | (space) | H | a | s | s | a | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |

## String Slicing

Slicing extracts part of a string using `string[start:stop]`.

```python
name = "Ezaan Hassan"
print(name[0:5])  # Ezaan
print(name[6:12]) # Hassan
print(name[:5])   # Ezaan (starts from the beginning)
print(name[6:])   # Hassan (goes to the end)
```

> **Note:** Spaces are counted as characters. The start index is included, but the stop index is **not** included.

## Length of a String

Use `len()` to find the number of characters.

```python
name = "Ezaan Hassan"
print(len(name))  # 12
```

## Converting Case

```python
name = "Ezaan Hassan"
print(name.upper())  # EZAAN HASSAN
print(name.lower())  # ezaan hassan
```

These methods return a new string. The original `name` does not change.
