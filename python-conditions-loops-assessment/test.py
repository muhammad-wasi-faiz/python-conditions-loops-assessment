"""
Unit tests for:
  - student_scholarship_system.py
  - pharmacy_inventory_system.py

Run with:  python test.py        (or)   python -m unittest test.py -v
Both application files must be in the same folder as this file.
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import student_scholarship_system as sch
import pharmacy_inventory_system as pharm


def run_with_inputs(func, inputs, *args, **kwargs):
    """Run func with input() mocked to return `inputs` in order.
    Returns (return_value, captured_stdout)."""
    buffer = io.StringIO()
    with patch("builtins.input", side_effect=inputs), redirect_stdout(buffer):
        result = func(*args, **kwargs)
    return result, buffer.getvalue()


# ===========================================================================
# Application 1: Scholarship system
# ===========================================================================
class TestEvaluateStudent(unittest.TestCase):
    def test_full_scholarship(self):
        status, kind, reasons = sch.evaluate_student(95, 90, 40000)
        self.assertEqual(status, "ELIGIBLE")
        self.assertEqual(kind, "Full Scholarship")
        self.assertEqual(reasons, [])

    def test_partial_scholarship(self):
        status, kind, reasons = sch.evaluate_student(85, 88, 30000)
        self.assertEqual((status, kind), ("ELIGIBLE", "Partial Scholarship"))
        self.assertEqual(reasons, [])

    def test_not_eligible_all_three_reasons(self):
        status, kind, reasons = sch.evaluate_student(70, 60, 80000)
        self.assertEqual(status, "NOT ELIGIBLE")
        self.assertEqual(kind, "None")
        self.assertEqual(len(reasons), 3)

    def test_only_marks_fail(self):
        _, _, reasons = sch.evaluate_student(79.99, 90, 10000)
        self.assertEqual(len(reasons), 1)
        self.assertIn("marks", reasons[0].lower())

    def test_only_attendance_fails(self):
        _, _, reasons = sch.evaluate_student(90, 84.99, 10000)
        self.assertEqual(len(reasons), 1)
        self.assertIn("attendance", reasons[0].lower())

    def test_only_income_fails(self):
        _, _, reasons = sch.evaluate_student(90, 90, 50000.01)
        self.assertEqual(len(reasons), 1)
        self.assertIn("income", reasons[0].lower())

    def test_boundary_values_marks(self):
        # exactly 80 -> partial, exactly 90 -> full, 89.99 -> partial
        self.assertEqual(sch.evaluate_student(80, 85, 50000)[1], "Partial Scholarship")
        self.assertEqual(sch.evaluate_student(89.99, 85, 50000)[1], "Partial Scholarship")
        self.assertEqual(sch.evaluate_student(90, 85, 50000)[1], "Full Scholarship")

    def test_boundary_attendance_and_income_inclusive(self):
        status, _, _ = sch.evaluate_student(80, 85, 50000)
        self.assertEqual(status, "ELIGIBLE")

    def test_high_marks_but_other_fail_is_not_full(self):
        status, kind, _ = sch.evaluate_student(100, 50, 10000)
        self.assertEqual((status, kind), ("NOT ELIGIBLE", "None"))

    def test_zero_income_is_valid(self):
        self.assertEqual(sch.evaluate_student(95, 95, 0)[0], "ELIGIBLE")


class TestGetName(unittest.TestCase):
    def test_valid_name(self):
        name, _ = run_with_inputs(sch.get_name, ["Ali Khan"])
        self.assertEqual(name, "Ali Khan")

    def test_strips_whitespace(self):
        name, _ = run_with_inputs(sch.get_name, ["  Sara  "])
        self.assertEqual(name, "Sara")

    def test_empty_then_valid(self):
        name, out = run_with_inputs(sch.get_name, ["", "   ", "Bilal"])
        self.assertEqual(name, "Bilal")
        self.assertIn("cannot be empty", out)

    def test_digits_rejected(self):
        name, out = run_with_inputs(sch.get_name, ["Ali123", "Ali"])
        self.assertEqual(name, "Ali")
        self.assertIn("only contain letters", out)

    def test_special_characters_rejected(self):
        name, _ = run_with_inputs(sch.get_name, ["Ali@#", "Ali"])
        self.assertEqual(name, "Ali")

    def test_allowed_punctuation(self):
        name, _ = run_with_inputs(sch.get_name, ["Mary-Jane O'Neil Jr."])
        self.assertEqual(name, "Mary-Jane O'Neil Jr.")

    def test_only_punctuation_is_rejected(self):
        # "..." becomes empty after cleaning; "".isalpha() is False
        name, _ = run_with_inputs(sch.get_name, ["...", "Zara"])
        self.assertEqual(name, "Zara")


class TestGetNumber(unittest.TestCase):
    def test_valid_number(self):
        value, _ = run_with_inputs(sch.get_number, ["85.5"], "x: ", 0, 100)
        self.assertEqual(value, 85.5)

    def test_non_numeric_then_valid(self):
        value, out = run_with_inputs(sch.get_number, ["abc", "", "50"], "x: ", 0, 100)
        self.assertEqual(value, 50)
        self.assertIn("numeric", out)

    def test_below_minimum(self):
        value, out = run_with_inputs(sch.get_number, ["-1", "0"], "x: ", 0, 100)
        self.assertEqual(value, 0)
        self.assertIn("less than", out)

    def test_above_maximum(self):
        value, out = run_with_inputs(sch.get_number, ["101", "100"], "x: ", 0, 100)
        self.assertEqual(value, 100)
        self.assertIn("greater than", out)

    def test_no_maximum(self):
        value, _ = run_with_inputs(sch.get_number, ["9999999"], "x: ", 0)
        self.assertEqual(value, 9999999)

    def test_nan_and_infinity_rejected(self):
        value, out = run_with_inputs(sch.get_number, ["nan", "inf", "-inf", "10"], "x: ", 0)
        self.assertEqual(value, 10)
        self.assertIn("real number", out)

    def test_boundaries_accepted(self):
        self.assertEqual(run_with_inputs(sch.get_number, ["0"], "x: ", 0, 100)[0], 0)
        self.assertEqual(run_with_inputs(sch.get_number, ["100"], "x: ", 0, 100)[0], 100)


class TestScholarshipReport(unittest.TestCase):
    def _report(self, name, m, a, i):
        status, kind, reasons = sch.evaluate_student(m, a, i)
        buf = io.StringIO()
        with redirect_stdout(buf):
            sch.print_report(name, m, a, i, status, kind, reasons)
        return buf.getvalue()

    def test_full_report(self):
        out = self._report("Ali Khan", 95, 90, 40000)
        self.assertIn("Ali Khan", out)
        self.assertIn("95.00%", out)
        self.assertIn("Rs. 40,000.00", out)
        self.assertIn("Full Scholarship", out)
        self.assertIn("Congratulations", out)
        self.assertNotIn("Reason(s)", out)

    def test_not_eligible_report_lists_reasons(self):
        out = self._report("Bilal", 70, 60, 80000)
        self.assertIn("NOT ELIGIBLE", out)
        self.assertIn("Reason(s) for ineligibility", out)
        self.assertIn("1.", out)
        self.assertIn("2.", out)
        self.assertIn("3.", out)
        self.assertIn("Rs. 80,000.00", out)


class TestScholarshipMain(unittest.TestCase):
    def test_single_run_full(self):
        inputs = ["Ali Khan", "95", "90", "40000", "no"]
        _, out = run_with_inputs(sch.main, inputs)
        self.assertIn("Full Scholarship", out)
        self.assertIn("Thank you", out)

    def test_two_students_then_exit(self):
        inputs = ["Ali", "95", "90", "40000", "yes",
                  "Bilal", "70", "60", "80000", "n"]
        _, out = run_with_inputs(sch.main, inputs)
        self.assertEqual(out.count("SCHOLARSHIP EVALUATION REPORT"), 2)
        self.assertIn("Full Scholarship", out)
        self.assertIn("NOT ELIGIBLE", out)

    def test_invalid_input_reprompts(self):
        inputs = ["Ali", "abc", "150", "85", "x", "88", "-5", "30000", "no"]
        _, out = run_with_inputs(sch.main, inputs)
        self.assertIn("Partial Scholarship", out)

    def test_y_continues(self):
        inputs = ["Ali", "95", "90", "1", "y",
                  "Sara", "85", "90", "1", "no"]
        _, out = run_with_inputs(sch.main, inputs)
        self.assertEqual(out.count("SCHOLARSHIP EVALUATION REPORT"), 2)


# ===========================================================================
# Application 2: Pharmacy system
# ===========================================================================
class TestPharmacyInputHelpers(unittest.TestCase):
    def test_get_int_valid(self):
        self.assertEqual(run_with_inputs(pharm.get_int, ["5"], "x: ", 1)[0], 5)

    def test_get_int_rejects_text_and_decimals(self):
        value, out = run_with_inputs(pharm.get_int, ["abc", "2.5", "", "7"], "x: ", 0)
        self.assertEqual(value, 7)
        self.assertIn("whole number", out)

    def test_get_int_minimum(self):
        value, out = run_with_inputs(pharm.get_int, ["0", "-3", "1"], "x: ", 1)
        self.assertEqual(value, 1)
        self.assertIn("at least 1", out)

    def test_get_int_zero_allowed_when_min_zero(self):
        self.assertEqual(run_with_inputs(pharm.get_int, ["0"], "x: ", 0)[0], 0)

    def test_get_price_valid(self):
        self.assertEqual(run_with_inputs(pharm.get_price, ["5.5"], "x: ")[0], 5.5)

    def test_get_price_rejects_zero_negative_text(self):
        value, out = run_with_inputs(pharm.get_price, ["abc", "0", "-2", "12.5"], "x: ")
        self.assertEqual(value, 12.5)
        self.assertIn("greater than zero", out)

    def test_get_price_rejects_nan_inf(self):
        value, out = run_with_inputs(pharm.get_price, ["nan", "inf", "3"], "x: ")
        self.assertEqual(value, 3)
        self.assertIn("real number", out)

    def test_get_medicine_name(self):
        value, out = run_with_inputs(pharm.get_medicine_name, ["", "  ", " Panadol "], "x: ")
        self.assertEqual(value, "Panadol")
        self.assertIn("cannot be empty", out)


class TestPharmacyMain(unittest.TestCase):
    def test_readme_sample_scenario(self):
        inputs = [
            "3",
            "Panadol", "50", "5.5", "45",
            "Amoxil", "20", "30", "25",
            "Brufen", "100", "8", "20",
        ]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Sale successful: 45 x Rs. 5.50 = Rs. 247.50", out)
        self.assertIn("Remaining stock of Panadol: 5 unit(s)", out)
        self.assertIn("LOW STOCK WARNING: Panadol", out)
        self.assertIn("Sale rejected: only 20 unit(s) of Amoxil", out)
        self.assertIn("Total medicines processed      : 3", out)
        self.assertIn("Successful sales               : 2", out)
        self.assertIn("Rejected sales (low stock)     : 1", out)
        self.assertIn("Total pharmacy revenue         : Rs. 407.50", out)
        self.assertIn("Restock list:", out)

    def test_rejected_sale_leaves_stock_unchanged_and_no_revenue(self):
        inputs = ["1", "Amoxil", "20", "30", "25"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Total pharmacy revenue         : Rs. 0.00", out)
        self.assertIn("Successful sales               : 0", out)
        self.assertIn("Rejected sales (low stock)     : 1", out)
        # 20 left in stock (>= 10), so no restock needed
        self.assertIn("Medicines requiring restocking : 0", out)
        self.assertNotIn("LOW STOCK WARNING", out)

    def test_rejected_sale_with_low_stock_counts_for_restock(self):
        # Per README note: rejected sales with stock < 10 still need restocking
        inputs = ["1", "Insulin", "5", "100", "10"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("LOW STOCK WARNING: Insulin has only 5", out)
        self.assertIn("Medicines requiring restocking : 1", out)

    def test_low_stock_boundary(self):
        # remaining exactly 10 -> NO warning; remaining 9 -> warning
        inputs = ["2",
                  "A", "20", "1", "10",   # remaining 10
                  "B", "20", "1", "11"]   # remaining 9
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertNotIn("LOW STOCK WARNING: A", out)
        self.assertIn("LOW STOCK WARNING: B", out)
        self.assertIn("Medicines requiring restocking : 1", out)

    def test_selling_entire_stock(self):
        inputs = ["1", "Aspirin", "10", "2", "10"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Remaining stock of Aspirin: 0 unit(s)", out)
        self.assertIn("Total pharmacy revenue         : Rs. 20.00", out)
        self.assertIn("LOW STOCK WARNING", out)

    def test_zero_quantity_sold(self):
        inputs = ["1", "Vitamin C", "50", "3", "0"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Successful sales               : 1", out)
        self.assertIn("Total pharmacy revenue         : Rs. 0.00", out)

    def test_zero_stock_zero_quantity(self):
        inputs = ["1", "Empty", "0", "3", "0"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("LOW STOCK WARNING: Empty has only 0", out)

    def test_revenue_accumulates(self):
        inputs = ["3",
                  "A", "100", "10", "5",    # 50
                  "B", "100", "2.5", "4",   # 10
                  "C", "100", "1", "40"]    # 40
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Rs. 100.00", out)
        self.assertIn("Successful sales               : 3", out)

    def test_invalid_inputs_reprompt(self):
        inputs = [
            "0", "abc", "1",            # medicine count
            "", "Panadol",              # name
            "-5", "x", "50",            # stock
            "0", "-1", "abc", "5",      # price
            "-2", "1.5", "10",          # quantity
        ]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Sale successful: 10 x Rs. 5.00 = Rs. 50.00", out)
        self.assertIn("Total medicines processed      : 1", out)

    def test_large_revenue_thousand_separator(self):
        inputs = ["1", "Pricey", "5000", "1000", "2000"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("Rs. 2,000,000.00", out)

    def test_restock_list_order(self):
        inputs = ["3",
                  "First", "5", "1", "1",
                  "Second", "100", "1", "1",
                  "Third", "3", "1", "1"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertIn("1. First", out)
        self.assertIn("2. Third", out)
        self.assertNotIn("Second\n", out.split("Restock list:")[1])

    def test_no_restock_list_when_none_needed(self):
        inputs = ["1", "Plenty", "500", "1", "1"]
        _, out = run_with_inputs(pharm.main, inputs)
        self.assertNotIn("Restock list:", out)
        self.assertIn("Medicines requiring restocking : 0", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
