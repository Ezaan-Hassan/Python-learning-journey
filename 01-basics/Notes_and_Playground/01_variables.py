# Output & Variable
Num = 18
print(Num, "Is my favorite number.") 

# DATATYPE CONVERSION:
# float ---> int
DecimalNum = 97.2
WholeNum = int(DecimalNum)
print(WholeNum)

# String based real number can not be converted to int directly.
#StringNum = "18.7"
#WholeNum = int(StringNum)  # This will cause a ValueError

# String based real number ---> float ---> int
StringNum = "54.7"
FloatNum = float(StringNum)
WholeNum = int(FloatNum)
print(WholeNum)

# String based integer number can be converted to float directly.
StringNum = "64"    
FloatNum = float(StringNum)
print(FloatNum)

# int ---> string
# Importance: Concatenation (strings comined together)
Num = 72
StringNum = str(Num)
print(type(StringNum))
print(StringNum)

# CONCATENATION:
Combined = "Hello" + " " + "World"
print(Combined)
#OR
Name_1 = "Ezaan"
Name_2 = "Taqi"
CombinedName = Name_1 + " " + Name_2
print(CombinedName)

# INPUT FROM THE USER
Number = input("Enter Number: ")
print(Number) 
print(type(Number)) # Input function always returns string value
print(type(float(Number))) # Converting to float



