# Q. Write a function GetMark() that inputs a mark, re-asks with Invalid until it is 0–100, and returns it. The main program calls it twice and outputs Total: and the sum.
def GetMark():
    mark = int(input("Enter your marks: "))
    while mark < 0 or mark > 100:
        print("Invalid")
        mark = int(input("Enter your marks again: "))
    return mark

mark1 = GetMark()
mark2 = GetMark()

Total = mark1 + mark2
print("Total:", Total)
               