import customtkinter as ctk
from theme import BUTTON_FONT, BODY_FONT

class DashboardPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.welcome_to_your_world = ctk.CTkLabel(
            self,
            text="welcome to your world",
            font=BODY_FONT
        )
        self.welcome_to_your_world.pack(expand=True)