# Pro Finance & Debt Tracker

## Overview
Welcome to the Pro Finance & Debt Tracker, a robust desktop application designed to streamline personal expense tracking and interpersonal debt management. This project demonstrates a clean Three-Tier Architecture, a modern Dark-Mode UI, and permanent data persistence.

## Project Architecture
This application is built using a professional 3-Tier Architecture, ensuring that the user interface, the business rules, and the data storage are completely separate. This makes the code easier to maintain and upgrade.

| Layer        | File                | Responsibility                                                                 |
|--------------|---------------------|-------------------------------------------------------------------------------|
| Presentation | gui_app_dark.py     | The modern CustomTkinter interface. Handles user input and visual output.     |
| Logic       | logic.py            | The TrackerManager. Performs calculations, date filtering, and debt balancing. |
| Data        | database.py         | The DatabaseManager. Communicates directly with SQLite3 to save and load data.|

## Key Features
- **Modern Dark Interface**: Built with CustomTkinter for a professional, high-end look with rounded corners and smooth transitions.
- **Expense Management**: Log daily spending with categorized entries and automated date stamping.
- **Interpersonal Debt Tracking**: Specialized system to track money lent to others and money borrowed from others.
- **Repayment System**: Unique debt ID system to record partial or full repayments, automatically updating your net balance.
- **Financial Intelligence**: Generates weekly spending summaries and calculates your Net Debt Position (total assets vs. total liabilities).

## Installation & Setup
1. **Prerequisites**: Ensure you have Python 3.8+ installed on your system.
2. **Install Dependencies**: This project uses the modern customtkinter library for the UI. Install it via your terminal:
   ```bash
   pip install customtkinter
   ```
3. **Folder Structure**: Ensure your files are organized as follows:
   ```plaintext
   finance_tracker/
   │── database.py        # Database Layer
   │── logic.py           # Logic Layer
   │── gui_app_dark.py    # Main GUI Application (Senior Version)
   │── main.py            # CLI Version (Alternative)
   └── finance_data.db    # Auto-generated SQLite Database
   ```

## How to Run
To launch the professional GUI version of the application, navigate to your project folder in the terminal and run:
```bash
python gui_app_dark.py
```
**Note**: On the first run, the system will automatically create finance_data.db. You don't need to manually set up any tables!

## Technical Highlights
- **Database**: Uses SQLite3, a serverless, zero-configuration SQL engine.
- **UI/UX**: Implements a tabbed navigation system and a secondary modal window for repayments to keep the workspace clean.
- **Data Aggregation**: Uses Python's datetime and timedelta modules to perform real-time financial reporting for the "Last 7 Days."