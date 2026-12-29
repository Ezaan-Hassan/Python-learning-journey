# Q. Take input from the user, Store it in a variale 'MyData'. Print it in this format:
# my data = ABCD        OUTPUT: A
#                               AB
#                               ABC
#                               ABCD

MyData = input("Enter any word of your choice: ")

word = ""

for char in MyData:
    word = word + char
    print(word)    