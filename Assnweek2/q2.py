password = input("Enter a password: ")

special_chars = "@#$%&"

has_letter = any(ch.isalpha() for ch in password)
has_number = any(ch.isdigit() for ch in password)
has_special = any(ch in special_chars for ch in password)

if len(password) >= 8 and has_letter and has_number and has_special:
    print("Strong")
elif len(password) >= 6 and has_letter and has_number:
    print("Moderate")
else:
    print("Weak")   