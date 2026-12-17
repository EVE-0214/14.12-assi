import re


# Username Validation
def check_username(username):
    pattern = r"^[a-zA-Z0-9_]{4,16}$"

    if re.fullmatch(pattern, username):
        return True
    else:
        return False


# Email Validation
def check_email(email):
    pattern = r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$"

    if re.fullmatch(pattern, email):
        return True
    else:
        return False


# Password Validation
def check_password(password):
    pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d).{8,}$"

    if re.fullmatch(pattern, password):
        return True
    else:
        return False


# Main Registration Function
def register():

    print("===== USER REGISTRATION =====\n")

    # Username Input
    while True:
        username = input("Enter username: ")

        if check_username(username):
            print("Valid username!\n")
            break
        else:
            print("Invalid username!")
            print("Username must be 4-16 characters.")
            print("Only letters, numbers and underscores are allowed.\n")

    # Email Input
    while True:
        email = input("Enter email: ")

        if check_email(email):
            print("Valid email!\n")
            break
        else:
            print("Invalid email!")
            print("Please enter a valid email address.\n")

    # Password Input
    while True:
        password = input("Enter password: ")

        if check_password(password):
            print("Valid password!\n")
            break
        else:
            print("Invalid password!")
            print("Password must contain:")
            print("- At least 8 characters")
            print("- One uppercase letter")
            print("- One lowercase letter")
            print("- One number\n")

    # Registration Success
    print("\n================================")
    print("REGISTRATION SUCCESSFUL!")
    print("================================")

    print("Username:", username)
    print("Email:", email)
    print("Status: Registered successfully!\n")


# Program Start
register()