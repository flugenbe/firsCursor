import re

# Store users as list of dicts: {"username": ..., "password": ..., "email": ...}
users = []


def is_valid_email(email: str) -> bool:
    """Check if email matches a valid format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def sign_up():
    print("\n--- Sign Up ---")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    email = input("Enter email: ").strip()

    if not username or not password:
        print("Username and password cannot be blank. Please try again.")
        return

    if not is_valid_email(email):
        print("Invalid email format. Please try again.")
        return

    users.append({"username": username, "password": password, "email": email})
    print("Sign up successful!")
    input("Press Enter to return to the main menu.")


def log_in():
    print("\n--- Log In ---")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    for user in users:
        if user["username"] == username and user["password"] == password:
            print("Log in successful!")
            input("Press Enter to log out.")
            return

    print("Invalid username or password.")


def forgot_credentials():
    print("\n--- Forgot Username/Password ---")
    email = input("Enter your email: ").strip()

    if not is_valid_email(email):
        print("Invalid email format. Please try again.")
        return

    print("A recovery link has been sent to your email.")
    input("Press Enter to return to the main menu.")


def main():
    while True:
        print("\n========== Main Menu ==========")
        print("1. Sign up")
        print("2. Log in")
        print("3. Forgot username/password")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            sign_up()
        elif choice == "2":
            log_in()
        elif choice == "3":
            forgot_credentials()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
