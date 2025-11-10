from menu_attributes import MenuAttributes

# ViewInformationMenu allows health workers to view patient records in different ways
class ViewInformationMenu(MenuAttributes):
    def display(self):
        self.display_message("**** View Patient Information ****")
        while True:
            print("1. By Name")
            print("2. By Upcoming Vaccination Date")
            print("3. By Last Date of Modification")
            print("4. By Unique ID")
            print("5. Return to previous menu")
            print("6. Return to main menu")
            print("7. Exit")
            choice = self.get_user_input("Please enter your choice")

            # Route to the appropriate view method
            if choice == "1":
                self.view_by_name()
            elif choice == "2":
                self.view_by_date()
            elif choice == "3":
                self.view_by_last_modified()
            elif choice == "4":
                self.view_by_id()
            elif choice == "5":
                self.navigate_back()
                break
            elif choice == "6":
                print("Returning to main menu... [placeholder]")
                break
            elif choice == "7":
                self.exit_program()
            else:
                print("Invalid input. Try again.")

    def view_by_name(self):
        print("Viewing by name... [placeholder]")

    def view_by_date(self):
        print("Viewing by upcoming date... [placeholder]")

    def view_by_last_modified(self):
        print("Viewing by last modified... [placeholder]")

    def view_by_id(self):
        print("Viewing by unique ID... [placeholder]")
