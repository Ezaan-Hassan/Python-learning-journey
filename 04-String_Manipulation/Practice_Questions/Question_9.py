# Q. Input a word in variable 'MyData'. Input a letter, if it is found in MyData the output appropriate message and vice versa.
MyData = input("Enter any word of your own choice: ").lower()
Letter = input("Enter the letter you want to search: ").lower()

Found = False
index = -1
for char in MyData:
    index += 1
    if char == Letter:
        Found = True
        break
        
if Found == True:        
    print("Your letter has been found at index:", index)
else:
    print("Letter not found!")

    