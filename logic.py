from database import DatabaseManager  # Import our database handler
from datetime import datetime, timedelta

class TrackerManager:
    """
    Handles all core business logic, calculations, and reporting for expenses and debts.
    It relies on the DatabaseManager for data persistence.
    """

    def __init__(self):
        """Initializes the connection to the database manager."""
        self.db = DatabaseManager() # Create an instance of our database class

    # --- 1. Expense Logging ---
    
    def log_expense(self, amount, category, date_str):
        """Passes expense data to the database for storage."""
        try:
            # We call the database method to insert the data
            expense_id = self.db.add_expense(amount, category, date_str)
            return f"Expense logged successfully with ID: {expense_id}"
        except Exception as e:
            return f"Error logging expense: {e}"

    # --- 2. Debt Management ---

    def log_debt(self, debt_type, person, amount, date_str):
        """Logs a new debt (Lend or Borrow)."""
        try:
            debt_id = self.db.add_debt(debt_type, person, amount, date_str)
            return f"Debt logged successfully with ID: {debt_id}"
        except Exception as e:
            return f"Error logging debt: {e}"

    def record_repayment(self, debt_id, payment_amount):
        """Records a payment and updates the debt balance."""
        try:
            new_balance = self.db.record_debt_payment(debt_id, payment_amount)
            
            if new_balance is None:
                return f"Error: Debt ID {debt_id} not found."
            
            if new_balance == 0:
                return f"Repayment successful. Debt ID {debt_id} is now fully paid off."
            else:
                return f"Repayment successful. Remaining balance for debt ID {debt_id}: ${new_balance:.2f}"
                
        except Exception as e:
            return f"Error recording payment: {e}"

    # --- 3. Reporting/Summary (The Core Logic) ---

    def get_weekly_expense_summary(self):
        """
        Calculates the total expenses for the last 7 days.
        This involves date calculation and data aggregation.
        """
        
        # 1. Determine the start date (7 days ago)
        # We calculate the date 7 days ago, then format it for the database query.
        seven_days_ago = datetime.now() - timedelta(days=7)
        start_date_str = seven_days_ago.strftime('%Y-%m-%d')

        # 2. Fetch the data using the database method
        # This returns a list of tuples: [(id, amount, category, date), ...]
        expenses = self.db.get_expenses_since(start_date_str)
        
        if not expenses:
            return "No expenses recorded in the last 7 days."

        # 3. Aggregate (Sum) the data in Python
        total_expense = 0.0
        
        # A dictionary to track spending per category for detailed reporting
        category_breakdown = {}
        
        for expense in expenses:
            # The 'amount' is at index 1 in the tuple
            amount = expense[1]
            category = expense[2]
            
            total_expense += amount
            
            # Aggregate by category
            category_breakdown[category] = category_breakdown.get(category, 0) + amount

        # 4. Format and return the final report
        report = [
            f"--- 📊 Weekly Expense Summary (Since {start_date_str}) ---",
            f"**Total Spent:** ${total_expense:.2f}"
        ]
        
        report.append("\n**Category Breakdown:**")
        for category, amount in sorted(category_breakdown.items(), key=lambda item: item[1], reverse=True):
            report.append(f"  - {category}: ${amount:.2f}")

        return '\n'.join(report)

    def get_current_debt_status(self):
        """
        Calculates and displays the total money owed TO the user and BY the user.
        """
        
        # 1. Fetch all outstanding debts from the database
        # These are debts where current_balance > 0
        outstanding_debts = self.db.get_outstanding_debts()
        
        if not outstanding_debts:
            return "No outstanding debts recorded."
            
        # 2. Initialize totals
        total_owed_to_user = 0.0  # Money others owe me ('Lend' type)
        total_owed_by_user = 0.0  # Money I owe others ('Borrow' type)
        
        # 3. Process each debt
        for debt in outstanding_debts:
            # The 'debt_type' is at index 1, 'current_balance' is at index 4
            debt_type = debt[1]
            balance = debt[4]
            
            if debt_type == 'Lend':
                total_owed_to_user += balance
            elif debt_type == 'Borrow':
                total_owed_by_user += balance
                
        # 4. Format and return the final report
        report = [
            "--- 💰 Current Debt Status ---",
            f"**Total Money Owed TO You (Your Assets):** ${total_owed_to_user:.2f}",
            f"**Total Money Owed BY You (Your Liabilities):** ${total_owed_by_user:.2f}",
            "---"
        ]
        
        # Calculate the Net Position (Optional, but insightful!)
        net_position = total_owed_to_user - total_owed_by_user
        if net_position > 0:
            report.append(f"**Net Position:** You are owed a net total of **${abs(net_position):.2f}**.")
        elif net_position < 0:
            report.append(f"**Net Position:** You owe a net total of **${abs(net_position):.2f}**.")
        else:
            report.append("**Net Position:** All interpersonal debts are balanced!")

        return '\n'.join(report)
        
# Example of how the data looks:
# Expenses: (1, 15.50, 'Groceries', '2025-12-05')
# Debts: (1, 'Lend', 'Bob', 50.00, 30.00, '2025-12-01')