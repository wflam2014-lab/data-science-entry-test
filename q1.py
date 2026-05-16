def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check if both x and y are numeric (int or float)
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1

    # Swap using only x and y (no temp variable)
    x = x + y
    y = x - y
    x = x - y

    print(f"Swapped values: x = {x}, y = {y}")


# Task 2
swap("Apple", 10)   # Non-numeric → returns -1
swap(9, 17)         # Numeric → prints swapped values


#Key concepts used:

#isinstance(x, (int, float)) — checks if a value is numeric. Using a tuple (int, float) covers both whole numbers and decimals.Swapping without a temp variable — the classic arithmetic trick:

#x = x + y → x holds the sum
#y = x - y → y gets the original x
#x = x - y → x gets the original y


#The first scenario "Apple", 10 hits the guard clause and returns -1 (nothing is printed).
#The second scenario 9, 17 successfully swaps and prints x = 17, y = 9.