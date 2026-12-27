# Q. Input a sentence. Output Vowels: and the number of a, e, i, o, u in it, ignoring case.
sentence = input("Enter any sentence: ").lower()
limit = len(sentence)
count = 0

for x in range(limit):
    char = sentence[x]
    if char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u':
        count = count + 1
print("Vowels:", count)
#--------------------------------------------------------------------------------------

#Option 2:
sentence = input("Enter any sentence: ").lower()
limit = len(sentence)
count = 0

for x in range(limit):
    if sentence[x] in "aeiou":
        count += 1
print("Vowels:", count)
