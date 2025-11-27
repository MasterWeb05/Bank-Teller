import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

# -------------------------------
# ACCOUNT DATA
# -------------------------------
PIN = "1234"
balance = 0.0
attempts = 0
transactions = []


# -------------------------------
# RECORD TRANSACTION FUNCTION
# -------------------------------
def add_transaction(t_type, amount):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    transactions.append([timestamp, t_type, amount])


# -------------------------------
#          LOGIN WINDOW
# -------------------------------
def login_screen():
    login = tk.Tk()
    login.title("Bank Teller Login")
    login.geometry("350x200")
    login.resizable(False, False)

    tk.Label(login, text="Enter PIN:", font=("Arial", 14)).pack(pady=10)

    pin_var = tk.StringVar()
    pin_entry = tk.Entry(login, textvariable=pin_var, font=("Arial", 14), show="*")
    pin_entry.pack()

    def validate_pin():
        nonlocal login
        global attempts

        user_pin = pin_var.get()

        if user_pin == PIN:
            login.destroy()
            main_menu()
        else:
            attempts += 1
            messagebox.showerror("Error", f"Incorrect PIN! Attempts left: {3 - attempts}")

            if attempts >= 3:
                messagebox.showerror("LOCKED", "Too many incorrect attempts.\nExiting system.")
                login.destroy()

    tk.Button(login, text="Login", font=("Arial", 12), width=10, command=validate_pin).pack(pady=15)

    login.mainloop()


# -------------------------------
#          MAIN MENU
# -------------------------------
def main_menu():
    menu = tk.Tk()
    menu.title("Bank Teller System")
    menu.geometry("400x350")
    menu.resizable(False, False)

    tk.Label(menu, text="BANK TELLER SYSTEM", font=("Arial", 18, "bold")).pack(pady=15)

    def open_deposit():
        menu.destroy()
        deposit_window()

    def open_withdraw():
        menu.destroy()
        withdraw_window()

    def open_balance():
        messagebox.showinfo("Balance", f"Current Balance: ₱{balance:.2f}")

    def open_transactions():
        menu.destroy()
        transactions_window()

    tk.Button(menu, text="Deposit", width=20, font=("Arial", 12), command=open_deposit).pack(pady=5)
    tk.Button(menu, text="Withdraw", width=20, font=("Arial", 12), command=open_withdraw).pack(pady=5)
    tk.Button(menu, text="Check Balance", width=20, font=("Arial", 12), command=open_balance).pack(pady=5)
    tk.Button(menu, text="View Transactions", width=20, font=("Arial", 12), command=open_transactions).pack(pady=5)

    tk.Button(menu, text="Exit", width=20, font=("Arial", 12), command=menu.destroy).pack(pady=20)

    menu.mainloop()


# -------------------------------
#          DEPOSIT WINDOW
# -------------------------------
def deposit_window():
    dep = tk.Tk()
    dep.title("Deposit")
    dep.geometry("350x250")

    tk.Label(dep, text="Enter deposit amount:", font=("Arial", 14)).pack(pady=15)

    amount_var = tk.StringVar()
    tk.Entry(dep, textvariable=amount_var, font=("Arial", 14)).pack()

    def deposit_money():
        global balance
        try:
            amount = float(amount_var.get())
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than zero.")
            else:
                balance += amount
                add_transaction("DEPOSIT", amount)
                messagebox.showinfo("Success", f"Deposited ₱{amount:.2f}")
                dep.destroy()
                main_menu()
        except:
            messagebox.showerror("Error", "Invalid amount.")

    tk.Button(dep, text="Deposit", font=("Arial", 12), command=deposit_money).pack(pady=20)

    dep.mainloop()


# -------------------------------
#         WITHDRAW WINDOW
# -------------------------------
def withdraw_window():
    wd = tk.Tk()
    wd.title("Withdraw")
    wd.geometry("350x250")

    tk.Label(wd, text="Enter withdrawal amount:", font=("Arial", 14)).pack(pady=15)

    amount_var = tk.StringVar()
    tk.Entry(wd, textvariable=amount_var, font=("Arial", 14)).pack()

    def withdraw_money():
        global balance
        try:
            amount = float(amount_var.get())
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than zero.")
            elif amount > balance:
                messagebox.showerror("Error", "Insufficient balance.")
            else:
                balance -= amount
                add_transaction("WITHDRAW", amount)
                messagebox.showinfo("Success", f"Withdrew ₱{amount:.2f}")
                wd.destroy()
                main_menu()
        except:
            messagebox.showerror("Error", "Invalid amount.")

    tk.Button(wd, text="Withdraw", font=("Arial", 12), command=withdraw_money).pack(pady=20)

    wd.mainloop()


# -------------------------------
#     TRANSACTIONS WINDOW
# -------------------------------
def transactions_window():
    win = tk.Tk()
    win.title("Transaction History")
    win.geometry("600x350")

    columns = ("timestamp", "type", "amount")
    tree = ttk.Treeview(win, columns=columns, show="headings")

    tree.heading("timestamp", text="Timestamp")
    tree.heading("type", text="Type")
    tree.heading("amount", text="Amount")

    tree.column("timestamp", width=180)
    tree.column("type", width=120)
    tree.column("amount", width=120)

    for t in transactions:
        tree.insert("", tk.END, values=(t[0], t[1], f"₱{t[2]:.2f}"))

    tree.pack(pady=20)

    tk.Button(win, text="Back", font=("Arial", 12), command=lambda: [win.destroy(), main_menu()]).pack()

    win.mainloop()


# -------------------------------
#        START APPLICATION
# -------------------------------
login_screen()
