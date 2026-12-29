# Q. Write a function IsPrime(N) that returns True if N is prime. The main program inputs N and outputs Prime or Not prime .
def IsPrime(N):
    if N < 2:
        return False
    for d in range(2, N):
        if N % d == 0:
            return False
    return True

number = int(input())
if IsPrime(number):
    print("Prime")
else:
    print("Not prime")


