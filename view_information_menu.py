from menu import MenuAttributes
from validate_user_input import get_valid_choice

class ViewInformationMenu(MenuAttributes):
    def __init__(self, message):
        super().__init__(message)  # Pass message to parent

    def display(self):
        print(f"\n{self.message}")
        while True:
            print("1. By Name")
            print("2. By Upcoming Vaccination Date")
            print("3. By Last Date of Modification")
            print("4. By Unique ID")
            print("5. Return to previous menu")
            print("6. Return to main menu")
            print("7. Exit")

            choice = get_valid_choice(">>> Enter your choice: ", ["1","2","3","4","5","6","7"])

            if choice == "1":
                self.view_by_name()
            elif choice == "2":
                self.view_by_date()
            elif choice == "3":
                self.view_by_last_modified()
            elif choice == "4":
                self.view_by_id()
            elif choice == "5":
                print("Returning to previous menu... [placeholder]")
                break
            elif choice == "6":
                print("Returning to main menu... [placeholder]")
                break
            elif choice == "7":
                self.exit_program()
            else:
                print("Invalid input. Try again.")

    # Placeholder methods
    def view_by_name(self):
        print("Viewing by name... [placeholder]")

    def view_by_date(self):
        print("Viewing by upcoming date... [placeholder]")

    def view_by_last_modified(self):
        print("Viewing by last modified... [placeholder]")

    def view_by_id(self):
        print("Viewing by unique ID... [placeholder]")
