# 🏦 Python Banking Management System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python"/>
  <img src="https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql"/>
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Project-Beginner%20Mini%20Project-red?style=for-the-badge"/>
</p>

---

## 📌 About the Project

**Python Banking Management System** is a console-based banking application developed using **Python** and **MySQL**.

The project simulates the core functionalities of a banking system where users can create an account, log in securely, and perform basic banking operations such as checking balance, debiting, and crediting money.

This project was built to strengthen my understanding of:

* Python Programming
* MySQL Database Connectivity
* CRUD Operations
* User Authentication
* Database Management
* Program Flow & Validation

---

# ✨ Features

✅ User Registration

* Create a new account
* OTP verification using Python's `random` module
* Initial balance validation

---

✅ Secure Login

* Username & Password authentication
* Database credential verification
* Session-based user workflow

---

✅ Banking Operations

* 💰 Check Account Balance
* ➖ Debit Amount
* ➕ Credit Amount
* 🚪 Exit Session

---

✅ Database Operations

* INSERT
* SELECT
* UPDATE
* Commit Transactions

---

# 🛠️ Tech Stack

| Technology             | Purpose               |
| ---------------------- | --------------------- |
| Python                 | Core Programming      |
| MySQL                  | Database              |
| mysql-connector-python | Database Connectivity |
| Random Module          | OTP Generation        |

---

# 📂 Project Structure

```
📦 Banking-System
│
├── banking.py
├── README.md
└── account (MySQL Table)
```

---

# 🗄️ Database Schema

```sql
CREATE TABLE account(
    name VARCHAR(50),
    pass VARCHAR(50),
    bal INT
);
```

---

# 🚀 How to Run

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YourUsername/Banking-System.git
```

---

### 2️⃣ Install Dependency

```bash
pip install mysql-connector-python
```

---

### 3️⃣ Create MySQL Database

```sql
CREATE DATABASE bank;
```

---

### 4️⃣ Create Table

```sql
CREATE TABLE account(
    name VARCHAR(50),
    pass VARCHAR(50),
    bal INT
);
```

---

### 5️⃣ Update Database Credentials

Inside `banking.py`

```python
host="localhost"
user="root"
password="YOUR_PASSWORD"
database="bank"
```

---

### 6️⃣ Run

```bash
python banking.py
```

---

# 📸 Console Workflow

```
Welcome To Banking System

1. Login
2. Register

↓

Login

↓

Authentication

↓

Check Balance
Debit Money
Credit Money
Exit
```

---

# 📖 Concepts Implemented

✔ Python Variables

✔ Loops

✔ Conditional Statements

✔ Match Case

✔ Functions of MySQL Connector

✔ SQL Queries

✔ CRUD Operations

✔ Parameterized Queries

✔ Database Transactions

✔ User Authentication

✔ Session Workflow

✔ OTP Verification

---

# 🎯 Learning Outcomes

Through this project, I gained hands-on experience with:

* Connecting Python with MySQL
* Executing SQL queries using Python
* Performing CRUD operations
* Handling user authentication
* Updating records dynamically
* Managing transaction commits
* Building a menu-driven application
* Implementing basic banking workflows

---

# 🔮 Future Improvements

* PIN-based Authentication
* Account Number Generation
* Transaction History
* Fund Transfer
* Password Encryption
* Admin Dashboard
* GUI using Tkinter / CustomTkinter
* Web Version using Flask or Django
* Email OTP Verification
* Account Statement Generation

---

# 👨‍💻 Author

## Abhay Patil

**Software Engineering Student**

💻 Python Developer

☕ Java Developer

🗄 SQL Developer

🌐 Full Stack Web Developer

🔥 Firebase Enthusiast

---

## ⭐ If you found this project useful, don't forget to Star the repository!
