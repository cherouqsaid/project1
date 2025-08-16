import tkinter as tk
from database import get_all_reservations, delete_reservation
from edit_reservation import open_edit_page

def open_reservations_page(previous_window):
    previous_window.destroy()
    root = tk.Tk()
    root.title("Reservations")
    root.geometry("700x400")

    reservations = get_all_reservations()

    tk.Label(root, text="All Reservations", font=("Arial", 14)).pack(pady=10)

    for i, res in enumerate(reservations):
        tk.Label(root, text=res).grid(row=i+1, column=0, padx=5, pady=5)
        tk.Button(root, text="Edit", command=lambda r=res: open_edit_page(root, r)).grid(row=i+1, column=1)
        tk.Button(root, text="Delete", command=lambda id=res[0]: delete_and_refresh(root, id)).grid(row=i+1, column=2)

    root.mainloop()

def delete_and_refresh(root, res_id):
    delete_reservation(res_id)
    open_reservations_page(root)