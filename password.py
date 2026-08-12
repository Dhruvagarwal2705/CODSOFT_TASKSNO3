import random
import string

def generate_password(length):
    characters = f"{string.ascii_letters}{string.digits}{string.punctuation}"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Main Program
length = int(input("Enter password length: "))

password = generate_password(length)

print("\nGenerated Password:")
print(password)