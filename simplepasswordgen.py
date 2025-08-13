import random
import string

def generate_password(length):
    # All possible characters: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly choose characters from the set
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Ask user for password length
length = int(input("Enter the desired password length: "))
password = generate_password(length)

print("Generated Password:", password)
