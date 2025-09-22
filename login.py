import customtkinter as ctk
from tkinter import messagebox
from db import add_user, check_user
from gestion import open_gestion

def start_login():
    root = ctk.CTk()
    root.title("Connexion")
    root.geometry("350x300")

    ctk.CTkLabel(root, text="Utilisateur").pack(pady=5)
    e_user = ctk.CTkEntry(root, width=200)
    e_user.pack()

    ctk.CTkLabel(root, text="Mot de passe").pack(pady=5)
    e_pwd = ctk.CTkEntry(root, width=200, show="*")
    e_pwd.pack()

    def login():
        user_id = check_user(e_user.get(), e_pwd.get())
        if user_id:
            root.destroy()
            open_gestion(user_id)
        else:
            messagebox.showerror("Erreur", "Identifiants incorrects")

    def open_register():
        reg = ctk.CTkToplevel(root)
        reg.title("Nouvel utilisateur")
        reg.geometry("300x250")

        ctk.CTkLabel(reg, text="Nom").pack(pady=5)
        r_user = ctk.CTkEntry(reg, width=200)
        r_user.pack()
        ctk.CTkLabel(reg, text="Mot de passe").pack(pady=5)
        r_pwd = ctk.CTkEntry(reg, width=200, show="*")
        r_pwd.pack()
        ctk.CTkLabel(reg, text="CIN").pack(pady=5)
        r_cin = ctk.CTkEntry(reg, width=200)
        r_cin.pack()

        def save_user():
            if add_user(r_user.get(), r_pwd.get(), r_cin.get()):
                messagebox.showinfo("Succès", "Utilisateur ajouté")
                reg.destroy()
            else:
                messagebox.showerror("Erreur", "Nom déjà pris")

        ctk.CTkButton(reg, text="Enregistrer", command=save_user).pack(pady=10)

    ctk.CTkButton(root, text="Se connecter", command=login).pack(pady=15)
    ctk.CTkButton(root, text="Créer utilisateur", command=open_register).pack()
    root.mainloop()
