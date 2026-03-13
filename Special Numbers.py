import sqlite3
from tkinter import *
from tkinter import messagebox
import random

# ------------------ DATABASE ------------------ #

conn = sqlite3.connect("railway_simple.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS trains(
    train_no INTEGER PRIMARY KEY,
    train_name TEXT,
    seats INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings(
    pnr INTEGER PRIMARY KEY,
    name TEXT,
    train_no INTEGER
)
""")

conn.commit()

# ------------------ MAIN WINDOW ------------------ #

root = Tk()
root.title("Indian Railway Management System")
root.geometry("500x500")
root.configure(bg="#1e3d59")   # Dark Blue Background

Label(root, text="🚆 Indian Railway Management System",
      font=("Arial", 16, "bold"),
      bg="#1e3d59",
      fg="white").pack(pady=20)

# ------------------ ADD TRAIN ------------------ #

def add_train():
    try:
        cursor.execute("INSERT INTO trains VALUES(?,?,?)",
                       (train_no.get(), train_name.get(), seats.get()))
        conn.commit()
        messagebox.showinfo("Success", "Train Added Successfully!")
    except:
        messagebox.showerror("Error", "Train Number Already Exists!")

# ------------------ BOOK TICKET ------------------ #

def book_ticket():
    cursor.execute("SELECT seats FROM trains WHERE train_no=?", (tno.get(),))
    result = cursor.fetchone()

    if result and result[0] > 0:
        pnr = random.randint(1000, 9999)
        cursor.execute("INSERT INTO bookings VALUES(?,?,?)",
                       (pnr, pname.get(), tno.get()))
        cursor.execute("UPDATE trains SET seats=seats-1 WHERE train_no=?", (tno.get(),))
        conn.commit()
        messagebox.showinfo("Success", f"Ticket Booked!\nPNR: {pnr}")
    else:
        messagebox.showerror("Error", "No Seats Available!")

# ------------------ CANCEL TICKET ------------------ #

def cancel_ticket():
    cursor.execute("SELECT train_no FROM bookings WHERE pnr=?", (pnr_entry.get(),))
    result = cursor.fetchone()

    if result:
        cursor.execute("DELETE FROM bookings WHERE pnr=?", (pnr_entry.get(),))
        cursor.execute("UPDATE trains SET seats=seats+1 WHERE train_no=?", (result[0],))
        conn.commit()
        messagebox.showinfo("Success", "Ticket Cancelled!")
    else:
        messagebox.showerror("Error", "Invalid PNR!")

# ------------------ INPUT FIELDS ------------------ #

Label(root, text="Train No", bg="#1e3d59", fg="white").pack()
train_no = Entry(root)
train_no.pack()

Label(root, text="Train Name", bg="#1e3d59", fg="white").pack()
train_name = Entry(root)
train_name.pack()

Label(root, text="Total Seats", bg="#1e3d59", fg="white").pack()
seats = Entry(root)
seats.pack()

Button(root, text="Add Train",
       bg="#ff6e40",
       fg="white",
       width=20,
       command=add_train).pack(pady=10)

Label(root, text="Passenger Name", bg="#1e3d59", fg="white").pack()
pname = Entry(root)
pname.pack()

Label(root, text="Train No (for Booking)", bg="#1e3d59", fg="white").pack()
tno = Entry(root)
tno.pack()

Button(root, text="Book Ticket",
       bg="#4caf50",
       fg="white",
       width=20,
       command=book_ticket).pack(pady=10)

Label(root, text="Enter PNR (Cancel Ticket)", bg="#1e3d59", fg="white").pack()
pnr_entry = Entry(root)
pnr_entry.pack()

Button(root, text="Cancel Ticket",
       bg="#e53935",
       fg="white",
       width=20,
       command=cancel_ticket).pack(pady=10)

Button(root, text="Exit",
       bg="black",
       fg="white",
       width=20,
       command=root.quit).pack(pady=20)

root.mainloop()
