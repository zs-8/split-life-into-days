import customtkinter as ctk
from theme import TITLE_FONT, BUTTON_FONT

class WelcomePage(ctk.CTkFrame):
    def __init__(self, parent, start_callback):
        super().__init__(parent)

        # Title
        self.title_label = ctk.CTkLabel(
            self,
            text="split life into days",
            font=TITLE_FONT
        )
        self.title_label.pack(pady=(180, 40))

        # Enter your world button
        self.start_button = ctk.CTkButton(
            self,
            text="enter your world",
            width=200,
            height=50,
            command=start_callback,
            font=BUTTON_FONT,
            fg_color="transparent",
            border_width=4,
            border_color=("black", "white"),
            text_color=("black", "white"),
            hover_color=("gray85", "gray25")
        )
        self.start_button.pack()


        # Dark/Light mode toggle button
        self.theme_button = ctk.CTkButton(
            self,
            text="🌙",
            width=40,
            height=40,
            command=self.toggle_theme,
            fg_color="transparent",
            border_color=("black", "white"),
            hover_color=("gray85", "gray25")
        )

        # Equal distance from top and right for Dark/Light mode toggle button
        self.theme_button.place(
            relx=1.0,
            x=-20,
            y=20,
            anchor="ne"
        )

    def toggle_theme(self):
        current = ctk.get_appearance_mode()

        if current == "Dark":
            ctk.set_appearance_mode("Light")
            self.theme_button.configure(text="🌚")
        else:
            ctk.set_appearance_mode("Dark")
            self.theme_button.configure(text="☀️")
