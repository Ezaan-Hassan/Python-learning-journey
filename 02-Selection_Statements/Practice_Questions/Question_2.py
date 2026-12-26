# Q. Ask password and email from the user and if they are correct then print successful login and even if one is wrong then print incorrect information.
# email: 123@ezaan.com
# password: 12ab

email = input("Enter your email: ")
password = input("Enter your password: ")

if email == "123@ezaan.com" and password == "12ab":
    print("Logged in successfully")
else:
    print("Incorrect information")
