import customtkinter as ctk
from tkinter import messagebox
from logic import TrackerManager
from datetime import datetime

# --- Configuration ---
ctk.set_appearance_mode("Dark")  # Set the entire app to Dark Mode
ctk.set_default_color_theme("blue") # Set the default color theme

class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # 1. Setup Window
        self.title("Financer Manager -Finance & Debt Tracker")
        self.geometry("800x600")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Initialize the logic layer
        self.manager = TrackerManager()
        
        # 2. Setup Main Frame and Tabs
        self.create_main_layout()
        
    def create_main_layout(self):
        """Creates the frame for the navigation and content."""
        
        # Main Navigation Frame (Left side or Top, depending on layout)
        self.nav_frame = ctk.CTkFrame(self, corner_radius=10)
        self.nav_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.nav_frame.grid_columnconfigure(0, weight=1)
        self.nav_frame.grid_rowconfigure(1, weight=1) # The main content area gets the weight

        # Application Title Label
        ctk.CTkLabel(self.nav_frame, 
                     text="🚀  Finance & Debt Tracker", 
                     font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        # --- The Tabview (Content Area) ---
        self.tab_view = ctk.CTkTabview(self.nav_frame, corner_radius=10)
        self.tab_view.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        
        # Create Tabs
        self.tab_view.add("Log Expense")
        self.tab_view.add("Debt Management")
        self.tab_view.add("Reports")
        
        # Configure Tab Content
        self.setup_expense_tab(self.tab_view.tab("Log Expense"))
        self.setup_debt_tab(self.tab_view.tab("Debt Management"))
        self.setup_report_tab(self.tab_view.tab("Reports"))
        
    def setup_expense_tab(self, tab):
        """Builds the Log Expense tab UI."""
        tab.columnconfigure(1, weight=1)
        
        # Amount
        ctk.CTkLabel(tab, text="Amount ($):").grid(row=0, column=0, sticky="w", padx=10, pady=10)
        self.amount_entry = ctk.CTkEntry(tab)
        self.amount_entry.grid(row=0, column=1, sticky="ew", padx=10, pady=10)

        # Category
        ctk.CTkLabel(tab, text="Category:").grid(row=1, column=0, sticky="w", padx=10, pady=10)
        categories = ['Food', 'Transport', 'Groceries', 'Rent', 'Utilities', 'Entertainment', 'Other']
        self.category_box = ctk.CTkComboBox(tab, values=categories)
        self.category_box.set(categories[0])
        self.category_box.grid(row=1, column=1, sticky="ew", padx=10, pady=10)

        # Date
        ctk.CTkLabel(tab, text="Date (YYYY-MM-DD):").grid(row=2, column=0, sticky="w", padx=10, pady=10)
        self.date_entry = ctk.CTkEntry(tab)
        self.date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        self.date_entry.grid(row=2, column=1, sticky="ew", padx=10, pady=10)

        # Button
        btn = ctk.CTkButton(tab, text="✅ Save Expense", command=self.log_expense, fg_color="#4CAF50", hover_color="#5CB85C")
        btn.grid(row=3, column=0, columnspan=2, pady=20, padx=10, sticky="ew")

    def setup_debt_tab(self, tab):
        """Builds the Debt Management tab UI."""
        tab.columnconfigure(1, weight=1)
        
        # Type (Lend/Borrow)
        ctk.CTkLabel(tab, text="Debt Type:").grid(row=0, column=0, sticky="w", padx=10, pady=10)
        self.debt_type_box = ctk.CTkComboBox(tab, values=["Lend", "Borrow"])
        self.debt_type_box.set("Lend")
        self.debt_type_box.grid(row=0, column=1, sticky="ew", padx=10, pady=10)

        # Person
        ctk.CTkLabel(tab, text="Person Name:").grid(row=1, column=0, sticky="w", padx=10, pady=10)
        self.person_entry = ctk.CTkEntry(tab)
        self.person_entry.grid(row=1, column=1, sticky="ew", padx=10, pady=10)

        # Amount
        ctk.CTkLabel(tab, text="Amount ($):").grid(row=2, column=0, sticky="w", padx=10, pady=10)
        self.debt_amount_entry = ctk.CTkEntry(tab)
        self.debt_amount_entry.grid(row=2, column=1, sticky="ew", padx=10, pady=10)
        
        # --- Frame for Log Debt and Record Repayment ---
        action_frame = ctk.CTkFrame(tab, fg_color="transparent")
        action_frame.grid(row=3, column=0, columnspan=2, pady=20, sticky="ew")
        action_frame.columnconfigure(0, weight=1)
        action_frame.columnconfigure(1, weight=1)
        
        ctk.CTkButton(action_frame, text="Log New Debt", command=self.log_debt).grid(row=0, column=0, padx=10, sticky="ew")
        ctk.CTkButton(action_frame, text="Record Repayment", command=self.setup_repayment_window).grid(row=0, column=1, padx=10, sticky="ew")

    def setup_repayment_window(self):
        """Opens a secondary window for repayment, keeping the UI clean."""
        self.repay_window = ctk.CTkToplevel(self)
        self.repay_window.title("Record Repayment")
        self.repay_window.geometry("350x200")
        self.repay_window.transient(self) # Makes sure it stays on top

        # Repayment ID
        ctk.CTkLabel(self.repay_window, text="Debt ID to Repay:").pack(pady=(20, 5), padx=20)
        self.repay_id_entry = ctk.CTkEntry(self.repay_window)
        self.repay_id_entry.pack(fill="x", padx=20)

        # Repayment Amount
        ctk.CTkLabel(self.repay_window, text="Payment Amount ($):").pack(pady=(10, 5), padx=20)
        self.repay_amount_entry = ctk.CTkEntry(self.repay_window)
        self.repay_amount_entry.pack(fill="x", padx=20)
        
        # Button
        ctk.CTkButton(self.repay_window, text="Submit Payment", command=self.record_repayment).pack(pady=20)


    def setup_report_tab(self, tab):
        """Builds the Reports tab UI and the main output area."""
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(1, weight=1)
        
        # Report Buttons
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        ctk.CTkButton(button_frame, text="Show Weekly Summary 📈", command=self.show_summary).grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(button_frame, text="Show Debt Status 🤝", command=self.show_debts).grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        # The Output Text Box (using CTkTextbox for the dark theme look)
        self.report_text = ctk.CTkTextbox(tab, 
                                          wrap="word", 
                                          font=("Consolas", 12), 
                                          corner_radius=10,
                                          fg_color=("#EBEBEB", "#2B2B2B")) # Light/Dark color compatibility
        
        self.report_text.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        
        # Show initial debt status on load for the report tab
        self.show_debts() 
        
    # --- ACTION FUNCTIONS (The Logic Connectors - Identical to previous file, adapted for CTk message boxes) ---
    
    def log_expense(self):
        amt = self.amount_entry.get()
        cat = self.category_box.get()
        date = self.date_entry.get()
        try:
            amt_float = float(amt)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a number!")
            return
        result_msg = self.manager.log_expense(amt_float, cat, date)
        messagebox.showinfo("Success", result_msg)
        self.display_output(result_msg)

    def log_debt(self):
        dtype = self.debt_type_box.get()
        person = self.person_entry.get()
        amt = self.debt_amount_entry.get()
        try:
            amt_float = float(amt)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a number!")
            return
        date = datetime.now().strftime('%Y-%m-%d')
        result_msg = self.manager.log_debt(dtype, person, amt_float, date)
        messagebox.showinfo("Success", result_msg)
        self.display_output(result_msg)

    def record_repayment(self):
        try:
            debt_id = int(self.repay_id_entry.get())
            payment_amount = float(self.repay_amount_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for ID and Amount.")
            return

        result_msg = self.manager.record_repayment(debt_id, payment_amount)
        messagebox.showinfo("Payment Result", result_msg)
        self.repay_window.destroy() # Close the secondary window after submission
        self.show_debts() # Refresh the debt status report

    def show_summary(self):
        report = self.manager.get_weekly_expense_summary()
        self.display_output(report)

    def show_debts(self):
        report = self.manager.get_current_debt_status()
        self.display_output(report)

    def display_output(self, text):
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", text)

if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()