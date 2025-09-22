import customtkinter as ctk
from tkinter import messagebox, ttk
from tkcalendar import DateEntry
from db import add_conge, connect
import datetime

def open_gestion(user_id):
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    win = ctk.CTk()
    win.title("Gestion des Congés")
    win.geometry("850x650")

    ctk.CTkLabel(win, text="Gestion des Congés", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)

    form_frame = ctk.CTkFrame(win, corner_radius=10)
    form_frame.pack(pady=10, padx=20, fill="x")

    ctk.CTkLabel(form_frame, text="Type de congé", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
    e_type = ctk.CTkEntry(form_frame, width=250)
    e_type.pack(pady=5)

    # --- Calendrier pour date début ---
    ctk.CTkLabel(form_frame, text="Date début", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
    e_debut = DateEntry(form_frame, width=25, background="blue", foreground="white", date_pattern='yyyy-mm-dd')
    e_debut.pack(pady=5)

    # --- Calendrier pour date fin ---
    ctk.CTkLabel(form_frame, text="Date fin", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
    e_fin = DateEntry(form_frame, width=25, background="blue", foreground="white", date_pattern='yyyy-mm-dd')
    e_fin.pack(pady=5)

    def save():
        try:
            d1 = datetime.datetime.strptime(e_debut.get(), "%Y-%m-%d").date()
            d2 = datetime.datetime.strptime(e_fin.get(), "%Y-%m-%d").date()
            nb_jours = (d2 - d1).days + 1
            if nb_jours <= 0:
                messagebox.showerror("Erreur", "Dates invalides")
                return
            add_conge(user_id, e_type.get(), nb_jours, str(d1), str(d2))
            messagebox.showinfo("Succès", f"Congé enregistré ({nb_jours} jours)")
            charger_table()
        except ValueError:
            messagebox.showerror("Erreur", "Format de date incorrect")

    ctk.CTkButton(form_frame, text="Enregistrer", command=save).pack(pady=15)

    # ---- TABLEAU ----
    table_frame = ctk.CTkFrame(win, corner_radius=10)
    table_frame.pack(pady=20, padx=20, fill="both", expand=True)

    cols = ("Type", "Jours", "Date début", "Date fin")
    tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=8)

    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview", background="#f0f0f0", foreground="black", rowheight=25, font=("Arial", 12))
    style.configure("Treeview.Heading", font=("Arial", 13, "bold"))

    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=150)

    tree.pack(fill="both", expand=True)

    def charger_table():
        for item in tree.get_children():
            tree.delete(item)
        conn = connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT type, nb_jours, date_debut, date_fin
            FROM conges WHERE user_id=?""", (user_id,))
        for row in cur.fetchall():
            tree.insert("", "end", values=row)
        conn.close()

    charger_table()
    win.mainloop()
