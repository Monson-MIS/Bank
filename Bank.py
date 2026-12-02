import customtkinter as ctk
import os
import sqlite3
ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("blue") 
base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "bank.db")

def init_db(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            balance REAL DEFAULT 0.0
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            operation TEXT,
            amount REAL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    
    cursor.execute("SELECT * FROM users WHERE id = 1")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO users (name, balance) VALUES (?, ?)", ("Alice", 1000.0))
    
    conn.commit()
    conn.close()

def get_user_id(db_path, name):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE name = ?", (name,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

class BankAccountDB:
    def __init__(self, db_path, user_id):
        self.db_path = db_path
        self.user_id = user_id
        self.balance = self.load_balance()

    def deposit(self, amount):
        if amount <= 0:
            return False, "Deposit amount must be greater than zero."
    
        self.balance += amount
    
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET balance = ? WHERE id = ?", (self.balance, self.user_id))
        cursor.execute("INSERT INTO history (user_id, operation, amount) VALUES (?, ?, ?)", (self.user_id, "Deposit", amount))
    
        conn.commit()
        conn.close()
    
        return True, f"Deposit successful. Current balance: {self.balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be greater than zero."
    
        if self.balance < amount:
            return False, "Insufficient funds."
    
        self.balance -= amount
    
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET balance = ? WHERE id = ?", (self.balance, self.user_id))
        cursor.execute("INSERT INTO history (user_id, operation, amount) VALUES (?, ?, ?)", (self.user_id, "Withdrawal", amount))
    
        conn.commit()
        conn.close()
    
        return True, f"Withdrawal successful. Current balance: {self.balance}"
    
    def load_balance(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT balance FROM users WHERE id = ?", (self.user_id,))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else 0.0

    def show_history(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT operation, amount FROM history WHERE user_id = ?", (self.user_id,))
        rows = cursor.fetchall()
        conn.close()
    
        if not rows:
            return "No transactions yet."
    
        result = ""
        for op, amt in rows:
            result += f"{op}: {amt}\n"
        return result

login_window = ctk.CTk()
login_window.title("Login")
login_window.geometry("300x200")

name_entry = ctk.CTkEntry(login_window, placeholder_text="Enter your name")
name_entry.pack(pady=(20, 5))
error_label = ctk.CTkLabel(login_window, text="", text_color="red")
error_label.pack()

def attempt_login():
    error_label.configure(text="")
    name = name_entry.get()
    if not name:
        error_label.configure(text="Please enter a name")
        return
    user_id = get_user_id(db_path, name)
    if user_id:
        login_window.destroy()
        start_bank(user_id)
    else:
        error_label.configure(text="User not found!")

login_btn = ctk.CTkButton(login_window, text="Login", command=attempt_login)
login_btn.pack(pady=10)

def start_bank(user_id):
    global account, balance_label, amount_entry, root

    account = BankAccountDB(db_path, user_id)
    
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

init_db(db_path)
login_window.mainloop()
