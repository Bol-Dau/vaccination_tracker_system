from menu_attributes import MenuAttributes

# UpdateInformationMenu allows health workers to update patient details or vaccination records
class UpdateInformationMenu(MenuAttributes):
    def display(self):
        self.display_message("**** Update Patient Information ****")
        while True:
            print("1. Update personal information")
            print("2. Update vaccination record")
            print("3. Return to previous menu")
            print("4. Exit")
            choice = self.get_user_input("Please enter your choice")

            # Route to the appropriate update method
            if choice == "1":
                self.update_personal_info()
            elif choice == "2":
                self.update_vaccination_record()
            elif choice == "3":
                self.navigate_back()
                break
            elif choice == "4":
                self.exit_program()
            else:
                print("Invalid input. Try again.")

    def update_personal_info(self):
        print("Updating personal info... [placeholder]")

    def update_vaccination_record(self):
        print("Updating vaccination record.. [placeholder]")
