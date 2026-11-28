<p align="center"><img src="assets/banner.svg" alt="Python Conditions and Loops Assessment banner" width="100%"></p>

# Python Conditions & Loops Assessment

Two separate console programs written in Python: a **scholarship eligibility checker** that uses conditional statements, and a **pharmacy inventory and sales manager** that uses loops, counters and an accumulator.

## Project Overview

| Task | File | Topic | What it does |
|------|------|-------|--------------|
| 1 | `student_scholarship_system.py` | Conditional statements (`if`, `elif`, `else`) | Checks a student's marks, attendance and family income and awards a Full or Partial Scholarship, or lists every reason for rejection |
| 2 | `pharmacy_inventory_system.py` | Loops (`for`, `range()`, counters, accumulators) | Processes medicine sales, updates stock, warns about low stock and prints a final sales report |

<p align="center"><img src="assets/overview.svg" alt="Overview of both tasks" width="100%"></p>

## Folder Structure

```
python-conditions-loops-assessment/
├── assets/
│   ├── banner.svg
│   ├── overview.svg
│   ├── pharmacy_flow.svg
│   ├── scholarship_flow.svg
│   └── uml_diagram.svg
├── pharmacy_inventory_system.py
├── README.md
└── student_scholarship_system.py
```

The brief requires the two `.py` files and `README.md`. The `assets/` folder only holds the images used in this README and does not change the required structure.

---

## Task 1: Student Scholarship Eligibility System

**File:** `student_scholarship_system.py` | **Topic:** conditional statements

The program asks for a student's name, marks, attendance and monthly family income, validates each value, applies the three eligibility rules, and prints a full evaluation report. It then asks whether to evaluate another student. All rule values are constants at the top of the file. The scholarship level is chosen in `evaluate_student()` with `if / elif / else`.

### Rules

- Academic marks must be at least **80%**.
- Attendance must be at least **85%**.
- Monthly family income must be **Rs. 50,000 or less**.
- All three met and marks **90% or more**: **Full Scholarship**.
- All three met and marks from 80% up to just below 90% (80 to 89.99): **Partial Scholarship**.
- Any rule failed: **Not eligible**, with one reason for each failed rule.

### Program Flow

<p align="center"><img src="assets/scholarship_flow.svg" alt="Flow chart of the scholarship program" width="720"></p>

### Code Methods Description

| Method or section | Purpose |
|-------------------|---------|
| Constants (`MIN_MARKS`, `FULL_SCHOLARSHIP_MARKS`, `MIN_ATTENDANCE`, `MAX_MONTHLY_INCOME`, `PERCENT_MIN`, `PERCENT_MAX`, `DECIMAL_PLACES`, `REPORT_WIDTH`) | Keep every rule and setting in one place, so the logic has no magic numbers |
| `read_name()` | Asks for the name until it is not empty, has no digits and uses only letters, spaces, `.`, `'` and `-` |
| `read_number(prompt, minimum, maximum=None)` | Asks for a number inside the given limits and returns it rounded to 2 decimals |
| `read_yes_no(prompt)` | Asks until the answer is `y`, `yes`, `n` or `no`; returns `True` or `False` |
| `evaluate_student(marks, attendance, income)` | Tests the three rules, collects one reason per failed rule, then uses `if / elif / else` to pick the scholarship; returns `(scholarship, reasons)` |
| `print_report(name, marks, attendance, income, scholarship, reasons)` | Prints the evaluation report with PASS or FAIL for each rule, and the result or all reasons |
| `main()` | Repeats: read inputs, evaluate, print the report, ask whether to continue |
| `if __name__ == "__main__"` block | Starts `main()` and ends cleanly on Ctrl+C or when input ends |

### Input Validation

| Input | Accepted | Rejected (error shown, question repeated) |
|-------|----------|-------------------------------------------|
| Name | Letters, spaces, `.`, `'`, `-` | Empty, contains digits, contains other symbols |
| Marks, attendance | Number from 0 to 100 | Text, `nan`, `inf`, below 0, above 100 |
| Monthly income | Number of 0 or more | Text, `nan`, `inf`, below 0 |
| Another student? | `y`, `yes`, `n`, `no` (any letter case) | Anything else |

Numbers are rounded to 2 decimals and commas are ignored, so `25,000` is read as 25000.

### Expected Results

| Situation | Result |
|-----------|--------|
| Marks 90 or more, attendance 85 or more, income 50,000 or less | Full Scholarship |
| Marks 80 to 89.99, attendance 85 or more, income 50,000 or less | Partial Scholarship |
| One, two or three rules failed | NOT ELIGIBLE with one reason per failed rule |
| Invalid value typed | Error message, same question again |

---

## Task 2: Smart Pharmacy Inventory & Sales Management System

**File:** `pharmacy_inventory_system.py` | **Topic:** loops, counters and accumulators

The program asks how many medicines to process, then a `for` loop with `range()` handles each one: it reads the details, checks the stock, calculates the sale, shows the remaining stock and warns when stock is low. A final report summarises the day.

### Rules

- A sale is accepted only if the quantity sold is **not more than** the available stock.
- Sale amount = quantity sold x price per unit.
- Remaining stock = available stock - quantity sold.
- If remaining stock is **below 10 units**, a low-stock warning is shown and the medicine is counted for restocking.
- `total_revenue` is an accumulator; `successful_sales`, `rejected_sales` and `restock_count` are counters.
- A rejected sale leaves the stock unchanged. If that unchanged stock is below 10, the medicine is still counted for restocking.

### Program Flow

<p align="center"><img src="assets/pharmacy_flow.svg" alt="Flow chart of the pharmacy program" width="720"></p>

### Code Methods Description

| Method or section | Purpose |
|-------------------|---------|
| Constants (`LOW_STOCK_LIMIT`, `PRICE_DECIMALS`, `REPORT_WIDTH`) | Hold the low-stock limit, price rounding and report width |
| `read_name(prompt)` | Asks for a medicine name until it is not empty |
| `read_whole_number(prompt, minimum)` | Asks for a whole number that is at least `minimum` |
| `read_price(prompt)` | Asks for a price above 0 and returns it rounded to 2 decimals |
| `read_medicine_details(number, total)` | Collects name, stock, price and quantity sold for one medicine and returns them as a tuple |
| `print_final_report(...)` | Prints total medicines processed, successful and rejected sales, total revenue, restock count and the restock list |
| `main()` | Sets the accumulator and counters to zero, runs the `for` loop, and applies the stock check, the sale calculation and the low-stock check on every pass |
| `if __name__ == "__main__"` block | Starts `main()` and ends cleanly on Ctrl+C or when input ends |

### Input Validation

| Input | Accepted | Rejected (error shown, question repeated) |
|-------|----------|-------------------------------------------|
| Number of medicines | Whole number, 1 or more | Text, decimals, 0, negatives |
| Medicine name | Any non-empty text | Empty |
| Available stock | Whole number, 0 or more | Text, decimals, negatives |
| Price per unit | Number above 0 | Text, `nan`, `inf`, 0, negatives |
| Quantity sold | Whole number, 1 or more | Text, decimals, 0, negatives |

### Expected Results

| Situation | Result |
|-----------|--------|
| Quantity is not more than stock | `[OK]` sale amount shown, revenue and `successful_sales` updated, remaining stock shown |
| Quantity is more than stock | `[REJECTED]`, stock unchanged, `rejected_sales` +1 |
| Remaining stock below 10 | `[WARNING]`, `restock_count` +1, name added to the restock list |
| Remaining stock 10 or more | No warning |
| After the loop | Final report with the totals and the restock list |

---

## UML Diagram

I chose a **module diagram** because both programs are procedural (no classes), so it shows each file, its constants, its functions and the `«calls»` and `«uses»` relations between them.

<p align="center"><img src="assets/uml_diagram.svg" alt="Module diagram of both Python files" width="100%"></p>

## Concepts and Techniques Used

- Variables and `UPPER_CASE` constants instead of magic numbers
- `input()` and `print()` with f-string formatting (thousand separators, 2 decimals)
- Arithmetic operators (`*`, `-`, `+=`, `-=`) and `round()`
- Comparison operators (`>=`, `<=`, `<`, `>`)
- Conditional statements: `if`, `elif`, `else`
- Conditions inside loops (stock check and low-stock check)
- `for` loop with `range()`, and `enumerate()` for numbered lists
- Counters (`successful_sales`, `rejected_sales`, `restock_count`) and an accumulator (`total_revenue`)
- `while True` loops that repeat a question until the answer is valid
- Input validation with `try` / `except ValueError` and `math.isfinite()`
- Functions with parameters and return values, tuple return and unpacking
- Lists (`reasons`, `restock_list`)
- `if __name__ == "__main__"` and handling of `KeyboardInterrupt` and `EOFError`
- Comments and docstrings, consistent indentation

## How to Run

**Requirements:** Python 3.6 or newer (f-strings are used). No extra packages. Tested with Python 3.12.

```bash
# 1. Clone the repository
git clone https://github.com/muhammadwasifaiz/python-conditions-loops-assessment.git
cd python-conditions-loops-assessment

# 2. Run Task 1
python student_scholarship_system.py

# 3. Run Task 2
python pharmacy_inventory_system.py
```

| System | Task 1 | Task 2 |
|--------|--------|--------|
| macOS / Linux | `python3 student_scholarship_system.py` | `python3 pharmacy_inventory_system.py` |
| Windows (launcher) | `py student_scholarship_system.py` | `py pharmacy_inventory_system.py` |

## Sample Execution

All samples below are real runs. The text after each prompt is what was typed.

### Task 1: Full Scholarship (success)

```text
=== Student Scholarship Eligibility System ===

Enter student name: Ali Khan
Enter academic marks (0-100): 95
Enter attendance percentage (0-100): 90
Enter monthly family income (Rs.): 40000

====================================================
           SCHOLARSHIP EVALUATION REPORT
====================================================
Student Name        : Ali Khan
Academic Marks      : 95.00%  (need >= 80%)  [PASS]
Attendance          : 90.00%  (need >= 85%)  [PASS]
Monthly Family Inc. : Rs. 40,000.00  (need <= Rs. 50,000)  [PASS]
----------------------------------------------------
Eligibility Status  : ELIGIBLE
Scholarship Awarded : Full Scholarship
Result: all eligibility conditions are satisfied.
====================================================

Evaluate another student? (y/n): n
Thank you. Goodbye!
```

### Task 1: Not eligible, three rules fail (failure)

```text
=== Student Scholarship Eligibility System ===

Enter student name: Bilal
Enter academic marks (0-100): 70
Enter attendance percentage (0-100): 60
Enter monthly family income (Rs.): 80000

====================================================
           SCHOLARSHIP EVALUATION REPORT
====================================================
Student Name        : Bilal
Academic Marks      : 70.00%  (need >= 80%)  [FAIL]
Attendance          : 60.00%  (need >= 85%)  [FAIL]
Monthly Family Inc. : Rs. 80,000.00  (need <= Rs. 50,000)  [FAIL]
----------------------------------------------------
Eligibility Status  : NOT ELIGIBLE
Scholarship Awarded : None
Reason(s) for ineligibility:
  1. Academic marks (70.00%) are below the required 80%.
  2. Attendance (60.00%) is below the required 85%.
  3. Monthly family income (Rs. 80,000.00) exceeds the limit of Rs. 50,000.
====================================================

Evaluate another student? (y/n): n
Thank you. Goodbye!
```

### Task 1: Invalid input is rejected (edge case)

```text
=== Student Scholarship Eligibility System ===

Enter student name: 
  Error: the name cannot be empty.
Enter student name: Ali123
  Error: the name cannot contain digits.
Enter student name: A@li
  Error: use only letters, spaces, '.', ''' and '-'.
Enter student name: Zain Ul-Abideen
Enter academic marks (0-100): abc
  Error: please enter a number such as 85 or 85.5.
Enter academic marks (0-100): -5
  Error: the value cannot be less than 0.
Enter academic marks (0-100): 101
  Error: the value cannot be more than 100.
Enter academic marks (0-100): nan
  Error: please enter a real number.
Enter academic marks (0-100): 92
Enter attendance percentage (0-100): 
  Error: please enter a number such as 85 or 85.5.
Enter attendance percentage (0-100): 90
Enter monthly family income (Rs.): -100
  Error: the value cannot be less than 0.
Enter monthly family income (Rs.): forty
  Error: please enter a number such as 85 or 85.5.
Enter monthly family income (Rs.): 25,000

====================================================
           SCHOLARSHIP EVALUATION REPORT
====================================================
Student Name        : Zain Ul-Abideen
Academic Marks      : 92.00%  (need >= 80%)  [PASS]
Attendance          : 90.00%  (need >= 85%)  [PASS]
Monthly Family Inc. : Rs. 25,000.00  (need <= Rs. 50,000)  [PASS]
----------------------------------------------------
Eligibility Status  : ELIGIBLE
Scholarship Awarded : Full Scholarship
Result: all eligibility conditions are satisfied.
====================================================

Evaluate another student? (y/n): n
Thank you. Goodbye!
```

### Task 2: One sale with a low-stock warning, one rejected sale, one normal sale

```text
=== Smart Pharmacy Inventory & Sales Management System ===

How many different medicines to process? 3

--- Medicine 1 of 3 ---
Medicine name: Panadol
Available stock (units): 50
Price per unit (Rs.): 5.5
Quantity sold (units): 45
  [OK] Sale successful: 45 x Rs. 5.50 = Rs. 247.50
  Remaining stock of Panadol: 5 unit(s)
  [WARNING] Low stock: Panadol has only 5 unit(s) left. Restock needed!

--- Medicine 2 of 3 ---
Medicine name: Amoxil
Available stock (units): 20
Price per unit (Rs.): 30
Quantity sold (units): 25
  [REJECTED] Only 20 unit(s) of Amoxil in stock, but 25 requested.
  Remaining stock of Amoxil: 20 unit(s) (unchanged)

--- Medicine 3 of 3 ---
Medicine name: Brufen
Available stock (units): 100
Price per unit (Rs.): 8
Quantity sold (units): 20
  [OK] Sale successful: 20 x Rs. 8.00 = Rs. 160.00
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

### Task 2: Invalid input is rejected (edge case)

```text
=== Smart Pharmacy Inventory & Sales Management System ===

How many different medicines to process? x
  Error: please enter a whole number such as 25.
How many different medicines to process? 1

--- Medicine 1 of 1 ---
Medicine name: Zinc
Available stock (units): -5
  Error: the value must be at least 0.
Available stock (units): 20
Price per unit (Rs.): 0
  Error: the price must be greater than 0.
Price per unit (Rs.): 4.5
Quantity sold (units): 3
  [OK] Sale successful: 3 x Rs. 4.50 = Rs. 13.50
  Remaining stock of Zinc: 17 unit(s)

========================================================
                   FINAL SALES REPORT
========================================================
Total medicines processed      : 1
Successful sales               : 1
Rejected sales (low stock)     : 0
Total pharmacy revenue         : Rs. 13.50
Medicines requiring restocking : 0
========================================================
```

### Task 2: Boundary, remaining stock 10 and 9

```text
=== Smart Pharmacy Inventory & Sales Management System ===

How many different medicines to process? 2

--- Medicine 1 of 2 ---
Medicine name: Aspirin
Available stock (units): 30
Price per unit (Rs.): 4
Quantity sold (units): 20
  [OK] Sale successful: 20 x Rs. 4.00 = Rs. 80.00
  Remaining stock of Aspirin: 10 unit(s)

--- Medicine 2 of 2 ---
Medicine name: Vitamin C
Available stock (units): 30
Price per unit (Rs.): 6
Quantity sold (units): 21
  [OK] Sale successful: 21 x Rs. 6.00 = Rs. 126.00
  Remaining stock of Vitamin C: 9 unit(s)
  [WARNING] Low stock: Vitamin C has only 9 unit(s) left. Restock needed!

========================================================
                   FINAL SALES REPORT
========================================================
Total medicines processed      : 2
Successful sales               : 2
Rejected sales (low stock)     : 0
Total pharmacy revenue         : Rs. 206.00
Medicines requiring restocking : 1
Restock list:
  1. Vitamin C
========================================================
```

## Test Cases

Each case was run with the inputs shown and the output was checked against the expected result. All 24 cases passed.

### Task 1: Student Scholarship Eligibility System

| # | Scenario | Inputs (in order) | Expected result |
|---|----------|-------------------|-----------------|
| 1 | Full scholarship (all rules met, marks >= 90) | `Ali Khan, 95, 90, 40000` | ELIGIBLE, Full Scholarship |
| 2 | Partial scholarship (marks 80-89) | `Sara Ahmed, 85, 88, 30000` | ELIGIBLE, Partial Scholarship |
| 3 | Boundary: every rule exactly at its limit | `Hina Malik, 80, 85, 50000` | Partial Scholarship (80, 85 and 50,000 are all accepted) |
| 4 | Boundary: marks exactly 90 | `Usman Tariq, 90, 85, 50000` | Full Scholarship (exactly 90 counts as Full) |
| 5 | Boundary: marks 89.99 stays Partial | `Maryam Iqbal, 89.99, 95, 20000` | Partial Scholarship; marks shown as 89.99% |
| 6 | Only marks fail (79.99) | `Zara Noor, 79.99, 95, 20000` | NOT ELIGIBLE, one reason: marks below 80% |
| 7 | Only attendance fails (84.99) | `Hamza Raza, 92, 84.99, 20000` | NOT ELIGIBLE, one reason: attendance below 85% |
| 8 | Only income fails (50000.01) | `Ayesha Khan, 92, 92, 50000.01` | NOT ELIGIBLE, one reason: income exceeds Rs. 50,000 |
| 9 | All three rules fail together | `Bilal, 70, 60, 80000` | NOT ELIGIBLE, three reasons listed |
| 10 | Two rules fail (marks and income) | `Noman Ali, 75, 90, 65000` | NOT ELIGIBLE, two reasons (marks and income) |
| 11 | Invalid entries are rejected, then valid ones accepted | `empty name, Ali123, A@li, Zain Ul-Abideen; abc, -5, 101, nan, 92; empty, 90; -100, forty, 25,000` | An error for each bad value and the question repeats; then Full Scholarship for Zain Ul-Abideen, income Rs. 25,000.00 |
| 12 | Two students in one run, invalid y/n answer | `Ali Khan, 95, 90, 40000; maybe; y; Bilal, 70, 60, 80000; n` | Error for `maybe`; two reports (Full, then NOT ELIGIBLE); Goodbye |
| 13 | Input ends in the middle of a run | `Ali Khan, 95, then no more input` | `Input ended. Program stopped.` and no report |

### Task 2: Smart Pharmacy Inventory & Sales Management System

| # | Scenario | Inputs (in order) | Expected result |
|---|----------|-------------------|-----------------|
| 1 | Mixed day: sale + low stock, rejected sale, normal sale | `3; Panadol 50 5.5 45; Amoxil 20 30 25; Brufen 100 8 20` | Panadol: Rs. 247.50 and low-stock warning; Amoxil: rejected; Brufen: Rs. 160.00; revenue Rs. 407.50; 1 to restock |
| 2 | All sales succeed, no restocking needed | `2; Paracetamol 200 3.25 50; Cough Syrup 60 120 10` | Revenue Rs. 1,362.50; no warnings; 0 to restock |
| 3 | Boundary: remaining 10 (no warning) vs 9 (warning) | `2; Aspirin 30 4 20; Vitamin C 30 6 21` | Aspirin keeps 10 (no warning); Vitamin C keeps 9 (warning); revenue Rs. 206.00; 1 to restock |
| 4 | Boundary: quantity equals stock (sold out) | `1; Insulin 15 450 15` | Remaining 0, low-stock warning; revenue Rs. 6,750.00 |
| 5 | Boundary: quantity is stock + 1 (rejected) | `1; Disprin 40 2.5 41` | Sale rejected, stock unchanged; revenue Rs. 0.00; 0 to restock (stock is 40) |
| 6 | Every sale rejected, both medicines need restocking | `2; Zinc 5 10 6; Calpol 0 40 1` | Both sales rejected; revenue Rs. 0.00; 2 to restock (Zinc, Calpol) |
| 7 | Invalid entries are rejected, then valid ones accepted | `count: 0, abc, -2, 2.5, 2; name: empty; stock: -5, ten, 7.5, 100; price: 0, -3, abc, 5.5; qty: 0, abc, -1, 30` | An error for each bad value, then both sales accepted; revenue Rs. 225.00 |
| 8 | Large amounts use thousand separators | `1; Insulin Pen 1000 1250.75 200` | Rs. 250,150.00 with thousand separators; remaining 800; no warning |
| 9 | Several low-stock medicines in one run | `3; A 12 10 3; B 10 20 1; C 9 5 9` | 3 medicines to restock (A, B, C); revenue Rs. 95.00 |
| 10 | Input ends in the middle of a run | `2; Panadol, then no more input` | `Input ended. Program stopped.` and no final report |
| 11 | Short validation run: bad count, stock and price | `x, 1; Zinc; -5, 20; 0, 4.5; 3` | Three error messages, then sale 3 x Rs. 4.50 = Rs. 13.50; remaining 17; no warning |

---

**Author:** Muhammad Wasi Faiz | GitHub: [@muhammadwasifaiz](https://github.com/muhammadwasifaiz)
