import sqlite3
from datetime import datetime

# --- Configuration ---
DB_NAME = 'finance_data.db'

class DatabaseManager:
    """
    Manages the connection to the SQLite database and handles all CRUD operations
    for expenses and debts.
    """

    def __init__(self):
        """Initializes the database connection and ensures tables exist."""
        self.conn = None
        self.cursor = None
        self._connect()
        self._create_tables()

    def _connect(self):
        """Establishes the connection to the SQLite database file."""
        try:
            self.conn = sqlite3.connect(DB_NAME)
            self.cursor = self.conn.cursor()
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            # In a real app, you might want more robust error handling
            raise

    def _create_tables(self):
        """Creates the 'expenses' and 'debts' tables if they don't already exist."""
        
        # 1. Expenses Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)
        
        # 2. Debts Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS debts (
                id INTEGER PRIMARY KEY,
                debt_type TEXT NOT NULL,       -- 'Lend' or 'Borrow'
                person TEXT NOT NULL,
                initial_amount REAL NOT NULL,
                current_balance REAL NOT NULL, -- Updated when payments are made
                date TEXT NOT NULL
            )
        """)
        self.conn.commit()
        print(f"Database '{DB_NAME}' connected and tables checked/created successfully.")


    # --- 1. Expense Methods ---

    def add_expense(self, amount, category, date_str):
        """Inserts a new expense record."""
        # Note: date_str should be 'YYYY-MM-DD'
        self.cursor.execute(
            "INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
            (amount, category, date_str)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def get_all_expenses(self):
        """Retrieves all expense records."""
        self.cursor.execute("SELECT id, amount, category, date FROM expenses ORDER BY date DESC")
        return self.cursor.fetchall()
        
    def get_expenses_since(self, date_start):
        """Retrieves expenses recorded on or after a specified date."""
        self.cursor.execute(
            "SELECT id, amount, category, date FROM expenses WHERE date >= ? ORDER BY date DESC",
            (date_start,)
        )
        return self.cursor.fetchall()


    # --- 2. Debt Methods ---

    def add_debt(self, debt_type, person, initial_amount, date_str):
        """Inserts a new debt record. current_balance is initially the initial_amount."""
        self.cursor.execute(
            """INSERT INTO debts 
               (debt_type, person, initial_amount, current_balance, date) 
               VALUES (?, ?, ?, ?, ?)""",
            (debt_type, person, initial_amount, initial_amount, date_str)
        )
        self.conn.commit()
        return self.cursor.lastrowid
        
    def record_debt_payment(self, debt_id, payment_amount):
        """
        Updates the current_balance of a debt by subtracting the payment amount.
        Returns the new current balance.
        """
        # First, get the current balance
        self.cursor.execute(
            "SELECT current_balance FROM debts WHERE id = ?", 
            (debt_id,)
        )
        result = self.cursor.fetchone()
        
        if result is None:
            return None # Debt not found
            
        current_balance = result[0]
        new_balance = max(0, current_balance - payment_amount) # Balance can't go below zero
        
        # Update the balance
        self.cursor.execute(
            "UPDATE debts SET current_balance = ? WHERE id = ?",
            (new_balance, debt_id)
        )
        self.conn.commit()
        return new_balance

    def get_all_debts(self):
        """Retrieves all debt records."""
        self.cursor.execute(
            "SELECT id, debt_type, person, initial_amount, current_balance, date FROM debts ORDER BY date DESC"
        )
        return self.cursor.fetchall()

    def get_outstanding_debts(self):
        """Retrieves debts where the current_balance is greater than 0."""
        self.cursor.execute(
            """SELECT id, debt_type, person, initial_amount, current_balance, date 
               FROM debts WHERE current_balance > 0 ORDER BY date DESC"""
        )
        return self.cursor.fetchall()


    # --- 3. Cleanup ---
    
    def close(self):
        """Closes the database connection."""
        if self.conn:
            self.conn.close()

# Example usage (Optional - to test the DB setup):
if __name__ == '__main__':
    db = DatabaseManager()
    
    # Test Expense Addition
    exp_id = db.add_expense(15.50, 'Groceries', datetime.now().strftime('%Y-%m-%d'))
    print(f"\nAdded Expense ID: {exp_id}")
    
    # Test Debt Addition (Lend)
    debt_id = db.add_debt('Lend', 'Bob', 50.00, datetime.now().strftime('%Y-%m-%d'))
    print(f"Added Debt ID: {debt_id}")
    
    # Test Payment
    new_bal = db.record_debt_payment(debt_id, 20.00)
    print(f"Recorded $20 payment. New balance for debt {debt_id}: ${new_bal:.2f}")
    
    print("\nOutstanding Debts:")
    for debt in db.get_outstanding_debts():
        print(debt)
    
    db.close()