# ATM System with Tkinter
import tkinter as tk
from tkinter import messagebox


# Dictionary: Users data
users = {
    "mohamed": {
        "pin": "1234",
        "balance": 5000,
        "transactions": []
    },
    "sara": {
        "pin": "5678",
        "balance": 3000,
        "transactions": []
    },
    "ali": {
        "pin": "0000",
        "balance": 7000,
        "transactions": []
    }
}

# Tuple: Menu Options
menu_options = (
    "Withdraw 💸",
    "Deposit 💰",
    "Check Balance 📊",
    "Exit 🚪"
)

current_user = None


# ------------------------------
# Functions
# ------------------------------

def login():
    """Check username and PIN without closing app if invalid"""
    global current_user

    username = username_entry.get().lower()
    pin = pin_entry.get()

    if username in users and users[username]["pin"] == pin:
        current_user = username
        messagebox.showinfo("Login Success", f"Welcome, {username} 👋")
        login_frame.pack_forget()
        atm_frame.pack()
    else:
        messagebox.showerror("Invalid Login", "Invalid Username or PIN!\nPlease try again.")
        username_entry.delete(0, tk.END)
        pin_entry.delete(0, tk.END)


def withdraw():
    """Withdraw money"""
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showwarning("Error", "Enter a valid amount!")
        elif amount > users[current_user]["balance"]:
            messagebox.showwarning("Error", "Insufficient balance!")
        else:
            users[current_user]["balance"] -= amount
            users[current_user]["transactions"].append(f"Withdraw: -{amount}")
            messagebox.showinfo(
                "Success",
                f"Withdrawal successful!\nNew Balance: {users[current_user]['balance']}"
            )

    except ValueError:
        messagebox.showwarning("Error", "Please enter numbers only!")

    amount_entry.delete(0, tk.END)


def deposit():
    """Deposit money"""
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showwarning("Error", "Enter a valid amount!")
        else:
            users[current_user]["balance"] += amount
            users[current_user]["transactions"].append(f"Deposit: +{amount}")
            messagebox.showinfo(
                "Success",
                f"Deposit successful!\nNew Balance: {users[current_user]['balance']}"
            )

    except ValueError:
        messagebox.showwarning("Error", "Please enter numbers only!")

    amount_entry.delete(0, tk.END)


def check_balance():
    """Show balance + transaction history"""
    history = "\n".join(users[current_user]["transactions"])

    if not history:
        history = "No transactions yet."

    messagebox.showinfo(
        "Balance Info",
        f"Current Balance: {users[current_user]['balance']}\n\nTransactions:\n{history}"
    )


def logout():
    """Return to login screen"""
    global current_user
    current_user = None

    atm_frame.pack_forget()
    login_frame.pack()

    username_entry.delete(0, tk.END)
    pin_entry.delete(0, tk.END)


# ------------------------------
# Main Window
# ------------------------------

root = tk.Tk()
root.title("Python ATM")
root.geometry("500x500")
root.config(bg="#1e1e2f")


# ------------------------------
# Login Frame
# ------------------------------

login_frame = tk.Frame(root, bg="#1e1e2f")

title_label = tk.Label(
    login_frame,
    text="Welcome to Python ATM 👋",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#1e1e2f"
)
title_label.pack(pady=20)

tk.Label(login_frame, text="Username:", fg="white", bg="#1e1e2f").pack()
username_entry = tk.Entry(login_frame, width=25)
username_entry.pack(pady=5)

tk.Label(login_frame, text="PIN:", fg="white", bg="#1e1e2f").pack()
pin_entry = tk.Entry(login_frame, show="*", width=25)
pin_entry.pack(pady=5)

login_btn = tk.Button(
    login_frame,
    text="Login",
    command=login,
    bg="#4CAF50",
    fg="white",
    width=20
)
login_btn.pack(pady=20)

login_frame.pack()


# ------------------------------
# ATM Menu Frame
# ------------------------------

atm_frame = tk.Frame(root, bg="#1e1e2f")

menu_label = tk.Label(
    atm_frame,
    text="ATM Menu",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#1e1e2f"
)
menu_label.pack(pady=20)

amount_entry = tk.Entry(atm_frame, width=25)
amount_entry.pack(pady=10)

withdraw_btn = tk.Button(
    atm_frame,
    text=menu_options[0],
    command=withdraw,
    width=20,
    bg="#f39c12"
)
withdraw_btn.pack(pady=5)

deposit_btn = tk.Button(
    atm_frame,
    text=menu_options[1],
    command=deposit,
    width=20,
    bg="#3498db"
)
deposit_btn.pack(pady=5)

balance_btn = tk.Button(
    atm_frame,
    text=menu_options[2],
    command=check_balance,
    width=20,
    bg="#9b59b6"
)
balance_btn.pack(pady=5)

exit_btn = tk.Button(
    atm_frame,
    text=menu_options[3],
    command=logout,
    width=20,
    bg="#e74c3c"
)
exit_btn.pack(pady=20)


# ------------------------------
# Run App
# ------------------------------
root.mainloop()