# BINARY SEARCH
array = [1, 5, 6, 7, 8, 10, 12, 13, 15, 21]

def binarySearch(num):
    lowerBound = 0
    upperBound = len(array) - 1
    valueFound = False
    notInList = False

    while valueFound == False and notInList == False:
        midpoint = int((lowerBound + upperBound)/2)

        if array[midpoint] == num:
            valueFound = True
            return True
        elif array[midpoint] < num:
            lowerBound = midpoint + 1
        else:
            upperBound = midpoint -1
            

        if lowerBound > upperBound:
            notInList = True
            return False
# end of function

value = int(input("Enter the value you want to search: "))
result = binarySearch(value)

if result == True:
    print("Your value has been found!")
else:
    print("Your value has not been found!")



    