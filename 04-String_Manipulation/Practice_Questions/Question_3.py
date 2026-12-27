# Q. Input a string and output it reversed, building the result one character at a time in a loop.
string = input("Enter your word: ")
limit = len(string)
NewString = ""

for x in range(limit - 1, -1, -1):
    char = string[x]
    NewString = NewString + char

print("Reversed:", NewString)

#OR
word = input("Enter any word: ")
NewWord = ""

for x in word:      # x holds each character directly (not an index), so no len() or range() needed
    NewWord = x + NewWord
print(NewWord)