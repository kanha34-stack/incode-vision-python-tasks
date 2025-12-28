import secrets
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    return password

# User input
length = int(input("Enter password length: "))

if length < 4:
    print("Password length should be at least 4 characters.")
else:
    print("Generated Strong Password:", generate_password(length))
