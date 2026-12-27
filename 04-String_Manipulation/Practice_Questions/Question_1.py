# Q. Separate the first and last name after taking the full name as input.
name = input("Enter your full name: ")
UpperBound = len(name)

for x in range(UpperBound):
    if name[x] == " ":
        break

FirstName = name[0:x]
LastName = name[x + 1:UpperBound]
print(FirstName)
print(LastName)
#-----------------------------------------------