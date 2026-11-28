import customtkinter as ctk
import os
ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("blue") 
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "data", "balance.txt")
history_path = os.path.join(base_dir, "data", "history.txt")

class BankAccount:
    def __init__(self, file_path, history_path):
        self.file_path = file_path
        self.history_path = history_path
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        self.balance = self.load_balance()

    def deposit(self, amount):
        if amount <= 0:
            return False, "Deposit amount must be greater than zero."
        self.balance += amount
        self.add_to_history(f"Deposit: + {amount}")
        self.save_balance()
        return True, f"Deposit successful. Current balance: {self.balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be greater than zero."
        if self.balance < amount:
            return False, "Insufficient funds."
        self.balance -= amount
        self.add_to_history(f"Withdrawal: - {amount}")
        self.save_balance()
        return True, f"Withdrawal successful. Current balance: {self.balance}"

    def show_balance(self):
        return f"Current balance: {self.balance}"

    def load_balance(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return float(f.read())
        except (FileNotFoundError, ValueError):
            return 1000.0
        

    def save_balance(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            f.write(str(self.balance))

    def add_to_history(self, operation_text):
        with open(self.history_path, "a", encoding="utf-8") as f:
            f.write(operation_text + "\n")

    def show_history(self):
        try:
            with open(self.history_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return "\nTransaction history is empty."

account = BankAccount(file_path, history_path)

def handle_deposit():
    amount_str = amount_entry.get()
    
    try:
        amount = float(amount_str)
    except ValueError:
        balance_label.configure(text="Error: enter a number!")
        return
    
    success, message = account.deposit(amount)
    
    if success:
        balance_label.configure(text=f"Balance: {account.balance}")
        amount_entry.delete(0, ctk.END) 
    else:
        balance_label.configure(text=message)

def handle_withdraw():
    amount_str = amount_entry.get()
    try:
        amount = float(amount_str)
    except ValueError:
        balance_label.configure(text="Error: enter a number!")
        return
        
    success, message = account.withdraw(amount)
    
    if success:
        balance_label.configure(text=f"Balance: {account.balance}")
        amount_entry.delete(0, ctk.END)
    else:
        balance_label.configure(text=message)

def handle_history():
    history_text = account.show_history()
    history_window = ctk.CTkToplevel(root)
    history_window.title("Transaction History")
    history_window.geometry("300x400")
    
    text = ctk.CTkTextbox(history_window, font=("Consolas", 14))
    text.pack(fill="both", expand=True, padx=10, pady=10)
    text.insert("0.0", history_text)
    text.configure(state="disabled") 

root = ctk.CTk() 
root.title("My bank")
root.geometry("350x450")

title_label = ctk.CTkLabel(root, text="Personal Account", font=("Arial", 24, "bold"))
title_label.pack(pady=(20, 10))

balance_label = ctk.CTkLabel(root, text=f"Balance: {account.balance}", font=("Arial", 20, "bold"), text_color="#2e7d32")
balance_label.pack(pady=10)

amount_entry = ctk.CTkEntry(root, font=("Arial", 16), justify="center", placeholder_text="Enter amount")
amount_entry.pack(pady=10, padx=20, fill="x")

button_frame = ctk.CTkFrame(root, fg_color="transparent")
button_frame.pack(pady=10)

deposit_btn = ctk.CTkButton(button_frame, text="Deposit", command=handle_deposit, fg_color="#4caf50", hover_color="#388e3c")
deposit_btn.grid(row=0, column=0, padx=10)

withdraw_btn = ctk.CTkButton(button_frame, text="Withdraw", command=handle_withdraw, fg_color="#f44336", hover_color="#d32f2f")
withdraw_btn.grid(row=0, column=1, padx=10)

history_btn = ctk.CTkButton(root, text="History", command=handle_history, fg_color="#2196f3", hover_color="#1976d2")
history_btn.pack(pady=10, padx=20, fill="x")

exit_btn = ctk.CTkButton(root, text="Exit", command=root.destroy, fg_color="#607d8b", hover_color="#455a64")
exit_btn.pack(pady=20, padx=20, fill="x")

root.mainloop()
