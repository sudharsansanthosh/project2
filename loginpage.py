import re
import getpass

# Take input
username = input("Enter Username: ")
password = getpass.getpass("Enter Password: ")

# Validate username (only alphabets)
if not username.isalpha():
    print(" Username should contain only alphabets")
    exit()


if len(password) < 8:
    print(" Password must be at least 8 characters")
    exit()


print("Username and Password are valid and correct")
