"""
Smart Pharmacy Inventory & Sales Management System
Topic: Loop Structures (for loop, range(), conditions inside loops,
       counters and accumulators)

Processes daily medicine sales, updates stock, warns about low stock and
produces a final sales/restocking report.
"""

LOW_STOCK_LIMIT = 10  # remaining stock below this value needs restocking


def get_int(prompt, minimum):
    """Ask for a whole number >= minimum until valid."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Error: Please enter a whole number (no decimals or letters).")
            continue
        if value < minimum:
            print(f"  Error: Value must be at least {minimum}.")
        else:
            return value


def get_price(prompt):
    """Ask for a price greater than zero until valid."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: Please enter a valid number (e.g. 12.50).")
            continue
        if value != value or value == float("inf"):
            print("  Error: Please enter a real number.")
        elif value <= 0:
            print("  Error: Price must be greater than zero.")
        else:
            return value


def get_medicine_name(prompt):
    """Ask for a non-empty medicine name."""
    while True:
        name = input(prompt).strip()
        if name == "":
            print("  Error: Medicine name cannot be empty.")
        else:
            return name


def main():
    print("=" * 56)
    print("  SMART PHARMACY INVENTORY & SALES MANAGEMENT SYSTEM")
    print("=" * 56)

    # 1. How many medicines will be processed?
    total_medicines = get_int("How many different medicines to process? ", 1)

    # Accumulators and counters
    total_revenue = 0.0          # accumulator: total money earned
    successful_sales = 0         # counter: sales completed
    failed_sales = 0             # counter: sales rejected (not enough stock)
    restock_count = 0            # counter: medicines needing restock
    restock_list = []            # names of medicines needing restock

    # 2. for loop processes each medicine
    for i in range(1, total_medicines + 1):
        print(f"\n--- Medicine {i} of {total_medicines} ---")

        # 3. Collect details
        name = get_medicine_name("Medicine name: ")
        stock = get_int("Available stock (units): ", 0)
        price = get_price("Price per unit (Rs.): ")
        quantity = get_int("Quantity sold (units): ", 0)

        # 4. Check stock availability
        if quantity > stock:
            failed_sales += 1
            print(f"  ✗ Sale rejected: only {stock} unit(s) of {name} in stock, "
                  f"but {quantity} requested.")
            remaining = stock  # stock is unchanged
        else:
            # 5. Total sales amount
            sale_amount = quantity * price
            # 6. Remaining stock
            remaining = stock - quantity
            # 8. Update revenue accumulator
            total_revenue += sale_amount
            successful_sales += 1
            print(f"  ✓ Sale successful: {quantity} x Rs. {price:,.2f} = Rs. {sale_amount:,.2f}")
            print(f"  Remaining stock of {name}: {remaining} unit(s)")

        # 7 & 9. Low-stock warning and restock counter
        if remaining < LOW_STOCK_LIMIT:
            print(f"  ⚠ LOW STOCK WARNING: {name} has only {remaining} unit(s) left. Restock needed!")
            restock_count += 1
            restock_list.append(name)

    # 10. Final report
    print("\n" + "=" * 56)
    print("                  FINAL SALES REPORT")
    print("=" * 56)
    print(f"Total medicines processed      : {total_medicines}")
    print(f"Successful sales               : {successful_sales}")
    print(f"Rejected sales (low stock)     : {failed_sales}")
    print(f"Total pharmacy revenue         : Rs. {total_revenue:,.2f}")
    print(f"Medicines requiring restocking : {restock_count}")
    if restock_count > 0:
        print("Restock list:")
        for number, med in enumerate(restock_list, start=1):
            print(f"  {number}. {med}")
    print("=" * 56)


if __name__ == "__main__":
    main()
