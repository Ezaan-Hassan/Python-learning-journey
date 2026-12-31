# A-level Pastpaper question

# Q. A program stores the following ten integersin a 1D array with the identifier arrayData.
# 10    5   6   7   1   12  13  15  21  8

# a) Write a program code for a new program to:
#   1. declare the global 1D array, arrayData, with ten elements
#   2. initialise arrayData in the main program using the data values shown.

# DECLARE arrayData : ARRAY[0:9] OF INTEGER
arrayData = [10, 5, 6, 7, 1, 12, 13, 15, 21, 8]

# b) (i) A function, linearSearch(), takes an integer as parameter and performs a linear search on arrayData to find the parameter value. It returns True if it was found and False if it was not found.

# Write a program code for the function linearSearch().

def linearSearch(num):
    
    for element in arrayData:
        if element == num:
            return True

    return False

# (ii) Edit the main program to:
# allow the user to input an integer value
# pass the value to linearSearch() as the parameter
# output an appropriate message to tell the user whether the search value was found

value = int(input("Enter the value you want to search: "))
result = linearSearch(value)

if result == True:
    print("Your value has been found!")
else:
    print("Your value has not been found!")

