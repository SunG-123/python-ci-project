import os
def calculate_discount(price, discount_percentage):
    """
    Calculate the final price after applying a discount.
    """

    if price < 0:
        raise ValueError("Price cannot be negative")

    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100")

    discount_amount = price * (discount_percentage / 100)

    final_price = price - discount_amount

    return round(final_price, 2)
