STRING MANIPUATION:
Accessing Characters: Each character in a string has an index; python starts indexing from 0.
name = "Ezaan Hassan"
print(name[0])      #prints 'E'
print(name[1])      #prints 'z'

STRING SLICING:
Separate "Hassan"
name = "Ezaan Hassan"
name[0:6]

Notes: Spaces are also counted as characters. The starting index is included, but the ending index is not included.

LENGTH OF A STRING:
Use len() to find the number of characters.

CONVERTING CASE:
print(name.upper())     # prints "EZAAN HASSAN"
print(name.lower())     # prints "ezaan hassan"