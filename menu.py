from validate_user_input import get_valid_choice, get_valid_name, get_valid_password

# ---------------------------
# PARENT CLASS
# ---------------------------
class MenuAttributes:
    def __init__(self, message):
        self.message = message  # Header text

    def exit_program(self):
        print("Exiting the program. Goodbye!")
        exit()

# ---------------------------
# ROLE SELECTION MENU
# ---------------------------
class RoleMenu(MenuAttributes):
    def show_menu(self):
        print(f"\n{self.message}")
        print("Select your role:")
        print("1. Health Worker")
        print("2. Patient")
        print("3. Exit")

        choice = get_valid_choice(">>> Enter your choice: ", ["1", "2", "3"])
        return choice

# ---------------------------
# AUTH MENU (SIGN-IN / SIGN-UP)
# ---------------------------
class AuthMenu(MenuAttributes):
    def show_menu(self, role):
        print(f"\n{self.message} ({role})")
        print("1. Sign In (existing user)")
        print("2. Sign Up (first time user)")
        print("3. Exit")

        choice = get_valid_choice(">>> Enter your choice: ", ["1", "2", "3"])
        return choice

    def sign_up(self):
        username = get_valid_name("Enter your name: ")
        password = get_valid_password("Enter your password (min 4 chars): ")
        print(f"User '{username}' registered successfully!\n")
        return username, password

    def sign_in(self):
        username = get_valid_name("Enter your name: ")
        password = get_valid_password("Enter your password: ")
        print(f"User '{username}' signed in successfully!\n")
        return username, password

# ---------------------------
# END NAVIGATION MENU
# ---------------------------
class EndNavigationMenu(MenuAttributes):
    def return_to_previous(self):
        print("Returning to previous menu... [placeholder]")

# ---------------------------
# HEALTH WORKER MENU
# ---------------------------
class HealthWorkerMenu(MenuAttributes):
    def display(self, username):
        print(f"\n{self.message}")  # Fancy header
        print(f"Welcome {username}! Choose what you want to do:")

        while True:
            print("1. Add a new patient")
            print("2. View patients' information")
            print("3. Update patient's information")
            print("4. Delete patient's information")
            print("5. Notify a patient")
            print("6. Return to previous menu")
            print("7. Exit")

            choice = get_valid_choice(">>> Enter your choice: ", ["1","2","3","4","5","6","7"])

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                mssg = "============================\n  VIEW PATIENT INFORMATION MENU        \n============================"
                from view_information_menu import ViewInformationMenu
                ViewInformationMenu(mssg).display()
            elif choice == "3":
                UpdateInformationMenu().display()
            elif choice == "4":
                self.delete_patient()
            elif choice == "5":
                self.notify_patient()
            elif choice == "6":
                EndNavigationMenu().return_to_previous()
                break
            elif choice == "7":
                self.exit_program()
            else:
                print("Invalid input. Try again.")

    def add_patient(self):
        print("Adding new patient... [placeholder]")

    def delete_patient(self):
        print("Deleting patient info... [placeholder]")

    def notify_patient(self):
        print("Sending notification... [placeholder]")

# ---------------------------
# PLACEHOLDER MENUS FOR HEALTH WORKER SUBMENUS
# ---------------------------
class ViewInformationMenu(MenuAttributes):
    def display(self):
        print("Viewing information... [placeholder]")

class UpdateInformationMenu(MenuAttributes):
    def display(self):
        print("Updating information... [placeholder]")

# ---------------------------
# PATIENT MENU
# ---------------------------
class PatientMenu(MenuAttributes):
    def display(self, username):
        print(f"\n{self.message}")  # Fancy header
        print(f"Welcome {username}! Choose what you want to do:")

        while True:
            print("1. View my information")
            print("2. View my notifications")
            print("3. Return to previous menu")
            print("4. Exit")  # Removed "Go to main menu"

            choice = get_valid_choice(">>> Enter your choice: ", ["1","2","3","4"])

            if choice == "1":
                mssg = "============================\n  VIEW YOUR INFORMATION MENU        \n============================"
                from view_information_menu import ViewInformationMenu
                ViewInformationMenu(mssg).display()
            elif choice == "2":
                self.view_notifications()
            elif choice == "3":
                EndNavigationMenu().return_to_previous()
                break
            elif choice == "4":
                self.exit_program()
            else:
                print("Invalid input. Try again.")

    def view_information(self):
        print("Displaying patient information... [placeholder]")

    def view_notifications(self):
        print("Displaying notifications... [placeholder]")
# ---------------------------
# MAIN PROGRAM FLOW
# ---------------------------
def main():
    # Step 1: Role selection
    role_menu = RoleMenu("Welcome to the Vaccination System!")
    role_choice = role_menu.show_menu()

    if role_choice == "3":
        role_menu.exit_program()

    role = "Health Worker" if role_choice == "1" else "Patient"

    # Step 2: Sign In / Sign Up
    auth_menu = AuthMenu("Authentication Menu")
    auth_choice = auth_menu.show_menu(role)

    if auth_choice == "3":
        auth_menu.exit_program()
    elif auth_choice == "1":
        username, _ = auth_menu.sign_in()
    elif auth_choice == "2":
        username, _ = auth_menu.sign_up()

    # Step 3: Go to corresponding menu based on role
    if role == "Health Worker":
        hw_header = "==========================================\n    WELCOME TO THE HEALTH WORKER'S MENU        \n=========================================="
        hw_menu = HealthWorkerMenu(hw_header)
        hw_menu.display(username)

    elif role == "Patient":
        patient_header = "==========================================\n    WELCOME TO THE PATIENT'S MENU        \n=========================================="
        patient_menu = PatientMenu(patient_header)
        patient_menu.display(username)

# ---------------------------
# RUN THE PROGRAM
# ---------------------------
if __name__ == "__main__":
    main()

