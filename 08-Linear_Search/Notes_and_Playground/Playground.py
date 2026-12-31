Array = ["Ezaan", "Ahmed", "Taqi", "Bano", "Pappan"]        # Array for searching

# LINEAR SEARCH IN MAIN PROGRAM:
Target = input("Enter the name you want to search: ")

Found = False
Count = 0
UpperBound = len(Array)

while Found == False and Count < UpperBound:
    if Array[Count] == Target:
        Found = True
    else:
        Count += 1

if Found == True:
    print("Name found at:", Count)
else:
    print("Name not found!")
#-----------------------------------------------


# LINEAR SEARCH AS A FUNCTION
def LinearSearch(Name):
    for index in range(len(Array)):
        if Array[index] == Name:
            return index        # returns the index where the name was found

    return -1       # returns -1 if name was not found

Find = input("Enter the name you want to search: ")
Status = LinearSearch(Find)
print(Status)
