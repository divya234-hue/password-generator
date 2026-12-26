"""Random Password Generator - a beginner-friendly command-line program."""

import secrets
import string

MIN_LENGTH = 8
MAX_LENGTH = 128
MIN_TYPES = 2

# Each menu number maps to a name and the characters it adds.
CHARACTER_TYPES = {
    "1": ("Uppercase letters", string.ascii_uppercase),
    "2": ("Lowercase letters", string.ascii_lowercase),
    "3": ("Numbers", string.digits),
    "4": ("Symbols", string.punctuation),
}


def check_length(text):
    """Turn the typed length into a number, or raise ValueError."""
    try:
        length = int(text)
    except ValueError:
        raise ValueError("Please enter a whole number, for example 12.") from None

    if length < MIN_LENGTH:
        raise ValueError(f"Password length must be at least {MIN_LENGTH}.")
    if length > MAX_LENGTH:
        raise ValueError(f"Password length must be at most {MAX_LENGTH}.")
    return length


def check_selection(text):
    """Turn typed menu numbers such as "1,3" into a list, or raise ValueError."""
    selected = []
    for choice in text.replace(",", " ").split():
        if choice not in CHARACTER_TYPES:
            raise ValueError(f"'{choice}' is not a valid option. Use numbers 1 to 4.")
        if choice not in selected:  # Ignore repeats such as "1,1".
            selected.append(choice)

    if len(selected) < MIN_TYPES:
        raise ValueError(f"Please select at least {MIN_TYPES} different types.")
    return selected


def generate_password(length, selected):
    """Create a password with at least one character from each selected type."""
    password = []
    all_characters = ""

    # Step 1: pick one character from every selected type.
    for choice in selected:
        characters = CHARACTER_TYPES[choice][1]
        password.append(secrets.choice(characters))
        all_characters += characters

    # Step 2: fill the remaining places from all selected types.
    while len(password) < length:
        password.append(secrets.choice(all_characters))

    # Step 3: shuffle so the characters from step 1 are not always first.
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def ask_length():
    """Keep asking until the user enters a valid length."""
    while True:
        try:
            return check_length(input(f"\nPassword length ({MIN_LENGTH}-{MAX_LENGTH}): "))
        except ValueError as error:
            print(f"Error: {error}")


def ask_selection():
    """Show the menu and keep asking until the selection is valid."""
    print("\nCharacter types:")
    for number, (name, _) in CHARACTER_TYPES.items():
        print(f"  {number}. {name}")

    while True:
        try:
            return check_selection(input("Choose at least 2 (example: 1,2,3): "))
        except ValueError as error:
            print(f"Error: {error}")


def ask_again():
    """Return True if the user wants another password."""
    while True:
        answer = input("\nGenerate another password? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Error: Please enter y or n.")


def main():
    """Run the program until the user chooses to stop."""
    print("=== Random Password Generator ===")
    try:
        while True:
            length = ask_length()
            selected = ask_selection()
            print(f"\nYour password: {generate_password(length, selected)}")
            if not ask_again():
                break
    except (KeyboardInterrupt, EOFError):  # Ctrl+C or closed input.
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
