def calculate_discount(price, discount_percent):
    """Calculate final price if discount >= 20%, else return original price."""
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price


# --- Main Program ---
print("=== Discount Calculator ===")
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)

print(f"The final price is: {round(final_price, 2)}")
