import tkinter as tk
from tkinter import messagebox
import random
import string

# ------------------ Generate Password ------------------ #
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showwarning("Warning", "Password length must be at least 4.")
            return

        lower = string.ascii_lowercase
        upper = string.ascii_uppercase
        digits = string.digits
        symbols = "!@#$%^&*()_-+=<>?/"

        all_characters = lower + upper + digits + symbols

        password = (
            random.choice(lower)
            + random.choice(upper)
            + random.choice(digits)
            + random.choice(symbols)
        )

        password += ''.join(random.choice(all_characters) for _ in range(length - 4))

        password = ''.join(random.sample(password, len(password)))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")


# ------------------ Copy Password ------------------ #
def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo("Copied", "Password copied to clipboard!")


# ------------------ Clear Fields ------------------ #
def clear_fields():
    length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


# ------------------ GUI ------------------ #
root = tk.Tk()
root.title("Password Generator")
root.geometry("450x300")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Password Generator",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

length_label = tk.Label(
    root,
    text="Enter Password Length:",
    font=("Arial", 12)
)
length_label.pack()

length_entry = tk.Entry(root, font=("Arial", 12), width=20)
length_entry.pack(pady=5)

generate_btn = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold")
)
generate_btn.pack(pady=10)

password_label = tk.Label(
    root,
    text="Generated Password:",
    font=("Arial", 12)
)
password_label.pack()

password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35,
    justify="center"
)
password_entry.pack(pady=5)

copy_btn = tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    bg="blue",
    fg="white",
    font=("Arial", 11, "bold")
)
copy_btn.pack(pady=5)

clear_btn = tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold")
)
clear_btn.pack(pady=5)

root.mainloop()