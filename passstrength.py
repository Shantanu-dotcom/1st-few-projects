import string
import tkinter as tk


def checker():
    password = entry.get()
    letters = any(c.isalpha() for c in password)
    numbers = any(c.isdigit() for c in password)
    special = any(c in string.punctuation for c in password)
    if len(password) < 6:
        result_label.config(
            text="Strength: VERY WEAK\nSuggestion: Should be at least 6 characters long")
    elif letters and not numbers and not special:
        result_label.config(
            text="Strength: WEAK\nSuggestion: Try adding numbers and special characters!")
    elif numbers and not letters and not special:
        result_label.config(
            text="Strength: WEAK\nSuggestion: Try adding letters and special characters!")
    elif numbers and letters and not special:
        result_label.config(
            text="Strength: MODERATE\nSuggestion: Try adding special characters!")
    elif numbers and letters and special:
        result_label.config(text="Strength: STRONG")
    else:
        result_label.config(text="Strength: UNDEFINED")


root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x400")
label = tk.Label(root, text="Enter the Password")
label.pack(pady=5)
entry = tk.Entry(root, show="*")
entry.pack(pady=5)
button = tk.Button(root, text="Check Strength", command=checker)
button.pack(pady=5)
result_label = tk.Label(root, text="", wraplength=350, justify="left")
result_label.pack(pady=10)
root.mainloop()
