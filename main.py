import random
import string


def generate_password(length, use_numbers, use_symbols):
    characters = string.ascii_letters

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


def check_strength(password):
    length_score = len(password) >= 8
    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    score = sum([
        length_score,
        has_uppercase,
        has_lowercase,
        has_digit,
        has_symbol
    ])

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():
    try:
        length = int(input("Enter password length: "))

        if length <= 0:
            print("Password length must be greater than 0.")
            return

        numbers_choice = input("Include numbers? (y/n): ").lower()
        symbols_choice = input("Include symbols? (y/n): ").lower()

        use_numbers = numbers_choice == "y"
        use_symbols = symbols_choice == "y"

        password = generate_password(length, use_numbers, use_symbols)
        strength = check_strength(password)

        print("\nGenerated Password:", password)
        print("Password Strength:", strength)

    except ValueError:
        print("Invalid input. Please enter a valid number.")


main()