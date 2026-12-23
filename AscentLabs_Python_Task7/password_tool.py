import string
import secrets


def check_password(password):
    score = 0

    # Give points for length.
    if len(password) >= 8:
        score += 20
    if len(password) >= 12:
        score += 20

    # Give points for using different character types.
    if any(char.islower() for char in password):
        score += 15
    if any(char.isupper() for char in password):
        score += 15
    if any(char.isdigit() for char in password):
        score += 15
    if any(not char.isalnum() for char in password):
        score += 15

    if score < 40:
        strength = "Weak"
    elif score < 70:
        strength = "Moderate"
    else:
        strength = "Strong"

    return score, strength


def get_character_sets(exclude_confusing):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    if exclude_confusing:
        lowercase = lowercase.replace("l", "")
        uppercase = uppercase.replace("O", "")
        digits = digits.replace("0", "").replace("1", "")

    return {
        "lowercase": lowercase,
        "uppercase": uppercase,
        "digits": digits,
        "symbols": symbols
    }


def generate_password(length, selected_types, exclude_confusing):
    character_sets = get_character_sets(exclude_confusing)
    password_chars = []
    all_characters = ""

    # Add one character from every selected type first.
    for character_type in selected_types:
        characters = character_sets[character_type]
        password_chars.append(secrets.choice(characters))
        all_characters += characters

    # Fill the rest of the password using the selected types.
    while len(password_chars) < length:
        password_chars.append(secrets.choice(all_characters))

    # Shuffle so required types are not always at the beginning.
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def check_password_menu():
    password = input("Enter a password to check: ")
    if password == "":
        print("Password cannot be empty.")
        return

    score, strength = check_password(password)
    print("\nPassword strength:", strength)
    print(f"Strength score: {score}/100")


def generate_password_menu():
    print("\nChoose the character types for your password.")

    options = {
        "lowercase": ask_yes_no("Include lowercase letters? (y/n): "),
        "uppercase": ask_yes_no("Include uppercase letters? (y/n): "),
        "digits": ask_yes_no("Include numbers? (y/n): "),
        "symbols": ask_yes_no("Include symbols? (y/n): ")
    }

    selected_types = [
        character_type
        for character_type, selected in options.items()
        if selected
    ]

    if not selected_types:
        print("Please choose at least one character type.")
        return

    while True:
        try:
            length = int(input("Enter password length (4 to 128): "))
            if length < 4 or length > 128:
                print("Please enter a length from 4 to 128.")
            elif length < len(selected_types):
                print("Length must be at least the number of selected character types.")
            else:
                break
        except ValueError:
            print("Please enter a whole number.")

    exclude_confusing = ask_yes_no(
        "Exclude confusing characters (0/O and l/1)? (y/n): "
    )

    password = generate_password(length, selected_types, exclude_confusing)
    print("\nGenerated password:", password)
    print("Keep this password private.")


print("Password Strength Checker & Generator")

while True:
    print("\n1. Check password strength")
    print("2. Generate a password")
    print("3. Exit")

    choice = input("Choose an option: ").strip()
    if choice == "1":
        check_password_menu()
    elif choice == "2":
        generate_password_menu()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Please choose 1, 2 or 3.")

