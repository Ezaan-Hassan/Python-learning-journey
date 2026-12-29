# Q. Input a word in variable 'MyData'. Input a letter, find out, and output the number of time it appeared in content of 'MyData'.

Word = input("Enter any word of your own choice: ").lower()

Letter = input("Enter the letter: ").lower()

count = 0
for char in Word:
    if char == Letter:
        count += 1

print("Number of time", Letter, "appeared in the word:", count)    
