
from flask import Flask, render_template, jsonify, request
import psycopg2
from psycopg2.extras import RealDictCursor
import os

app = Flask(__name__)


# PostgreSQL Database Connection
def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="bank_management_system",
        user="postgres",
        password=os.getenv("DB_PASSWORD", "DB_PASSWORD"),
        port="5432"
    )


@app.route("/")
def home():
    return render_template("index.html")


# ==========================================
# HTML PAGE ROUTES
# ==========================================

# DASHBOARD PAGE
@app.route("/dashboard")
def dashboard_page():
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT COUNT(*) FROM customers")
        total_customers = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM accounts")
        total_accounts = cur.fetchone()[0]

        cur.execute("SELECT COALESCE(SUM(balance), 0) FROM accounts")
        total_balance = float(cur.fetchone()[0])

        cur.execute("SELECT COUNT(*) FROM transactions")
        total_transactions = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM branches")
        total_branches = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM employees")
        total_employees = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM loans")
        total_loans = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM cards")
        total_cards = cur.fetchone()[0]

        return render_template(
            "dashboard.html",
            total_customers=total_customers,
            total_accounts=total_accounts,
            total_balance=total_balance,
            total_transactions=total_transactions,
            total_branches=total_branches,
            total_employees=total_employees,
            total_loans=total_loans,
            total_cards=total_cards
        )

    finally:
        cur.close()
        conn.close()


# CREATE ACCOUNT PAGE
@app.route("/create-account-page")
def create_account_page():
    return render_template("create_account.html")


# DEPOSIT PAGE
@app.route("/deposit-page")
def deposit_page():
    return render_template("deposit.html")


# WITHDRAW PAGE
@app.route("/withdraw-page")
def withdraw_page():
    return render_template("withdraw.html")


# TRANSFER PAGE
@app.route("/transfer-page")
def transfer_page():
    return render_template("transfer.html")


# ALL ACCOUNTS PAGE
# Note: Existing /accounts API is kept unchanged.
@app.route("/accounts-page")
def accounts_page():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    try:
        cur.execute("""
            SELECT
                a.acc_no,
                c.full_name AS name,
                a.type,
                a.balance,
                a.status
            FROM accounts a
            JOIN customers c
                ON a.customer_id = c.customer_id
            ORDER BY a.acc_no
        """)

        accounts = cur.fetchall()

        return render_template(
            "accounts.html",
            accounts=accounts
        )

    finally:
        cur.close()
        conn.close()


# SINGLE ACCOUNT DETAILS PAGE
@app.route("/account-details/<int:acc_no>")
def account_details_page(acc_no):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    try:
        cur.execute("""
            SELECT
                a.acc_no,
                c.customer_id,
                c.full_name AS name,
                c.phone,
                a.type,
                a.balance,
                a.status
            FROM accounts a
            JOIN customers c
                ON a.customer_id = c.customer_id
            WHERE a.acc_no = %s
        """, (acc_no,))

        account = cur.fetchone()

        if not account:
            return render_template(
                "error.html",
                message="Account not found."
            ), 404

        return render_template(
            "account_details.html",
            account=account
        )

    finally:
        cur.close()
        conn.close()


# TRANSACTION HISTORY PAGE
# Note: Existing /transactions API is kept unchanged.
@app.route("/transactions-page")
def transactions_page():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    try:
        account_no = request.args.get("account", type=int)

        if account_no:
            cur.execute("""
                SELECT *
                FROM transactions
                WHERE COALESCE(is_hidden, FALSE) = FALSE
                AND (acc_no = %s OR to_acc_no = %s)
                ORDER BY txn_id DESC
            """, (account_no, account_no))
        else:
            cur.execute("""
                SELECT *
                FROM transactions
                WHERE COALESCE(is_hidden, FALSE) = FALSE
                ORDER BY txn_id DESC
            """)

        transactions = cur.fetchall()

        return render_template(
            "transactions.html",
            transactions=transactions,
            account_no=account_no
        )

    finally:
        cur.close()
        conn.close()

# CUSTOMER DETAILS PAGE
@app.route("/customer-details/<int:customer_id>")
def customer_details_page(customer_id):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    try:
        cur.execute("""
            SELECT
                customer_id,
                full_name,
                cnic,
                phone
            FROM customers
            WHERE customer_id = %s
        """, (customer_id,))

        customer = cur.fetchone()

        if not customer:
            return render_template(
                "error.html",
                message="Customer not found."
            ), 404

        return render_template(
            "customer_details.html",
            customer=customer
        )

    finally:
        cur.close()
        conn.close()


# GENERAL ERROR PAGE
@app.route("/error-page")
def error_page():
    message = request.args.get(
        "message",
        "Something went wrong."
    )

    return render_template(
        "error.html",
        message=message
    )


@app.route("/test-db")
def test_db():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"message": "Database Connected Successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# GET ALL ACCOUNTS
@app.route("/accounts")
def get_accounts():
    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                a.acc_no,
                c.full_name,
                a.type,
                a.balance,
                a.status,
                c.cnic,
                c.phone
            FROM accounts a
            JOIN customers c
            ON a.customer_id = c.customer_id
            ORDER BY a.acc_no
        """)

        rows = cur.fetchall()

        accounts = []

        for row in rows:
            accounts.append({
                "acc_no": row[0],
                "name": row[1],
                "type": row[2],
                "balance": float(row[3]),
                "status": row[4],
                "cnic" : row[5],
                "phone" : row[6]
            })

        return jsonify(accounts)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# GET VISIBLE TRANSACTIONS
@app.route("/transactions")
def get_transactions():
    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute("""
            SELECT
                txn_id,
                acc_no,
                txn_type,
                amount,
                to_acc_no,
                created_at
            FROM transactions
            WHERE COALESCE(is_hidden, FALSE) = FALSE
            ORDER BY txn_id DESC
        """)

        transactions = cur.fetchall()

        for t in transactions:
            t["amount"] = float(t["amount"])
            t["created_at"] = str(t["created_at"])

        return jsonify(transactions)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# CREATE ACCOUNT
@app.route("/create", methods=["POST"])
def create_account():
    data = request.get_json() or {}

    name = data.get("name")
    cnic = data.get("cnic")
    phone = data.get("phone")
    acc_type = data.get("type")
    amount = data.get("amount")

    if not name or not cnic or not phone or not acc_type:
        return jsonify({"error": "All fields are required"}), 400

    conn = None
    cur = None

    try:
        amount = float(amount)

        if amount <= 0:
            return jsonify({
                "error": "Amount must be greater than zero"
            }), 400

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO customers (full_name, cnic, phone)
            VALUES (%s, %s, %s)
            RETURNING customer_id
        """, (name, cnic, phone))

        customer_id = cur.fetchone()[0]

        cur.execute("""
            SELECT COALESCE(MAX(acc_no), 1000) + 1
            FROM accounts
        """)

        acc_no = cur.fetchone()[0]

        cur.execute("""
            INSERT INTO accounts
            (acc_no, customer_id, type, balance, status)
            VALUES (%s, %s, %s, %s, 'Active')
        """, (acc_no, customer_id, acc_type, amount))

        cur.execute("""
            INSERT INTO transactions
            (acc_no, txn_type, amount)
            VALUES (%s, %s, %s)
        """, (acc_no, "New Account", amount))

        conn.commit()

        return jsonify({
            "message": "Account created successfully",
            "accNo": acc_no
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# DEPOSIT
@app.route("/deposit", methods=["POST"])
def deposit():
    data = request.get_json() or {}

    acc_no = data.get("acc_no")
    amount = data.get("amount")

    conn = None
    cur = None

    try:
        amount = float(amount)

        if amount <= 0:
            return jsonify({
                "error": "Amount must be greater than zero"
            }), 400

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            UPDATE accounts
            SET balance = balance + %s
            WHERE acc_no = %s
            AND status = 'Active'
            RETURNING acc_no
        """, (amount, acc_no))

        result = cur.fetchone()

        if not result:
            conn.rollback()
            return jsonify({
                "error": "Account not found or account is closed"
            }), 400

        cur.execute("""
            INSERT INTO transactions
            (acc_no, txn_type, amount)
            VALUES (%s, %s, %s)
        """, (acc_no, "Deposit", amount))

        conn.commit()

        return jsonify({
            "message": "Deposit successful",
            "acc_no": acc_no,
            "amount": amount
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# WITHDRAW
@app.route("/withdraw", methods=["POST"])
def withdraw():
    data = request.get_json() or {}

    acc_no = data.get("acc_no")
    amount = data.get("amount")

    conn = None
    cur = None

    try:
        amount = float(amount)

        if amount <= 0:
            return jsonify({
                "error": "Amount must be greater than zero"
            }), 400

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            UPDATE accounts
            SET balance = balance - %s
            WHERE acc_no = %s
            AND status = 'Active'
            AND balance >= %s
            RETURNING acc_no
        """, (amount, acc_no, amount))

        result = cur.fetchone()

        if not result:
            conn.rollback()
            return jsonify({
                "error": "Account not found, closed, or insufficient balance"
            }), 400

        cur.execute("""
            INSERT INTO transactions
            (acc_no, txn_type, amount)
            VALUES (%s, %s, %s)
        """, (acc_no, "Withdraw", amount))

        conn.commit()

        return jsonify({
            "message": "Withdraw successful",
            "acc_no": acc_no,
            "amount": amount
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# TRANSFER
@app.route("/transfer", methods=["POST"])
def transfer():
    data = request.get_json() or {}

    from_acc = data.get("from")
    to_acc = data.get("to")
    amount = data.get("amount")

    conn = None
    cur = None

    try:
        amount = float(amount)

        if amount <= 0:
            return jsonify({
                "error": "Amount must be greater than zero"
            }), 400

        if from_acc == to_acc:
            return jsonify({
                "error": "Cannot transfer to same account"
            }), 400

        conn = get_db_connection()
        cur = conn.cursor()

        # Dono accounts ko lock karo aur status check karo
        cur.execute("""
            SELECT acc_no, balance, status
            FROM accounts
            WHERE acc_no IN (%s, %s)
            ORDER BY acc_no
            FOR UPDATE
        """, (from_acc, to_acc))

        rows = cur.fetchall()

        if len(rows) != 2:
            conn.rollback()
            return jsonify({
                "error": "Account not found"
            }), 404

        accounts = {
            row[0]: {
                "balance": float(row[1]),
                "status": row[2]
            }
            for row in rows
        }

        if (accounts[from_acc]["status"] != "Active"
                or accounts[to_acc]["status"] != "Active"):
            conn.rollback()
            return jsonify({
                "error": "Both accounts must be Active"
            }), 400

        if accounts[from_acc]["balance"] < amount:
            conn.rollback()
            return jsonify({
                "error": "Insufficient balance"
            }), 400

        # Sender se amount minus
        cur.execute("""
            UPDATE accounts
            SET balance = balance - %s
            WHERE acc_no = %s
            AND status = 'Active'
        """, (amount, from_acc))

        # Receiver mein amount plus
        cur.execute("""
            UPDATE accounts
            SET balance = balance + %s
            WHERE acc_no = %s
            AND status = 'Active'
        """, (amount, to_acc))

        # Transaction history
        cur.execute("""
            INSERT INTO transactions
            (acc_no, txn_type, amount, to_acc_no)
            VALUES (%s, %s, %s, %s)
        """, (from_acc, "Transfer", amount, to_acc))

        conn.commit()

        return jsonify({
            "message": "Transfer successful",
            "from": from_acc,
            "to": to_acc,
            "amount": amount
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# PERMANENT DELETE ACCOUNT
@app.route("/delete-account/<int:acc_no>", methods=["DELETE"])
def delete_account(acc_no):
    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT customer_id
            FROM accounts
            WHERE acc_no = %s
            FOR UPDATE
        """, (acc_no,))

        result = cur.fetchone()

        if not result:
            return jsonify({
                "error": "Account not found"
            }), 404

        customer_id = result[0]

        # Account aur uski transactions delete hongi
        cur.execute("""
            DELETE FROM accounts
            WHERE acc_no = %s
        """, (acc_no,))

        cur.execute("""
            SELECT COUNT(*)
            FROM accounts
            WHERE customer_id = %s
        """, (customer_id,))

        remaining_accounts = cur.fetchone()[0]

        # Agar customer ka koi account nahi bacha
        if remaining_accounts == 0:
            cur.execute("""
                DELETE FROM customers
                WHERE customer_id = %s
            """, (customer_id,))

        conn.commit()

        return jsonify({
            "message": "Account permanently deleted",
            "acc_no": acc_no
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

# ARCHIVE TRANSACTION
@app.route("/archive-transaction/<int:txn_id>", methods=["POST"])
def archive_transaction(txn_id):

    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            UPDATE transactions
            SET is_hidden = TRUE
            WHERE txn_id = %s
            AND COALESCE(is_hidden, FALSE) = FALSE
            RETURNING txn_id
        """, (txn_id,))

        result = cur.fetchone()

        if not result:
            conn.rollback()
            return jsonify({
                "error": "Transaction not found"
            }), 404

        conn.commit()

        return jsonify({
            "message": "Transaction archived successfully"
        })

    except Exception as e:
        if conn:
            conn.rollback()

        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

# CLOSE ACCOUNT
@app.route("/close-account/<int:acc_no>", methods=["PUT"])
def close_account(acc_no):
    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            UPDATE accounts
            SET status = 'Closed'
            WHERE acc_no = %s
            AND status = 'Active'
            RETURNING acc_no
        """, (acc_no,))

        result = cur.fetchone()

        if not result:
            conn.rollback()
            return jsonify({
                "error": "Account not found or already closed"
            }), 404

        conn.commit()

        return jsonify({
            "message": "Account closed successfully",
            "acc_no": acc_no
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# REACTIVATE ACCOUNT
@app.route("/reactivate-account/<int:acc_no>", methods=["PUT"])
def reactivate_account(acc_no):
    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            UPDATE accounts
            SET status = 'Active'
            WHERE acc_no = %s
            AND status = 'Closed'
            RETURNING acc_no
        """, (acc_no,))

        result = cur.fetchone()

        if not result:
            conn.rollback()
            return jsonify({
                "error": "Account not found or already active"
            }), 404

        conn.commit()

        return jsonify({
            "message": "Account reactivated successfully",
            "acc_no": acc_no
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# UPDATE CUSTOMER INFORMATION
@app.route("/update-customer/<int:acc_no>", methods=["PUT"])
def update_customer(acc_no):
    data = request.get_json() or {}

    name = data.get("name")
    cnic = data.get("cnic")
    phone = data.get("phone")

    if not name or not cnic or not phone:
        return jsonify({
            "error": "All fields are required"
        }), 400

    conn = None
    cur = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT customer_id
            FROM accounts
            WHERE acc_no = %s
        """, (acc_no,))

        result = cur.fetchone()

        if not result:
            return jsonify({
                "error": "Account not found"
            }), 404

        customer_id = result[0]

        cur.execute("""
            UPDATE customers
            SET full_name = %s,
                cnic = %s,
                phone = %s
            WHERE customer_id = %s
        """, (name, cnic, phone, customer_id))

        conn.commit()

        return jsonify({
            "message": "Customer information updated successfully"
        })

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()



# ==========================================
# NEW TABLES: BRANCHES, EMPLOYEES, LOANS, CARDS
# ==========================================

# BRANCHES: GET ALL + ADD NEW
@app.route("/branches", methods=["GET", "POST"])
def branches_api():
    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == "POST":
            data = request.get_json() or {}
            branch_name = data.get("branch_name")
            city = data.get("city")
            address = data.get("address")
            phone = data.get("phone")

            if not branch_name:
                return jsonify({"error": "Branch name is required"}), 400

            cur.execute("""
                INSERT INTO branches (branch_name, city, address, phone)
                VALUES (%s, %s, %s, %s)
                RETURNING *
            """, (branch_name, city, address, phone))
            row = cur.fetchone()
            conn.commit()
            return jsonify({"message": "Branch added successfully", "branch": dict(row)}), 201

        cur.execute("SELECT * FROM branches ORDER BY branch_id")
        return jsonify([dict(row) for row in cur.fetchall()])

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# EMPLOYEES: GET ALL + ADD NEW
@app.route("/employees", methods=["GET", "POST"])
def employees_api():
    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == "POST":
            data = request.get_json() or {}
            branch_id = data.get("branch_id")
            full_name = data.get("full_name")
            designation = data.get("designation")
            phone = data.get("phone")
            email = data.get("email")

            if not branch_id or not full_name:
                return jsonify({"error": "Branch ID and employee name are required"}), 400

            cur.execute("""
                INSERT INTO employees
                    (branch_id, full_name, designation, phone, email)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING *
            """, (branch_id, full_name, designation, phone, email))
            row = cur.fetchone()
            conn.commit()
            result = dict(row)
            result["hire_date"] = str(result["hire_date"]) if result.get("hire_date") else None
            return jsonify({"message": "Employee added successfully", "employee": result}), 201

        cur.execute("""
            SELECT e.*, b.branch_name
            FROM employees e
            LEFT JOIN branches b ON b.branch_id = e.branch_id
            ORDER BY e.employee_id
        """)
        rows = cur.fetchall()
        result = []
        for row in rows:
            item = dict(row)
            item["hire_date"] = str(item["hire_date"]) if item.get("hire_date") else None
            result.append(item)
        return jsonify(result)

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# LOANS: GET ALL + ADD NEW
@app.route("/loans", methods=["GET", "POST"])
def loans_api():
    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == "POST":
            data = request.get_json() or {}
            customer_id = data.get("customer_id")
            employee_id = data.get("employee_id")
            loan_amount = data.get("loan_amount")
            interest_rate = data.get("interest_rate", 0)
            duration_months = data.get("duration_months")
            status = data.get("status", "Pending")

            if not customer_id or not loan_amount:
                return jsonify({"error": "Customer ID and loan amount are required"}), 400

            cur.execute("""
                INSERT INTO loans
                    (customer_id, employee_id, loan_amount, interest_rate,
                     duration_months, status)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING *
            """, (customer_id, employee_id, loan_amount, interest_rate,
                  duration_months, status))
            row = cur.fetchone()
            conn.commit()
            result = dict(row)
            for field in ("loan_amount", "interest_rate"):
                if result.get(field) is not None:
                    result[field] = float(result[field])
            result["loan_date"] = str(result["loan_date"]) if result.get("loan_date") else None
            return jsonify({"message": "Loan added successfully", "loan": result}), 201

        cur.execute("""
            SELECT l.*, c.full_name AS customer_name, e.full_name AS employee_name
            FROM loans l
            LEFT JOIN customers c ON c.customer_id = l.customer_id
            LEFT JOIN employees e ON e.employee_id = l.employee_id
            ORDER BY l.loan_id
        """)
        rows = cur.fetchall()
        result = []
        for row in rows:
            item = dict(row)
            for field in ("loan_amount", "interest_rate"):
                if item.get(field) is not None:
                    item[field] = float(item[field])
            item["loan_date"] = str(item["loan_date"]) if item.get("loan_date") else None
            result.append(item)
        return jsonify(result)

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# CARDS: GET ALL + ADD NEW
@app.route("/cards", methods=["GET", "POST"])
def cards_api():
    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == "POST":
            data = request.get_json() or {}
            acc_no = data.get("acc_no")
            card_type = data.get("card_type", "Debit")
            last_four_digits = data.get("last_four_digits")
            expiry_date = data.get("expiry_date")
            status = data.get("status", "Active")

            if not acc_no or not last_four_digits or len(str(last_four_digits)) != 4:
                return jsonify({"error": "Account number and exactly 4 demo digits are required"}), 400

            cur.execute("""
                INSERT INTO cards
                    (acc_no, card_type, last_four_digits, expiry_date, status)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING *
            """, (acc_no, card_type, str(last_four_digits), expiry_date, status))
            row = cur.fetchone()
            conn.commit()
            result = dict(row)
            for field in ("issue_date", "expiry_date"):
                result[field] = str(result[field]) if result.get(field) else None
            return jsonify({"message": "Card added successfully", "card": result}), 201

        cur.execute("""
            SELECT cd.*, a.type AS account_type
            FROM cards cd
            LEFT JOIN accounts a ON a.acc_no = cd.acc_no
            ORDER BY cd.card_id
        """)
        rows = cur.fetchall()
        result = []
        for row in rows:
            item = dict(row)
            for field in ("issue_date", "expiry_date"):
                item[field] = str(item[field]) if item.get(field) else None
            result.append(item)
        return jsonify(result)

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()



# ==========================================
# CRUD + DETAILS + CLOSE FOR NEW TABLES
# ==========================================
# Allowed columns are explicitly listed to prevent unsafe SQL identifiers.
NEW_TABLE_CONFIG = {
    "branches": {
        "pk": "branch_id",
        "columns": ["branch_name", "city", "address", "phone"],
        "required": ["branch_name"],
    },
    "employees": {
        "pk": "employee_id",
        "columns": ["branch_id", "full_name", "designation", "phone", "email"],
        "required": ["full_name"],
    },
    "loans": {
        "pk": "loan_id",
        "columns": ["customer_id", "employee_id", "loan_amount", "interest_rate", "duration_months", "status"],
        "required": ["customer_id", "loan_amount"],
    },
    "cards": {
        "pk": "card_id",
        "columns": ["acc_no", "card_type", "last_four_digits", "expiry_date", "status"],
        "required": ["acc_no", "card_type", "last_four_digits"],
    },
}


def serialize_new_table_row(row):
    result = dict(row)
    for key, value in list(result.items()):
        if value is not None and hasattr(value, "isoformat"):
            result[key] = value.isoformat()
        elif value is not None and key in ("loan_amount", "interest_rate"):
            result[key] = float(value)
    return result


@app.route("/api/<table_name>/<int:record_id>", methods=["GET", "PUT", "DELETE"])
def new_table_record_api(table_name, record_id):
    config = NEW_TABLE_CONFIG.get(table_name)
    if not config:
        return jsonify({"error": "Unknown table"}), 404

    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        pk = config["pk"]

        if request.method == "GET":
            cur.execute(f"SELECT * FROM {table_name} WHERE {pk} = %s", (record_id,))
            row = cur.fetchone()
            if not row:
                return jsonify({"error": "Record not found"}), 404
            return jsonify(serialize_new_table_row(row))

        if request.method == "DELETE":
            cur.execute(f"DELETE FROM {table_name} WHERE {pk} = %s RETURNING {pk}", (record_id,))
            deleted = cur.fetchone()
            if not deleted:
                conn.rollback()
                return jsonify({"error": "Record not found"}), 404
            conn.commit()
            return jsonify({"message": "Record permanently deleted", "id": record_id})

        data = request.get_json() or {}
        fields = [field for field in config["columns"] if field in data]
        if not fields:
            return jsonify({"error": "No valid fields supplied"}), 400
        for field in config["required"]:
            if field in data and (data[field] is None or str(data[field]).strip() == ""):
                return jsonify({"error": field + " is required"}), 400
        if table_name == "cards" and "last_four_digits" in data:
            digits = str(data["last_four_digits"])
            if len(digits) != 4 or not digits.isdigit():
                return jsonify({"error": "Enter exactly 4 demo digits"}), 400

        assignments = ", ".join(f"{field} = %s" for field in fields)
        values = [data[field] for field in fields] + [record_id]
        cur.execute(
            f"UPDATE {table_name} SET {assignments} WHERE {pk} = %s RETURNING *",
            values,
        )
        row = cur.fetchone()
        if not row:
            conn.rollback()
            return jsonify({"error": "Record not found"}), 404
        conn.commit()
        return jsonify({"message": "Record updated successfully", "record": serialize_new_table_row(row)})

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


@app.route("/api/<table_name>/<int:record_id>/close", methods=["PUT"])
def close_new_table_record(table_name, record_id):
    config = NEW_TABLE_CONFIG.get(table_name)
    if not config:
        return jsonify({"error": "Unknown table"}), 404
    if table_name not in ("branches", "employees", "loans", "cards"):
        return jsonify({"error": "Close is not supported"}), 400

    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        pk = config["pk"]
        cur.execute(
            f"UPDATE {table_name} SET status = 'Closed' WHERE {pk} = %s RETURNING {pk}",
            (record_id,),
        )
        row = cur.fetchone()
        if not row:
            conn.rollback()
            return jsonify({"error": "Record not found"}), 404
        conn.commit()
        return jsonify({"message": "Record closed successfully", "id": record_id})
    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(debug=True, port=5000)
