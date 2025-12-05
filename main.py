import datetime


# Stored Purchase history with dates
purchase_history = {
    "milk": datetime.date(2025, 1, 20),
    "bread": datetime.date(2025, 1, 18),
    "eggs": datetime.date(2025, 1, 22)
}

# Shelf life (in days)
expiry_days = {
    "milk": 7,
    "bread": 3,
    "eggs": 14,
    "yogurt": 10
}

# Healthier alternatives
healthier_options = {
    "white bread": "brown bread",
    "soda": "fruit juice",
    "instant noodles": "wholegrain noodles",
    "butter": "low-fat butter"
}

# Items the user frequently buys
frequent_items = ["milk", "bread", "eggs"]

# Functions

def rule_based_suggestions():
    print("\n--- Rule-Based Item Suggestions ---")
    today = datetime.date.today()

    for item in frequent_items:
        if item in purchase_history:
            last_date = purchase_history[item]
            days_since = (today - last_date).days

            # RULE: If user buys item weekly, suggest after 7 days
            if days_since >= 7:
                print(f"👉 You bought {item} {days_since} days ago. Should I add it again?")


def healthier_alternatives(item):
    print("\n--- Healthier Alternative Check ---")
    if item.lower() in healthier_options:
        print(f"👉 Healthier option available: Try **{healthier_options[item.lower()]}** instead of {item}.")
    else:
        print("No healthier alternative available for this item.")


def expiry_reminders():
    print("\n--- Expiry Reminders ---")
    today = datetime.date.today()
    for item, date in purchase_history.items():
        if item in expiry_days:
            expiry_date = date + datetime.timedelta(days=expiry_days[item])
            remaining = (expiry_date - today).days

            if remaining <= 2:
                print(f"⚠️ Your {item} will expire in {remaining} days!")


# Main Interaction with GUI

import tkinter as tk
from tkinter import simpledialog, messagebox
import sys
from io import StringIO


def capture_output(func, *args):
    buffer = StringIO()
    sys.stdout = buffer
    func(*args)
    sys.stdout = sys.__stdout__
    return buffer.getvalue()


def ui_suggest():
    out = capture_output(rule_based_suggestions)
    messagebox.showinfo("Suggestions", out)


def ui_healthier():
    item = simpledialog.askstring("Item", "Enter item:")
    if item:
        out = capture_output(healthier_alternatives, item)
        messagebox.showinfo("Healthier Alternative", out)


def ui_expiry():
    out = capture_output(expiry_reminders)
    messagebox.showinfo("Expiry Reminders", out)


# Gui window
root = tk.Tk()
root.title("Smart Grocery Assistant")
root.geometry("300x250")

tk.Label(root, text="Smart Grocery Assistant", font=("Arial", 14)).pack(pady=10)
tk.Button(root, text="Suggest Missing Items", command=ui_suggest).pack(pady=5)
tk.Button(root, text="Check Healthier Alternatives", command=ui_healthier).pack(pady=5)
tk.Button(root, text="Show Expiry Reminders", command=ui_expiry).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit).pack(pady=15)

root.mainloop()