import sqlite3
import pandas as pd

DB_FILE = "cashbook.db"

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    """Creates the transactions table if it doesn't already exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            file_path TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_transaction(date, description, trans_type, amount, file_path=None):
    """Adds a new transaction to the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO transactions (date, description, type, amount, file_path) VALUES (?, ?, ?, ?, ?)",
        (date, description, trans_type, amount, file_path)
    )
    conn.commit()
    conn.close()

def get_transactions():
    """Fetches all transactions from the database and returns them as a DataFrame."""
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM transactions ORDER BY date DESC", conn)
    conn.close()
    return df

def get_financial_summary():
    """Calculates and returns the total income, total expenses, and current balance."""
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Received'")
    total_income = cursor.fetchone()[0] or 0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Payment'")
    total_expenses = cursor.fetchone()[0] or 0

    conn.close()

    balance = total_income - total_expenses
    return total_income, total_expenses, balance

# Initialize the database and table when the module is imported
create_table()
