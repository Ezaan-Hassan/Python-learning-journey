# STRING MANIPULATION:
name = "Ezaan Hassan"
print(name[0])      #prints 'E'
print(name[1])      #prints 'z'
#---------------------------------------------

# STRING SLICING:
print(name[0:5])        # prints "Ezaan"
print(name[6:12])       # prints "Hassan"
print(name[4:7])        # prints "n H"
#---------------------------------------------

# LENGTH OF A STRING:
temp = len(name)        
print(temp)             # prints 12
#OR
print(len(name))
#---------------------------------------------

# CONVERTING CASE:
print(name.upper())     # prints "EZAAN HASSAN"
print(name.lower())     # prints "ezaan hassan"
#----------------------------------------------

Input = "yes"
if Input.upper() == "YES":              # these type of functions are used in order to ignore
    print("Program continuing...")      # capitalization differences in user input
else:                                   # prints "Program continuing..."
    print("program stopping...")
#---------------------------------------------
