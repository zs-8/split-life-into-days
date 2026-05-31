import customtkinter as ctk
from welcome_page import WelcomePage
from dashboard import DashboardPage

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.geometry("960x540")
        self.minsize(960, 540)

        self.title("split life into days")

        self.show_welcome()
        

    def show_welcome(self):
        self.welcome_page = WelcomePage(
            self,
            start_callback=self.show_dashboard
        )
        self.welcome_page.pack(fill="both", expand=True)

    def show_dashboard(self):
        self.welcome_page.destroy()

        self.dashboard = DashboardPage(self)
        self.dashboard.pack(fill="both", expand=True)