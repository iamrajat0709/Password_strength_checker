import string
import secrets
import tkinter as tk
from tkinter import messagebox


def check_strength(password: str) -> str:
    """Check password strength"""
    if len(password) < 8:
        return "Weak"

    if password.isnumeric() or password.isalpha():
        return "Medium"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    if has_upper and has_lower and has_digit and has_special:
        return "Strong"
    else:
        return "Medium"


def generate_password(length: int = 12) -> str:
    """Generate strong random password"""
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))


# ------------------ GUI PART -------------------
def check_password_gui():
    password = entry_password.get()
    strength = check_strength(password)
    messagebox.showinfo("Result", f"Password strength: {strength}")


def generate_password_gui():
    try:
        length = int(entry_length.get())
        new_password = generate_password(length)
        entry_password.delete(0, tk.END)
        entry_password.insert(0, new_password)
        messagebox.showinfo("Generated Password", f"{new_password}\n\nStrength: {check_strength(new_password)}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number (min 8).")


# Main window
root = tk.Tk()
root.title("Password Utility")
root.geometry("400x250")

# Widgets
label1 = tk.Label(root, text="Enter Password or Generate New:")
label1.pack(pady=5)

entry_password = tk.Entry(root, width=30, show="*")
entry_password.pack(pady=5)

btn_check = tk.Button(root, text="Check Strength", command=check_password_gui)
btn_check.pack(pady=5)

label2 = tk.Label(root, text="Password Length (for generation):")
label2.pack(pady=5)

entry_length = tk.Entry(root, width=10)
entry_length.insert(0, "12")  # default length
entry_length.pack(pady=5)

btn_generate = tk.Button(root, text="Generate Password", command=generate_password_gui)
btn_generate.pack(pady=10)

# Run the app
root.mainloop()
