import qrcode
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import re
from urllib.parse import quote

root = Tk()
root.title("UPI Payment QR Automation System")
root.geometry("550x650")
root.configure(bg="#eaf2f8")
root.resizable(False, False)

qr_photo = None

def generate_qr():
    global qr_photo

    name = name_entry.get().strip()
    upi_id = upi_entry.get().strip()

    if not name or not upi_id:
        messagebox.showerror("Error", "Please fill all details!")
        return

    if not re.fullmatch(r"[A-Za-z0-9._-]+@[A-Za-z0-9]+", upi_id):
        messagebox.showerror("Error", "Invalid UPI ID!")
        return

    upi_link = f"upi://pay?pa={upi_id}&pn={quote(name)}&cu=INR"

    qr = qrcode.make(upi_link)
    os.makedirs("payment_qr", exist_ok=True)
    qr.save("payment_qr/upi_payment_qr.png")

    image = Image.open("payment_qr/upi_payment_qr.png")
    image = image.resize((250, 250))
    qr_photo = ImageTk.PhotoImage(image)

    qr_label.config(image=qr_photo)
    qr_label.image = qr_photo

    messagebox.showinfo("Success", "UPI QR Generated Successfully!")

Label(root, text="UPI PAYMENT QR SYSTEM",
      font=("Arial", 20, "bold"), bg="#eaf2f8",
      fg="#154360").pack(pady=25)

Label(root, text="Receiver Name",
      font=("Arial", 12, "bold"), bg="#eaf2f8").pack()

name_entry = Entry(root, font=("Arial", 13), width=30)
name_entry.pack(pady=8)

Label(root, text="UPI ID",
      font=("Arial", 12, "bold"), bg="#eaf2f8").pack()

upi_entry = Entry(root, font=("Arial", 13), width=30)
upi_entry.pack(pady=8)

Button(root, text="GENERATE PAYMENT QR",
       font=("Arial", 12, "bold"), bg="#2874a6",
       fg="white", width=25,
       command=generate_qr).pack(pady=20)

qr_label = Label(root, bg="#eaf2f8")
qr_label.pack(pady=10)

Label(root, text="Python Powered UPI Payment Automation",
      font=("Arial", 10), bg="#eaf2f8",
      fg="#555555").pack(pady=15)

root.mainloop()
