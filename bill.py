def calculate_due_amount(bill_amount, amount_paid):
    """
    Calculate the due amount or change after payment.
    Returns:
        Positive value -> amount still due
        Negative value -> change to return to customer
        Zero -> bill fully paid
    """
    return round(bill_amount - amount_paid, 2)

def main():
    try:
        # Input bill amount
        bill_amount = float(input("Enter the bill amount: "))
        if bill_amount < 0:
            print("Error: Bill amount cannot be negative.")
            return

        # Input amount paid
        amount_paid = float(input("Enter the amount paid: "))
        if amount_paid < 0:
            print("Error: Amount paid cannot be negative.")
            return

        # Calculate due or change
        due = calculate_due_amount(bill_amount, amount_paid)

        if due > 0:
            print(f"Customer still owes: {due:.2f}")
        elif due < 0:
            print(f"Change to return: {abs(due):.2f}")
        else:
            print("Bill fully paid. No due.")

    except ValueError:
        print("Invalid input. Please enter numeric values only.")