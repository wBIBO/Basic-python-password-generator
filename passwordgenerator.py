import random
import string
while True:
    def generate_password(strength):
        if strength == "strong":
            chars = string.ascii_letters + string.digits + string.punctuation
            password = "".join(random.choice(chars) for _ in range(8))
        if strength == "medium":
            chars = string.ascii_letters + string.digits
            password = "".join(random.choice(chars) for _ in range(6))
        if strength == "weak":
            chars = string.digits
            password = "".join(random.choice(chars) for _ in range(4))
        return password

    choice = input("Do you want a strong, medium or weak password?")
    password = generate_password(choice)
    print("Generated password:", password)

    if input("Do you want to generate another password? (yes/no)").strip().lower() != "yes":
        break