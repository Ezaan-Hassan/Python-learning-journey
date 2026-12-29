# DEFINING AND CALLING A PROCEDURE
def Greet(name):
    print("Hello" + " " + name + "!")

Greet("Ezaan")      # Calling Procedure (prints "Hello Ezaan!")
#-----------------------------------------------------------------

def Add(Num1, Num2):
    answer = Num1 + Num2
    print(answer)

Add(2, 3)       # Prints 5

# DEFINING AND CALLING A FUNCTION (Concept of Return)
def add(a, b):
    return a + b

result = add(2, 3)
print(result + 4)       # The advantage of using function is that we are not getting the
                        # result directly in the terminal, rather we can store it in a variable
                        # and modify it.
                        # prints 9 instead of 5



