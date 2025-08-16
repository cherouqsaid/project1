import tkinter as tk
from database import update_reservation

def open_edit_page(previous_window, reservation):
    previous_window.destroy()
    root = tk.Tk()
    root.title("Edit Reservation")
    root.geometry("400x400")

    entries = {}
    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]

    for i, label in enumerate(labels):
        tk.Label(root, text=label).grid(row=i, column=0, pady=5, padx=5)
        entry = tk.Entry(root)
        entry.insert(0, reservation[i+1])
        entry.grid(row=i, column=1, pady=5, padx=5)
        entries[label.lower().replace(" ", "_")] = entry

    def update():
        data = [e.get() for e in entries.values()]
        update_reservation(reservation[0], *data)
        tk.Label(root, text="Reservation updated successfully!", fg="green").grid(row=7, columnspan=2)

    tk.Button(root, text="Update", command=update).grid(row=6, column=0, columnspan=2, pady=10)

    root.mainloop()