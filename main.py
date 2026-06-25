import tkinter as tk
from tkinter import messagebox
import random
import string

# ==========================
# FUNCTIONS
# ==========================

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid password length!"
        )
        return

    characters = ""

    if uppercase_var.get():
        characters += string.ascii_uppercase

    if lowercase_var.get():
        characters += string.ascii_lowercase

    if numbers_var.get():
        characters += string.digits

    if symbols_var.get():
        characters += string.punctuation

    if not characters:
        messagebox.showerror(
            "Error",
            "Select at least one character type!"
        )
        return

    password = "".join(
        random.choice(characters)
        for _ in range(length)
    )

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    check_strength(password)


def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        strength_label.config(
            text="Strength: Weak"
        )

    elif score <= 4:
        strength_label.config(
            text="Strength: Medium"
        )

    else:
        strength_label.config(
            text="Strength: Strong"
        )


def copy_password():

    password = password_entry.get()

    if not password:
        messagebox.showwarning(
            "Warning",
            "Generate a password first!"
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard!"
    )


def clear_fields():

    length_entry.delete(0, tk.END)

    password_entry.delete(0, tk.END)

    uppercase_var.set(False)
    lowercase_var.set(False)
    numbers_var.set(False)
    symbols_var.set(False)

    strength_label.config(
        text="Strength:"
    )


# ==========================
# GUI WINDOW
# ==========================

root = tk.Tk()

root.title("Password Generator")

root.geometry("600x500")

root.configure(bg="#EAF6FF")

# ==========================
# TITLE
# ==========================

title_label = tk.Label(
    root,
    text="Password Generator",
    font=("Arial", 22, "bold"),
    bg="#EAF6FF",
    fg="navy"
)

title_label.pack(pady=20)

# ==========================
# PASSWORD LENGTH
# ==========================

length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12),
    bg="#EAF6FF"
)

length_label.pack()

length_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=20
)

length_entry.pack(pady=5)

# ==========================
# CHECKBOXES
# ==========================

uppercase_var = tk.BooleanVar()
lowercase_var = tk.BooleanVar()
numbers_var = tk.BooleanVar()
symbols_var = tk.BooleanVar()

tk.Checkbutton(
    root,
    text="Uppercase Letters",
    variable=uppercase_var,
    bg="#EAF6FF"
).pack()

tk.Checkbutton(
    root,
    text="Lowercase Letters",
    variable=lowercase_var,
    bg="#EAF6FF"
).pack()

tk.Checkbutton(
    root,
    text="Numbers",
    variable=numbers_var,
    bg="#EAF6FF"
).pack()

tk.Checkbutton(
    root,
    text="Special Characters",
    variable=symbols_var,
    bg="#EAF6FF"
).pack()

# ==========================
# BUTTONS
# ==========================

generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12),
    width=20,
    command=generate_password
)

generate_btn.pack(pady=15)

password_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=40,
    justify="center"
)

password_entry.pack(pady=10)

copy_btn = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12),
    width=20,
    command=copy_password
)

copy_btn.pack(pady=5)

clear_btn = tk.Button(
    root,
    text="Clear",
    font=("Arial", 12),
    width=20,
    command=clear_fields
)

clear_btn.pack(pady=5)

# ==========================
# STRENGTH LABEL
# ==========================

strength_label = tk.Label(
    root,
    text="Strength:",
    font=("Arial", 14, "bold"),
    bg="#EAF6FF"
)

strength_label.pack(pady=20)

# ==========================
# FOOTER
# ==========================

footer = tk.Label(
    root,
    text="Secure Password Generator using Python",
    bg="#EAF6FF",
    font=("Arial", 10)
)

footer.pack(side="bottom", pady=10)

root.mainloop()