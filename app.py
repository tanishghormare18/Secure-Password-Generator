import secrets
import string


def generate_password(length, use_uppercase, use_lowercase,
                      use_numbers, use_symbols):

    character_groups = []

    if use_uppercase:
        character_groups.append(string.ascii_uppercase)

    if use_lowercase:
        character_groups.append(string.ascii_lowercase)

    if use_numbers:
        character_groups.append(string.digits)

    if use_symbols:
        character_groups.append("!@#$%^&*()-_=+")

    # Check whether at least one category is selected
    if not character_groups:
        raise ValueError("Select at least one character category.")

    # Check minimum required length
    if length < len(character_groups):
        raise ValueError("Length is too short for selected categories.")

    # Select one character from every selected category
    password_characters = [
        secrets.choice(group) for group in character_groups
    ]

    # Combine all selected character groups
    all_characters = "".join(character_groups)

    # Fill remaining positions
    for _ in range(length - len(password_characters)):
        password_characters.append(secrets.choice(all_characters))

    # Randomly shuffle the final characters
    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


# Test the improved generator
password = generate_password(
    16,
    True,
    True,
    True,
    True
)

print("Generated Password:", password)
print("Password Length:", len(password))
