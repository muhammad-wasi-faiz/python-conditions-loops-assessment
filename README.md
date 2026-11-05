# Python Conditions & Loops Assessment

## Project Overview
This repository contains two separate, console-based Python applications that solve real-world business problems while demonstrating core Python fundamentals: **conditional statements** and **loop structures**.

| File | Topic | Description |
|------|-------|-------------|
| `student_scholarship_system.py` | Conditional statements (`if`, `elif`, `else`) | Scholarship eligibility evaluator |
| `pharmacy_inventory_system.py` | Loops (`for`, `range()`, counters, accumulators) | Pharmacy inventory & sales manager |

```
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

---

## Application 1: Student Scholarship Eligibility System

Evaluates a student for a university scholarship.

**Inputs:** student name, academic marks (%), attendance (%), monthly family income (Rs.)

**Eligibility criteria**
- Marks >= 80%
- Attendance >= 85%
- Monthly family income <= Rs. 50,000

**Outcome**
- All criteria met and marks >= 90% -> **Full Scholarship**
- All criteria met and marks between 80% and 89.99% -> **Partial Scholarship**
- Otherwise -> **Not Eligible**, with every failed criterion listed as a reason

A complete evaluation report is printed, and the user may evaluate more students in the same run.

**Validation:** name must not be empty or contain digits; marks and attendance must be numbers between 0 and 100; income must be a non-negative number. Invalid entries are rejected and the question is repeated.

## Application 2: Smart Pharmacy Inventory & Sales Management System

Processes the day's medicine sales and updates stock.

**Workflow**
1. Ask how many medicines will be processed.
2. A `for` loop with `range()` handles each medicine.
3. For each: name, available stock, price per unit, quantity sold.
4. If quantity sold > stock, the sale is rejected; otherwise the sale amount and remaining stock are calculated.
5. A **low-stock warning** appears when remaining stock is below 10 units.
6. A revenue **accumulator** and several **counters** track totals.
7. A **final report** shows total medicines processed, total revenue and medicines requiring restocking.

**Validation:** medicine count must be a whole number >= 1; stock and quantity must be whole numbers >= 0; price must be a number > 0; names cannot be empty.

> Note: a medicine is counted as "requiring restocking" whenever its stock after processing is below 10, including medicines whose sale was rejected because of insufficient stock.

---

## Python Concepts & Techniques Used
- Variables, constants and meaningful naming
- `input()` and `print()` with f-string formatting (thousand separators, 2 decimals)
- Arithmetic operators (`*`, `-`) and comparison operators (`>=`, `<=`, `<`, `>`)
- Conditional statements: `if`, `elif`, `else`
- `for` loops with `range()` and `enumerate()`
- Conditions inside loops
- Counters (`successful_sales`, `restock_count`) and accumulators (`total_revenue`)
- `while True` loops for input re-prompting
- Input validation using `try` / `except ValueError`
- Functions to keep code organised and reusable
- Lists to store reasons and restock names
- Code comments and proper indentation

## How to Run
**Requirements:** Python 3.6 or newer.

```bash
# Clone the repository
git clone https://github.com/<your-username>/python-conditions-loops-assessment.git
cd python-conditions-loops-assessment

# Run Application 1
python student_scholarship_system.py

# Run Application 2
python pharmacy_inventory_system.py
```
(Use `python3` instead of `python` on macOS/Linux if required.)

---

## Sample Execution

### Application 1 - Full Scholarship
```
Enter student name: Ali Khan
Enter academic marks (0-100): 95
Enter attendance percentage (0-100): 90
Enter monthly family income (Rs.): 40000

====================================================
        SCHOLARSHIP EVALUATION REPORT
====================================================
Student Name        : Ali Khan
Academic Marks      : 95.00%   (required: >= 80%)
Attendance          : 90.00%   (required: >= 85%)
Monthly Family Inc. : Rs. 40,000.00   (required: <= Rs. 50,000)
----------------------------------------------------
Eligibility Status  : ELIGIBLE
Scholarship Awarded : Full Scholarship
Result: All eligibility conditions are satisfied. Congratulations!
====================================================
```

### Application 1 - Not Eligible
```
Enter student name: Bilal
Enter academic marks (0-100): 70
Enter attendance percentage (0-100): 60
Enter monthly family income (Rs.): 80000
...
Eligibility Status  : NOT ELIGIBLE
Scholarship Awarded : None
Reason(s) for ineligibility:
  1. Academic marks (70.00%) are below the required 80%.
  2. Attendance (60.00%) is below the required 85%.
  3. Monthly family income (Rs. 80,000.00) exceeds the limit of Rs. 50,000.
```

### Application 2 - Pharmacy Sales
```
How many different medicines to process? 3

--- Medicine 1 of 3 ---
Medicine name: Panadol
Available stock (units): 50
Price per unit (Rs.): 5.5
Quantity sold (units): 45
  ✓ Sale successful: 45 x Rs. 5.50 = Rs. 247.50
  Remaining stock of Panadol: 5 unit(s)
  ⚠ LOW STOCK WARNING: Panadol has only 5 unit(s) left. Restock needed!

--- Medicine 2 of 3 ---
Medicine name: Amoxil
Available stock (units): 20
Price per unit (Rs.): 30
Quantity sold (units): 25
  ✗ Sale rejected: only 20 unit(s) of Amoxil in stock, but 25 requested.

--- Medicine 3 of 3 ---
Medicine name: Brufen
Available stock (units): 100
Price per unit (Rs.): 8
Quantity sold (units): 20
  ✓ Sale successful: 20 x Rs. 8.00 = Rs. 160.00
  Remaining stock of Brufen: 80 unit(s)

========================================================
                  FINAL SALES REPORT
========================================================
Total medicines processed      : 3
Successful sales               : 2
Rejected sales (low stock)     : 1
Total pharmacy revenue         : Rs. 407.50
Medicines requiring restocking : 1
Restock list:
  1. Panadol
========================================================
```

## Test Scenarios Covered
| Program | Scenario | Expected result |
|---------|----------|-----------------|
| Scholarship | Marks 95, att. 90, income 40,000 | Full Scholarship |
| Scholarship | Marks 85, att. 88, income 30,000 | Partial Scholarship |
| Scholarship | Marks 70, att. 60, income 80,000 | Not eligible (3 reasons) |
| Scholarship | Letters / out-of-range values | Error shown, re-prompt |
| Pharmacy | Quantity <= stock | Sale processed, revenue updated |
| Pharmacy | Quantity > stock | Sale rejected, stock unchanged |
| Pharmacy | Remaining stock < 10 | Low-stock warning, restock counter +1 |
| Pharmacy | Negative / non-numeric input | Error shown, re-prompt |

## Author
Your Name - Your Student ID
