import tkinter as tk
from booking import open_booking_page
from reservations import open_reservations_page

def open_home():
    root = tk.Tk()
    root.title("Flight Reservation System")
    root.geometry("400x300")

    tk.Label(root, text="Welcome to Flight Reservation System", font=("Arial", 14)).pack(pady=20)

    tk.Button(root, text="Book Flight", width=20, command=lambda: open_booking_page(root)).pack(pady=10)
    tk.Button(root, text="View Reservations", width=20, command=lambda: open_reservations_page(root)).pack(pady=10)

    root.mainloop()