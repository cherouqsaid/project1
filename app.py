import tkinter as tk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")
conn.commit()

def add_user():
    name = entry_name.get()
    if name.strip() == "":
        messagebox.showerror("Error", "Please enter a name")
        return
    cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
    conn.commit()
    entry_name.delete(0, tk.END)
    messagebox.showinfo("Success", "User added successfully")

root = tk.Tk()
root.title("Simple App")

tk.Label(root, text="Enter your name:").pack(pady=5)
entry_name = tk.Entry(root)
entry_name.pack(pady=5)

tk.Button(root, text="Add", command=add_user).pack(pady=10)

root.mainloop()

conn.close()