from menu_attributes import MenuAttributes
from view_information_menu import ViewInformationMenu
from update_information_menu import UpdateInformationMenu
from end_navigation_menu import EndNavigationMenu

# HealthWorkerMenu inherits shared menu behavior from MenuAttributes
class HealthWorkerMenu(MenuAttributes):
    def display(self):
        # Display the main health worker menu
        self.display_message("**** Health Worker Menu ****")
        while True:
            print("1. Add a new patient")
            print("2. View patients' information")
            print("3. Update patient's information")
            print("4. Delete patient's information")
            print("5. Notify a patient")
            print("6. Return to previous menu")
            print("7. Exit")
            choice = self.get_user_input("Please enter your choice")

            # Route to the appropriate submenu or method
            if choice == "1":
                self.add_patient()
            elif choice == "2":
                ViewInformationMenu().display()
            elif choice == "3":
                UpdateInformationMenu().display()
            elif choice == "4":
                self.delete_patient()
            elif choice == "5":
                self.notify_patient()
            elif choice == "6":
                EndNavigationMenu().return_to_previous()
            elif choice == "7":
                self.exit_program()
            else:
                print("Invalid input. Try again.")

    # Placeholder method for adding a patient
    def add_patient(self):
        print("Adding new patient... [placeholder]")

    # Placeholder method for deleting a patient
    def delete_patient(self):
        print("Deleting patient info... [placeholder]")

    # Placeholder method for sending a notification
    def notify_patient(self):
        print("Sending notification... [placeholder]")
