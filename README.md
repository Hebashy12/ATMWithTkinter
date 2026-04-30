# Python ATM System 🏧

A simple and user-friendly ATM simulation built with Python and Tkinter.
This project was created to demonstrate core Python programming concepts such as:

* Dictionaries
* Lists
* Tuples
* Functions
* GUI development with Tkinter
* Input validation and error handling

---

## 📌 Project Overview

The Python ATM System simulates a real ATM experience where multiple users can securely log in using a username and PIN, then perform common banking operations through an easy-to-use graphical interface.

### Features:

* Secure login system
* Multiple user accounts
* Withdraw money
* Deposit money
* Check account balance
* View transaction history
* Invalid login protection without closing the app
* Clean and simple GUI

---

## 👥 Default Users for Testing

You can test the system using these sample accounts:

| Username | PIN  | Balance |
| -------- | ---- | ------- |
| mohamed  | 1234 | 5000    |
| sara     | 5678 | 3000    |
| ali      | 0000 | 7000    |

---

## 🛠 Technologies Used

* **Python 3**
* **Tkinter (GUI Library)**

---

## 📂 Data Structures Used

### Dictionary

Used to store user account information:

```python
users = {
    "mohamed": {
        "pin": "1234",
        "balance": 5000,
        "transactions": []
    }
}
```
