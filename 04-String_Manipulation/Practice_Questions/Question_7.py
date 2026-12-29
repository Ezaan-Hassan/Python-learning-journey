# Q. Take input from the user, Store it in a variale 'MyData'. Print it in this format:
# my data = ABCD        OUTPUT: D
#                               C
#                               B
#                               A

MyData = input("Enter any word of your choice: ")
UpperBound = len(MyData)

for index in range(UpperBound - 1, -1, -1):
    char = MyData[index]
    print(char)

