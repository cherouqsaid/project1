import tkinter as tk
from database import insert_reservation

def open_booking_page(previous_window):
    previous_window.destroy()
    root = tk.Tk()
    root.title("Book a Flight")
    root.geometry("400x400")

    entries = {}
    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]

    for i, label in enumerate(labels):
        tk.Label(root, text=label).grid(row=i, column=0, pady=5, padx=5)
        entry = tk.Entry(root)
        entry.grid(row=i, column=1, pady=5, padx=5)
        entries[label.lower().replace(" ", "_")] = entry

    def submit():
        data = [e.get() for e in entries.values()]
        insert_reservation(*data)
        tk.Label(root, text="Flight booked successfully!", fg="green").grid(row=7, columnspan=2)

    tk.Button(root, text="Submit", command=submit).grid(row=6, column=0, columnspan=2, pady=10)

    root.mainloop()