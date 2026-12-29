# Q. Write a Python program that stores the string "G$O$$OGL$E" in a variable. Remove all instances of the $ character from the string and print the cleaned result ("GOOGLE").

OldData = "G$O$$OGL$E"
NewData = ""

for char in OldData:
    if char != '$':
        NewData = NewData + char

print(NewData)        