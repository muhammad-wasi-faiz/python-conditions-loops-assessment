"""
Student Scholarship Eligibility System
--------------------------------------
Topic  : Conditional statements (if / elif / else)
Author : Muhammad Wasi Faiz

Collects a student's name, academic marks, attendance and monthly family
income, validates them, applies the scholarship rules and prints a full
evaluation report.
"""

import math

# ---------------------------------------------------------------------------
# Eligibility rules and settings (change a rule here, not in the logic below)
# ---------------------------------------------------------------------------
MIN_MARKS = 80                 # minimum academic marks (%)
FULL_SCHOLARSHIP_MARKS = 90    # marks (%) needed for a Full Scholarship
MIN_ATTENDANCE = 85            # minimum attendance (%)
MAX_MONTHLY_INCOME = 50000     # maximum monthly family income (Rs.)
PERCENT_MIN = 0                # lowest valid percentage
PERCENT_MAX = 100              # highest valid percentage
DECIMAL_PLACES = 2             # numbers are rounded to this many decimals
REPORT_WIDTH = 52              # width of the report border lines


# ---------------------------------------------------------------------------
# Input helpers (each one keeps asking until the value is valid)
# ---------------------------------------------------------------------------
def read_name():
    """Ask for the student's name; reject empty names and names with digits."""
    while True:
        name = input("Enter student name: ").strip()
        if not name:
            print("  Error: the name cannot be empty.")
        elif any(ch.isdigit() for ch in name):
            print("  Error: the name cannot contain digits.")
        elif not any(ch.isalpha() for ch in name) or \
                not all(ch.isalpha() or ch in " .'-" for ch in name):
            print("  Error: use only letters, spaces, '.', ''' and '-'.")
        else:
            return name


def read_number(prompt, minimum, maximum=None):
    """Ask for a number between minimum and maximum (maximum is optional)."""
    while True:
        text = input(prompt).strip().replace(",", "")   # allow 50,000
        try:
            value = float(text)
        except ValueError:
            print("  Error: please enter a number such as 85 or 85.5.")
            continue

        if not math.isfinite(value):                    # blocks nan / inf
            print("  Error: please enter a real number.")
        elif value < minimum:
            print(f"  Error: the value cannot be less than {minimum:,}.")
        elif maximum is not None and value > maximum:
            print(f"  Error: the value cannot be more than {maximum:,}.")
        else:
            return round(value, DECIMAL_PLACES)


def read_yes_no(prompt):
    """Return True for yes and False for no; ask again for anything else."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Error: please type y or n.")


# ---------------------------------------------------------------------------
# Business logic
# ---------------------------------------------------------------------------
def evaluate_student(marks, attendance, income):
    """
    Apply the scholarship rules.
    Returns (scholarship, reasons):
      scholarship - "Full Scholarship", "Partial Scholarship" or None
      reasons     - list of messages, one for every rule that failed
    """
    reasons = []

    # Rule 1-3: collect every failed rule so the student sees all the reasons
    if marks < MIN_MARKS:
        reasons.append(f"Academic marks ({marks:.2f}%) are below "
                       f"the required {MIN_MARKS}%.")
    if attendance < MIN_ATTENDANCE:
        reasons.append(f"Attendance ({attendance:.2f}%) is below "
                       f"the required {MIN_ATTENDANCE}%.")
    if income > MAX_MONTHLY_INCOME:
        reasons.append(f"Monthly family income (Rs. {income:,.2f}) exceeds "
                       f"the limit of Rs. {MAX_MONTHLY_INCOME:,}.")

    # Decide the scholarship level
    if reasons:                                  # at least one rule failed
        scholarship = None
    elif marks >= FULL_SCHOLARSHIP_MARKS:        # 90% and above
        scholarship = "Full Scholarship"
    else:                                        # 80% up to just below 90%
        scholarship = "Partial Scholarship"

    return scholarship, reasons


def print_report(name, marks, attendance, income, scholarship, reasons):
    """Print the complete scholarship evaluation report."""
    marks_ok = "PASS" if marks >= MIN_MARKS else "FAIL"
    attendance_ok = "PASS" if attendance >= MIN_ATTENDANCE else "FAIL"
    income_ok = "PASS" if income <= MAX_MONTHLY_INCOME else "FAIL"

    print()
    print("=" * REPORT_WIDTH)
    print("SCHOLARSHIP EVALUATION REPORT".center(REPORT_WIDTH).rstrip())
    print("=" * REPORT_WIDTH)
    print(f"Student Name        : {name}")
    print(f"Academic Marks      : {marks:.2f}%  (need >= {MIN_MARKS}%)  "
          f"[{marks_ok}]")
    print(f"Attendance          : {attendance:.2f}%  "
          f"(need >= {MIN_ATTENDANCE}%)  [{attendance_ok}]")
    print(f"Monthly Family Inc. : Rs. {income:,.2f}  "
          f"(need <= Rs. {MAX_MONTHLY_INCOME:,})  [{income_ok}]")
    print("-" * REPORT_WIDTH)

    if scholarship is None:
        print("Eligibility Status  : NOT ELIGIBLE")
        print("Scholarship Awarded : None")
        print("Reason(s) for ineligibility:")
        for number, reason in enumerate(reasons, start=1):
            print(f"  {number}. {reason}")
    else:
        print("Eligibility Status  : ELIGIBLE")
        print(f"Scholarship Awarded : {scholarship}")
        print("Result: all eligibility conditions are satisfied.")
    print("=" * REPORT_WIDTH)


# ---------------------------------------------------------------------------
# Program entry point
# ---------------------------------------------------------------------------
def main():
    print("=== Student Scholarship Eligibility System ===")
    while True:
        print()
        name = read_name()
        marks = read_number("Enter academic marks (0-100): ",
                            PERCENT_MIN, PERCENT_MAX)
        attendance = read_number("Enter attendance percentage (0-100): ",
                                 PERCENT_MIN, PERCENT_MAX)
        income = read_number("Enter monthly family income (Rs.): ", 0)

        scholarship, reasons = evaluate_student(marks, attendance, income)
        print_report(name, marks, attendance, income, scholarship, reasons)

        print()
        if not read_yes_no("Evaluate another student? (y/n): "):
            break
    print("Thank you. Goodbye!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nInput ended. Program stopped.")
