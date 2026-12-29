# Apna Bank – Bank Management System

## 1. Project Introduction

Apna Bank is a web-based Bank Management System developed to manage banking operations digitally. It allows users to create bank accounts, deposit money, withdraw money, transfer funds, and view transaction history.

The project uses Flask as the backend framework and PostgreSQL as the database.

## 2. Project Objectives

- Manage customer information.
- Create new bank accounts.
- Deposit and withdraw money.
- Transfer money between accounts.
- View account details and balances.
- Maintain transaction history.
- Close and reactivate accounts.
- Archive transaction records.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| HTML | Web page structure |
| CSS | Website styling |
| JavaScript | Frontend functionality |
| Python | Backend programming |
| Flask | Web framework |
| PostgreSQL | Database |
| pgAdmin | Database management |

## 4. Project Architecture

The system follows this architecture:

**Frontend → Flask Backend → PostgreSQL Database**

**PostgreSQL Database → Flask Backend → Frontend**

Flask handles communication between the frontend and the database.

## 5. Main Features

1. Dashboard
2. Create New Account
3. Deposit Money
4. Withdraw Money
5. Transfer Money
6. View All Accounts
7. Account Details
8. Transaction History
9. Search and Filter Transactions
10. Save Transaction Receipt
11. Close and Reactivate Account
12. Archive Transactions

## 6. Project Folder Structure

```text
Bank Management/
│
├── app.py
├── README.md
│
├── templates/
│   ├── index.html
│   ├── base.html
│   ├── dashboard.html
│   ├── create_account.html
│   ├── deposit.html
│   ├── withdraw.html
│   ├── transfer.html
│   ├── accounts.html
│   ├── account_details.html
│   ├── transactions.html
│   ├── customer_details.html
│   └── error.html
│
└── static/
    ├── style.css
    ├── script.js
    └── page.js
```

## 7. Database Information

**Database Name:** `bank_management_system`

**Database System:** PostgreSQL

Main database tables:

- Customers
- Accounts
- Transactions

## 8. How to Run the Project

1. Install Python.
2. Install Flask and psycopg2.
3. Install PostgreSQL.
4. Create the database `bank_management_system`.
5. Configure the database connection.
6. Open the project folder in VS Code.
7. Run the following command:

```bash
py app.py
```

8. Open the browser and visit:

```text
http://127.0.0.1:5000
```

## 9. Project Purpose

This project was developed as an academic project to demonstrate practical knowledge of web development, Python programming, Flask framework, database connectivity, and PostgreSQL.

## 10. Conclusion

Apna Bank provides a simple web-based platform for managing basic banking operations. It demonstrates how frontend technologies, backend programming, and database management work together in a web application.