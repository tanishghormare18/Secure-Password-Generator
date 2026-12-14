import secrets
import string
def generate_password(length,use_uppercase,use_lowercase,use_numbers,use_symbols):
    characters =""
    if use_uppercase:
        characters += string.ascii_uppercase

    if use_lowercase:
        characters += string.ascii_lowercase

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += "~!@#$%^&*()_+-="

    if not characters:
        return None

    password = ""
    for i in range(length):
        password += secrets.choice(characters)
    return password 

password = generate_password(15,True,True,True,True)
print("Generated Password:",password)
