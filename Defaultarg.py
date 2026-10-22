"""Question: Write a Python program to calculate the total price of a product.

Requirements:
1. Create a function named calculate_price().
2. It must accept price and quantity.
3. Set the default value of quantity to 1.
4. Return price * quantity.
5. Call the function twice:
   - Price = 100, without passing quantity.
   - Price = 100, quantity = 3.
6. Print both results."""

def calculate_price(price,qty=1):
    return price * qty
print(calculate_price(100))
print(calculate_price(100,3))