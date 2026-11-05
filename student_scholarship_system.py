"""
Student Scholarship Eligibility System
Topic: Conditional Statements (if, elif, else)

Evaluates a student's eligibility for a university scholarship based on
academic marks, attendance percentage and monthly family income.
"""

# ---------------------------------------------------------------------------
# Eligibility criteria (constants make the rules easy to change)
# ---------------------------------------------------------------------------
MIN_MARKS = 80          # minimum academic marks (%)
FULL_SCHOLARSHIP_MARKS = 90   # marks (%) at or above which a full scholarship is given
MIN_ATTENDANCE = 85     # minimum attendance (%)
MAX_INCOME = 50000      # maximum monthly family income (Rs.)


def get_name():
    """Ask for the student's name until a valid one is entered."""
    while True:
        name = input("Enter student name: ").strip()
        # Allow letters, spaces, dots, hyphens and apostrophes only
        cleaned = name.replace(" ", "").replace(".", "").replace("-", "").replace("'", "")
        if name == "":
            print("  Error: Name cannot be empty.")
        elif not cleaned.isalpha():
            print("  Error: Name may only contain letters and spaces.")
        else:
            return name


def get_number(prompt, minimum, maximum=None):
    """Ask for a number until it is numeric and inside the allowed range."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: Please enter a numeric value (e.g. 85 or 85.5).")
            continue

        if value != value or value in (float("inf"), float("-inf")):
            print("  Error: Please enter a real number.")
        elif value < minimum:
            print(f"  Error: Value cannot be less than {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Error: Value cannot be greater than {maximum}.")
        else:
            return value


def evaluate_student(marks, attendance, income):
    """
    Apply the eligibility rules.
    Returns (status, scholarship_type, reasons).
    """
    reasons = []  # collects every reason for ineligibility

    # Check each criterion independently so ALL failed reasons are reported
    if marks < MIN_MARKS:
        reasons.append(f"Academic marks ({marks:.2f}%) are below the required {MIN_MARKS}%.")
    if attendance < MIN_ATTENDANCE:
        reasons.append(f"Attendance ({attendance:.2f}%) is below the required {MIN_ATTENDANCE}%.")
    if income > MAX_INCOME:
        reasons.append(f"Monthly family income (Rs. {income:,.2f}) exceeds the limit of Rs. {MAX_INCOME:,}.")

    # Decide the scholarship category
    if len(reasons) > 0:
        return "NOT ELIGIBLE", "None", reasons
    elif marks >= FULL_SCHOLARSHIP_MARKS:
        return "ELIGIBLE", "Full Scholarship", reasons
    else:
        # Marks are 80 or more but below 90
        return "ELIGIBLE", "Partial Scholarship", reasons


def print_report(name, marks, attendance, income, status, scholarship, reasons):
    """Display the complete scholarship evaluation report."""
    line = "=" * 52
    print("\n" + line)
    print("        SCHOLARSHIP EVALUATION REPORT")
    print(line)
    print(f"Student Name        : {name}")
    print(f"Academic Marks      : {marks:.2f}%   (required: >= {MIN_MARKS}%)")
    print(f"Attendance          : {attendance:.2f}%   (required: >= {MIN_ATTENDANCE}%)")
    print(f"Monthly Family Inc. : Rs. {income:,.2f}   (required: <= Rs. {MAX_INCOME:,})")
    print("-" * 52)
    print(f"Eligibility Status  : {status}")
    print(f"Scholarship Awarded : {scholarship}")

    if status == "NOT ELIGIBLE":
        print("Reason(s) for ineligibility:")
        for number, reason in enumerate(reasons, start=1):
            print(f"  {number}. {reason}")
    else:
        print("Result: All eligibility conditions are satisfied. Congratulations!")
    print(line)


def main():
    print("=" * 52)
    print("   STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 52)

    while True:
        # 1 & 2. Collect and validate input
        name = get_name()
        marks = get_number("Enter academic marks (0-100): ", 0, 100)
        attendance = get_number("Enter attendance percentage (0-100): ", 0, 100)
        income = get_number("Enter monthly family income (Rs.): ", 0)

        # 3 - 5. Evaluate eligibility
        status, scholarship, reasons = evaluate_student(marks, attendance, income)

        # 6. Show report
        print_report(name, marks, attendance, income, status, scholarship, reasons)

        again = input("\nEvaluate another student? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("Thank you for using the Scholarship Eligibility System.")
            break
        print()


if __name__ == "__main__":
    main()
