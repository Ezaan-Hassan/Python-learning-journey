# CREATING AN ARRAY
Names = ["Ezaan", "Taqi", "Ahmed", "Taha"]
#           0       1        2        3         (index values)

print(Names[0])     # prints "Ezaan"
print("My name is", Names[0])       # prints "My name is Ezaan"
#---------------------------------------------------------------


# FINDING LENGTH OF ARRAY
TotalLength = len(Names)
print(TotalLength)      # prints 4
#--------------------------------------------------------------


# PRINTING VALUES IN THE ARRAY (All in one line)
print(Names)
#--------------------------------------------------------------


# PRINTING VALUES IN THE ARRAY (One value in one line)
for index in range(len(Names)):
    print(Names[index])

#OR

for x in Names:
    print(x)
#--------------------------------------------------------------


# ADDING A VALUE IN THE ARRAY
# APPEND (adds a values at the end of an array)
Names.append("Bano")
print(Names)   # prints "Bano" along with other values as well
#--------------------------------------------------------------


# ASSIGNING A VALUE ON ANY SPECIFIC INDEX OF ARRAY:
# For eg. we want to assign "Ezaan" on 35th index.
names = []
for i in range(50):     # An empty array of 50 spaces have been created.
    names.append("")    # In order to make an integer based empty array we need to
                        # initialize the array with '0'. eg. name.append(0)
names[35] = "Ezaan"
