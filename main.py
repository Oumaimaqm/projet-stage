import customtkinter as ctk
from db import init_db
from login import start_login

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    init_db()
    start_login()
