from user_validation import UserValidation

def print_menu():
    """Prints the main menu for the user."""
    print("\n--- User Validation Interactive Tester ---")
    print("Select a validation type:")
    print("  1. Validate Email Address")
    print("  2. Validate Username")
    print("  3. Validate Egyptian Phone Number")
    print("  4. Validate Egyptian National ID")
    print("  e. Exit the program")
    print("----------------------------------------")

def run_interactive_tests():
    while True:
        print_menu()
        choice = input("Enter your choice (1-4 or 'e'): ").lower()

        if choice == '1':
            # --- Test Email Validation ---
            email_to_test = input("Enter an email address to validate: ")
            is_valid_email = UserValidation.validate_email(email_to_test)
            if is_valid_email:
                print(f"RESULT: '{email_to_test}' is a VALID email.")
            else:
                print(f"RESULT: '{email_to_test}' is an INVALID email.")

        elif choice == '2':
            # --- Test Username Validation ---
            username_to_test = input("Enter a username to validate: ")
            is_valid_username = UserValidation.validate_username(username_to_test)
            if is_valid_username:
                print(f"RESULT: '{username_to_test}' is a VALID username.")
            else:
                print(f"RESULT: '{username_to_test}' is an INVALID username.")

        elif choice == '3':
            # --- Test Phone Number Validation ---
            phone_to_test = input("Enter an Egyptian phone number to validate: ")
            is_valid_phone = UserValidation.validate_phone_number(phone_to_test)
            if is_valid_phone:
                print(f"✅ RESULT: '{phone_to_test}' is a VALID phone number.")
            else:
                print(f"❌ RESULT: '{phone_to_test}' is an INVALID phone number.")

        elif choice == '4':
            # --- Test National ID Validation ---
            nid_to_test = input("Enter an Egyptian National ID to validate: ")
            is_valid_nid = UserValidation.validate_national_id(nid_to_test)
            if is_valid_nid:
                print(f"RESULT: '{nid_to_test}' is a VALID National ID.")
            else:
                print(f"RESULT: '{nid_to_test}' is an INVALID National ID.")

        elif choice == 'e':
            # --- Exit the program ---
            print("Exiting the program. Goodbye!")
            break # This exits the while loop

        else:
            # --- Handle invalid choice ---
            print("Invalid choice. Please enter a number from 1 to 4, or 'e' to exit.")

        # Pause for the user to read the result before the menu reappears
        input("\nPress Enter to continue...")


# This ensures the code runs only when you execute this file directly
if __name__ == "__main__":
    run_interactive_tests()

