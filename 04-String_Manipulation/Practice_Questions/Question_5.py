# Q. Input a sentence whose words are separated by single spaces. Output Words: and the number of words, by counting spaces in a loop
count = 1
sentence = input("Enter your sentence: ")

if sentence == "":
    print("Words: 0")
else:
    for char in sentence:
        if char == " ":
            count += 1
    print("Words:", count)
