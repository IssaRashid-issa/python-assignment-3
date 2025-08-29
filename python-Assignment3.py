# Function to calculate discounted price
def calculate_discount(price, discount_percent):
    """Calculate final price after discount if discount is >= 20%"""
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price  # No discount applied


# Prompt user for inputs
try:
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Use the function to calculate
    final_price = calculate_discount(price, discount_percent)

    # Print results
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: {final_price}")
    else:
        print(f"No discount applied. Final price: {final_price}")

except ValueError:
    print("Please enter valid numbers for price and discount.")
