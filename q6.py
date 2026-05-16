def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    i = 0
    while i < len(lst):
        if lst[i] < 0:
            return lst[i]
        i += 1
    
    return "No negatives"


# Task 2
print(find_first_negative([3, 5, -1, 7, -2, 8]))
print(find_first_negative([2, 10, 7, 0]))

#First negative found at index 2, returns immediately ✅Loop completes with no negatives found ✅
#Key concepts used:

#while i < len(lst) — keeps looping as long as i is within the list's range
#i += 1 — manually increments the index each iteration (required for while loops, unlike for loops which handle this automatically)
#Early return — as soon as a negative is found, the function exits immediately without checking the rest of the list, which is efficient!