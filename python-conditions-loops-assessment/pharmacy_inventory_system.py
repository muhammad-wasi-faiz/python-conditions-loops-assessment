"""
Smart Pharmacy Inventory & Sales Management System
--------------------------------------------------
Topic  : Loop structures (for, range(), conditions inside loops,
         counters and accumulators)
Author : Muhammad Wasi Faiz

Processes the day's medicine sales: checks stock, calculates revenue,
updates the remaining stock, warns about low stock and prints a final report.
"""

import math

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
LOW_STOCK_LIMIT = 10     # remaining stock below this needs restocking
PRICE_DECIMALS = 2       # prices are rounded to paisa
REPORT_WIDTH = 56        # width of the report border lines


# ---------------------------------------------------------------------------
# Input helpers (each one keeps asking until the value is valid)
# ---------------------------------------------------------------------------
def read_name(prompt):
    """Ask for a medicine name; it cannot be empty."""
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("  Error: the medicine name cannot be empty.")


def read_whole_number(prompt, minimum):
    """Ask for a whole number that is at least `minimum`."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Error: please enter a whole number such as 25.")
            continue

        if value < minimum:
            print(f"  Error: the value must be at least {minimum}.")
        else:
            return value


def read_price(prompt):
    """Ask for a price per unit; it must be a number greater than zero."""
    while True:
        text = input(prompt).strip().replace(",", "")
        try:
            value = float(text)
        except ValueError:
            print("  Error: please enter a price such as 5.5 or 30.")
            continue

        if not math.isfinite(value) or value <= 0:
            print("  Error: the price must be greater than 0.")
        else:
            return round(value, PRICE_DECIMALS)


def read_medicine_details(number, total):
    """Collect and validate the four details of one medicine."""
    print(f"\n--- Medicine {number} of {total} ---")
    name = read_name("Medicine name: ")
    stock = read_whole_number("Available stock (units): ", 0)
    price = read_price("Price per unit (Rs.): ")
    quantity = read_whole_number("Quantity sold (units): ", 1)
    return name, stock, price, quantity


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------
def print_final_report(total_medicines, successful_sales, rejected_sales,
                       total_revenue, restock_count, restock_list):
    """Print the final sales report."""
    print()
    print("=" * REPORT_WIDTH)
    print("FINAL SALES REPORT".center(REPORT_WIDTH).rstrip())
    print("=" * REPORT_WIDTH)
    print(f"Total medicines processed      : {total_medicines}")
    print(f"Successful sales               : {successful_sales}")
    print(f"Rejected sales (low stock)     : {rejected_sales}")
    print(f"Total pharmacy revenue         : Rs. {total_revenue:,.2f}")
    print(f"Medicines requiring restocking : {restock_count}")
    if restock_list:
        print("Restock list:")
        for position, medicine in enumerate(restock_list, start=1):
            print(f"  {position}. {medicine}")
    print("=" * REPORT_WIDTH)


# ---------------------------------------------------------------------------
# Program entry point
# ---------------------------------------------------------------------------
def main():
    print("=== Smart Pharmacy Inventory & Sales Management System ===\n")
    medicine_count = read_whole_number(
        "How many different medicines to process? ", 1)

    # Accumulator and counters, all start at zero
    total_revenue = 0.0        # accumulator: adds every sale amount
    successful_sales = 0       # counter: sales that went through
    rejected_sales = 0         # counter: sales refused for lack of stock
    restock_count = 0          # counter: medicines below the stock limit
    restock_list = []          # names of the medicines to restock

    # One loop pass per medicine
    for number in range(1, medicine_count + 1):
        name, stock, price, quantity = read_medicine_details(
            number, medicine_count)

        # Is the requested quantity available in stock?
        if quantity > stock:
            rejected_sales += 1
            remaining_stock = stock                      # nothing was sold
            print(f"  [REJECTED] Only {stock} unit(s) of {name} in stock, "
                  f"but {quantity} requested.")
            print(f"  Remaining stock of {name}: {remaining_stock} unit(s) "
                  f"(unchanged)")
        else:
            sale_amount = quantity * price
            remaining_stock = stock - quantity
            total_revenue += sale_amount                 # update accumulator
            successful_sales += 1
            print(f"  [OK] Sale successful: {quantity} x Rs. {price:,.2f} "
                  f"= Rs. {sale_amount:,.2f}")
            print(f"  Remaining stock of {name}: {remaining_stock} unit(s)")

        # Low-stock check runs for every medicine, sold or rejected
        if remaining_stock < LOW_STOCK_LIMIT:
            restock_count += 1
            restock_list.append(name)
            print(f"  [WARNING] Low stock: {name} has only "
                  f"{remaining_stock} unit(s) left. Restock needed!")

    print_final_report(medicine_count, successful_sales, rejected_sales,
                       total_revenue, restock_count, restock_list)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nInput ended. Program stopped.")
