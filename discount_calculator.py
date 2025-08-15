# discount_calculator.py
# A beginner-friendly script that defines calculate_discount and interacts with the user.

def calculate_discount(price, discount_percent):
    """Return the final price after applying a discount only if discount_percent >= 20.
    Otherwise, return the original price unchanged.
    """
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    return price

def get_float(prompt, min_value=None, max_value=None):
    """Prompt until the user enters a valid float within optional bounds."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a number, e.g., 99 or 99.99.")
            continue
        if min_value is not None and value < min_value:
            print(f"Please enter a value >= {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Please enter a value <= {max_value}.")
            continue
        return value

def main():
    print("=== Discount Calculator ===")
    price = get_float("Enter the original price: ", min_value=0.0)
    discount_percent = get_float("Enter the discount percentage: ", min_value=0.0, max_value=100.0)

    final_price = calculate_discount(price, discount_percent)

    if discount_percent >= 20:
        print(f"Discount applied: {discount_percent:.2f}%")
    else:
        print("No discount applied (must be 20% or higher).")

    print(f"Final price: {final_price:.2f}")

if __name__ == "__main__":
    main()
