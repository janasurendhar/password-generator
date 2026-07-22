import random

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"

while True:

    length = int(input("Enter password length: "))

    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)

    choice = input("Generate another? (yes/no): ")

    if choice.lower() != "yes":
        break