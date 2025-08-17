# Expense Tracker (Python)

## Author
**Arasa Chandra Kiruthik M G**  
Amrita Vishwa Vidyapeetam, Chennai Campus  

---

## Problem Statement
Keeping track of daily expenses manually is time-consuming and prone to errors.  
A lightweight digital solution is needed to record, view, and manage expenses efficiently.  

---

## Solution
This Python-based Expense Tracker allows users to:  
- Input expense details (date, category, amount, description)  
- Save expenses into a CSV file for easy storage and analysis  

---

## Code Example
```python
import csv
from datetime import datetime

def add_expense(date, category, amount, description):
    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

# Example usage
add_expense(datetime.now().date(), "Food", 250, "Lunch at canteen")
add_expense(datetime.now().date(), "Transport", 50, "Bus fare")

print("Expenses recorded successfully!")
```

---

## How to Run
1. Clone or download this repository  
2. Run the script using:  
   ```bash
   python expense_tracker.py
   ```
3. Expenses will be stored in `expenses.csv`  

---

## Conclusion
This project demonstrates basic skills in Python programming, file handling, and problem-solving through a practical real-world use case.
