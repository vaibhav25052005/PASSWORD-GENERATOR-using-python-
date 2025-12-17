import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    character_pool = ""
    
    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation

    if not character_pool:
        return "Error: No character types selected!"

    # Ensure at least one character from each selected type
    password = []
    
    if use_upper:
        password.append(random.choice(string.ascii_uppercase))
    if use_lower:
        password.append(random.choice(string.ascii_lowercase))
    if use_digits:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))

    # Fill remaining length with random characters
    remaining_length = length - len(password)
    password += [random.choice(character_pool) for _ in range(remaining_length)]

    # Shuffle to avoid predictable pattern
    random.shuffle(password)
    
    return ''.join(password)

# ---- USER SETTINGS ----
length = int(input("Enter password length: "))

print("\nChoose character types (yes/no):")
use_upper = input("Include UPPERCASE letters (A-Z)? ").lower() == "yes"
use_lower = input("Include lowercase letters (a-z)? ").lower() == "yes"
use_digits = input("Include digits (0-9)? ").lower() == "yes"
use_symbols = input("Include symbols (!@#$...) ? ").lower() == "yes"

# Generate password
password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)

print("\nGenerated Password:", password)
