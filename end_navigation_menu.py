from menu_attributes import MenuAttributes

#EndNavigationMenu handles return and exit options
class EndNavigationMenu(MenuAttributes):
    def return_to_previous(self):
        self.display_message("Returning to previous menu.. [placeholder]")

    def return_to_main(self):
        self.display_message("Returning to main menu... [placeholder]")

    def exit_program(self):
        # Inherits exit behavior from parent
        super().exit_program()
