import tkinter as tk
from tkinter import messagebox
import re
import json
import os
import random
import string

# File to store old passwords
PASSWORD_FILE = "passwords.json"

# Common weak passwords
common_passwords = [
    "123456",
    "password",
    "admin",
    "qwerty",
    "abc123"
]

# Load saved passwords
def load_passwords():
    if os.path.exists(PASSWORD_FILE):
        with open(PASSWORD_FILE, "r") as file:
            return json.load(file)
    return []

# Save password
def save_password(password):
    passwords = load_passwords()
    passwords.append(password)

    with open(PASSWORD_FILE, "w") as file:
        json.dump(passwords, file)

# Generate strong password suggestion
def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(12))
    return password

# Analyze password strength
def check_password():
    password = password_entry.get()

    score = 0
    feedback = []

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Common password check
    if password.lower() in common_passwords:
        feedback.append("This is a very common password.")
        score = 1

    # Old password reuse check
    old_passwords = load_passwords()

    if password in old_passwords:
        feedback.append("Password was already used before.")

    # Strength result
    if score <= 2:
        strength = "Weak"
        color = "red"
    elif score == 3 or score == 4:
        strength = "Medium"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    result_label.config(
        text=f"Strength: {strength}",
        fg=color
    )

    # Feedback display
    if feedback:
        feedback_text.config(text="\n".join(feedback))
    else:
        feedback_text.config(text="Excellent password!")

    # Suggested password
    suggestion = generate_password()
    suggestion_label.config(
        text=f"Suggested Password: {suggestion}"
    )

    # Save password
    save_password(password)

# GUI Window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("500x450")
root.config(bg="#f2f2f2")

title = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2"
)
title.pack(pady=20)

password_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 14),
    show="*"
)
password_entry.pack(pady=10)

check_button = tk.Button(
    root,
    text="Check Strength",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    command=check_password
)
check_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    bg="#f2f2f2"
)
result_label.pack(pady=10)

feedback_text = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg="#f2f2f2",
    justify="left",
    wraplength=400
)
feedback_text.pack(pady=10)

suggestion_label = tk.Label(
    root,
    text="",
    font=("Arial", 11, "italic"),
    bg="#f2f2f2",
    fg="blue"
)
suggestion_label.pack(pady=10)

root.mainloop()