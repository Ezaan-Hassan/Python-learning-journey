# Q. Input a word. Output Palindrome if it reads the same backwards (ignoring case), otherwise Not a palindrome .
word = input("Enter any word: ").lower()
NewWord = ""

for x in word:      # x holds each character directly (not an index), so no len() or range() needed
    NewWord = x + NewWord

if NewWord == word:
    print("Palindrome")
else:
    print("Not a palindrome")
#-------------------------------------------------    