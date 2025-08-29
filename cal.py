# Function to calculate discount
def calculate_discount(price, discount_percent):
    """
    This function takes in:
    - price (the original price of the item)
    - discount_percent (the discount percentage)
    
    If the discount is 20% or more, it applies the discount.
    Otherwise, it just returns the original price.
    """
    
    if discount_percent >= 20:
        # Calculate the amount to reduce
        discount_amount = (discount_percent / 100) * price
        # Subtract discount from original price
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied
        return price


# --- Main program starts here ---

# Ask the user for the original price
price = float(input("Enter the original price of the item: "))

# Ask the user for the discount percentage
discount_percent = float(input("Enter the discount percentage: "))

# Call the function to calculate the final price
final_price = calculate_discount(price, discount_percent)

# Print the result
if discount_percent >= 20:
    print("Discount applied! The final price is:", final_price)
else:
    print("No discount applied. The price remains:", final_price)
