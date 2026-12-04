# 🏦 Desktop Bank Account Simulator (GUI + SQLite)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-1f6aa5)
![Database](https://img.shields.io/badge/Database-SQLite3-003B57?logo=sqlite&logoColor=white)

A modern desktop banking application built with Python, **CustomTkinter**, and **SQLite**. 

This project evolved from a basic CLI script into a full GUI application demonstrating **Object-Oriented Programming (OOP)**, relational database design, user authentication, and event-driven interface programming.

---

## ✨ Features

- **User Authentication:** Dedicated login window that validates users against the SQLite database before granting access to the account.
- **Modern GUI:** Clean, responsive interface built with `CustomTkinter` that automatically adapts to your OS theme (Light/Dark mode).
- **Deposit & Withdraw:** Real-time balance updates with input validation (blocking negative amounts, non-numeric strings, and overdrafts).
- **Transaction History:** Dedicated pop-up window displaying a full log of deposits and withdrawals fetched directly from the database.
- **SQLite Persistence:** Automatically initializes `bank.db` on the first run with two relational tables (`users` and `history`) and a default test user.

---

## 🛠 Tech Stack

- **Language:** Python 3
- **GUI Framework:** CustomTkinter
- **Database:** SQLite3 (built-in `sqlite3` module)
- **Utilities:** Built-in `os` module for cross-platform path resolution

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Monson-MIS/Bank.git
cd Bank
```

### 2. Install dependencies
This project requires `customtkinter` for the graphical interface:
```bash
pip install customtkinter
```

### 3. Run the application
```bash
python Bank.py
```
*(Note: On macOS or Linux, you may need to use `python3 Bank.py`)*

### 🔑 Default Test Account
On the first launch, the database is automatically created with a pre-configured user so you can test the app right away:
- **Username:** `Alice`
- **Starting Balance:** `1000.0`

---

## 📂 Project Structure

```text
Bank/
├── bank.db             # SQLite database (auto-generated on the first run)
├── Bank.py             # Main application (DB logic, OOP backend, and GUI)
└── README.md           # Project documentation
```

---

## 🗄 Database Schema

The application manages two linked tables inside `bank.db`:
- **`users`**: Stores `id` (Primary Key), `name`, and `balance`.
- **`history`**: Stores `id` (Primary Key), `user_id` (Foreign Key), `operation` (`Deposit` / `Withdrawal`), and `amount`.

---

## 🗺 Roadmap (Future Improvements)

- [ ] Add user registration (Sign Up) directly from the login screen.
- [ ] Add password/PIN hashing for secure authentication.
- [ ] Record timestamps for every transaction in the `history` table.
- [ ] Refactor code into separate modules (`database.py`, `gui.py`, `models.py`).

---

## 🤝 Feedback & Contributions

This project was built while practicing Python, OOP, GUI development, and SQL databases. Any constructive feedback, code review tips, or feature ideas are welcome in the **Issues** tab!
