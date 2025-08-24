import tkinter as tk
from tkinter import simpledialog, messagebox

words = {
    "Help": "مرسته",
    "Hello": "سلام",
    "Book": "کتاب",        
    "Computer": "کمپیوټر",
    "Phone": "تلیفون", 
    "Water": "اوبه",
    "Food": "خواړه",
    "Friend": "ملګری",
    "Family": "کورنۍ",
    "Love": "میینه",
    "Peace": "سوله",
    "Happy": "خوښ",
    "Sad": "خفه",
    "Fast": "چټک",
    "Slow": "سوکه",
    "Big": "لوی",
    "Small": "وړوکی",
    "Beautiful": "ښایسته",
    "Ugly": "بدشکله",
    "Strong": "قوي",
    "Weak": "ضعیف",
    "Smart": "هوښیار",
    "Stupid": "بې عقله",
    "Yes": "هو",
    "No": "نه",
    "Please": "مهرباني وکړئ",
    "Thank you": "مننه",
    "Sorry": "بخښنه",
    "Goodbye": "خدای پامان",
    "Morning": "سهار",
    "Night": "شپه",
    "Day": "ورځ",
    "Year": "کال",
}

root = tk.Tk()
root.withdraw()

while True:
    user = simpledialog.askstring("English to Pashto", "Enter a word in English (or type 'exit' to quit):")
    if user is None or user.lower() == "exit":
        messagebox.showinfo("Goodbye", "Thank you for using the English to Pashto dictionary!")
        break
    found = False
    for key in words:
        if key.lower() == user.lower():
            messagebox.showinfo("Translation", f"The translation of '{key}' in Pashto is:\n{words[key]}")
            found = True
            break
    if not found:
        messagebox.showwarning("Not Found", f"Sorry, the word '{user}' is not in the dictionary.")