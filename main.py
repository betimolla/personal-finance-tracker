from logic import TrackerManager
from datetime import datetime

# --- Constants & Utilities ---

# Define valid categories for controlled input
EXPENSE_CATEGORIES = ['Food', 'Transport', 'Groceries', 'Rent', 'Utilities', 'Entertainment', 'Other']
DEBT_TYPES = ['Lend', 'Borrow']

def get_valid_date(prompt):
    """Helper function to get and validate a date input (YYYY-MM-DD)."""
    while True:
        date_str = input(prompt).strip()
        if not date_str:
            return datetime.now().strftime('%Y-%m-%d') # Default to today if empty
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return date_str
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-31).")

def get_valid_amount(prompt):
    """Helper function to get and validate a numerical amount."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount <= 0:
                print("Amount must be positive.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Please enter a number.")

def display_menu():
    """Displays the main menu options."""
    print("\n--- 💵 Personal Finance Tracker CLI ---")
    print("1. Log New Expense")
    print("2. Log New Debt (Lend/Borrow)")
    print("3. Record Debt Repayment")
    print("4. View Weekly Expense Summary")
    print("5. View Current Debt Status")
    print("6. Exit")
    print("--------------------------------------")

# --- Core Application Functions ---

def handle_log_expense(manager):
    """Handles the user input for logging an expense."""
    print("\n--- ✍️ Log New Expense ---")
    
    amount = get_valid_amount("Amount: $")
    
    # Prompt user to choose a category
    print("Categories:", ', '.join(EXPENSE_CATEGORIES))
    category = input("Category: ").strip()
    
    # Simple input validation for category
    if category not in EXPENSE_CATEGORIES:
        print(f"Warning: Category '{category}' is not standard. Proceeding anyway.")
        
    date_str = get_valid_date("Date (YYYY-MM-DD, leave blank for today): ")
    
    # Call the logic layer
    result = manager.log_expense(amount, category, date_str)
    print(f"\n[INFO] {result}")

def handle_log_debt(manager):
    """Handles the user input for logging a new debt transaction."""
    print("\n--- 🤝 Log New Debt ---")
    
    # Prompt user to choose debt type
    print("Debt Type Options: [Lend] (Owed TO you) or [Borrow] (Owed BY you)")
    while True:
        debt_type = input("Type (Lend/Borrow): ").strip().capitalize()
        if debt_type in DEBT_TYPES:
            break
        print("Invalid debt type. Please enter 'Lend' or 'Borrow'.")

    person = input("Person's Name: ").strip()
    amount = get_valid_amount("Initial Amount: $")
    date_str = get_valid_date("Date (YYYY-MM-DD, leave blank for today): ")
    
    # Call the logic layer
    result = manager.log_debt(debt_type, person, amount, date_str)
    print(f"\n[INFO] {result}")
    
def handle_record_repayment(manager):
    """Handles the recording of a payment against an existing debt."""
    print("\n--- 💸 Record Repayment ---")
    
    # Note: A real app would first display outstanding debts here!
    
    while True:
        try:
            debt_id = int(input("Enter the ID of the debt being repaid: ").strip())
            break
        except ValueError:
            print("Invalid ID. Please enter a number.")
            
    payment_amount = get_valid_amount("Amount of repayment: $")
    
    # Call the logic layer
    result = manager.record_repayment(debt_id, payment_amount)
    print(f"\n[INFO] {result}")

def handle_view_summary(manager):
    """Handles the display of the weekly expense summary."""
    print("\n" + manager.get_weekly_expense_summary())

def handle_view_debt_status(manager):
    """Handles the display of the current debt totals."""
    print("\n" + manager.get_current_debt_status())

# --- Main Loop ---

def main():
    """The main entry point of the application."""
    # Initialize the TrackerManager (which initializes the DatabaseManager)
    manager = TrackerManager()
    
    running = True
    while running:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        try:
            if choice == '1':
                handle_log_expense(manager)
            elif choice == '2':
                handle_log_debt(manager)
            elif choice == '3':
                handle_record_repayment(manager)
            elif choice == '4':
                handle_view_summary(manager)
            elif choice == '5':
                handle_view_debt_status(manager)
            elif choice == '6':
                print("\nGoodbye! Data saved in finance_data.db.")
                running = False
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except Exception as e:
            print(f"\n[CRITICAL ERROR] An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
