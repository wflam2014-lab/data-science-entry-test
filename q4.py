def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if not isinstance(s, str):
        return -1
    
    return s[::-1]


# Task 2
print(string_reverse("Hello World"))
print(string_reverse("Python"))

#Key concept used: Slicing s[::-1] — Python's slicing syntax [start:stop:step], when step is -1, it traverses the string backwards from end to start, '
# effectively reversing it. It's the most Pythonic way to reverse a string!